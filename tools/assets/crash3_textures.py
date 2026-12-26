"""crash3_textures.py: the textures of Crash Bandicoot 3 - Warped (Europe), read from the player's own disc. Python 3, standard library only.

The level archives (*.NSF) hold 64 KiB chunks. A texture page is a chunk (256 x 128 video memory words) that the game uploads whole. A texture
is described by 12 bytes, (u0 v0 clut) (u1 v1 page) (u2 v2 u3 v3): in scenery entries (item 4) and models (item 3) the page word's bits 10-12
pick one of the entry's pages; in script animations (item 5) a page's id comes first, then 16-byte records (colour and code, then the 12 bytes).
The ground seen from a plane and the water under a jet ski are entries of their own (type 17): a page's id, then 16-byte records."""
import collections, os, re, struct
from xxh3 import xxh3

class Disc:
    """the files of a disc image: a .cue, a raw .bin (2352 bytes a sector) or a 2048-byte image"""
    def __init__(self, path):
        if path.lower().endswith('.cue'):
            with open(path, encoding='utf-8', errors='replace') as f: name = re.search(r'^\s*FILE\s+"?(.+?)"?\s+BINARY', f.read(), re.M | re.I)
            if not name: raise ValueError('no data file in ' + path)
            path = os.path.join(os.path.dirname(os.path.abspath(path)), name[1])
        self.f = open(path, 'rb'); head = self.f.read(16)
        self.size, self.skip = (2352, 24 if head[15:16] == b'\x02' else 16) if head[:12] == b'\x00' + b'\xff' * 10 + b'\x00' else (2048, 0)
        top = self.sector(16)
        if top[1:6] != b'CD001': raise ValueError('not a disc image this tool can read: ' + path)
        self.files = {}; self.walk(struct.unpack_from('<I', top, 158)[0], struct.unpack_from('<I', top, 166)[0], '', 0)
    def sector(self, n):
        self.f.seek(n * self.size + self.skip); return self.f.read(2048)
    def walk(self, lba, size, folder, depth):
        for n in range((size + 2047) // 2048):
            s = self.sector(lba + n); o = 0
            while o + 33 < len(s) and s[o]:
                length, flags = s[o + 32], s[o + 25]; name = s[o + 33:o + 33 + length]
                at, big = struct.unpack_from('<I', s, o + 2)[0], struct.unpack_from('<I', s, o + 10)[0]
                if name not in (b'\x00', b'\x01'):
                    path = folder + name.decode('ascii', 'replace').split(';')[0]
                    if flags & 2:
                        if depth < 8: self.walk(at, big, path + '/', depth + 1)
                    else: self.files[path] = at, big
                o += s[o]
    def read(self, path):
        lba, size = self.files[path]
        return b''.join(self.sector(lba + n) for n in range((size + 2047) // 2048))[:size]

def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def entries(data):
    """-> ({page id: 64 KiB}, [(entry type, items)]) of one archive"""
    pages = {}; out = []
    for p in range(0, len(data) - 0xFFFF, 0x10000):
        magic, kind = struct.unpack_from('<HH', data, p)
        if magic != 0x1234: continue
        if kind == 1: pages[u32(data, p + 4)] = data[p:p + 0x10000]; continue
        n = u32(data, p + 8)
        if n >= 600: continue
        off = [u32(data, p + 16 + 4 * i) for i in range(n + 1)]
        for a, b in zip(off, off[1:]):
            e = data[p + a:p + b]
            if len(e) < 20 or u32(e, 0) != 0x0100ffff or u32(e, 12) > 64: continue
            it = [u32(e, 16 + 4 * i) for i in range(u32(e, 12) + 1)]
            out.append((u32(e, 8), [e[x:y] for x, y in zip(it, it[1:])]))
    return pages, out

CODES = (0x24, 0x26, 0x2c, 0x2e, 0x34, 0x36, 0x3c, 0x3e)
def records(pages, found):
    """(page id, the three words) for every description in one archive's entries"""
    for kind, items in found:
        if kind in (2, 3):
            h = items[0]; first = 44 if kind == 3 else 12; k = 4 if kind == 3 else 3
            if len(items) <= k or len(h) < 44: continue
            n = min(u32(h, 40), 8) if kind == 3 else 8
            ids = [u32(h, first + 4 * i) if first + 4 * i + 4 <= len(h) else 0 for i in range(n)]
            R = items[k]
            for o in range(0, len(R) - 11, 12):
                w = struct.unpack_from('<III', R, o); i = w[1] >> 26 & 7
                if i < len(ids): yield ids[i], w
        elif kind == 11 and len(items) > 5:
            R = items[5]; page = None
            for o in range(0, len(R) - 3, 4):
                if u32(R, o) in pages or (u32(R, o) & 1 and u32(R, o) >> 1 & 63 == 29 and o >= 4 and R[o - 4] in (2, 3, 4, 5)):
                    page = u32(R, o); continue
                if page is not None and o + 16 <= len(R) and R[o + 3] in CODES: yield page, struct.unpack_from('<III', R, o + 4)
        elif kind == 17:                                    # the ground of the flights, the water of the jet ski rides and of level 0D
            for k, R in enumerate(items):                   # a list: two halves (kind, count), the page, then 16 bytes a face
                if len(R) < 24 or not (k == 0 and len(items) == 2 or len(R) == 8 + 16 * struct.unpack_from('<H', R, 2)[0] and u32(R, 4) in pages):
                    continue
                page = u32(R, 4)
                for o in range(8, len(R) - 15, 16):
                    a, b, c = struct.unpack_from('<III', R, o + 4)
                    if len(items) != 2: b = b & ~0x600000 | 0x200000    # water: stored as opaque (3), drawn added (1)
                    yield page, (a, b, c)

PILE = 32        # pictures on one spot from which a pile becomes one picture; the engine gives up on a draw that more than 64 of them touch

def whole(rects):
    """-> the crops to make for one page and palette, rects being (x, y, width, height). A scrolling texture is described once for each position
    of its window: up to 205 crops on top of each other (the water of level 0x18, which then stayed original). Such a pile becomes the one crop
    that holds them all; any other crop is left as described."""
    piles = []                                              # [(box, members)]: crops that touch, directly or through others
    for x, y, w, h in sorted(rects):
        box = x, y, x + w, y + h; members = [(x, y, w, h)]; rest = []
        for other, more in piles:
            if box[0] < other[2] and other[0] < box[2] and box[1] < other[3] and other[1] < box[3]:
                box = min(box[0], other[0]), min(box[1], other[1]), max(box[2], other[2]), max(box[3], other[3]); members += more
            else: rest.append((other, more))
        piles = rest + [(box, members)]
    out = []
    for (left, top, right, bottom), members in piles:
        high = collections.Counter((i, j) for x, y, w, h in members for i in range(x // 4, (x + w + 3) // 4) for j in range(y // 4, (y + h + 3) // 4))
        out += [(left, top, right - left, bottom - top)] if max(high.values()) > PILE else members
    return sorted(out)

def textures(disc, progress=lambda done, total: None):
    """-> {name under which the engine asks for it: (width, height, semi-transparent, 15-bit colours)}; a colour of 0 is a hole, bit 15 marks a
    colour of a see-through texture that is blended"""
    archives = sorted(p for p in disc.files if p.upper().endswith('.NSF'))
    every = {}; loaded = []
    for i, path in enumerate(archives):
        progress(i, len(archives)); pages, found = entries(disc.read(path)); every.update(pages); loaded.append(found)
    hashes = {k: '%016X' % xxh3(v) for k, v in every.items()}; words = {k: struct.unpack('<32768H', v) for k, v in every.items()}
    out = {}; palettes = {}; cut = {}; groups = {}
    for found in loaded:
        for page, (a, b, c) in records(every, found):
            if page not in every: continue
            clut, mode = a >> 16, b >> 16; depth = mode >> 7 & 3
            if depth > 1: continue                          # direct colour: not a paletted texture
            ppw = 4 if depth == 0 else 2; size = 16 if depth == 0 else 256
            uv = [(a & 255, a >> 8 & 255), (b & 255, b >> 8 & 255), (c & 255, c >> 8 & 255), (c >> 16 & 255, c >> 24)]
            if uv[3] == (0, 0) and min(u for u, v in uv[:3]) > 1: uv = uv[:3]
            left = min(u for u, v in uv) // ppw * ppw; right = (max(u for u, v in uv) // ppw + 1) * ppw
            top = min(v for u, v in uv); bottom = max(v for u, v in uv) + 1
            X = (mode & 3) * 64 * ppw + left; W = right - left; H = bottom - top
            cx, cy = (clut & 63) * 16, clut >> 6
            if X + W > 256 * ppw or bottom > 128 or cy > 127 or cx + size > 256 or W < 4 or H < 2: continue
            groups.setdefault((page, depth, mode & 0x60 != 0x60, cy, cx), set()).add((X, top, W, H))
    for (page, depth, semi, cy, cx), rects in groups.items():
        ppw = 4 if depth == 0 else 2; size = 16 if depth == 0 else 256; m = words[page]
        for X, top, W, H in whole(rects):
            at = page, depth, X, top, W, H
            if at not in cut:
                index = [m[(top + j) * 256 + (X + i) // ppw] >> ((X + i) % ppw * (16 // ppw)) & (size - 1) for j in range(H) for i in range(W)]
                cut[at] = index, max(index)
            index, high = cut[at]; key = page, cy, cx, high
            if key not in palettes: palettes[key] = '%016X' % xxh3(struct.pack('<%dH' % (high + 1), *m[cy * 256 + cx:cy * 256 + cx + high + 1]))
            name = 'texupload-%sP%d-%s-%s-256x128-%d-%d-%dx%d-P0-%d.png' % ('ST' if semi else '', 4 if depth == 0 else 8, hashes[page],
                                                                          palettes[key], X, top, W, H, high)
            if name in out: continue
            colours = []
            for i in index:
                p = m[cy * 256 + cx + i]
                colours.append(0 if p == 0 else (p & 0x7fff | (p & 0x8000 if semi else 0)) or 0x8000)
            if any(colours): out[name] = W, H, semi, colours
    return out
