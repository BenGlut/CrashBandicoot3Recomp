# Crash Bandicoot 3 - Warped (Europe (PAL)): notes

"Read" means read in the code or on the disc; "seen" means seen in the running game (macOS, Mac mini M4, by script).

## Disc

- 1 track, no CD audio. The only XA/STR stream is `DRAGON/CDEMO.STR`. `disc-facts.json` has the sizes and digests.
- Track 1: 344,713,824 bytes, MD5 fa618de331d2ce1f62a089e99e04ae67, SHA-1 ce227fdc987bf35432b6ed0bf09348e6dd4e6b4c, CRC-32 39b868a1.
- Serial SCES-01420. Program SCES_014.20: load 0x80010000, entry 0x80048B5C, size 0x51000. Five languages (the dump's name says En, Fr, De, Es, It).

## Code (read)

- **One code file besides the program:** `S0/WARPSCES.BIN` (14336 bytes, memory card names inside), loaded at 0x8006EC28. Found twice: by its
  own jal targets, and by the loader's argument at 0x80016348. It is listed in `aot/overlays.json`.
- **Code inside the level scripts:** GOOL instruction 0x49 (handler 0x80039A4C, `jalr` into the script's next word) runs machine code from the
  loaded page. 143 of 243 different scripts hold some: 6162 pieces, 1255 different, 105121 words, median 15, largest 170, none with an absolute
  jump (j or jal). So one translated copy of each might serve every address (not tried). For now the interpreter runs them.
- **Frame step:** at least 2 VBlanks for one new picture, so 25 a second at 50 Hz: the loop at 0x80016B60 waits while `0x70(gp)` minus the last
  swap is below 2; 0x80017B88 raises `0x70(gp)` and is handed to 0x8004B690 at boot (VSyncCallback, by its use). Not measured in a running game.
  Not studied: whether game time follows the real frame time.
- **Spyro demo (`DRAGON/`), out of the port:** the title script `TitOC` (in `S3/S000003C.NSF`) holds the instruction that starts it, after a row
  of single button tests (it looks like a button code; not played). It reaches 0x80072340 in WARPSCES, which calls
  `LoadExec("cdrom:\DRAGON\SPYRO.EXE;1")`. SPYRO.EXE has no call that loads the game back. What the port does then: not tested.
- Pads: `InitPad` at 0x8005BBBC. One player, so no multitap work (known of the title, not measured).

The values above, from the files of the disc (in `work/`, which git ignores; remove the folder afterwards):

```bash
python3 -I tools/study/ls_disc.py ISO/*.cue work/disc
python3 -I tools/study/psxstudy.py base work/disc/S0/WARPSCES.BIN
python3 -I tools/study/nd_scripts.py native work/disc
python3 -I tools/study/nd_scripts.py misc work/disc 12 22
python3 -I tools/study/psxstudy.py dis work/disc/SCES_014.20 0x80016B60 16
python3 -I tools/study/psxstudy.py refs work/disc/SCES_014.20 0x80017B88 0x80072340 0x80039A4C
python3 -I tools/study/psxstudy.py calls work/disc/DRAGON/SPYRO.EXE
```

## Memory (seen)

| Address | What |
|---|---|
| 0x80060C1C | number of the loaded level, the number of its file: 0x3C title, 0x28 intro, 0x02 warp room and Load/Save screen, 0x0A Orient Express |
| 0x80060C20 | number of the level asked for. Written from the warp room it loads any level, at its start, and Crash takes no order there (seen 2026-12-29: 0E, and the seven levels of the gap comparison that do not advance alone). A warp pad asks for 0x3A, the warp, then for the level: writing another number in place of that second one starts it as through its own pad (`tools/run/search.py`, PAD=1) |
| 0x800AD42C | times 256: dropped with a death on Orient Express, so it looked like the lives; writing 99 there in Toad Village did not change the number on screen (3 after a fall): do not rely on it |
| 0x80065E0C | in Orient Express, the position along the ride: goes down as it advances, stops at a fall or a hit |

- The interpreter runs about 9,000 instructions a second in Orient Express (under 0.1 % of the machine): the level scripts' code needs no
  translation for speed. The game holds 50 VBlanks and 25 pictures a second there.
- The tiger level is not finished by jumping at random: the holes need timed jumps.

## Black gaps in the far ground (2026-12-26, Mac mini, Toad Village)

One-line black strips beside the goose, 219 pure black pixels in the window looked at, in the console-resolution picture of the software and
of the OpenGL renderer alike.

- 162 of the pixels are covered by no polygon the game sends (the captured drawing commands of three pictures).
- The hole followed: a ground quad A(-376,-400,-3451) B(524,-404,-3451) C(676,-400,-3599) D(-376,-400,-3599), in its own coordinates. At
  the start of the level the game projects and draws ACD only; B is never projected for that piece. Two and three short walks forward, it
  draws the whole quad. From four walks on the quad is no longer followed.
- Not the recompiled code: with every game instruction interpreted, the same save state gives the same far-ground polygons and the same
  black pixels. Not the projection: 14,762 captured vertices computed again from the published description of the processor, no difference.
- Not the geometry unit: every access of two pictures at that place traced and replayed in a second model written from the published
  description (13,088 commands: perspective, area, depth average, matrix products, depth cue; 837,632 registers after them and 36,811
  values read by the game): no difference.
- Not compared with a console or a second emulator.

**Cause (2026-12-28, read from the disc's data and the game's code).** The piece is quad 454 of one scenery entry of Toad Village. The
game does not test visibility at run time: each camera point has a precomputed list (entry type 4) of the polygons to draw, and a quad
can be listed whole or as one of its two halves (bits 11-12 of the polygon number: 0800 or 1000 = one half, 1800 = whole). The same
quad is whole in the list of some camera points and the half ACD in others; the renderer draws exactly that. So the hole comes from the
disc's data, and a console should show it too (deduced, not seen on one).

**Mod `crash3.ground`** (Fill ground gaps, off by default): an instruction hook at the three places of the scenery renderers that test
those bits (0x800411D4, 0x800417C4, 0x80041A48) turns a half into the whole quad. It cannot draw a polygon that a list leaves out
entirely. Measured on a Mac mini by script, levels 0B to 12, seven pictures each from the same save state with the mod off and on:

- 0B, 0F, 11: black or background-coloured strips far away are closed (11 the most: the far end of the path). Thin strips remain there.
- 0C, 0D: not one pixel differs. 0E, 10, 12: a few dozen pixels, nothing seen to change.
- No picture showed something drawn over what should hide it. The counter `crash3.ground.halves` reads about 23 halves turned into quads
  a frame on average over the run.
- The levels were asked by their number, so the seven pictures of a level are of its start: Crash did not walk (0D, the jet ski, advances
  alone).
- Not measured: speed, a long run, other places than the start of these levels, another system.

## Play through the portals, 0.5.0 (2026-12-29, Mac mini M4)

`tools/run/portals.py 4 0B 0E 0A 0C 0F`: each level entered through a pad, 4 minutes of random moves, HD Textures (both passes, made by
`crash3_hdpack.py`: without the launcher a fresh build has no pack and the HD counters stay at 0) and Fill ground gaps on, 4x. Minute
averages: 49.6 to 50.3 steps a second, 95th percentile frame 44 ms at most, footprint 937 to 998 MB, no sound gap (dummy device).
Textured draws in HD: 0B 99.65, 0E 100.00, 0A 99.14, 0C 99.75, 0F 99.50 %. The mod drew 1.8 million missing halves. Four overlay units
fail to compile (region 0x801D7000) and run interpreted, as in 0.4.0.

## Dithering at 4x (2026-12-29, Mac mini)

The same save states drawn with `PSX_DITHERING` 0, 1 and 2, HD Textures, 1440x1080: warp room, start of 0E, Toad Village, pause screen.
"on" (the engine's default) shows the console's 4x4 pattern as a checkerboard, most on water and dark walls. "off" shows no colour
bands in these four, also with the brightness raised. "fine" is close to "off", with a light grain. The pause screen's copy of the
picture looks the same in the three. `game.toml` sets "off"; looked at on still pictures, not in play.

## Textures (study for HD, 2026-12-26)

- **Where:** texture chunks (type 1) of the level archives: 65,536 bytes of raw video memory each, palettes included. 374 chunks in 46
  archives, 122 different (read on the disc).
- **Uploaded whole** (256x128 words), byte for byte: XXH3-64 of the chunk is the source hash of the engine's texture names, so a tool can
  name its pictures from the disc. Seen with the engine's dump on the title, intro, warp room, memory card screen and 3 minutes of Orient
  Express: 976 of 982 pictures come from 29 of the disc's pages; 6 (P8, 32x64) do not.
- Those 29 pages give 976 different textures, mostly 32x32. The pages are packed: the neighbour in memory is usually another drawing, so a
  margin taken from the page would bleed. Which textures touch on screen has to come from the scenery and model entries (not studied).
- The display is 512x256 (title, warp room, Orient Express).
- To capture again: enable `psx.enhancement.hd-textures` in `build-release/mods/state.toml` with `dump = "true"` and a pack folder.

## HD textures: a trial on one level (2026-12-26, Mac mini, internal resolution 4x)

Toad Village, 385 textures dumped from one walk (title, warp room, start of the level), each enlarged x4 under its dump name: pass 1
(Scale2x twice) and both passes (Real-ESRGAN animevideov3 x2 on pass 1). Margins: 175 wrapped on one or both axes, 74 cut-outs filled, 136
edge repeated. 1.49 million of 2.30 million textured draws were replaced since the start; the others were not examined. Both passes are
clearly better on the stone walls; the sand gets softer. No new joint seen in the views looked at (not measured). No pack is made yet.

Turning a pack on or off with the `hd_textures` debug command during a run replaces nothing: the engine forgets the textures already
uploaded. One run per picture.

## HD textures: the whole disc (2026-12-26)

`tools/assets/crash3_hdpack.py` makes the pack from the disc; the launcher runs it (mod `crash3.hd-textures`). Textures are described in
the level archives by entries of type 2 (models), 3 (scenery), 11 (GOOL) and 17 (ground of the flights, water of the jet ski rides).

The water of the jet ski rides and of level 0D is a second shape of type 17: its items are lists, {u16 kind, u16 count, u32 page, count x
(u32 colour, 3 words)}. The faces say blend mode 3 (opaque), but the game draws them added (mode 1), and every palette entry has the
see-through bit: the tool stores them as mode 1, or the water would turn solid.

- **Pack:** 11,628 pictures, about 400 MB (the timings below: 11,608 pictures, before the water was read). Both passes: 286 s on a Mac mini (M4), 411 s on a MacBook (M1), about 2 GB of memory. A second
  start reuses it.
- **Playing, MacBook (M1) at 4x, levels 0B 0A 14 17 19 05, 60 s each:** 49.7 steps a second with and without the pack, 39 to 55 % of a
  processor instead of 28 to 36 %, footprint 1.4 to 1.7 GB instead of 0.7 GB, no sound underrun with the pack (no real sound device).
- **The pack sets `MaxVRAMWriteSplits: 1024`** (its `config.yaml`). The engine's default, 0, forgets a whole page as soon as the game
  rewrites a part of it, and the page's textures stay original. Mac mini (M4), 4x, 300 VBlanks in the level: boss arenas 06 36.5 to 98.9 %
  of the textured draws, 04 71.6 to 99.3 %, 03 84.0 to 99.0 %, same speed. Over 1500 VBlanks from the warp room: 0F 97.4 to 99.9 %, 15
  95.3 to 99.6 %, 1B 99.4 to 100 %.
- **Coverage** (`docs/hd-coverage.json`, 1024, `tools/run/coverage.py`): 99.0 % of the textured draws over all scenes; each at 97 to
  100 % but 18, 80.6 % (its water: see the next point). Before the water lists were read: 0D 24, 19 13, 21 37, 27 48 %. The levels are one run of all of
  them with the 11,628 pictures (2B not reached; its figure, the menus, intro and warp room are from the run before, with 11,608).
  Footprint after each level of that run: 1,635 to 1,809 MB. A level asked right after another, without the warp room, counts much less (0E: 55 %): measure as a player
  goes. Level 2B draws almost nothing and then refuses the warp room; 2C draws as little.
- **A scrolling texture** is described once for each position of its window: the water of level 18 gave 205 crops on 64x60 texels of one
  upload, and the engine gives up on a draw that more than 64 crops touch (`hashed_texture_pack.cpp`, `kMaxParts`), so it stayed original.
  From 32 crops on one spot the tool now makes the one crop that holds them all (pack version 3, 10,975 pictures instead of 11,628). Mac
  mini (M4), same script, 43 scenes: 98.95 to 99.88 %, 18 80.6 to 100 %, 0F to 99.9 %, 19, 13, 16, 0E to 100 %, lowest 99.3 % (03). Not
  done: a pack built by the launcher with this tool, the four other languages' menus, 2C counted by the same path as before (it cannot
  follow 2B), a look at the other levels' pictures. The levels counted again with the 0.3.0
  kit and the pack it made (`docs/hd-coverage.json`): 45 scenes, 99.85 % drawn in HD, lowest 99.2 % (13), applied draws equal to matched
  draws in every one. 2B draws almost nothing (945 of 949 in HD, no picture taken), 2C does not load after it: not in the file.
  Counted again with 0.4.0 (2026-12-28, Mac mini M4, same pack): 99.75 %, lowest 97.4 % (0F; 0.3.0 counted 99.9 % there, and 97.4 % was
  also the figure of 0.2.0 before the crops were merged), then 99.2 % (13); applied draws equal to matched in every scene. 2B and 2C have
  no level picture and stay out. The 0F figure varies from one run to the next, in 0.3.1 as in 0.4.0: levels 0B to 0F counted again on one
  Mac mini (M4) with one pack gave 0F 97.4 % with 0.3.1, 97.4 % then 99.9 % with 0.4.0 (the other five 100 % every time). Which draws miss
  in the low runs was not looked for.
  **Found (2026-12-29):** every miss of a low run is an 8-bit draw on the texture page at x 960, about 20,000 of them (a high run has
  about 600). The engine left a draw native when its 256-texel page crossed x 1024, although its texels did not; where the game puts
  these textures depends on what was loaded before. Engine repair (framework_pins.txt, `query_rect` in `hashed_texture_pack.cpp`, with a
  test). Measured the same way (start of 0F after 0B to 0E, Mac mini M4): 100.00 % in 5 runs of 5, one kind of draw left (a
  semi-transparent one, 4 of about 783,000). The other levels were not counted again with it.
  Water filmed with the same kit (18: 250 pictures, 19: 150, original and HD on the same guest frames): from one picture to the next the
  water changes as much with HD as without (at most 8 % more in one picture), no seam or jump seen; the dark area on the water of 19 is in
  the original too.
- **Long run** (`tools/run/soak.py`), Mac mini (M4), 4x, 30 minutes: 8 in arena 04, then ten levels entered from the warp room. 49.73 to
  49.76 steps a second, two sound underruns, footprint 1.61 to 1.84 GB, 95th percentile frame 44 to 51 ms (25 pictures a second). The
  same arena with the default 0: 69 to 77 % of the draws in HD instead of 99 %, footprint about 20 to 40 MB less, same speed and frame times.
- What the long runs and the coverage counts did inside the levels: their start only, the level being asked by its number (see Memory).
- **A level forced right after another can halt the game** (17 then 0E: unknown dispatch), with and without the split limit. Only a
  script gets there; a player passes through the warp room. With the 0.3.0 kit (2026-12-27): written directly, 0E after 17 halted once at
  minute 27 of a long run and once on the first try of a second one; through the warp room it held 4 times out of 4 (40 s of moves in 17,
  90 s in 0E). A limit of the test method: a script that changes level goes through the warp room.
- **Sound of the 0.3.0 kit** (2026-12-27, Mac mini M4, 30 minutes, real sound device, game volume 0, counted by `audio_stats`): with two other
  jobs on the machine, 2 gaps, at 5 s (arena 04, just entered) and at 26 min 49 s (0D; that minute ran 49.56 steps a second, the others 49.73
  to 49.76); the device took 1801 s of sound in 1801 s.
  A second run (`crash3-030-sound2-gate`, meant to run alone, but Micro Maniacs light jobs ran beside it): 2 gaps again, at
  2026-12-28 00:34:42 (24 min 43 s, 03) and 00:36:47 (26 min 47 s, 0D); speed 49.73 to 49.76 in every minute, `host` 1801 s in 1801 s,
  `out.active` 1, mode `bridge-pull`. All four gaps have one cause (macOS log, `shared/stalls.py`, "THE ENGINE, known"): the game loaded
  a code file compiled a moment before and macOS checked it first (195 to 268 ms); repaired in the engine after this version.
- **Update over 0.2.0 by file dates** (2026-12-28, macOS kit f291eacd29b16bc6): over a 0.2.0 installed after the kit was made, the program
  (same symbols and code size) and the generated code (116 files identical) came out as in a new folder, but
  `psxrecomp/recompiler/build/psxrecomp_baked_codegen_hash.h` was not written again: the tool in `overlay_toolchain` answers a94a0179
  (0.2.0) instead of aa11f0cf, so compiling while the game runs fails ("STALE RECOMPILER BINARY"). The update test had passed without
  seeing it: a test of an update must compare with a new setup of the same zip. Repaired in 0.3.1: when the
  folder's version differs, `codegen_setup.c` deletes Ninja's `.ninja_log` and `.ninja_deps` in `build-release` and in
  `psxrecomp/recompiler/build`, so everything is compiled again (taken from the GTA port).
- **Update test of 0.3.1** (2026-12-28, macOS kit built by GitHub, run 52190225832): an old version is installed after the kit was made, then the
  kit is unzipped over it and set up, and the game started through the launcher (with `--no-launcher` an older HD pack is used as it is and
  level 18 stays at 76 % in HD). Compared with a new setup of the same zip: the hash of `overlay_toolchain/psxrecomp-game`, the program's
  symbols and code size, the generated code. From 0.2.0 and from 0.3.0 (Mac mini, M6) against a new folder (Mac mini, M4): compiler hash
  b7e63852 (0.2.0: a94a0179, 0.3.0: aa11f0cf), 37534 symbols and 116 generated files the same; one function differs by 16 bytes, `prepare` of
  `crash3_hd_textures.cpp`, which holds the folder's path (`CRASH3_SOURCE_DIR`). Card save and old save state load, settings stay. The one
  "autocompile failed" line is the fragment at 0x801D7C60, in the logs of 0.2.0 and 0.3.0 too. Not tried: a moved folder, an update from 0.1.0.
- **HD textures after a save state is loaded**: in 0.3.0 and 0.3.1, level 18 draws 100.0 % of its textured shapes with HD when entered
  after loading the card save, 95 to 96 % after a state load. Cause: the `.hdres` file kept beside a state only held the uploads of packs
  in the Beetle layout; this pack has one picture a texture (`texupload-` names), so its tracking was empty after a load and everything
  already in video memory stayed original until the game uploaded it again. Repaired in the engine (the state now keeps those uploads too;
  engine commit 973e032f). Measured on 2026-12-28 (macOS kit, Mac mini M4, by script): 100.0 % after loading a state of 0.4.0, in the same
  run and in a new one; a state made with 0.3.1 stays at 95.7 %, as in 0.3.1.
- **Main thread with HD Textures, 0.3.1 and 0.4.0** (2026-12-28, Mac mini M4, 3000 pictures each, `ps -M`): warp room 38.2 % then 39.8 % of a
  core, level 18 40.9 % then 40.5 %; 49.7 pictures a second in both. The engine's faster HD drawing, measured on Tekken 3, changes nothing
  here.
- **Update test of 0.4.0** (2026-12-28, macOS kit built on our own Mac, over the public 0.3.1 kit with its save, Mac
  mini M4): Generate & rebuild 75 s, Play from the launcher, memory card unchanged, settings unchanged, own texture pack kept, HD pack of
  10975 pictures, a state of 0.3.1 loads.
- **Sound and 30 minutes of 0.4.0** (2026-12-28, same kit and Mac mini M4, real sound device, game volume 0): 5 minutes with nothing
  compiled beforehand (122 files compiled during the run): 49.74 to 49.75 pictures a second, no gap. 30 minutes beside other games: no
  stop, 49.21 to 49.76 (49.21 in a minute of level 04 with 15 late pictures; 0.3.1's run had such a minute in level 04 too), 1.06 to 1.28 GB, four
  gaps at 09:49:21, 09:49:36 (two) and 09:52:36. `stalls.py`: the last one is the machine (two games late in the same second); the two
  others have no cause in the system log. 0.3.1's run beside other games had five.
- **The short gaps of that run, read from its logs** (`soak.jsonl`, `load.txt`): the machine has 16 GB; the game's resident memory fell
  from 984 MB (minute 4) to 471 MB (minute 6, the two gaps of 09:49) and to 153 MB (minute 10, the gap of 09:52) while its footprint
  stayed at 1.06 to 1.28 GB: the system was taking the game's memory back (compressed or swapped). The load went from 6 to 17 in the same
  minutes, as another job started beside it. A likely cause, not proven: no gap in 5 minutes alone. If a gap comes back on a machine
  alone, read the resident memory first.
- **Sound of 0.3.1** (2026-12-28, Mac mini M4, empty compile cache): two runs of 5 minutes alone (levels 03 and 0D, then 04), no gap. A
  30-minute run beside other games (load up to 20) had five: 02:35:03 and 02:35:08 with several games late in the same second
  (`stalls.py`: the machine), 02:14:51, 02:15:05 and 02:35:36 with no cause in the system log. No new code file was checked by macOS on the
  picture's thread at any of them, so none is the cause repaired in 0.3.1. Levels 04 alone gave no gap afterwards.

## 16:9 (study, 2026-12-26, Mac mini)

The engine takes a wider aspect on the PlayStation only from a mod: a few-line plugin calling `psx_mod_set_fixed_display_aspect(16, 9)`, and
`[widescreen] gte_game_mode = true` so that 3D frames are not kept in 4:3 with black sides. Proportions are right.

- Engine default (`native_wide`): flat colour holes at both sides in Orient Express, strips on the title and Load Game screens.
- Compressed (`[widescreen] native_wide = false`, tried with the `ws_nw` debug command): title, Load Game and Orient Express completely
  filled. So at these places the holes come from the game's screen tests, not from its visibility lists. The warp room was framed
  differently (pads cut at the bottom), cause not checked.
- The HUD stays where it is in 4:3. Not checked: other levels, cutscenes, speed.

## Languages (2026-12-26, Mac mini)

`route.py lang <n>` (1 Spanish, 2 French, 3 German, 4 Italian): the title, the language moved n times, New Game, the warp room. All four
arrived, 0 unknown calls. Their levels and texts further on were not run.

## Other projects

Facts and ideas only until a licence is read; all those found take the USA disc (SCUS-94244):

- https://github.com/alexbeavs-ps1-ports/crash-bandicoot-3-warped-recomp (v0.1.5): psxrecomp, Windows, Linux, Mac; asks for a retail BIOS.
- https://github.com/Westseax/Crash3-Warped-Recompiled (v1.0, MIT): static recompilation, Windows only; 16:9, high frame rates.
- https://github.com/SomeoneIsWorking/psx-crash (v0.3.9, MIT): Crash 1, 2 and 3, Windows, Linux, Mac; 16:9, 60 fps.
- https://github.com/SomeoneIsWorking/crash3-decomp: decompilation of the USA disc.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4375. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0.

```bash
tools/heavy_lock.sh crash3-gen tools/run/generate.sh
tools/heavy_lock.sh crash3-build tools/run/build.sh
tools/heavy_lock.sh crash3-title tools/run/run.sh build-release tools/run/first_run.py
tools/heavy_lock.sh crash3-save-title bash -c 'rm -rf saves-test; tools/run/run.sh build-release tools/run/route.py save'
tools/heavy_lock.sh crash3-soak tools/run/run.sh build-release tools/run/route.py play 31
```

`python3 -I tools/run/kit_audit.py <kit.zip>...` checks that a kit holds nothing from the disc (its files are read from `ISO/`), no saved
game and no private path. `route.py play` loads the save that `route.py save` made. `pilot.py` tries to finish Orient Express from the same save: it keeps save states
and loads them again after a death, so what it proves is that the build runs the level, not that a person plays it through. `tools/run/pad.py` keeps the game on and takes orders, to find a new route by looking.

## The first start of a kit (2026-12-26, macOS)

After "Generate & rebuild" the program starts again with only `--launcher`: `--disc` and `--debug-port` are dropped, and it asks to
"Confirm BIOS and Disc". To script a first start, give the disc with `--disc`, set `PSX_DEBUG_SERVER=1` (the port is then the build's
default) and pass the clicks in `LNG_SCRIPT`: the same script runs again in the second program. `--hidden-window` starts no launcher;
`PSX_HIDDEN_WINDOW=1` hides the game's window and keeps it.

## A level finished by trial (2026-12-26, project build on the Mac mini)

`tools/run/search.py` goes through Toad Village by trial from save states: stretches of 50 pictures, kept when the camera
reaches new ground, retried after a fall. It left the level after 5443 pictures of input, with 56 falls retried, in 13 minutes of search.
The warp room then showed the crystal of Toad Village, and the save screen 1 % and 1 crystal; saved on the card. The same inputs replayed in
one run from the start of the level do not finish it (Crash falls near picture 2800): a long run is not repeated exactly.

**No second level yet** (2026-12-29, Mac mini, `tools/run/pilot.py`). Under Pressure (0E): 3 runs, stopped at a hexagonal hatch. Orient
Express (0A): three runs of 45 minutes, stopped in front of a dragon that breathes fire across the path; braking there did not pass it.
Both would take the script reading where the hazards are, not only where the camera is.
