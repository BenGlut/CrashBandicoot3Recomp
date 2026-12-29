# Changelog

Newest first. Versions follow `0.MINOR.PATCH`: MINOR for something new for the player, PATCH for corrections only.

## 0.5.0 - 2026-12-29

### Added

- **Fill ground gaps**, under **Mods**, off by default: closes the thin black strips that show in the ground far away. The game's own
  data draws half of some ground pieces there; the mod draws them whole. A few thin strips can remain.

### Changed

- The console's **dithering is off by default**. Drawn at 4x it showed as a checkerboard, most on water and dark walls. The launcher and
  the in-game settings can turn it back on; a choice you already made is kept.

### Fixed

- With **HD Textures**, a few textures could stay in the original pictures, depending on what had been played before (counted in level
  0F: 2.6 % of what is drawn with a texture, in one run out of two). The engine skipped the textures the game puts at the right edge of
  video memory.

### Measured (by script, not by a person; Mac mini)

- The start of levels 0B to 12, the same moments with the mod off and on: strips closed in 0B, 0F and 11, nothing seen to change in the
  five others.
- Start of level 0F after those of 0B to 0E, HD Textures: 100.00 % of the textured draws in HD in 5 runs of 5 (4 draws without a picture
  in about 783,000). The same runs before the repair: 97.43 % in half of them, 99.92 to 100 % in the others.
- Five levels of the first warp room (0B, 0E, 0A, 0C, 0F), each entered through a portal and played at random for 4 minutes, **HD
  Textures** and **Fill ground gaps** on: 49.6 to 50.3 steps a second (hidden window), no sound gap (on a dummy sound device), 0.9 to
  1.0 GB of memory, 99.6 % of the textured draws in HD (99.1 to 100 % a level). Crash lost all lives and was put back a few times; in
  0C he got little way. Not measured: Windows and Linux, a real sound device.
- The public 0.4.0 kit installed, then the 0.5.0 Mac kit (built on our own Mac) unzipped over it: the saved game, the settings, an own
  texture pack and a save state of 0.4.0 load, and the console's dithering comes out off. Then 5 minutes of play in five levels: 49.3 to
  49.8 steps a second, no sound gap (dummy output).
- Corrected: a level asked by its number shows its start, and Crash takes no order there. The HD counts over the levels and the part of
  the 30-minute runs spent in levels, from 0.2.0 to 0.4.0, were made that way: they are of level starts, not of play.

## 0.4.0 - 2026-12-28

### Fixed

- With **HD Textures**, the picture stays in HD after a save state is loaded. A state made with 0.3.1 or older still shows a few textures
  in the original pictures until the game loads new ones.

### Changed

- Newer engine. Its faster HD texture drawing made no difference that could be measured in this game.
- Another pressing of the disc with the same game program is accepted by the setup (not tried: no other pressing here).

### Measured (by script, not by a person; Mac mini, M4)

- The 0.4.0 Mac kit built on our own Mac, unzipped over the public 0.3.1 kit: the saved game, the settings, an own texture pack and a save
  state of 0.3.1 load.
- With HD Textures: 100 % of level 18 in HD after loading a state of 0.4.0 (0.3.1: 96 %); menus, intro, warp room, 38 levels and boss
  arenas: 99.7 % in HD. Level 0F counts 97.4 or 99.9 %
  from one run to the next, with 0.3.1 too.
- Main thread 38 to 41 % of a core, as with 0.3.1.
- 5 minutes with nothing compiled beforehand: no gap in the sound, 49.7 steps a second. 30 minutes beside other games: no stop, 49.2 to
  49.8 steps a second, four very short gaps.
- Corrected on 2026-12-29: a level asked by its number shows its start, and Crash takes no order there. The HD counts over the
  levels and the part of the 30-minute runs spent in levels, from 0.2.0 to 0.4.0, were made that way: they are of level starts, not of
  play.

## 0.3.1 - 2026-12-28

### Fixed

- Updating over an older folder could keep parts of the older version, when that folder was installed after the new kit was made: the build
  goes by file dates. When the version differs, everything is now compiled again.
- macOS: a very short gap in the sound the first time a part of the game was played (the system checked a freshly compiled file while the
  game waited for it).
- OpenBIOS: two text functions gave wrong lengths (engine repair; no effect seen in this game).
- A folder that was moved or copied after its setup could not be updated: the build is now configured again.
- macOS with a Python from python.org and no certificates: the setup can now download what it needs.

### Measured (by script, not by a person)

- Updates: the 0.3.1 kit unzipped over a 0.2.0 and over a 0.3.0 folder, both installed after that kit was made (Mac mini, M6): compiler,
  program symbols and generated code as in a new folder (one function differs by 16 bytes: it holds the folder's path); the card save and a
  save state of the old version load, settings and a pack of one's own stay, the HD pictures are made again.
- Sound and speed, from an empty compile cache, nothing else running (Mac mini, M4): two runs of 5 minutes (levels 03 and 0D, then 04),
  161 and 244 files compiled while playing, no gap in the sound, 49.7 to 49.8 steps a second.
- 30 minutes on a Mac mini (M4) that ran other games at the same time: no stop, 49.5 to 49.8 steps a second, 1.05 to 1.3 GB of memory,
  five short gaps in the sound (two while other games were late in the same second, three where the system log shows no cause).

## 0.3.0 - 2026-12-28

### Changed

- The setup now builds the game without the engine's diagnostic histories, which read the video memory back at each field and filled
  memory little by little as you played.
- Measured by script on a MacBook (M1), HD Textures at 4x, one minute in each of seven levels (0B, 0A, 14, 17, 19, 05 and 18), 0.2.0
  then 0.3.0: memory 1.6 to 1.7 GB then 1.0 to 1.2 GB, processor 42 to 59 % then 33 to 51 % (level 18 apart: 92 % then 40 %).
- Measured by script on a Mac mini (M4), HD Textures at 4x, 30 minutes: no stop, 49.5 to 49.8 steps a second, 1.05 to 1.25 GB of memory.
  Sound, same machine: two gaps in each of two 30-minute runs, with other work beside. A very short gap in the sound can happen the
  first time a part of the game is played on a Mac; the cause is known and repaired in the next version.
- **Playable Replays** (under **Mods**: a recording of your buttons) is now off by default. 0.1.0 and 0.2.0 recorded every game in
  `saves/replays`: you can delete those files. If you set the option yourself, your choice is kept.
- The engine is updated.

### Fixed

- A kit unpacked over an older folder kept running the older program without saying so. The setup window now opens and says which
  version the folder holds. **From 0.2.0, unzip into a new folder all the same** and copy your memory cards there: the build goes by file
  dates, and over a 0.2.0 installed after this kit was made, the compiler the game uses while it runs stays marked 0.2.0 and compiles
  nothing (the game's own code came out as in a new folder).
- HD textures: right after the pack was made, **Play** was refused ("Mod catalog or saved selections changed after loading"), until you
  closed the launcher and opened it again. 0.2.0 does this.
- HD textures: level 18 kept the original picture on about one textured shape in five, because of its water. The pack is made again at
  the next start. Counted by script on a Mac mini (M4) with the 0.2.0 program and the corrected pack: level 18 80.6 to 100 %, level 0F
  97.4 to 99.9 %, level 19 98.3 to 100 %, all the scenes counted 98.95 to 99.88 %, the lowest 99.3 %. With the 0.3.0 kit (menus in five languages, intro, warp room, 38
  levels and boss arenas): 99.8 % of the textured shapes drawn in HD, each scene 99.2 to 100 %.
- HD textures: on a MacBook (M1) at 4x, level 18 ran at 17 steps a second instead of 50 with 0.2.0, with gaps in the sound; with 0.3.0,
  49.7 and no gap (one minute, by script).

## 0.2.0 - 2026-12-26

### Added

- **HD Textures (from your disc)**, off by default: the game's textures made 4 times larger on your computer, from your own disc. Two
  passes: a clean-up that rounds the outlines, then an AI (Real-ESRGAN, about 50 MB downloaded once) that needs a graphics card with
  Vulkan or Metal; without one, the first pass alone. Made once, with a progress bar, before you press Play: about 5 minutes on a Mac
  mini (M4), 7 minutes on a MacBook (M1); about 400 MB on disk, about 2 GB of memory while it is made. No artwork is in the kit. Measured on a MacBook (M1) at 4x in six levels: the same speed
  as without it, about 1.5 GB of memory instead of 0.7 GB. On a Mac mini (M4) at 4x, counted by script over the menus in five
  languages, the intro, the warp room and 38 levels and boss arenas: 99 % of the textured shapes use the new textures, each scene 97
  to 100 % except level 18, 81 %. Thirty minutes in a row: no stop, 49.75 steps a second, 1.6 to 1.85 GB of memory, two very short
  sound gaps.
- **Widescreen 16:9**, off by default: more of the scene on both sides.

### Changed

- The engine is updated: on macOS and Linux the setup looks for Python 3.11 or newer by itself.

### Known issues

- With HD textures, level 18 keeps the original picture on about one textured shape in five.
- Thin black gaps can show in the ground far away (seen in Toad Village, also in 0.1.0): the game itself leaves a triangle out at that
  distance. Not compared with a console.

## 0.1.0 - 2026-12-26

### Added

- The European disc (SCES-01420) built into a native program from your own disc, with the free OpenBIOS.
- The game's memory card saves.

### Known issues

- One level was finished in the tests, Toad Village, by a script using save states and retries, not in one go. The other levels and the
  bosses were not finished or not tried.
- The game was not built or played on Windows or Linux, and not played by a person.
- The setup needs Python 3.11 or newer first on the PATH: with an older one, such as the 3.9 of macOS, the build stops. The next version
  finds a newer Python by itself.
