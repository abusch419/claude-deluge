# Synth engine and live sound design

Plain English: every synth (and every kit row) is a "sound": 2 oscillators (or samples), noise, 2 filters, 4 envelopes and 4 LFOs (since c1.3), a mod matrix, unison, an arpeggiator and a per-sound FX chain. Modes: subtractive, FM, ring mod; oscillator types include wavetable; the DX7 engine is a separate synth type (c1.2). Exact param lists, value scales and voice signal path: `../firmware/sound-engine.md`.

## Three ways to reach any parameter [video: aBeeDwukpTs]
1. **Shift + the labelled grid pad** (fastest). Pads are grouped by section, labelled sideways, param under the pad. Then turn SELECT. c1.3 layered shortcuts: press the same pad again (it turns yellow) for the second layer (ENV1->ENV3, ENV2->ENV4, LFO1->LFO3, LFO2->LFO4, unison number->spread, compressor threshold->ratio, stutter rate->direction) [cl c1.3; video: 7n1SutbgmCc].
2. **Gold knobs** with the parameter-pair strip above them (volume/pan, cutoff/res, attack/release, delay amount/time, sidechain/reverb, mod FX rate/depth, stutter/custom). Pressing a gold knob toggles that pair's mode (filter type, ping-pong, reverb room size...) [doc: reference/shortcuts.mdx]. LEARN + turn gold assigns any param to the custom slot.
3. **Menus**: press SELECT in a clip (Sound menu). OLED c1.3 shows horizontal pages of up to 4 params (SYNTH/KIT/MIDI/CV pick the item, SCALE/CROSSSCREEN page) [cl c1.3].
Fine edits: press-turn SELECT or Shift + turn SELECT (c1.3 horizontal menus); Shift + turn SELECT = jump +/-5 in lists (c1.0) [cl].

## Building a synth from scratch: Simon Jakobsson's method [video: Z9s4UsW9vpo] (high priority for Alex)
His workflow, step by step, with the buttons he used (official firmware era; all still valid on 1.3.0):
1. **New blank synth**: in song view make a clip, then Shift + SYNTH (init patch, a square-ish basic sound) [also doc: reference/shortcuts.mdx "Load blank synth"].
2. **Osc 1 type**: Shift + TYPE pad (osc 1 section) -> saw. Subtractive mode is the default; he prefers it over FM/ring mod.
3. **Osc 2**: Shift + osc 2 TYPE -> square; lower its level (osc 2 volume pad).
4. **Moving pulse width**: Shift + osc 2 PULSE WIDTH, then while that pad blinks, Shift + LFO1 pad and turn SELECT for depth (that's a patch cable LFO1 -> PW). Slow LFO1 rate for a drawn-out sweep.
5. **Filter movement**: Shift + LPF FREQUENCY shows the value; while it blinks, Shift + LFO pad again, and set a **negative** depth (e.g. -16) so it moves opposite to other LFO1 targets. Set cutoff around -8 equivalent. (Patch depths are bipolar -50..+50 [cl c1.1].)
6. **Envelope**: Shift + ENV1 ATTACK = short but not clicky (1); sustain/decay to taste; release ~15. Tip: tap the env pads directly instead of holding Shift each time when already in that section.
7. **Voicing**: default polyphonic; mono for basses and leads (Shift + POLYPHONY in the voice section -> mono, add portamento if wanted).
8. **Fatten**: Shift + UNISON NUMBER (e.g. 10 voices on an arp, 8 on chords, 2 on bass) and UNISON DETUNE right below it (18 for chords, slight for bass). More voices = chorus-like; too many eats space. c1.3: press the pad again for unison stereo spread [cl c1.3].
9. **Delay**: gold DELAY knob for amount; press the knob to toggle ping-pong (wide stereo).
10. **Reverb**: gold REVERB; press the knob to cycle room size small/medium/large.
11. **Sidechain glue**: raise sidechain amount on each synth; a kit clip whose kick is the sidechain trigger ducks everything (he even used a silent second kit as a trigger). Shift + sidechain release/attack/shape to tune pumping.
12. **Chords pad**: saw, slower attack, longer release, 8 unison voices detune 18, strong sidechain, ping-pong delay; press the LPF gold knob to switch to **HPF** to remove low end so it doesn't clash with the bass.
13. **Bass with life**: mono, 2 unison voices barely detuned, osc 2 square with **pulse width patched to RANDOM** (Shift + PW, then Shift + RANDOM pad) and cutoff also patched to random: every note slightly different, "less like a preset". Tune random depth down if it's too much.
14. **Kit sounds**: transpose a drum sample (Shift + TRANSPOSE), pan slightly, reverb on snares, layer a clap with the snare.
15. **Colour**: Shift + turn VERTICAL recolours the clip/row.
16. Then sequence: Shift + turn HORIZONTAL fixes clip length; a 7/8 clip against 4/4 gives polyrhythm; note probability (hold note + turn SELECT) 40-70% keeps toms alive.
Agent translation: each of these is a param an agent can set by CC (MIDI Follow) or, on an r-build, by pad/knob injection; see "How an agent designs and tweaks sounds live" below.

## Synth modes and oscillators
- Modes: Subtractive, FM (2 carriers + 2 modulators, modulator feedback), Ring mod [video: aBeeDwukpTs; ../firmware/sound-engine.md §3].
- Osc types: sine, triangle, square, saw, analog saw, analog square, wavetable, sample, input L/R/stereo (process live audio through the synth) [video: aBeeDwukpTs; ../firmware/sound-engine.md].
- Wavetable (official 4.0): load a wavetable WAV as osc type; WAVE INDEX (wavetable position) is modulatable by LFO/env [video: 3tYMxQtrEic, oSLIhBLWnJM, Q3MSScjkkj0, 3M_LwDUKYt8, rGBRG9TUTWk]. Menu doc: `fw-v1.3.0/docs/menus/oscillator/wave_index.md`.
- Sample oscillator: multisamples (load a folder with long press), time stretch, pitch/speed linking, loop points [video: aBeeDwukpTs]; see kits-and-samples.md.
- Per-osc: transpose (cents), retrigger phase, pulse width, osc sync (osc 2 to 1) [doc: docs/menus/oscillator/*].
- Noise level, vibrato, portamento in the voice section.
- **DX7 engine (c1.2)**: enable community setting DX7, then new synth type DX7; import patches from `.syx` banks; full operator editing in the DX7 menu, OLED editor view and keyboard-view sidebar [doc: dx_synth.mdx; video: T0hJ3IyWAuE, IiwvwLqUmq4, bNX4QzWAwSE].
- Filters in FM mode (c1.2, off by default) [cl].

## Filters
LPF (12/24 dB ladder, drive, SVF), HPF, plus SVF notch/bandpass (c1.0); LPF/HPF MORPH (sweeps SVF type, adds ladder drive / HPF filter FM); routing HPF->LPF, LPF->HPF or parallel [cl c1.0]. Press the cutoff/res gold knob: upper toggles LP/HP/EQ target, lower cycles slope [doc: reference/shortcuts.mdx].

## Envelopes and LFOs
- ENV1 = amplitude, ENV2 free; c1.3 adds ENV3, ENV4 [cl c1.3].
- LFO1 global (syncs to the grid), LFO2 per voice (c1.2 sync per note), c1.3 adds LFO3 (global) and LFO4 (per voice) [cl].
- Shapes: sine, triangle, square, saw, S&H, random walk (c1.0), warble (c1.3). Sync rates incl. triplets and dotted (c1.0) [cl].
- Trick: Simon Jakobsson builds a custom stutter with LFOs [video: 8nixFhgpAZ4 title].

## Mod matrix (patch cables)
Sources: ENV1-4, LFO1-4, velocity, note (key tracking), random, aftertouch, sidechain, X/Y (MPE/mod wheel; mod wheel maps to Y since c1.0) [video: aBeeDwukpTs; cl].
Route: Shift + destination pad, then Shift + source pad, turn SELECT for depth (two decimals since c1.0). Tap a destination to see its sources light. Sound > Mod Matrix lists all (c1.0). c1.3: unipolar/bipolar per cable (press-turn SELECT in the cable menu; OLED also MIDI/CV buttons) [cl c1.3]. Gold knobs on cables reach -50..+50 (c1.1). Automation per cable: in its menu press CLIP (c1.1) [cl].

## Voice
Poly / mono / legato; Max Voices (c1.1, new synths default 8); unison number, detune, stereo spread (c1.0); portamento; priority [cl; ../firmware/sound-engine.md §3].
Watch CPU with Settings > Voice usage (c1.3) [src: gui/ui/menus.cpp:1051]. Long releases and stereo-spread unison cost the most [video: 7n1SutbgmCc].

## Sounds sending MIDI (c1.3)
SOUND > MIDI (bottom of the menu): set a channel (and note for drums) so a synth or kit row also sends MIDI notes when it plays [cl c1.3]. For Alex: a kit row could double his backing kick to an external module or the Mac [inferred].

## How an agent designs and tweaks sounds live (Alex's rig)
Paths, safest first:
1. **MIDI Follow CCs** (works today on stock 1.3.0, USB Port 1, channel 1 on his device per `docs/firmware-notes.md:40`). CCs go to the selected/active clip's sound: cutoff, resonance, envelopes, LFO rates, FX sends, unison, arp params, wavetable position, FM amounts. CC numbers: **read his card's MIDIFollow.XML first** (1.3.0 reads `SETTINGS/MIDIFollow.XML`; his backup copy is the old root-level file from 1.1.1, so the active mapping may be the 1.3.0 default regenerated in SETTINGS/) [cl c1.3; ../firmware/sound-engine.md "Which CC table applies"]. Default table: `../firmware/midi-usb-sysex.md` §3. Takeover mode matters: in JUMP the value snaps to the CC; send from the current value (feedback on) to avoid jumps [cf §3.3].
2. **Per-track channels (c1.3)**: configure MIDI Follow track channels so the agent can tweak track 3's filter without changing which clip Alex has selected [cl c1.3].
3. **Patch cable depths and things without CCs** (osc type, filter mode, routing, LFO shape, adding a cable): button-only on stock firmware. On a remote-control r-build an agent can inject Shift + pad presses and SELECT turns, within the allowlist (see midi-cv-and-remote.md). Not available on stock 1.3.0.
4. **Write a preset/song XML on the Mac** and upload (needs Alex's yes per file, `tools/upload.py`), then load it. Best for big changes; never during a take.
Live rules (from `CLAUDE.md` lessons): tune new sounds with Alex by ear, start low, quiet and sparse; change one thing at a time; measure echo/feedback settings before using (delay feedback is a knife edge: CC 20 fades, 24 long tail, 27 runs away on his clavichord); run `guard.py` during any jam.
Musical CC recipes (build, drop, breakdown, warmth, grit): `../firmware/sound-engine.md` §6.

## Videos for deeper synthesis
RSKT Video Manual 09 Subtractive, 10 FM, 11 Ring Mod, 12 Wavetable [video: pd1KYLvXVuE, BykNmbJ6nG8, -pujFVANOxY, oSLIhBLWnJM]; MrWiggly synthesiser basics [video: -ObZ4nY6agc]; Oakland Ghosts Synths for Dummies [video: YDSA1AobDA4]; loopop sound design [video: KQm-OxjSt5Y]; Ron Cavagnaro fat synth [video: xiBfueT6Xcs].
