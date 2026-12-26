# Crash Bandicoot 3 - Warped Recompiled

![Our logo: rings around a play sign, and the name](docs/logo.svg)

Crash Bandicoot 3 - Warped for the PlayStation (Europe (PAL), disc SCES-01420), translated to native code for macOS, Windows and Linux with
[psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp). The game is built on your computer from your own disc.

> [!IMPORTANT]
> **You need your own copy of the game.** This project contains no game code or data
> from the disc. The game is built on your computer from your disc image.

## Contents

- [What it looks like](#what-it-looks-like)
- [What works](#what-works)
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

<p align="center"><sub>Pictures from this port, at the original resolution.</sub></p>

## What works

| Area | State |
|---|---|
| **Start** | Title menu, New Game, intro and warp room, reached on macOS by script |
| **Levels** | Toad Village was finished by a script, **with save states and retries** (109 seconds of play, 56 falls retried), and its crystal was saved on the memory card. It was not finished in one go. Orient Express is entered and ridden, not finished |
| **Speed** | 31 minutes in Orient Express at 49.7 steps a second (the European disc runs at 50); not compared with a console |
| **Sound** | One gap in the sound buffer in those 31 minutes (no real sound device in that run); 2 minutes on a real sound device with the kit: none. Not listened to by a person |
| **Memory card** | Saved, quit, loaded the saved game, also with the macOS kit from GitHub |
| **macOS** | Kit unpacked, built by the two commands below and run by script (Apple M1); the setup window itself was not tried |
| **Windows** | The kit's setup program starts on a clean GitHub runner; the game was not built or played |
| **Linux** | Kit built, not tried |
| **BIOS** | None to find: the free OpenBIOS comes with the kit |
| **Languages** | The title menu has a language choice; only English was run |
| **Not tested** | Other levels, bosses, credits, the Spyro demo code, controllers |

This is a **first version**. Scripts played it; no person has played it yet. No widescreen, no higher frame rate and no HD textures:
the game runs as on the console, 25 pictures a second. Tell us how far you get:
[open an issue](https://github.com/BenGlut/CrashBandicoot3Recomp/issues) with your system and the place in the game.

## Play in four steps

### 1. Download the game for your system

| macOS | Windows | Linux |
|:---:|:---:|:---:|
| Apple Silicon (M1 or newer) | Windows 10 / 11, 64-bit | x64 |
| `…-macos-arm64.zip` | `…-windows-x64.zip` | `…-linux-x64.zip` |
| **Built and played by a script** | Built and checked automatically, not yet played | Built automatically, not yet played |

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
| **Linux** | Install `cmake`, `ninja`, `python3` (3.11 or newer) and `gcc`/`g++` (or `clang`) from your package manager. |

```bash
xcode-select --install
```

```bash
brew install cmake ninja python
```

### 4. Start the game and let it build itself

1. In the folder you unzipped, open **`Crash_Bandicoot_3_Warped`** (`.exe` on Windows).
2. In the setup window, click **Browse Disc** and choose your `.cue` file. Leave the BIOS as it is.
3. Click **Generate & rebuild** and wait: **2 to 3 minutes** on an Apple Silicon Mac (measured on an M1). The first build needs an
   internet connection: it fetches the sources of two small libraries (libwebp and lz4).
4. The launcher opens by itself. Start the game.

Your saves are the memory card files in the folder you unzipped: in **`saves`**, or in **`build-release/saves`** if you changed
settings in the setup window. Keep a copy of them before you change version.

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

Python is too old: it must be 3.11 or newer, and the one that comes with macOS is not. Install a newer one with
`brew install python`, then open the game from a new Terminal window. `python3 --version` shows which one is used.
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
