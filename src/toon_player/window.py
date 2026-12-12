"""What the user sees: the frameless main window and its widgets.

Must not contain playback logic; it talks to player.py through signals/methods.
"""

from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLayout,
    QListWidget,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from toon_player.player import Player, find_audio_files, format_time


class MainWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.top_row = QHBoxLayout()
        self.player = Player()
        self.progress_row = QHBoxLayout()
        self.control_row = QHBoxLayout()
        self.volume_column = QVBoxLayout()
        self.close_column = QVBoxLayout()
        self.mid_row = QHBoxLayout()
        self.root_layout = QHBoxLayout(self)
        self.root_layout.setSizeConstraint(QLayout.SizeConstraint.SetFixedSize)
        self.main_layout = QVBoxLayout()
        self.song_list = QListWidget()
        self.song_list.setVisible(False)
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        self.setWindowTitle("Toon Player")
        # Buttons to close and minimize
        self.open_button = QPushButton("Abrir")
        self.minimize_button = QPushButton("-")
        self.close_button = QPushButton("x")
        self.panel_button = QPushButton(">")
        self.panel_button.setCheckable(True)
        self.play_button = QPushButton(">")
        self.play_button.setEnabled(False)
        self.next_button = QPushButton(">>")
        self.previous_button = QPushButton("<<")

        # Slider (mute, slider)
        self.volume_slider = QSlider(Qt.Orientation.Vertical)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(100)
        self.progress_slider = QSlider(Qt.Orientation.Horizontal)
        self.mute_button = QPushButton("mute")

        # Labels
        self.cover_label = QLabel("Cover")
        self.avatar_label = QLabel("Avatar")
        self.song_label = QLabel("Sin canción")
        self.elapsed_label = QLabel("0:00")
        self.duration_label = QLabel("0:00")

        # Connections
        self.close_button.clicked.connect(self.close)
        self.minimize_button.clicked.connect(self.showMinimized)
        self.open_button.clicked.connect(self.open_folder)
        self.play_button.clicked.connect(self.toggle_play)
        self.player.media_player.durationChanged.connect(self.update_duration)
        self.player.media_player.positionChanged.connect(self.update_position)
        self.progress_slider.sliderReleased.connect(self.seek_to_slider)
        self.player.media_player.playbackStateChanged.connect(self.update_play_button)
        self.next_button.clicked.connect(self.next_song)
        self.previous_button.clicked.connect(self.previous_song)
        self.player.media_player.sourceChanged.connect(self.update_song_label)
        self.volume_slider.valueChanged.connect(self.player.set_volume)
        self.mute_button.clicked.connect(self.player.toggle_mute)
        self.player.audio_output.mutedChanged.connect(self.update_mute_button)
        self.panel_button.toggled.connect(self.toggle_panel)
        self.song_list.itemDoubleClicked.connect(self.play_selected_song)

        # Add Widgets to row
        self.mid_row.addLayout(self.volume_column)
        self.volume_column.addWidget(self.volume_slider)
        self.volume_column.addWidget(self.mute_button)
        self.mid_row.addWidget(self.cover_label)
        self.mid_row.addWidget(self.avatar_label)
        self.top_row.addWidget(self.open_button)
        self.top_row.addStretch()
        self.top_row.addWidget(self.minimize_button)
        self.close_column.addWidget(self.close_button)
        self.close_column.addWidget(self.panel_button)
        self.top_row.addLayout(self.close_column)
        self.main_layout.addLayout(self.top_row)
        self.main_layout.addLayout(self.mid_row)
        self.main_layout.addWidget(self.song_label)
        self.progress_row.addWidget(self.elapsed_label)
        self.progress_row.addWidget(self.progress_slider)
        self.progress_row.addWidget(self.duration_label)
        self.control_row.addWidget(self.previous_button)
        self.control_row.addWidget(self.play_button)
        self.control_row.addWidget(self.next_button)
        self.main_layout.addLayout(self.progress_row)
        self.main_layout.addLayout(self.control_row)
        self.root_layout.addLayout(self.main_layout)
        self.root_layout.addWidget(self.song_list)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.windowHandle().startSystemMove()

    def open_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "Elige una carpeta")
        if not folder:
            return
        songs = find_audio_files(Path(folder))
        self.song_list.clear()
        for song in songs:
            self.song_list.addItem(song.stem)
        self.player.load(songs)
        if songs:
            self.song_label.setText(songs[0].stem)
            self.song_list.setCurrentRow(self.player.current_index)
        else:
            self.song_label.setText("No tienes canciones")
        self.play_button.setEnabled(bool(songs))

    def toggle_play(self) -> None:
        self.player.toggle_play()

    def next_song(self) -> None:
        self.player.next()

    def previous_song(self) -> None:
        self.player.previous()

    def update_song_label(self, source: QUrl) -> None:
        self.song_label.setText(Path(source.toLocalFile()).stem)
        self.song_list.setCurrentRow(self.player.current_index)

    def update_duration(self, duration: int) -> None:
        self.duration_label.setText(format_time(duration))
        self.progress_slider.setRange(0, duration)

    def update_position(self, position: int) -> None:
        if not self.progress_slider.isSliderDown():
            self.elapsed_label.setText(format_time(position))
            self.progress_slider.setValue(position)

    def seek_to_slider(self) -> None:
        self.player.seek(self.progress_slider.value())

    def update_play_button(self) -> None:
        if self.player.is_playing():
            self.play_button.setText("||")
        else:
            self.play_button.setText(">")

    def update_mute_button(self, muted: bool) -> None:
        if muted:
            self.mute_button.setText("unmute")
        else:
            self.mute_button.setText("mute")

    def toggle_panel(self, opened: bool) -> None:
        self.song_list.setVisible(opened)
        if opened:
            self.panel_button.setText("<")
        else:
            self.panel_button.setText(">")

    def play_selected_song(self) -> None:
        self.player.play_index(self.song_list.currentRow())
