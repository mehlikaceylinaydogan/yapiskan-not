#!/bin/bash
# Yapışkan Not'ni Linux'tan kaldirir.
pkill -f "yapiskan-not/yapiskan-not.py" 2>/dev/null || true
rm -rf "$HOME/.local/share/yapiskan-not" "$HOME/.config/yapiskan-not" "$HOME/.cache/yapiskan-not" \
       "$HOME/.local/share/applications/yapiskan-not.desktop" "$HOME/.config/autostart/yapiskan-not.desktop"
echo "Kaldirildi."
