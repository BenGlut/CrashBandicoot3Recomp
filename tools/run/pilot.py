#!/usr/bin/env python3
"""pilot.py [minutes] [resume]: finish Orient Express by trial, from the memory card save of "route.py save" (game started by run.sh).
It plays short stretches with jumps at random, keeps a save state after each one survived, and after a death loads the last state again;
from a state that only leads to death it goes further back. It ends when the level number changes. Pictures and log: logs/pilot.
This proves that the level can be run to its end by the build. It is not a person playing: say so wherever the result is quoted."""
import json, os, random, runpy, sys, time
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(W, 'tools', 'run'))
from dbg import call, frames, picture
args = [a for a in sys.argv[1:] if a != 'resume']; MINUTES = float(args[0]) if args else 40; RESUME = 'resume' in sys.argv
OUT = f'{W}/logs/pilot'; os.makedirs(OUT, exist_ok=True)
LEVEL, LIVES, ORIENT = 0x80060C1C, 0x800AD42C, 0x0A
POSITION = 0x80065E0C                    # along the ride: goes down as it advances, stops at a fall or a hit (NOTES.md)
B = dict(up=0x10, right=0x20, down=0x40, left=0x80, cross=0x4000)
STRETCH, TRIES, SLOTS = 100, 6, 10
log = open(f'{OUT}/pilot.log', 'a')
def say(*a): print(*a, flush=True); print(*a, file=log, flush=True)
def word(a): return int.from_bytes(bytes.fromhex(call('read_ram', addr=hex(a), len=4)['hex']), 'little')
def lives(): return word(LIVES) >> 8
def dead(full):
    """After a stretch: a life gone, or the ride stopped and a life goes in the next four seconds."""
    if lives() < full: return True
    a = word(POSITION); frames(10)
    if a - word(POSITION) >= 300: return False
    for _ in range(20):
        frames(10)
        if word(LEVEL) != ORIENT: return False
        if lives() < full: return True
    return False
def state(op, slot):
    r = call('savestate', slot=slot, op=op)
    if not r.get('ok'): sys.exit(f'FAILED: state {op} {slot}: {r}')
    end = time.time() + 15
    while True:
        s = call('savestate_status')
        if not s.get('pending'): break
        if time.time() > end: sys.exit(f'FAILED: state {op} {slot} never happened: {s}')
        time.sleep(0.01)
    if not s.get('last_ok'): sys.exit(f'FAILED: state {op} {slot}: {s}')
def hold(names, n):
    mask = sum(B[x] for x in names)
    if mask: call('set_input', port=1, buttons=hex(0xFFFF ^ mask))
    else: call('clear_input')
    frames(n)
def stretch(rng):
    t = 0
    while t < STRETCH:
        steer = rng.choice([[], [], [], [], ['left'], ['right']]) + rng.choice([['up'], ['up'], ['up'], [], ['down']])  # up runs faster
        if rng.random() < 0.45: n = rng.randint(6, 30); hold(['cross'] + steer, n)
        else: n = rng.randint(4, 30); hold(steer, n)
        t += n
        call('clear_input')
slot = lambda depth: depth % SLOTS + 1
if RESUME:
    for _ in range(120):
        try: call('frame'); break
        except (OSError, ValueError): time.sleep(0.5)
    while call('frame')['frame'] < 2900: time.sleep(0.5)
    saved = json.load(open(f'{OUT}/state.json')); depth = saved['depth']; lowest = max(0, depth - SLOTS + 1)
    state('load', slot(depth))
else:
    sys.argv = ['route.py', 'enter']
    try: runpy.run_path(f'{W}/tools/run/route.py', run_name='__main__')
    except SystemExit as e:
        if e.code not in (0, None): raise
    hold(['up'], 220); call('clear_input'); call('write_ram', addr=hex(LIVES + 1), val='0x63'); frames(5)
    depth, lowest = 0, 0; state('save', slot(0))
rng = random.Random(); start = time.time(); best = depth; fails = {}; backs = {}; tries = deaths = 0; full = lives()
say(f'pilot starts: level {word(LEVEL):#x}, lives {full}, depth {depth}')
while word(LEVEL) == ORIENT:
    if time.time() - start > MINUTES * 60: say(f'NOT FINISHED after {MINUTES:g} min: depth {best}, {deaths} deaths'); break
    stretch(rng); tries += 1
    if word(LEVEL) != ORIENT: break
    gone = dead(full)
    if word(LEVEL) != ORIENT: break
    if gone:
        deaths += 1; fails[depth] = fails.get(depth, 0) + 1
        if fails[depth] >= TRIES:                     # this state only leads to death: go back, further each time it happens again
            backs[depth] = backs.get(depth, 0) + 1; fails[depth] = 0
            depth = max(lowest, best - SLOTS + 1, depth - backs[depth])
        state('load', slot(depth)); continue
    depth += 1; state('save', slot(depth)); fails[depth] = 0
    lowest = max(lowest, depth - SLOTS + 1)
    if depth > best:
        best = depth; json.dump(dict(depth=depth), open(f'{OUT}/state.json', 'w'))
        if best % 4 == 0: picture(f'{OUT}/depth-{best:03d}.png'); say(f'{(time.time() - start) / 60:5.1f} min depth {best}, position {word(POSITION)}, {tries} tries, {deaths} deaths')
if word(LEVEL) != ORIENT:
    say(f'LEVEL ENDED: level number {word(LEVEL):#x} after {(time.time() - start) / 60:.1f} min, depth {best}, {tries} tries, {deaths} deaths')
    call('clear_input'); json.dump(dict(depth=best, finished=True), open(f'{OUT}/state.json', 'w'))
    for i in range(6): frames(250); picture(f'{OUT}/after-{i}.png'); say(f'after {i}: level {word(LEVEL):#x}')
miss = call('dispatch_stats'); say('unknown dispatches:', miss); say('interpreter:', json.dumps(call('dirty_ram_stats')))
if miss.get('miss_total') != 0: sys.exit('FAILED: code was called that nobody translated')
