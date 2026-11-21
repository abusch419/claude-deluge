# Bloom: cymbals make it rock, hi-hats bring it back (2026-11-20)

Alex's ask: "a heavily blooming thing ... when i hit the cymbals it should rock and then go back to this when i go to hi hat".

## Run it
1. Load the song (`deluge.py load "SONGS/CLAUDE/2026.11.20 Ether 2.XML"`, session view first: `deluge.py press SESSION_VIEW`). Alex presses PLAY himself if the Deluge won't start from the Mac (it waits on Logic's clock).
2. Headphones: `python3 -c "import snare_throw as s; s.setup()"` builds Mix 5-6 (kit 1-4, Deluge 7-8, FX2) with PAFL on. Use Mix 5-6, never Mix 1 (Mix 1 feeds the Grandmother into the Deluge line in).
3. `python3 -u bloom.py debug` in the background. Stop with kill; it releases notes and resets the filter.

## How it works
- Listens to the overhead mics (QU-16 ch 3+4 = USB input c2+c3 on avfoundation device ":5"), full band (take 3: big playing -43 to -54, small -73 to -81 in 2 s windows; the 6 kHz high-pass barely separated them). Fast attack, slow fall.
- Above UP_DB (-58), or a Simmons crash/ride pad (notes 49/51/52/55/57/59): BLOOM = Detuned Saw Pad (MIDI ch byte 11) holds F# C# F# C# F# and the DRONE PAD filter (ch byte 1, CC74) opens to 120.
- Below DOWN_DB (-66) and 3 s since the last loud bit: calm = notes off, filter back to 60.
- Levels measured 2026-11-20: silence about -90, hi-hat groove -74 to -86 in that band, whole kit -40 to -48 full band. Capture at 24 kHz or more: at 8 kHz the 6 kHz high-pass leaves nothing and the bloom never fires (bug found 2026-11-20). From the take (smoothed, per second): crash sections -51 to -60, hi-hat sections -59 to -67.

## Song: Ether / Ether 2
- `tools/build_ether.py <Brent Drone 4.XML> <out> [a|fs]`. Alex's Generative1 recipe: odd loop lengths (pulse 4 bars, pad 12, drone 13, bells 5, hat 7 beats, ride 11, toms 13) and dice on bells/hat/ride/toms.
- Ether = A mixolydian, Ether 2 = F# dorian (the next step he liked). 72 BPM in the file; Alex liked it faster (80).
- MIDI input channel bytes in these songs: Drone Pad 1, Laser Toms 2, Ride 3, Hat 4, Stars Pad 6, FM Bell 7, Sitar 8, Ghostly Sines 10, Detuned Saw 11, Noise Lead 12.

## Drum MIDI
- Simmons SD350 shows on the Mac as MIDI input "Simmons SD350" once powered (USB). First two 30-60 s listens got no notes while he wasn't playing; see the take.
- Roland SPD-SX has no USB MIDI to the Mac; it reaches the Mac (if at all) through the Deluge DIN thru.
- Take 2026-11-20: scratchpad take.wav (all 24 mixer channels) + midi_take.txt, Alex playing crash, hi-hat, Simmons, Roland in that order.

## What each drum sends (take 2026-11-20)
- Simmons SD350 (USB, MIDI ch 10): 38 snare, 43/45 toms, 46 open hat, 49 crash, 51 ride.
- Deluge Port 1 (DIN thru from the trigger box, ch 10): 35 kick, 38 snare, 40, 43/45/48 toms, and 60-68 = Roland SPD-SX pads. So the SPD-SX does reach the Mac.
- Order he played: crash ~18-47 s, hats ~48-70 s, Simmons ~78-89 s, Roland ~89-107 s.
- Take 2 (19:30:40): the big section was softer (peak -58), so it bloomed in 2 s bursts; the hat section hit -64 and bloomed falsely twice; Simmons crash/ride triggered cleanly. Changed to hold 4 s, up -57. Loudness alone barely separates crash from busy hats (a few dB): a trigger on the crash cymbal is the reliable fix.
- Take 3 (19:34:25): big/small/Simmons/SPD-SX. Full-band replay blooms 14-49 s (the whole big section) and stays calm after. Current settings.

## Rock mode (2026-11-20, after Alex: "its just boring")
- Calm = drone, pulse, bells, hat only. Bloom unmutes session rows 1 (toms), 2 (ride), 4 (Stars pad) by tapping mute pads x=16, throws the Deluge channels into the QU-16 FX2 echo (snare_throw.throw, 3 s fall), adds the saw chord and opens the drone filter. Calm mutes them again.
- Session row map for Ether 2: 0 drone, 1 toms, 2 ride, 3 hat, 4 pad, 5 bells, 6 pulse, 7 saw (muted clip). Check with `deluge.py pads` (mute column R = muted, G = playing).
- On exit it unmutes everything if it was calm.
