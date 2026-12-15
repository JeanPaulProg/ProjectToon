# PyInstaller recipe. Build with:
#   uv run pyinstaller packaging/toon-player.spec --noconfirm
# The result is dist/toon-player/ (the whole folder is the app).

from pathlib import Path

ROOT = Path(SPECPATH).parent
PACKAGE = ROOT / "src" / "toon_player"

analysis = Analysis(
    [str(ROOT / "packaging" / "launcher.py")],
    pathex=[str(ROOT / "src")],
    # Files opened at run time: PyInstaller only finds imports by itself
    datas=[
        (str(PACKAGE / "style.qss"), "toon_player"),
        (str(PACKAGE / "assets"), "toon_player/assets"),
        # Licenses must travel with the app (Qt and FFmpeg are LGPL)
        (str(ROOT / "LICENSE"), "licenses"),
        (str(ROOT / "THIRD_PARTY_NOTICES.md"), "licenses"),
        (str(ROOT / "LICENSES"), "licenses/LICENSES"),
    ],
    excludes=["tkinter"],
)
pyz = PYZ(analysis.pure)
exe = EXE(
    pyz,
    analysis.scripts,
    exclude_binaries=True,
    name="toon-player",
    console=False,
    icon=str(ROOT / "packaging" / "windows" / "toon-player.ico"),  # Windows only
)
COLLECT(exe, analysis.binaries, analysis.datas, name="toon-player")
