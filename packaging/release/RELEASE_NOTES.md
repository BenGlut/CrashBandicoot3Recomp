Crash Bandicoot 3 - Warped Recompiled 0.3.0: HD textures in level 18, less memory, and updating over your old folder. For the European
disc (SCES-01420).

**Install:** unpack the kit for your system, start the program, choose your own `.cue` in the setup window, then "Generate & rebuild".
No game data is included; no PlayStation BIOS is needed (OpenBIOS is bundled).

**Updating from 0.2.0:** on macOS, unpack over your folder, start the program and click "Generate & rebuild" when it asks: saves
and mods stay, and the HD pack is made again once. On Windows and Linux, where that was not tried, unpack into a new folder and
copy your `saves` folder there.

**Fixed**

- A kit unpacked over an older one kept running the old game.
- HD textures: right after the pack was made, **Play** was refused until you opened the launcher again.
- HD textures: level 18, because of its water, kept some original pictures and ran at a third of the speed on a
  MacBook (M1). Now all HD, full speed.

**Changed**

- The game is built without the engine's diagnostic recorders, which used up memory.
- **Playable Replays** is off by default. 0.1.0 and 0.2.0 recorded every game in `saves/replays`: you can delete those files.

**Measured** by script, HD Textures at 4x. Mac mini (M4), 30 minutes without a stop: 49.5 to 49.8 steps a second (the European disc
runs at 50), two very short sound gaps, 1.05 to 1.25 GB of memory. MacBook (M1), seven levels: 49.7 steps a second, 1.0 to 1.2 GB (0.2.0:
1.6 to 1.7 GB).

**Tested on macOS (Apple Silicon) by scripts, not by a person:** title menu, New Game, the warp room, save and load, a 0.2.0 save after
updating, and Toad Village finished with save states and retries.

**Not tested:** finishing other levels and bosses, languages other than English past the warp room, Windows and Linux (kits built and
checked, not played), 16:9 level by level.

**Known:** thin black gaps can show in the ground far away: the game itself leaves a triangle out at that distance.

Changes: CHANGELOG.md.
