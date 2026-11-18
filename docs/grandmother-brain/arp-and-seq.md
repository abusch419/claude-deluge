# Arpeggiator and sequencer

## Controls [manual p.29-31]
- **RATE**: 20-280 BPM; LED flashes the rate. When synced to MIDI, external clock or tap tempo, RATE picks note divisions of that tempo (even and dotted; SHIFT + RATE = triplets) [manual p.29].
- **MODE**: ARP / SEQ / (REC) [manual p.29].
- **DIRECTION**: ORDR (as played / start to end), FWD/BKWD, RNDM [manual p.30].
- **OCT / SEQ**: in ARP = 1, 2 or 3 octaves; in SEQ or REC = which of the 3 sequences [manual p.30].
- Left-hand buttons: PLAY (start/arm), HOLD (latch; notes added while others are held join the pattern, a fresh press starts a new one), TAP (3+ taps sets tempo; hold about 1 s to exit; no effect when an external clock is in use). In REC they become TIE, REST, ACCENT [manual p.11, p.32].
- Panic: hold all three left-hand buttons about 1 s to clear the note stack and send MIDI All Notes Off [manual p.38].
- Octave transpose: SHIFT + [<KB] / [KB>] [manual p.11].

## Sequencer [manual p.29, p.33-35]
- 3 sequences, up to 256 steps each, kept with the power off. Steps are a note or rest, with optional tie and/or accent.
- Record: MODE to (REC), OCT/SEQ to 1-3, play notes; REST / TIE (press TIE then play the same note) / legato (hold a note, press the next) / ACCENT. Switch MODE to SEQ to finish. Play: PLAY then a key; a new key transposes [manual p.33-34].
- **Danger: the first note entered in (REC) with the sequencer stopped erases that whole sequence** [manual p.33, p.35]. To edit, start playback in SEQ, then flip to (REC): each new note/rest/tie/accent overwrites the step being played [manual p.35].
- Accent: a fast attack/release envelope at **KB VEL OUT** while the sequencer plays. It does nothing until patched, e.g. to CUTOFF IN [manual p.31-32; video: H6qtxrWPzg4].
- Outputs follow the arp/seq when running: GATE OUT, KB OUT [manual p.31]. Sequence a second synth from them (`[inferred]` use).
- Firmware v1.1.x settings (third-party list): swing, sequence transpose mode (relative to first note or middle C), keyed timing reset, sequence keyboard control, delay sequence change, latch restart, arp FW/BW end-note repeats, arp MIDI control mode [editor: parameters.js].

## Sync [manual p.37, p.39-41, p.43]
- MIDI clock in (Global 0.2): follow clock + start/stop (default), clock only, or ignore [manual p.39]. Follow Song Position Pointer On by default (v1.1.x) [editor: parameters.js].
- MIDI clock out (Global 0.3) [manual p.39]. The editor lists "Don't output" as the default [editor: parameters.js]; the manual gives no default, `[device-check]`.
- CLOCK IN (rear): Clock or Step-Advance (Global 0.6), PPQN 1-12, 24, 48 (Global 0.7; manual default 2 PPQN) [manual p.37, p.40-41]. ON/OFF IN (above 2.5 V runs), RESET IN (above 3 V) [manual p.37].
- CLOCK OUT (rear, 0-5 V): PPQN Global 0.8; Global 1.7 "only when arp/seq running" (default) or always [manual p.37, p.41, p.43]. The editor shows "Always" as the default, a conflict, `[device-check]`.
- Driving the arp from the Deluge: send MIDI clock + notes over DIN; with PLAY and HOLD on, the Deluge's notes should start the arp, `[inferred]` (with Local Off, Arp MIDI Control Mode decides whether incoming MIDI notes drive the arp [editor: parameters.js]).
