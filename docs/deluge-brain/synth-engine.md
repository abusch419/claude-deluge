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
8. **Fatten**: Shift + UNISON NUMBER (e.g. 8 voices (the 1.3.0 maximum, `kMaxNumVoicesUnison = 8` [src: definitions_cxx.hpp:272]) on an arp or chords, 2 on bass) and UNISON DETUNE right below it (18 for chords, slight for bass). More voices = chorus-like; too many eats space. c1.3: press the pad again for unison stereo spread [cl c1.3].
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
Live rules (from `CLAUDE.md` lessons): tune new sounds with Alex by ear, start low, quiet and sparse; change one thing at a time; measure echo/feedback settings before using (delay feedback is a knife edge: delay feedback (CC 52 on his map) at value 20 fades, 24 long tail, 27 runs away; keep it at 24 or below (tools/safe_check.py, agent-playbook.md) on his clavichord); run `guard.py` during any jam.
Musical CC recipes (build, drop, breakdown, warmth, grit): `../firmware/sound-engine.md` §6.

## Videos for deeper synthesis
RSKT Video Manual 09 Subtractive, 10 FM, 11 Ring Mod, 12 Wavetable [video: pd1KYLvXVuE, BykNmbJ6nG8, -pujFVANOxY, oSLIhBLWnJM]; MrWiggly synthesiser basics [video: -ObZ4nY6agc]; Oakland Ghosts Synths for Dummies [video: YDSA1AobDA4]; loopop sound design [video: KQm-OxjSt5Y]; Ron Cavagnaro fat synth [video: xiBfueT6Xcs].

## Synthesis details from RSKT Video Manual 09-12 (second pass) [video: pd1KYLvXVuE, BykNmbJ6nG8, -pujFVANOxY, oSLIhBLWnJM; official firmware era]
- Any sound shortcut also opens with audition pad + shortcut pad (no Shift needed); Shift + SYNTH resets to the init patch, a quick "start over".
- **Retrigger phase** (Shift + RETRIG PHASE per osc): two identical oscillators can cancel each other (some notes silent); setting a retrigger phase fixes it, and also removes the click at the start of FM sines with zero attack.
- Osc 1 + sample: a sample on osc 1 and a square/saw on osc 2 keeps sounding after a ONCE sample ends; bring osc 2 level up deliberately.
- Master TRANSPOSE (master column) shifts both oscillators keeping their interval; master LEVEL is the sound's volume.
- Polyphony options: auto (mono until you need poly), poly, mono, legato (later notes stay under the first note's envelope; good for wind/brass), choke (kits). PORTA = portamento.
- **FM**: 2 carriers + 2 modulators; FEEDBACK (FM only, "CAN'T" in subtractive) makes a modulator modulate itself, moving sine toward saw. Modulator TRANSPOSE sets the ratio. "Algorithms" come from Shift + DESTINATION over FM mod 2: carriers or mod 1 (mod 1 always goes to the carriers).
- **Ring mod**: osc levels are fixed at max by design; character comes from osc 1 vs osc 2 transpose and wave types.
- **Wavetable**: fastest load = Shift + BROWSE over sample 1, pick the file, long-press SELECT and choose WAVE (vs a sample); wavetable mode is subtractive under the hood. CUSTOM 2 defaults to wavetable position (also Shift + WAVE INDEX); modulate it from ENV2 for a slow evolving pad, or record knob moves as automation. Two wavetables: load the second on sample 2 / osc 2.
- LFO2 retriggers per note; patching LFO1 into LFO2 rate (Shift + LFO2 RATE, then Shift + LFO1) gives evolving per-note wobble.
- **Synth-engine drums in a kit**: Shift + KIT, BACK out of the browser, Shift + TYPE -> sine; kick = sine transposed down with ENV2 -> pitch and short decay; hat = noise oscillator patched to RANDOM, sustain 0, very short decay. LEARN a gold knob to the hat's decay and record its movement.
- Arp rate can be patched to an LFO (Shift + ARP RATE, Shift + LFO1); then LEARN the LFO rate to a custom gold knob.

## Sound design notes from loopop (second pass) [video: KQm-OxjSt5Y, MZtHX1dEgwg, eJ0k9gYtznw, aBeeDwukpTs]
- **Layer two samples in one synth**: a sample on osc 1 and another on osc 2 (e.g. piano + pan flute), balance with each osc volume: a new instrument with no extra track [video: KQm-OxjSt5Y].
- **Bass without mud**: HPF to remove sub rumble plus LPF on the gold knobs, then EQ bass/treble in the FX menu to taste [video: KQm-OxjSt5Y].
- **Random pitch per note**: Shift + TRANSPOSE, Shift + RANDOM, small depth: slight detune per note, analog-ish [video: KQm-OxjSt5Y].
- **Two sources on one destination**: the second cable is added in the menu: select the destination, press SELECT, pick another source and set its depth (or Sound > Mod Matrix) [video: KQm-OxjSt5Y].
- **Filter envelope**: ENV2 slow attack, short decay, sustain up; Shift + FREQUENCY, Shift + ENV2, raise depth; negative depth closes instead [video: KQm-OxjSt5Y].
- Delay: past the halfway mark on the lower delay knob the delay starts to feed back on itself [video: KQm-OxjSt5Y]. Same danger RSKT warns about.
- Learn presets by reading them: open a factory patch and tap destinations to see which sources light up [video: KQm-OxjSt5Y; also fk2l-3OTRi4 recommends the c1.0 mod matrix menu for this].
- **Line input as an oscillator** (official 1.2+): osc type input L/R/stereo puts live audio through the synth's filter, envelopes and FX; untransposed it keeps full fidelity, transposed it can make chords from one input at some quality loss [video: eJ0k9gYtznw].
- **Samples stream from the card** (official 1.2+): no RAM limit on sample length, so a kit can hold a whole song's stems, one row each, with per-row FX and mutes [video: eJ0k9gYtznw].
- Custom gold slots: LEARN while a param is selected assigns it to the selected gold knob; loopop uses custom 3 for vibrato and custom 2 for an oscillator's pitch [video: MZtHX1dEgwg].
For Alex: stems of a backing track in one kit, one row per stem, give an agent per-stem mutes and filters through MIDI Follow on the kit (kit rows selectable by note with Select Kit Row) [inferred]. The line-in oscillator could put his drum mic through a synth filter envelope for effect hits [inferred; watch feedback].

## From the official Guidebook 4.1, modulation and controls (second pass)
- **Any gold-knob pair can be reassigned**, not just CUSTOM: press the pair button (e.g. LEVEL/PAN), press SELECT and navigate to the param (e.g. Oscillator 1 > Level), hold LEARN + turn the upper or lower gold knob; display LEARNED. Re-assign to undo [guide p.132].
- **Gold knob on a patch-cable depth**: select the pair (e.g. CUSTOM 1), Shift + destination pad, press SELECT down to the cable's depth, hold LEARN + turn the knob [guide p.133]. Same gesture with a MIDI controller knob maps it to the depth.
- Sidechain: upper gold press on SIDECHAIN toggles sync FAST (32nd) / SLOW (8th); SHAPE sets release curve (punchy vs soft); SEND (kit rows only) is how hard that row triggers everyone's sidechain [guide p.129].
- Multisample key ranges: in a multisampled synth Shift + BROWSE shows ranges like "A2-D2" (BOT/TOP = open-ended); HORIZONTAL picks the lower/upper bound, SELECT moves it, Shift + turn SELECT inserts a range above/below, Shift + SAVE deletes one [guide p.187].
- Line input as oscillator: C3 plays the input at its own pitch; other notes pitch-shift it [guide p.195].
- Preset folders: SAVE + SYNTH/KIT, type a folder name, hold SAVE until CREATE FOLDER, SAVE [guide p.25]. Moving a preset to another card = its XML plus a sample sub-folder of the same name [guide p.26] (card writes: Alex's yes).

## Third pass: details from full transcript reads (official-era unless marked)
- Vibrato rides LFO1's rate; sync LFO1 to change vibrato speed in time [video: pd1KYLvXVuE]
- Priority (voice section) default medium; high keeps the sound when the CPU starts dropping voices [video: pd1KYLvXVuE]
- Single-cycle waveforms: files of 20 ms or less loaded into a synth go to the wavetable engine first, a looping sample oscillator only as fallback [guide p.73+; src: gui/ui/browser/sample_browser.cpp:1032-1048]; older video shows loading via Shift+TYPE -> SAMPLE, Shift+BROWSE [video: pd1KYLvXVuE]. As samples they only sustain with repeat mode LOOP [video: KQm-OxjSt5Y]
- Random hi-hat: noise osc level patched to RANDOM + short decay, sustain 0; LFO on decay for slow movement [video: pd1KYLvXVuE]
- Osc 2 level patched to ENV2 with long attack: osc 2 fades in after a sample on osc 1 ends [video: pd1KYLvXVuE]
- Arp octaves 1-8, gate = note length share, sync off -> free ARP RATE [video: pd1KYLvXVuE]
- FM: in FM mode the upper/lower gold knobs (cutoff/res strip, labelled FM) are FM MOD 1 / MOD 2 amounts; modulator TRANSPOSE sets its ratio. Ratios: +12 semis = 1:2, +19 semis +2 cents = 1:3; guide has a full ratio table (1:2..1:12) [video: BykNmbJ6nG8]
- FM 8 "algorithms" built by hand: C1 alone; M1->C1; M1+M2->C1; M2->M1->C1 (Shift+DESTINATION over FM MOD 2 -> MOD 1); same four with carrier 2 up. DESTINATION over FM MOD 1 says SOON. No filter in FM on official fw (c1.2 adds optional FM filters) [video: BykNmbJ6nG8]
- FM drums in kits: audition pad + SYNTH opens the row's synth; FM kick = transpose patched to ENV2; FM cymbal = feedback + carrier 2 up an octave + decay patched to RANDOM, mono polyphony so hits cut each other [video: BykNmbJ6nG8]
- Ring mod output = sum and difference of the two osc frequencies: both osc on the same note sound an octave up; osc 1 +12 gives a fifth-above tone plus the root. PW works as a waveshaper in ring mod. Use: risers/FX, then resample them into a kit row [video: -pujFVANOxY]
- Wavetable (adds to the second-pass notes): the lower CUSTOM 3 gold is LFO2 depth on position; with wavetables on both oscs, the lower gold becomes osc 2 position instead. Wavetables can go through ring mod [video: oSLIhBLWnJM]
- Wavefold (c1.0): Shift + the unlabelled pad between SATURATION and LPF FREQUENCY; works on sine/triangle, little on square; patch it to ENV2 for more [video: fk2l-3OTRi4]
- Grain c1.0 "feedback" picks grain type by range 0-10 / 11-20 / 21-30 (default) / 31-40 / 41-50; CPU heavy, one track only, resample [video: fk2l-3OTRi4] (c1.0 only: the 1.3 Grain is far cheaper, about six instances for the cost of one 1.2 instance [video: pmDlRK_uzLE]) (1.3 changed Grain, see pass 4)

## Pass 4: LFO 3/4, ENV 3/4, Warble LFO from the v1.3.0 source
- **LFO 3 is global** (one shared phase, like LFO1), **LFO 4 is per voice** (retriggers per note, like LFO2) [src: definitions_cxx.hpp:386-393 `LFO3_ID = 2 // global`, `LFO4_ID = 3 // local`]. In the patch-source list they are LFO_GLOBAL_2 and LFO_LOCAL_2 [src: definitions_cxx.hpp:298-314].
- Reach: press the LFO1 pad twice for LFO3, LFO2 twice for LFO4; ENV1 twice for ENV3, ENV2 twice for ENV4 (second-layer shortcuts) [PR #3760; video: AsiUoHD9Lzk (Russian) demos the double press]. Also Sound menu (ENV3/ENV4 were menu-only when added, PR #3279).
- Shapes for every LFO: sine, triangle (default), square, saw, S&H, random walk, **warble** [src: definitions_cxx.hpp:397-405; modulation/lfo.h:28]. Warble = second-order filtered sample-and-hold, a smooth random drift [PR #2712]. Its display range and scale were widened in PR #3430.
- Defaults on a new synth: LFO1 and LFO3 rate 30; LFO2 and LFO4 raw value 0, which is the midpoint (25 on the 0-50 display, same convention as arp gate) [src: processing/sound/sound.cpp:173-178]. ENV1 A0 D20 S50 R0; ENV2 A20 D20 S25 R20 [src: sound.cpp:165-172, 200-207]. ENV3/ENV4 have no explicit defaults in that block [inferred from the same lines].
- Patch-cable polarity (c1.3): each cable can be unipolar or bipolar; the Russian demo sets "bipolar" right from the horizontal menu buttons when patching LFO1 to wavetable position [video: AsiUoHD9Lzk].
- Upcoming, not in 1.3.0: envelope curve shapes (PR #5296, merged 2026-11-13 to main, not in any release tag).

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Sidechain as a filter duck: patch SIDECHAIN to LPF FREQUENCY (Shift + FREQUENCY, Shift + SIDECHAIN pad, negative depth) or to HPF frequency instead of master volume, so the kick opens/closes the filter rather than dropping level. The sidechain cable only moves while the trigger kit plays: stop the drums and it stops (use a silent kick row to keep it going). [video: -ObZ4nY6agc, official v2, "you can use it to turn the filter down on the synth"]
- Factory synth 000 is a usable template: osc1 saw level 50, osc2 square level 39 one octave down, 4 unison voices detune 10, LPF patched from ENV2 plus NOTE (key tracking: higher notes brighter) and VELOCITY (harder = brighter). [video: -ObZ4nY6agc, official v2; preset contents may differ on Alex's card]
- Analog saw / analog square sound almost the same as plain saw/square dry; the difference shows under resonance, distortion or decimation. [video: -ObZ4nY6agc, official v2]
- Wavetable pad trick: load the same wavetable on osc 1 and osc 2, patch LFO2 to osc 1 WAVE INDEX at +depth and to osc 2 WAVE INDEX at the opposite (negative) depth, transpose osc 2 down an octave: thick moving pad. [video: rGBRG9TUTWk, official 4.0, "map the opposite value"]
- Wavetable files the Deluge accepts: mono WAV or AIFF made of single-cycle frames; Serum wavetables and files with a `clm ` chunk are read with the right cycle size. Make them with WaveEdit (free). Keep them in a dedicated single-cycle folder. [video: 3M_LwDUKYt8, "samples designated for serum or those with a clm tag", official 4.0; checked v1.3.0 src: storage/audio/audio_file.cpp:258-272 "Serum wavetable chunk - clm "]
- Wavetables combine with osc sync (Shift + OSC SYNC pad, turn on) and ring mod (set both oscs to wavetable first, then switch mode). [video: 3M_LwDUKYt8]
- DX7 keyboard-view sidebar: lit pads = operators (carriers/modulators) in use; tap to switch one off, Shift + pad edits its level / coarse tune; Shift + 7th pad opens the full editor (algorithm, feedback...). [video: IiwvwLqUmq4, "if you press shift and the seventh pad", c1.2]
- DX7 patch change / editor: Shift + osc TYPE pad shows DX7; press SELECT for the SYSX bank browser (banks from the card's DX7 folder, e.g. ROM1A), or turn SELECT to EDIT for the full editor and ENGINE (Vintage / Modern). Save the result as a normal synth preset (SAVE + SYNTH). [video: IiwvwLqUmq4, "engine which gives you vintage or modern"]
- FM filter switch-on: Shift + LPF MODE pad and turn from OFF to e.g. 12 dB ladder; same for HPF. [video: IiwvwLqUmq4, c1.2]
- Horizontal menus are context-dependent: switching osc type to wavetable changes the pages (FILE, TRANSPOSE, INDEX appear) and the matching shortcut pad blinks. Patch from there: with the param page shown, Shift + source pad, then set polarity and depth with the page buttons. [video: AsiUoHD9Lzk, ru, c1.3 nightly]
- LPF lower gold press cycles filter types: Drive, SVF bandpass, SVF notch, then the ladder (12/24) filters; upper press picks LPF/HPF/EQ [video: P6d6wghIYNA] "Drive svf band pass ... svf Notch and then the ladder" (c1.0).
- Bass grit: lower-gold LPF type set to DRIVE adds saturation to a bass; Shift + SATURATION a touch is the subtler option [video: jAkylGafFqo] "switch it to drive" (official era).
- Wavefold is also in the Sound menu (SELECT > FX > Wavefold) and can be patched to LFO1 [video: P6d6wghIYNA] "assign it to lfo1" (c1.0).
- Decimation and bitcrush can't be patched to RANDOM or LFO (he tried: "nope"); still true on 1.3.0: both are UNPATCHED params [src: modulation/params/param.h:183-184] [video: sJAac73T3Pc] "i guess i'm not tying that to anything" (official 4.0).
- Generative synth recipe: square osc, PW -> RANDOM (~15), ENV1 release -> RANDOM (~12), LPF freq -> RANDOM (~20), delay amount -> LFO1 (~10), master pan -> RANDOM; record a few in-scale notes then ping-pong + uneven row lengths + per-note probability [video: sJAac73T3Pc] (official 4.0). Delay amount as a patch destination (LFO1) is the new bit.
- Line-in synth: osc 1 type INPUT STEREO with a C3 note held across the whole clip passes the line input untransposed through a synth track, so its sidechain ducking and FX apply to an external synth [video: GQkwBQYBOyc] "add a note C3 all the way across" (c1.1).
- Unison stereo spread on c1.0 was reached by pressing SELECT while in the unison number shortcut (c1.3 also has the second press on the pad, already in brain) [video: w7V77KJp5VE "if I hit the select knob another parameter option comes up"]
- Random walk LFO moves one step up or down from its last value each cycle ("drunken"), smoother than S&H which jumps to a random value and holds it [video: w7V77KJp5VE ~third quarter]
- LFO1 is free-running: it does not restart on a new note, it continues from where it was (contrast LFO2 per-note retrigger) [video: P1XtP77zClA "it continues where it left off"]
- Generative hi-hat recipe: synth track, osc1 level 0, noise up, ENV1 attack 0 / decay 1 / sustain 0 / release 0, patch DECAY to LFO1 (triangle, use LFO1 not LFO2 since LFO2 retriggers every note), LEARN LFO1 rate (sync) to a CUSTOM gold knob and ride it; HPF for a thinner hat; sidechain to a kick [video: P1XtP77zClA, official era]
- Single-cycle waveforms as sample oscillator only sustain if the sample's repeat mode is set to LOOP; AdventureKid's free AKWF pack (~4,700 files, ~180 MB) fits the card [video: KQm-OxjSt5Y] "you need to go into the settings and loop it" (official era).
- Unison works on sample oscillators too (e.g. a looped single-cycle) [video: KQm-OxjSt5Y] "it also works on samples" (official era).
- Remove a patch cable: select the destination's source cable and turn its depth to 0; the source pad stops blinking [video: KQm-OxjSt5Y] "turn the modulation depth to zero exit and it will stop blinking" (official era).
- In the Sound menu a dot after a param's name marks it as modulated by a cable (scroll the menu to find modulated params in factory patches) [video: KQm-OxjSt5Y] "you can see that this little dot here" (official era).
- DX7 patches run through the normal Deluge voice: filters, ENV2 on cutoff, LFOs and wavefold can be added to a DX7 sound [video: pmDlRK_uzLE] "you can add in a filter which I don't think ... on the DX7 itself" (nightly Feb 2025).
- LFO3 (global) can modulate LFO1 rate, LFO4 can modulate an ENV4 cable depth, etc.: LFO3/4 reach every destination LFO1/2 can [video: pmDlRK_uzLE] "these LFO 3 and 4 can modulate anything that LFO 1 and 2 can".
- DX7 patch banks: put .syx files in a `DX7/` folder at the card root (subfolders allowed); then CUSTOM 1 + SYNTH > Load SYX, and you can audition patches in that list before loading one. Checked: fw-v1.3.0 docs features/dx_synth.mdx:41, 62 confirm the folder. [video: T0hJ3IyWAuE] "create a DX7 folder on the root directory" (c1.2 beta, he calls it "1.3 Chopin")
- DX7 sounds still use the normal gold knobs, filters, delay and reverb like any other synth engine. [video: T0hJ3IyWAuE] "all the gold knob things still work" (c1.2)
- Monitoring the line-in oscillator: you only hear the input while a note is held, so put one note across the whole clip (drone) to keep hearing it, and set it at C3 for the input's own pitch. [video: 7HK8_cKsAOY, RGRlln8OW1s] "you can only hear the input when you're actually recording" (official era) / "make sure you're in C3"
- Two oscillators an octave apart: analog saw + saw (osc 2 down 12) with a little PW, noise, LFO1 on cutoff synced to 1 bar for a slow open/close each bar. [video: y9dxRvYyF48] around the piano patch (official era)

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- Power-on state: clip view, blank song, one synth clip with preset 000 Rich Saw Bass; audition pads play chromatically (SCALE off) or C major [guide p.16]. 1.3.0: Startup Song defaults to BLANK and new-clip type defaults to SYNTH [src: src/deluge/storage/flash_storage.cpp:370, 389].
- Saving: SAVE + SYNTH/KIT proposes the next free sub-slot (171 exists -> 171A, 171B) so nothing is overwritten; turn SELECT to pick an existing slot to overwrite; SAVE confirms, BACK cancels. Files: SYNTHS/SYNT171A.XML, KITS/KIT000A.XML. Editing a loaded preset bumps its number to the next sub-slot on save (52 -> 52A) [guide p.24, p.29]. 1.3.0 still uses the SYNT/KIT prefixes [src: src/deluge/gui/ui/save/save_instrument_preset_ui.cpp:100-103].
- LOAD + SYNTH/KIT opens the browser with the text keyboard; audition pads preview before pressing LOAD [guide p.23]. Typing a name gets predictive completion from existing file names [guide p.30].
- Imported presets keep pointing at their original sample folder; saving a song or preset does not move the samples, so never rename that folder [guide p.26].
- Factory library v2.1: 171 synth presets (000-170) and 43 kits (000-042); folder layout KITS, SYNTHS, SONGS, SAMPLES (ARTISTS, DRUMS, RECORD, RESAMPLE, CLIPS; CLIPS/TEMP is system-managed) [guide p.12-15].
- Custom 1/2/3 defaults: synth presets usually map CUSTOM 1 to portamento (pitch for sample sounds); kits map CUSTOM 2/3 to decimation/bitcrush; with a wavetable osc 1, CUSTOM 2 = wave position and CUSTOM 3 = LFO2 depth on wave position (osc 2 wavetable: CUSTOM 3 = its wave position) [guide p.28].
- Analog delay (lower DELAY press) is CPU-heavy and may lower the voice count [guide p.28].
- Wavetable files: mono WAV or AIFF, cycle size a power of two from 8 up (2048 most common); Serum-style files carry a `clm` chunk with the cycle size; any WAV loads as a wavetable but only `clm`-tagged files behave as designed [guide p.79]. 1.3.0 same: reads the Serum "clm " chunk for cycle size [src: storage/audio/audio_file.cpp:258-272].
- Loading a wavetable: Shift + BROWSE on SAMPLE 1 (osc 1) shows NOTE RANGE: BOTTOM-TOP; press SELECT to open the browser, pick the file; a wavetable-formatted file sets osc TYPE to WAVETABLE automatically [guide p.89].
- Wavetables can be assigned to note ranges, but one oscillator cannot mix wavetables with samples/waveforms across ranges [guide p.89].
- Stereo files are not compatible with the wavetable engine and load as a plain sample; wavetable position is not available for single cycles [guide p.104].
- Single-cycle auto-detect: any file of 20 ms or less loaded into a synth oscillator becomes a single-cycle wave, transposed so it plays as note C and set to loop [guide p.104]. 1.3.0 same (not in kits): `if (!soundEditor.editingKit() && (... mSec <= 20))`, prefers the wavetable engine, else LOOP sample [src: gui/ui/browser/sample_browser.cpp:1032-1048].
- Force a load mode: in the synth sample browser, hold SELECT on the file for the context menu [guide p.105: SINGLE, MULTISAMPLE, BASIC (no pitch analysis/single-cycle)]. 1.3.0: four options Multisamples / Basic / Single-cycle / Wavetable; Basic is unavailable in ring mod [src: gui/context_menu/sample_browser/synth.cpp:40-43, 61-62].
- Shortcut errors: "FEATURE NOT (YET?) IMPLEMENTED" = pad reserved/not in this firmware; "CANT" = param not available in the current mode (e.g. FM params in subtractive) [guide p.93].
- Digit-level editing: for decimal params (e.g. TRANSPOSE 2.80) the underscored digit is edited with SELECT; turn HORIZONTAL (SCROLL ◄►) moves which digit is in focus [guide p.94].
- Exit a sound-editor sub-menu by BACK or by tapping any grid pad once [guide p.99, 101, 103].
- Voice budget: about 64 voices for basic synth sounds; under CPU load the Deluge drops notes in release first, then by PRIORITY (low first) [guide p.99-100].
- Unison: NUMBER max 8 voices; DETUNE 0-50 [guide p.100-101]. 1.3.0 same: `kMaxNumVoicesUnison = 8` [src: ../definitions_cxx.hpp:272], clamped at [src: processing/sound/sound.cpp:621].
- Arp gate scale: 0-50, 50 fills the step, 25 = half [guide p.102]. Arp is off by default on new synths and most factory presets [guide p.102].
- Bend ranges per synth/CV clip: NORMAL (pitch wheel) and POLY/FINGER/MPE (default 48 semitones) [guide p.86].
- PAN range 32L-0-32R [guide p.86].
- Sidechain VOLUME DUCKING is itself patchable as a modulation target/source; sidechain SYNC options 2 bar..128th or OFF [guide p.86].
- Shift + SYNTH in clip view makes a new blank square-wave synth saved at the end of the preset list (last preset 170 -> new 171) [guide p.87]. Audition + SYNTH on a kit row makes that row a blank square synth [guide p.87, 115]; good for long pads in a kit [guide p.115].
- Synth mode: SELECT > SYNTH MODE > Subtractive / Ringmod / FM; wavetable is not a mode, it is osc TYPE = WAVETABLE inside subtractive [guide p.88].
- Save a synth preset: SAVE + SYNTH, then SAVE again to confirm [guide p.93].
- Sample browser default folders: ARTISTS, DRUMS, RECORD, RESAMPLE; turning SELECT auditions the sample and draws it across the grid [guide p.97].
- Global params (delay amount/rate, mod FX depth/rate, arp rate, reverb amount, LFO1 rate) take only global sources: sidechain and LFO1. Every other source (ENV1/2, LFO2, velocity, note, random, aftertouch, X, Y) is per voice and works only on per-voice params (osc/noise level, pitch, FM, PW, filters, env stages, pan, wavetable pos, LFO2 rate) [guide p.122]. 1.3.0: same rule, and LFO3 joins the global group (sources below ENVELOPE_0 are global) [src: processing/sound/sound.cpp:1346-1348; definitions_cxx.hpp:298-324].
- Envelopes cannot be patched to per-voice volume (ENV1 is hard-wired to it), and sidechain cannot go to per-voice volume, only to the sound's overall volume [guide p.122 "Hard Connect"]. 1.3.0 same, ENV1-4 all blocked [src: processing/sound/sound.cpp:1355-1363].
- NOTE (key tracking) is not allowed as a source on kit rows [src: processing/sound/sound.cpp:1342-1344] (guide silent).
- Patching state on the grid: when the selected param already has cables, its source pads flash slowly and the param pad flashes fast; while a source flashes, Shift + that source pad opens the cable DEPTH [guide p.118-119].
- Menu route to patch: SELECT into the sound menu, open the param (e.g. LPF > Frequency), press SELECT again on the value to get the source list, pick a source, turn SELECT for depth; depth 0 deletes the cable; BACK confirms [guide p.120-121].
- Cable-on-cable: sources that modulate another cable's depth flash pale blue [guide p.123].
- Envelope to a non-volume target is bipolar: sustain 25 (ENV2 default) = no offset from the knob setting, below 25 pulls the param down [guide p.125]. 1.3.0: each cable is unipolar or bipolar; new cables use Settings > Defaults > Patch cable polarity (factory BIPOLAR), except aftertouch always starts unipolar and X/Y/sidechain bipolar; press-turn SELECT in the cable menu (or MIDI/CV buttons on OLED) flips it [src: modulation/patch/patch_cable.cpp:62-72; storage/flash_storage.cpp:284; gui/ui/menus.cpp:1405,1452; doc: changelogs/CHANGELOG.mdx:121-125].
- Sidechain menu SYNC options: OFF, 2 bar, 1 bar, 2nd, 4th, 8th, 16th, 32nd, 64th, 128th [guide p.129].
- One global sidechain bus; factory-kit kicks already send to it, and new samples named or detected as kicks are set to send automatically; each receiving sound sets its own duck amount/attack/release/shape [guide p.128].
- Gold custom defaults convention: CUSTOM 1 = pitch on sample sounds, portamento on synths; CUSTOM 2 = decimation; CUSTOM 3 = bitcrush (kits and sample sounds). CUSTOM 2 sits on the upper knob, CUSTOM 1 and 3 on the lower [guide p.131-132].
- FM ratio table in semitones+cents: 1:2=12, 1:3=19.02, 1:4=24, 1:5=27.86, 1:6=31.02, 1:7=33.69, 1:8=36, 1:9=38.04, 1:10=39.86, 1:11=41.51, 1:12=43.02 [guide p.316].
- A preset can only be in one active clip at a time; CLONE it for a second instance; clone before tweaking presets used by other songs [guide p.305].
