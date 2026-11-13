#!/bin/zsh
cd "$(dirname "$0")"
pgrep -f guard.py >/dev/null || nohup python3 guard.py > /tmp/guard.log 2>&1 &
pkill -f snare_throw.py; nohup python3 snare_throw.py > /tmp/snare_throw.log 2>&1 &
echo "dub engineer running. Load SONGS/CLAUDE/2026.11.12 Dub Machine Play 6 on the Deluge and press PLAY."
