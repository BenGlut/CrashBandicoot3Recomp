Crash Bandicoot 3 - Warped Recompiled 0.5.0: the thin black gaps in the ground can be filled, a smoother picture, and HD textures that no
longer drop out in some levels. For the European disc (SCES-01420).

**Install:** unpack your system's kit, start it, choose your own `.cue`, then "Generate & rebuild".
No game data included; no PlayStation BIOS needed (OpenBIOS is bundled).

**Updating from 0.4.0:** unzip into your folder and start the game. The setup window asks to rebuild; your saves, settings, mods and
texture packs stay, and a save state made with 0.4.0 loads. From older versions this kit was not tried: keep a copy of your memory cards.

**New**

- **Fill ground gaps**, under **Mods**, off by default: closes the thin black strips that show in the ground far away. A few can remain.

**Changed**

- The console's dithering is off by default: drawn at 4x it showed as a checkerboard. The launcher and the in-game settings can turn it
  back on; a choice you already made is kept.

**Fixed**

- With HD textures, a few textures could stay in the original pictures, depending on what had been played before.

**Measured** by script on a Mac mini (M4), 4x, HD Textures and Fill ground gaps on:

- Five levels, each entered through its portal and played at random for 4 minutes: 49.6 to 50.3 steps a second (the disc runs at 50),
  0.9 to 1.0 GB of memory, 99.1 to 100 % of the textured draws in HD.
- After updating the public 0.4.0 kit, one more minute in each of the five levels: 49.3 to 49.8 steps a second, no sound gap, HD textures
  99.6 to 100 % by minute.
- No sound gap in those runs. The sound was read by a dummy output, not by a real sound device.
- Start of level 0F after five other levels: 100 % in HD in 5 runs of 5 (0.4.0: 97.4 % in one run out of two).
- Menus, warp room, 38 levels and boss arenas: 99.7 % in HD (counted with 0.4.0, same HD pictures).

**Tested on macOS (Apple Silicon) by scripts, not by a person,** with the macOS kit built on our own Mac with the steps of the GitHub build. The play was random: Crash lost all his lives several times and was put
back, and no further level was finished (Toad Village, finished by a script with save states in an earlier version, stays the only one).

**Not tested:** a real sound device, Windows and Linux with 0.5.0 (kits built and checked), the other levels and bosses in play,
languages other than English past the warp room, 16:9 level by level. The ground mod was compared at the start of eight levels only.

**Known:** a level asked by its number (not through its portal) shows its start and takes no order.

Changes: CHANGELOG.md.
