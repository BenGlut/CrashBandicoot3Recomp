Crash Bandicoot 3 - Warped Recompiled 0.3.0: HD textures in level 18, less memory, and updating over your old folder. For the European
disc (SCES-01420).

**Install:** unpack your system's kit, start the program, choose your own `.cue` in the setup window, then "Generate & rebuild".
No game data included; no PlayStation BIOS needed (OpenBIOS is bundled).

**Updating from 0.2.0:** on macOS, unpack over your folder, start and click "Generate & rebuild" when asked: saves
and mods stay, the HD pack is remade once. Windows and Linux (not tried): unpack into a new folder and copy `saves` there.
If you moved or renamed the folder after the installation, unpack into a new one.

**Fixed**

- A kit unpacked over an older one kept running the old game.
- HD textures: right after making the pack, **Play** was refused until you reopened the launcher.
- HD textures: level 18's water stayed original and the level ran at a third of the speed on a MacBook (M1). Fixed.

**Changed**

- The game is built without the engine's diagnostic recorders, which filled memory.
- **Playable Replays** is off by default. Earlier versions recorded every game in `saves/replays`: you can delete those files.

**Measured** by script, HD Textures at 4x. Mac mini (M4), 30 minutes without a stop: 49.5 to 49.8 steps a second (the disc
runs at 50), 1.05 to 1.25 GB of memory. MacBook (M1), seven levels: 49.7 steps a second, 1.0 to 1.2 GB (0.2.0: 1.6 to 1.7 GB).
Sound, Mac mini (M4): two gaps in 30 minutes with other work on the machine.

**Tested on macOS (Apple Silicon) by scripts, not by a person:** title menu, New Game, the warp room, save and load, a 0.2.0 save after
updating, and Toad Village finished with save states and retries.

**Not tested:** finishing other levels and bosses, languages other than English past the warp room, Windows and Linux (kits built and
checked, not played), 16:9 level by level.

**Known:** thin black gaps can show in far ground: the game itself leaves a triangle out there.

Changes: CHANGELOG.md.
