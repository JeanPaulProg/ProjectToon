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


def format_time(ms: int) -> str:
    """Convert milliseconds to 'm:ss' text."""
    total_seconds = ms // 1000
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes}:{seconds:02d}"


def next_index(current: int, count: int) -> int | None:
    """Return the index after current, or None if current is the last one."""
    if current < count - 1:
        return current + 1
    return None


def previous_index(current: int) -> int:
    """Return the index before current, or 0 if current is the first one."""
    previous = current - 1
    if previous >= 0:
        return previous
    return 0


def slider_to_volume(value: int) -> float:
    """Convert a 0-100 slider value to a 0.0-1.0 volume."""
    return value / 100


def click_to_position(x: int, width: int, duration: int) -> int:
    """Convert a click at pixel x of a bar to a position in milliseconds."""
    if x > width:
        return duration
    elif x < 0:
        return 0
    position = (x * duration) // width
    return position


class Player:
    def __init__(self) -> None:
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)
        self.songs = []
        self.current_index = 0
        self.should_play = False
        self.media_player.mediaStatusChanged.connect(self._status_media)

    def _set_song(self, index: int) -> None:
        song = QUrl.fromLocalFile(str(self.songs[index]))
        self.media_player.setSource(song)

    def load(self, songs: list[Path]) -> None:
        self.songs = songs
        self.current_index = 0
        self.should_play = False

        if self.songs:
            self._set_song(self.current_index)
        else:
            self.media_player.setSource(QUrl())

    def toggle_play(self) -> None:
        if self.is_playing():
            self.media_player.pause()
            self.should_play = False
        else:
            self.media_player.play()
            self.should_play = True

    def is_playing(self) -> bool:
        return (
            self.media_player.playbackState() == QMediaPlayer.PlaybackState.PlayingState
        )

    def seek(self, position: int) -> None:
        self.media_player.setPosition(position)

    def play_index(self, index: int) -> None:
        self.current_index = index
        self._set_song(self.current_index)
        self.media_player.play()
        self.should_play = True

    def next(self) -> None:
        index = next_index(self.current_index, len(self.songs))
        if index is not None:
            self.play_index(index)

    def previous(self) -> None:
        index = previous_index(self.current_index)
        if self.songs:
            self.play_index(index)

    def _status_media(self, status: QMediaPlayer.MediaStatus) -> None:
        if status == QMediaPlayer.MediaStatus.EndOfMedia or (
            status == QMediaPlayer.MediaStatus.InvalidMedia and self.should_play
        ):
            self.next()

    def set_volume(self, value: int) -> None:
        self.audio_output.setVolume(slider_to_volume(value))

    def toggle_mute(self) -> None:
        if not self.audio_output.isMuted():
            self.audio_output.setMuted(True)
        else:
            self.audio_output.setMuted(False)
