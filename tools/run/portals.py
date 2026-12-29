#!/usr/bin/env python3
"""portals.py <minutes per level> <level in hex>...: play with Crash obeying. Each level is entered through a pad of warp room 1 (the walk of
search.py, PAD=1: the level the pad asks for is replaced), then random moves. When the level is left (game over, or an end), it is entered
again. Each minute, to logs/portals.jsonl: speed, share of textured draws the HD pack replaced, sound gaps, frame times, memory, and how far
the camera went. Needs a memory card with a save (route.py save) and PSX_X_DEBUG_PAUSE=1.
  RES=960 PSX_X_DEBUG_PAUSE=1 tools/run/run.sh build-release tools/run/portals.py 5 0B 0E 0A
A level counts as played only if the camera moved. Speeds count only with a window, on a computer doing nothing else."""
import json, os, random, runpy, subprocess, sys, time
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, f'{W}/tools/run')
from dbg import call, frames, picture
MINUTES, LEVELS = float(sys.argv[1]), [int(x, 16) for x in sys.argv[2:]]; OUT = f'{W}/logs'
B = dict(up=0x10, right=0x20, down=0x40, left=0x80, cross=0x4000, square=0x8000)
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout
def word(a): return int.from_bytes(bytes.fromhex(call('read_ram', addr=hex(a), len=4)['hex']), 'little')
def level(): return word(0x80060C1C)
def camera(): return tuple(v - (1 << 32) if v >> 31 else v for v in (word(0x80065E04), word(0x80065E08), word(0x80065E0C)))
def press(names, n, after):
    call('set_input', port=1, buttons=hex(0xFFFF ^ sum(B[x] for x in names.split('+')))); frames(n); call('clear_input'); frames(after)
def state(op, slot):
    if not call('savestate', slot=slot, op=op).get('ok'): sys.exit(f'FAILED: state {op} {slot}')
    end = time.time() + 15
    while call('savestate_status').get('pending'):
        if time.time() > end: sys.exit(f'FAILED: state {op} {slot} never happened')
        time.sleep(0.01)
    if not call('savestate_status').get('last_ok'): sys.exit(f'FAILED: state {op} {slot}')
def sound():                                                # gaps so far; seconds of sound the device took; seconds the game made heard
    a = call('audio_stats'); t = {x.get('name'): x for x in a.get('taps', [])}
    s = lambda n, k: t.get(n, {}).get(k, 0) / (t.get(n, {}).get('rate') or 44100)
    return a.get('out', {}).get('underruns', 0), s('host', 'frames'), s('spu_out', 'audible')
def enter(want):
    state('load', 11); frames(30)
    call('pause'); time.sleep(0.3); idle = word(0x80060C20); asked = False
    for buttons, n in ((B['up'], 35), (B['up'] | B['cross'], 10), (B['up'], 20), (0, 6000)):   # 0x3A, the warp, comes before 0x0A
        for _ in range(n):
            r = call('step', frames=1, wait=True, port=1, buttons=hex(0xFFFF ^ buttons))
            if not r.get('ok'): sys.exit(f'FAILED: step: {r}')
            if word(0x80060C20) == 0x0A and idle != 0x0A:
                call('write_bulk', addr='0x80060c20', hex=want.to_bytes(4, 'little').hex()); asked = True; break
        if asked: break
    call('continue'); call('clear_input')
    if not asked: sys.exit(f'FAILED: the game never asked for Orient Express (asked was {idle:#x})')
    end = time.time() + 60
    while level() != want:
        if time.time() > end: sys.exit(f'FAILED: level {want:#x} never came, the game shows {level():#x}')
        time.sleep(0.2)
    frames(500)
saved = sys.argv; sys.argv = ['route.py', 'room']
try: runpy.run_path(f'{W}/tools/run/route.py', run_name='__main__')
except SystemExit as e:
    if e.code not in (0, None): raise
sys.argv = saved; frames(100); state('save', 11)
p = sh('lsof', '-nP', f'-iTCP:{os.environ.get("PSX_PORT", "4375")}', '-sTCP:LISTEN', '-t').split()[0]
rng = random.Random(1); total_gaps = 0; total_host = total_heard = total_ran = 0; summary = []
for want in LEVELS:
    enter(want); picture(f'{OUT}/portal-{want:02X}-start.png'); frames(10)
    origin = camera(); furthest = 0; entries = 1; minute = 0
    hd_first = call('hd_textures'); start = time.time(); gaps0, host0, heard0 = sound(); call('perf', reset=1)
    f0, t0, h0 = call('frame')['frame'], time.time(), hd_first
    while time.time() - start < MINUTES * 60:
        if level() != want:
            g = sound(); total_gaps += g[0] - gaps0; total_host += g[1] - host0; total_heard += g[2] - heard0; total_ran += time.time() - t0
            print('PORTAL left', f'{want:02X}', 'the game shows', f'{level():02X}', flush=True)
            enter(want); entries += 1; origin = camera(); gaps0, host0, heard0 = sound(); f0, t0, h0 = call('frame')['frame'], time.time(), call('hd_textures')
        way = rng.choice(['up'] * 6 + ['left', 'right', 'down', 'up+left', 'up+right'])
        press(way, rng.randint(10, 40), 0)
        press(way + '+' + rng.choice(['cross', 'square']), rng.randint(6, 16), rng.randint(4, 30))
        furthest = max(furthest, sum(abs(a - b) for a, b in zip(camera(), origin)))
        if time.time() - start >= (minute + 1) * 60:
            minute += 1; f1, t1 = call('frame')['frame'], time.time(); h1 = call('hd_textures'); v = call('perf', window_ms=30000, reset=0)
            foot = [l.strip() for l in sh('footprint', p).splitlines() if 'Footprint:' in l]
            q = h1.get('draw_queries', 0) - h0.get('draw_queries', 0); d = h1.get('applied_draws', 0) - h0.get('applied_draws', 0)
            row = dict(level=f'{want:02X}', minute=minute, vblanks_per_s=round((f1 - f0) / max(t1 - t0, 1e-3), 2), hd=round(100 * d / max(q, 1), 2),
                       queries=q, gaps=sound()[0] - gaps0, p95_us=v.get('p95_us'), furthest=furthest,
                       footprint=foot[0].split('Footprint:')[1].split('(')[0].strip() if foot else '?')
            open(f'{OUT}/portals.jsonl', 'a').write(json.dumps(row) + '\n'); print('PORTAL', row, flush=True)
    g = sound(); total_gaps += g[0] - gaps0; total_host += g[1] - host0; total_heard += g[2] - heard0; total_ran += time.time() - t0
    h = call('hd_textures'); q = h.get('draw_queries', 0) - hd_first.get('draw_queries', 0); d = h.get('applied_draws', 0) - hd_first.get('applied_draws', 0)
    picture(f'{OUT}/portal-{want:02X}-end.png'); frames(10)
    line = f'PORTAL level {want:02X}: {MINUTES:g} min, entered {entries} times, camera moved {furthest}, HD {d} of {q} textured draws ({100 * d / max(q, 1):.2f} %)'
    summary.append(line); print(line, flush=True)
print('\n'.join(summary))
print('PORTAL mods', call('mod_counters'), flush=True)
print(f'PORTAL sound: the device took {total_host:.0f} s of sound in {total_ran:.0f} s of play, {total_heard:.0f} s audible, {total_gaps} gaps')
if total_host < 0.9 * total_ran or total_heard <= 0: sys.exit('FAILED: the sound was not taken, the gap count says nothing')
print('PORTALS OK')
