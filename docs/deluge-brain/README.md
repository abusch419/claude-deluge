# Deluge brain: everything the Deluge can do, up to Alex's firmware

Written 2026-11-14 for any agent working with Alex's Synthstrom Deluge. Plain English first, then buttons and sources.
Deep reference (file:line level, SysEx bytes, XML encodings, CC tables) stays in `../firmware/`; this folder is the feature guide and links there instead of repeating it.

## Which firmware Alex runs
- Device: **community firmware 1.3.0 "Derbyshire"** (stock release, tag `v1.3.0`, released 2026-11-04 per `gh release list`). Upgraded 2026-11-09; identity request answers 1.3.0 (`docs/firmware-notes.md:38-39`).
- Custom builds: Claude-built remote-control firmware on branch `claude/newclip` in `~/dev/deluge/DelugeFirmware` (v1.3.0 + 31 commits at r9, HEAD `581a684c`, 2026-11-11; on 2026-11-14 the branch gained 21a06279 "allow RECORD press", built as `~/dev/deluge/builds/deluge-v1.3.0-r10.bin`, 1781612 bytes, 2026-11-14 17:22 [`docs/firmware-notes.md:54`]). `docs/status.md:54` calls the current one "r9": `~/dev/deluge/builds/deluge-v1.3.0-r9.bin` (1781580 bytes, sha256 b51743c3e4ca941d..., built 2026-11-11 11:13, matching HEAD 581a684c at 11:14 [inferred match by time]). `docs/firmware-notes.md` documents r3 to r8 and r10 (not r9), each marked "not flashed yet"; r9 adds 3e032c92 (docs) and 581a684c (loadSong keeps the song browser as current UI while the old song is gone) on top of r8. **Checked on the device 2026-11-17: not r10.** A remote RECORD press answered "not allowed" (r10 allows it), while remote press and loadSong work, so the device runs r9 or an earlier r-build. Flashing r10 is still owed. See [midi-cv-and-remote.md](midi-cv-and-remote.md).
- Display: OLED, confirmed 2026-11-14 (remote `screen` returns a 128x48 image; see "Checked on the device" below).

## Files
| File | What's in it |
|---|---|
| [views-and-visualization.md](views-and-visualization.md) | Every view: song row/grid, arranger, clip, keyboard layouts, automation, velocity, performance, waveform, browser, OLED vs 7-seg, VU meter |
| [sequencing.md](sequencing.md) | Notes, probability/iterance/fill, euclidean, arp 2.0, randomizer, scales, transpose, patterns, recording |
| [synth-engine.md](synth-engine.md) | Subtractive/FM/ringmod/wavetable/DX7, oscillators, filters, 4 envs, 4 LFOs, mod matrix, unison; building sounds live; how an agent designs/tweaks sounds |
| [kits-and-samples.md](kits-and-samples.md) | Kits, slicing, multisamples, time stretch, drum randomizer, kit arp, audio clips, sampling, looping |
| [fx-and-mixing.md](fx-and-mixing.md) | FX chain, mod FX, reverb models, delay, compressors, sidechain, stutter, EQ, song-level mixing, audio export |
| [midi-cv-and-remote.md](midi-cv-and-remote.md) | MIDI learn, MIDI Follow, takeover, global commands, clock, CV/gate, device definitions, SysEx + Mac remote control |
| [performance-and-live.md](performance-and-live.md) | Launching, sections, fill/once clips, macros, performance view, live looping, record to arranger, recipes for Alex's drum jams |
| [file-formats.md](file-formats.md) | Card folders, what each file is, pattern files, settings files, version compatibility |
| [settings-and-shortcuts.md](settings-and-shortcuts.md) | Settings tree, community features menu, full button-combo cheat sheet |
| [version-history.md](version-history.md) | What each community release added (1.0 to 1.3), what only official firmware had, **known 1.3.0 bugs, fixes queued for 1.3.x and what is coming** |
| [agent-playbook.md](agent-playbook.md) | **For agents driving the Deluge over USB**: safety lessons, exact commands, what each feature can be reached by remotely |
| [sources.md](sources.md) | Every URL and video, tiered, with a release x feature coverage table |
| [MIDIFollow-on-card.XML](MIDIFollow-on-card.XML) | Alex's MIDI Follow CC map copied off the card (delay feedback CC 52 etc.) |
| [transcripts/](transcripts/) | Full video transcripts behind the `[video:]` tags |

Passes 3-9 (2026-11-14): each topic file ends with "Third pass" (transcript details), "Pass 4" (1.3 features read from the v1.3.0 source and PRs: arp/kit arp/randomizer/editors, LFO3/4, mod FX, grain, per-track MIDI Follow, device definitions, threshold recording), "Pass 6" (guidebook chapters) sections; pass 5 re-checked every `[src:]` citation; pass 7 added known issues to version-history.md; pass 8 wrote agent-playbook.md; pass 10 added "Pass 10" sections (full transcripts, guidebook). Final gaps: sources.md "Final gaps".

Pass 11 (2026-11-17): all 17 `[unverified]` tags checked against v1.3.0 source/docs (now cited, one fixed, one `[device-check]`), PRs #4708/#4526/#2808 confirmed in v1.3.0, three more transcripts saved.

Second pass (2026-11-14): sections marked "(second pass)" at the end of each topic file add techniques from a full read of the RSKT Video Manual, loopop, Simon Jakobsson, Ron Cavagnaro (Alex's playlist) and others, the official Guidebook 4.1 (`[guide p.N]`, printed page), and source-backed detail for the 1.3 mod FX and Digital reverb. Read status per video: sources.md.

## Source tags used everywhere
- `[cl]` community changelog shipped with v1.3.0: `~/dev/deluge/fw-v1.3.0/website/src/content/docs/changelogs/CHANGELOG.mdx`
- `[cf §x]` feature overview: `.../docs/features/community_features.mdx`, section number
- `[doc: name]` another page under `.../website/src/content/docs/` (version-matched copy of delugecommunity.com)
- `[src: path:line]` firmware source in `~/dev/deluge/fw-v1.3.0/src/deluge/`
- `[video: id]` YouTube transcript (see sources.md); `[forum: ...]` forum post
- `[guide p.N]` official Deluge Guidebook 4.1 OLED, printed page N (PDF page N+6)
- `[unverified]` not confirmed in source or docs; `[device-check]` needs Alex at the Deluge; `[inferred]` reasoned, not read
- `[PR #n]` a merged pull request on SynthstromAudible/DelugeFirmware (description read; inclusion in v1.3.0 checked with `git tag --contains`)
- `(docs/...)`, `(CLAUDE.md:n)` Alex's own KB or repo files

Evidence levels (pass 5): **verified-in-source** = `[src: file:line]` (all 72+ citations exist and their line ranges were re-checked against fw-v1.3.0 on 2026-11-14, cited lines printed and compared to the claim); **from-docs** = `[cl]`, `[cf]`, `[doc:]`, `[guide]`, `[PR]`; **from-video** = `[video:]` (official-firmware-era videos may be out of date on 1.3); `[doc: reference/shortcuts.mdx]` is a c1.0-era page ("Updated as of c1.0.0"), so check those against 1.3.0; **inferred** = `[inferred]`. A tag on a section heading covers every bullet under it.

## Top rules for agents (carry these everywhere)
- Driving the Deluge from the Mac: follow [agent-playbook.md](agent-playbook.md).
- Read only toward the device unless Alex says yes to the exact action. One standing exception in `../../CLAUDE.md:87`: save the loaded song at its own path after a live edit (agent-playbook.md §0.3); Alex confirmed on 2026-11-14 that it holds: save every live change straight away, without asking. Never write/move/delete on the SD card or the backup.
- Never send firmware-load, debug or other dangerous SysEx: list in `../firmware/midi-usb-sysex.md` §8.
- No autosave; Load Song gives no unsaved-changes warning (`../firmware/README.md`).
- Songs saved on 1.3.0 don't load on older firmware (v1.3.0 `model/note/note_row.cpp` has no writer for the old note format; commit 14366c40 is on beta/nightly, not an ancestor of tag v1.3.0).
- No firmware changes right before a show.
- Record-to-arranger (hold RECORD + press SONG while stopped) **clears the arrangement after the scroll position** before recording [src: gui/views/session_view.cpp:258-271].

## Hardware in one paragraph [video: aBeeDwukpTs, baNWSA69ock]
16x8 RGB pads (not velocity sensitive; velocity comes from settings, sidebar controls or external MIDI) plus two side columns; 2 gold knobs with a parameter-pair strip; SELECT, TEMPO, HORIZONTAL (X), VERTICAL (Y) encoders; 7-seg or OLED screen; stereo 1/4" outs, headphones, line in, mic in with gain [guide p.6, p.8], built-in mic and emergency speaker; MIDI DIN in/out; USB (MIDI device, power, and USB host for keyboards with an adapter when powered); clock in; 2 CV + 4 gate outs; SD card; internal battery. Clip types: synth, kit, MIDI, CV, audio.

## Checked on the device (2026-11-14)
- Screen: OLED (remote `screen` returns a 128x48 image).
- Firmware: a custom remote-control build is running (live `writeNotes` and `load` worked on 2026-11-13; stock 1.3.0 has neither). Exact rN not readable remotely.
- MIDI Follow map: card copy is `MIDIFollow-on-card.XML` (default map: CC74 LPF cutoff, CC52 delay feedback, CC53 delay rate, CC7 volume).
- Still unverified: whether MIDI Follow CCs record as automation while RECORD is on. Test only with Alex present.

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- Power: 9-12 V DC, centre-NEGATIVE, at least 500 mA; wrong polarity can damage the Deluge. DC and USB together = runs from DC. Draws up to 500 mA [guide p.3, p.7].
- Battery: user-replaceable 18650 3.7 V Li-ion (protected or not, any mAh), about 6 h; charges whenever USB or DC is connected, even switched off. LED: yellow charging, green full, red low, off = running on battery [guide p.7, p.16].
- USB host only works if the Deluge is on DC, the USB device is connected first, and then the Deluge is powered up [guide p.7].
- Outputs: L/MONO and R are resistor-balanced 1/4" (47 ohm); line in is TRS (mono, balanced or stereo, 4k); mic in 3.5 mm with 4.5 V plug-in power, gain switch also affects the internal mic; CV/gate/clock jacks are tip signal, ring to ground via 10k [guide p.8]. CV out 2x, gate 4x (V-trig or S-trig) [guide p.6].
- SD card: any size, FAT32, pins up; can be inserted with power on or off; samples stream from it, so keep it in [guide p.8, p.12].
- Native sample format 16/24-bit 44.1 kHz, files up to 32-bit/96 kHz, WAV or AIFF [guide p.9].
