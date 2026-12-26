#!/usr/bin/env python3
"""coverage.py <tag> start|levels [ids in hex]: how many textured draws the HD pack replaces, scene by scene, from the engine's counters.
  tools/run/run.sh build-release tools/run/coverage.py lang0 start                     from power on: intro, title menus, warp room
  tools/run/run.sh build-release tools/run/coverage.py levA levels 0B 0C 0A 0D 0E 0F  each level from the warp room, 1500 VBlanks
lang<n> picks the menus' language: 0 English, 1 Spanish, 2 French, 3 German, 4 Italian. The build's pack must be there and switched on
(Mods page of the launcher). Rows are added to logs/coverage.jsonl: matched and textured draws (the source of docs/hd-coverage.json) and the memory
footprint of the game after the scene; levels asked in one run share one process, so the last footprint is that of the whole series.
One run of all the levels lasts longer than an hour: ask for a few at a time."""
import json, os, runpy, shutil, subprocess, sys, time
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, f'{W}/tools/run')
from dbg import call, frames
TAG, GOAL = sys.argv[1], sys.argv[2]; OUT = f'{W}/logs/coverage.jsonl'
LEVEL, ASK = 0x80060C1C, 0x80060C20
def word(a): return int.from_bytes(bytes.fromhex(call('read_ram', addr=hex(a), len=4)['hex']), 'little')
def count():
    r = call('hd_textures'); return r.get('matched_draws', 0), r.get('draw_queries', 0), r.get('diagnostic', '')
def memory():
    """the game's memory footprint, as macOS counts it (compressed and graphics memory included); '' on another system"""
    if not shutil.which('footprint'): return ''
    pid = subprocess.run(['lsof', '-nP', f'-iTCP:{os.environ.get("PSX_PORT") or 4375}', '-sTCP:LISTEN', '-t'], capture_output=True, text=True).stdout.split()
    best = ''; size = 0.0                                        # a compiler the game started holds the port too: take the largest
    for p in pid:
        out = subprocess.run(['footprint', p], capture_output=True, text=True).stdout
        v = next((l.split('Footprint:')[1].split('(')[0].strip() for l in out.splitlines() if 'Footprint:' in l), '')
        if v:
            n = float(v.split()[0]) * dict(KB=1 / 1024, MB=1, GB=1024)[v.split()[1]]
            if n > size: best, size = v, n
    return best
def note(scene, a, b):
    row = dict(tag=TAG, scene=scene, matched=b[0] - a[0], queries=b[1] - a[1], shown=f'{word(LEVEL):02X}', footprint=memory(), diag=b[2][:80])
    open(OUT, 'a').write(json.dumps(row) + '\n'); print('SCENE', row, flush=True)
def press(mask, n=8, after=20):
    call('set_input', port=1, buttons=hex(0xFFFF ^ mask)); frames(n); call('clear_input'); frames(after)
def wait_level(v, seconds=60):
    end = time.time() + seconds
    while word(LEVEL) != v:
        if time.time() > end: sys.exit(f'FAILED: level {v:#x} never came, the game shows {word(LEVEL):#x}')
        time.sleep(0.2)
for _ in range(120):
    try: call('frame'); break
    except (OSError, ValueError): time.sleep(0.5)
else: sys.exit('FAILED: the debug server never answered')
UP, RIGHT, DOWN, CROSS = 0x10, 0x20, 0x40, 0x4000
if GOAL == 'start':
    wait_level(0x3C, 120)
    while call('frame')['frame'] < 2900: time.sleep(0.5)
    zero = (0, 0, ''); a = count(); note('start and intro', zero, a)
    press(DOWN, 6); press(DOWN, 6)
    for _ in range(int(TAG[-1])): press(RIGHT, 6, 120)
    frames(200); b = count(); note('menus', a, b)
    press(UP, 6); press(UP, 6); press(CROSS)
    call('turbo', enabled=1); wait_level(0x02, 420); call('turbo', enabled=0); frames(100); c = count(); frames(600); note('warp room', c, count())
else:
    saved = sys.argv; sys.argv = ['route.py', 'room']
    try: runpy.run_path(f'{W}/tools/run/route.py', run_name='__main__')
    except SystemExit as e:
        if e.code not in (0, None): raise
    sys.argv = saved; frames(100)
    for level in [int(x, 16) for x in saved[3:]]:
        if word(LEVEL) != 0x02:                        # as in play: a level is entered from a warp room
            call('write_bulk', addr=hex(ASK), hex=(0x02).to_bytes(4, 'little').hex()); wait_level(0x02, 40); frames(300)
        a = count()
        if word(LEVEL) != level:
            r = call('write_bulk', addr=hex(ASK), hex=level.to_bytes(4, 'little').hex())
            if not r.get('ok'): sys.exit(f'FAILED: write: {r}')
        wait_level(level, 40); frames(1500); note(f'level {level:02X}', a, count())
print('COVER OK')
