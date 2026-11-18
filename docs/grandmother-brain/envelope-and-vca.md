# Envelope, VCA modes and gating (incl. Drone)

## The envelope (one ADSR) [manual p.20-22]
- One analog ADSR: ATTACK, DECAY and RELEASE knobs (time), SUSTAIN slider (level). It feeds the VCA (in ENV mode) and the filter through the bipolar ENVELOPE AMT knob [manual p.19-21].
- Times are not given in the Grandmother manual. (The Matriarch manual gives 2 ms to 10 s for its envelopes; not confirmed for the Grandmother, `[inferred]`.)
- What starts it: the gate from the keyboard, arpeggiator, sequencer (and MIDI notes, `[inferred]` from the shared internal gate) is normalled into **TRIGGER IN**. Any signal above 2.3 V starts the envelope; range 0 V to 8 V; a cable in TRIGGER IN replaces the internal gate [manual p.22].
- Outputs: + ENV OUT 0 V to 8 V, - ENV OUT -8 V to 0 V [manual p.22]. Usable as a standalone ADSR module with its trigger input [video: wonnyutbxyQ].
- Retriggering: Multi Trig is a global setting from firmware v1.1.0 (default Off; Multi Trig Reset Speed 4-50 ms, default 4 ms) [editor: parameters.js; v1.1.0 notes via search snippet]. Users report it seems to do nothing with SUSTAIN at max, and that retrigger does not restart the attack phase from zero [forum: Moog forum v1.1.0 bug reports, search snippet]. A user asked for a front-panel shortcut for it, since it has to be set in globals [video: VK3Vptn9hV4].

## VCA MODE switch [manual p.23]
| Mode | What controls volume |
|---|---|
| **ENV** | The envelope. Normal playing. |
| **KB RLS** (keyboard release) | Note starts instantly at full level and stays while held; on release the VCA follows the envelope RELEASE. Inspired by the classic Moog KB GATE function. Lets the envelope work on the filter without shaping the volume. |
| **DRONE** | Sound plays continuously at the current volume whether a key is held or not. For drones, textures, and processing INSTRUMENT IN. |

- VCA AMT IN [manual p.24]: in DRONE, patching a CV here sets the internal VCA CV to zero and your CV alone sets the level (0 V or negative = silence, up to +8 V = max), so it becomes a plain VCA. In ENV or KB RLS the CV is multiplied with the envelope (-8 V to +8 V). LFO WAVE OUT → VCA AMT IN = tremolo / AM [manual p.24; video: rB7rDnY-zcY].
- Drone for Alex's raga/drone work (`[inferred]` use): DRONE + Deluge note held over MIDI still sets pitch, the envelope still moves the filter through ENV AMT on each new note, volume stays up.

## Gating from outside
- External gate: TRIGGER IN (see [driving-from-deluge.md](driving-from-deluge.md)). Positive gate above 2.3 V, max 8 V [manual p.22].
- Gated Glide (Global 1.2, default On): glide only moves while a note is held [manual p.42]. Legato Glide: hold HOLD and turn GLIDE right for on, left for off [manual p.12] (the sequencer page says SHIFT + GLIDE [manual p.35]; HOLD is the left-hand-controller instruction, `[device-check]` which one Alex's unit uses).
- Note priority (Global 0.4): Low, High or Last (default Last) [manual p.40].
