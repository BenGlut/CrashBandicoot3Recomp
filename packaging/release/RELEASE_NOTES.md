Crash Bandicoot 3 - Warped Recompiled 0.3.0: HD textures in level 18, and less memory. For the European disc (SCES-01420).

**Install:** unpack your system's kit, start it, choose your own `.cue`, then "Generate & rebuild".
No game data included; no PlayStation BIOS needed (OpenBIOS is bundled).

**Updating from 0.2.0: unzip into a new folder**, set up from your disc again and copy your memory cards from the old folder.
Unzipped over the old one, parts of 0.2.0 can stay although the window says it is done.

**Fixed**

- A kit unpacked over an older one did not ask to rebuild.
- HD textures: **Play** was refused right after the pack was made.
- HD textures: level 18 is now all HD, and at full speed on a MacBook (M1).

**Changed**

- The game is built without the engine's diagnostic recorders, which filled memory.
- **Playable Replays** is off by default. Earlier versions recorded every game in `saves/replays`: you can delete those files.

**Measured** by script, HD Textures at 4x. Mac mini (M4), 30 minutes without a stop: 49.5 to 49.8 steps a second (the disc
runs at 50), 1.05 to 1.25 GB of memory. MacBook (M1), seven levels: 49.7 steps a second, 1.0 to 1.2 GB (0.2.0: 1.6 to 1.7 GB).
Sound, Mac mini (M4): two gaps in each of two 30-minute runs, other work beside. A very short gap in the sound can happen the first time a part of the game is played on a Mac; the cause is known and
repaired in the next version.

**Tested on macOS (Apple Silicon) by scripts, not by a person:** title menu, New Game, the warp room, save and load, a 0.2.0 save after
updating, and Toad Village finished with save states and retries.

**Not tested:** finishing other levels and bosses, languages other than English past the warp room, Windows and Linux (kits built and
checked, not played), 16:9 level by level.

**Known:** thin black gaps can show in the ground far away: the game itself leaves a triangle out at that distance.

Changes: CHANGELOG.md.
