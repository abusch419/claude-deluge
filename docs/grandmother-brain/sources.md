# Sources

Rebuilt 2026-11-18 (second to fifth passes). Transcripts: `transcripts/<id>.txt`, one line each, via `~/dev/Crescendo/venv/bin/yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs en-orig,en,en-US,en-GB` (en-orig preferred, rolling captions de-duplicated).

## Counts
- Manuals: standard manual 56 pages (2018) and its "Version 2" 56 pages (2019), Dark manual 59 pages (2020), all read in full; release notes v1.1.0 (12 pages) and v1.1.3 Global Settings (10 pages), read in full. The v1.0.6 notes were read as quoted in full by a forum user.
- Videos: 106 transcripts (103 with speech), every one read in full. 8 more had no subtitles (listed below).
- Forums: 136 Moog forum threads read in full; the 747-post Elektronauts "Moog Grandmother" thread (701 posts retrievable) read in full; ModularGrid, Gearspace and Reddit via search only (see gaps).

## Tags
`[std p.N]` standard manual, printed page = PDF page. `[dark p.N]` Dark manual, printed page (PDF page = N - 1 from page 7 on). `[rn110 p.N]` v1.1.0 release notes, PDF page. `[gs113 p.N]` v1.1.3 Global Settings / release notes, PDF page. `[video: id]`, `[forum: moog <topic>#<post>]` (forum.moogmusic.com/t/<topic>), `[forum: ek 56068#<post>]` (elektronauts.com/t/moog-grandmother/56068/<post>). `[deluge guide p.N]`, `[src: path:line]` Deluge side. `[device: date]` checked on Alex's rig; `[device-check]` needs Alex at the synth; `[inferred]` reasoned, not read; `[unverified]` read in a source but not checkable.

## Primary (highest trust)
| Source | Where from | Used for |
|---|---|---|
| **Grandmother User Manual, May 2018** (InDesign 2018-05-03), 56 pp | https://web.archive.org/web/2020/https://api.moogmusic.com/sites/default/files/2018-08/Grandmother_Manual.pdf (Moog's original URL now 404s) | `[std p.N]`: every module, patch point index with impedances (p.39-42), globals group 0 (p.37-38), CC table (p.43-44), specs (p.54). Documents firmware 1.0.2 [forum: moog 20597#2] |
| **Grandmother Manual Version 2, July 2019**, 56 pp | Wayback copy of api.moogmusic.com/sites/default/files/2022-01/Grandmother_Manual_Version_2.pdf | Diffed against 2018: identical except 3 sentences (below). So `[std]` covers both |
| **Grandmother Dark User Manual v1, Aug 2020**, 59 pp | https://cdn.korn.eu/documents/product/272721_m.pdf | `[dark p.N]`: per-jack voltage spec lines, globals groups 0-2 |
| **Grandmother Firmware Update v1.1.0 notes, 2020-09-23**, 12 pp | Wayback copy of api.moogmusic.com/sites/default/files/2020-09/Grandmother_V1.1.0_Firmware_Update_notes_0.pdf | `[rn110]`: update steps, changes since 1.0.6, groups 0-3, SysEx format and parameters 0-46 |
| **Grandmother Global Settings, "V1.1.3 Release Notes"**, 10 pp (created 2020-12-30, modified 2021-06-22) | Wayback copy (2025-01-14) of api.moogmusic.com/sites/default/files/2021-06/Grandmother_Global_Settings.pdf | `[gs113]`: 1.9 Multi Trig Reset Speed, corrected 3.2 key, SysEx parameter 47 |
| v1.0.6 release notes text | quoted in full in [forum: moog 20597#2] (Moog PDF not archived) | 1.0.6 globals, LED blink scheme |
| Moog support videos (inMusic Brands Support) | 3pBYufb4088, fsuUEmAHekE, DEabVlgjKlQ, 8gfde4S5DRY | calibration, reset globals, update |
| Deluge Guidebook 4.1 OLED p.266-272, Deluge community firmware v1.3.0 source, `../deluge-brain/` | local | Deluge side of the CV patch |

Also found and not used: `Grandmother_Manual_D_Web.pdf` (Dec 2020, 55 pp) is the German Dark manual; `Grandmother_Firmware_v1_1_1.zip` and `v1_1_3.zip` exist on Wayback but were not downloaded (firmware files; not needed to read the notes).

### Standard vs Dark manual: every difference
Diffed sentence by sentence (script over PyMuPDF text). Layout-only changes (headings, "&" vs "and", page numbers) omitted.
| Topic | Standard (2018 / 2019) | Dark (2020) |
|---|---|---|
| TRIGGER IN threshold | "> 1.2 Volts" [std p.20, p.41] | "> +2.3 Volts" [dark p.22] |
| RESET IN threshold | "> 2.5 Volts" [std p.35, p.42] | "> 3 Volts" [dark p.37] |
| CLOCK IN range | -5 to +5 V [std p.42] | 0 to +5 V, sync pulse above 3 V [dark p.37] |
| SYNC IN range | 0 to +5 V [std p.39] | 0 to +10 V, reset above 3 V [dark p.26] |
| PWM IN range | 0 to +5 V [std p.39] | -5 to +5 V [dark p.14] |
| ± ENV OUT | 10 V p-p DC [std p.41] | 0 to +8 V / -8 to 0 V [dark p.22] |
| Mixer/filter/VCA/reverb audio inputs | -5 to +5 V, 100K [std p.40-42] | "10V peak-to-peak" [dark p.17-24] (same thing stated differently) |
| VCA AMT IN in ENV/KB RLS | "multiplied" [std p.22] but "summed" [std p.41] | "multiplied" [dark p.24] |
| Local Off | keyboard still out on KB OUT, GATE OUT, KB VEL OUT and MIDI [std p.38] | those jacks "disengaged" [dark p.41] |
| Pitch bend range | 1-12, F0-C2 [std p.38] | 0-12, F0-D2 [dark p.40] |
| Globals | group 0 only [std p.37-38] | adds group 1 (1.1-1.7) and 2.1 [dark p.42-43] |
| Patch point index (impedances) | present [std p.39-42] | removed; spec lines moved under each jack |
| Sync note | "Osc 2 set higher than Osc 1" gives little output (2018) [std p.11] | "lower" (also fixed in V2, 2019) |
| Pulse wave text | "contains only odd-numbered harmonics" (2018) | removed (also in V2) |
| Arp/seq cross-reference | "page 27" | "page 29 and page 32" |
| LFO RATE IN tip | "based on the 1 Volt-per-Octave standard" | "Patch from the KB OUT jack to the RATE IN" |
| Local On/Off wording | "drive external synthesizer modules" | "drive external MIDI devices" |
| Operating conditions | none | 10-35 C optimal, store 0-57 C [dark, PDF page 4] |
| Warranty / care text | "Grandmother" | says "Matriarch" (copy error) [dark p.59] |
| CC 75 Osc 2 octave | 32'/16'/8'/4' | same: both print the Osc 1 values |
Unchanged in both: GATE OUT +8 V, KB OUT -5/+5 V, KB VEL OUT 0/+5 V, PITCH IN -5/+5 V 1 V/oct, ON/OFF > 2.5 V, VCA AMT IN ranges, CC table, specs.

Manuals vs firmware notes: KB VEL OUT is 0 to +5 V in both manuals [std p.39; dark p.31] but Global 1.5 / SysEx 46 give a default of -5 to +5 V with a 0 to 10 V option [rn110 p.6, p.12]. Unresolved; see patch-bay.md row 35.

## Videos (106 transcripts)
Searches (yt-dlp ytsearch25 / ytsearch10): "moog grandmother" + tutorial, loopop, sonicstate, sequencer, arpeggiator, patching, eurorack, midi, global settings, firmware, cv gate, review, dark, spring reverb, sound design, patch tips, external sequencer, mother 32 dfam, calibration, multi trig, explained, beginner, deep dive; creator names Starsky Carr, Red Means Recording, Benn Jordan, Patch & Tweak, Ricky Tinez, Synthmind, Mylar Melodies; Moog Music and inMusic Brands Support channel searches. **No Grandmother video found** from Red Means Recording, Benn Jordan, Patch & Tweak (book only, cited by Moog videos) or Synthmind.

No subtitles, title only: Gob Instruments "Arp/Seq LFO Sync" (7qLK3jI8UXw), Stazma "Grandmother Acid" (8yt6z-kMkgs), Walker Grimshaw "LFO as a Drone" (yIGGAceUQ-M) and "Feedback Demo" (ilaDt5erljU), Moog School "three-note chords" (6e9Bts-VMlE), macProVideo "Introduction" (GOrv9HJF1vI), Peter Churchyard "plus Eight" (plEW-uwCD0A), Rishabh Rajan "No Input Patch" (0CWRnTGnVtw). Music-only demos and jams (no talking) were skipped on purpose.

| Video | Creator | Transcript |
|---|---|---|
| [Moog Grandmother Spring Reverb FIX by lengthening lead and better fitting phono plugs](https://www.youtube.com/watch?v=-M-Wo3Fi-cs) | Vykaar Tones | `-M-Wo3Fi-cs.txt` (music only, no speech) |
| [How to Perform with the Sequencer of Moog Grandmother](https://www.youtube.com/watch?v=0FCD91zYvTw) | (channel not listed) | `0FCD91zYvTw.txt` |
| [Moog Grandmother analog synth review](https://www.youtube.com/watch?v=0GFqHZlC70w) | Ask.Audio | `0GFqHZlC70w.txt` |
| [Moog Grandmother synthesizer Tutorial: How to Use the Sequencer](https://www.youtube.com/watch?v=1Lm4acY7wf8) | EthanJamesMusic | `1Lm4acY7wf8.txt` |
| [Grandmother vs Pro 3 & Why It's So Difficult To Choose // Sound Comparison](https://www.youtube.com/watch?v=1sTDctm-2hY) | Ricky Tinez | `1sTDctm-2hY.txt` |
| [Spotlight: Moog Grandmother (review and demo)](https://www.youtube.com/watch?v=2uj9tlUKkyg) | Zachari Smith | `2uj9tlUKkyg.txt` |
| [Trying out Dire Studio’s New Moog Matriarch & Grandmother Global Settings Editor](https://www.youtube.com/watch?v=2xzIK5gzCKs) | (channel not listed) | `2xzIK5gzCKs.txt` |
| [Behringer Model15 vs Moog Grandmother](https://www.youtube.com/watch?v=3IaRjqIZeSY) | Starsky Carr | `3IaRjqIZeSY.txt` |
| [Moog Grandmother / Note Calibration](https://www.youtube.com/watch?v=3pBYufb4088) | inMusic Brands Support | `3pBYufb4088.txt` |
| [Grandmother / Patching the LFO as a Third Oscillator](https://www.youtube.com/watch?v=3rcQG4FIQq0) | Moog Music | `3rcQG4FIQq0.txt` |
| [CV testing on Moog Grandmother via Korg SQ-64.](https://www.youtube.com/watch?v=4xYyzEzLH1I) | DAC13 | `4xYyzEzLH1I.txt` |
| [Replacement Moog Grandmother - still problems](https://www.youtube.com/watch?v=6JsX6-TqdtY) | Hereandnow | `6JsX6-TqdtY.txt` |
| [Moog Grandmother Easy MIDI DAW Setup](https://www.youtube.com/watch?v=7D41hjQjpwg) | kleemannbeats | `7D41hjQjpwg.txt` |
| [HOW TO PROPERLY SYNC ⏱ LFO to External Clock // Moog Grandmother and Matriarch Tutorial](https://www.youtube.com/watch?v=7GM15i7BwbI) | Solarj | `7GM15i7BwbI.txt` |
| [Moog Matriarch Firmware Update Using a Mac (Works for the Grandmother too!)](https://www.youtube.com/watch?v=7JYPLckDmX8) | Getsemani Music | `7JYPLckDmX8.txt` |
| [Moog Grandmother / Firmware Update](https://www.youtube.com/watch?v=8gfde4S5DRY) | inMusic Brands Support | `8gfde4S5DRY.txt` |
| [The Hidden Key Tracking Knob on the Moog Grandmother Most People Don't Know About](https://www.youtube.com/watch?v=8xXwZfPNOpQ) | kleemannbeats | `8xXwZfPNOpQ.txt` |
| [Moog Mavis makes Grandmother howl! Expand your semi modular synth / Gear4music Synths & Tech](https://www.youtube.com/watch?v=9t0moFOIX_0) | (channel not listed) | `9t0moFOIX_0.txt` |
| [Envelope Explained - Moog Grandmother Tutorial](https://www.youtube.com/watch?v=AJcsiBvr5y0) | Ponchy | `AJcsiBvr5y0.txt` |
| [4 Oscillators on the Moog Grandmother ?!](https://www.youtube.com/watch?v=APKrie1YjL4) | kleemannbeats | `APKrie1YjL4.txt` |
| [Moog Grandmother Arpeggiator Deconstructed - Arpeggiator Modes, How They Work, Full Tutorial, Tips](https://www.youtube.com/watch?v=Anqe0nm6CBk) | Ian Waugh | `Anqe0nm6CBk.txt` |
| [Grandmother / Record Noise](https://www.youtube.com/watch?v=BPiXc1qOYUA) | Moog Music | `BPiXc1qOYUA.txt` |
| [Grandmother MIDI clock setup](https://www.youtube.com/watch?v=BYCV9tEyB5k) | Music with Synths and Modular | `BYCV9tEyB5k.txt` |
| [The EXACT Method to Create Epic Arpeggios on Moog Grandmother (+ music theory)](https://www.youtube.com/watch?v=Be7E4H2imD8) | kleemannbeats | `Be7E4H2imD8.txt` |
| [The Exact Method to Create Acid Basslines on Moog Grandmother](https://www.youtube.com/watch?v=BhWhppvJj14) | kleemannbeats | `BhWhppvJj14.txt` |
| [Moog Grandmother vs Sub 37 // review and demo](https://www.youtube.com/watch?v=CXUcLqiiJBg) | Starsky Carr | `CXUcLqiiJBg.txt` |
| [Virtual Moogfest Day#4: Moog Grandmother](https://www.youtube.com/watch?v=Ch10jxKLcrk) | Starsky Carr | `Ch10jxKLcrk.txt` |
| [Moog Grandmother / Reset Global Settings](https://www.youtube.com/watch?v=DEabVlgjKlQ) | inMusic Brands Support | `DEabVlgjKlQ.txt` |
| [Moog Grandmother Quick Look by Sweetwater](https://www.youtube.com/watch?v=DlWIsSBE6Zo) | Sweetwater | `DlWIsSBE6Zo.txt` |
| [Grandmother, Mother-32 & DFAM: Patch Tricks & Tips (Live from the Moog Factory)](https://www.youtube.com/watch?v=Dnal_BjpwU0) | (channel not listed) | `Dnal_BjpwU0.txt` |
| [Running my guitar through the Moog Grandmother synth](https://www.youtube.com/watch?v=E6XdOU_n4gk) | once upon a synth | `E6XdOU_n4gk.txt` |
| [Semi Modular Filter Patching Deep Dive on Moog Grandmother](https://www.youtube.com/watch?v=EKAbgxiGbPM) | kleemannbeats | `EKAbgxiGbPM.txt` |
| [Moog Grandmother - Play Arpeggiator & Sequencer Ultra Fast And Uber Slow - Tutorial + Tips & Ideas](https://www.youtube.com/watch?v=ENPPuo5jTCc) | Ian Waugh | `ENPPuo5jTCc.txt` |
| [Synthfest 2018  - Moog Grandmother and Other Modular With Mylar Melodies](https://www.youtube.com/watch?v=EqfLMg_M09Y) | sonicstate | `EqfLMg_M09Y.txt` |
| [Moog Grandmother meets Eurorack Modular (Part 1)](https://www.youtube.com/watch?v=Ev8atRQNvqM) | once upon a synth | `Ev8atRQNvqM.txt` |
| [Moog Grandmother vs Minimoog Model D reissue // review and demo](https://www.youtube.com/watch?v=GHw-uiS_cyM) | Starsky Carr | `GHw-uiS_cyM.txt` |
| [Moog Grandmother: 3 Sequencer Tips](https://www.youtube.com/watch?v=GRaefA9qnXc) | Disciplined Commotion | `GRaefA9qnXc.txt` |
| [5 Ways to Create Better Sequences on the Moog Grandmother](https://www.youtube.com/watch?v=H6qtxrWPzg4) | kleemannbeats | `H6qtxrWPzg4.txt` |
| [How to clean crackling pots on your Moog Grandmother](https://www.youtube.com/watch?v=HlAoNVWwYfk) | Ela Iràton | `HlAoNVWwYfk.txt` (music only, no speech) |
| [Is the Moog Grandmother as good as everyone says?](https://www.youtube.com/watch?v=Hp_HF086ySE) | Andertons Synths, Keys and Tech | `Hp_HF086ySE.txt` |
| [Recalling Presets On Moog Grandmother](https://www.youtube.com/watch?v=HuKV8L8SGjE) | SonikLink | `HuKV8L8SGjE.txt` |
| [Moog Grandmother Deep Dive - Daniel Fisher](https://www.youtube.com/watch?v=J5_fZUyj9jg) | Sweetwater | `J5_fZUyj9jg.txt` |
| [How to patch the Arp 2600 M with a Moog Grandmother](https://www.youtube.com/watch?v=JWYMWF0WL7o) | Stazma | `JWYMWF0WL7o.txt` |
| [Beatstep Pro meets 🤝 Moog Grandmother // CV sequencing tutorial](https://www.youtube.com/watch?v=Jr8PLQLkgQk) | Solarj | `Jr8PLQLkgQk.txt` |
| [Grandmother / Multi Trig](https://www.youtube.com/watch?v=KJSW6TGqP2w) | Moog Music | `KJSW6TGqP2w.txt` |
| [MOOG Grandmother & Subharmonicon // Semi - Modular patching TUTORIAL](https://www.youtube.com/watch?v=L946yzuqnUM) | Solarj | `L946yzuqnUM.txt` |
| [Moog Grandmother - Sync with Ableton Live](https://www.youtube.com/watch?v=LXiyp6mFY4A) | Brennan Galley | `LXiyp6mFY4A.txt` |
| [Moog Grandmother Synthesizer - SonicLAB Review](https://www.youtube.com/watch?v=LYsA52H-qgQ) | sonicstate | `LYsA52H-qgQ.txt` |
| [Grandmother / Envelope-Controlled Oscillator Sync](https://www.youtube.com/watch?v=LZDVV-4lZvg) | Moog Music | `LZDVV-4lZvg.txt` |
| [Moog Grandmother - hands-on](https://www.youtube.com/watch?v=MHd1s4zb5CQ) | MusicRadar Tech | `MHd1s4zb5CQ.txt` |
| [Moog Grandmother sequencer tip tutorial Legato staccato](https://www.youtube.com/watch?v=NlTzpFhZetM) | Disciplined Commotion | `NlTzpFhZetM.txt` |
| [Moog Grandmother synthesizer Tutorial Lesson 1: Overview](https://www.youtube.com/watch?v=Omv19RZbgu0) | EthanJamesMusic | `Omv19RZbgu0.txt` |
| [Matriarch vs. Grandmother // New Features in Moog Matriarch](https://www.youtube.com/watch?v=OwjAxXwGXWk) | loopop | `OwjAxXwGXWk.txt` |
| [Can your Grandmother be a Prodigy?](https://www.youtube.com/watch?v=PHNHGesyR5I) | Starsky Carr | `PHNHGesyR5I.txt` |
| [Grandmother / Using DFAM as Synced Mod Sequencer](https://www.youtube.com/watch?v=S1xvZPynY1I) | Moog Music | `S1xvZPynY1I.txt` |
| [Moog Grandmother meets Eurorack Modular (Part 2)](https://www.youtube.com/watch?v=TJYMEOEzU_U) | (channel not listed) | `TJYMEOEzU_U.txt` |
| [How To Master Modulation on the Moog Grandmother](https://www.youtube.com/watch?v=Tpak0VElIAw) | kleemannbeats | `Tpak0VElIAw.txt` |
| [Moog Grandmother Tutorial // Arpeggiator Explained](https://www.youtube.com/watch?v=UfFCkc0260M) | Ponchy | `UfFCkc0260M.txt` |
| [Moog Grandmother control with Ableton Live & MIDI. Tutorial](https://www.youtube.com/watch?v=VK3Vptn9hV4) | Anton Anru | `VK3Vptn9hV4.txt` |
| [The 3rd Oscillator Trick in 60 Seconds // Moog Grandmother](https://www.youtube.com/watch?v=VVtC8dbMARg) | Circuit Kisser | `VVtC8dbMARg.txt` |
| [One Minute Tutorial: Oscillator Calibration on Moog Grandmother and Moog Matriarch](https://www.youtube.com/watch?v=VvwOc1uxp4w) | Getsemani Music | `VvwOc1uxp4w.txt` |
| [Moog Grandmother Patch Tips / Amplitude Modulation](https://www.youtube.com/watch?v=WCbiYZAkDUE) | Collin Jones | `WCbiYZAkDUE.txt` |
| [5 Patches Every Moog Grandmother Owner Needs](https://www.youtube.com/watch?v=WNyEMWJfm3Y) | kleemannbeats | `WNyEMWJfm3Y.txt` |
| [Moog Matriarch vs Moog Grandmother - Daniel Fisher](https://www.youtube.com/watch?v=X-XancYyXY0) | (channel not listed) | `X-XancYyXY0.txt` |
| [Grandmother / How to Sync Mother-32 & DFAM](https://www.youtube.com/watch?v=YyVeym4wO8o) | (channel not listed) | `YyVeym4wO8o.txt` |
| [Moog Grandmother sound design tutorial: Lisa Bella Donna Patch book 2:  Advanced PWM Routing](https://www.youtube.com/watch?v=ZtgceU2DG0g) | EthanJamesMusic | `ZtgceU2DG0g.txt` |
| [Moog Grandmother & Matriarch Dark Discontinued - Let's Discuss Why, Price, And If Synth Looks Matter](https://www.youtube.com/watch?v=_0Ojd1Db0eo) | Ian Waugh | `_0Ojd1Db0eo.txt` |
| [Moog Grandmother - 5 Minutes with a Modern Classic!](https://www.youtube.com/watch?v=_uFYrJVwMFM) | sonicstate | `_uFYrJVwMFM.txt` (music only, no speech) |
| [Moog Grandmother Firmware Update Using a PC (Works for the Matriarch too!)](https://www.youtube.com/watch?v=adDPR7ueHEA) | Getsemani Music | `adDPR7ueHEA.txt` |
| [Moog Grandmother Semi-Modular Analog Synthesizer / Gear4music overview](https://www.youtube.com/watch?v=bVo9NP3LTP8) | (channel not listed) | `bVo9NP3LTP8.txt` |
| [15 Tricks on the Moog Grandmother](https://www.youtube.com/watch?v=cVOogHXW4FU) | kleemannbeats | `cVOogHXW4FU.txt` |
| [Unlocking Grandmother's Secrets: Review, ideas and tips for Moog's latest semi modular synth](https://www.youtube.com/watch?v=ciVigeCZiXA) | loopop | `ciVigeCZiXA.txt` |
| [Moog Grandmother Tuning and Modulation Issue](https://www.youtube.com/watch?v=cjBTu34EOpk) | Keith Slagerman | `cjBTu34EOpk.txt` |
| [Grandmother / Sequencer Basics](https://www.youtube.com/watch?v=dKTMyGeOh7s) | Moog Music | `dKTMyGeOh7s.txt` |
| [Grandmother / Less Muddy Reverb](https://www.youtube.com/watch?v=dTJL0DD2CMk) | Moog Music | `dTJL0DD2CMk.txt` |
| [How To Play Chords on the Moog Grandmother](https://www.youtube.com/watch?v=dpi1WJnuwaA) | kleemannbeats | `dpi1WJnuwaA.txt` |
| [TEARING APART A MOOG GRANDMOTHER ANALOG SYNTH](https://www.youtube.com/watch?v=e8iRrpgwZMI) | LOOK MUM NO COMPUTER | `e8iRrpgwZMI.txt` |
| [How To Calibrate Moog Grandmother](https://www.youtube.com/watch?v=eWOvGcl0pss) | Ponchy | `eWOvGcl0pss.txt` |
| [The Moog Grandmother can do Delay?!](https://www.youtube.com/watch?v=fL7DUopbe4w) | kleemannbeats | `fL7DUopbe4w.txt` |
| [Moog Grandmother / Pot Calibration](https://www.youtube.com/watch?v=fsuUEmAHekE) | inMusic Brands Support | `fsuUEmAHekE.txt` |
| [Grandmother / Creative Uses for the Sync Input](https://www.youtube.com/watch?v=g4X5Vx-__3M) | Moog Music | `g4X5Vx-__3M.txt` |
| [Moog Grandmother Review](https://www.youtube.com/watch?v=gh1TCKrT-kE) | once upon a synth | `gh1TCKrT-kE.txt` |
| [Moog Grandmother 101: Explained and Explored - 3. Oscillator 1](https://www.youtube.com/watch?v=gycQaFglJFc) | macProVideoDotCom | `gycQaFglJFc.txt` |
| [Moog Grandmother sound test and popup factory tour](https://www.youtube.com/watch?v=invAnODLOXA) | loopop | `invAnODLOXA.txt` |
| [5 Patching Concepts Every Moog Grandmother Owner Should Know](https://www.youtube.com/watch?v=jIeRMklOTU8) | kleemannbeats | `jIeRMklOTU8.txt` |
| [Grandmother & Mavis / Stereo Processing](https://www.youtube.com/watch?v=jhCq0st31eQ) | Moog Music | `jhCq0st31eQ.txt` |
| [MOOG Grandmother FIX for Notes Sticking Problem](https://www.youtube.com/watch?v=jxkKRBygbCg) | Valid Core | `jxkKRBygbCg.txt` |
| [All Semi-Modular Connections Explained (with examples) - Moog Grandmother](https://www.youtube.com/watch?v=k77NItmUD5U) | kleemannbeats | `k77NItmUD5U.txt` |
| [Why Your Moog Grandmother Sounds Thin (And How to Fix It)](https://www.youtube.com/watch?v=l0T7iocjEuU) | kleemannbeats | `l0T7iocjEuU.txt` |
| [I Turned the Moog Grandmother Into a Guitar Pedal](https://www.youtube.com/watch?v=lCxJ4cLqvGs) | kleemannbeats | `lCxJ4cLqvGs.txt` |
| [Moog Patching Tutorial: An Intro to Moog Grandmother Patching](https://www.youtube.com/watch?v=lbbeH3U-9mc) | Ponchy | `lbbeH3U-9mc.txt` |
| [How to Use the Moog Grandmother Sequencer](https://www.youtube.com/watch?v=lvcVvv6q3FA) | Ponchy | `lvcVvv6q3FA.txt` |
| [Moog Grandmother - How To Tune And Calibrate Your Grandmother Plus A WARNING!](https://www.youtube.com/watch?v=qPdtNzmypg8) | Ian Waugh | `qPdtNzmypg8.txt` |
| [Thoughts on the Moog Grandmother](https://www.youtube.com/watch?v=qgfW-Rw6t48) | Tim Shoebridge | `qgfW-Rw6t48.txt` |
| [My 7 Patch Tips for Moog Grandmother](https://www.youtube.com/watch?v=rB7rDnY-zcY) | once upon a synth | `rB7rDnY-zcY.txt` |
| [Swapping Moog Grandmothers internal spring reverb tank with one 100 metres away?](https://www.youtube.com/watch?v=rqzXBGqME-A) | LOOK MUM NO COMPUTER | `rqzXBGqME-A.txt` |
| [Grandmother / 2-Op Analog FM Synthesis](https://www.youtube.com/watch?v=srsNVodj860) | Moog Music | `srsNVodj860.txt` |
| [How to Play More Notes on the Moog Grandmother / Expand the Keyboard Range](https://www.youtube.com/watch?v=uO89qobpo4Q) | kleemannbeats | `uO89qobpo4Q.txt` |
| [Moog Grandmother LFO Explained](https://www.youtube.com/watch?v=unsXcI1EjbU) | Ponchy | `unsXcI1EjbU.txt` |
| [Moog Grandmother sound design tutorial: uses Sample and Hold](https://www.youtube.com/watch?v=v-eJqBbUBCI) | EthanJamesMusic | `v-eJqBbUBCI.txt` |
| [Colleen / Hidden in the Current / Grandmother Patch](https://www.youtube.com/watch?v=vhMLfTT8-xw) | Moog Music | `vhMLfTT8-xw.txt` |
| [Moog Grandmother Overview & Tour](https://www.youtube.com/watch?v=wonnyutbxyQ) | once upon a synth | `wonnyutbxyQ.txt` |
| [Grandmother / Building Sequences Live](https://www.youtube.com/watch?v=yomIbwRvJQc) | Moog Music | `yomIbwRvJQc.txt` |
| [Moog Grandmother sound design tutorial: Lisa Bella Donna Patch book 1:  Envelope to modulation rate](https://www.youtube.com/watch?v=z9y_iw_p7Kw) | EthanJamesMusic | `z9y_iw_p7Kw.txt` |
| [How I Build Any Sound on the Moog Grandmother From Scratch (Same 3 Steps Every Time)](https://www.youtube.com/watch?v=zWQORiL1Isw) | kleemannbeats | `zWQORiL1Isw.txt` |
| [More Moog Werkstatt being driven by a Moog Grandmother.](https://www.youtube.com/watch?v=zdIBE3OS1JE) | Peter Churchyard | `zdIBE3OS1JE.txt` |

## Forums
| Source | Read how | Used for |
|---|---|---|
| Moog forum (forum.moogmusic.com), 136 Grandmother threads 2018-2026, found with 13 forum searches (firmware, calibration, trigger, gate, multi trig, reverb, sequencer, tuning, cv, midi, 1.1.3, eurorack, clock) | every post read (Discourse JSON) | `[forum: moog ...]`: bugs per firmware, update failures, calibration reports, VCA AMT test (20030), internal pitch CV (21464), TRIGGER IN vs keys (20415), reverb faults, MIDI gotchas. No post is by an identifiable Moog staff account; support answers are relayed by users and marked so |
| Elektronauts "Moog Grandmother" thread https://www.elektronauts.com/t/moog-grandmother/56068 (747 posts, 701 retrievable) | every retrievable post read | `[forum: ek ...]`: 1.1.1 / 1.1.2 / 1.1.3 timeline, failed 1.1.3 installs, hardware faults, local-off quirk |
| Elektronauts site search (6 queries) | hit list read | nothing beyond the thread above |
| ModularGrid, Gearspace | WebSearch only (snippets) | nothing Grandmother-specific on CV/gate thresholds; Gearspace links pointed back to the Moog forum and Elektronauts |
| Reddit r/synthesizers, r/moog | blocked: reddit.com refuses scripted access, and WebSearch with site:reddit.com returned no Reddit pages | **gap** |
| Third-party editor marcora/grandmother-editor (`js/parameters.js`) | used in the draft | superseded by the official SysEx tables; kept as a pointer only |

## Corrections to the first draft
1. TRIGGER IN "fires above 2.3 V" was the Dark manual only; the standard manual says 1.2 V. Both now shown; the answer (Deluge 5 V V-trig works) stands.
2. RESET IN, CLOCK IN, SYNC IN, PWM IN, ENV OUT ranges differ between manuals; both now shown.
3. "PPQN default conflict (manual 2 vs editor 4)": not a conflict, 1.1.0 changed it 2 → 4.
4. "Clock output default: editor says Always": wrong, official default is "Only When Playing".
5. "Arp/Seq Keyed Timing Reset default On": official default is Off.
6. MIDI clock out default: Off from 1.1.0 (draft said unknown).
7. Multi Trig: draft took "v1.1.0" from a search snippet; confirmed in the notes, with Moog's own video saying 1.1.3 and the Reset Speed setting added in 1.1.3. The forum "multi trig does nothing at full sustain" report is explained by the 4 ms fast reset.
8. VCA AMT IN: the standard manual contradicts itself (multiplied / summed); a user test says multiplied.
9. Local Off: jack behaviour differs between manuals (draft gave only the Dark version).
10. Pitch bend range 0-12 is post-1.0.2; the 1.0.2 manual printed 1-12, though a March 2019 unit treated F0 as 0 and went silent [forum: moog 20292#8].
11. Envelope "Matriarch 2 ms to 10 s" aside removed.
12. "Firmware 1.3": no such release found; the files are 1.1.3.
13. CC 75 typo: present in both manuals, not a Dark typo.
14. Added CCs 14, 95, 106 and global groups 2.2-2.4, 3.1-3.2, 1.8-1.9.

## On the device (needs Alex at the synth; firmware version unknown)
Do these in order; none sends anything from the Mac.
1. **Firmware version:** HOLD + SYNC until SYNC blinks, then hold A#2 and press G#0; count PLAY / HOLD / TAP blinks [gs113 p.7]. **A#2 + F#0, one key to the left, resets all globals.** No blinks after two or three tries = probably older than 1.1.0 (one 1.1.3 unit showed nothing at first [forum: moog 21617#1, #3]). This decides rows 3-6.
2. Standard or Dark edition (panel colour), for which manual applies.
3. TRIGGER IN: does the Deluge gate (5 V) fire it; does a held gate hold sustain and release on gate off; does a held Grandmother key or MIDI note still hold the envelope with the cable in [forum: moog 20415#1].
4. Clock in/out PPQN defaults (2 or 4) and MIDI clock out default, if globals were never changed.
5. Local Off: do KB OUT / GATE OUT / KB VEL OUT stay live.
6. Multi Trig: present; does it apply to an external gate in TRIGGER IN.
7. KB RLS with an external gate in TRIGGER IN.
8. Glide with pitch coming only through PITCH IN.
9. PITCH IN tracking across 3-4 octaves from the Deluge CV (forum reports 10-15 cents per octave off).
10. Base pitch at power-on for external PITCH IN (which key is "zero").
11. VCA AMT IN in ENV mode: multiply or add (LFO tremolo depth with envelope at sustain).
12. CC 75 values for Osc 2 octave.
13. Legato glide combo: HOLD + GLIDE vs SHIFT + GLIDE; which button is "SHIFT" (creators say HOLD).
14. Does incoming MIDI velocity appear at KB VEL OUT.
15. TRIGGER IN at 12 V: do not test. Stay at 5 V.

## Pass 6 (Fable check, 2026-11-18)
Independent adversarial re-check by a second model; nothing was rewritten from scratch.

Checked:
- Re-fetched the May 2018 manual, July 2019 Version 2, Dark manual, v1.1.0 notes and v1.1.3 Global Settings from the URLs above (Wayback `id_` copies and cdn.korn.eu). MD5s matched the pass 2 copies byte for byte. Re-ran the 2018 vs 2019 sentence diff: only the sync "higher/lower" sentence, the pulse-wave "odd harmonics" sentence and the copyright page differ, as the table says. Dark page mapping (PDF = printed - 1 from page 7) confirmed on pages 9, 14, 22, 24, 31, 37, 41, 58.
- Every `[std]`, `[dark]`, `[rn110]`, `[gs113]`, `[deluge guide]` and `[src]` citation in driving-from-deluge.md, patch-bay.md, envelope-and-vca.md and midi-and-global-settings.md read on the cited page: all 41 jack ranges and impedances, both TRIGGER IN thresholds (1.2 V p.20 and p.41; 2.3 V dark p.22) and the 0 to +8 V range, RESET / CLOCK / SYNC / PWM / ON-OFF ranges, VCA AMT IN multiplied vs summed, groups 0-3 and every key combo, the rn110 p.9 key-column error for 3.2, all 48 SysEx parameters and defaults, the firmware update steps and troubleshooting text, the full CC table including CC 90 and CC 107/108/119 value tables, the sequencer erase warnings [std p.27, p.31, p.33], Local Off wording in all three documents, Deluge guidebook p.267-271 (0-10 V CV, 5 V / 12 V switch on the top surface near the rear, V-trig / S-trig text, gate 1 follows CV 1, gate 3 run and gate 4 clock, 5 V warning) and firmware v1.3.0 `flash_storage.cpp`, `cv_engine.cpp`, `cv/transpose.h`.
- About 40 claims in README, arp-and-seq and reverb-and-audio (RATE range, TAP behaviour, accent at KB VEL OUT, panic combo, octave transpose, legato glide combos, reverb and INSTRUMENT IN text, EURORACK OUT position, mixer distortion point, LFO range, filter range, specs).
- 36 video citations against transcripts (3pBYufb4088, KJSW6TGqP2w, DEabVlgjKlQ, 8gfde4S5DRY, fsuUEmAHekE, LXiyp6mFY4A, Jr8PLQLkgQk, qPdtNzmypg8, ciVigeCZiXA, zWQORiL1Isw, k77NItmUD5U, 7GM15i7BwbI, GHw-uiS_cyM, VvwOc1uxp4w, eWOvGcl0pss, adDPR7ueHEA, Ev8atRQNvqM, Anqe0nm6CBk, ENPPuo5jTCc, DlWIsSBE6Zo, 0GFqHZlC70w, _0Ojd1Db0eo, lCxJ4cLqvGs, Tpak0VElIAw, dTJL0DD2CMk, Dnal_BjpwU0, VVtC8dbMARg, yomIbwRvJQc, Hp_HF086ySE, 7D41hjQjpwg, gh1TCKrT-kE, uO89qobpo4Q, OwjAxXwGXWk, z9y_iw_p7Kw, rB7rDnY-zcY, ZtgceU2DG0g). All supported their claims; two were worded more strongly than the transcript (below).
- 9 Moog forum threads re-read via Discourse JSON: 20030, 20292, 20415, 20597, 21099, 21464, 21617, 22564, 23204. All matched.

Changed:
1. driving-from-deluge.md: loopop does not play the two oscillators separately himself; he says you can with more CV sources. Solarj scales the Beatstep Pro's velocity CV down to about 4 V before SYNC IN, citing long-term wear, not gates. cv_engine.cpp range widened to 283-304 (the 0 V clamp). "C0" octave name dropped; read it from the Deluge screen.
2. midi-and-global-settings.md and the on-device list: "no blinks = older than 1.1.0" softened; a 1.1.3 unit showed nothing on first tries [forum: moog 21617].
3. envelope-and-vca.md: the velocity range option is Global 1.5 from 1.1.0, not a 1.1.3 feature.
4. patch-bay.md row 35 and this file: KB VEL OUT range flagged as a manuals-vs-firmware-notes conflict.
5. arp-and-seq.md: panic and octave-reset share the three-button gesture.
6. README top rules: pitch bend range 0 on pre-1.1.0 firmware added, after re-reading forum 20292#8 (a March 2019 unit, two reflashes and a pot calibration to recover).

Dangerous-claim audit: TRIGGER IN (threshold, range, V-trig, 5 V not 12 V), every input range, the A#2 + F#0 reset vs A#2 + G#0 version combos, the firmware update sequence and the REC-while-stopped erase trap were all correct as written. No correction in this pass changes what Alex should or should not do at the synth, except the new pitch-bend-0 rule.

## Final gaps
- What 1.1.1 fixed (no official text found); 1.1.2 changes are second-hand.
- Envelope time ranges and the LFO's exact top rate (manual 1.3 kHz [std p.23]; Starsky Carr measured about 1.7 [video: GHw-uiS_cyM]) not confirmed.
- PITCH IN behaviour above +5 V and TRIGGER IN at 12 V: not documented.
- Reddit not read. ModularGrid and Gearspace only via search snippets.
- Meaning of the SysEx-only sequencer flags (Keyed Timing Reset, Delay Sequence Change, Sequence Latch Restart) not described by Moog.
