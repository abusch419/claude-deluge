# Arpeggiator and sequencer

## Controls [std p.27-30; dark p.29-32]
- **RATE**: 20-280 BPM; LED flashes the rate. When synced to MIDI, external clock or tap tempo, RATE picks note divisions of that tempo (even and dotted; SHIFT + RATE = triplets) [std p.27]. Ian Waugh: with tap tempo active the RATE range widens both faster and slower [video: ENPPuo5jTCc].
- **MODE**: ARP / SEQ / REC [std p.27].
- **DIRECTION**: ORDR (as played / start to end), FWD/BKWD, RNDM [std p.28].
- **OCT / SEQ**: in ARP = 1, 2 or 3 octaves; in SEQ or REC = which of the 3 sequences [std p.28]. Octave 2 and 3 play the pattern again one and two octaves up, so a last note an octave above the first is heard twice [video: Anqe0nm6CBk].
- Left-hand buttons: PLAY (start), HOLD (latch; notes added while others are held join the pattern, a fresh press after all keys are lifted starts a new one), TAP (3+ taps sets tempo; hold about 1 s to exit; no effect when an external clock is in use). In REC they become TIE, REST, ACCENT [std p.30].
- From firmware 1.1.0, **HOLD acts as a sustain pedal when the arp/seq is not running** [rn110 p.2].
- Panic: hold all three left-hand buttons about 1 s to clear the note stack and send MIDI All Notes Off [std p.36]. The same gesture is what creators use to reset octave transpose [video: zWQORiL1Isw], so expect both to happen at once (`[inferred]`).
- Octave transpose: SHIFT + [<KB] / [KB>] [std p.9]. In practice the left-hand buttons double as these: kleemannbeats does HOLD + TAP = up, HOLD + PLAY = down, all three = reset [video: zWQORiL1Isw]. Two creators report this combo sometimes also fires PLAY and starts the arp/seq [video: gh1TCKrT-kE; video: uO89qobpo4Q]. Which physical button the manual's "SHIFT" is: `[device-check]` (creators call HOLD the shift key: "the shift key which is also the hold key" [video: VvwOc1uxp4w; video: eWOvGcl0pss]).
- FWD/BKWD arp repeats the first and last notes [video: OwjAxXwGXWk; video: Anqe0nm6CBk]. From 1.1.0 this is a SysEx-only global, "Arp FW/BW Repeats", default Repeat [rn110 p.11 param 21]; loopop (2019) said it could not be turned off, which was true before 1.1.0 [video: OwjAxXwGXWk].

## Sequencer [std p.27, p.31-33]
- 3 sequences, up to 256 steps each, kept with the power off. Steps are a note or rest, with optional tie and/or accent [std p.27]. FWD/BKWD plays it there and back [std p.28].
- Record: MODE to REC, OCT/SEQ to 1-3, play notes; REST / TIE (press TIE then play the same note) / legato (hold a note, press the next) / ACCENT. MODE to SEQ to finish. Play: PLAY then a key; a new key transposes [std p.31-32]. Press the sequence's first recorded note to hear it in the key you recorded [video: 0FCD91zYvTw; video: BhWhppvJj14]. From 1.1.0, "Sequence Transpose Mode" chooses relative to first note (default) or to middle C [rn110 p.11 param 19].
- Staccato key presses record as gaps, overlapping presses as legato [video: NlTzpFhZetM].
- **Danger: the first note entered in REC with the sequencer stopped erases that whole sequence** [std p.31, p.33]. To edit, start playback in SEQ, then flip to REC: each new note/rest/tie/accent overwrites the step being played [std p.33]. Mistimed key presses while editing add notes [video: GRaefA9qnXc].
- Building a sequence live (Moog): record a 64-step metronome of notes and rests, then in playback flip to REC and overdub in time [video: yomIbwRvJQc]. Start from a blank length: record rests, then overwrite [video: Hp_HF086ySE].
- Once stopped, the sequence restarts from the top [video: Dnal_BjpwU0].
- **Accent**: a fast attack/release envelope at **KB VEL OUT**, only while the sequencer plays [std p.29-30]. It does nothing until patched, for example to CUTOFF IN [std p.30; video: Hp_HF086ySE; video: 0FCD91zYvTw].
- **Legato glide** (glide only on tied/legato steps, useful for acid lines): the manual gives two combos, HOLD + GLIDE right/left [std p.10] and SHIFT + GLIDE right/left [std p.33]. Default Off [std p.10]. Disciplined Commotion uses HOLD + GLIDE fully right [video: GRaefA9qnXc]. Also CC 94 and SysEx param 39 [std p.43; rn110 p.12].
- GATE OUT and KB OUT follow the arp/seq while it runs [std p.29]. The sequence also goes out as MIDI notes [video: 7D41hjQjpwg]. From 1.1.0 the PLAY button no longer sends CC 73 (it still responds to it) [rn110 p.2].
- Gate length: CC 106, 64 = 50 % (default) [rn110 p.2]. Swing: CC 14 / SysEx param 22, 8192 = 50 % = no swing [rn110 p.2, p.11].
- Other SysEx-only sequencer globals (1.1.0+): Arp/Seq Keyed Timing Reset (default Off), Sequence Keyboard Control (On), Delay Sequence Change (Off), Sequence Latch Restart (no default printed), Arp MIDI Control Mode (default: arp outputs MIDI notes and ignores incoming MIDI when local is off) [rn110 p.11]. What each does beyond its name is not described by Moog [rn110 p.10-12]: `[unverified]`.

## Sync [std p.35, p.37-38; rn110 p.2, p.4-7]
- MIDI clock in (Global 0.2): follow clock + start/stop (default), clock only, or ignore [std p.37; rn110 p.11 param 30]. Follow Song Position Pointer default On [rn110 p.11 param 31].
- MIDI clock out (Global 0.3): **default Off from 1.1.0** [rn110 p.2, p.11 param 29]. The manuals give no default [std p.37; dark p.40].
- CLOCK IN (rear): Clock or Step-Advance (Global 0.6), PPQN 1-12, 24, 48 (Global 0.7). **Default 4 PPQN from 1.1.0, 2 PPQN before** [rn110 p.2, p.5; std p.38]. ON/OFF IN (above 2.5 V runs), RESET IN (above 2.5 V [std p.35] or 3 V [dark p.37]).
- External analog clock overrides MIDI sync from 1.1.0, and analog and MIDI clocks stay in phase (earlier firmware could drift) [rn110 p.2].
- CLOCK OUT (rear, 0-5 V): PPQN Global 0.8 (default 4 from 1.1.0); Global 1.7 Clock Output Mode "only when arp/seq running" (default) or always, added in 1.0.6 [rn110 p.2, p.5, p.7; forum: moog 20597#2]. SysEx param 27 confirms default "Only When Playing" [rn110 p.11]. (The draft said the editor showed "Always" as default; the official list says otherwise.) Solarj sets "always" with F#2 + G#1 then G0 [video: 7GM15i7BwbI].
- One creator saw CLOCK OUT step a Eurorack sequencer twice per pulse (both edges) while GATE OUT worked; cause unknown [video: Ev8atRQNvqM].
- Syncing the LFO to the arp: CLOCK OUT → SYNC IN restarts the LFO each pulse [video: 7GM15i7BwbI]; kleemannbeats patches CLOCK OUT → RATE IN instead [video: k77NItmUD5U; video: Be7E4H2imD8], which modulates the rate rather than locking phase (`[inferred]`).
- Driving the arp from the Deluge: MIDI clock + notes over DIN; PLAY + HOLD on so it waits for clock [video: LXiyp6mFY4A]. With Local Off, Arp MIDI Control Mode decides whether incoming MIDI notes drive the arp [rn110 p.11 param 28].

## Pass notes
- Second pass: citations moved to the standard manual; release notes v1.1.0 / v1.1.3 now read in full, replacing the third-party editor as the source for defaults.
- Third pass: transcripts added octave-combo quirk, arp end-note repeat, live overdub workflow.
