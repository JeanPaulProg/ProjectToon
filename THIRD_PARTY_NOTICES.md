# Third-party notices

Toon Player's own code and artwork are released under the MIT License (see `LICENSE`).
The downloadable builds also include the following software, each under its own license.
Their full license texts are in the `LICENSES/` folder. In the downloads, this file
and those texts are in `_internal/licenses/`.

| Component | Used for | License |
| --- | --- | --- |
| [Qt 6](https://www.qt.io/) and [PySide6](https://doc.qt.io/qtforpython-6/) | Window, widgets and audio playback | LGPL-3.0 (`LICENSES/LGPL-3.0.txt`, which builds on `LICENSES/GPL-3.0.txt`) |
| [FFmpeg](https://ffmpeg.org/) (shipped with Qt Multimedia) | Decoding audio files | LGPL-2.1 or later (`LICENSES/LGPL-2.1.txt`) |
| [Python](https://www.python.org/) | Runs the app | Python Software Foundation License |
| [Fantasque Sans Mono](https://github.com/belluzj/fantasque-sans) (Nerd Font build) | Interface font | SIL Open Font License 1.1 (`src/toon_player/assets/fonts/OFL.txt`) |

## Replacing the Qt and FFmpeg libraries

Qt and FFmpeg are not modified and are linked dynamically: they are separate library
files inside the app folder (`_internal/` in the Windows build; `usr/lib/toon-player/_internal/`
inside the AppImage). You may replace them with your own compatible builds.

The source code of these libraries is available from their projects:

- Qt: <https://download.qt.io/official_releases/qt/>
- PySide6: <https://download.qt.io/official_releases/QtForPython/>
- FFmpeg: <https://ffmpeg.org/download.html>

The source code of Toon Player itself, and the recipe used to build the downloads
(`packaging/`), are in this repository.
