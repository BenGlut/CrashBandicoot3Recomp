#!/usr/bin/env python3
"""kit_audit.py <kit.zip>...: fails when a kit holds anything from a disc, a retail BIOS, a saved game or a private path, or misses a file it needs.
The files of the disc are read from ISO/*.bin (the owner's disc, never committed). Adapted from the same tool of the Rayman port."""
import glob, hashlib, os, re, sys, zipfile
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); bad = False
PROGRAM = 'Crash_Bandicoot_3_Warped'
DATA = re.compile(r'^generated/|\.(cue|iso|chd|mcd|mcr|pst|psxrpl|thumb|sbi|nsf|nsd|str|xa)$|\(Europe|SCES_014\.20|WARPSCES|-texture-replacements/|Hashes\.ini$|'
                  r'mods/state\.toml$|overlay_captures|^saves|^build-release/|^(ISO|disc|logs|remote|analysis)/|scph\d+|settings\.toml$', re.I)
PRIVATE = re.compile(rb'/Users/(?!runner\b)[A-Za-z]+/|@atome|RecompWorker', re.I)
def disc_files(image):
    """(name, content) of every file of a CUE/BIN image of 2352-byte sectors (ISO 9660): 2048 bytes a sector, 2336 for video and sound."""
    f = open(image, 'rb')
    def sector(n): f.seek(n * 2352); return f.read(2352)
    def read(lba, size):
        out = bytearray()
        for i in range((size + 2047) // 2048):
            s = sector(lba + i); out += s[16:] if s[18] & 0x20 else s[24:24 + 2048]
        return bytes(out) if len(out) > (size + 2047) // 2048 * 2048 else bytes(out[:size])
    def walk(lba, size):
        d = b''.join(sector(lba + i)[24:24 + 2048] for i in range((size + 2047) // 2048)); p = 0
        while p < len(d):
            n = d[p]
            if not n: p = (p // 2048 + 1) * 2048; continue
            r = d[p:p + n]; name = r[33:33 + r[32]]; at, length = int.from_bytes(r[2:6], 'little'), int.from_bytes(r[10:14], 'little'); p += n
            if name in (b'\0', b'\1'): continue
            if r[25] & 2: yield from walk(at, length)
            else: yield name.decode('ascii', 'replace').split(';')[0], read(at, length)
    root = sector(16)[24 + 156:24 + 190]
    yield from walk(int.from_bytes(root[2:6], 'little'), int.from_bytes(root[10:14], 'little'))
if len(sys.argv) < 2: sys.exit(__doc__)
images = glob.glob(f'{W}/ISO/*.bin')
if not images: sys.exit('FAILED: no disc image in ISO/, the content cannot be compared')
files = list(disc_files(images[0]))
names_on_disc = {n.upper() for n, _ in files}
disc = {hashlib.sha256(d).digest(): n for n, d in files if len(d) > 512}
if 'SCES_014.20' not in names_on_disc or len(files) < 50: sys.exit(f'FAILED: the disc was not read ({len(files)} files)')
for z in sys.argv[1:]:
    f = zipfile.ZipFile(z); names = f.namelist(); err = [] if not f.testzip() else ['damaged zip']; win = 'windows' in z
    for i in f.infolist():
        if i.is_dir(): continue
        d = f.read(i); n = i.filename; framework = n.startswith(('psxrecomp/', 'recomp-ui/'))
        if not framework and (DATA.search(n) or os.path.basename(n).upper() in names_on_disc): err.append('name of game data: ' + n)
        if hashlib.sha256(d).digest() in disc: err.append(f'a file of the disc: {n} = {disc[hashlib.sha256(d).digest()]}')
        if PRIVATE.search(d) and not framework: err.append(f'private path in {n}: {PRIVATE.search(d)[0]}')
    err += ['missing ' + n for n in (PROGRAM + ('.exe' if win else ''), 'bios/openbios.bin', 'VERSION', 'README.md', 'LICENSE', 'game.toml', 'assets/psxrecomp.png') if n not in names]
    if 'VERSION' in names and f.read('VERSION').decode().split() != open(f'{W}/VERSION').read().split(): err.append('VERSION differs')
    print(f'{os.path.basename(z)}: {len(names)} files, {os.path.getsize(z) / 1e6:.0f} MB, compared with {len(disc)} files of the disc:', 'FAILED' if err else 'OK'); [print('  ', e) for e in err[:30]]
    print('   BIOS files:', [n for n in names if n.startswith('bios/')]); bad |= bool(err)
sys.exit(bad)
