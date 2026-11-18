# Grandmother brain: everything Alex's Moog Grandmother can do

Written 2026-11-18 for any agent working with Alex's Moog Grandmother (semi-modular analog mono synth, 32 keys, 2 VCOs, ladder filter, one ADSR, spring reverb, arp + 256-step sequencer, 41 patch points). Same shape as `../deluge-brain/`. Plain English first, then jacks and sources.

## The question that started this
**Is there a gate input?** Yes: **TRIGGER IN, in the ENVELOPE section.** Anything above 2.3 V starts the envelope (0 V to 8 V range); it is normalled from the keyboard/arp/seq gate and a cable there overrides the keys [manual p.22]. From the Deluge: Gate 1 (V-trig, top switch on **5 V**) → TRIGGER IN, CV 1 → MULT → **both** Osc PITCH INs, VCA MODE ENV. Best of all: a Deluge MIDI clip on channel 1 over DIN, already working on Alex's rig [device: 2026-11-18]. Full answer: [driving-from-deluge.md](driving-from-deluge.md).

## Alex's unit
- Rig: Deluge DIN MIDI OUT → Grandmother MIDI IN → THRU → Moog One; Grandmother audio on QU-16 channel 16 (`../studio-rig.md:7`; `../deluge-brain/device-checks.md`, 2026-11-18).
- Firmware version and whether it is the Dark edition: unknown, `[device-check]`. (The manual used is the Grandmother Dark manual, Aug 2020; the panel and jacks are the same as the original, `[inferred]` from matching jack lists in the original-era videos.)

## Files
| File | What's in it |
|---|---|
| [driving-from-deluge.md](driving-from-deluge.md) | **Read first.** Gate/trigger input, Deluge vs Grandmother voltages, 1 V/oct, the working CV patch, MIDI setup, clock |
| [patch-bay.md](patch-bay.md) | All 41 jacks: name, in/out, voltage range, what it is normalled to, page; default signal path; patch ideas |
| [envelope-and-vca.md](envelope-and-vca.md) | ADSR, TRIGGER IN, VCA modes ENV / KB RLS / DRONE, multi trig, glide gating |
| [arp-and-seq.md](arp-and-seq.md) | Arpeggiator, sequencer (record, edit, accent, the erase trap), sync and clock |
| [midi-and-global-settings.md](midi-and-global-settings.md) | MIDI ports, channels, full CC table, every global setting (manual + v1.1.x SysEx list), firmware updates |
| [reverb-and-audio.md](reverb-and-audio.md) | Spring reverb, outputs, INSTRUMENT IN, processing and playing from external gear |
| [sources.md](sources.md) | Every source, tiered, what was blocked |
| [transcripts/](transcripts/) | 15 video transcripts behind the `[video:]` tags |

## Source tags
- `[manual p.N]` Moog Grandmother (Dark) User Manual v1, Aug 2020, printed page N (PDF page = N - 1 from page 7 on). See sources.md.
- `[deluge guide p.N]` Deluge Guidebook 4.1 OLED, printed page; `[src: path:line]` Deluge community firmware v1.3.0 source (`~/dev/deluge/fw-v1.3.0/src/deluge/`).
- `[editor: parameters.js]` third-party Grandmother Global Settings Editor source (github.com/marcora/grandmother-editor), lower trust.
- `[video: id]` YouTube transcript in `transcripts/<id>.txt`; `[forum: ...]` forum post (gotchas only).
- `[device: date]` checked on Alex's rig that day; `[device-check]` needs Alex at the synth; `[inferred]` reasoned, not read in a source.

## Top rules for agents
- Nothing is sent to the Grandmother without Alex saying yes to the exact action. Never send firmware or "erase"/"invalidate" SysEx [video: 8gfde4S5DRY describes those files].
- Never put the sequencer in REC (MODE switch or CC 91 = 85) and then send a note while it is stopped: that erases the sequence [manual p.33, p.44].
- Deluge gate switch on 5 V when any Deluge gate goes into the Grandmother (TRIGGER IN max 8 V, CLOCK IN max 5 V) [manual p.22, p.37; deluge guide p.268].
- Gate type V-trig, not S-trig [manual p.22; deluge guide p.268].
