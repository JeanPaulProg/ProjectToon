"""What the app does: playlist and playback (QMediaPlayer + QAudioOutput).

Must not import anything from window.py: the GUI can be redesigned in stage 3
without touching this module.
"""

from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer

AUDIO_EXTENSIONS = {".mp3", ".flac", ".ogg", ".wav", ".m4a"}


def find_audio_files(folder: Path) -> list[Path]:
    """Return the audio files directly inside folder, sorted by name."""
    songs = []
    for file in folder.iterdir():
        if file.is_file() and file.suffix.lower() in AUDIO_EXTENSIONS:
            songs.append(file)

    return sorted(songs)


class Player:
    def __init__(self) -> None:
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)
        self.songs = []
        self.current_index = 0

    def load(self, songs: list[Path]) -> None:
        self.songs = songs
        self.current_index = 0

        if self.songs:
            song = QUrl.fromLocalFile(str(self.songs[0]))
            self.media_player.setSource(song)

    def toggle_play(self) -> None:
        if self.is_playing():
            self.media_player.pause()
        else:
            self.media_player.play()

    def is_playing(self) -> bool:
        return (
            self.media_player.playbackState() == QMediaPlayer.PlaybackState.PlayingState
        )
