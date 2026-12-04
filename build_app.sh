#!/bin/bash
# Compile mLINKS.app (release), avec son icône, ses langues et la signature stable.
# Usage : ./build_app.sh   (produit ./mLINKS.app ; NO_INSTALL=1 pour ne pas l'installer)
set -euo pipefail
cd "$(dirname "$0")"

TOOLS=/Volumes/SKYRIM/TOOLS
DEST="${MLINKS_INSTALL_DIR:-$HOME/Applications/Applications Personnelles}"
# Sans VERSION, la plus haute entre la dernière publication (étiquette git vX.Y.Z) et 1.1.2 : une copie locale plus basse
# que la dernière publication serait remplacée par la mise à jour automatique (incident du 14/11/2026 dans SOCiALS).
LAST_TAG="$(git tag --list 'v[0-9]*' --sort=-v:refname 2>/dev/null | head -1 | sed 's/^v//')"
VERSION="${VERSION:-$(printf '%s\n' "${LAST_TAG:-0}" 1.1.2 | sort -V | tail -1)}"
BUILD="$(git rev-list --count HEAD 2>/dev/null || echo 1)"

# Socle vit hors de l'arborescence parcourue par sync_apps.sh : copie reprise à chaque build.
if [ -f "$TOOLS/DESIGN/Socle/swift/Socle.swift" ]; then
    cp "$TOOLS/DESIGN/Socle/swift/Socle.swift" Sources/mLINKS/Socle.swift
fi

if [ ! -f assets/mLINKS.icns ]; then
    mkdir -p assets
    TMP="$(mktemp -d)"
    swift scripts/make_icon.swift "$TMP/icon.png"
    mkdir "$TMP/mLINKS.iconset"
    for s in 16 32 128 256 512; do
        sips -z $s $s "$TMP/icon.png" --out "$TMP/mLINKS.iconset/icon_${s}x${s}.png" >/dev/null
        sips -z $((s*2)) $((s*2)) "$TMP/icon.png" --out "$TMP/mLINKS.iconset/icon_${s}x${s}@2x.png" >/dev/null
    done
    iconutil -c icns "$TMP/mLINKS.iconset" -o assets/mLINKS.icns
    cp "$TMP/icon.png" assets/mLINKS.png
    rm -rf "$TMP"
fi

swift build -c release
BIN="$(swift build -c release --show-bin-path)/mLINKS"

APP=mLINKS.app
rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
cp "$BIN" "$APP/Contents/MacOS/mLINKS"
cp assets/mLINKS.icns "$APP/Contents/Resources/"
cp -R Resources/*.lproj "$APP/Contents/Resources/"
cat > "$APP/Contents/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleName</key><string>mLINKS</string>
    <key>CFBundleDisplayName</key><string>mLINKS</string>
    <key>CFBundleIdentifier</key><string>fr.stephan.mlinks</string>
    <key>CFBundleExecutable</key><string>mLINKS</string>
    <key>CFBundleIconFile</key><string>mLINKS</string>
    <key>CFBundlePackageType</key><string>APPL</string>
    <key>CFBundleShortVersionString</key><string>$VERSION</string>
    <key>CFBundleVersion</key><string>$BUILD</string>
    <key>CFBundleDevelopmentRegion</key><string>en</string>
    <key>CFBundleLocalizations</key><array><string>fr</string><string>en</string><string>es</string><string>it</string></array>
    <key>LSMinimumSystemVersion</key><string>14.0</string>
    <key>LSUIElement</key><true/>
    <key>NSHumanReadableCopyright</key><string>© 2026 Starbudweiser</string>
    <key>NSServices</key>
    <array>
        <dict>
            <key>NSMenuItem</key><dict><key>default</key><string>Add to mLINKS</string></dict>
            <key>NSMessage</key><string>addToMLinks</string>
            <key>NSPortName</key><string>mLINKS</string>
            <key>NSSendTypes</key><array><string>NSStringPboardType</string></array>
        </dict>
        <dict>
            <key>NSMenuItem</key><dict><key>default</key><string>Add to mLINKS</string></dict>
            <key>NSMessage</key><string>addToMLinks</string>
            <key>NSPortName</key><string>mLINKS</string>
            <key>NSSendTypes</key><array><string>NSFilenamesPboardType</string></array>
            <key>NSSendFileTypes</key><array><string>public.item</string><string>public.folder</string><string>public.volume</string><string>com.apple.application-bundle</string></array>
        </dict>
    </array>
</dict>
</plist>
PLIST

if [ -x "/Volumes/OWC 6To/TAF/DEV/_TOOLS/sign_app.sh" ]; then
    "/Volumes/OWC 6To/TAF/DEV/_TOOLS/sign_app.sh" "$APP"
else
    codesign --force --deep --sign - "$APP"   # signature ad hoc hors de ma machine
fi

if [ "${NO_INSTALL:-0}" != 1 ]; then
    mkdir -p "$DEST"
    osascript -e 'tell application id "fr.stephan.mlinks" to quit' 2>/dev/null || true
    rm -rf "$DEST/$APP"
    cp -R "$APP" "$DEST/"
    echo "Installé : $DEST/$APP"
fi
