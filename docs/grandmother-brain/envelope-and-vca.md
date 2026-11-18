# Envelope, VCA modes and gating (incl. Drone)

## The envelope (one ADSR) [std p.18-20; dark p.20-22]
- One analog ADSR: ATTACK, DECAY and RELEASE knobs (time), SUSTAIN slider (level). It feeds the VCA (in ENV mode) and the filter through the bipolar ENVELOPE AMT knob [std p.17-19]. ENVELOPE AMT has a centre detent at zero [video: 3IaRjqIZeSY; forum: ek 56068#430].
- Circuit lineage given by Sonicstate: 911 envelope, 902 VCA, 904 filter, CP3 mixer [video: LYsA52H-qgQ]; Moog does not say this in the manuals.
- Times are not given in either manual. At minimum settings it is "clicky", very snappy [video: DlWIsSBE6Zo]. Decay jumps a lot at low settings; Moog support (relayed by a user) says that is intended, the pots are logarithmic [forum: moog 21050#1, #4].
- What starts it: the gate from the keyboard, arpeggiator, sequencer (and MIDI notes, `[inferred]` from the shared internal gate) is normalled into **TRIGGER IN**. Threshold: above 1.2 V [std p.20, p.41] or above 2.3 V [dark p.22]; range 0 to +8 V; a cable replaces the internal gate [std p.41; dark p.22]. See the TRIGGER IN gotcha in [driving-from-deluge.md](driving-from-deluge.md).
- Outputs: + ENV OUT and - ENV OUT, 10 V p-p DC coupled [std p.41] or 0 to +8 V / -8 to 0 V [dark p.22]. Usable as a standalone ADSR [video: wonnyutbxyQ; video: Dnal_BjpwU0].
- An LFO square into TRIGGER IN retriggers the envelope at the LFO rate [video: k77NItmUD5U; video: lCxJ4cLqvGs].

## Multi Trig (firmware 1.1.0+)
- Off (default): legato notes do not retrigger; the envelope only restarts after all keys are released. On: retriggers on every new key [rn110 p.7]. Global 1.8 = F#2 + A#1, then F0 off / G0 on; also CC 95 [rn110 p.2, p.7]. Moog's video shows the same combo [video: KJSW6TGqP2w].
- Moog's own video says Multi Trig "was added in firmware version 1.1.3" [video: KJSW6TGqP2w]; the official notes put it in 1.1.0 [rn110 p.2], and in the first week after 1.1.0 one user said it "still does not work" while others said it worked [forum: moog 21097#2; forum: moog 21099#2-3]. Treat 1.1.3 as the version where it is dependable (`[inferred]`).
- **Multi Trig Reset Speed** (1.1.3): global 1.9 = F#2 + C#2, F0 slow (gate held low 20 ms, audible re-attack with high sustain) / G0 fast (4 ms, default; better for plucks with zero sustain) [gs113 p.5]; SysEx param 47, 4-50 ms [gs113 p.10]. This fits the early reports that multi trig "just follows the first cycle" [forum: moog 21099#1]: on the fast setting the envelope does not fall far enough to re-attack with sustain high, and a user advises testing with attack 0, short decay, sustain 0 [gs113 p.5; forum: moog 21099#3].
- Whether Multi Trig applies to an external gate in TRIGGER IN (it is described for keys [rn110 p.7]): `[device-check]`.

## VCA MODE switch [std p.21]
| Mode | What controls volume |
|---|---|
| **ENV** | The envelope. Normal playing. |
| **KB RLS** (keyboard release) | Note starts instantly at full sustain level and stays while held; on release the VCA follows the envelope RELEASE. Inspired by the classic Moog KB GATE. Frees the envelope for the filter. |
| **DRONE** | Sound plays continuously at the current volume whether a key is held or not. For drones, textures, and processing INSTRUMENT IN. |

- **VCA AMT IN** [std p.22, p.41; dark p.24]: in DRONE, patching a CV sets the internal VCA CV to zero and your CV alone sets the level (0 V or negative = silence, up to +8 V = max), so it becomes a plain VCA. In ENV / KB RLS the manual body says the CV is "multiplied" with the envelope [std p.22; dark p.24] but the standard patch index says "summed" [std p.41]. A user found it multiplies, but KB VEL OUT (0 to +5 V) still cannot make soft notes quieter [forum: moog 20030#2]; with the Global 1.5 velocity range option (1.1.0+, that user was on 1.1.3) the effect is "only just slightly" audible [forum: moog 20030#3; rn110 p.6]. Treat velocity-to-volume as weak; use velocity on the filter instead (`[inferred]`). LFO WAVE OUT → VCA AMT IN = tremolo / AM [std p.22; video: rB7rDnY-zcY].
- Drone for Alex's raga/drone work (`[inferred]` use): DRONE + a Deluge note held over MIDI still sets pitch; the envelope still moves the filter through ENV AMT on each new note; volume stays up. kleemannbeats' "fake delay" (saw LFO to cutoff, gate to SYNC IN) runs forever in DRONE [video: fL7DUopbe4w].
- One user reports the VCA never fully closes in ENV and KB RLS on their unit [forum: moog 20234#3]; a fault, not a spec.

## Gating from outside
- External gate: TRIGGER IN (see [driving-from-deluge.md](driving-from-deluge.md)).
- Gated Glide (Global 1.2, default On): glide only moves while a note is held [rn110 p.6].
- Legato Glide: HOLD + GLIDE right on / left off [std p.10] (SHIFT + GLIDE on the sequencer page [std p.33]). Moog support called it a "known bug" in July 2019 that the combo did nothing [forum: moog 20415#2]; a user says it works on 1.1.1 [forum: moog 20184#3]. Also CC 94.
- Note priority (Global 0.4): Low, High or Last (default Last) [std p.38].

## Pass notes
- Second pass: threshold split, ENV OUT ranges split, Multi Trig and Reset Speed from the official notes; the draft's "Matriarch 2 ms to 10 s" aside removed (Matriarch data, not Grandmother).
- Third and fourth passes: Moog video version conflict on Multi Trig, decay scaling, VCA AMT test and velocity limits from the forums.
- Pass 6 (Fable check): TRIGGER IN thresholds and range, ENV OUT ranges, VCA MODE text, VCA AMT IN wording (multiplied p.22 vs summed p.41), Multi Trig combos and Reset Speed timings re-read on the cited pages; all matched. Corrected "1.1.3 velocity range option" to Global 1.5 (1.1.0+).
