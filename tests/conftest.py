import os
import tempfile

# Must be set before Qt starts: tests run without opening real windows
os.environ["QT_QPA_PLATFORM"] = "offscreen"

from PySide6.QtCore import QSettings

# Keep tests away from the settings of the real app. By default Windows uses the
# registry, so a file format is forced as well as a temporary folder
QSettings.setDefaultFormat(QSettings.Format.IniFormat)
QSettings.setPath(
    QSettings.Format.IniFormat,
    QSettings.Scope.UserScope,
    tempfile.mkdtemp(prefix="toon-player-tests-"),
)
