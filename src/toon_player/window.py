"""What the user sees: the frameless main window and its widgets.

Must not contain playback logic; it talks to player.py through signals/methods.
"""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from toon_player.player import Player, find_audio_files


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
        self.main_layout = QVBoxLayout(self)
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

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.windowHandle().startSystemMove()

    def open_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(self, "Elige una carpeta")
        if not folder:
            return
        songs = find_audio_files(Path(folder))
        count = len(songs)
        if count > 1:
            self.song_label.setText(f"{count} canciones")
        elif count == 1:
            self.song_label.setText(f"{count} canción")
        else:
            self.song_label.setText("No tienes canciones")

        self.player.load(songs)
        self.play_button.setEnabled(bool(songs))

    def toggle_play(self) -> None:
        self.player.toggle_play()
        if self.player.is_playing():
            self.play_button.setText("||")
        else:
            self.play_button.setText(">")
