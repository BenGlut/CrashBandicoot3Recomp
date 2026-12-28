Crash Bandicoot 3 - Warped Recompiled 0.3.1: updating over your folder works. For the European disc (SCES-01420).

**Install:** unpack your system's kit, start it, choose your own `.cue`, then "Generate & rebuild".
No game data included; no PlayStation BIOS needed (OpenBIOS is bundled).

**Updating from 0.2.0 or 0.3.0:** unzip into your folder and start the game. The setup window asks to rebuild; your saves,
settings and mods stay. From 0.1.0 it was not tried: use a new folder and copy your memory cards.

**Fixed**

- Updating over an older folder could keep parts of the older version. Everything is now built again.
- macOS: a very short gap in the sound the first time a part of the game was played.
- A folder moved or copied after its setup can be updated again (engine repair, not tried with this game).
- macOS with a Python from python.org and no certificates: the setup can download what it needs (not tried in a kit).

**Since 0.2.0:** level 18 is in HD, less memory is used, and **Playable Replays** is off by default (you can delete the
old files in `saves/replays`).

**Measured** by script, HD Textures at 4x, Mac mini (M4), nothing compiled beforehand: two 5-minute runs, 49.7 to 49.8 steps
a second (the disc runs at 50), no sound gap. In 30 minutes with other games running on the same Mac: no stop, five very short gaps.

**Tested on macOS (Apple Silicon) by scripts, not by a person:** title menu, New Game, the warp room, save and load; after updating
from 0.2.0 and from 0.3.0, the saved game and a save state load.

**Not tested:** finishing other levels and bosses, languages other than English past the warp room, Windows and Linux (kits only built and
checked), 16:9 level by level.

**Known:** thin black gaps can show in the ground far away: the game itself leaves a triangle out at that distance. After
loading a save state, a few textures stay in the original picture (level 18: 95 % in HD instead of 100 %), not new in 0.3.1.

Changes: CHANGELOG.md.
