# Patch bay: all 41 jacks

41 x 3.5 mm jacks, front and rear: 21 inputs, 16 outputs, 4 mult points [manual p.58]. (Page 9 says "21 inputs and 20 outputs", which counts the 4 mult points as outputs [manual p.9].) The count below adds up to 21 + 16 + 4 = 41 and was built from every jack description in the manual.

"Normalled" = what the jack is connected to when nothing is plugged in; plugging in breaks that connection. Ranges are the manual's own spec lines. Page numbers are the printed page.

| # | Jack | Section | In/Out | Range (manual) | Normalled / notes | Page |
|---|---|---|---|---|---|---|
| 1 | WAVE OUT | Osc 1 | Out | 10 V p-p | Osc 1 set by OCTAVE + WAVEFORM | 13 |
| 2 | PITCH IN | Osc 1 | In | -5 V to +5 V, 1 V/oct | Summed with internal pitch CV (keyboard/arp/seq/MIDI); Osc 1 only | 14 |
| 3 | PWM IN | Osc 1 | In | -5 V to +5 V | Pulse width of Square / Narrow Pulse only | 14 |
| 4 | WAVE OUT | Osc 2 | Out | 10 V p-p | Includes FREQUENCY and SYNC state | 15 |
| 5 | PITCH IN | Osc 2 | In | -5 V to +5 V, 1 V/oct | Summed with internal pitch CV; Osc 2 only | 15 |
| 6 | LIN FM IN | Osc 2 | In | -5 V to +5 V, AC coupled | Linear FM of Osc 2 (Osc 2 has LIN FM instead of PWM IN [video: ciVigeCZiXA]) | 15 |
| 7 | OSC 1 IN | Mixer | In | 10 V p-p audio | Replaces Osc 1 in the mixer; OSCILLATOR 1 knob sets level | 17 |
| 8 | OSC 2 IN | Mixer | In | 10 V p-p audio | Replaces Osc 2 in the mixer | 17 |
| 9 | NOISE IN | Mixer | In | 10 V p-p audio | Replaces white noise in the mixer | 17 |
| 10 | OUTPUT | Mixer | Out | 10 V p-p | Mixer sum. Mixer is DC coupled, can sum CVs | 16-17 |
| 11 | INPUT | Filter (LPF) | In | 10 V p-p audio | Normalled from Mixer OUTPUT. Not for line/instrument level: use rear INSTRUMENT IN | 19 |
| 12 | OUTPUT | Filter (LPF) | Out | 10 V p-p | Normalled to VCA IN | 19, 24 |
| 13 | ENV AMT IN | Filter | In | -8 V to +8 V | Modulates the ENVELOPE AMT knob | 20 |
| 14 | CUTOFF IN | Filter | In | -5 V to +5 V | Summed with CUTOFF, KBD TRACK, ENV AMT | 20 |
| 15 | TRIGGER IN | Envelope | In | 0 V to 8 V, fires above 2.3 V | Normalled from keyboard / arp / seq gate; patching overrides keys | 22 |
| 16 | + ENV OUT | Envelope | Out | 0 V to 8 V | ADSR | 22 |
| 17 | - ENV OUT | Envelope | Out | -8 V to 0 V | Inverted ADSR | 22 |
| 18 | VCA AMT IN | Output | In | DRONE: 0 V to 8 V; ENV / KB RLS: -8 V to +8 V | DRONE: patching sets internal VCA CV to zero, your CV alone sets level. ENV / KB RLS: multiplied with envelope | 24 |
| 19 | VCA IN | Output | In | 10 V p-p audio | Normalled from Filter OUTPUT | 24 |
| 20 | REVERB IN | Output | In | 10 V p-p audio | Normalled from VCA output | 24 |
| 21 | RATE IN | Modulation (LFO) | In | -5 V to +5 V, 1 V/oct | Added to RATE knob; KB OUT here makes the LFO track keys | 26 |
| 22 | SYNC IN | Modulation | In | 0 V to 10 V, rising above 3 V resets | Resets LFO wave | 26 |
| 23 | WAVE OUT | Modulation | Out | 10 V p-p (-5 V to +5 V) | Selected LFO wave | 26 |
| 24 | S/H OUT | Modulation | Out | -5 V to +5 V | Noise sampled each LFO cycle; no internal routing | 26 |
| 25-28 | MULT x4 | Utilities | Passive | n/a | 4 jacks in parallel, unbuffered. Split signals freely; only merge AC-coupled audio (Osc wave outs, filter out, HPF out, reverb out, Eurorack out) | 27, 58 |
| 29 | INPUT | Utilities HPF | In | 10 V p-p audio | Static -6 dB/oct high pass, not wired anywhere until patched | 27-28 |
| 30 | OUTPUT | Utilities HPF | Out | 10 V p-p | | 28 |
| 31 | INPUT | Utilities Attenuator | In | -8 V to +8 V | Normalled to a positive voltage: unpatched, output is a -/+ 8 V DC offset set by the knob | 28 |
| 32 | OUTPUT | Utilities Attenuator | Out | -8 V to +8 V | Bipolar: centre = 0, CW = normal, CCW = inverted | 28 |
| 33 | GATE OUT | Arp/Seq | Out | 8 V | Key gate, or arp/seq gate while running | 31 |
| 34 | KB OUT | Arp/Seq | Out | -5 V to +5 V, 1 V/oct (0-10 V option, Global 0.9) | Key pitch, or arp/seq pitch while running | 31, 41 |
| 35 | KB VEL OUT | Arp/Seq | Out | 0 V to 5 V (manual p.31); Global 1.5 offers -5/+5 or 0-10 V | Velocity from keys/arp; accent envelope when the sequencer plays | 31, 42 |
| 36 | EURORACK OUT | Rear | Out | 10 V p-p (-5 V to +5 V) | Copy of main out, not affected by VOLUME | 36 |
| 37 | REVERB OUT | Rear | Out | 10 V p-p | Spring tank only, always 100 % wet | 37 |
| 38 | CLOCK IN | Rear | In | 0 V to 5 V, rising above 3 V | Clock or Step-Advance (Global 0.6), PPQN Global 0.7 | 37, 40-41 |
| 39 | ON/OFF IN | Rear | In | 0 V to 5 V, above 2.5 V = on | Starts/stops arp/seq | 37 |
| 40 | RESET IN | Rear | In | 0 V to 5 V, above 3 V | Back to start of pattern without stopping | 37 |
| 41 | CLOCK OUT | Rear | Out | 0 V to 5 V | Arp/seq RATE x Global 0.8 PPQN; Global 1.7 when | 37, 41, 43 |

Inputs (21): 2, 3, 5, 6, 7, 8, 9, 11, 13, 14, 15, 18, 19, 20, 21, 22, 29, 31, 38, 39, 40. Outputs (16): 1, 4, 10, 12, 16, 17, 23, 24, 30, 32, 33, 34, 35, 36, 37, 41. Mult: 25-28.

Not 3.5 mm (so not in the 41): 1/4" MAIN OUT / HEADPHONE (TRS, mono; use a TS cable for line out or you get phase cancellation), 1/4" INSTRUMENT IN (hi-Z, no gain control, feeds the mixer), MIDI IN / OUT / THRU (5-pin DIN), USB MIDI, 12 V DC, FINE TUNE knob [manual p.8, p.36, p.38, p.58].

## Internal normals (the default signal path) [manual p.10 signal flow, p.17-24]
Osc 1 + Osc 2 + Noise (or INSTRUMENT IN) → Mixer → LPF INPUT → LPF OUTPUT → VCA IN → VCA → REVERB IN → spring + MIX → VOLUME → main out. Keyboard / arp / seq / MIDI gate → TRIGGER IN → envelope → VCA (ENV mode) and filter (ENV AMT). Keyboard pitch → both oscillators (+ PITCH IN), filter via KBD TRACK (OFF / 1:2 / 1:1, 1:1 = 1 V/oct [manual p.18-19]). LFO → pitch / cutoff / pulse width via the AMT knobs, scaled by the MOD wheel [manual p.12, p.25-26]. HPF, attenuator, mult and S/H are not in the path until patched [manual p.26-27].

## Patching ideas from the videos
- Gate out → LFO SYNC IN + LFO rate at minimum + S/H OUT → pitch: new random note on each key [manual p.26; video: rB7rDnY-zcY].
- KB VEL OUT → CUTOFF IN for velocity on the filter (no internal velocity routing) [manual p.10; video: jIeRMklOTU8]; accent from the sequencer comes out of the same jack [manual p.31; video: H6qtxrWPzg4].
- Attenuator out (unpatched input = DC offset) → Osc 1 PITCH IN as a fine tune / detune knob for Osc 1 [manual p.28; video: jIeRMklOTU8].
- LFO WAVE OUT → VCA AMT IN with VCA MODE DRONE for tremolo [manual p.24; video: rB7rDnY-zcY].
- Osc 2 → HPF → Mult, LPF out → same Mult → VCA IN: each oscillator through its own filter [manual p.27].
