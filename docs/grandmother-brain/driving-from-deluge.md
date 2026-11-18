# Driving the Grandmother from the Deluge

Alex's question (2026-11-18): CV 1 from the Deluge is patched into Osc 1 PITCH IN, and there is no obvious gate input. Here is the answer.

## The short answer
- **Yes, there is a gate input: the TRIGGER IN jack in the ENVELOPE section** (front panel, envelope column). With nothing patched, the keyboard, arp and sequencer gate is normalled to it; a cable here replaces that normal, so the Grandmother keys stop starting the envelope [std p.41; dark p.22].
- **Threshold: the two Moog manuals disagree.** The standard manual (May 2018, and its July 2019 "Version 2") says "Any signal > 1.2 Volts will be read as a trigger" [std p.20] and "> +1.2 Volts" in the patch index [std p.41]. The Dark manual (Aug 2020) says "> +2.3 Volts" [dark p.22]. Both give the input range as 0 V to +8 V; the standard index adds 100K ohms, DC coupled [std p.41]. Whichever is right for Alex's unit, a Deluge 5 V gate clears both. Which one applies is `[device-check]`.
- **Gate or trigger?** The standard manual calls it "A gate or trigger signal" that makes the envelope "re-trigger and advance through the ADSR stages" [std p.20]; the Dark manual calls the jack a "CV / GATE INPUT" [dark p.22]. Sustain holds "for as long as a key is held" [std p.19]. That a held external gate keeps the envelope at sustain and releases when the gate drops is not written for the jack itself: `[inferred]` from how an ADSR works, `[device-check]`. Several creators fire it from an LFO square, which only proves it starts on a rising edge [video: k77NItmUD5U; video: Tpak0VElIAw; video: lCxJ4cLqvGs].
- The Grandmother has **one envelope**, so there is one trigger jack. It drives the VCA (VCA MODE = ENV) and the filter through ENVELOPE AMT [std p.17-19, p.21].
- **There is no keyboard pitch input ("KB IN").** The only 1 V/oct inputs are Osc 1 PITCH IN, Osc 2 PITCH IN and the LFO RATE IN [std p.12-13, p.24; dark p.14-15, p.26]. All 41 jacks are in [patch-bay.md](patch-bay.md).

## The Deluge patch that works (CV route)
1. **Deluge CV 1 out → MULT → Osc 1 PITCH IN and Osc 2 PITCH IN.** Each PITCH IN only moves its own oscillator [std p.12-13]; loopop, driving one PITCH IN from a KeyStep, notes that with more CV sources "you can play each of the oscillators completely separately" [video: ciVigeCZiXA]. The mult is for "sharing and distributing control signals" [std p.25]; its "only audio may be merged" warning is about joining two outputs, not splitting one [std p.25, p.40].
2. **Deluge Gate 1 out → ENVELOPE TRIGGER IN.** Gate 1 follows CV 1: a CV clip on CV 1 fires gate 1 [deluge guide p.270-271].
3. **Deluge gate type V-trig** (Shift + SELECT > Gate > Gate output 1 > Type). V-trig = positive voltage while the note is on [deluge guide p.268]; it is the default after a settings reset [src: storage/flash_storage.cpp:296-298]. The Deluge guidebook says "S-trig is used by ... Moog" [deluge guide p.268]: that is vintage Moog. The Grandmother wants a positive voltage above its threshold [std p.20; dark p.22], so S-trig would be inverted (note-off = high = envelope on). Do not pick S-trig.
4. **Deluge gate voltage switch on 5 V**, not 12 V. The switch is on the top surface near the rear of the Deluge [deluge guide p.268]. TRIGGER IN is specified 0 V to +8 V in both manuals [std p.41; dark p.22]; 12 V is outside spec. Whether 12 V harms it is not documented: `[inferred]` treat it as unsafe. Solarj scales the Beatstep Pro's velocity CV down (Arturia MIDI Control Center velocity scaling 10 to 4; he uses an attenuator cable for the gate) before patching it into SYNC IN, saying the 12 V supply means it would probably cope but "on the long run it might lead to wear and tear" [video: Jr8PLQLkgQk].
5. **Grandmother VCA MODE = ENV** so the external gate shapes volume [std p.21]. KB RLS should also follow the gate (the manual describes it only with keys: `[device-check]`). DRONE ignores the gate for volume.
6. **Deluge CV 1 at 1.00 V/oct** (Shift + SELECT > CV > CV output 1). Default after reset [src: storage/flash_storage.cpp:290-294; deluge guide p.267]. The Grandmother oscillators are 1 V/oct [dark p.14-15].

### Voltage range: what the Deluge sends vs what the Grandmother takes
| | Deluge | Grandmother |
|---|---|---|
| Pitch CV | 0 V to 10 V [deluge guide p.267]; 0 V = Deluge note code 24, 1 V per 12 semitones at 1.00 V/oct, clamped at 0 V [src: processing/engines/cv_engine.cpp:283-304] | PITCH IN -5 V to +5 V, 1 V/oct, 90K ohms [std p.39-40; dark p.14-15] |
| Gate | V-trig 5 V or 12 V (top switch); S-trig option [deluge guide p.268] | TRIGGER IN 0 V to +8 V; fires above 1.2 V [std p.20, p.41] or 2.3 V [dark p.22] |
| Clock | Gate 4 can be trigger clock, gate 3 "run" [deluge guide p.268, p.271] | CLOCK IN rising edge; range "-5 to +5 Volts" [std p.42] or "0V to +5V", sync pulse above 3 V [dark p.37]. ON/OFF IN above 2.5 V = on [std p.35, p.42; dark p.37]. RESET IN above 2.5 V [std p.35, p.42] or 3 V [dark p.37] |

- Deluge notes 24 to 84 (0 V to 5 V) sit inside the Grandmother's specified pitch range; above that the Deluge goes past +5 V. What PITCH IN does above +5 V is not documented (`[inferred]`: expect it to stop tracking or go out of tune, not damage). If a clip sits high, lower it with **CV output 1 > Transpose** [src: gui/menu_item/cv/transpose.h; deluge guide p.271] or drop the Grandmother OCTAVE switches.
- Deluge note 24 is three octaves below note 60 (middle C); which octave name the Deluge screen gives it depends on its naming convention (deluge-brain notes a c1.2 video showing 48 as C3), so read it off the screen rather than assuming (`[inferred]`).

### Gotchas with the CV route
- **PITCH IN is added to the keyboard pitch.** "This input voltage is added to the voltage from the note played on the keyboard" [std p.12-13]; "summed with the internal Pitch CV" [std p.39-40; dark p.14]. The last key pressed on the Grandmother (and its octave transpose) is the base the Deluge transposes from; loopop: the external part "is really a transposed version" of the Grandmother keyboard [video: ciVigeCZiXA]. If the part comes out in the wrong key, play the lowest C once and leave it, or reset octave transpose (press all three left-hand buttons [video: zWQORiL1Isw]). What base pitch the unit starts with at power-on: `[device-check]`.
- **Tuning.** Warm up 10-15 minutes, up to 25 after a cold car [std p.6]. Ian Waugh measured his unit 6-16 cents sharp across octaves before an oscillator calibration and within 1-2 cents after [video: qPdtNzmypg8]. Calibration steps and warnings are in [midi-and-global-settings.md](midi-and-global-settings.md#calibration). Rear FINE TUNE tunes both oscillators [std p.34]; Osc 2 FREQUENCY at centre for unison [std p.12], though where intervals fall on the FREQUENCY knob varies per unit [video: ZtgceU2DG0g].
- **Patching TRIGGER IN disconnects the Grandmother's own keys from the envelope** [std p.41; dark p.22]. Pull the cable to play by hand. One user (2019, firmware 1.0.2 era) reports the opposite in practice: an external gate in TRIGGER IN did not retrigger the envelope while keys were held legato, as if "the Keyboard has priority" [forum: moog 20415#1]. Unanswered by Moog (the support reply in that thread is about legato glide). Whether a held key or MIDI note still holds the envelope open with a cable in TRIGGER IN: `[device-check]`. Keep the Grandmother keys and its MIDI input idle when gating by cable.
- **Base pitch:** a forum user hit exactly this with a KeyStep Pro (sequence landed a few semitones low); the fix is "hit a C on the GM keyboard before sending the sequence" [forum: moog 21464#2, #4].
- **PITCH IN accuracy:** users report PITCH IN tracking off by 10-15 cents per octave with no user calibration for it [forum: moog 23202#1; forum: moog 23204#1]. The oscillator calibration covers keyboard/MIDI pitch, not the jacks (`[inferred]` from those threads). Another reason MIDI is the better route.
- **Glide on CV:** the GLIDE circuit acts on the internal pitch CV; whether it touches an external PITCH IN voltage is not documented: `[inferred]` no, `[device-check]`.
- **Velocity:** a Deluge CV clip has no velocity unless CV 2 is set to velocity (c1.3 CV2 source options [deluge-brain midi-cv-and-remote.md]). Patch CV 2 into CUTOFF IN or VCA AMT IN (`[inferred]` patch). Note the VCA AMT IN wording conflict in [envelope-and-vca.md](envelope-and-vca.md).

## The best setup: MIDI for everything, CV as an extra
**Recommended: one DIN cable, Deluge MIDI OUT → Grandmother MIDI IN, a Deluge MIDI clip on channel 1.** Already proven on Alex's rig: a new MIDI clip defaults to channel 1, the Grandmother answers, audio on QU-16 channel 16 [device: 2026-11-18, deluge-brain/device-checks.md]. Why it is best:
- Gate and pitch both arrive over MIDI, both oscillators follow, no tuning drift between Deluge and keyboard, and the envelope stays normalled so the keys still work [std p.37 (channel 1 default), p.41].
- Glide, legato glide, note priority, multi trig (firmware 1.1.0+), pitch bend range all apply [rn110 p.2, p.6-7; std p.38].
- Deluge MIDI clock drives the arp/sequencer: Global 0.2 MIDI Clock Input, default follow clock + start/stop [std p.37; rn110 p.11 param 30]. Press PLAY + HOLD on the Grandmother so it waits for the clock without a key held [video: LXiyp6mFY4A] (same trick with an analog clock [video: Dnal_BjpwU0]).
- Deluge can send CCs for the digital parameters (octaves, sync, glide, arp mode, clock division, swing, gate length, multi trig) [std p.43; rn110 p.2]; see [midi-and-global-settings.md](midi-and-global-settings.md). Filter, envelope, mixer and reverb knobs are analog with no CC [std p.43].

**Use the CV route on top of MIDI** for what MIDI cannot reach: Deluge CV 2 (or a gate) into CUTOFF IN, ENV AMT IN, VCA AMT IN, PWM IN, LFO SYNC IN [std p.12, p.18, p.22, p.24]. Example: Deluge Gate 2 → LFO SYNC IN resets the LFO on Deluge beats; SYNC IN takes the rising edge [std p.39] (above 3 V per [dark p.26]), and the LFO rate is never locked, only its phase restarted [video: 7GM15i7BwbI; video: g4X5Vx-__3M].

**Pitch by CV, gate by MIDI** also works (`[inferred]`): a MIDI note opens the envelope and sets a base pitch, CV 1 into both PITCH INs adds an offset. Both add together, so it is only worth it for detune or pitch modulation.

## Clock and transport by cable (optional)
- Deluge gate 4 as trigger clock → Grandmother CLOCK IN; set External Clock Input PPQN (Global 0.7) to match. The default is **4 PPQN from firmware 1.1.0** and 2 PPQN before that [rn110 p.2, p.5; std p.38]; the Dark manual still prints 2 because it predates 1.1.0 [dark p.41]. Keep the Deluge gate switch on 5 V: CLOCK IN is specified to +5 V [std p.42; dark p.37], and the Deluge guide warns many clock inputs want 5 V max [deluge guide p.268].
- From 1.1.0, an external analog clock overrides MIDI sync [rn110 p.2].
- Deluge gate 3 as "run" → ON/OFF IN (above 2.5 V = on) [std p.35; deluge guide p.268].
- Or skip cables: MIDI clock and start/stop over the same DIN cable [std p.37].

## Checklist before playing
1. Deluge gate switch 5 V. 2. Gate 1 type V-trig. 3. CV 1 at 1.00 V/oct, transpose 0. 4. Cables: CV 1 → MULT → both PITCH INs; Gate 1 → TRIGGER IN. 5. Grandmother VCA MODE ENV, warmed up. 6. Play one low key on the Grandmother to set its base pitch, then run the Deluge CV clip.

## Pass notes
- Second pass (2026-11-18): standard manual read in full and diffed against Dark. TRIGGER IN threshold corrected from "2.3 V" to "1.2 V (standard) or 2.3 V (Dark)"; RESET IN and CLOCK IN ranges likewise split. PPQN default "conflict" resolved by the v1.1.0 release notes (2 → 4).
- Third pass: 103 speaking transcripts read; added PLAY + HOLD to wait for clock, SYNC IN phase-only, 12 V gate attenuation, tuning measurements. No video states a trigger voltage.
- Pass 6 (Fable check): every manual, release-note, Deluge guidebook and firmware-source citation in this file re-read on the cited page from independently re-fetched copies. Reworded the loopop and Solarj citations to match their transcripts, widened the cv_engine.cpp line range to include the 0 V clamp, and dropped the "C0" octave name.
