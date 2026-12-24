#!/bin/zsh
# Widget'ı derler: ./derle.sh  →  "Günün Ayeti.app"
set -e
cd "${0:A:h}"
A="Günün Ayeti.app/Contents"
mkdir -p "$A/MacOS" "$A/Resources"
swiftc ${OPT:--O} -swift-version 5 main.swift -o "$A/MacOS/GununAyeti"
cp icerik.json "$A/Resources/"
cat > "$A/Info.plist" <<'P'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleIdentifier</key><string>local.gununayeti.widget</string>
<key>CFBundleName</key><string>Günün Ayeti</string>
<key>CFBundleExecutable</key><string>GununAyeti</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleShortVersionString</key><string>1.1</string>
<key>CFBundleVersion</key><string>1</string>
<key>CFBundleLocalizations</key><array><string>tr</string><string>en</string><string>ar</string></array>
<key>LSMinimumSystemVersion</key><string>15.0</string>
<key>LSUIElement</key><true/>
</dict></plist>
P
codesign --force -s - "Günün Ayeti.app"
