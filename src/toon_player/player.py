"""What the app does: playlist and playback (QMediaPlayer + QAudioOutput).

Must not import anything from window.py: the GUI can be redesigned in stage 3
without touching this module.
"""

from pathlib import Path

AUDIO_EXTENSIONS = {".mp3", ".flac", ".ogg", ".wav", ".m4a"}


def find_audio_files(folder: Path) -> list[Path]:
    """Return the audio files directly inside folder, sorted by name."""
    songs = []
    for file in folder.iterdir():
        if file.is_file() and file.suffix.lower() in AUDIO_EXTENSIONS:
            songs.append(file)

    return sorted(songs)
