# Sources

Pulled 2026-11-18. Transcripts: `transcripts/<id>.txt`, cleaned to one line, via `~/dev/Crescendo/venv/bin/yt-dlp --skip-download --write-auto-subs --sub-langs en-orig,en` (en-orig used).

## Primary (highest trust)
| Source | Used for |
|---|---|
| **Moog Grandmother (Dark) User Manual, Version 1, August 2020**, 59 pages, from https://cdn.korn.eu/documents/product/272721_m.pdf (text extracted with PyMuPDF and read cover to cover) | `[manual p.N]`, printed page numbers. Everything about jacks, ranges, normals, envelope, VCA modes, reverb, arp/seq, rear panel, global settings groups 0-2, MIDI CC table, specs |
| Deluge Guidebook 4.1 OLED, CV chapter p.266-272, `~/DelugeBackups/sd-2026-11-08/Deluge-Guidebook-4p1-OLED.pdf` | Deluge CV 0-10 V, V/oct options, gate 5 V / 12 V switch, V-trig vs S-trig, clock out on gates 3/4 |
| Deluge community firmware v1.3.0 source `~/dev/deluge/fw-v1.3.0/src/deluge/` | `processing/engines/cv_engine.cpp:286-304` (0 V = note 24, 6552 per volt, clamp 0-10 V), `storage/flash_storage.cpp:288-298` (reset: 1.00 V/oct, transpose 0, all gates V-trig), `gui/menu_item/cv/transpose.h` |
| `../deluge-brain/` (midi-cv-and-remote.md, device-checks.md 2026-11-18) and `../studio-rig.md` | Deluge CV/gate summary; Deluge → Grandmother over DIN MIDI on channel 1 confirmed on the rig |

Not used, and why:
- https://analoguehaven.com/moog-music/grandmother/manual.pdf: 404 on 2026-11-18.
- https://www.adorama.com/col/productManuals/MGODMATR01.pdf: listed as a Grandmother manual by search but it is the **Matriarch** manual. Read by mistake and discarded; Matriarch details (normalled pitch chain between oscillators, 2 envelopes, 2 ms-10 s times) do **not** apply to the Grandmother.
- Moog's own pages (back.moogmusic.com Global Settings PDF, api.moogmusic.com v1.1.0 firmware notes PDF, moogmusic.com/grandmother) and manualshive.com mirrors of the v1.1.0 notes: bot-walled (HTML/reCAPTCHA or "Access Denied"). The v1.1.x feature list comes from search-result snippets of those pages plus the editor source below. **Gap:** official v1.1.0 / v1.1.3 release notes not read in full.

## Secondary
| Source | Used for |
|---|---|
| marcora/grandmother-editor (https://github.com/marcora/grandmother-editor, `js/parameters.js`, README, https://marcora.github.io/grandmother-editor) | `[editor: parameters.js]` the 48 SysEx global parameters with defaults (needs firmware v1.1.3); README links Moog's v1.1.0 notes |
| Moog forum: "Firmware 1.0.6 Global Settings instructions" https://forum.moogmusic.com/t/firmware-1-0-6-global-settings-instructions/20597 | 1.0.6 added Osc 2 range, clock output mode, separate MIDI out channel (matches manual p.42-43) |
| Moog forum: "New Grandmother firmware out" https://forum.moogmusic.com/t/new-grandmother-firmware-out/21097 (2020-09-25) | user bug reports on gated glide and multi trig in v1.1.0 |
| Moog forum: "Moog Grandmother Firmware issue v1.3" https://forum.moogmusic.com/t/moog-grandmother-firmware-issue-v1-3/21990 (2022-05-09) | one user's unit failing after an update, rolled back to 1.1 (anecdote) |
| Elektronauts "Moog Grandmother" thread https://www.elektronauts.com/t/moog-grandmother/56068/508 (search snippet) | 1.1.3 hanging on blinking yellow, rollback to 1.1.1 |
| Moog forum v1.1.0 bug reports https://forum.moogmusic.com/viewtopic.php?p=175046 (search snippet) | multi trig hidden by full sustain; retrigger does not restart attack |
| Moog forum spring reverb threads https://forum.moogmusic.com/t/anyone-finding-the-spring-reverb-on-grandmother-problematic/20173 , https://forum.moogmusic.com/t/grandmother-spring-reverb-gone/21115 (search snippets) | spring sensitivity, failures, loose screws |
| Moog forum step-advance clock and reset thread https://forum.moogmusic.com/viewtopic.php?p=187196 | 404, not used |
| ModularGrid, Gearspace, Reddit | searched; nothing Grandmother-specific surfaced for CV/gate. Gap |

## Videos (15 transcripts)
| Video | Creator | Used for |
|---|---|---|
| [Unlocking Grandmother's Secrets](https://www.youtube.com/watch?v=ciVigeCZiXA) | loopop | independent PITCH INs, external CV adds to keyboard pitch, paraphony from a KeyStep, Osc 2 no PWM |
| [CV testing on Moog Grandmother via Korg SQ-64](https://www.youtube.com/watch?v=4xYyzEzLH1I) | DAC13 | external sequencer pitch into Osc 1, gate into ENV AMT IN |
| [Moog Grandmother meets Eurorack Modular (Part 2)](https://www.youtube.com/watch?v=TJYMEOEzU_U) | once upon a synth | Grandmother gates driving Eurorack |
| [My 7 Patch Tips for Moog Grandmother](https://www.youtube.com/watch?v=rB7rDnY-zcY) | once upon a synth | tremolo via VCA AMT IN in DRONE; S/H stepped by gate |
| [Moog Grandmother Overview & Tour](https://www.youtube.com/watch?v=wonnyutbxyQ) | once upon a synth | envelope as standalone ADSR, VCA modes |
| [5 Patching Concepts Every Moog Grandmother Owner Should Know](https://www.youtube.com/watch?v=jIeRMklOTU8) | kleemannbeats | velocity, gate out, attenuator as Osc 1 fine tune |
| [5 Ways to Create Better Sequences](https://www.youtube.com/watch?v=H6qtxrWPzg4) | kleemannbeats | accent out uses |
| [Grandmother | Creative Uses for the Sync Input](https://www.youtube.com/watch?v=g4X5Vx-__3M) | Moog Music | gate → LFO SYNC IN |
| [Grandmother Sequencer Basics](https://www.youtube.com/watch?v=dKTMyGeOh7s) | Moog Music | sequencer workflow |
| [Grandmother Firmware Update](https://www.youtube.com/watch?v=8gfde4S5DRY) | inMusic Brands Support | SysEx update steps |
| [Tutorial Lesson 1: Overview](https://www.youtube.com/watch?v=Omv19RZbgu0) | EthanJamesMusic | mixer unity around 1-2 o'clock, spring kick |
| [Tutorial: How to Use the Sequencer](https://www.youtube.com/watch?v=1Lm4acY7wf8) | EthanJamesMusic | sequencer |
| [How to Use the Moog Grandmother Sequencer](https://www.youtube.com/watch?v=lvcVvv6q3FA) | Ponchy | sequencer |
| [An Intro to Moog Grandmother Patching](https://www.youtube.com/watch?v=lbbeH3U-9mc) | Ponchy | patching basics |
| [Grandmother control with Ableton Live & MIDI](https://www.youtube.com/watch?v=VK3Vptn9hV4) | Anton Anru | MIDI control, multi trig only in globals |

## Final gaps
- Official v1.1.0 / v1.1.3 release notes (bot-blocked): `[device-check]` firmware version on Alex's unit.
- Envelope time ranges and 1 V/oct tracking accuracy: not in the manual.
- Behaviour of PITCH IN above +5 V and TRIGGER IN at 12 V: not documented; guide says stay at 5 V.
