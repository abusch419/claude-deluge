# Alex's studio rig (from his Notion page "Megazord Audio Forge", last edited 2026-11-06, he says it's still accurate)

## MIDI
- Acoustic kit triggers → ddrum box ┐
- SPD-SX pad                        ├→ MIDI merger box → Deluge 5-pin MIDI IN
- Moog One MIDI out                 ┘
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
