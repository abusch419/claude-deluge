# Spring reverb, audio in/out, and processing other gear

## Spring reverb [manual p.9, p.23-24, p.37]
- A real 6" analog spring tank, after the VCA. MIX knob crossfades dry to fully wet; VOLUME comes after MIX.
- **REVERB IN** (front) is normalled from the VCA output; patch anything in to reverb it. **REVERB OUT** (rear 3.5 mm) is always 100 % wet at Eurorack level, regardless of MIX. Together they make the spring a standalone effect.
- It picks up vibration and electromagnetic noise (radio, phones): "normal" for a spring tank [manual p.23]. Kick the case for the classic spring crash [video: Omv19RZbgu0].
- Forum gotchas: very sensitive to bumps; tanks going silent or distorted, fixed by service or by tightening/knocking the unit; tank screws reported loose [forum: Moog forum "Anyone finding the spring reverb on Grandmother problematic?", "Grandmother / Spring Reverb Gone"]. Keep phones off the case.
- "Based on the Moog 905" appears in a retailer listing only, not the manual (search snippet, low trust).
- Dub use with the Deluge (`[inferred]`): for spring only, patch a signal into REVERB IN and take REVERB OUT back to the desk (INSTRUMENT IN would go through the mixer and filter first). REVERB IN expects 10 V p-p Eurorack level, which is not line level from the QU-16; set levels by ear.

## Audio out [manual p.8, p.36]
- MAIN OUT / HEADPHONE: one 1/4" TRS jack, mono. Use a TS cable for line out; TRS gives phase cancellation and a weak signal.
- EURORACK OUT (3.5 mm): copy of the main out at -5 to +5 V, not affected by VOLUME.
- Mixer levels above about 1 o'clock overdrive the mixer (gentle, then heavy distortion) [manual p.15-16]; EthanJamesMusic: around 1-2 o'clock is unity [video: Omv19RZbgu0].

## Processing external audio [manual p.9, p.17, p.19, p.23, p.36]
- **INSTRUMENT IN** (rear 1/4"): high-impedance, no gain control, built for guitar level and boosted to 10 V p-p into the mixer; phones, drum machines and synths clip it easily (use the source's volume). Set VCA MODE to **DRONE** so it passes without a key held.
- Or a Eurorack-level signal into Mixer OSC 1 / OSC 2 / NOISE IN, LPF INPUT, VCA IN or REVERB IN. Do not put line/instrument level into the filter input [manual p.19].
- Deluge audio through the Grandmother filter (`[inferred]` patch): Deluge line out → INSTRUMENT IN, VCA DRONE, filter by hand or by Deluge CV 2 → CUTOFF IN; Grandmother audio back to the Deluge line in or QU-16 ch 16.

## Playing it from other external gear
- MIDI keyboard or the Moog One over DIN/USB, channel 1 by default [manual p.38, p.40].
- Any CV/gate source: positive gate into TRIGGER IN (above 2.3 V, max 8 V), 1 V/oct into both PITCH INs through the MULT [manual p.14-15, p.22, p.27]; a KeyStep or sequencer can play the oscillators separately for 2-3 note paraphony with the LFO as a third voice [video: ciVigeCZiXA]. Korg SQ-64 demo: pitch into Osc 1, gate into ENV AMT IN for filter hits [video: 4xYyzEzLH1I].
- Grandmother as a controller: GATE OUT, KB OUT, KB VEL OUT and Eurorack levels into a modular, a Mother-32 or DFAM [manual p.9, p.31; video: TJYMEOEzU_U]; Local Off to play only external gear (also turns off those three jacks) [manual p.41].
