# Spring reverb, audio in/out, and processing other gear

## Spring reverb [std p.7, p.21-22, p.35, p.42]
- A real 6" analog spring tank, after the VCA. MIX crossfades dry to fully wet; VOLUME comes after MIX [std p.21].
- **REVERB IN** (front) is normalled from the VCA output; patch anything in to reverb it. A signal there bypasses the VCA, so it sounds continuously [video: k77NItmUD5U]. **REVERB OUT** (rear 3.5 mm, 1K, 10 V p-p) is always 100 % wet at Eurorack level, regardless of MIX [std p.21, p.42]. Together they make the spring a standalone effect [std p.35].
- It picks up vibration and electromagnetic noise (radio, phones): "normal" for a spring tank [std p.21]. The tank is bolted rigidly to the chassis, so knocks crash it [video: e8iRrpgwZMI]; it connects by an internal stereo mini-jack (send + return), which LMNC swapped for a remote tank [video: rqzXBGqME-A; forum: ek 56068#496].
- "Based on the 905": said by Mylar Melodies [video: EqfLMg_M09Y] and a forum quote [forum: ek 56068#224], not by Moog's manuals.
- Forum gotchas: rattle from stands and stage vibration (a heavy table fixed one) [forum: moog 20173#1, #12]; tank screws reported loose [forum: moog 20173#5]; tank coming loose in early units, repaired by Moog [forum: ek 56068#502]; a dead or distorted reverb traced variously to the pot (Moog service, relayed), a loose internal cable, or a stuck spring [forum: moog 21115#3, #5, #6]; heavy distortion with oscillators at full, worked around by lowering the level into REVERB IN with the attenuator [forum: moog 21048#1]; the MIX knob goes from none to a lot in little travel [forum: moog 22036#1; video: 2uj9tlUKkyg]. Keep phones off the case.
- Less muddy reverb (Moog): filter out → mult → VCA IN, and → HPF → REVERB IN [video: dTJL0DD2CMk].
- Dub use with the Deluge (`[inferred]`): for spring only, patch into REVERB IN and take REVERB OUT back to the desk (INSTRUMENT IN would go through the mixer and filter first). REVERB IN is a Eurorack-level input (100K, -5 to +5 V [std p.42]), not line level from the QU-16; set levels by ear. Recording EURORACK OUT dry and REVERB OUT wet as two tracks also works [forum: moog 20176#3].

## Audio out [std p.6, p.21, p.34, p.42]
- MAIN OUT / HEADPHONE: one 1/4" TRS jack, mono. Use a TS cable for line out; TRS gives phase cancellation and a weak signal [std p.6, p.34]. A user found a TRS plug made it very quiet into an interface [forum: moog 20176#1-2].
- EURORACK OUT (3.5 mm, 2K): copy of the main out at -5 to +5 V (peaks to ±8 V), after REVERB MIX, before VOLUME [std p.42].
- Mixer levels above about 1 o'clock start to distort the mixer (gentle, then heavy) [std p.14-15]; creators put the clean range at or below 12 o'clock [video: dpi1WJnuwaA; video: LYsA52H-qgQ]. With three sources, keep mixer levels below 12 o'clock [forum: moog 19855#9].
- Dark edition: a faint note audible at zero volume into a mixer was a ground loop, fixed by plugging straight into the wall; Moog sends a 2-prong supply on request [forum: moog 21166#9, #10].

## Processing external audio [std p.7, p.14-17, p.21, p.34]
- **INSTRUMENT IN** (rear 1/4"): no gain control, preamp built to bring guitar level up to 10 V p-p in the mixer; phones, drum machines and synths clip it easily (use the source's volume) [std p.34]. Set VCA MODE to **DRONE** so it passes without a key held [std p.21; video: E6XdOU_n4gk; video: lCxJ4cLqvGs]. A passive guitar straight in is weak [video: E6XdOU_n4gk].
- Or a Eurorack-level signal into Mixer OSC 1 / OSC 2 / NOISE IN, LPF INPUT, VCA IN or REVERB IN. Do not put line/instrument level into the filter input [std p.17]. Low-level sources (a Pocket Operator) are barely audible there [forum: ek 56068#194, #206].
- Deluge audio through the Grandmother filter (`[inferred]` patch): Deluge line out → INSTRUMENT IN, VCA DRONE, filter by hand or by Deluge CV 2 → CUTOFF IN; Grandmother audio back to the Deluge line in or QU-16 ch 16.

## Playing it from other external gear
- MIDI keyboard or the Moog One over DIN/USB, channel 1 by default [std p.36-37].
- Any CV/gate source: positive gate into TRIGGER IN, 1 V/oct into both PITCH INs through the MULT [std p.12-13, p.20, p.25]; a KeyStep or sequencer can play the oscillators separately for 2-3 note paraphony with the LFO as a third voice [video: ciVigeCZiXA]. With one envelope, add-on paraphony boxes work cleanly only in DRONE [forum: ek 56068#511]. Korg SQ-64 demo: pitch into Osc 1, gate into ENV AMT IN for filter hits [video: 4xYyzEzLH1I]. Subharmonicon: its sequencer CVs into the PITCH INs, its trigger into the gate [forum: ek 56068#537]. Solarj instead clocks the Subharmonicon from GATE OUT and sends its sequencer into CUTOFF IN [video: L946yzuqnUM].
- Grandmother as a controller: GATE OUT (+8 V), KB OUT, KB VEL OUT and Eurorack levels into a modular, a Mother-32 or DFAM [std p.7, p.29, p.39; video: TJYMEOEzU_U; video: YyVeym4wO8o]; Local Off to play only external gear (whether the CV jacks stay live depends on firmware, see [midi-and-global-settings.md](midi-and-global-settings.md)). CLOCK OUT measured 4.7-5.0 V [forum: moog 22871#1, #3]; driving a DFAM from it was unreliable before 1.1.x [forum: ek 56068#468].

## Pass notes
- Second pass: citations moved to the standard manual; Eurorack out position (after MIX, before VOLUME) and impedances added.
- Third and fourth passes: tank construction, reverb faults, ground loop, level gotchas.
