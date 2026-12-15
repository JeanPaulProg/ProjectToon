# Toon Player

A mini music player for the desktop, styled like a 1930s cartoon TV set.
Built with Python and PySide6 (Qt 6). Runs on Linux and Windows.

<p align="center">
  <img src="docs/screenshots/player.png" alt="Toon Player playing a song" width="300">
  &nbsp;
  <img src="docs/screenshots/player-with-list.png" alt="Toon Player with the playlist panel open" width="520">
</p>

## Features

- **Play a folder:** pick a folder and its audio files become the playlist (MP3, FLAC, OGG, WAV, M4A).
- **Playback controls:** play / pause, previous / next, and auto-advance to the next song.
- **Seek bar:** drag the handle or click anywhere on the bar to jump there.
- **Volume:** slider and a mute button.
- **Playlist panel:** slides out from the side, highlights the current song, and plays any song on double-click.
- **Remembers your music:** the last folder loads on start, without playing on its own.
- **Handles bad files:** damaged files are skipped and crossed out in the list, and unreadable folders show a clear message instead of crashing.
- **Custom look:** frameless, transparent window drawn from SVG artwork, with its own font and icons.

## Download

Get the latest build from the [Releases page](https://github.com/JeanPaulProg/ProjectToon/releases).

| System | File | How to run |
| --- | --- | --- |
| Linux (x86-64, glibc 2.35 or newer) | `ToonPlayer-<version>-x86_64.AppImage` | Make it executable (`chmod +x ToonPlayer-*.AppImage`) and open it |
| Windows 10/11 (64-bit) | `ToonPlayer-<version>-setup.exe` | Run the installer; it needs no administrator rights |

The Windows installer is not code-signed, so SmartScreen may warn about it. Choose **More info → Run anyway**.

## Run from source

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/JeanPaulProg/ProjectToon.git
cd ProjectToon
uv sync
uv run proyecto-toon
```

## Development

```bash
uv run pytest                              # tests (they run without a screen)
uv run ruff format && uv run ruff check    # formatting and linting
uv run pyinstaller packaging/toon-player.spec --noconfirm   # build dist/toon-player/
```

Every pushed `v*` tag runs a GitHub Actions workflow that tests the app and builds the
AppImage on Ubuntu 22.04 and the installer on Windows (PyInstaller + Inno Setup).

## How it is built

```text
src/toon_player/
├── app.py        # entry point: QApplication, font and style sheet
├── player.py     # what the player does: playlist, playback, next / previous
├── window.py     # what you see: the window, widget placement and signal wiring
├── widgets.py    # custom-painted pieces: buttons, artwork, playlist rows
├── style.qss     # colors and fonts of text, sliders and the list
└── assets/       # SVG artwork, icons and the bundled font
```

- **Logic and interface are separate.** `player.py` never imports the window: it exposes
  methods and Qt signals, and the window reacts to them. The interface was fully
  redesigned without touching the player logic.
- **Pure functions for the testable parts.** Finding audio files, formatting times,
  choosing the next or previous song and turning a click into a position have no Qt
  dependencies, so they are covered by plain pytest tests. Window behavior is tested
  with Qt's offscreen platform.
- **A fixed drawing instead of layouts.** The TV set is one SVG of fixed size, so
  widgets are placed by coordinates over it, on a transparent, frameless window.
- **Wayland-friendly.** The window is dragged with `startSystemMove()`, which works on
  Wayland compositors, where moving a window yourself is not allowed.

## Roadmap

- [x] Working prototype with default widgets
- [x] v1.0: custom 1930s design, packaged for Linux and Windows
- [ ] v1.1: an original animated character on the screen that reacts to the music
- [ ] Later: cover art, shuffle, playlists, search

## License

[MIT](LICENSE) © 2026 JeanPaulProg.
The downloads also include Qt, PySide6, FFmpeg and a font under their own licenses;
see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
