#!/usr/bin/env python3
"""route.py save|play [minutes] | lang <steps>: drive the running game (port 4375) by the level number in memory. Pictures: logs/route. Exit 0 = seen.
save  title, New Game, the warp room, the Load/Save screen, save the game under the name ABC on the memory card.
enter title, Load Game, the warp room, warp room 1, Orient Express, and stop there (pilot.py goes on).
play  title, Load Game (the save of "save"), the warp room, warp room 1, Orient Express; then rides for <minutes> (3), and measures.
lang  title, LANGUAGE moved <steps> times to the right, New Game, the warp room, one picture of each screen.
The ride is not a clear of the level: it jumps and steers at random, and writes 99 lives in memory so that it never ends in a game over."""
import json, os, random, sys, time
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(W, 'tools', 'run'))
from dbg import call, frames, picture
if len(sys.argv) < 2 or sys.argv[1] not in ('save', 'play', 'enter', 'room', 'lang'): sys.exit(__doc__)
GOAL = sys.argv[1]; MINUTES = float(sys.argv[2]) if len(sys.argv) > 2 else 3
OUT = f'{W}/logs/route'; os.makedirs(OUT, exist_ok=True)
LEVEL, LIVES_HIGH = 0x80060C1C, 0x800AD42D             # NOTES.md, "Memory"
TITLE, HUB, ORIENT = 0x3C, 0x02, 0x0A
B = dict(start=0x8, up=0x10, right=0x20, down=0x40, left=0x80, cross=0x4000)
log = open(f'{OUT}/{GOAL}.log', 'w')
def say(*a): print(*a, flush=True); print(*a, file=log, flush=True)
def lid(): return int.from_bytes(bytes.fromhex(call('read_ram', addr=hex(LEVEL), len=4)['hex']), 'little')
def shot(n): picture(f'{OUT}/{GOAL}-{n}.png'); frames(10)          # the picture is written at the next frame
def saved():                                                     # a save of this disc in the directory of the first memory card
    try: card = open(os.path.join(os.environ.get('PSX_CARDS') or f'{W}/saves-test', 'card1.mcd'), 'rb').read(0x2000)
    except OSError: return False
    return b'BESCES-01420' in card
def fail(why): shot('failed'); sys.exit(f'FAILED: {why} (level {lid():#x}, frame {call("frame")["frame"]})')
def press(name, n=8, after=20):
    call('set_input', port=1, buttons=hex(0xFFFF ^ sum(B[x] for x in name.split('+')))); frames(n); call('clear_input'); frames(after)
def walk(steps):
    for s in steps.split(','):
        name, n = s.split(':'); frames(int(n)) if name == 'wait' else press(name, int(n), 0)
def wait_level(v, seconds):
    end = time.time() + seconds
    while lid() != v:
        if time.time() > end: fail(f'level {v:#x} never came')
        time.sleep(0.5)
for _ in range(120):
    try: call('frame'); break
    except (OSError, ValueError): time.sleep(0.5)
else: sys.exit('FAILED: the debug server never answered')
t0 = time.time()
wait_level(TITLE, 120)
while call('frame')['frame'] < 2900: time.sleep(0.5)             # the menu takes the pad from about frame 2500
shot('title')
if GOAL == 'lang':
    n = int(MINUTES); press('down', 6); press('down', 6)
    for _ in range(n): press('right', 6, 120)
    shot(f'{n}-title'); press('up', 6); press('up', 6); press('cross')
    call('turbo', enabled=1); wait_level(HUB, 420); call('turbo', enabled=0); frames(400); shot(f'{n}-warproom')
    say('ROUTE OK: lang', n)
elif GOAL == 'save':
    press('cross')                                              # New Game
    call('turbo', enabled=1); wait_level(HUB, 420); call('turbo', enabled=0); frames(400)
    say(f'warp room after {time.time() - t0:.0f}s'); shot('warproom')
    if saved(): fail('the memory card already holds a save: this test starts from an empty one')
    walk('left:25,wait:10,up:40,wait:40,left:60,wait:20,up:60,wait:30,wait:900'); shot('loadsave')   # the card is read first: slow
    press('cross', 8, 700); shot('slots'); press('cross', 8, 900); shot('name')
    walk('cross:8,wait:15,right:6,wait:15,cross:8,wait:15,right:6,wait:15,cross:8,wait:15')
    walk('down:6,wait:15,down:6,wait:15,down:6,wait:15,down:6,wait:30'); shot('done'); press('cross', 8, 1200); shot('saved')
    time.sleep(3)
    if not saved(): fail('no save on the memory card')
    say('saved on the memory card; look at logs/route/save-saved.png (ABC)')
else:
    press('down', 6); press('cross', 8, 550); shot('load-screen'); press('cross', 8, 700)
    wait_level(HUB, 60); shot('loaded'); say(f'loaded after {time.time() - t0:.0f}s')
    walk('right:22,wait:10,up:45,wait:30,left:7,wait:10,up:60,wait:40,down:10,left:16,wait:10,up:70,wait:40,up:90,wait:80')
    shot('room1')
    if GOAL == 'room': say('ROUTE OK: room'); sys.exit(0)              # warp room 1, on the pad of Orient Express (the third)
    walk('up:35,up+cross:10,up:20,wait:700'); wait_level(ORIENT, 60); frames(600); shot('level')
    if GOAL == 'enter': say('ROUTE OK: enter'); sys.exit(0)
    print(call('audio_wav', path=f'{OUT}/before-ride.wav'))
    start = time.time(); f_start = call('frame')['frame']; k = 0; slow = []; rng = random.Random(1)
    while time.time() - start < MINUTES * 60:
        call('write_ram', addr=hex(LIVES_HIGH), val='0x63')
        t = time.time(); f = call('frame')['frame']
        if lid() == ORIENT:
            press('up', 220, 0)                                 # mount the tiger
            for _ in range(14):
                steer = rng.choice([None, None, None, 'left', 'right'])
                if steer: press(steer, rng.randint(4, 14), 0)
                press('cross', rng.randint(8, 18), rng.randint(4, 30))
        else: press('up', 60, 30); press('cross', 8, 60)
        k += 1; now = call('frame')['frame']
        if now == f: fail('the game stands still')
        slow.append((now - f) / (time.time() - t))
        if k % 4 == 1:
            p = call('pacer_stats'); p.pop('events', None); a = call('audio_stats')['out']; s = call('dispatch_stats'); shot(f'ride-{k:03d}')
            say(f'{(time.time() - start) / 60:5.1f} min level {lid():#x} VBlanks/s {slow[-1]:.1f} pictures/s {call("perf", window_ms=5000).get("fps")} '
                f'behind {p.get("behind")} underruns {a.get("underruns")} unknown {s.get("miss_total")} interpreted {call("dirty_ram_stats").get("insns_run")}')
    d = time.time() - start
    say(f'PLAYED {d / 60:.1f} min, {(call("frame")["frame"] - f_start) / d:.2f} VBlanks a second on average, slowest block {min(slow):.1f}')
    say('audio', json.dumps(call('audio_stats'))); print(call('audio_wav', path=f'{OUT}/end.wav'))
miss = call('dispatch_stats'); say('unknown dispatches:', miss); say('interpreter:', json.dumps(call('dirty_ram_stats')))
if miss.get('miss_total') != 0: fail('code was called that nobody translated')
say('ROUTE OK:', GOAL)
