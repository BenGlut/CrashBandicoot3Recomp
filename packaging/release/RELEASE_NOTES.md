Crash Bandicoot 3 - Warped Recompiled 0.3.0: HD textures in level 18, less memory, and updating over your old folder. For the European
disc (SCES-01420).

**Install:** unpack the kit for your system, start the program, choose your own `.cue` in the setup window, then "Generate & rebuild".
No game data and no PlayStation BIOS is included or needed (OpenBIOS is bundled).

**Updating from 0.2.0:** on macOS, unpack over your folder, start the program and click "Generate & rebuild" (it asks for it): your
saves and mods stay, and the HD pack is made again once. On Windows and Linux, where that was not tried, unpack into a new folder and
copy your `saves` folder there.

**Fixed**

- A kit unpacked over an older one kept running the old game.
- HD textures: right after the pack was made, **Play** was refused until you opened the launcher again.
- HD textures: level 18 kept the original picture on about one textured shape in five, because of its water. It is now in HD.

**Changed**

- The game is built without the engine's diagnostic recorders, which filled memory as you played.
- **Playable Replays** is off by default. 0.1.0 and 0.2.0 recorded every game in `saves/replays`: you can delete those files.

**Measured** by script on a Mac mini (M4), HD Textures at 4x: 30 minutes without a stop (a boss arena, then levels entered from the
warp room), 49.5 to 49.8 steps a second (the European disc runs at 50), two very short sound gaps, 1.05 to 1.25 GB of memory (0.2.0:
1.6 to 1.85 GB).

**Tested on macOS (Apple Silicon) by scripts, not by a person:** title menu, New Game, the warp room, save and load, a 0.2.0 save after
updating, and Toad Village finished with save states and retries.

**Not tested:** finishing other levels and bosses, languages other than English past the warp room, Windows and Linux (kits built and
checked, not played), 16:9 level by level.

**Known:** thin black gaps can show in the ground far away: the game itself leaves a triangle out at that distance.

Changes: CHANGELOG.md.
