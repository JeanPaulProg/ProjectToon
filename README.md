# Toon Player

A mini music player inspired by classic desktop players, built with Python and PySide6. The look is inspired by 1930s cartoons and vintage TV sets.

> Work in progress — the player works; the custom design for v1.0 is in progress.

## Features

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

- [x] Working prototype with default widgets
- [ ] v1.0: custom 1930s-style design and icons
- [ ] v1.1: original animated avatar that reacts to playback
- [ ] Later: cover art, shuffle, playlists, search
