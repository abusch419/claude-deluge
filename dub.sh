#!/bin/zsh
cd "$(dirname "$0")"
python3 -c "import rtmidi,time; o=rtmidi.MidiOut(); o.open_port(o.get_ports().index('QU-16 MIDI In')); [o.send_message(m) for m in ([0xB0,0,0],[0xB0,0x20,0],[0xC0,6])]; time.sleep(1)"
pgrep -f guard.py >/dev/null || nohup python3 guard.py > /tmp/guard.log 2>&1 &
pkill -f snare_throw.py; nohup python3 snare_throw.py > /tmp/snare_throw.log 2>&1 &
echo "dub engineer running. Load SONGS/CLAUDE/2026.11.12 Dub Machine Play 6 on the Deluge and press PLAY."
