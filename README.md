# Toon Player

A mini music player inspired by classic desktop players, built with Python and PySide6. The final look will be a 1930s "rubber hose" cartoon style with an original animated avatar.

> Work in progress — currently in the sketch stage.

## Features (planned MVP)

- Frameless, compact window that can be dragged, minimized and closed
- Load a folder of audio files as a playlist
- Play / pause, previous / next, auto-advance
- Seekable progress bar with elapsed and total time
- Volume slider and mute
- Slide-out playlist panel

## Tech stack

- Python 3.12+, PySide6 (Qt Widgets, Qt Multimedia)
- uv, Ruff, pytest

## Setup

```bash
uv sync
```

## Usage

```bash
uv run proyecto-toon
```

## Tests

```bash
uv run pytest
```

## Roadmap

- [ ] Working prototype with default widgets
- [ ] Custom 1930s-style design and icons
- [ ] Animated avatar that reacts to playback
- [ ] Cover art, shuffle, playlists, search
