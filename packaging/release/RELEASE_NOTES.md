Crash Bandicoot 3 - Warped Recompiled 0.4.0: HD textures stay after loading a save state. For the European disc (SCES-01420).

**Install:** unpack your system's kit, start it, choose your own `.cue`, then "Generate & rebuild".
No game data included; no PlayStation BIOS needed (OpenBIOS is bundled).

**Updating from 0.3.1:** unzip into your folder and start the game. The setup window asks to rebuild; your saves, settings, mods and
texture packs stay. From older versions this kit was not tried: keep a copy of your memory cards.

**Fixed**

- With HD textures, the picture stays in HD after a save state is loaded. A state made with 0.3.1 or older still shows a few textures
  in the original pictures until the game loads new ones.

**Changed**

- Newer engine. Another pressing of the disc with the same game program is accepted by the setup (not tried: no other pressing here).

**Measured** by script, HD Textures at 4x, Mac mini (M4):

- Level 18 after loading a state: 100 % in HD (0.3.1: 96 %).
- Menus, warp room, 38 levels and boss arenas: 99.7 % in HD; one level (0F) 97 to 99.9 % by the run, as with 0.3.1.
- Main thread: 38 to 41 % of a core, as in 0.3.1.
- 5 minutes with nothing compiled beforehand: 49.7 to 49.8 steps a second (the disc runs at 50), no sound gap.
- 30 minutes with other games running on the same Mac: no stop, 49.2 to 49.8 steps a second, four very short sound gaps.

**Tested on macOS (Apple Silicon) by scripts, not by a person:** title menu, New Game, the warp room, save and load; after updating
from 0.3.1, the saved game and a save state load.

**Not tested:** finishing other levels and bosses, languages other than English past the warp room, Windows and Linux (kits only built and
checked), 16:9 level by level.

**Known:** thin black gaps can show in the ground far away: the game itself leaves a triangle out at that distance.

Changes: CHANGELOG.md.
