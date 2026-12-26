# Changelog

Newest first. Versions follow `0.MINOR.PATCH`: MINOR for something new for the player, PATCH for corrections only.

## 0.1.0 - 2026-12-26

### Added

- The European disc (SCES-01420) built into a native program from your own disc, with the free OpenBIOS.
- The game's memory card saves.

### Known issues

- One level was finished in the tests, Toad Village, by a script using save states and retries, not in one go. The other levels and the
  bosses were not finished or not tried.
- The game was not built or played on Windows or Linux, and not played by a person.
- The setup needs Python 3.11 or newer first on the PATH: with an older one, such as the 3.9 of macOS, the build stops. The next version
  finds a newer Python by itself.
