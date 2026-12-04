# Start here: up and jamming fast

Read README.md for the full picture. This page is the shortest path to sound.

## 1. Get the code running (5 min)
1. Unzip `claude-deluge-code.zip` somewhere, e.g. `~/dev/claude-deluge`.
2. Install Python 3.11+ and the two libraries the scripts use:
   `pip install python-rtmidi numpy sounddevice`
3. Install Claude Code and open it in that folder. It reads `CLAUDE.md` and `AGENTS.md` (the rules) on its own.

## 2. Put the custom firmware on your Deluge (10 min)
Only needed if you want Claude to drive the Deluge (press buttons, write clips, read the screen). Plain MIDI jamming works on stock firmware.
1. Back up your SD card first.
2. Copy `firmware/deluge-v1.3.0-r15.bin` to the root of the card, and remove any other `.bin` there.
3. Hold SHIFT while powering on. It flashes the app and reboots.
4. To go back: same steps with `firmware/deluge-c1_3_0-official.bin`.
5. Never do a bootloader update. That is the one thing that can brick it (`docs/never-brick.md`).
6. After any flash: SHIFT+SELECT > MIDI > Devices > DIN ports > MIDI-Thru = On (flashing resets it).

The firmware source (branch `claude/newclip` of the community firmware) is in `firmware/DelugeFirmware-claude-newclip-source.zip` if you want to build or change it.

## 3. Wire it (see README "Studio wiring")
Minimum: Deluge USB into the Mac. Drum triggers (or any MIDI pad) into the Deluge MIDI IN, with Thru on, so hits reach the Mac.
Mixer moves (echo throws) need an Allen & Heath QU-16 over USB. Without one, skip those scripts.

## 4. First test
- `python3 deluge.py state` should print the Deluge's current song. If it does, Claude can drive it.
- Then ask Claude: "load a song and play it" or "build me a dub groove at 70 BPM".

## Rules that save pain
- The music lives on the Deluge. Never stream notes from the Mac to it.
- Check new sounds with the channel muted before they hit speakers.
- Each percussion sound on its own kit row, or it clips.

## Watch first
`2026.12.03 Dub Machine demo.mp4`: what it looks like when it works.
