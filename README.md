# Crash Bandicoot 3 - Warped Recompiled

![Our logo: rings around a play sign, and the name](docs/logo.svg)

Crash Bandicoot 3 - Warped for the PlayStation (Europe (PAL), disc SCES-01420), translated to native code for macOS, Windows and Linux with
[psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp). The game is built on your computer from your own disc.

![The title menu, from the running port](docs/title.png)

> [!IMPORTANT]
> You need your own copy of the game. No code, picture or sound from the disc is stored here or in the downloads.

> [!NOTE]
> First version. Run by test scripts on macOS (Apple Silicon); not played by a person, and no level finished yet. The Windows and Linux kits
> are built but the game was not built or played there. See [Status](#status).

## Contents

- [Play in four steps](#play-in-four-steps)
- [Once it is installed](#once-it-is-installed)
- [Status](#status)
- [Build from source](#build-from-source)
- [Credits](#contributors-and-credits)
- [License](#license)

## Play in four steps

1. Download the kit for your system from the releases of this repository and unpack it.
2. Have an image of your disc: a `.cue` file with its `.bin` file.
3. Install the build tools. macOS: `xcode-select --install`, then `brew install cmake ninja python`. Linux: CMake, Ninja, Python 3.11 or
   newer, GCC or Clang. Windows: nothing to install.
4. Start `Crash_Bandicoot_3_Warped`, click "Browse Disc", choose your `.cue`, then "Generate & rebuild". The first build takes a few minutes and needs an internet connection:
   it fetches the sources of two small libraries (libwebp and lz4).

The free OpenBIOS comes with the kit: no PlayStation BIOS is needed.

## Once it is installed

- **Saves** are on the game's memory cards, in `saves` beside the program, or in `build-release/saves` when the setup window saved your
  settings. Keep that folder when you unpack a new version.
- **Controls:** a gamepad, or the keyboard as shown in the setup window.

## Status

| Area | State |
|---|---|
| Title menu, New Game, intro | Reached on macOS by script |
| Warp room, first five levels' pads | Reached on macOS by script |
| Orient Express | Entered and ridden on macOS by script; **not finished** |
| Save and load | Saved, quit, loaded the saved game on macOS by script, also with the macOS kit from GitHub |
| macOS kit | Unpacked, built by the two commands below and run by script (Apple M1); the setup window itself was not tried |
| Speed and sound | 31 minutes in Orient Express at 49.7 steps a second, one gap in the sound buffer (no real sound device in that run); 2 minutes on a real sound device with the kit: no gap. Not compared with a console |
| Other levels, bosses, credits | Not tested |
| Spyro demo (button code on the title screen) | Not tested |
| Languages other than English | Not tested |
| Controllers, sound on a speaker | Not tested by a person |
| Windows | The kit's setup program starts on a clean GitHub runner; the game was not built or played |
| Linux | Kit built, not tried |

No widescreen, no higher frame rate and no HD textures in this version: the game runs as on the console, 25 pictures a second.

## Build from source

```bash
git clone --recursive https://github.com/BenGlut/CrashBandicoot3Recomp
cd CrashBandicoot3Recomp
python3 psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . --disc "path/to/your disc.cue"
python3 psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . --build-dir build-release --exe-basename Crash_Bandicoot_3_Warped
```

It needs a C and C++ compiler, CMake, Ninja and Python 3.11 or newer. [NOTES.md](NOTES.md) explains how the game is made and how it was
tested.

## Contributors and credits

- [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp), the translator and runtime (PolyForm Noncommercial), and its launcher
  [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui) (MIT, Matthew Stanley).
- [OpenBIOS](https://github.com/grumpycoders/pcsx-redux) by the PCSX-Redux authors (MIT).
- Others who worked on this game before, on the USA disc; looked at, no code or data taken:
  [alexbeavs-ps1-ports](https://github.com/alexbeavs-ps1-ports/crash-bandicoot-3-warped-recomp),
  [Westseax](https://github.com/Westseax/Crash3-Warped-Recompiled), [SomeoneIsWorking](https://github.com/SomeoneIsWorking/psx-crash).

## License

[PolyForm Noncommercial](LICENSE) for this repository's own work. Required Notice: Copyright BenGlut
(https://github.com/BenGlut/CrashBandicoot3Recomp)

## Legal

Unofficial fan project. Crash Bandicoot 3 - Warped belongs to its owners; this project is not affiliated with them.
