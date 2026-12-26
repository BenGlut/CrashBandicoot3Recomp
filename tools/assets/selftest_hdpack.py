#!/usr/bin/env python3
"""selftest_hdpack.py: make a small disc image with made-up pictures (no game data), run crash3_hdpack.py on it as the launcher does, and check
the pack. Used by the kit tests. With --ai it also downloads Real-ESRGAN and runs pass 2; without a usable graphics card it must keep pass 1."""
import os, random, re, struct, subprocess, sys, tempfile, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
import crash3_hdpack as tool, crash3_textures as t, dualpass as d
TOOL = os.path.join(here, 'crash3_hdpack.py'); cpp = os.path.join(here, '..', '..', 'mods', 'plugins', 'crash3_hd_textures.cpp')
if os.path.isfile(cpp):
    v = int(re.search(r'kToolVersion = (\d+)', open(cpp, encoding='utf-8').read()).group(1))
    assert v == tool.VERSION, 'kToolVersion (%d) and VERSION (%d) differ: the launcher would make the pack at every start' % (v, tool.VERSION)

PAGE_ID = 0x1234567; CLUT_ROW = 8; rnd = random.Random(1)
u32 = lambda *v: struct.pack('<%dI' % len(v), *v)

def texels():
    """the drawings, as 4-bit values: a ball with nothing around it, a wave that repeats from side to side, and noise"""
    ball = [[(3 if x < 16 else 9) if (x - 15.5) ** 2 + (y - 15.5) ** 2 < 225 else 0 for x in range(32)] for y in range(32)]
    wave = [[1 + abs((x % 16) - 8) for x in range(16)] for y in range(16)]
    noise = [[rnd.randrange(1, 16) for x in range(1024)] for y in range(32)]
    return ball, wave, noise

def page():
    """one texture page: 256 x 128 video memory words, with a palette of 16 greys on row 8"""
    words = [0] * (256 * 128); words[0], words[1] = 0x1234, 1; words[2], words[3] = PAGE_ID & 0xFFFF, PAGE_ID >> 16
    words[CLUT_ROW * 256:CLUT_ROW * 256 + 16] = [0] + [i * 2 * 0x421 for i in range(1, 16)]
    ball, wave, noise = texels()
    def put(X, Y, rows):
        for j, row in enumerate(rows):
            for i, v in enumerate(row): words[(Y + j) * 256 + (X + i) // 4] |= v << (X + i) % 4 * 4
    put(0, 16, ball); put(32, 16, wave); put(64, 16, wave); put(0, 64, noise)
    return struct.pack('<32768H', *words)

def record(X, Y, w, h, index=0):
    """the 12 bytes that describe a texture of the page: (u v clut) (u v page) (u v u v)"""
    u, n = X % 256, X // 256; clut = CLUT_ROW << 6; mode = n | 0x60 | index << 10
    return u32(u | Y << 8 | clut << 16, u + w - 1 | Y << 8 | mode << 16, u | (Y + h - 1) << 8 | (u + w - 1) << 16 | (Y + h - 1) << 24)

def entry(kind, items):
    at = 16 + 4 * (len(items) + 1); offsets = [at]
    for b in items: offsets.append(offsets[-1] + len(b))
    return u32(0x0100FFFF, 1, kind, len(items), *offsets) + b''.join(items)

def archive():
    """a level archive: the page, then a chunk with one entry of each sort that describes textures"""
    header = bytearray(80); struct.pack_into('<I', header, 40, 1); struct.pack_into('<I', header, 44, PAGE_ID)
    model = bytearray(80); struct.pack_into('<I', model, 12, PAGE_ID)
    noise = [record(x, y, 8, 8) for y in (64, 72, 80, 88) for x in range(0, 1024, 4) if x % 256 + 8 <= 256]
    scenery = entry(3, [bytes(header), b'', b'', b'', record(0, 16, 32, 32)])
    models = entry(2, [bytes(model), b'', b'', record(32, 16, 16, 16)])
    script = entry(11, [b''] * 5 + [u32(PAGE_ID) + b'\x80\x80\x80\x2c' + noise[0]])
    ground = entry(17, [u32(0, PAGE_ID) + b''.join(b'\x80\x80\x80\x2c' + r for r in noise), b''])
    water = entry(17, [b'', struct.pack('<HHI', 2, 1, PAGE_ID) + b'\x80\x80\x80\0' + record(64, 16, 16, 16), b''])    # a list, stored opaque
    found = [scenery, models, script, ground, water]; at = 16 + 4 * (len(found) + 1); offsets = [at]
    for e in found: offsets.append(offsets[-1] + len(e))
    chunk = struct.pack('<HHII I', 0x1234, 0, 1, len(found), 0) + u32(*offsets) + b''.join(found)
    assert len(chunk) <= 0x10000
    return page() + chunk.ljust(0x10000, b'\0'), len(noise) + 3

def image(path):
    """a raw disc image with one level archive in the folder S0"""
    data, expected = archive(); sec = {30 + i // 2048: data[i:i + 2048] for i in range(0, len(data), 2048)}
    def item(name, lba, size, folder):
        n = name.encode(); r = struct.pack('<BBIIII7sBBBHHB', 0, 0, lba, 0, size, 0, b'\0' * 7, 2 if folder else 0, 0, 0, 1, 0, len(n)) + n
        r += b'\0' * (len(r) & 1); return bytes([len(r)]) + r[1:]
    def folder(lba, items): sec[lba] = b''.join(item(*i) for i in [('\0', lba, 2048, True), ('\1', 20, 2048, True)] + items)
    folder(20, [('S0', 21, 2048, True)]); folder(21, [('S0000001.NSF;1', 30, len(data), False)])
    sec[16] = b'\1CD001\1\0' + b'\0' * 148 + item('\0', 20, 2048, True)
    head = b'\0' + b'\xff' * 10 + b'\0\0\0\0\2' + bytes(8)        # raw sectors of 2352 bytes, mode 2
    with open(path, 'wb') as f:
        for n in range(30 + len(data) // 2048): f.write(head + sec.get(n, b'').ljust(2048, b'\0') + bytes(280))
    return expected

def launch(disc, out, *more):                          # the launcher keeps stdin open until the player cancels
    return subprocess.Popen([sys.executable, '-I', '-B', TOOL, disc, '--out', out, '--jobs', '2', '--launcher', *more], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

def piles():
    """a window that scrolls over a drawing is described once a position: past the limit the pile becomes the one crop that holds it"""
    slide = [(0, 68 + i, 64, 60 - i) for i in range(48)]; apart = [(128, 0, 16, 16), (136, 0, 16, 16)]
    assert t.whole(slide + apart) == [(0, 68, 64, 60)] + apart, t.whole(slide + apart)
    assert t.whole(slide[:t.PILE]) == sorted(slide[:t.PILE]), 'a pile that the engine can draw was changed'

def main():
    piles()
    with tempfile.TemporaryDirectory() as folder:
        disc = os.path.join(folder, 'disc.bin'); expected = image(disc); found = t.textures(t.Disc(disc))
        assert len(found) == expected and expected >= 1000, 'the reader found %d textures of %d' % (len(found), expected)
        name = lambda X, Y, w: next(n for n in found if '-256x128-%d-%d-%dx%d-' % (X, Y, w, w) in n)
        ball, wave = name(0, 16, 32), name(32, 16, 16)
        assert name(64, 16, 16).startswith('texupload-STP4-'), 'the water of the list is not marked see-through'
        out = os.path.join(folder, 'pack'); t0 = time.time(); p = launch(disc, out, *sys.argv[1:]); lines = p.stdout.read().splitlines()
        assert p.wait(600) == 0 and lines[-1].startswith(b'@1.000 '), lines[-3:]
        made = os.path.join(out, tool.IMAGES); names = sorted(os.listdir(made)); print('whole run: %d pictures, %.1f s, last %r' % (len(names), time.time() - t0, lines[-1]))
        assert names == sorted(found), 'the pictures are not under the names that the reader gives'
        with open(os.path.join(out, 'config.yaml'), encoding='utf-8') as f: assert 'MaxVRAMWriteSplits' in f.read(), 'the pack has lost its setting'
        assert 'version=%d ' % tool.VERSION in tool.head(out) and tool.untouched(out) and os.path.isfile(os.path.join(out, 'status.txt'))
        w, h, c, b = d.read_png(os.path.join(made, ball)); assert (w, h) == (128, 128), 'the picture is not 4 times larger'
        ink = {sum(b[(y * w + x) * c + 3] != 0 for x in range(w)) for y in range(h)}; assert len(ink) > 16, 'the outline of a round picture is not rounded'
        w, h, c, b = d.read_png(os.path.join(made, wave)); drawing = texels()[1]
        for y in range(16):                            # each original texel: the 4 x 4 pixels that replace it keep its grey
            for x in range(16):
                got = sum(b[((y * 4 + j) * w + x * 4 + i) * c] for i in range(4) for j in range(4)) / 16
                want = d.c16(drawing[y][x] * 2 * 0x421)[0]; assert abs(got - want) <= 24, 'a grey changed: %d for %d at %d, %d' % (got, want, x, y)
        try_out = os.path.join(folder, 'cancel'); p = launch(disc, try_out); p.stdout.readline(); t0 = time.time(); p.stdin.close(); p.stdout.read(); rc = p.wait(60)
        rest = os.path.isdir(try_out) and os.listdir(try_out); assert rc != 0 and not rest, 'cancel: rc %d, left behind %r' % (rc, rest); print('cancel: rc %d after %.1f s, nothing left' % (rc, time.time() - t0))
        theirs = os.path.join(folder, 'theirs', tool.IMAGES); os.makedirs(theirs); open(os.path.join(theirs, 'mine.png'), 'w').close()
        p = launch(disc, os.path.dirname(theirs)); p.stdout.read(); assert p.wait(60) != 0 and os.listdir(theirs) == ['mine.png'], 'a pack that the tool did not make was touched'
        extra = os.path.join(made, 'mine.png'); open(extra, 'w').close(); p = launch(disc, out); p.stdout.read()
        assert p.wait(60) == 0 and any(f.startswith('your-pictures-') for f in os.listdir(out)), 'a picture that the player added was not kept aside'
        if '--ai' in sys.argv: assert b'pass 2 (AI)' in lines[-1] or b'Pass 2 left out' in lines[-1], lines[-1]
    print('crash3_hdpack self test: OK')
if __name__ == '__main__': main()
