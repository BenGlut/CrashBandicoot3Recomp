#!/usr/bin/env python3
"""Static study of a PS1 game's code (step 3 of a port). Reads extracted files only. Run with python3 -I.

  exes  FILE...              code signs of each file (returns, stack frames) and interesting strings
  base  FILE                 load address of a raw overlay, voted by its own jal targets
  dis   FILE ADDR [N]        disassemble N words at ADDR (a PS-X EXE knows its address; else add --base)
  refs  FILE ADDR...         instructions that call, jump to or build the address ADDR
  calls FILE                 BIOS A0/B0/C0 calls made by the file, with their names when known
"""
import collections, re, struct, sys

R = 'zero at v0 v1 a0 a1 a2 a3 t0 t1 t2 t3 t4 t5 t6 t7 s0 s1 s2 s3 s4 s5 s6 s7 t8 t9 k0 k1 gp sp fp ra'.split()
I = {4: 'beq', 5: 'bne', 6: 'blez', 7: 'bgtz', 8: 'addi', 9: 'addiu', 10: 'slti', 11: 'sltiu', 12: 'andi', 13: 'ori', 14: 'xori',
     15: 'lui', 32: 'lb', 33: 'lh', 34: 'lwl', 35: 'lw', 36: 'lbu', 37: 'lhu', 38: 'lwr', 40: 'sb', 41: 'sh', 42: 'swl', 43: 'sw',
     46: 'swr', 50: 'lwc2', 58: 'swc2'}
F = {0: 'sll', 2: 'srl', 3: 'sra', 4: 'sllv', 6: 'srlv', 7: 'srav', 8: 'jr', 9: 'jalr', 12: 'syscall', 13: 'break', 16: 'mfhi',
     17: 'mthi', 18: 'mflo', 19: 'mtlo', 24: 'mult', 25: 'multu', 26: 'div', 27: 'divu', 32: 'add', 33: 'addu', 34: 'sub',
     35: 'subu', 36: 'and', 37: 'or', 38: 'xor', 39: 'nor', 42: 'slt', 43: 'sltu'}
BIOS = {('A', 0x42): 'Load', ('A', 0x43): 'Exec', ('A', 0x51): 'LoadExec', ('A', 0x39): 'InitHeap', ('A', 0x44): 'FlushCache',
        ('B', 0x07): 'DeliverEvent', ('B', 0x08): 'OpenEvent', ('B', 0x0b): 'TestEvent', ('B', 0x0c): 'EnableEvent',
        ('B', 0x12): 'InitPad', ('B', 0x13): 'StartPad', ('B', 0x4a): 'InitCard', ('B', 0x4b): 'StartCard', ('B', 0x56): 'GetC0Table',
        ('B', 0x57): 'GetB0Table', ('C', 0x02): 'SysEnqIntRP', ('C', 0x0a): 'ChangeClearRCnt', ('B', 0x17): 'ReturnFromException',
        ('B', 0x18): 'ResetEntryInt', ('B', 0x19): 'HookEntryInt', ('B', 0x5b): 'ChangeClearPad', ('B', 0x32): 'open', ('B', 0x34): 'read'}

def load(path, base=None):
    d = open(path, 'rb').read()
    if d[:8] == b'PS-X EXE':
        h = struct.unpack_from('<2048s', d)[0]
        base = struct.unpack_from('<I', h, 24)[0]; d = d[2048:]
    w = struct.unpack('<%dI' % (len(d) // 4), d[:len(d) // 4 * 4])
    return d, w, base

def sx(v): return v - 0x10000 if v & 0x8000 else v

def dis(x, pc):
    op, rs, rt, rd, sa, fn, im = x >> 26, x >> 21 & 31, x >> 16 & 31, x >> 11 & 31, x >> 6 & 31, x & 63, x & 0xffff
    if x == 0: return 'nop'
    if op == 0:
        n = F.get(fn, f'?f{fn}')
        if fn in (0, 2, 3): return f'{n} {R[rd]},{R[rt]},{sa}'
        if fn == 8: return f'jr {R[rs]}'
        if fn == 9: return f'jalr {R[rd]},{R[rs]}'
        if fn in (16, 18): return f'{n} {R[rd]}'
        if fn in (24, 25, 26, 27): return f'{n} {R[rs]},{R[rt]}'
        return f'{n} {R[rd]},{R[rs]},{R[rt]}'
    if op == 1: return f"{'bgez' if rt & 1 else 'bltz'} {R[rs]},{pc + 4 + sx(im) * 4:#x}"
    if op in (2, 3): return f"{'j' if op == 2 else 'jal'} {(pc & 0xf0000000) | (x & 0x3ffffff) << 2:#x}"
    if op == 16: return f"{'mtc0' if rs == 4 else 'mfc0' if rs == 0 else 'cop0'} {R[rt]},{rd}"
    if op == 18: return f'gte {x & 0x1ffffff:#x}' if rs & 16 else f"{ {0: 'mfc2', 2: 'cfc2', 4: 'mtc2', 6: 'ctc2'}.get(rs, 'cop2')} {R[rt]},{rd}"
    n = I.get(op, f'?op{op}')
    if op in (4, 5): return f'{n} {R[rs]},{R[rt]},{pc + 4 + sx(im) * 4:#x}'
    if op in (6, 7): return f'{n} {R[rs]},{pc + 4 + sx(im) * 4:#x}'
    if op == 15: return f'lui {R[rt]},{im:#x}'
    if op >= 32: return f'{n} {R[rt]},{sx(im):#x}({R[rs]})'
    return f'{n} {R[rt]},{R[rs]},{sx(im) if op < 12 else im:#x}'

def built(w, base):
    """(address of the instruction, value) for every lui + addiu/ori/load/store pair, followed for a few words."""
    for i, x in enumerate(w):
        if x >> 26 != 15: continue
        reg, hi = x >> 16 & 31, (x & 0xffff) << 16
        for j in range(i + 1, min(i + 12, len(w))):
            y = w[j]; op = y >> 26
            if y >> 21 & 31 == reg and op in (9, 13, 32, 33, 35, 36, 37, 40, 41, 43):
                yield base + j * 4, (hi | y & 0xffff) if op == 13 else (hi + sx(y & 0xffff)) & 0xffffffff
                if y >> 16 & 31 == reg and op != 43: break
            elif op == 15 and y >> 16 & 31 == reg: break

def main(a):
    base = None
    if '--base' in a: i = a.index('--base'); base = int(a[i + 1], 0); del a[i:i + 2]
    cmd, args = a[0], a[1:]
    if cmd == 'exes':
        for f in args:
            d, w, b = load(f, base)
            print(f, f'bytes={len(d)} returns={w.count(0x03e00008)} stack_frames={sum(1 for x in w if x >> 16 == 0x27bd and x & 0x8000)}')
            hits = [s.decode() for s in re.findall(rb'[ -~]{4,}', d) if re.search(rb'(?i)cdrom:|\\|\.(nsf|nsd|bin|exe|str|wad)|bu\d\d:|BESCES|BASCUS', s)]
            print('   ', hits[:20])
        return
    d, w, b = load(args[0], base)
    if cmd == 'base':
        pro = [i * 4 for i, x in enumerate(w) if x >> 16 == 0x27bd and x & 0x8000]
        jals = {0x80000000 | (x & 0x3ffffff) << 2 for x in w if x >> 26 == 3}
        vote = collections.Counter(t - p for t in jals for p in pro if 0x80010000 <= t - p < 0x80200000)
        for v, n in vote.most_common(3): print(f'base {v:#x}: {n} jal targets on a function start (of {len(pro)} functions)')
    elif cmd == 'dis':
        at = int(args[1], 0)
        for i in range(int(args[2], 0) if len(args) > 2 else 40):
            k = (at - b) // 4 + i
            if 0 <= k < len(w): print(f'{at + i * 4:08x}  {w[k]:08x}  {dis(w[k], at + i * 4)}')
    elif cmd == 'refs':
        want = [int(v, 0) for v in args[1:]]; vals = list(built(w, b))
        for t in want:
            hit = [b + i * 4 for i, x in enumerate(w) if (x >> 26 in (2, 3) and (0x80000000 | (x & 0x3ffffff) << 2) == t) or x == t]
            hit += [p for p, v in vals if v == t]
            print(f'{t:#x}:', ' '.join(f'{p:#x}' for p in sorted(set(hit))) or 'none')
    elif cmd == 'calls':
        seen = collections.defaultdict(list)
        for i, x in enumerate(w[:-1]):
            if x >> 16 == 0x240a and (x & 0xffff) in (0xa0, 0xb0, 0xc0):  # li t2,0xA0 / jr t2 / li t1,n
                t = 'ABC'[(x & 0xffff) // 16 - 10]
                for y in w[i + 1:i + 4]:
                    if y >> 16 == 0x2409: seen[t, y & 0xffff].append(b + i * 4)
        for k, v in sorted(seen.items()): print(f'{k[0]}0({k[1]:#04x}) {BIOS.get(k, "")} at', ' '.join(f'{p:#x}' for p in v))

if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    main(sys.argv[1:])
