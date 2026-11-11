# Drum input map

What each drum can send, and what it can drive. "Live" = working today in tempo.py.

## Inputs
| Drum | MIDI note (ch 10) | Status |
|---|---|---|
| Kick | 35 | live |
| Snare | 38 | live |
| Toms | 43, 45, 48 | live |
| SPD-SX pads | 60, 62, 63, 64, 65 (+4 unmapped) | seen, unused |
| Simmons pads, hi-hat, cymbals | not reaching the Mac yet | to wire up |

## What a hit carries
- **Hit:** something happened (trigger an action).
- **How hard:** velocity 1-127 (sweep a knob).
- **Where in the bar:** on the 1, on a beat, on an "and" (choose what happens).
- **How busy:** hits per beat over the last bar or two (fills, intensity).
- **Silence:** no hits for N seconds (stop, breakdown).
- **Tempo:** from all hits together (clock).

## Mappings
| Input | Signal | Does | Status |
|---|---|---|---|
| All drums | tempo | Deluge clock follows you | live |
| Kick | first hit | sets the 1 | live |
| Kick | on the 1 | next chord in the progression | live |
| Kick | on the 1 after a fill | drops the build back down | live |
| Snare | how hard | bass filter opens, settles back | live |
| Toms | fill | filter builds, octave jump at 4 hits | live |
| All drums | 3 s silence | stops everything | live |
| Hi-hat | how busy | arp speed or note density | idea |
| Hi-hat | open vs closed | filter or delay amount | idea |
| Ride / crash | hit | crash = next song section; ride = reverb swell | idea |
| SPD-SX pad | hit | launch or mute a Deluge clip, switch chord set, change key | idea |
| Kick | how hard | bass drive / distortion | idea |
| Snare | on beat 4 of every 4th bar | delay throw on the lead | idea |
| Toms | which tom | high tom = up a step, low tom = down a step | idea |
| Everything | how busy over 8 bars | brings parts in and out (sparse = bass only, busy = full band) | idea |

## Deluge targets reachable over MIDI today
Any knob on the selected track via MIDI Follow CCs (filter, resonance, envelope, delay, reverb, volume, pan), note playing on any channel, start/stop/tempo, clip launch/mute via MIDI learn.

## Overheads

Kick mic is QU-16 channel 1, snare mic channel 2, overheads channels 3 and 4 (USB audio device "QU-16 Audio", 24 in). Reading them needs macOS microphone permission for Claude.
