"""What the user sees: the frameless main window and its widgets.

Must not contain playback logic; it talks to player.py through signals/methods.
"""

from PySide6.QtWidgets import QLabel, QWidget


class MainWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Toon Player")
        # Temporary placeholder so the app starts. Replace it in MVP step 1.
        QLabel("Toon Player", self)
        # TODO(human): MVP step 1 — frameless window with every widget placed
        # (see docs/DISENO.md, "Distribución de la ventana").
