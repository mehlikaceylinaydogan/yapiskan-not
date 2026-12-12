#!/bin/bash
# Not Defteri'ni Mac'ten kaldirir.
KIMLIK="io.github.mehlikaceylinaydogan.yapiskannot"
pkill -x YapiskanNot 2>/dev/null || true
rm -rf "$HOME/Applications/Not Defteri.app" "$HOME/Applications/Yapışkan Not.app" "$HOME/Library/LaunchAgents/$KIMLIK.plist"
defaults delete "$KIMLIK" 2>/dev/null || true
echo "Kaldirildi."
