# MIDI and global settings

## Ports [manual p.38, p.58]
- 5-pin DIN MIDI IN, OUT, THRU, plus MIDI over USB. THRU passes MIDI IN unchanged. MIDI LED blinks on input.
- Alex's rig: Deluge DIN OUT → Grandmother IN → (THRU) → Moog One (`docs/studio-rig.md:7`); the Deluge plays it on channel 1 [device: 2026-11-18, deluge-brain/device-checks.md].

## Entering global settings [manual p.39]
Hold **HOLD + Osc 1 SYNC** until SYNC blinks. Black keys from F#0 pick a parameter, white keys from F0 set its value. Hold an upper black key (F#2 = group 1, G#2 = group 2) for other groups. SYNC blinks N times to show the selected setting. Press SYNC to exit (or double-tap the value key). Settings survive power off.

## Default group (0) [manual p.40-41]
| # | Key | Setting | Values (default) |
|---|---|---|---|
| 0.1 | F#0 | MIDI channel (in + out) | White keys F0-G2 = 1-16 (**1**) |
| 0.2 | G#0 | MIDI clock input | F0 follow clock + start/stop, G0 clock only, A0 ignore |
| 0.3 | A#0 | MIDI clock output | F0 send clock + start/stop, G0 clock only, A0 none |
| 0.4 | C#1 | Note priority | Low / High / Last (**Last**) |
| 0.5 | D#1 | Pitch bend range | 0-12 semitones (**2**) |
| 0.6 | F#1 | External clock mode | Clock (**default**) / Step-Advance |
| 0.7 | G#1 | Clock in PPQN | 1-12, 24, 48 (**2**) |
| 0.8 | A#1 | Clock out PPQN | same (**2**) |
| 0.9 | C#2 | KB OUT range | -5 to +5 V (**default**) / 0 to 10 V |
| 0.10 | D#2 | Local on/off | Off / On (**On**). Off also disconnects KB OUT, GATE OUT, KB VEL OUT |

## Group 1 (hold F#2) [manual p.42-43]
1.1 Glide type LCR (**default**) / LCT / EXP · 1.2 Gated glide (**On**) · 1.3 Transpose on new note (**default**) / immediately · 1.4 Tap-tempo division persistence (**Off**) · 1.5 Velocity CV range -5/+5 V (**default**) / 0-10 V · 1.6 Osc 2 FREQUENCY range 0-18 semitones (**7**) · 1.7 Clock out only while arp/seq runs (**default**) / always.

## Group 2 (hold G#2) [manual p.43]
2.1 Separate MIDI OUT channel (F#0 alone still sets both in and out).

## Firmware v1.1.x settings (SysEx editable)
- v1.1.0 (dated 2020-09-23) added SysEx read/write of all globals, Multi Trig, MIDI out filters, reset globals and firmware version display; later 1.1.1, 1.1.2, 1.1.3 fixes [search snippets of Moog's v1.1.0/v1.1.3 notes; Moog PDFs bot-blocked, see sources.md]. The marcora editor needs v1.1.3 [editor page].
- The 48 parameters the third-party editor reads/writes, with its defaults [editor: parameters.js]: Unit ID, Tuning Scale (32 scales, 12-TET default), Knob Mode (Snap / Pass-Thru / Relative), Note Priority, Transmit / Receive Program Change (Off), MIDI In / Out ports (DIN, USB, both), MIDI echo USB in / DIN in (Off), MIDI channel in / out, MIDI out filters for keys / wheels / panel, 14-bit CC out (Off), Local Control split into keys / wheels / panel, Sequence Transpose Mode, Arp/Seq keyed timing reset (On), Arp FW/BW repeats, Swing (50 % = none), Sequence keyboard control, Delay sequence change, Sequence latch restart, Clock input mode, Clock output, Arp MIDI control mode, MIDI Sync Out / In, Follow SPP (On), clock PPQN in/out, pitch bend range, keyboard octave, transpose immediately, glide type, gated glide, legato glide, Osc 2 FREQ range (0-24 here vs 0-18 in the manual), Osc 2 hard sync, **Multi Trig (Off)**, Pitch Variance (0-40 cents), tap-tempo persistence, KB CV OUT range, KB VEL OUT range, Multi Trig Reset Speed (4-50 ms, 4).
- The editor page warns some "de facto defaults" differ from Moog's documented ones [editor page]. Conflicts seen: clock-in/out PPQN default (manual 2, editor index 3 labelled 4 PPQN); clock output default (manual "only when running", editor "Always").
- Alex's firmware version: unknown, `[device-check]`.
- Update procedure (USB + SysEx tool; send "invalidate", then "erase", then the firmware; LED red/green then yellow-orange while receiving; retry is safe) [video: 8gfde4S5DRY]. Users report 1.1.3 (and a "1.3") updates hanging on blinking yellow and rolling back to 1.1.1 / 1.1 [forum: Elektronauts Grandmother thread; Moog forum "firmware issue v1.3", 2022-05-09]. Never send firmware from an agent session (rule in README).

## MIDI CCs received/sent [manual p.44-45]
| CC | Function | Values |
|---|---|---|
| 1 (+33) | Mod wheel | 0-127 (14-bit with 33) |
| 3 (+35) | Modulation (LFO) rate | 0-127 / 14-bit |
| 5 (+37) | Glide time | 0-127 / 14-bit |
| 8 (+40) | Arp/Seq rate | 0-127 / 14-bit |
| 12 (+44) | Osc 2 frequency | 0-127 / 14-bit |
| 64 | Sustain pedal | |
| 65 | Glide on/off | 0 off, 64 on |
| 69 | Arp/Seq hold | 0 / 64 |
| 73 | Arp/Seq play | 0 / 64 |
| 74 | Osc 1 octave | 0 = 32', 32 = 16', 64 = 8', 96 = 4' |
| 75 | Osc 2 octave | manual prints 32'/16'/8'/4', but Osc 2 is 16'/8'/4'/2' [manual p.13]: likely a typo, `[device-check]` |
| 77 | Osc 2 sync | 0 / 64 |
| 85 | Glide type | 0 LCR, 43 LCT, 85 EXP |
| 89 | Keyboard octave | 0 = -2, 26 = -1, 51 = 0, 77 = +1, 102 = +2 |
| 90 | Arp/Seq clock division | 0 = 4 whole notes ... 53 quarter, 69 eighth, 85 sixteenth, 101 32nd ... 123 64th triplet (full table p.45) |
| 91 | Arp/Seq mode | 0 ARP, 43 SEQ, 85 REC |
| 92 | Arp/Seq pattern | 0 ORDR, 43 FWD/BKWD, 85 RNDM |
| 93 | Arp range / seq number | 0 = 1, 43 = 2, 85 = 3 |
| 94 | Legato glide | 0 / 64 |
| 103 | Gated glide | 0 / 64 |
| 107 / 108 | Pitch bend up / down amount | 0-24 semitones, about 5 per step (table 2) |
| 119 | KB transpose | -12 to +12 semitones, 61 = 0 (table 3) |
| 120, 123 | All sounds / notes off (received) | |
| 122 | Local control | |
Also RPN 0 bend range, RPN 1 fine tune, RPN 2 coarse tune [manual p.44].

- No CC for filter, envelope, mixer, VCA mode or reverb: those are analog knobs (none in the table [manual p.44]). Automate them from the Deluge with CV into CUTOFF IN, ENV AMT IN, VCA AMT IN instead.
- Careful from the Deluge: CC 91 = 85 puts the sequencer in REC, and the next note with the sequencer stopped erases that sequence [manual p.33, p.44], `[inferred]` risk. Do not map CC 91 to a Deluge knob.
- Deluge MIDI Follow uses CC 74 for its own filter cutoff in its default map (deluge-brain README); on the Grandmother CC 74 is Osc 1 octave. If a Deluge knob sends CC 74 on channel 1 the Grandmother's Osc 1 octave will jump (`[inferred]`).
- Velocity: keys are velocity-sensing but velocity is not hard-wired; it is available over MIDI and KB VEL OUT [manual p.58]. Whether incoming MIDI velocity appears at KB VEL OUT is not stated, `[device-check]`.
