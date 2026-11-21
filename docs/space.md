# Space mode (2026-11-20): chill drums, pads that do big things, generative bed

Alex: "pink floyd style chill drums ... tap into my spdsx and simmons and have amazing shit happen ... generative stuff behind it ... stays interesting for a long ass time".

Run: Ether 2 loaded, 68 BPM, then `python3 -u space.py` in the background. One script owns all Deluge mutes (don't run bloom.py or edrums.py with it). Ctrl-C/kill unmutes everything and resets the filter.

- Generative bed: every 8/12/16 bars the conductor flips one layer (toms, ride, hat, pad, bells). Drone and pulse never drop; at least 2 layers stay on. Plus the song's own odd-length loops and dice.
- Bloom: overheads loud (full band > -58) or a Simmons cymbal pad: pad/ride/toms in, Deluge into QU-16 echo, saw chord, drone filter opens. Back to calm 3 s after it drops below -66.
- SPD-SX (arrives on Deluge Port 1, ch 10): 60 bell cascade, 61 echo throw on everything (Deluge + kit, 5 s fall), 62 two-bar chord swell, 63 drop to drone/pulse for 2 bars, 64 high shimmer, 65 laser tom fall, 66 filter sweep, 67 pad layer on/off, 68 re-roll the layers.
- Simmons: 38/43/45 play laser toms in key, 46 hat noise, cymbals ride sizzle + bloom.
- Logic in headphones: ST1 (CH 0x40; stereo channels are 40-42, inputs 20-3F) sends pre-fader to Mix 5-6 at 0x58, set 2026-11-20. Silent when Logic is stopped.

## Modes on the SPD-SX (2026-11-20, replaces space.py's random conductor: "too random and disorganized")
- SPD-SX has 9 pads, notes 60-68 on ch 10 via Deluge Port 1 (mapped 2026-11-20). Its 2 knobs sent no MIDI.
- `python3 -u modes.py` in the background: each pad loads a song and presses PLAY (stop, load, play: a short gap). Pads: 1 Ether, 2 Ether 2, 3 Brent Drone 4, 4 Raga Drone 6, 5 Psych Pop 2, 6 Psych Dream, 7 Latin Psych 1, 8 Psych Fury, 9 Psych Run 1 (stand-in for a Pink Floyd mode still to build).
- Simmons = extension of the acoustic kit, no Mac reactions.
- Alex never touches the Deluge: the Mac presses PLAY.

## Echo mode (echo_mode.py, was react.py): drums shape any mode through the mixer (2026-11-20). Alex: "really cool sounding echo stuff save that ... call it echo mode". A spell to cast on any mode.
Works the same in every mode because it only moves QU-16 sends. Run alongside modes.py: `python3 -u echo_mode.py`.
- Snare trigger accent (velocity > 28; his snare trigger runs 18 median, 35 max) = echo throw on Deluge + snare, 4 s cooldown.
- 4 tom trigger hits within 1.5 s (a fill) = long echo throw on Deluge + kit.
- Simmons cymbal = 5 s echo tail on the Deluge.
- Overhead loudness (slow average) with hysteresis: >-58 up to +4 dB (0x6C), back to 0 dB below -62; <-70 down to 0x58, back up above -66. (First run flapped 13 times at a single -66 line.)
- SPD-SX pads now: 1 Steady Drone 1 (Brent Drone 4 has no notes: silent without drone.py), 2 Raga Drone 6, 3 Psych Pop 2, 4 Psych Dream, 5 Latin Psych 1, 6 Psych Fury, 7 Psych Run 1, 8 Dub Machine Play 6; 9 unused. Ether 1/2 off the pads until Alex says they're ready.
- Echo follows the tempo: every 2 s it reads the Deluge BPM and sets FX2 delay (CH 01, IDs 48/49) to dotted 8th left (VX 05) and quarter right (VX 07), using the manual's ms table. Alex: echo mode is only cool if the delay matches the tempo. Not yet confirmed by ear.

## jam30.py: 30-minute journey (2026-11-20)
Alex: BMSR + Tobacco + Phish + trance, something to play for 30 minutes that stays interesting. Load "2026.11.12 Brent Drone 4" (empty clips, all sounds, takes MIDI), set Deluge tempo to 118 (so echo mode syncs), then `python3 -u jam30.py [start_section]`.
- The Mac plays every part live at 118 BPM in D dorian: dawn 3 min, groove 4, build 4, breakdown 2, peak 4, type II (+2 semitones, gritty toms) 4, space (half time) 3, peak 2 4, comedown 2. About 29 min. Changes on 8-bar phrases.
- Big playing (more than 3.5 drum hits a second over 8 s) in build/breakdown moves on early.
- Channel bytes in that song all sound (tested 2026-11-20). Peak section measured -8 dBFS on the Deluge: no clipping.
- Logic MIDI inputs (Settings > MIDI > Inputs): Deluge Ports 1-3 unchecked 2026-11-20, so notes the Deluge echoes to USB (e.g. Grandmother bass on ch 14) stop playing Logic's Simmons kit. Simmons SD350 stays on.
- 2026-11-20: the 'shaker cha cha' in Latin Groove was RIDE SIZZLE (ch byte 3): its noise oscillator stays on under the cowbell sample, HF 30 dB above the congas. Don't drive ch 3 in that song.
