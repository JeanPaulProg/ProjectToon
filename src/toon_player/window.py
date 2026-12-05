"""What the user sees: the frameless main window and its widgets.

Must not contain playback logic; it talks to player.py through signals/methods.
"""

from PySide6.QtWidgets import QHBoxLayout, QPushButton, QVBoxLayout, QWidget


class MainWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.top_row = QHBoxLayout()
        self.main_layout = QVBoxLayout(self)
        self.setWindowTitle("Toon Player")
        self.open_button = QPushButton("Abrir")
        self.minimize_button = QPushButton("-")
        self.close_button = QPushButton("x")
        self.top_row.addWidget(self.open_button)
        self.top_row.addStretch()
        self.top_row.addWidget(self.minimize_button)
        self.top_row.addWidget(self.close_button)
        self.main_layout.addLayout(self.top_row)
