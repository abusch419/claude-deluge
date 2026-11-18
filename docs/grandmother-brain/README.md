# Grandmother brain: everything Alex's Moog Grandmother can do

Written 2026-11-18 for any agent working with Alex's Moog Grandmother (semi-modular analog mono synth, 32 keys, 2 VCOs, ladder filter, one ADSR, spring reverb, arp + 256-step sequencer, 41 patch points). Same shape as `../deluge-brain/`. Plain English first, then jacks and sources.

## The question that started this
**Is there a gate input?** Yes: **TRIGGER IN, in the ENVELOPE section.** It is normalled from the keyboard/arp/seq gate and a cable there replaces that normal; range 0 to +8 V [std p.41; dark p.22]. The threshold depends on which Moog manual you read: **above 1.2 V** [std p.20, p.41] or **above 2.3 V** [dark p.22]. A Deluge 5 V gate clears both. From the Deluge: Gate 1 (V-trig, top switch on **5 V**) → TRIGGER IN, CV 1 → MULT → **both** Osc PITCH INs, VCA MODE ENV. Best of all: a Deluge MIDI clip on channel 1 over DIN, already working on Alex's rig [device: 2026-11-18]. Full answer and the gotchas (base pitch, PITCH IN accuracy, keys vs TRIGGER IN): [driving-from-deluge.md](driving-from-deluge.md).

## Alex's unit
- Rig: Deluge DIN MIDI OUT → Grandmother MIDI IN → THRU → Moog One; Grandmother audio on QU-16 channel 16 (`../studio-rig.md:7`; `../deluge-brain/device-checks.md`, 2026-11-18).
- Firmware version and whether it is the Dark edition: unknown, `[device-check]`. Read the version safely with global mode + A#2 + G#0 (see [sources.md](sources.md#on-the-device-needs-alex-at-the-synth-firmware-version-unknown)). Dark and standard are the same instrument in a different colour [video: _0Ojd1Db0eo]; the manuals differ in printed specs (table in sources.md).
- Latest firmware found anywhere: **1.1.3** (late 2020). Reports of "1.3" are 1.1.3.

## Files
| File | What's in it |
|---|---|
| [driving-from-deluge.md](driving-from-deluge.md) | **Read first.** Gate/trigger input, Deluge vs Grandmother voltages, 1 V/oct, the working CV patch, MIDI setup, clock |
| [patch-bay.md](patch-bay.md) | All 41 jacks: in/out, both manuals' ranges and impedances, normals; default signal path; patch recipes |
| [envelope-and-vca.md](envelope-and-vca.md) | ADSR, TRIGGER IN, Multi Trig and reset speed, VCA modes ENV / KB RLS / DRONE, VCA AMT IN |
| [arp-and-seq.md](arp-and-seq.md) | Arpeggiator, sequencer (record, edit, accent, the erase trap), sync and clock |
| [midi-and-global-settings.md](midi-and-global-settings.md) | Firmware history 1.0.0-1.1.3, every global (groups 0-3), all 48 SysEx parameters, CCs, update steps and failures, calibration |
| [reverb-and-audio.md](reverb-and-audio.md) | Spring reverb, outputs, INSTRUMENT IN, processing and playing from external gear |
| [sources.md](sources.md) | Every source, the standard-vs-Dark manual diff, corrections to the draft, **the on-device list**, gaps |
| [transcripts/](transcripts/) | 106 video transcripts behind the `[video:]` tags |

## Source tags
- `[std p.N]` Moog Grandmother User Manual (2018, identical "Version 2" 2019), printed page. `[dark p.N]` Grandmother Dark User Manual v1, Aug 2020, printed page.
- `[rn110 p.N]` Moog v1.1.0 firmware release notes; `[gs113 p.N]` Moog v1.1.3 Global Settings / release notes (PDF pages).
- `[deluge guide p.N]` Deluge Guidebook 4.1 OLED; `[src: path:line]` Deluge community firmware v1.3.0 source.
- `[video: id]` transcript in `transcripts/<id>.txt`; `[forum: moog topic#post]`, `[forum: ek 56068#post]` forum posts (user reports unless marked).
- `[device: date]` checked on Alex's rig; `[device-check]` needs Alex at the synth; `[inferred]` reasoned, not read; `[unverified]` stated in a source but not checkable.

## Top rules for agents
- Nothing is sent to the Grandmother without Alex saying yes to the exact action. Never send firmware, calibration, "erase" or "invalidate" SysEx [rn110 p.1; video: 3pBYufb4088]. Never press A#2 + F#0 in global mode (resets all globals) [gs113 p.7].
- Never put the sequencer in REC (MODE switch or CC 91 = 85) and then send a note while it is stopped: that erases the sequence [std p.31, p.33, p.43].
- Deluge gate switch on 5 V when any Deluge gate goes into the Grandmother (TRIGGER IN max 8 V, CLOCK IN max 5 V) [std p.41-42; deluge guide p.268].
- Gate type V-trig, not S-trig [std p.20; deluge guide p.268].
- On firmware older than 1.1.0, never press F0 as the value for pitch bend range (global 0.5: D#1, then F0). The 1.0.2 manual prints F0 as "1 semitone" [std p.38], but a March 2019 unit went silent on F0 and needed two reflashes and a pot calibration [forum: moog 20292#8]. From 1.1.0 F0 is officially 0 semitones [rn110 p.4].

## Pass history
- Pass 1 (draft, 2026-11-18): Dark manual, 15 transcripts, search snippets.
- Pass 2: standard manual (2018 + 2019) read in full and diffed against Dark; v1.1.0 and v1.1.3 Moog notes read in full from Wayback copies.
- Pass 3: 91 more transcripts (106 total) read word for word.
- Pass 4: 136 Moog forum threads and the Elektronauts thread read in full.
- Pass 5: verification of every file against its sources; corrections listed in sources.md.
- Pass 6 (Fable check, 2026-11-18): adversarial re-check by a second model. The five Moog PDFs were re-fetched from Wayback and Korn (MD5s matched the pass 2 copies), every citation in driving-from-deluge, patch-bay, envelope-and-vca and midi-and-global-settings was read on its cited page, about 40 claims in the other files, 36 video citations against transcripts, 9 forum threads via Discourse JSON, Deluge guidebook p.267-271 and the three cited firmware source locations. Nothing that could hurt the synth or the set was wrong. Small fixes listed in sources.md.
