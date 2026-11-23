# Alex's studio rig (from his Notion page "Megazord Audio Forge", last edited 2026-11-06, he says it's still accurate)

## MIDI
- Acoustic kit triggers → ddrum box ┐
- SPD-SX pad                        ├→ MIDI merger box → Deluge 5-pin MIDI IN
- (Moog One MIDI out: NOT used, per Alex 2026-11-08; Notion is wrong here)
- Deluge 5-pin MIDI OUT → Moog Grandmother → (thru) → Moog One
- Simmons e-kit → USB → Mac
- Deluge ↔ Mac over USB. Logic Pro has been the master clock for the Deluge.
- Allen & Heath QU-16 mixer shows up on the Mac as MIDI in/out ("QU-16 MIDI In/Out", seen 2026-11-08). Its MIDI can drive mutes, faders and FX (not yet checked).

## Audio (mixer channels)
1/2 record player, 5/6 Moog One, 7/8 Deluge, 11/12 Ensoniq. Grandmother audio can go back into the Deluge. Mixer → Logic for recording.

## Gotchas
- Deluge THRU merges ddrum + SPD-SX + Moog One into one USB stream for the Mac; each needs its own MIDI channel to be told apart.
- Loop risk with THRU on: Deluge DIN in → thru → DIN out → Grandmother → Moog One → merger → Deluge DIN in. It only loops if the Moog One echoes incoming MIDI to its out (inferred; check Moog One MIDI echo/thru settings before turning Deluge THRU on).
- Simmons already reaches the Mac directly, so the Mac can forward it to the Deluge on its own channel.

## Second Notion page: "The Studio (Needs a better name)" (diagram + screenshot from 2025-03-24)
Older, smaller map of the same rig: same MIDI chain (triggers → ddrum → MIDI box ← drum pad, Moog One → Deluge → Grandmother, Grandmother thru → Moog One optional). It differs from the main page in two places:
- Grandmother mono audio goes to the soundboard here, but optionally into the Deluge on the main page. Both may be true (two outputs) — confirm.
- No Simmons, Mac, Logic, QU-16 or Ensoniq on this one. Treat the main page as current.

## To confirm in the new house (Alex: "could be wrong in a couple cases")
- The "Soundboard" is the Allen & Heath QU-16 (its MIDI ports are on the Mac).
- Moog One MIDI echo/thru setting (loop risk above).
- Which MIDI channel each source sends on: ddrum, SPD-SX, Moog One, Simmons.
- Whether Logic is still the clock, or the Deluge/Mac bridge takes over.

## Confirmed by Alex 2026-11-08
- Soundboard = QU-16.
- Moog One: uses MIDI IN and THRU only; OUT is unused. So the Deluge THRU loop above cannot happen with today's cabling. Its MIDI settings can be set however we need.
- Channels per source: figure out by listening (log notes with THRU on).
- How he jams: dial in Deluge + Moogs, press record in Logic (Logic starts everything at his tempo as master clock), drum along, everything records in Logic.

## Drum MIDI map (captured 2026-11-09, Deluge THRU on, listen.py)
All drums arrive on channel 10, on both Deluge Port 1 and Port 2 (duplicates: read Port 1 only).
- 35 kick, 38 snare, 43 / 45 / 48 toms (GM low / mid / high tom; which physical tom is which not confirmed).
- 60, 62, 63, 64, 65: one hit each, probably SPD-SX pads (inferred).
- No hi-hat or cymbal notes came through (no triggers on them, or not hit).
- The ch1 CCs in the log are MIDI Follow sending the Deluge's knob values back, not drums.
- Alex 2026-11-09: triggers are on the acoustic kick, snare and 3 toms only. Hi-hat and cymbal sounds come from the Simmons (USB to Mac) or his real acoustic hats (no trigger).
- Drum gains 2026-11-23 (QU-16 preamp): kick +20, snare +17, OH R +20, OH L +20 dB; loud hits peak about -10 to -12 dB.
- Headphones: QU-16 phone jack = Mix 5-6 PAFL only. phones.py setup/solo/all controls it (kit, Deluge, Logic ST1, pre-fader). Logic input monitoring off.
- Kick mic polarity is reversed against the overheads (cancelled ~3 dB below 100 Hz). Board ch1 polarity flipped 2026-11-23. Overhead pair itself is phase-OK.
- Snare gain raised to +21 dB (VA 0x32) 2026-11-23. OH placement: snare reaches both overheads within ~6 cm (take 94, 25 hits, 150-1500 Hz per-hit correlation). Keep this position.

## Drum mix starting point (blessed 2026-11-23)

Alex's call: raw and natural beats heavily processed. Every big chain (presets, gate, Enveloper, crush, 50% tape) sounded worse. Start here and add one touch at a time, his OK each.

Board (QU-16): saved as scene 3 "drumz". Gains kick +20, snare +21, OH +20/+20; kick polarity flipped (reaches the recording). Board EQ/comp only affect phones, never the recording.

Logic ("Claude Jams?"): kick, snare, oh r, oh l sit in a summing stack "Drum Mix" (Sum 3).
- Levels: kick -11, snare -11, oh r -13, oh l about -14. OH pan about ±30.
- kick: no plugins.
- snare, oh r, oh l: Channel EQ with only the low cut on, 60 Hz. No sends.
- Drum bus: Compressor (Vintage VCA, threshold -21 dB, ratio 2.1:1, attack about 41 ms, auto gain off), then ChromaGlow (Magnetic, drive 10%, filters off).
- Snare mic is right on the head; about 22 dB snare-over-cymbal separation is normal. No gate.

## Recording vs playback (Claude handles it, never Alex)
- Recording a take: ST1 (Logic) send to Mix 5-6 = off (`63 40, 62 20, 06 00, 26 04`), so old Deluge takes don't double the live Deluge in his phones.
- Listening back: ST1 send to Mix 5-6 back to 0x62.
- Phones for jams (2026-11-23): kit 0x4C/0x4C, OH 0x44/0x44, Deluge 0x62.
