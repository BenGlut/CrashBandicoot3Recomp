#!/usr/bin/env python3
"""Study of Naughty Dog level archives (.NSF, Crash Bandicoot 2 and 3). Reads extracted files only. Run with python3 -I.

  native DIR                native MIPS code held in the level scripts (GOOL opcode 0x49): how much, and whether
                            it could be compiled once (no absolute jump = the same code at any address)
  misc   DIR SUB ARG        scripts that hold a "misc" instruction (opcode 0x1C) of this sub-type and argument
"""
import collections, glob, os, struct, sys

NATIVE = 0x49be0be0              # "run the following words as machine code"
BACK = (0x03e0a809, 0x03e00008)  # jalr s5,ra (back to the script) and jr ra
NAMES = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_!'

def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def scripts(root):
    """Every different script (entry type 11): (archive, name, code words)."""
    seen = set()
    for path in sorted(glob.glob(os.path.join(root, '**', '*.NSF'), recursive=True)):
        d = open(path, 'rb').read()
        for p in range(0, len(d) - 15, 0x10000):
            magic, kind = struct.unpack_from('<HH', d, p)
            if magic != 0x1234: sys.exit(f'{path}: chunk at {p:#x} is not plain (magic {magic:#x}); not handled')
            n = u32(d, p + 8)
            if kind == 1 or n >= 600: continue
            off = [u32(d, p + 16 + 4 * i) for i in range(n + 1)]
            for a, b in zip(off, off[1:]):
                e = d[p + a:p + b]
                if len(e) < 20 or u32(e, 0) != 0x0100ffff or u32(e, 8) != 11 or e in seen: continue
                seen.add(e)
                items = [u32(e, 16 + 4 * i) for i in range(u32(e, 12) + 1)]
                code = e[items[1]:items[2]]
                eid = u32(e, 4)
                yield os.path.relpath(path, root), ''.join(NAMES[eid >> s & 63] for s in (25, 19, 13, 7, 1)), \
                    struct.unpack('<%dI' % (len(code) // 4), code)

def blocks(w):
    i = 0
    while i < len(w):
        if w[i] != NATIVE: i += 1; continue
        j = i + 1
        while j < len(w) and w[j] not in BACK: j += 1
        if j >= len(w): sys.exit('a native block has no return: the format is not what this script expects')
        yield w[i + 1:j + 2]
        i = j + 2

def main(a):
    if a[0] == 'native':
        total = with_code = n = words = 0; uniq = set(); names = set()
        for _, name, w in scripts(a[1]):
            total += 1; got = list(blocks(w)); names.add(name)
            with_code += bool(got); n += len(got); words += sum(map(len, got)); uniq.update(got)
        absolute = sum(any(x >> 26 in (2, 3) for x in b) for b in uniq)
        sizes = sorted(map(len, uniq))
        print(f'scripts: {total} different, {len(names)} names, {with_code} with machine code')
        print(f'blocks: {n}, {len(uniq)} different, {words} words; median {sizes[len(sizes) // 2]}, largest {sizes[-1]} words')
        print(f'different blocks with an absolute jump (j/jal): {absolute}')
    elif a[0] == 'misc':
        sub, arg = int(a[2], 0), int(a[3], 0)
        for path, name, w in scripts(a[1]):
            for i, x in enumerate(w):
                if x >> 24 == 0x1c and x >> 20 & 15 == sub and x >> 15 & 31 == arg: print(f'{name} word {i} ({x:08x}) in {path}')
    else:
        sys.exit(__doc__)

if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    main(sys.argv[1:])
