"""Application entry point: creates the QApplication and shows the main window."""

import sys
from pathlib import Path

from PySide6.QtGui import QFontDatabase, QIcon
from PySide6.QtWidgets import QApplication

from toon_player.widgets import ASSETS
from toon_player.window import MainWindow


def apply_style(app: QApplication) -> None:
    """Load the bundled font and the stylesheet."""
    font = ASSETS / "fonts" / "FantasqueSansMNerdFontMono-Bold.ttf"
    QFontDatabase.addApplicationFont(str(font))
    stylesheet = Path(__file__).with_name("style.qss")
    app.setStyleSheet(stylesheet.read_text(encoding="utf-8"))


def main() -> None:
    app = QApplication(sys.argv)
    app.setOrganizationName("ToonPlayer")
    app.setApplicationName("ToonPlayer")
    app.setDesktopFileName("proyecto-toon")
    app.setWindowIcon(QIcon(str(ASSETS / "icon.svg")))
    apply_style(app)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
