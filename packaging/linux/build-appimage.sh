#!/usr/bin/env bash
# Turns dist/toon-player/ into a single AppImage file.
# Usage: build-appimage.sh VERSION APPIMAGETOOL RUNTIME
set -euo pipefail

version=$1
appimagetool=$(realpath "$2")
runtime=$(realpath "$3")
cd "$(dirname "$0")/../.."

appdir=build/ToonPlayer.AppDir
rm -rf "$appdir"
mkdir -p "$appdir/usr/lib"
cp -r dist/toon-player "$appdir/usr/lib/"
cp packaging/linux/proyecto-toon.desktop "$appdir/"
cp src/toon_player/assets/icon.svg "$appdir/proyecto-toon.svg"

# AppRun is what starts when the user opens the AppImage
cat > "$appdir/AppRun" <<'APPRUN'
#!/bin/sh
exec "$APPDIR/usr/lib/toon-player/toon-player" "$@"
APPRUN
chmod +x "$appdir/AppRun"

ARCH=x86_64 "$appimagetool" --appimage-extract-and-run --no-appstream \
    --runtime-file "$runtime" "$appdir" "dist/ToonPlayer-$version-x86_64.AppImage"
