"""What the user sees: the frameless main window and its widgets.

Must not contain playback logic; it talks to player.py through signals/methods.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.top_row = QHBoxLayout()
        self.volume_column = QVBoxLayout()
        self.close_column = QVBoxLayout()
        self.mid_row = QHBoxLayout()
        self.main_layout = QVBoxLayout(self)
        self.setWindowTitle("Toon Player")
        # Buttons to close and minimize
        self.open_button = QPushButton("Abrir")
        self.minimize_button = QPushButton("-")
        self.close_button = QPushButton("x")
        self.panel_button = QPushButton(">")
        self.panel_button.setCheckable(True)
        # Slider (mute and slider)
        self.volume_slider = QSlider(Qt.Orientation.Vertical)
        self.mute_button = QPushButton("mute")
        # Labels
        self.cover_label = QLabel("Cover")
        self.avatar_label = QLabel("Avatar")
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
