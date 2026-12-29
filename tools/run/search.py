#!/usr/bin/env python3
"""search.py <out folder> <seconds>: through a level of warp room 1 by trial, in the running game (PSX_PORT): Toad Village, or the level whose number LEVEL gives
(0xE: Under Pressure, WAY=right for its swimming to the right). From the title it enters the level (the memory card must hold a save, see route.py), then keeps stretches of 50 pictures that reach new ground and retries the others from a save
state. It writes inputs.json and stops at <seconds> of play. FINISH=1: go on until the level is left (finish.json, state of slot 10);
RESUME=1 goes on from that slot. LIMIT=<seconds> stops a FINISH run (2200). The result is not repeated exactly in one run without states.
PAD=1: any level of warp room 1: walk into the pad of Orient Express and, the frame the game asks for that level, ask for LEVEL instead, so
that Crash starts the level as through its own pad (needs the card with a save; PSX_X_DEBUG_PAUSE=1). A level asked by its number without
a pad shows its start and takes no order.
Run: tools/heavy_lock.sh crash3-search env FINISH=1 tools/run/run.sh build-release tools/run/search.py logs/finish 0"""
import json, os, random, runpy, sys, time
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, f'{W}/tools/run')
from dbg import call, frames, picture
OUT, SECONDS = os.path.abspath(sys.argv[1]), float(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
TARGET, WAY = int(os.environ.get('LEVEL', '0xB'), 0), os.environ.get('WAY', 'up')   # the level's number (NOTES.md) and where it goes
B = dict(up=0x10, right=0x20, down=0x40, left=0x80, cross=0x4000, square=0x8000)
def word(a): return int.from_bytes(bytes.fromhex(call('read_ram', addr=hex(a), len=4)['hex']), 'little')
def z(): v = word(0x80065E0C); return v - (1 << 32) if v >> 31 else v
def lid(): return word(0x80060C1C)
def camera(): return tuple(v - (1 << 32) if v >> 31 else v for v in (word(0x80065E04), word(0x80065E08), word(0x80065E0C)))
def far(q, places): return all(sum(abs(a - b) for a, b in zip(q, p)) >= STEP for trail in places for p in trail)
STEP = int(os.environ.get('STEP', 150))                     # the camera's way a stretch must add
FINISH = os.environ.get('FINISH') == '1'                    # go on until the level is left, however long that is
def state(op, slot):
    if not call('savestate', slot=slot, op=op).get('ok'): sys.exit(f'FAILED: state {op} {slot}')
    end = time.time() + 15
    while call('savestate_status').get('pending'):
        if time.time() > end: sys.exit(f'FAILED: state {op} {slot} never happened')
        time.sleep(0.01)
    if not call('savestate_status').get('last_ok'): sys.exit(f'FAILED: state {op} {slot}')
def exactly(steps, trail=None):
    """Play [[names, frames], ...] frame by frame; where the camera passes goes into trail."""
    call('clear_input'); call('input_route_clear')
    for names, n in steps:
        call('input_route_append', frames=n, buttons=0xFFFF ^ sum(B[x] for x in names.split('+') if x))
    call('input_route_start', port=1)
    while call('input_route_status').get('active'):
        if trail is not None: trail.append(camera())
        time.sleep(0.02)
def play(text): exactly([['' if s.split(':')[0] == 'wait' else s.split(':')[0], int(s.split(':')[1])] for s in text.split(',')])
def enter_pad():
    saved = sys.argv; sys.argv = ['route.py', 'room']
    try: runpy.run_path(f'{W}/tools/run/route.py', run_name='__main__')
    except SystemExit as e:
        if e.code not in (0, None): raise
    sys.argv = saved; frames(100)
    call('pause'); time.sleep(0.3)
    idle = word(0x80060C20); seen = None; asked = False
    for buttons, n in ((B['up'], 35), (B['up'] | B['cross'], 10), (B['up'], 20), (0, 6000)):   # 0x3A, the warp, comes before 0x0A
        for _ in range(n):
            r = call('step', frames=1, wait=True, port=1, buttons=hex(0xFFFF ^ buttons))
            if not r.get('ok'): sys.exit(f'FAILED: step: {r}')
            now = (word(0x80060C20), lid())
            if now != seen: seen = now; print(f'pad walk: asked {now[0]:#x}, level {now[1]:#x}', flush=True)
            if now[0] == 0x0A and idle != 0x0A:
                call('write_bulk', addr='0x80060c20', hex=TARGET.to_bytes(4, 'little').hex()); asked = True; break
        if asked: break
    call('continue'); call('clear_input')
    if not asked: picture(f'{OUT}/pad-failed.png'); frames(10); sys.exit(f'FAILED: the game never asked for Orient Express (asked was {idle:#x})')
    end = time.time() + 60
    while lid() != TARGET:
        if time.time() > end: sys.exit(f'FAILED: level {TARGET:#x} never came, the game shows {lid():#x}')
        time.sleep(0.2)
    frames(500); picture(f'{OUT}/start.png'); frames(10); state('save', 9)
    was = camera()
    for i in range(6):
        play(f'{WAY}:50'); print(f'holding {WAY}, {(i + 1) * 50} frames: camera {camera()}', flush=True)
    picture(f'{OUT}/held.png'); frames(10)
    if camera() == was: sys.exit('FAILED: the camera never moved: Crash takes no order or goes nowhere')
    state('load', 9); frames(10)
def enter():
    # the warp room, then the first pad: which pad a walk ends on is found by trial
    saved = sys.argv; sys.argv = ['route.py', 'room']
    try: runpy.run_path(f'{W}/tools/run/route.py', run_name='__main__')
    except SystemExit as e:
        if e.code not in (0, None): raise
    frames(100); state('save', 11)
    for a, b, c in [(x, y, q) for y in (7, 6, 8, 5, 9) for x in (8, 6, 10) for q in (10, 8, 12)]:
        state('load', 11); frames(10)
        play(f'left:12,wait:30,down:6,wait:40,left:8,wait:40,left:8,wait:40,up:4,wait:40,left:{a},wait:40,up:{b},wait:20,right:{c},wait:40,'
             'up:30,up+cross:10,up:20,wait:120,right+cross:24,wait:60')
        end = time.time() + 40
        while lid() in (0x02, 0x3A) and time.time() < end:
            if lid() == 0x02 and time.time() > end - 28: break
            time.sleep(0.5)
        print(f'walk {a},{b},{c}: level {lid():#x}', flush=True)
        if lid() == TARGET: break
    else: sys.exit(f'FAILED: no walk led into level {TARGET:#x}')
    frames(500); picture(f'{OUT}/start.png'); frames(10); state('save', 9)
RESUME = os.environ.get('RESUME') == '1'                    # go on from the state of slot 10 that a FINISH run left
if RESUME:
    end = time.time() + 300
    while lid() != 0x3C or call('frame')['frame'] < 2900:
        if time.time() > end: sys.exit('FAILED: no title')
        time.sleep(1)
    state('load', 10); frames(30); picture(f'{OUT}/resumed.png'); frames(10); state('save', 9)
elif os.environ.get('PAD') == '1': enter_pad()
else: enter()
def stretch(rng, failed):
    steps, t = [], 0
    if WAY != 'up' and failed >= 3 and rng.random() < 0.5:   # a barrier that opens and closes: the right moment is waited for
        t = rng.randint(10, 120); steps.append(['', t]); t = 0
    while t < 50:
        way = rng.choice(['up'] * 9 + ['up+left', 'up+right', 'left', 'right'] if WAY == 'up' else ['right'] * 9 + ['up+right', 'down+right', 'up', 'down', '', '', '']); r = rng.random()
        if r < 0.3: names, n = way + '+cross', rng.randint(10, 24)
        elif r < 0.45: steps.append([way + '+square', 4]); names, n = way, 12; t += 4
        else: names, n = way, rng.randint(8, 24)
        n = min(n, max(50 - t, 4)); steps.append([names, n]); t += n
    return steps
rng = random.Random(3); chosen = []; fails = {}; backs = {}; start = time.time(); deaths = 0
need = int(SECONDS * 50); lowest = 0; total = lambda: sum(n for part in chosen for _, n in part[0])
state('save', 0)
places = [[camera()]]           # where the camera has been, a list for each stretch kept
while FINISH or total() < need:
    if time.time() - start > (int(os.environ.get('LIMIT', 2200)) if FINISH else 1500): sys.exit(f'FAILED: only {total()} frames of play found before the time limit ({deaths} falls)')
    k = len(chosen); was = z(); trail = []; part = stretch(rng, fails.get(k, 0) + 8 * backs.get(k, 0)); exactly(part, trail)
    back = WAY == 'up' and z() > was + 300                   # the camera jumped back: Crash fell and started again
    bad = lid() != TARGET or back or (not far(camera(), places) if FINISH else was - z() < 150)
    if FINISH and bad and not back:                  # standing still may be the end of the level: give it the time to leave
        frames(150)
        if lid() not in (TARGET, 0x3B):               # 0x3B is "Continue?": no life left, not an end
            chosen.append([part + [['', 150]], z()]); frames(200); picture(f'{OUT}/ended.png'); frames(10)
            json.dump(dict(steps=[s for p, _ in chosen for s in p], z=[q for _, q in chosen]), open(f'{OUT}/finish.json', 'w'))
            state('save', 10); print(f'LEVEL LEFT: level {lid():#x} after {total()} frames, {deaths} falls', flush=True)
            call('clear_input')
            for i in range(6): frames(250); picture(f'{OUT}/after-{i}.png'); frames(10); print(f'after {i}: level {lid():#x}', flush=True)
            break
    if bad:
        deaths += back; fails[k] = fails.get(k, 0) + 1
        if fails[k] >= 8:
            backs[k] = backs.get(k, 0) + 1; fails[k] = 0
            keep = max(lowest, k - min(backs[k], 8)); del chosen[keep:]; del places[keep + 1:]
        state('load', len(chosen) % 9); continue
    places.append((trail if WAY != 'up' else []) + [camera()]); chosen.append([part, z()]); state('save', len(chosen) % 9); lowest = max(lowest, len(chosen) - 8)
    if FINISH and len(chosen) % 10 == 0: state('save', 10); picture(f'{OUT}/at-{len(chosen) // 10:02d}.png'); frames(2)
    if len(chosen) % 5 == 0:
        print(f'{total()} frames, camera {camera()}, {deaths} falls, {(time.time() - start) / 60:.1f} min', flush=True)
        if not FINISH: json.dump(dict(steps=[s for p, _ in chosen for s in p], z=[q for _, q in chosen]), open(f'{OUT}/inputs.json', 'w'))
if not FINISH: json.dump(dict(steps=[s for p, _ in chosen for s in p], z=[q for _, q in chosen]), open(f'{OUT}/inputs.json', 'w'))
picture(f'{OUT}/end.png'); frames(10)
print(f'FOUND {total()} frames, z {z()}, {deaths} falls')
