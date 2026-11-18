# Driving the Grandmother from the Deluge

Alex's question (2026-11-18): CV 1 from the Deluge is patched into Osc 1 PITCH IN, and there is no obvious gate input. Here is the answer.

## The short answer
- **Yes, there is a gate input: the TRIGGER IN jack in the ENVELOPE section** (front panel, top of the envelope column). "Any control signal > 2.3 Volts will act as a Trigger to start the Envelope cycle." Input range 0 V to 8 V. With nothing patched, the keyboard, arp and sequencer gate is normalled to it; patching a cable here replaces that normal [manual p.22]. It is labelled "trigger", but it behaves as a gate: the envelope holds at sustain while the voltage stays high and releases when it drops (the manual calls it a "CV / GATE INPUT" [manual p.22]; the hold-while-high behaviour is how an ADSR works, `[inferred]`, `[device-check]`).
- The Grandmother has **one envelope**, so there is only one trigger jack. It drives the VCA (VCA MODE = ENV) and the filter through ENVELOPE AMT [manual p.20, p.23].
- **There is no "KB IN" or pitch CV input for the keyboard on the Grandmother.** All 41 jacks are listed in [patch-bay.md](patch-bay.md); the only 1 V/oct inputs are Osc 1 PITCH IN, Osc 2 PITCH IN and the LFO RATE IN [manual p.14, p.15, p.26]. (A "KB IN" style jack is a Mother-32 / Matriarch habit, `[inferred]`.)

## The Deluge patch that works (CV route)
1. **Deluge CV 1 out → MULT** (Utilities). **MULT → Osc 1 PITCH IN and MULT → Osc 2 PITCH IN.** Each PITCH IN only moves its own oscillator [manual p.14, p.15]; loopop plays the oscillators separately from a KeyStep for the same reason [video: ciVigeCZiXA]. Splitting one CV through the mult is what it is for ("sharing and distributing control signals"); the "only audio may be merged" warning is about joining two outputs, not splitting one [manual p.27].
2. **Deluge Gate 1 out → ENVELOPE TRIGGER IN.** Gate 1 follows CV 1 automatically: a CV clip on CV 1 fires gate 1 [deluge guide p.270-271].
3. **Deluge gate type V-trig** (Shift + SELECT > Gate > Gate output 1 > Type). V-trig = positive voltage while the note is on [deluge guide p.268]; it is the default after a settings reset [src: storage/flash_storage.cpp:296-298]. The Deluge guidebook says "S-trig is used by ... Moog" [deluge guide p.268]: that is vintage Moog. The Grandmother wants a positive voltage above 2.3 V [manual p.22], so S-trig would be inverted (note-off = high = envelope on). Do not pick S-trig.
4. **Deluge gate voltage switch on 5 V**, not 12 V. The switch is on the top surface near the rear of the Deluge [deluge guide p.268]. Grandmother TRIGGER IN is specified 0 V to 8 V [manual p.22]; 12 V is outside spec. Whether 12 V would harm it is not documented: `[inferred]` treat it as unsafe. 5 V is well above the 2.3 V threshold.
5. **Grandmother VCA MODE = ENV** so the external gate shapes volume [manual p.23]. (KB RLS should also follow the gate, but the manual only describes it with keys: `[device-check]`.) DRONE ignores the gate for volume.
6. **Deluge CV 1 at 1.00 V/oct** (Shift + SELECT > CV > CV output 1). Default is 1.00 V/oct after reset [src: storage/flash_storage.cpp:290-294; deluge guide p.267]. The Grandmother oscillators are 1 V/oct [manual p.14].

### Voltage range: what the Deluge sends vs what the Grandmother takes
| | Deluge | Grandmother |
|---|---|---|
| Pitch CV | 0 V to 10 V [deluge guide p.267]; 0 V = Deluge note code 24, 1 V per 12 semitones at 1.00 V/oct, clamped at 0 V [src: processing/engines/cv_engine.cpp:286-304] | PITCH IN -5 V to +5 V, 1 V/oct [manual p.14, p.15] |
| Gate | V-trig 5 V or 12 V (top switch); S-trig option [deluge guide p.268] | TRIGGER IN 0 V to 8 V, fires above 2.3 V [manual p.22] |
| Clock | Gate 4 can be trigger clock, gate 3 "run" [deluge guide p.268, p.271] | CLOCK IN 0 V to 5 V, rising edge above 3 V; ON/OFF IN above 2.5 V = on; RESET IN above 3 V [manual p.37] |

- So Deluge notes 24 to 84 (0 V to 5 V) are inside the Grandmother's specified pitch range; above that the Deluge goes past +5 V. What the input does above +5 V is not documented (`[inferred]`: expect it to stop tracking or go out of tune, not damage). If a clip sits high, lower it with **CV output 1 > Transpose** (semitones and cents [src: gui/menu_item/cv/transpose.h; deluge guide p.271]) or drop the Grandmother OCTAVE switches.
- Deluge note 24 is shown on the Deluge as C0 if the Deluge names note 60 as C3 (`[inferred]`, check on the screen).

### Gotchas with the CV route
- **PITCH IN is added to the keyboard pitch.** "The control signal received here is summed with the internal Pitch CV" [manual p.14]. The last key pressed on the Grandmother (and its octave transpose) is the base the Deluge transposes from; loopop: what the external sequencer plays "is really a transposed version of what's going on on grandmother keyboard" [video: ciVigeCZiXA]. If the Deluge part comes out in the wrong key, play the lowest C on the Grandmother once and leave it, or reset the octave buttons (`[inferred]` that power-on starts from a fixed key; `[device-check]`).
- **Tuning.** External CV tracking depends on the oscillators being calibrated and warm (10-15 min warm up [manual p.8]). Use the rear FINE TUNE for both oscillators [manual p.36] and the Osc 2 FREQUENCY knob at centre for unison [manual p.14]. 1 V/oct accuracy across octaves is not specified in the manual (`[inferred]` check octaves by ear and trim Deluge cents if needed).
- **Patching TRIGGER IN disconnects the Grandmother's own keys from the envelope** [manual p.22]. Pull the cable to play it by hand again.
- **Glide still works** on CV (the GLIDE circuit is on the internal pitch CV), not confirmed in the manual: `[device-check]`.
- Velocity: the Deluge has no velocity CV on a CV clip unless CV 2 is set to velocity (c1.3 CV2 source Off / Y / aftertouch / velocity [deluge-brain midi-cv-and-remote.md, cl c1.3]). Patch CV 2 to the Grandmother's CUTOFF IN or VCA AMT IN for velocity feel (`[inferred]` patch idea).

## The best setup: MIDI for everything, CV as an extra
**Recommended: one DIN cable, Deluge MIDI OUT → Grandmother MIDI IN, a Deluge MIDI clip on channel 1.** This is already proven on Alex's rig: a new MIDI clip defaults to channel 1, the Grandmother answers it, audio on QU-16 channel 16 [device: 2026-11-18, deluge-brain/device-checks.md]. Why it is best:
- Gate and pitch both come in over MIDI, both oscillators follow, no tuning drift between Deluge and keyboard, and the envelope stays normalled so the Grandmother keys still work [manual p.22, p.39 (MIDI channel 1 default)].
- Glide, legato glide, note priority, multi trig, pitch bend range all apply [manual p.40-42; editor: parameters.js].
- Deluge MIDI clock can drive the Grandmother arp/sequencer: Global 0.2 MIDI Clock Input, default follows clock and start/stop [manual p.39].
- Deluge can send CCs to the Grandmother's digital parameters (Osc octaves, sync, glide, arp mode, clock division...) [manual p.44-45]; see [midi-and-global-settings.md](midi-and-global-settings.md). Filter, envelope, mixer and reverb knobs are analog and have no CC (none listed [manual p.44]).

**Use the CV route on top of MIDI** for things MIDI cannot reach: Deluge CV 2 (or a gate) into CUTOFF IN, ENV AMT IN, VCA AMT IN, PWM IN, LFO SYNC IN [manual p.14, p.20, p.24, p.26]. Example: Deluge Gate 2 → LFO SYNC IN resets the LFO on Deluge beats (SYNC IN rising above 3 V [manual p.26]; LFO-as-envelope trick [video: g4X5Vx-__3M]).

**Pitch by CV, gate by MIDI** also works (`[inferred]`): a MIDI note opens the envelope and sets a base pitch, CV 1 into both PITCH INs adds an offset. It is confusing because both add together; only worth it for detune or pitch modulation.

## Clock and transport by cable (optional)
- Deluge gate 4 as trigger clock → Grandmother CLOCK IN; set Grandmother External Clock Input PPQN to match (Global 0.7, default 2 PPQN in the manual [manual p.41]; the third-party editor shows 4 PPQN as the default [editor: parameters.js], so `[device-check]`). Keep the Deluge gate switch on 5 V: the Grandmother CLOCK IN is 0 V to 5 V [manual p.37], and the Deluge guide warns many clock inputs want 5 V max [deluge guide p.268].
- Deluge gate 3 as "run" → Grandmother ON/OFF IN (above 2.5 V = arp/seq on) [manual p.37; deluge guide p.268].
- Or skip cables: MIDI clock and start/stop over the same DIN cable [manual p.39].

## Checklist before playing
1. Deluge gate switch 5 V. 2. Gate 1 type V-trig. 3. CV 1 at 1.00 V/oct, transpose 0. 4. Cables: CV 1 → MULT → both PITCH INs; Gate 1 → TRIGGER IN. 5. Grandmother VCA MODE ENV, warmed up. 6. Play one low key on the Grandmother to set its base pitch, then run the Deluge CV clip.
