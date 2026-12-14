import os
import tempfile

# Must be set before Qt starts: tests run without opening real windows and
# without touching the settings of the real app
os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ["XDG_CONFIG_HOME"] = tempfile.mkdtemp(prefix="toon-player-tests-")
