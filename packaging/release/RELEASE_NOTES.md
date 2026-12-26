Crash Bandicoot 3 - Warped Recompiled 0.2.0: HD textures and a 16:9 picture, both off until you turn them on. For the European disc
(SCES-01420).

**Install:** unpack the kit for your system, start the program, choose your own `.cue` in the setup window, then "Generate & rebuild".
No game data and no PlayStation BIOS is included or needed (OpenBIOS is bundled). Updating: keep your `saves` folders.

**New**

- **HD Textures (from your disc)**: the game's textures made 4 times larger on your computer, from your own disc. In the launcher, under
  **Mods**, turn it on, wait for the progress bar, press **Play**. It is made once.
- **Widescreen 16:9**: more of the scene on both sides.
- On macOS and Linux the setup now finds Python 3.11 or newer by itself.

**What HD costs:** once, about 5 minutes on a Mac mini (M4) and 7 minutes on a MacBook (M1), about 400 MB of disk and 2 GB of memory. The
second pass is an AI (Real-ESRGAN, about 50 MB downloaded once) that needs a graphics card with Vulkan or Metal. While you play: the same
speed on a MacBook (M1) at 4x in six levels, and more memory (1.6 to 1.85 GB on a Mac mini (M4)).

**Tested on macOS (Apple Silicon) by test scripts, not by a person:** title menu, New Game, the warp room, saving and loading on the
memory card. Toad Village was finished with save states and retries (not in one go); Orient Express was entered and ridden, not finished.
With HD textures, 38 levels and boss arenas were loaded and drawn (not finished): 99 % of the textured shapes use the new textures, level
18 only 81 %. Thirty minutes in a row without a stop, with two very short sound gaps. The macOS kit of this release was unpacked, built by its setup window and run with HD Textures on, by script, on a Mac mini (M4): under 3 minutes to build, under 6 to make the textures, then the title and the warp room drawn with them.

**Not tested:** finishing the other levels and bosses, languages other than English past the warp room, the game on Windows and Linux (their
kits are built and checked, not played), 16:9 level by level.

**Known:** with HD textures, level 18 keeps the original picture on about one textured shape in five. Thin black gaps can show in the ground
far away: the game itself leaves a triangle out at that distance.

Changes: CHANGELOG.md.
