# MIDI, global settings, firmware and calibration

## Ports [std p.36, p.54]
- 5-pin DIN MIDI IN, OUT, THRU, plus MIDI over USB (class compliant [video: LYsA52H-qgQ]). THRU passes MIDI IN unchanged. MIDI LED blinks on input.
- Alex's rig: Deluge DIN OUT → Grandmother IN → (THRU) → Moog One (`../studio-rig.md:7`); the Deluge plays it on channel 1 [device: 2026-11-18, deluge-brain/device-checks.md].
- Forum-reported MIDI gotchas: stuck notes over DIN with some senders but not USB [forum: moog 20035; forum: moog 23250#3]; a DAW both sending to and receiving from the Grandmother causes stuck notes and hold trouble [forum: moog 21726#1; forum: moog 20294#2]; power it with its own switch, not a power strip [forum: moog 20633#2]. It does not power MIDI devices over DIN [forum: moog 21502#1].

## Firmware versions and what each added
| Version | Date | What changed | Source |
|---|---|---|---|
| 1.0.0 | 2018 (launch date `[inferred]`) | earliest public version found; support also handed out a 0.7.7 beta in 2019 for testing | [forum: moog 20326#5, #7] |
| 1.0.2 | 2018 | the version the standard manual documents (first ten globals only). Known bugs: pitch bend range/return (Moog: "a firmware bug"), CC 107/108/119 ignored, Local Off broke MIDI in | [forum: moog 20597#2; forum: moog 20326#7; forum: moog 20499#1; forum: moog 20016#2] |
| 1.0.6 | Nov 2019 | Osc 2 FREQUENCY range (1.6), Clock Output Mode (1.7), separate MIDI OUT channel (2.1); 17 globals total; Local Off MIDI fixed; arp HOLD notes persist when PLAY toggles | [forum: moog 20597#2; forum: moog 20016#9; synthtopia 2019-11-05; search snippet ADSR Sounds] |
| 1.1.0 | 2020-09-23 | analog + MIDI clocks stay in phase; HOLD = sustain when arp/seq stopped; PPQN in/out default 2 → 4; CC 106 gate length; external analog clock overrides MIDI; swing (CC 14); Multi Trig (1.8, CC 95); PLAY stops sending CC 73; MIDI clock out default Off; SysEx read/write of all globals; MIDI OUT filters (2.2-2.4); reset globals (3.1); show firmware version (3.2) | [rn110 p.1-12] |
| 1.1.1 | by 2020-10 | bug fixes for 1.1.0 (details not published that were found) | [forum: ek 56068#505; video: adDPR7ueHEA] |
| 1.1.2 | 2020-11-20 | sync engine: arp/seq, analog clock and MIDI phase locked; adaptive tempo filtering; max clock out over 500 Hz (as relayed by a user, Moog text not found) | [forum: ek 56068#506] |
| 1.1.3 | 2020-11/12 (zip dated 2020-12) | Multi Trig Reset Speed (1.9, SysEx 47). Still the latest on Moog's site in 2023 | [gs113 p.5, p.10; forum: moog 22564#1; Wayback file list] |
| "1.3" | user reports 2022, 2026 | almost certainly 1.1.3: the 2026 user's file was `firmware_v1_1_3.syx` [forum: moog 35628]. No release newer than 1.1.3 was found anywhere | [forum: moog 21990#1; forum: moog 35628] |

Gap: no official text for what 1.1.1 fixed; the 1.1.2 note is second-hand.

## Entering global settings [std p.37; rn110 p.3]
Hold **HOLD + Osc 1 SYNC** (about 1 s; support says 3 s [video: 3pBYufb4088]) until SYNC blinks. The lower ten black keys from F#0 pick a parameter, white keys from F0 set its value. Hold an upper black key (F#2 = group 1, G#2 = group 2, A#2 = group 3) to reach other groups. SYNC blinks to show the selected setting (group count, pause, parameter count [forum: moog 20597#2]). Press SYNC to exit, or double-tap the value key. Settings survive power off.

## Group 0 [std p.37-38; rn110 p.4-5]
| # | Key | Setting | Values (default) |
|---|---|---|---|
| 0.1 | F#0 | MIDI channel (in + out) | White keys F0-G2 = 1-16 (**1**) |
| 0.2 | G#0 | MIDI clock input | F0 follow clock + start/stop (**default** [rn110 p.11]), G0 clock only, A0 ignore |
| 0.3 | A#0 | MIDI clock output | F0 send clock + start/stop, G0 clock only, A0 none (**none from 1.1.0** [rn110 p.2]) |
| 0.4 | C#1 | Note priority | Low / High / Last (**Last**) |
| 0.5 | D#1 | Pitch bend range | std: 1-12, F0-C2 [std p.38]; 1.1.0+: 0-12, F0-D2 [rn110 p.4] (**2**). Pressing F0 (printed as 1 semitone in the 1.0.2 manual) silenced one March 2019 unit until two reflashes and a pot calibration [forum: moog 20292#8] |
| 0.6 | F#1 | External clock mode | Clock (**default**) / Step-Advance |
| 0.7 | G#1 | Clock in PPQN | 1-12, 24, 48 (**4 from 1.1.0, 2 before**) |
| 0.8 | A#1 | Clock out PPQN | same (**4 / 2**) |
| 0.9 | C#2 | KB OUT range | -5 to +5 V (**default**) / 0 to 10 V |
| 0.10 | D#2 | Local on/off | Off / On (**On**). Effect on jacks changed, see below |

**Local Off and the CV jacks:** the standard manual says Local Off still sends the keyboard out through KB OUT, GATE OUT, KB VEL OUT and MIDI [std p.38]; the 1.1.0 notes and the Dark manual say those jacks are disengaged [rn110 p.5; dark p.41]. Probably a firmware change (`[inferred]`), `[device-check]`. Newer units: press a C in the lowest wanted octave before turning local off, or pitch lands far off [forum: ek 56068#612].

## Group 1 (hold F#2) [rn110 p.6-7; gs113 p.4-5]
1.1 Glide type LCR (**default**) / LCT / EXP · 1.2 Gated glide (**On**) · 1.3 Transpose on new note (**default**) / immediately · 1.4 Tap-tempo division persistence (**Off**; one user says it falls back to 1:1 by itself on 1.1.0 [forum: moog 21110#1]) · 1.5 Velocity CV range -5/+5 V (**default**) / 0-10 V · 1.6 Osc 2 FREQUENCY range 0-18 semitones (**7**) · 1.7 Clock out only while arp/seq runs (**default**) / always · 1.8 Multi Trig (**Off**) · 1.9 Multi Trig Reset Speed slow / fast (**fast**, 1.1.3).

## Group 2 (hold G#2) [rn110 p.8]
2.1 Separate MIDI OUT channel (F#0 alone still sets both in and out) · 2.2 MIDI out filter, panel knobs (**On** = send) · 2.3 MIDI out filter, wheels (**On**) · 2.4 MIDI out filter, keys (**On**).

## Group 3 (hold A#2): functions [rn110 p.9; gs113 p.7]
- **3.1 Load default settings: A#2 + F#0.** Resets all globals at once, LHC buttons blink, exits global mode [gs113 p.7]. The 1.1.0 notes print A#2 + F#0 for both 3.1 and 3.2 in the key column [rn110 p.9]; 1.1.3 corrects 3.2 to A#2 + G#0 [gs113 p.7].
- **3.2 Show firmware version: A#2 + G#0.** PLAY blinks the major number, HOLD the minor, TAP the bugfix [gs113 p.7]; 1.1.3 shows 1, 1, 3 [forum: moog 21617#2]. Read-only and safe, but one key from 3.1. If nothing blinks after two or three tries, the unit is probably older than 1.1.0 (`[inferred]`); one 1.1.3 unit also showed nothing at first and then worked [forum: moog 21617#1, #3].

## SysEx (1.1.0+) [rn110 p.10-12; gs113 p.8-10]
- Set: `F0 04 16 23 [ID] [MSB] [LSB] 00 00 00 00 00 00 00 00 [Unit ID] F7`; the byte before Unit ID must be 0. Request: `F0 04 16 3E [ID] 00 ... 00 [Unit ID] F7`; the reply is a set message with that byte = 1. Unit ID 0 default, 7F = any [rn110 p.10].
- 48 parameters (IDs 0-47), with official defaults: 0 Unit ID (0) · 1 Tuning Scale 0-31 (0 = 12-TET; one user found changing it did nothing [forum: moog 21137#5]) · 2 Knob Mode Snap / Pass-Thru / Relative (**Relative**) · 3 Note Priority (Last) · 4 Transmit Program Change (Off) · 5 Receive Program Change (**On**) · 6/7 MIDI in/out ports (both) · 8/9 MIDI echo USB/DIN in (Off) · 10/11 MIDI channel in/out (1) · 12-14 MIDI out filters (On) · 15 14-bit CC out (Off) · 16-18 Local control keys/wheels/panel (On) · 19 Sequence Transpose Mode (first note) · 20 Arp/Seq Keyed Timing Reset (**Off**) · 21 Arp FW/BW repeats (Repeat) · 22 Swing (8192 = none) · 23 Sequence Keyboard Control (On) · 24 Delay Sequence Change (Off) · 25 Sequence Latch Restart (no default printed) · 26 Clock input mode (Clock) · 27 Clock output (**Only When Playing**) · 28 Arp MIDI Control Mode (arp outputs MIDI) · 29 MIDI Sync Out (**Don't output**) · 30 MIDI Sync In (follow) · 31 Follow SPP (On) · 32/33 Clock PPQN index (3 = 4 PPQN) · 34 Pitch bend range (2) · 35 Keyboard octave (2 = none) · 36 Transpose immediately (Off) · 37 Glide type (LCR) · 38 Gated glide (On) · 39 Legato glide (Off) · 40 Osc 2 freq range **0-24** (7; the keyboard global stops at 18) · 41 Osc 2 hard sync (Off) · 42 Multi Trig (Off) · 43 Pitch Variance 0-400 = up to ±40 cents (Off) · 44 Tap-tempo persistence (Off) · 45 KB CV OUT range · 46 KB VEL OUT range · 47 Multi Trig Reset Speed 4-50 ms (4, 1.1.3 only) [rn110 p.10-12; gs113 p.8-10].
- The draft's "editor shows Keyed Timing Reset On" and "editor shows clock out Always" were wrong against the official list; corrected above.
- Third-party editors: marcora web editor (needs 1.1.3) [editor page], Chonky [forum: moog 21130#20], Dire Studio iPad app [video: 2xzIK5gzCKs]. None needed for anything in this guide.

## Firmware update (never from an agent session; README rule)
Official steps [rn110 p.1]: USB to computer, SysEx Librarian (Mac) or Bome SendSX; send `Grandmother_FIRMWARE_INVALIDATE.syx` (Arp Rate LED blinks red/green), re-select the Grandmother as output (it reboots), send `..._ERASE.syx` (red three times, then steady green), send the firmware .syx (yellow-orange while receiving), it reboots. If it stays yellow-orange or does not reboot: power cycle, reconnect, start over; "it will not hurt the hardware"; contact support after two or three tries. A 1.1.1 install over DIN took about 6 minutes [video: adDPR7ueHEA].
Reported failures: 1.1.3 stuck on blinking yellow, recovered by going back to 1.1.1 [forum: ek 56068#514, #517]; "1.3" (1.1.3) loading but the synth not working, back to 1.1 [forum: moog 21990#1]; a 2026 unit stuck in the bootloader [forum: moog 35628]; MIDI-OX needs bigger buffers (2048 x 256) [forum: moog 21097#9]; DIN more reliable than USB on one unit [forum: moog 20633#4].

## Calibration
Not in either manual. Moog support videos and forum posts give it:
- **Oscillator (note) calibration:** enter global mode (HOLD + SYNC, 3 s), then hold PLAY + HOLD + TAP and press the lowest white key [video: 3pBYufb4088]. Same combo in [video: eWOvGcl0pss; video: VvwOc1uxp4w; video: qPdtNzmypg8]. Usually under 5 minutes [video: VvwOc1uxp4w]; users report 15-20 min, and some 30 min to endless with no answer [forum: moog 20299#11; forum: moog 21940; forum: moog 21875]. Warm up 15-20 min first [video: qPdtNzmypg8]; FINE TUNE at its centre detent [forum: moog 20299#10]; **no patch cables plugged in** (a cable in Osc 1 PITCH IN stopped it finishing [forum: moog 22564#2]); power cycle after [video: cjBTu34EOpk]. Moog: only calibrate when a support agent confirms it is needed [video: 3pBYufb4088].
- **Pot calibration** (wheels and knobs): SysEx files "pot cal low / high / center" sent with every knob and wheel at minimum, maximum and centre [video: fsuUEmAHekE]. The common symptom it fixes is the mod wheel still modulating at zero [forum: moog 20299#3; video: cjBTu34EOpk]. Support-only, same warning [video: fsuUEmAHekE].
- PITCH IN jack tracking has no calibration routine [forum: moog 23204#3].

## MIDI CCs [std p.43-44; rn110 p.2]
| CC | Function | Values |
|---|---|---|
| 1 (+33) | Mod wheel | 0-127 (14-bit with 33) |
| 3 (+35) | Modulation (LFO) rate | 0-127 / 14-bit |
| 5 (+37) | Glide time | 0-127 / 14-bit |
| 8 (+40) | Arp/Seq rate | 0-127 / 14-bit |
| 12 (+44) | Osc 2 frequency | 0-127 / 14-bit |
| 14 | Arp/Seq swing (1.1.0+) | |
| 64 | Sustain pedal | |
| 65 | Glide on/off | 0 off, 64 on |
| 69 | Arp/Seq hold | 0 / 64 |
| 73 | Arp/Seq play | 0 / 64 (received; not sent from 1.1.0) |
| 74 | Osc 1 octave | 0 = 32', 32 = 16', 64 = 8', 96 = 4' |
| 75 | Osc 2 octave | both manuals print 32'/16'/8'/4', but Osc 2's switch is 16'/8'/4'/2' [std p.12]: `[device-check]` |
| 77 | Osc 2 sync | 0 / 64 |
| 85 | Glide type | 0 LCR, 43 LCT, 85 EXP |
| 89 | Keyboard octave | 0 = -2, 26 = -1, 51 = 0, 77 = +1, 102 = +2 |
| 90 | Arp/Seq clock division | 0 = 4 whole notes ... 53 quarter, 69 eighth, 85 sixteenth, 101 32nd ... 123 64th triplet |
| 91 | Arp/Seq mode | 0 ARP, 43 SEQ, 85 REC |
| 92 | Arp/Seq pattern | 0 ORDR, 43 FWD/BKWD, 85 RNDM |
| 93 | Arp range / seq number | 0 = 1, 43 = 2, 85 = 3 |
| 94 | Legato glide | 0 / 64 |
| 95 | Multi Trig (1.1.0+) | |
| 103 | Gated glide | 0 / 64 |
| 106 | Arp/Seq gate length (1.1.0+) | 64 = 50 % (default) |
| 107 / 108 | Pitch bend up / down amount | 0-24 semitones, about 5 per step (ignored on 1.0.2 [forum: moog 20499#1]) |
| 119 | KB transpose | -12 to +12, 61 = 0 (ignored on 1.0.2) |
| 120, 123 | All sounds / notes off (received) | |
| 122 | Local control | |
Also RPN 0 bend range, RPN 1 fine tune, RPN 2 coarse tune [std p.43].

- No CC for filter, envelope, mixer, VCA mode or reverb: they are absent from the CC table [std p.43]. Automate them from the Deluge with CV into CUTOFF IN, ENV AMT IN, VCA AMT IN.
- Careful from the Deluge: CC 91 = 85 puts the sequencer in REC, and the next note with the sequencer stopped erases that sequence [std p.33, p.43], `[inferred]` risk. Do not map CC 91 to a Deluge knob.
- Deluge MIDI Follow uses CC 74 for its own filter cutoff in its default map (deluge-brain README); on the Grandmother CC 74 is Osc 1 octave. A Deluge knob sending CC 74 on channel 1 would jump the Grandmother's Osc 1 octave (`[inferred]`).
- Velocity: keys are velocity-sensing; velocity is available over MIDI and KB VEL OUT, not hard-wired [std p.54]. Whether incoming MIDI velocity appears at KB VEL OUT: not documented, asked on Elektronauts in 2026 with no answer [forum: ek 56068#747], `[device-check]`.

## Pass notes
- Second pass: official v1.1.0 notes (Wayback copy of Moog's PDF) and the v1.1.3 Global Settings PDF read in full; firmware table, groups 2-3, all 48 SysEx parameters and the official defaults replace the third-party editor list.
- Fourth pass: forum bugs per version, update failures, calibration procedure and its warnings.
- Pass 6 (Fable check): groups 0-3 and their key combos, all 48 SysEx parameters and defaults, the firmware update steps, the CC table and the Local Off wording re-read against re-fetched copies of the 2018 and 2019 manuals, the v1.1.0 notes and the v1.1.3 Global Settings PDF; all matched. Softened "no blinks = older than 1.1.0" after re-reading forum 21617.
