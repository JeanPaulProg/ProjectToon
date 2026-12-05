"""Application entry point: creates the QApplication and shows the main window."""

import sys

from PySide6.QtWidgets import QApplication

from toon_player.window import MainWindow


def main() -> None:
    app = QApplication(sys.argv)
    app.setDesktopFileName("proyecto-toon")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
