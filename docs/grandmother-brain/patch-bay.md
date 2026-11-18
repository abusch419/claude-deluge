# Patch bay: all 41 jacks

41 x 3.5 mm jacks, front and rear: 21 inputs, 16 outputs, 4 mult points [std p.54; dark p.58]. (The overview page says "21 inputs and 20 outputs", which counts the 4 mult points as outputs [std p.7; dark p.9].) The list below adds up to 21 + 16 + 4 = 41.

"Normalled" = what the jack is connected to when nothing is plugged in; plugging in breaks that connection. Two spec sources: the standard manual's patch point index (impedance + range, firmware 1.0.2 era) [std p.39-42] and the Dark manual's per-jack spec lines [dark p.13-37]. Where they disagree, both are shown; Dark is the later document (Aug 2020), not proof of which is right for Alex's unit.

| # | Jack | Section | In/Out | Range: std index [std p.39-42] | Range: Dark | Normalled / notes |
|---|---|---|---|---|---|---|
| 1 | WAVE OUT | Osc 1 | Out | 2K, 10 V p-p AC coupled | 10 V p-p [dark p.13] | Set by OCTAVE + WAVEFORM |
| 2 | PITCH IN | Osc 1 | In | 90K, -5 to +5 V | -5 to +5 V, 1 V/oct [dark p.14] | Summed with internal pitch CV; Osc 1 only |
| 3 | PWM IN | Osc 1 | In | 100K, **0 to +5 V** | **-5 to +5 V** [dark p.14] | Square (50 %) / Narrow Pulse (25 %) only. Osc 1 only; Osc 2 has no PWM jack [video: 0GFqHZlC70w] |
| 4 | WAVE OUT | Osc 2 | Out | 2K, 10 V p-p AC | 10 V p-p [dark p.15] | Includes FREQUENCY and SYNC |
| 5 | PITCH IN | Osc 2 | In | 90K, -5 to +5 V | -5 to +5 V, 1 V/oct [dark p.15] | Osc 2 only |
| 6 | LIN FM IN | Osc 2 | In | 90K, -5 to +5 V | -5 to +5 V, AC coupled [dark p.15] | Linear FM of Osc 2 |
| 7 | OSC 1 IN | Mixer | In | 100K, -5 to +5 V | 10 V p-p [dark p.17] | Replaces Osc 1; OSCILLATOR 1 knob = level. Takes CV too [std p.40] |
| 8 | OSC 2 IN | Mixer | In | 100K, -5 to +5 V | 10 V p-p [dark p.17] | Replaces Osc 2 |
| 9 | NOISE IN | Mixer | In | 100K, -5 to +5 V | 10 V p-p [dark p.17] | Replaces white noise. Favourite feedback / third-oscillator input [video: 3rcQG4FIQq0; video: l0T7iocjEuU] |
| 10 | OUTPUT | Mixer | Out | 2K, level = knobs | 10 V p-p [dark p.17] | Mixer is DC coupled, sums CVs [std p.14]. Patching this out does **not** break the mixer → filter normal [video: k77NItmUD5U; video: EKAbgxiGbPM] |
| 11 | INPUT | Filter (LPF) | In | 100K, -5 to +5 V | 10 V p-p [dark p.19] | Normalled from Mixer OUTPUT. Not for line/instrument level: use rear INSTRUMENT IN [std p.17] |
| 12 | OUTPUT | Filter | Out | 2K, 10 V p-p AC | 10 V p-p [dark p.19] | Normalled to VCA IN [std p.42] |
| 13 | ENV AMT IN | Filter | In | 110K, -8 to +8 V DC | -8 to +8 V [dark p.20] | Summed with ENVELOPE AMT knob |
| 14 | CUTOFF IN | Filter | In | 100K, -5 to +5 V | -5 to +5 V [dark p.20] | Summed with CUTOFF, KBD TRACK, ENV AMT |
| 15 | TRIGGER IN | Envelope | In | 100K, 0 to +8 V DC, **fires > 1.2 V** | 0 to +8 V, **fires > 2.3 V** [dark p.22] | Normalled from keyboard / arp / seq gate; patching overrides the keys |
| 16 | + ENV OUT | Envelope | Out | 5 ohm, 10 V p-p DC | 0 to +8 V [dark p.22] | ADSR |
| 17 | - ENV OUT | Envelope | Out | 5 ohm, 10 V p-p DC | -8 to 0 V [dark p.22] | Inverted ADSR |
| 18 | VCA AMT IN | Output | In | 100K; DRONE 0 to +8 V; ENV/KB RLS -8 to +8 V | same [dark p.24] | DRONE: your CV alone sets level. ENV/KB RLS: "multiplied" [std p.22; dark p.24] vs "summed" [std p.41]; see envelope-and-vca.md |
| 19 | VCA IN | Output | In | 100K, -5 to +5 V | 10 V p-p [dark p.24] | Normalled from Filter OUTPUT |
| 20 | REVERB IN | Output | In | 100K, -5 to +5 V | 10 V p-p [dark p.24] | Normalled from VCA output. Patched signal bypasses the VCA, so it sounds continuously [video: k77NItmUD5U] |
| 21 | RATE IN | Modulation | In | 100K, -5 to +5 V | -5 to +5 V, 1 V/oct [dark p.26] | Added to RATE knob; KB OUT here makes the LFO track keys |
| 22 | SYNC IN | Modulation | In | 100K, **0 to +5 V**, rising edge | **0 to +10 V**, rising > 3 V [dark p.26] | Restarts LFO phase |
| 23 | WAVE OUT | Modulation | Out | 5 ohm, 10 V p-p DC | 10 V p-p (-5 to +5) [dark p.26] | Selected LFO wave |
| 24 | S/H OUT | Modulation | Out | 2K, -5 to +5 V | -5 to +5 V [dark p.26] | Noise sampled each LFO cycle; no internal routing |
| 25-28 | MULT x4 | Utilities | Passive | unbuffered | n/a [dark p.27] | Split freely. Merge only AC-coupled audio: Osc wave outs, filter out, HPF out, reverb out, Eurorack out [std p.25, p.40]. Merging drops level [video: z9y_iw_p7Kw] |
| 29 | INPUT | HPF | In | 110K, -5 to +5 V | 10 V p-p [dark p.28] | Static -6 dB/oct, no CV [std p.25]; not wired until patched |
| 30 | OUTPUT | HPF | Out | 2K, 10 V p-p AC | 10 V p-p [dark p.28] | |
| 31 | INPUT | Attenuator | In | 100K, -8 to +8 V | -8 to +8 V [dark p.28] | Normalled to a positive voltage: unpatched, output is a -/+ 8 V DC offset set by the knob [std p.26] |
| 32 | OUTPUT | Attenuator | Out | 5 ohm, set by knob, 12 o'clock = 0 | -8 to +8 V [dark p.28] | Bipolar: CW normal, CCW inverted. No CV control of the knob [video: qgfW-Rw6t48] |
| 33 | GATE OUT | Arp/Seq | Out | 5 ohm, +8 V gate | +8 V [dark p.31] | Key gate, or arp/seq gate while running |
| 34 | KB OUT | Arp/Seq | Out | 5 ohm, -5 to +5 V | -5 to +5 V, 1 V/oct [dark p.31]; 0-10 V option Global 0.9 | Key pitch, or arp/seq pitch |
| 35 | KB VEL OUT | Arp/Seq | Out | 5 ohm, 0 to +5 V | 0 to +5 V [dark p.31] | Velocity from keys/arp; accent envelope while the sequencer plays. **Source conflict:** both manuals print 0 to +5 V, but Global 1.5 (1.1.0+) says the default range is -5 to +5 V with a 0 to 10 V option [rn110 p.6]; a user test found 0 to +5 V on a 2018 unit [forum: moog 20030#2]. Which applies to Alex's unit: `[device-check]` |
| 36 | EURORACK OUT | Rear | Out | 2K, -5 to +5 V AC, peaks to ±8 V; after REVERB MIX, before VOLUME | 10 V p-p [dark p.36] | Copy of main out |
| 37 | REVERB OUT | Rear | Out | 1K, 10 V p-p AC | 10 V p-p [dark p.37] | Spring only, always 100 % wet |
| 38 | CLOCK IN | Rear | In | 100K, **-5 to +5 V** | **0 to +5 V**, sync pulse > 3 V [dark p.37] | Clock or Step-Advance (Global 0.6), PPQN Global 0.7 |
| 39 | ON/OFF IN | Rear | In | 100K, > 2.5 V on, < 2.5 V off | 0 to 5 V [dark p.37] | Starts/stops arp/seq |
| 40 | RESET IN | Rear | In | 100K, **> 2.5 V** | 0 to 5 V, **> 3 V** [dark p.37] | Back to start without stopping |
| 41 | CLOCK OUT | Rear | Out | "100K" (as printed), 0 to +5 V | 0 to +5 V [dark p.37] | Arp/seq RATE x Global 0.8 PPQN; Global 1.7 when |

Inputs (21): 2, 3, 5, 6, 7, 8, 9, 11, 13, 14, 15, 18, 19, 20, 21, 22, 29, 31, 38, 39, 40. Outputs (16): 1, 4, 10, 12, 16, 17, 23, 24, 30, 32, 33, 34, 35, 36, 37, 41. Mult: 25-28.

Not 3.5 mm (so not in the 41): 1/4" MAIN OUT / HEADPHONE (TRS, mono; use a TS cable for line out or you get phase cancellation), 1/4" INSTRUMENT IN (no gain control, feeds the mixer), MIDI IN / OUT / THRU (5-pin DIN), USB MIDI, 12 V DC (2 A, positive tip), FINE TUNE knob [std p.6, p.34, p.36, p.54].

## Internal normals (the default signal path) [std p.8, p.14-22]
Osc 1 + Osc 2 + Noise (or INSTRUMENT IN) → Mixer → LPF INPUT → LPF OUTPUT → VCA IN → VCA → REVERB IN → spring + MIX → VOLUME → main out. Keyboard / arp / seq / MIDI gate → TRIGGER IN → envelope → VCA (ENV mode) and filter (ENV AMT). Keyboard pitch → both oscillators (+ PITCH IN), filter via KBD TRACK (OFF / 1:2 / 1:1, 1:1 = 1 V/oct [std p.16-17]). LFO → pitch / cutoff / pulse width via the AMT knobs, scaled by the MOD wheel [std p.10, p.23-24]. HPF, attenuator, mult and S/H are not in the path until patched [std p.24-25]. Velocity has no internal routing [std p.8].

## Patching ideas from the videos
- Gate out → LFO SYNC IN + LFO rate at minimum + S/H OUT → pitch or cutoff: new random value per key [std p.24; video: rB7rDnY-zcY; video: Dnal_BjpwU0].
- KB VEL OUT → CUTOFF IN (or ENV AMT IN) for velocity [std p.8; video: jIeRMklOTU8; video: LYsA52H-qgQ]; accent comes out of the same jack [std p.29].
- Attenuator out (unpatched input = DC offset): fine tune for Osc 1 into PITCH IN [video: jIeRMklOTU8]; negative into RATE IN for LFO cycles minutes long [video: k77NItmUD5U]; into RESET IN as a manual sequence restart knob [video: 0FCD91zYvTw].
- KB OUT → attenuator → CUTOFF IN = variable, invertible key tracking [video: 8xXwZfPNOpQ; video: cVOogHXW4FU].
- **LFO as third oscillator**: KB OUT → RATE IN, LFO WAVE OUT → NOISE IN; SHIFT (HOLD) + RATE fine-tunes [std p.23; video: 3rcQG4FIQq0; video: APKrie1YjL4]. Costs you the only LFO [video: qgfW-Rw6t48].
- LFO WAVE OUT → VCA AMT IN = tremolo / AM [std p.22; video: rB7rDnY-zcY; video: WCbiYZAkDUE].
- LFO WAVE OUT → TRIGGER IN retriggers the envelope at the LFO rate [video: k77NItmUD5U; video: lCxJ4cLqvGs].
- Envelope → attenuator → Osc 2 PITCH IN with SYNC on = sync sweep [video: LZDVV-4lZvg].
- Filter as a sine source / 2-op FM: resonance full, KBD TRACK 1:1, LPF OUT → NOISE IN, MIXER OUT → VCA IN, a dummy cable in filter INPUT [video: srsNVodj860].
- Band-pass: HPF and LPF in series [std p.15, p.17]; notch or per-oscillator filtering: both in parallel summed in the mult → VCA IN [std p.25; video: EKAbgxiGbPM; video: k77NItmUD5U].
- Feedback drive: EURORACK OUT, FILTER OUT or MIXER OUT → NOISE IN [video: l0T7iocjEuU; video: GHw-uiS_cyM].
- Less muddy reverb: filter out → mult → VCA IN and → HPF → REVERB IN [video: dTJL0DD2CMk].

## Pass notes
- Second pass: added the standard manual's patch point index; six ranges disagree between manuals (PWM IN, SYNC IN, CLOCK IN, RESET IN, ENV OUTs, TRIGGER IN threshold) and VCA AMT IN wording disagrees inside the standard manual.
- Third pass: normalling behaviour of MIXER OUT, REVERB IN bypassing the VCA, and patch recipes from the transcripts.
- Pass 6 (Fable check): all 41 rows re-read against the re-fetched standard patch point index [std p.39-42] and the Dark per-jack spec lines; every range, impedance and threshold matched. Flagged the KB VEL OUT range as a manual-vs-firmware-notes conflict instead of listing both as consistent.
