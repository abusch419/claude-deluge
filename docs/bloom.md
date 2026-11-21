# Bloom: cymbals make it rock, hi-hats bring it back (2026-11-20)

Alex's ask: "a heavily blooming thing ... when i hit the cymbals it should rock and then go back to this when i go to hi hat".

## Run it
1. Load the song (`deluge.py load "SONGS/CLAUDE/2026.11.20 Ether 2.XML"`, session view first: `deluge.py press SESSION_VIEW`). Alex presses PLAY himself if the Deluge won't start from the Mac (it waits on Logic's clock).
2. Headphones: `python3 -c "import snare_throw as s; s.setup()"` builds Mix 5-6 (kit 1-4, Deluge 7-8, FX2) with PAFL on. Use Mix 5-6, never Mix 1 (Mix 1 feeds the Grandmother into the Deluge line in).
3. `python3 -u bloom.py debug` in the background. Stop with kill; it releases notes and resets the filter.

## How it works
- Listens to the overhead mics (QU-16 ch 3+4 = USB input c2+c3 on avfoundation device ":5"), high-passed at 6 kHz so only cymbal/hat energy counts. Fast attack, slow fall.
- Above UP_DB (-68): BLOOM = Detuned Saw Pad (MIDI ch byte 11) holds F# C# F# C# F# and the DRONE PAD filter (ch byte 1, CC74) opens to 120.
- Below DOWN_DB (-76) and 1.5 s since the last loud bit: calm = notes off, filter back to 60.
- Levels measured 2026-11-20: silence about -90, hi-hat groove -74 to -86 in that band, whole kit -40 to -48 full band. Crash level still to measure from the take below.

## Song: Ether / Ether 2
- `tools/build_ether.py <Brent Drone 4.XML> <out> [a|fs]`. Alex's Generative1 recipe: odd loop lengths (pulse 4 bars, pad 12, drone 13, bells 5, hat 7 beats, ride 11, toms 13) and dice on bells/hat/ride/toms.
- Ether = A mixolydian, Ether 2 = F# dorian (the next step he liked). 72 BPM in the file; Alex liked it faster (80).
- MIDI input channel bytes in these songs: Drone Pad 1, Laser Toms 2, Ride 3, Hat 4, Stars Pad 6, FM Bell 7, Sitar 8, Ghostly Sines 10, Detuned Saw 11, Noise Lead 12.

## Drum MIDI
- Simmons SD350 shows on the Mac as MIDI input "Simmons SD350" once powered (USB). First two 30-60 s listens got no notes while he wasn't playing; see the take.
- Roland SPD-SX has no USB MIDI to the Mac; it reaches the Mac (if at all) through the Deluge DIN thru.
- Take 2026-11-20: scratchpad take.wav (all 24 mixer channels) + midi_take.txt, Alex playing crash, hi-hat, Simmons, Roland in that order.
