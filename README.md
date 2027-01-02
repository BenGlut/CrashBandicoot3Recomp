<h1 align="center">Crash Bandicoot 3 - Warped Recompiled</h1>

<p align="center">
  <b>The 1998 PlayStation platform game, running as a native program on your computer.</b><br>
  High resolution, original speed, no BIOS to find. Built from <i>your own</i> disc.
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/crash-bandicoot-3-warped/"><img src="docs/readme/site.svg" width="460" alt="Visit the game page: videos, features and install guide"></a>
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/crash-bandicoot-3-warped/install/macos/"><img src="docs/readme/macos.svg" height="44" alt="Install on macOS"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/crash-bandicoot-3-warped/install/windows/"><img src="docs/readme/windows.svg" height="44" alt="Install on Windows"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/crash-bandicoot-3-warped/install/linux/"><img src="docs/readme/linux.svg" height="44" alt="Install on Linux"></a>
  <a href="https://discord.gg/Ad9BwSzctP"><img src="docs/readme/discord.svg" height="44" alt="Join the Discord"></a>
</p>

<p align="center">
  <a href="https://github.com/BenGlut/CrashBandicoot3Recomp/releases/latest"><img src="https://img.shields.io/github/v/release/BenGlut/CrashBandicoot3Recomp?label=version&color=e0503e" alt="Latest version"></a>
  <a href="https://github.com/BenGlut/CrashBandicoot3Recomp/releases"><img src="https://img.shields.io/github/downloads/BenGlut/CrashBandicoot3Recomp/total?color=555" alt="Downloads"></a>
</p>

<p align="center">
  <img src="docs/readme/hero.webp" alt="Crash spins and jumps through Toad Village. A line moves across the picture: the resolution of the console on its left, the recompiled game on its right" width="880">
</p>

<p align="center"><sub>Recorded from this port, 25 pictures a second as on the console. Left of the line: the resolution of the console. Right: the recompiled game, 4x, with the original textures.</sub></p>

<div align="center">

| <img src="docs/readme/start.svg" width="36" height="36" alt=""> | <img src="docs/readme/resolution.svg" width="36" height="36" alt=""> | <img src="docs/readme/speed.svg" width="36" height="36" alt=""> | <img src="docs/readme/region.svg" width="36" height="36" alt=""> |
|:---:|:---:|:---:|:---:|
| **No BIOS to find** | **High resolution** | **Original speed** | **5 languages** |

**Languages in the game:** 🇬🇧 English · 🇫🇷 French · 🇩🇪 German · 🇪🇸 Spanish · 🇮🇹 Italian

**The disc you need:** `Crash Bandicoot 3 - Warped (Europe, Australia) (En,Fr,De,Es,It)`, reference SCES-01420. The reference is printed on the disc and on its box.

</div>

<p align="center">
  The guide in your language:
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/crash-bandicoot-3-warped/">English</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/fr/games/crash-bandicoot-3-warped/">Français</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/de/games/crash-bandicoot-3-warped/">Deutsch</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/es/games/crash-bandicoot-3-warped/">Español</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/it/games/crash-bandicoot-3-warped/">Italiano</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/pt/games/crash-bandicoot-3-warped/">Português</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/pl/games/crash-bandicoot-3-warped/">Polski</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/ru/games/crash-bandicoot-3-warped/">Русский</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/zh/games/crash-bandicoot-3-warped/">中文</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/ja/games/crash-bandicoot-3-warped/">日本語</a>
</p>

> [!IMPORTANT]
> **You need your own copy of the game.** This project contains no game code or data
> from the disc. The game is built on your computer from your disc image.

## Contents

- [What it looks like](#what-it-looks-like)
- [What works](#what-works)
- [HD textures and 16:9](#hd-textures-and-169)
- [Play in four steps](#play-in-four-steps)
- [Controls](#controls)
- [Troubleshooting](#troubleshooting)
- For developers: [build from source](#build-from-source), [framework](#framework), [repository layout](#repository-layout)
- [Credits](#credits), [license](#license) and [legal](#legal)

## What it looks like

| | | |
|:---:|:---:|:---:|
| <img src="docs/screenshots/title.png" alt="The title menu"> | <img src="docs/screenshots/warp-room.png" alt="Crash on the pads of the first warp room, under Orient Express"> | <img src="docs/screenshots/level-1.png" alt="Crash runs along the water in Toad Village"> |
| <img src="docs/screenshots/level-2.png" alt="Crash runs towards the tents of Toad Village"> | <img src="docs/screenshots/level-3.png" alt="Crash beside a checkpoint crate and a pit"> | <img src="docs/screenshots/save.png" alt="The save screen of the memory card"> |

<p align="center"><sub>Pictures from this port at 4x the resolution of the console, the default of the launcher.</sub></p>

## What works

| Area | State |
|---|---|
| **Start** | Title menu, New Game, intro and warp room, reached on macOS by script |
| <img src="docs/readme/i-played.svg" width="24" height="24" alt=""> **Levels** | Toad Village was finished by a script, **with save states and retries** (109 seconds of play, 56 falls retried), and its crystal was saved on the memory card. It was not finished in one go. Orient Express is entered and ridden, not finished. For the HD count, 38 levels and boss arenas were asked by their number and counted at their start, not played |
| <img src="docs/readme/i-speed.svg" width="24" height="24" alt=""> **Speed** | 31 minutes in Orient Express at 49.7 steps a second (the European disc runs at 50); not compared with a console |
| <img src="docs/readme/i-start.svg" width="24" height="24" alt=""> **Sound** | One gap in the sound buffer in those 31 minutes (no real sound device in that run); 2 minutes on a real sound device with the kit: none. Not listened to by a person |
| <img src="docs/readme/i-adds.svg" width="24" height="24" alt=""> **Memory card** | Saved, quit, loaded the saved game, also with the macOS kit from GitHub. The game saved after Toad Village on the project's build loaded in that kit: 1 %, 1 crystal |
| **macOS** | With the 0.3.0 kit built by GitHub on a Mac mini (M4), by script: **Generate & rebuild** (under 3 minutes, build tools already installed), **Confirm BIOS and Disc**, **HD Textures** on in **Mods**, **Play** right after, in the same launcher. With the 0.3.1 kit unzipped over a 0.2.0 and over a 0.3.0 folder installed after that kit was made: the saved game and a save state load, and the program and its compiler come out as in a new folder. With 0.4.0 unzipped over a 0.3.1 folder: the saved game, the settings, an own texture pack and a save state of 0.3.1 load. Choosing the disc in the file dialog was not tried |
| **Windows** | 0.4.0 built on a Windows 11 PC (Core i5-6500, Intel HD Graphics 530), driven by a script (15 minutes): title, new game, intro, and Crash walking in the warp room. No level, memory card, HD textures or sound tested there |
| **Linux** | Public 0.5.0 kit built and started by script on Ubuntu 24.04.5 x86_64; the intro and a medieval level demo were visually checked. No level completion, speed, sound, HD textures, saves or settings tested. [Validation details](docs/linux-validation.md) |
| <img src="docs/readme/i-disc.svg" width="24" height="24" alt=""> **BIOS** | None to find: the free OpenBIOS comes with the kit |
| <img src="docs/readme/i-region.svg" width="24" height="24" alt=""> **Languages** | The title menu has a language choice. English is what was played through; French, German, Spanish and Italian were run by a script up to the warp room |
| **Not tested** | Finishing the other levels and the bosses, credits, the Spyro demo code, controllers |

This is an **early version**. Scripts played it; no person has played it yet. No higher frame rate: the game runs at 25 pictures a
second as on the console, drawn at 4 times its resolution by default. Since 0.5.0 the console's dithering, a fine grain that shows as a
checkerboard at that size, is off by default; it can be turned back on. [HD textures and 16:9](#hd-textures-and-169) are switches, off
until you turn them on. Thin black gaps can show in the ground far
away: the game's own data leaves triangles out there. **Fill ground gaps**, under **Mods** (off by default too), draws them: compared by
script at the start of eight levels on a Mac mini, it closed the strips seen in three of them, and a few thin ones remain far down one
path. It was not compared with a console. Tell us how far you get:
[open an issue](https://github.com/BenGlut/CrashBandicoot3Recomp/issues) with your system and the place in the game.

## HD textures and 16:9

Both are **off** until you turn them on, in the launcher, under **Mods**.

<p align="center"><img src="docs/readme/hd.webp" width="880" alt="The same moments on a desert road and on the water: original textures left of a moving line, HD textures right of it"></p>
<p align="center"><sub>Recorded from this port by a script, the same moments twice, 25 pictures a second, 4x. Left of the line: the original textures. Right: HD Textures. The jet ski waits at the start.</sub></p>

<p align="center"><img src="docs/readme/hd-still.webp" width="600" alt="The top of a crate, close up: original textures on the left, HD textures on the right"></p>
<p align="center"><sub>The top of a crate, enlarged from the same moment: original textures (left), HD Textures (right).</sub></p>

**HD Textures (from your disc).** The game's textures, made 4 times larger on your computer from your own disc. No artwork is downloaded
or included. Turn the switch on, wait for the progress bar, then press **Play**. It is made once.

| | |
|---|---|
| **Time, once** | About 5 minutes on a Mac mini (M4), 7 minutes on a MacBook (M1) |
| **Disk** | About 400 MB |
| **Memory while it is made** | About 2 GB |
| **While you play** | On a MacBook (M1) at 4x, one minute in each of seven levels, by script: full speed and 1.0 to 1.2 GB of memory. 0.2.0 on the same Mac used 1.6 to 1.7 GB and ran level 18 at a third of the speed |
| **Needs** | The OpenGL renderer. For the second pass (AI), a graphics card with Vulkan or Metal; without one you get the first pass alone |

The first pass cleans up and rounds the outlines, the second is an AI (Real-ESRGAN, about 50 MB downloaded once). Measured on macOS
only.

**How much shows in HD.** Counted by script on a Mac mini (M4) at 4x, over the menus (five languages), the intro, the warp room and the
start of 38 levels and boss arenas, with 0.4.0: 99.7 % of what is drawn with a texture uses the new one, each scene 99 to 100 % but one level (0F), which
counts 97 % in some runs (repaired in 0.5.0: 100 % at its start in 5 runs of 5).
With that repair, about 18 minutes of play in five levels entered through their portals counted 99.1 to 100 % a level. Level 18, whose water stayed in the original pictures in
0.2.0, is now in HD like the rest. Thirty minutes in a row (a boss arena, then the start of levels asked by their number, where the script's moves do nothing), with 0.4.0: no stop, 49.2 to 49.8
steps a second, 1.06 to 1.3 GB of memory.
With 0.4.0 and nothing compiled beforehand, 5 minutes with nothing else running: no gap in the sound; 30 minutes with other games
running on the same Mac: no stop, four short gaps. After loading a save state the picture stays in HD; a state made with 0.3.1 or older
still shows a few textures in the original picture (level 18: 96 % in HD instead of 100 %).

**Widescreen 16:9.** More of the scene on both sides. The counters on screen stay where a 4:3 screen has them. Not checked in every
level.

## Play in four steps

### 1. Download the game for your system

| macOS | Windows | Linux |
|:---:|:---:|:---:|
| Apple Silicon (M1 or newer) | Windows 10 / 11, 64-bit | x64 |
| `…-macos-arm64.zip` | `…-windows-x64.zip` | `…-linux-x64.zip` |
| **Built and played by a script** | Built and checked automatically, not yet played | **0.5.0 built and started by script**; [scope](docs/linux-validation.md) |

All three are on the **[latest release page](https://github.com/BenGlut/CrashBandicoot3Recomp/releases/latest)**. Unzip yours into a
folder of its own, for example `Documents/Crash3`.

### 2. Have your disc image ready

You need the **European (PAL) disc, SCES-01420**, as a `.cue` file with its `.bin` file beside it. To make an image from your own disc,
use [redumper](https://github.com/superg/redumper) with a CD drive.

### 3. Install the build tools (once)

The game is compiled on your computer, so it needs a C compiler and a few tools.

| System | What to do |
|---|---|
| **macOS** | Open **Terminal** and run the two lines below. The first one opens an Apple installer: click *Install*. The second needs [Homebrew](https://brew.sh). |
| **Windows** | Nothing: the kit fetches its own tools. |
| **Linux** | A compiler, CMake, Ninja, Python 3.11 or newer, and the development files of zlib, OpenGL, X11, Wayland and the sound system. The command for Ubuntu 24.04 is below. |

```bash
xcode-select --install
```

```bash
brew install cmake ninja python
```

On macOS, if you use a Python from python.org instead, open its `Install Certificates.command` (Applications, Python folder) once **before** the setup. Without certificates the setup
cannot download one of its tools, and the game runs a very small part of its code more slowly.

**Ubuntu 24.04** (tried on a fresh one with the kit of Micro Machines V3: installed, built and started):

```bash
sudo apt install build-essential cmake ninja-build pkg-config python3 zlib1g-dev \
  libgl1-mesa-dev libopengl0 libx11-dev libxext-dev libxrandr-dev libxcursor-dev \
  libxfixes-dev libxi-dev libxss-dev libxtst-dev libxkbcommon-dev libwayland-dev \
  wayland-protocols libdecor-0-dev libasound2-dev libpulse-dev libudev-dev
```

### 4. Start the game and let it build itself

1. In the folder you unzipped, open **`Crash_Bandicoot_3_Warped`** (`.exe` on Windows).
2. In the setup window, click **Browse Disc** and choose your `.cue` file. Leave the BIOS as it is.
3. Click **Generate & rebuild** and wait: **2 to 3 minutes** on an Apple Silicon Mac (measured on an M1 and an M4). The first build needs an
   internet connection: it fetches the sources of two small libraries (libwebp and lz4).
4. The launcher opens by itself and asks you to **confirm the BIOS and the disc** once more: click **Confirm BIOS and Disc**, then
   **Play**.

The game is drawn at 4 times the console's resolution unless you change it: **Settings**, then **Display**, **Internal
resolution**.

Your saves are the memory card files in the folder you unzipped: in **`saves`**, or in **`build-release/saves`** if you changed
settings in the setup window. Keep a copy of them before you change version.

**A new version:** unzip it into your folder and start the game. The setup window says which version the folder holds; **Generate &
rebuild** builds everything again, and your saves, settings and mods stay. Tried by script from 0.4.0 to 0.5.0, from 0.3.1 to 0.4.0, and from 0.2.0 and 0.3.0 to 0.3.1, on a Mac mini;
from 0.1.0 not tried: use a new folder and copy your memory cards.

> [!TIP]
> **macOS says the app "cannot be opened" or "is damaged"?** The download is not signed by Apple. In Terminal, run this once
> on the folder you unzipped (adjust the path), then open the game again:
> ```bash
> xattr -dr com.apple.quarantine ~/Documents/Crash3
> ```

## Controls

A gamepad, or the keyboard:

| Pad | Key | In the game |
|:---:|:---:|---|
| D-pad | Arrow keys | Move; choose in the menus |
| Cross | `X` | Jump; confirm |
| Square | `Z` | Spin |
| Circle | `S` | Crouch, slide |
| Start | `Enter` | Pause |

Every key can be changed in the launcher.

## Troubleshooting

<details>
<summary><b>The build does not accept my disc</b></summary>

Only the European version, SCES-01420, is supported. Choose the `.cue` file, not the `.bin`, and keep both in the same folder with
their names unchanged.
</details>

<details>
<summary><b>"No module named 'tomllib'", or the setup stops at once</b></summary>

The setup needs Python 3.11 or newer. On macOS and Linux it looks for `python3`, `python` and `python3.11` to `python3.14` by
itself; the Python 3.9 that comes with macOS is not enough. Install a newer one (`brew install python` on macOS), then start the
setup again.
</details>

<details>
<summary><b>The build stops while downloading</b></summary>

The first build fetches the sources of libwebp and lz4: it needs an internet connection. Start it again once you are online.
</details>

<details>
<summary><b>Still stuck?</b></summary>

[Open an issue](https://github.com/BenGlut/CrashBandicoot3Recomp/issues) with your system, the step where it stops and the last lines
shown in the terminal.
</details>

## Build from source

The kit is the simple way to play. To work on the project, with the tools of step 3:

```bash
git clone --recursive https://github.com/BenGlut/CrashBandicoot3Recomp
```

```bash
cd CrashBandicoot3Recomp
```

```bash
python3 psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . --disc "path/to/your disc.cue"
```

```bash
python3 psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . --build-dir build-release --exe-basename Crash_Bandicoot_3_Warped
```

## Framework

The game's MIPS code is translated to C ahead of time by [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp), then
compiled for your computer. The launcher is [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui).
[NOTES.md](NOTES.md) explains how the game is made and how it was tested.

## Repository layout

| Path | Contents |
|---|---|
| `game.toml`, `seeds/` | Configuration of the game and list of its functions |
| `tools/` | Checks and the scripts that play the game and measure it |
| `packaging/`, `scripts/` | How the kits are made |
| `docs/` | The pictures of this page |
| `site/` | The facts shown on the players' site |
| `psxrecomp/`, `recomp-ui/` | Framework submodules |
| [`NOTES.md`](NOTES.md), [`CHANGELOG.md`](CHANGELOG.md) | How the game works; what each version brought |

## Credits

- **[psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp)**, the translator and runtime (PolyForm Noncommercial), and its launcher
  **[recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui)** (MIT, Matthew Stanley).
- **[OpenBIOS](https://github.com/grumpycoders/pcsx-redux)** by the PCSX-Redux authors (MIT): the free PlayStation BIOS.
- Others who worked on this game before, on the USA disc; looked at, no code or data taken:
  [alexbeavs-ps1-ports](https://github.com/alexbeavs-ps1-ports/crash-bandicoot-3-warped-recomp),
  [Westseax](https://github.com/Westseax/Crash3-Warped-Recompiled), [SomeoneIsWorking](https://github.com/SomeoneIsWorking/psx-crash).

## License

[PolyForm Noncommercial](LICENSE) for this project's own work. The submodules keep their own licenses. Required Notice: Copyright BenGlut
(https://github.com/BenGlut/CrashBandicoot3Recomp)

## Legal

Unofficial fan project. Crash Bandicoot 3 - Warped belongs to its owners; this project is not affiliated with them.
No game data is distributed here: use a disc you own, and keep the built game for yourself.

<!-- retcomm-readme-raid -->
---

<p align="center">
  <sub><b>R.A.I.D. — Retro AI Development</b> · a Discord for AI-assisted retro reverse-engineering, decomp &amp; recomp</sub>
</p>

<p align="center">
  <a href="https://discord.gg/Ad9BwSzctP"><img src=".github/raid-discord.png" alt="Join the Retro AI Development (R.A.I.D.) Discord" width="200"></a>
</p>
<!-- /retcomm-readme-raid -->
