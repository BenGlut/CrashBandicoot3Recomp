#!/usr/bin/env python3
"""soak.py <tag> <minutes> <arena minutes>: a long run as a player goes: <arena minutes> idle in boss arena 04 (entered again when the boss
wins), then two minutes of random moves in each level of a list, every one entered from the warp room. Each minute, to logs/soak.jsonl: speed,
frame times, sound underruns, memory, share of textured draws the HD pack replaced. Needs a save that has the warp room (tools/run/route.py).
  RES=960 PSX_PORT=4850 PSX_CARDS=<folder> tools/run/run.sh build-release tools/run/soak.py mytag 30 8
A sound gap counts only if the sound device took the sound: its own count ("host") is checked against the length of the run. SOAK_NO_MEM=1
skips the memory reading, for a run that measures sound alone.
Speeds count only with a window, on a computer doing nothing else."""
import json, os, random, runpy, subprocess, sys, time
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, f'{W}/tools/run')
from dbg import call, frames, picture
TAG, MINUTES, FIRST = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); OUT = f'{W}/logs'
ROUND = [0x0B, 0x0A, 0x0E, 0x14, 0x19, 0x17, 0x1C, 0x06, 0x03, 0x0D, 0x18]
B = dict(up=0x10, right=0x20, down=0x40, left=0x80, cross=0x4000, square=0x8000)
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout
def word(a): return int.from_bytes(bytes.fromhex(call('read_ram', addr=hex(a), len=4)['hex']), 'little')
def level(): return word(0x80060C1C)
def memory(p):
    foot = [l.strip() for l in sh('footprint', p).splitlines() if 'Footprint:' in l]
    return int(sh('ps', '-o', 'rss=', '-p', p).strip() or 0) // 1024, foot[0].split('Footprint:')[1].split('(')[0].strip() if foot else '?'
def sound():                                                # gaps so far; seconds of sound the device took; seconds the game made heard
    a = call('audio_stats'); t = {x.get('name'): x for x in a.get('taps', [])}
    s = lambda n, k: t.get(n, {}).get(k, 0) / (t.get(n, {}).get('rate') or 44100)   # "host" is after the volume, "spu_out" before it
    return a.get('out', {}).get('underruns', 0), s('host', 'frames'), s('spu_out', 'audible')
def press(names, n, after):
    call('set_input', port=1, buttons=hex(0xFFFF ^ sum(B[x] for x in names.split('+')))); frames(n); call('clear_input'); frames(after)
def stuck(why):                                             # what the game shows and whether it still draws
    a = call('hd_textures'); f = call('frame')['frame']; frames(100); b = call('hd_textures')
    print('STUCK', why, 'level', f'{level():02X}', 'VBlank', f, 'textured draws in 100 VBlanks:', b.get('draw_queries', 0) - a.get('draw_queries', 0), flush=True)
    picture(f'{OUT}/stuck-{f}.png'); frames(10)
def ask(want):
    for attempt in range(8):                                # the game ignores a request made during a transition
        call('write_bulk', addr=hex(0x80060C20), hex=want.to_bytes(4, 'little').hex()); end = time.time() + 5
        while level() != want and time.time() < end: time.sleep(0.2)
        if level() == want: return
        if attempt == 0: stuck(f'asking {want:02X}')
    sys.exit(f'FAILED: level {want:02X} never came, the game shows {level():02X}')
seen = {}                                                    # one picture of each place the game says it is in
def enter(want):
    if level() != 0x02: ask(0x02); frames(300)
    ask(want); frames(100)
    if want not in seen:
        frames(500)
        if level() != want: sys.exit(f'FAILED: level {want:02X} asked, the game shows {level():02X}')
        seen[want] = f'{OUT}/soak-{TAG}-level-{level():02X}.png'; picture(seen[want]); frames(10)
saved = sys.argv; sys.argv = ['route.py', 'room']
try: runpy.run_path(f'{W}/tools/run/route.py', run_name='__main__')
except SystemExit as e:
    if e.code not in (0, None): raise
sys.argv = saved; frames(100)
p = sh('lsof', '-nP', f'-iTCP:{os.environ.get("PSX_PORT", "4375")}', '-sTCP:LISTEN', '-t').split()[0]
rng = random.Random(1); enter(0x04); frames(500)
start = time.time(); minute = 0; turn = -1; left = 0; f0, t0 = call('frame')['frame'], time.time(); h0 = call('hd_textures'); call('perf', reset=1)
gaps, host0, heard0 = sound(); gaps0 = gaps; checked = time.time()
while time.time() - start < MINUTES * 60:
    spent = (time.time() - start) / 60
    if spent < FIRST:                                      # idle: the boss fights alone
        if level() != 0x04: left += 1; enter(0x04)
        frames(50)
    else:
        want = int((spent - FIRST) / 2)
        if want != turn: turn = want; enter(ROUND[turn % len(ROUND)])
        call('write_ram', addr=hex(0x800AD42D), val='0x63')
        steer = rng.choice([None, 'left', 'right', 'up', 'down'])
        if steer: press(steer, rng.randint(10, 40), 0)
        press(rng.choice(['cross', 'square']), rng.randint(6, 16), rng.randint(6, 40))
    if time.time() - checked >= 5:
        checked = time.time(); g = sound()[0]
        if g > gaps: print('SOAK GAP', time.strftime('%H:%M:%S'), f'level {level():02X}', f'{g - gaps} more, at {time.time() - start:.0f} s', flush=True); gaps = g
    if time.time() - start >= (minute + 1) * 60:
        minute += 1; f1, t1 = call('frame')['frame'], time.time(); h1 = call('hd_textures'); v = call('perf', window_ms=30000, reset=0)
        rss, foot = (0, '-') if os.environ.get('SOAK_NO_MEM') else memory(p); q = h1.get('draw_queries', 0) - h0.get('draw_queries', 0); d = h1.get('applied_draws', 0) - h0.get('applied_draws', 0)
        row = dict(tag=TAG, minute=minute, level=f'{level():02X}', vblanks_per_s=round((f1 - f0) / (t1 - t0), 2), hd=round(100 * d / max(q, 1), 1), queries=q,
                   mean_us=v.get('mean_us'), p95_us=v.get('p95_us'), p99_us=v.get('p99_us'), hitches=v.get('hitches'),
                   underruns=sound()[0], host_s=round(sound()[1] - host0, 1), rss_mb=rss, footprint=foot, left_arena=left)
        open(f'{OUT}/soak.jsonl', 'a').write(json.dumps(row) + '\n'); print('SOAK', row, flush=True)
        if q == 0: stuck('no textured draw in the last minute')
        f0, t0, h0 = f1, t1, h1
picture(f'{OUT}/{TAG}-end.png'); frames(20)
print('SOAK levels seen', ' '.join(f'{x:02X}' for x in seen))
if len({open(x, 'rb').read() for x in seen.values()}) != len(seen): sys.exit('FAILED: two levels gave the same picture')
g, host, heard = sound(); ran = time.time() - start
print(f'SOAK sound: the device took {host - host0:.0f} s of sound in {ran:.0f} s, the game made {heard - heard0:.0f} s of audible sound, {g - gaps0} gaps')
if host - host0 < 0.9 * ran or heard - heard0 <= 0: sys.exit('FAILED: the sound was not taken, the gap count says nothing')
print('SOAK OK')
