#!/bin/bash
# Not Kâğıdı'nı Mac'ten kaldirir.
KIMLIK="io.github.mehlikaceylinaydogan.yapiskannot"
pkill -x YapiskanNot 2>/dev/null || true
rm -rf "$HOME/Applications/Not Kâğıdı.app" "$HOME/Applications/Yapışkan Not.app" "$HOME/Library/LaunchAgents/$KIMLIK.plist"
defaults delete "$KIMLIK" 2>/dev/null || true
echo "Kaldirildi."
