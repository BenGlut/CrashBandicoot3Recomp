#!/usr/bin/env python3
"""crash3_hdpack.py - make an HD texture pack for Crash Bandicoot 3 - Warped (PS1, Europe) from your own disc. Python 3, standard library only.

  crash3_hdpack.py <disc.cue | disc.bin> --out <pack dir> [--ai [<Real-ESRGAN dir>]] [--gpu N] [--jobs N]

The launcher runs it for you: Mods page, "HD Textures (from your disc)". This is the command line version.
Every texture of the level archives is made 4 times larger. Keep the pack on your machine: it is made from the game's artwork. This tool
contains no game data. The two passes are explained in dualpass.py; pass 2 (--ai) needs a graphics card, pass 1 alone works without one.

Margins: an axis whose two opposite edges join is wrapped, a cut-out is filled around, else the edge texel is repeated."""
import argparse, collections, multiprocessing, os, re, shutil, struct, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crash3_textures as t
from dualpass import *
VERSION = 3      # raise it when the pictures or the pack's settings change: the launcher then makes the pack again
# Read by the engine in the pack's folder. Its own default, 0, forgets a whole 256 x 128 page as soon as the game rewrites a part of it, and the
# page's textures stay original: three of the boss arenas do that all the time (36 to 84 % of their draws in HD without this, 99 % with it).
CONFIG = 'MaxVRAMWriteSplits: 1024\n'
IMAGES = 'replacements'
PAGE = 1024      # the AI works on pages of this size, filled with pictures
P = PAD

def join(col, w, h, line, inward, opposite):
    """do the pixels of one edge continue in the opposite edge as well as in their own second line?"""
    def diff(a, b):
        d = [sum(abs((p >> s & 31) - (q >> s & 31)) for s in (0, 5, 10)) * 8 / 3 for p, q in zip(a, b) if p and q]
        return sum(d) / len(d) if len(d) * 2 >= len(a) else None
    E = [col[y * w + x] for x, y in line]
    if sum(v == 0 for v in E) * 2 > len(E): return False
    g = diff(E, [col[(y + inward[1]) * w + x + inward[0]] for x, y in line]); o = diff(E, [col[(y + opposite[1]) * w + x + opposite[0]] for x, y in line])
    return o is not None and o <= max(1.3 * (g or 0), 10)

def one(job):
    """pass 1 of one texture -> name, (width, height, alpha, colours with the holes filled, its x2 picture with margins)"""
    name, (w, h, semi, col), out = job
    cut = col.count(0) * 10 > w * h
    wx = not cut and w >= 8 and join(col, w, h, [(0, y) for y in range(h)], (1, 0), (w - 1, 0))
    wy = not cut and h >= 8 and join(col, w, h, [(x, 0) for x in range(w)], (0, 1), (0, h - 1))
    filled = fill(list(col), w, h) if col.count(0) not in (0, w * h) else col
    ix = [x % w if wx else min(max(x, 0), w - 1) for x in range(-P, w + P)]; iy = [y % h if wy else min(max(y, 0), h - 1) for y in range(-P, h + P)]
    W, H = w + 2 * P, h + 2 * P
    pad = [filled[y * w + x] for y in iy for x in ix]; raw = [col[y * w + x] for y in iy for x in ix]
    near = nearness(lambda v: v)
    x2 = scale2x(pad, W, H, near); x4 = scale2x(x2, W * 2, H * 2, near)
    line = outline(raw, W, H)
    at = lambda x, y: (y + P * 4) * W * 4 + x + P * 4
    drawn = [1 if line is None else line[at(x, y)] for y in range(h * 4) for x in range(w * 4)]
    values = [x4[at(x, y)] for y in range(h * 4) for x in range(w * 4)]
    alpha = bytes(0 if not m else (255 if not semi else 127 if m == 2 else 143 if v & 0x8000 else 255) for m, v in zip(drawn, values))
    rgba = bytearray()
    for v, a in zip(values, alpha): rgba += c16(v or 0x8000)[:3] + bytes([a]) if a else b'\0\0\0\0'
    png(os.path.join(out, name), w * 4, h * 4, bytes(rgba))
    return name, (w, h, alpha, filled, b''.join(c16(v or 0x8000)[:3] for v in x2))

def pages(jobs):
    """place every x2 picture on pages -> [[(name, x, y)]]"""
    out = []; x = y = row = 0; now = []
    for name in sorted(jobs, key=lambda n: (-jobs[n][1], -jobs[n][0], n)):
        w, h = (jobs[name][0] + 2 * P) * 2, (jobs[name][1] + 2 * P) * 2
        if x + w > PAGE: x = 0; y += row; row = 0
        if y + h > PAGE: out.append(now); now = []; x = y = row = 0
        now.append((name, x, y)); x += w; row = max(row, h)
    return out + [now] if now else out

def write_page(job):
    path, items = job; b = bytearray(b'\x80\x80\x80\xff' * (PAGE * PAGE))
    for x, y, w, x2 in items:
        for r in range(len(x2) // (w * 3)):
            s = ((y + r) * PAGE + x) * 4; row = x2[r * w * 3:(r + 1) * w * 3]
            for k in range(3): b[s + k:s + k + w * 4:4] = row[k::3]
    png(path, PAGE, PAGE, bytes(b)); return 1

def finish(job):
    """the AI's page -> the pictures of its textures; -> how many came back damaged and keep pass 1"""
    path, out, items = job; W, H, c, b = read_png(path)
    if (W, H) != (PAGE * 2, PAGE * 2): raise ValueError('unexpected size: ' + path)
    bad = 0
    for name, x, y, (w, h, alpha, filled, x2) in items:
        wide, high = (w + 2 * P) * 4, (h + 2 * P) * 4
        cut = b''.join(b[((y * 2 + r) * W + x * 2) * c:((y * 2 + r) * W + x * 2 + wide) * c] for r in range(high))
        planes = [bytearray(cut[k::c]) for k in range(3)]
        if damaged(planes, wide, (wide // 2, high // 2, 3, x2)): bad += 1; continue
        look = [c16(v or 0x8000) for v in filled]; o = P * 4
        keep_colour(planes, wide, o * wide + o, w * 4, h * 4, means([bytes(v[k] for v in look) for k in range(3)], w, 0, w, h, 16))
        rgba = bytearray(w * h * 64)
        for row in range(h * 4):
            s = (row + o) * wide + o
            for k in range(3): rgba[row * w * 16 + k:(row + 1) * w * 16:4] = planes[k][s:s + w * 4]
        rgba[3::4] = alpha
        for i, a in enumerate(alpha):
            if not a: rgba[i * 4:i * 4 + 3] = b'\0\0\0'
        png(os.path.join(out, name), w * 4, h * 4, bytes(rgba))
    return bad

def pass_2(exe, jobs, out, say, tmp, pool, gpu=None):
    """-> (textures that came back damaged, why it failed or None, note or None)"""
    src = os.path.join(tmp, 'src'); os.makedirs(src); page = pages(jobs); name = lambda i: '%04d.png' % i
    todo = [(os.path.join(src, name(i)), [(x, y, (jobs[k][0] + 2 * P) * 2, jobs[k][4]) for k, x, y in p]) for i, p in enumerate(page)]
    say.pool(pool.imap_unordered(write_page, todo), len(todo), .55, .6, 'Preparing pass 2'); n = len(page)
    say(.6, 'Pass 2: testing the graphics card', True); found = cards(exe, say, tmp); what = []
    if gpu is not None: order = [(gpu, dict(found).get(gpu, 'graphics card %d' % gpu))]
    else: order = found[:1] + [c for c in found if c[1] != found[0][1]][:1] or [(None, 'the graphics card')]
    for turn, (card, title) in enumerate(order):
        if turn: say(.6, 'Pass 2: testing ' + title, True)
        dst = os.path.join(tmp, 'dst-%d' % turn); os.makedirs(dst); why = try_card(exe, card, say, tmp)
        if not why:
            done = lambda: len(os.listdir(dst)); say(.6, 'Pass 2: AI', True)
            code, err = ask_ai(exe, card, src, dst, say, lambda: say(.6 + .25 * done() / n, 'Pass 2: AI: page %d of %d' % (done(), n)))
            if LOST.decode() in err: why = 'the graphics card stopped (Vulkan error -4) after %d of %d pages' % (done(), n)
            elif code or done() != n: why = 'Real-ESRGAN failed (%d of %d pages): %s' % (done(), n, last(code, err))
            else:
                new = os.path.join(tmp, 'two'); shutil.rmtree(new, ignore_errors=True); os.makedirs(new)
                work = [(os.path.join(dst, name(i)), new, [(k, x, y, jobs[k]) for k, x, y in p]) for i, p in enumerate(page)]
                bad = sum(say.pool(pool.imap_unordered(finish, work), n, .85, .98, 'Finishing'))
                if bad * 20 > max(len(jobs), 20): why = 'the graphics card returned damaged pictures (%d of %d)' % (bad, len(jobs))
        if not why: break
        what.append((title, why)); print('pass 2 on %s: %s' % (title, why), file=sys.stderr, flush=True)
    else: return 0, '. '.join('%s: %s' % w for w in what) + '. Pass 2 needs a graphics card with Vulkan or Metal', None
    for f in os.listdir(new): os.replace(os.path.join(new, f), os.path.join(out, f))
    say.card = title
    return bad, None, '%s was used, because %s failed: %s' % (title, what[0][0], what[0][1]) if what else None

def head(out):
    try:
        with open(os.path.join(out, 'made.txt'), encoding='utf-8', errors='replace') as f: return f.read(400)
    except OSError: return ''
def is_ours(out): return 'made by crash3_hdpack.py' in head(out)
def untouched(folder):
    """true when the pack is as this tool left it: no other file and no picture newer than made.txt, which is written last"""
    try:
        at = os.stat(os.path.join(folder, 'made.txt')).st_mtime + 2
        return all(e.name.startswith('texupload-') and e.stat().st_mtime <= at for e in os.scandir(os.path.join(folder, IMAGES)))
    except OSError: return False
def write_made(folder, passes, failed=False, gpu=None, card=None):
    with open(os.path.join(folder, 'config.yaml'), 'w') as f: f.write(CONFIG)
    with open(os.path.join(folder, 'made.txt'), 'w') as f:
        f.write('; Crash Bandicoot 3 HD textures, made by crash3_hdpack.py from your own disc\n; version=%d passes=%d%s gpu=%s\n' % (VERSION, passes, ' ai=failed' if failed else '', 'auto' if gpu is None else gpu))
        if card: f.write('; pass 2 on: %s\n' % card)

def build(a, say, tmp, pool):
    """make the pictures in tmp/new; returns (number of passes, why pass 2 is missing or not complete, or None, worth another try)"""
    new = os.path.join(tmp, 'new'); os.makedirs(new); exe = why = None; again = False
    if a.ai:
        try:
            exe = find_ai(a.ai) if a.ai != 'download' else get_ai(a.ai_cache or os.path.join(a.out, 'tools'), say)
            if not exe: sys.exit('no realesrgan-ncnn-vulkan with models/%s-x2.bin in %s' % (MODEL, a.ai))
        except NoAI as e: why = str(e); again = isinstance(e, NoDownload)
    if why and a.launcher and is_ours(a.out): return 0, why, again           # a pass 1 pack is already there
    say(.1, 'Reading the disc', True)
    try: textures = t.textures(t.Disc(a.source), lambda i, n: say(.1 + .1 * i / n, 'Reading the disc: %d of %d archives' % (i, n)))
    except (OSError, ValueError, struct.error) as e: sys.exit(str(e))
    if len(textures) < 1000: sys.exit('only %d textures found: is this Crash Bandicoot 3 - Warped (Europe)?' % len(textures))
    todo = [(k, v, new) for k, v in sorted(textures.items())]
    jobs = dict(say.pool(pool.imap_unordered(one, todo), len(todo), .2, .55 if exe else .98, 'Pass 1: clean-up'))
    if not exe: return 1, why, again
    bad, err, note = pass_2(exe, jobs, new, say, tmp, pool, a.gpu)
    if err: return 1, err, False
    note = [note] if note else []
    if bad: note.append('%d of %d textures came back damaged from the graphics card and keep pass 1' % (bad, len(jobs)))
    return 2, '. '.join(note) or None, False

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('source'); p.add_argument('--out', required=True); p.add_argument('--ai', nargs='?', const='download')
    p.add_argument('--gpu', type=int, help='graphics card for pass 2: 0, 1, 2... (default: the first real one, then another one when that one fails)')
    p.add_argument('--ai-cache', help='where the downloaded Real-ESRGAN is kept (default: <pack dir>/tools)')
    p.add_argument('--launcher', action='store_true', help=argparse.SUPPRESS)
    p.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 2) // 2)); a = p.parse_args(); out = os.path.join(a.out, IMAGES); say = Report(a.launcher)
    if os.path.isdir(out) and os.listdir(out) and not is_ours(a.out): sys.exit(out + ' holds a pack that this tool did not make: choose another folder, or move it away')
    os.makedirs(a.out, exist_ok=True)
    for d in os.listdir(a.out):                       # left by a run that was cut short
        if d.startswith('crash3-hd-'): shutil.rmtree(os.path.join(a.out, d), ignore_errors=True)
    with tempfile.TemporaryDirectory(prefix='crash3-hd-', dir=a.out) as tmp, multiprocessing.Pool(a.jobs) as pool:
        passes, why, again = build(a, say, tmp, pool)
        if why: why = ('Pass 2 left out: ' if passes < 2 else '') + ' '.join(why.split())
        if why and not a.launcher: print(why, file=sys.stderr)
        if passes:
            say(.99, 'Installing the pack', True); new = os.path.join(tmp, 'new')
            if os.path.isdir(out):                    # pictures that the player changed are kept aside
                os.rename(out, os.path.join(tmp, 'old') if untouched(a.out) else os.path.join(a.out, 'your-pictures-%d' % time.time()))
            os.rename(new, out); write_made(a.out, passes, why and passes < 2 and not again, a.gpu, say.card)
    n = len(os.listdir(out)); text = '%d HD textures, %s' % (n, 'pass 1 and pass 2 (AI)' + (' on ' + say.card if say.card else '') if passes == 2 else 'pass 1 only')
    if why: text += '. ' + why[:240]
    with open(os.path.join(a.out, 'status.txt'), 'w') as f: f.write(text + '\n')
    say(1, text, True)

if __name__ == '__main__':
    try: main()
    except KeyboardInterrupt: sys.exit('stopped')
