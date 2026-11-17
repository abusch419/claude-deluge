# Sources

Everything in this folder came from the sources below. Raw transcripts (97 videos, cleaned text, one line each) are in `docs/deluge-brain/transcripts/<id>.txt`. Re-pull with `~/dev/Crescendo/venv/bin/yt-dlp --skip-download --write-auto-subs --sub-langs en-orig` if needed (plain `en` often returns HTTP 429; `en-orig` works).

## Primary (highest trust)
| Source | Used for |
|---|---|
| Firmware source v1.3.0, `~/dev/deluge/fw-v1.3.0/src/deluge/` | `[src:]` citations: settings menu tree (gui/ui/menus.cpp:1895-1912), shortcut pad map (menus.cpp:1919-1937), screensaver + voice usage (menus.cpp:1051,1426-1458; l10n/english.json:463-468), audio output modes (processing/audio_output.h:32), global MIDI commands (definitions_cxx.hpp:584-598), record-to-arranger clears arrangement (gui/views/session_view.cpp:258-271) |
| Community docs site source bundled with v1.3.0: `~/dev/deluge/fw-v1.3.0/website/src/content/docs/` (version-matched copy of https://delugecommunity.com) | changelog `changelogs/CHANGELOG.mdx` `[cl]`; `features/community_features.mdx` `[cf]`; features/*.mdx (performance_view, midi_follow_mode, automation_view, audio_export, chord_keyboard, looping_in_grid_view, save_load_patterns, dx_synth, arpeggiator, midi_device_definition_files); reference/shortcuts.mdx, menu_hierarchies.mdx, tips_and_tricks.mdx (headings); manual/* (community port of the official manual) |
| GitHub releases, `gh release list/view -R SynthstromAudible/DelugeFirmware` (https://github.com/SynthstromAudible/DelugeFirmware/releases) | release dates; v1.3.0 headline notes |
| Repo history `~/dev/deluge/DelugeFirmware` (branch claude/newclip = v1.3.0 + 31 commits, HEAD 581a684c) | Alex's r-builds |
| Alex's KB: `../firmware/*.md`, `../firmware-notes.md`, `../../CLAUDE.md`, `../status.md` | device state, r-build commands, never-send list, MIDI thru fix, live lessons |
| Official Synthstrom guidebook 4.1 OLED PDF: on the card backup root `~/DelugeBackups/sd-2026-11-08/Deluge-Guidebook-4p1-OLED.pdf`; product/downloads https://synthstrom.com/product/deluge/ ; https://synthstrom.com/product/official-manual-oled-edition | text extracted read-only with pypdf (338 pages, spaces lost in extraction) to a session scratchpad. Second pass: all 232 procedure headings listed and the ones not already covered read in full (looping p.201-208, audio arming p.176, arranger/song sync p.165, multisample ranges p.187, line-in oscillator p.195, modulation/custom controls p.129-133, MIDI clock/nudge/magnitude/sync scaling/differentiation/MPE p.238-262, reverb sidechain p.228, automation copy p.69, scale detection p.51, refresh rate/pads p.281, USB host p.290). Cited as `[guide p.N]` with the printed page number. |
| `~/DelugeBackups/sd-2026-11-08/The_Unofficial_Deluge_Video_Manual.txt` | points to RSKT's series playlist https://www.youtube.com/watch?v=RfDnbN5VDdI&list=PLrIHpKJ98bAit7QCezdDLIGzmLJ1eYDRr |

- **Guidebook 4.0 (`~/Desktop/Deluge-Guidebook-4p0.pdf`, April 2022) compared 2026-11-17**: it is the same 338-page book as 4.1 OLED, written for the 7-segment display. A page-by-page text diff found 139 pages with changes and 214 of 3,080 sentences that are not in 4.1; the ones read are display wording (4-character labels such as `crea`, `coun`, `cant`, `dele`, numbered preset names like `KIT000`) and small edits. Alex's Deluge is OLED, so 4.1 stays the reference and nothing was added from 4.0.

### Pass 6 guidebook read status
Pass 10 (2026-11-14): every printed page 1-322 read word for word (all chapters incl. the community shortcut cheat sheet p.295-322, which describes official 4.1, not community firmware), seven parallel readers, each item checked for a 1.3.0 change in `~/dev/deluge/fw-v1.3.0` source/docs. Additions are the "Pass 10: guidebook" section of each topic file. Guide-vs-1.3.0 corrections made in place: gate 3 run / gate 4 clock with all gates reset to V-trig; S-trig voltage switch on the top surface near the rear; record quantize is song-relative; cable-depth modulation rules; Flash status menu = play cursor. Guide wrong for 1.3.0 (brain kept): resample folder is RESAMPLE, delete sample is Shift + SAVE and refuses files the current song uses, MPE auto-learn removed, program change and SysEx are recognised, count-in 1-4 bars, more than seven scales, clear arrangement is HORIZONTAL + BACK.

## Guidebook 4.1 page map (printed page; PDF page = printed + 6)
Overview 1 · Basic operation 11 · Sequencing 33 · Synthesizers 73 · Kits 107 · Modulation 117 · Song view 135 · Arranger view 153 (record from song view into arranger: p.167) · Audio 169 · Looping 199 · Effects 213 · MIDI 235 · CV 265 · System & general 275 · Community guide 295 · Index 323. Covers official firmware 4.1.0 only; community features are not in it.

## Forums and press (low trust, used for gotchas only)
| URL | Used for |
|---|---|
| https://www.elektronauts.com/t/synthstrom-audible-deluge-inc-open-source-development/29613?page=186 (May 2025, 1.3 beta era) | transpose combos (press-turn VERTICAL octave, Shift + press-turn semitone; master transpose moved to song view), root note via SCALE + audition, scale change affects all scale clips |
| https://www.elektronauts.com/t/synthstrom-audible-deluge-inc-open-source-development/29613 (search snippets, many pages) | context: Synthstrom recommends community firmware; warranty unaffected |
| https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide (via search snippet, not fetched) | fetched 2026-11-17: one community .bin for OLED + 7-seg; OLED needs latest bootloader (contact Synthstrom if logo does not animate); 7-seg with bootloader 0003-0005 or none must follow the precautions guide |
| https://synthstromaudible.github.io/DelugeFirmware (via search snippet) | community songs don't load on official firmware |
| https://ask.audio/articles/synthstrom-releases-deluge-13-update-whats-new-video | 403, not used |
| Synthstrom forum https://forums.synthstrom.com, r/synthstrom, r/DelugeUsers, Discord | searched; nothing 1.3-specific surfaced; not used (gap) |

## Videos (97 transcripts, 26 creators)
Special flags:
- **"The one Alex watched"**: [New Deluge 1.3 Community Firmware! My Favourite UI Features](https://www.youtube.com/watch?v=7n1SutbgmCc) (Bay Mud). Every feature in it is covered: audio clip player/sampler/looper modes (kits-and-samples.md), trim audio clip start + scrub (views, kits), horizontal menus + page buttons (views, synth-engine), layered shortcuts incl. compressor and stutter pads (synth-engine, settings-and-shortcuts), shortcut overlay (views), favourites + banks + colours + KEYBOARD pin (views), arranger play from held pad (views, shortcuts), voice usage (views, synth-engine), battery level (views, performance), screensaver (views, version-history), randomizer and MIDI device definitions mentioned (sequencing, midi). Also flagged by Alex: [loopop DELUGE 3 full walkthrough](https://www.youtube.com/watch?v=aBeeDwukpTs), [Simon Jakobsson making synths from scratch](https://www.youtube.com/watch?v=Z9s4UsW9vpo) (covered step by step in synth-engine.md), the RSKT Video Manual series (all 15 episodes pulled), [SynthDad CV and gates](https://www.youtube.com/watch?v=baNWSA69ock) (midi-cv-and-remote.md), [Alex's playlist](https://www.youtube.com/playlist?list=PLQvVnhG7o2yTabzBZM0Uz2pU4ep5aF31i) (all 11 Ron Cavagnaro videos now pulled: KnMBQccIP24, IBIPGdaVrDs and TR84StdwRrM came through via en-orig subtitles in the second pass).
- Searches used (yt-dlp ytsearch): "deluge community firmware", "synthstrom deluge 1.3/1.2/1.1 firmware", "deluge community firmware 1.0 amadeus", "deluge 1.3 derbyshire", "deluge performance view", "deluge grid view", "deluge arranger automation", "deluge midi follow", "deluge stem export", "deluge keyboard chord mode", "deluge tutorial", "deluge dx7", "deluge arpeggiator community", "deluge 1.3 arpeggiator", "deluge 1.3 lfo envelope", "deluge automation view", "deluge midi device definition", "deluge threshold recording", "deluge favourites browser" (no hits), "deluge wavetable tutorial", "deluge sampling tutorial", "deluge looping live", "rskt deluge video manual", "loopop synthstrom deluge", "Simon Jakobsson deluge"; RSKT channel uploads listed via its channel URL.
- No transcript available (no subtitles), used by title only: Synthstrom "Deluge - 1.3.0 Firmware Update" (SOr12Bh4tYg), Route749 "Deluge 1.3 synth patch from scratch" (ihuawIIQ2mY), The Free Radikal "Derbyshire CV2 Expression" (K6bhdCaG_nI), MyReasonToPlay Russian 1.3.0 review (kWG_KYLUsD8, skipped), Oakland Ghosts "Arranger Mode for Dummies" (7GyAUC9v6Gs), "Chords for Dummies" (U1duqjGFOpg), Easy Tiger "Arpeggio Tips" (P9e9Ftzu3_k), RSKT "Making complex beats" (jSXGYWC41tc).

### Tier 1: basics (how the Deluge works) (17)

| Video | Creator | Transcript |
|---|---|---|
| [Exploring Deluge Audio Clips!](https://www.youtube.com/watch?v=IvGtocOL0qs) | Free Beat | `IvGtocOL0qs.txt` |
| [Synthstrom Deluge Triplets View](https://www.youtube.com/watch?v=oh7uixHXWew) | Free Beat | `oh7uixHXWew.txt` |
| [The Synthstrom Deluge Isomorphic Keyboard is Awesome!](https://www.youtube.com/watch?v=xnxtueSoPOQ) | Free Beat | `xnxtueSoPOQ.txt` |
| [SYNTHESISER BASICS ON THE SYNTHSTROM DELUGE](https://www.youtube.com/watch?v=-ObZ4nY6agc) | MrWiggly | `-ObZ4nY6agc.txt` |
| [SYNTHSTROM DELUGE - SAMPLING BASICS](https://www.youtube.com/watch?v=7HK8_cKsAOY) | MrWiggly | `7HK8_cKsAOY.txt` |
| [Let's make some music with the Synthstrom Deluge - RSKT](https://www.youtube.com/watch?v=61_IFFxCJic) | RSKT - The Capable Musician | `61_IFFxCJic.txt` (music only, no speech) |
| [The Deluge Video Manual 01 - Overview](https://www.youtube.com/watch?v=RfDnbN5VDdI) | RSKT - The Capable Musician | `RfDnbN5VDdI.txt` |
| [The Deluge Video Manual 02 - Sequencer](https://www.youtube.com/watch?v=p3giyVHjiIw) | RSKT - The Capable Musician | `p3giyVHjiIw.txt` |
| [The Deluge Video Manual 03 - Song View](https://www.youtube.com/watch?v=aNBUDid9FiU) | RSKT - The Capable Musician | `aNBUDid9FiU.txt` |
| [The Deluge Video Manual 04 - Effects](https://www.youtube.com/watch?v=UHJwmLQbf0E) | RSKT - The Capable Musician | `UHJwmLQbf0E.txt` |
| [The Deluge Video Manual 05 - Keyboard & Scales](https://www.youtube.com/watch?v=SQRtzz7EKJY) | RSKT - The Capable Musician | `SQRtzz7EKJY.txt` |
| [The Deluge Video Manual 06 - Arranger View](https://www.youtube.com/watch?v=X0cVBUjX0c4) | RSKT - The Capable Musician | `X0cVBUjX0c4.txt` |
| [Why the Synthstrom Deluge is my favorite music making machine (Tutorial)](https://www.youtube.com/watch?v=thhT8aZT7eQ) | Simon Jakobsson | `thhT8aZT7eQ.txt` |
| [Deluge - Parameter Automation (Demo and Tutorial)](https://www.youtube.com/watch?v=k_xzvAN6Qzg) | Synthstrom Audible | `k_xzvAN6Qzg.txt` |
| [Synthstrom Deluge - Arrange mode from scratch](https://www.youtube.com/watch?v=uHQm8NfkYf4) | Trusty Patches | `uHQm8NfkYf4.txt` |
| [DELUGE 3: Full tutorial and workflow walkthrough](https://www.youtube.com/watch?v=aBeeDwukpTs) | loopop | `aBeeDwukpTs.txt` |
| [Synthstrom Deluge Review and 10 reasons why it's special](https://www.youtube.com/watch?v=MZtHX1dEgwg) | loopop | `MZtHX1dEgwg.txt` |

### Tier 2: focused deep-dives (synthesis, sampling, looping, MIDI/CV, workflow) (34)

| Video | Creator | Transcript |
|---|---|---|
| [How To Get MIDI From a Computer Onto The Deluge](https://www.youtube.com/watch?v=ttQjEc0mUtE) | Easy Tiger | `ttQjEc0mUtE.txt` |
| [The Synthstrom Deluge Has Wavetables Now!](https://www.youtube.com/watch?v=rGBRG9TUTWk) | Josh Is Making Music | `rGBRG9TUTWk.txt` |
| [The easiest way to upload stems to your Synthstrom Deluge [mac only]](https://www.youtube.com/watch?v=GxpPS_kQ960) | Michael Forrest | `GxpPS_kQ960.txt` |
| [My favorite arpeggiator trick with my Deluge & Jam with this effect](https://www.youtube.com/watch?v=OoAxBegsbbg) | Mike Z | `OoAxBegsbbg.txt` |
| [Isomorphic Chords: exploring the Deluge's keyboard](https://www.youtube.com/watch?v=vH12J-K8T9k) | Olivier Ozoux | `vH12J-K8T9k.txt` |
| [DELUGE WAVETABLE SYNTHESIS](https://www.youtube.com/watch?v=3M_LwDUKYt8) | Ollie Loops | `3M_LwDUKYt8.txt` |
| [Generating Grooves & Ideas on the Synthstrom Deluge - RSKT](https://www.youtube.com/watch?v=P1XtP77zClA) | RSKT - The Capable Musician | `P1XtP77zClA.txt` |
| [How to mix a finished track with the Synthstrom Deluge](https://www.youtube.com/watch?v=jAkylGafFqo) | RSKT - The Capable Musician | `jAkylGafFqo.txt` |
| [Live looping performance breakdown with the Synthstrom Deluge](https://www.youtube.com/watch?v=y9dxRvYyF48) | RSKT - The Capable Musician | `y9dxRvYyF48.txt` |
| [The Deluge Video Manual 07 - Sampling](https://www.youtube.com/watch?v=8LKPtX4o210) | RSKT - The Capable Musician | `8LKPtX4o210.txt` |
| [The Deluge Video Manual 08 - Audio & Looping](https://www.youtube.com/watch?v=JoLCEb-pv-A) | RSKT - The Capable Musician | `JoLCEb-pv-A.txt` |
| [The Deluge Video Manual 09 - Subtractive Synthesis](https://www.youtube.com/watch?v=pd1KYLvXVuE) | RSKT - The Capable Musician | `pd1KYLvXVuE.txt` |
| [The Deluge Video Manual 10 - FM Synthesis](https://www.youtube.com/watch?v=BykNmbJ6nG8) | RSKT - The Capable Musician | `BykNmbJ6nG8.txt` |
| [The Deluge Video Manual 11 - Ring Modulation](https://www.youtube.com/watch?v=-pujFVANOxY) | RSKT - The Capable Musician | `-pujFVANOxY.txt` |
| [The Deluge Video Manual 12 - Wavetable Synthesis](https://www.youtube.com/watch?v=oSLIhBLWnJM) | RSKT - The Capable Musician | `oSLIhBLWnJM.txt` |
| [The Deluge Video Manual 13 - Midi](https://www.youtube.com/watch?v=J6wCv4PXKNo) | RSKT - The Capable Musician | `J6wCv4PXKNo.txt` |
| [The Deluge Video Manual 14 - CV](https://www.youtube.com/watch?v=Cf509wo2GWg) | RSKT - The Capable Musician | `Cf509wo2GWg.txt` |
| [Multichannel MIDI on the Deluge for Fun and Profit](https://www.youtube.com/watch?v=50mt-7LorhQ) | Red Means Recording | `50mt-7LorhQ.txt` |
| [Automation In Arranger Mode (2.0) // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=EvJcnfoPGxU) | Ron Cavagnaro | `EvJcnfoPGxU.txt` |
| [Controlling Deluge From External Midi // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=gonDORY_rS0) | Ron Cavagnaro | `gonDORY_rS0.txt` |
| [Deluge Is Now an Advanced Glitch Effects Pedal / Automation Part 2 // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=RGRlln8OW1s) | Ron Cavagnaro | `RGRlln8OW1s.txt` |
| [Deluge Midi CC and Line in FX / Automation Part 3 // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=KR3xTCeQj0Y) | Ron Cavagnaro | `KR3xTCeQj0Y.txt` |
| [Record To Arranger (2.1)// Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=nkRGmWao0wE) | Ron Cavagnaro | `nkRGmWao0wE.txt` |
| [Wavetable Synthesis (4.0)  // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=Q3MSScjkkj0) | Ron Cavagnaro | `Q3MSScjkkj0.txt` |
| [A custom stutter effect on the Deluge using LFOs](https://www.youtube.com/watch?v=8nixFhgpAZ4) | Simon Jakobsson | `8nixFhgpAZ4.txt` |
| [Deluge Tutorial - Synthstrom Deluge for Guitarists](https://www.youtube.com/watch?v=e0uYA5MLdp0) | Simon Jakobsson | `e0uYA5MLdp0.txt` |
| [Deluge Wavetable synth (Firmware 4.0 tutorial)](https://www.youtube.com/watch?v=3tYMxQtrEic) | Simon Jakobsson | `3tYMxQtrEic.txt` |
| [Making VERY funky drum loops on the Deluge - Music making tutorial](https://www.youtube.com/watch?v=nfrIi6TLys0) | Simon Jakobsson | `nfrIi6TLys0.txt` |
| [Synthstrom Deluge - Making synths from scratch (Tutorial)](https://www.youtube.com/watch?v=Z9s4UsW9vpo) | Simon Jakobsson | `Z9s4UsW9vpo.txt` |
| [Who else wants these Deluge features?](https://www.youtube.com/watch?v=tP4tRwe8tew) | Simon Jakobsson | `tP4tRwe8tew.txt` |
| [Why generative sequencing on the Deluge is a big deal](https://www.youtube.com/watch?v=sJAac73T3Pc) | Simon Jakobsson | `sJAac73T3Pc.txt` |
| [Deluge and modular synths. Full tutorial and 5 quick tricks for CV and gates](https://www.youtube.com/watch?v=baNWSA69ock) | SynthDad | `baNWSA69ock.txt` |
| [The Deluge is a Looping Beast – Here’s Why! (Looper Series Ep.4)](https://www.youtube.com/watch?v=0o8omWxdk_E) | The Perfect Workflow | `0o8omWxdk_E.txt` |
| [Sound design and some crazy powerful features of the Synthstrom Deluge](https://www.youtube.com/watch?v=KQm-OxjSt5Y) | loopop | `KQm-OxjSt5Y.txt` |

### Tier 3: firmware release overviews (14)

| Video | Creator | Transcript |
|---|---|---|
| [Everything you need to know about the Deluge Community firmware](https://www.youtube.com/watch?v=XfGUyXBSFZM) | Bay Mud | `XfGUyXBSFZM.txt` |
| [New Deluge 1.3 Community Firmware! My Favourite UI Features](https://www.youtube.com/watch?v=7n1SutbgmCc) | Bay Mud | `7n1SutbgmCc.txt` |
| [New Deluge Community Firmware 1.1 Features! Mutable Reverb, Performance View, New Arp, Paste Gently](https://www.youtube.com/watch?v=gxnK2XJthYo) | Bay Mud | `gxnK2XJthYo.txt` |
| [New Deluge Community Firmware 1.2 Features! DX7, Audio Export, Velocity View #synthstromdeluge](https://www.youtube.com/watch?v=IiwvwLqUmq4) | Bay Mud | `IiwvwLqUmq4.txt` |
| [New Deluge Features! Some amazing "smaller" improvements from the #Deluge 1.0 community firmware](https://www.youtube.com/watch?v=w7V77KJp5VE) | Bay Mud | `w7V77KJp5VE.txt` |
| [Synthstrom Deluge / Exploring My Favorite New Features in the Latest Community Firmware](https://www.youtube.com/watch?v=pmDlRK_uzLE) | Mark Young | `pmDlRK_uzLE.txt` |
| [Deluge Community Firmware - The story so far + Beethoven Beta](https://www.youtube.com/watch?v=o1Qd8JCBEJ8) | RSKT - The Capable Musician | `o1Qd8JCBEJ8.txt` |
| [The Deluge Video Manual 15 - Amadeus](https://www.youtube.com/watch?v=fk2l-3OTRi4) | RSKT - The Capable Musician | `fk2l-3OTRi4.txt` |
| [The Synthstrom Deluge Just Got Even Better](https://www.youtube.com/watch?v=J8hibZYJhoY) | Red Means Recording | `J8hibZYJhoY.txt` |
| [Brief Look at a Few New Features / Deluge Open Source Firmware 1.0 // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=P6d6wghIYNA) | Ron Cavagnaro | `P6d6wghIYNA.txt` |
| [Re/Orientation Deluge c1.1 Firmware /// Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=rIPdeY7S2Kk) | Ron Cavagnaro | `rIPdeY7S2Kk.txt` |
| [Reading the c1.1 Deluge Firmware Changelist so You Don’t Have to // Synthstrom Deluge](https://www.youtube.com/watch?v=k_PtJMUhgh0) | Ron Cavagnaro | `k_PtJMUhgh0.txt` |
| [Synthstrom Deluge Review of Firmware 1.2 Top Features that unlock completely new functionality](https://www.youtube.com/watch?v=eJ0k9gYtznw) | loopop | `eJ0k9gYtznw.txt` |
| [a look at Deluge new Community Firmware (aka 'Chopin' )](https://www.youtube.com/watch?v=Jc2ntpQP1mc) | • Will's Witchcraft • | `Jc2ntpQP1mc.txt` |

### Tier 4: deep dives into single community-firmware features (22)

| Video | Creator | Transcript |
|---|---|---|
| [Grain FX / Deluge Firmware](https://www.youtube.com/watch?v=9W70SZYMKXo) | Alt | `9W70SZYMKXo.txt` (music only, no speech: covers nothing) |
| [MIDI Follow on the Synthstrom Deluge Is Your Best Friend When Working with External Synth Gear](https://www.youtube.com/watch?v=G424fN_hcsQ) | Bay Mud | `G424fN_hcsQ.txt` |
| [My First Sound from Scratch / Deluge Automation View](https://www.youtube.com/watch?v=IZ2tYS0CDfo) | DesDoesEverything | `IZ2tYS0CDfo.txt` |
| [Finally Checking out the Deluge Community Firmware Grid Mode](https://www.youtube.com/watch?v=8AePh07zH_c) | Free Beat | `8AePh07zH_c.txt` |
| [How to set up and use Yamaha DX7 synth patches on the Synthstrom Deluge!](https://www.youtube.com/watch?v=T0hJ3IyWAuE) | Oakland Ghosts | `T0hJ3IyWAuE.txt` |
| [The Deluge Now Has AUDIO STEM EXPORT and OMG!](https://www.youtube.com/watch?v=BcfFJ1XAQLk) | Oakland Ghosts | `BcfFJ1XAQLk.txt` |
| [1.2 New Chord Keyboard Chord Library Chord Memory // 1.2 Chopin Firmware Deluge Tutorial](https://www.youtube.com/watch?v=lBg1vCwBG0o) | Ron Cavagnaro | `lBg1vCwBG0o.txt` |
| [Deluge c1.1 Audio Clips Grid New Workflow // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=GQkwBQYBOyc) | Ron Cavagnaro | `GQkwBQYBOyc.txt` |
| [Deluge c1.1 Chord Memory & Arpeggiator // Deluge c1.1 Beethoven Firmware Tutorial](https://www.youtube.com/watch?v=VuAESUsW8bw) | Ron Cavagnaro | `VuAESUsW8bw.txt` |
| [Deluge c1.1 Midi Follow Basics // Deluge 1.1 Beethoven Firmware Tutorial](https://www.youtube.com/watch?v=avUcqCHGcUs) | Ron Cavagnaro | `avUcqCHGcUs.txt` |
| [Deluge c1.1 New Workflow Midi Follow Grid // Deluge 1.1 Beethoven Firmware Tutorial](https://www.youtube.com/watch?v=WKI__I8qBIU) | Ron Cavagnaro | `WKI__I8qBIU.txt` |
| [Deluge c1.1 Performance View Basics /// Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=YykJfzpjMIM) | Ron Cavagnaro | `YykJfzpjMIM.txt` |
| [Easier Step Sequencing Alt Playback Mode on Longer Clips //1.2 Firmware Deluge Tutorial](https://www.youtube.com/watch?v=hUF1IV93PvA) | Ron Cavagnaro | `hUF1IV93PvA.txt` |
| [Easy Live Recording With Chord Memory and Short Demo // 1.2 Chopin Firmware Deluge Tutorial](https://www.youtube.com/watch?v=WRPPImHKUEI) | Ron Cavagnaro | `WRPPImHKUEI.txt` |
| [Grid Mode – Beginner Basics // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=3LgkCNt-AhE) | Ron Cavagnaro | `3LgkCNt-AhE.txt` |
| [How to Auto Export Stems on Deluge and It’s So // 1.2 Chopin Firmware Deluge Tutorial](https://www.youtube.com/watch?v=yaHdBgO0kJ8) | Ron Cavagnaro | `yaHdBgO0kJ8.txt` |
| [New Grid Mode – a Comprehensive Look / Deluge Open Source Firmware 1.0 // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=WU07jmudBVQ) | Ron Cavagnaro | `WU07jmudBVQ.txt` |
| [New Sequencing in Velocity Mode and Seq Transpose // 1.2 Chopin Firmware Deluge Tutorial](https://www.youtube.com/watch?v=VKbAr3fZe5I) | Ron Cavagnaro | `VKbAr3fZe5I.txt` |
| [Using Revised User Scales Is Cool Because It’s //1.2 Firmware Deluge Tutorial](https://www.youtube.com/watch?v=hRVOVK1HCqc) | Ron Cavagnaro | `hRVOVK1HCqc.txt` |
| [What Are Song Macros and How They Work and Demo // 1.2 Chopin Firmware Deluge Tutorial](https://www.youtube.com/watch?v=JxBpF0DBMiE) | Ron Cavagnaro | `JxBpF0DBMiE.txt` |
| [Workflow 1.2 Grid Mode Audio Clips and Tempo Automation // 1.2 Chopin Firmware Deluge Tutorial](https://www.youtube.com/watch?v=wBb4Eganhpg) | Ron Cavagnaro | `wBb4Eganhpg.txt` |
| [Audio Looping in Grid View on Synthstrom Deluge Community Firmware c1.3.0 Derbyshire](https://www.youtube.com/watch?v=2Q_xrdaLnWQ) | Sean Good Vibes | `2Q_xrdaLnWQ.txt` |

### Tier 5: added in the second pass (10)

| Video | Creator | Transcript |
|---|---|---|
| [So I'm Reading the c1.3 Deluge Firmware Changelist so You Don't Have to](https://www.youtube.com/watch?v=U5nsEM77vLI) | Ron Cavagnaro | `U5nsEM77vLI.txt` |
| [So I'm Reading the c1.2 Deluge Firmware Changelist](https://www.youtube.com/watch?v=KnMBQccIP24) | Ron Cavagnaro | `KnMBQccIP24.txt` |
| [Route749 - Deluge v1.3 probability/arpeggiator/randomizer](https://www.youtube.com/watch?v=xvmyK0y9FMk) | Route749 | `xvmyK0y9FMk.txt` |
| [Live Performance - Synthstrom Deluge. 1.3 Firmware sneak peak](https://www.youtube.com/watch?v=pFkQP6SuMaM) | Chromatic Farmer | `pFkQP6SuMaM.txt` |
| [Deluge 1.3 Community Firmware Makes the OLED Display a Must-Have](https://www.youtube.com/watch?v=UrrIAe4feRI) | Bay Mud | `UrrIAe4feRI.txt` |
| [All the Gain Staging Options To Get Loud Volume Levels](https://www.youtube.com/watch?v=Bj8W_7SSB5c) | Bay Mud | `Bj8W_7SSB5c.txt` |
| [Sequencing tricks on the Synthstrom Deluge (Euclidean, different lengths, etc.)](https://www.youtube.com/watch?v=EWOhHb9-OlA) | Bay Mud | `EWOhHb9-OlA.txt` |
| [Firmware Updates (1.3) // Synthstrom Deluge Tutorial](https://www.youtube.com/watch?v=sxB4jr1tGLs) (official 1.3 from 2017, not community) | Ron Cavagnaro | `sxB4jr1tGLs.txt` |
| [How Turn Deluge to Your Dream Guitar Audio Loop Songwriting Box (1.2)](https://www.youtube.com/watch?v=IBIPGdaVrDs) | Ron Cavagnaro | `IBIPGdaVrDs.txt` (auto-subs stop when the music starts) |
| [Record Entire Songs Dawlike Audio (1.2)](https://www.youtube.com/watch?v=TR84StdwRrM) | Ron Cavagnaro | `TR84StdwRrM.txt` |

Second-pass searches (yt-dlp ytsearch15/20): "deluge arp 2.0", "deluge 1.3 kit arpeggiator", "deluge warbler", "deluge dimension effect", "deluge digital reverb", "deluge 1.3 grain", "deluge lfo 3 lfo 4", "deluge note editor row editor", "deluge save pattern", "deluge midi device definition", "deluge threshold recording", "deluge midi follow per track", "deluge 1.3 derbyshire tutorial", "deluge community 1.3 new features", "deluge 1.3 arpeggiator rhythm", "synthstrom deluge 1.3", "deluge c1.3", "deluge derbyshire", "deluge community firmware 1.3 arp", "deluge 1.3 new reverb", "deluge 1.3 lfo", "Route749 deluge", "deluge randomizer 1.3", "deluge kit arp", "deluge 1.3 beta". Result: no dedicated deep-dive video exists (as of 2026-11-14) for Warbler, Dimension, Digital reverb, new Grain, LFO3/4/ENV3/4, note/row editors, pattern save/load, MIDI device definitions, threshold recording or per-track MIDI Follow. Those stay covered from docs and source (fx-and-mixing.md "The 1.3 mod FX and reverb in detail" is source-backed). Only Route749 (xvmyK0y9FMk) demos Arp 2.0/randomizer; Ron's c1.3 changelist reading (U5nsEM77vLI) narrates every 1.3 item.

### Second-pass read status
- **Read end to end**: U5nsEM77vLI, KnMBQccIP24 (skimmed, it is the changelog read aloud), xvmyK0y9FMk, pFkQP6SuMaM, UrrIAe4feRI, Bj8W_7SSB5c, EWOhHb9-OlA, sxB4jr1tGLs, IBIPGdaVrDs, TR84StdwRrM, RSKT 01-08 and 13 (RfDnbN5VDdI, p3giyVHjiIw, aNBUDid9FiU, UHJwmLQbf0E, SQRtzz7EKJY, X0cVBUjX0c4, 8LKPtX4o210, JoLCEb-pv-A, J6wCv4PXKNo), Simon Jakobsson 8nixFhgpAZ4 and nfrIi6TLys0, loopop eJ0k9gYtznw, Bay Mud G424fN_hcsQ, Sean Good Vibes 2Q_xrdaLnWQ, 61_IFFxCJic and 9W70SZYMKXo (music only).
- **Scanned for every sentence with a control action** (hold/press/shift/tap + a button or view name; script in the session scratchpad): RSKT 09-12, 14, 15; loopop aBeeDwukpTs, KQm-OxjSt5Y, MZtHX1dEgwg; Simon e0uYA5MLdp0, sJAac73T3Pc, tP4tRwe8tew, thhT8aZT7eQ, 3tYMxQtrEic; all Ron Cavagnaro tutorials; Free Beat, MrWiggly, Easy Tiger, Josh, Michael Forrest, Mike Z, Olivier Ozoux, Ollie Loops, Red Means Recording, SynthDad, The Perfect Workflow, Bay Mud 1.0/1.1/1.2 overviews, Mark Young, Will's Witchcraft, DesDoesEverything, Oakland Ghosts, Trusty Patches, Synthstrom k_xzvAN6Qzg, RSKT P1XtP77zClA / jAkylGafFqo / y9dxRvYyF48 / o1Qd8JCBEJ8.
- **Third pass (2026-11-14)**: read end to end: RSKT 09 pd1KYLvXVuE, 10 BykNmbJ6nG8, 11 -pujFVANOxY, 12 oSLIhBLWnJM, 14 Cf509wo2GWg, 15 fk2l-3OTRi4. Every other previously scanned transcript (57) went through a novelty pass: each ~400-character chunk that has a control word and two or more words not yet in the brain was read (script `novel.py` in the session scratchpad, top chunks per video). Findings are in the "Third pass" section of each topic file. Not literally read word for word: the 57 novelty-scanned videos; most of their content was already mined in passes 1-2, and the novelty pass surfaced only a few new facts per video.
- **Pass 10 (2026-11-14): every remaining transcript read word for word.** All 65 videos not in the lists above (the 57 novelty-scanned ones plus the rest, including 7n1SutbgmCc) were read start to end by eight parallel readers; their additions are the "Pass 10" section of each topic file, with era per item. Contradictions found were checked in the v1.3.0 source and fixed in place: note repeat is hold note + press-turn VERTICAL; Shift + press HORIZONTAL zooms out before it doubles; keyboard Shift + turn HORIZONTAL is row step (not offset); automation interpolation is Shift + interpolation pad (plain SELECT opens the sound menu); unison max is 8; single-cycle files go to the wavetable engine first; c1.0 Grain CPU note marked era-only. Left unverified (official-era video disagreements): recording into a NONE kit row, fixed-length clip recording stop vs loop, arm-state gesture (VU meter entry since settled: community_features.mdx:672-681), DX7 setting label.
- **Covered in the first pass in detail, not re-read**: 7n1SutbgmCc (the one Alex watched), Z9s4UsW9vpo (Simon's synth-from-scratch).
- Thin yield from the scan (few action sentences): XfGUyXBSFZM (Q&A about firmware, first 6 KB read), IZ2tYS0CDfo, pmDlRK_uzLE, vH12J-K8T9k.

### Pass 4 searches and PRs
- YouTube (2026-11-14, yt-dlp ytsearch8): "deluge 1.3 arpégiateur", "deluge firmware 1.3 deutsch", "deluge 1.3 español", "deluge 1.3 日本語", "synthstrom deluge kit arpeggiator 1.3", "deluge note row editor iterance", "deluge 1.3 dimension chorus warbler", "deluge midi follow track channels 1.3", "deluge 1.3 threshold record", "deluge c1.3 tutorial". New and pulled: MyReasonToPlay "Новый Интерфейс Deluge" (AsiUoHD9Lzk, Russian, 2026-03-26: horizontal menus, double press for LFO3/4 and ENV3/4, MIDI device catalog, USB screen mirror and web preset editor apps) `AsiUoHD9Lzk.ru.txt`; Easy Tiger "Sync Scaling" (KECtG_niIA8) `KECtG_niIA8.txt`. Still no deep dive for kit arp, Dimension, Warbler, Digital reverb, threshold recording or per-track Follow.
- PRs read (description): #1467 arp rhythms, #2712 warble, #2751 custom iterance, #2808 threshold recording, #2815 grain rework, #2823 device definitions, #2873 stereo warble, #2882 dimension, #2985 kit-row chord type, #3277 digital reverb, #3279 ENV3/4, #3352 patterns, #3388 kit arp, #3760 second-layer mod-source shortcuts, #4131/#4178 row editor, #4526 per-track Follow, #4844 first/last iterance. All checked with `git tag --contains` to be in v1.3.0-rc. Post-release (main only): #5229 threshold OLED UI, #5296 envelope curves.

## Coverage table: release x headline feature x source found
D = community doc/changelog, S = firmware source checked, V = video transcript.
| Release | Feature | Docs/source | Videos |
|---|---|---|---|
| 1.0 | Grid view | D cf §4.1.5 | V WU07jmudBVQ, 3LgkCNt-AhE, 8AePh07zH_c |
| 1.0 | Automation view | D automation_view.mdx | V k_xzvAN6Qzg, IZ2tYS0CDfo, RGRlln8OW1s, KR3xTCeQj0Y |
| 1.0 | New filters, wavefold, stereo chorus, grain | D cl | V w7V77KJp5VE, fk2l-3OTRi4 (old grain ranges); 9W70SZYMKXo is music only |
| 1.0 | Drum keyboard, in-key layout | D cl | V xnxtueSoPOQ, vH12J-K8T9k, SQRtzz7EKJY |
| 1.0 | Master compressor | D cf §4.1.1 | none transcribed (aL5b1ApofH8 found, title only) |
| 1.0 | Overview | D cl | V fk2l-3OTRi4 (RSKT 15 Amadeus), P6d6wghIYNA, w7V77KJp5VE |
| 1.1 | Performance view | D performance_view.mdx | V YykJfzpjMIM, gxnK2XJthYo, pmDlRK_uzLE |
| 1.1 | MIDI Follow | D midi_follow_mode.mdx | V avUcqCHGcUs, WKI__I8qBIU, G424fN_hcsQ |
| 1.1 | Arp redesign + chord memory sidebar | D arpeggiator.mdx, cf §4.4.1.5 | V VuAESUsW8bw, OoAxBegsbbg |
| 1.1 | Mutable reverb, compressors | D cl | V gxnK2XJthYo |
| 1.1 | Grid audio clip workflow | D looping_in_grid_view.mdx | V GQkwBQYBOyc |
| 1.1 | Overview | D cl | V k_PtJMUhgh0, rIPdeY7S2Kk, o1Qd8JCBEJ8 |
| 1.2 | DX7 | D dx_synth.mdx | V T0hJ3IyWAuE, IiwvwLqUmq4 |
| 1.2 | Audio export / stems | D audio_export.mdx | V yaHdBgO0kJ8, BcfFJ1XAQLk, IiwvwLqUmq4 |
| 1.2 | Velocity view | D cl | V VKbAr3fZe5I, IiwvwLqUmq4 |
| 1.2 | Chord keyboard / library | D chord_keyboard.mdx | V lBg1vCwBG0o, WRPPImHKUEI |
| 1.2 | Song macros | D cf §4.1.9 | V JxBpF0DBMiE |
| 1.2 | User scales | D cl | V hRVOVK1HCqc |
| 1.2 | Track recording, grid overdub, tempo automation | D cl | V wBb4Eganhpg, IBIPGdaVrDs, TR84StdwRrM |
| 1.2 | Alt playback start | D cf §5 | V hUF1IV93PvA |
| 1.2 | Overview | D cl, gh | V Jc2ntpQP1mc, IiwvwLqUmq4, KnMBQccIP24 (eJ0k9gYtznw is official 1.2 from 2018) |
| 1.3 | Audio clip modes, trim start | D cl, S audio_output.h:32 | V 7n1SutbgmCc, 2Q_xrdaLnWQ, pFkQP6SuMaM |
| 1.3 | Horizontal menus, layered shortcuts, overlay, favourites | D cl, cf §2 | V 7n1SutbgmCc |
| 1.3 | Voice usage, screensaver | S menus.cpp (not in changelog) | V 7n1SutbgmCc |
| 1.3 | Grid loop/layer pads with modes | D looping_in_grid_view.mdx | V 2Q_xrdaLnWQ |
| 1.3 | LFO3/4, ENV3/4, warble, patch polarity | D cl, cf §4.2.6; S definitions_cxx.hpp:386-405, sound.cpp:165-207; PR #2712 #3279 #3760 | V 7n1SutbgmCc, U5nsEM77vLI (narration only); no deep-dive exists (searched twice) |
| 1.3 | Arp 2.0, kit arp, randomizer | D arpeggiator.mdx, cl; S gui/ui/menus.cpp:248-449, arpeggiator.cpp:1990-2027; PR #3388 #2985 #1467 | V xvmyK0y9FMk (arp + randomizer demo), U5nsEM77vLI; kit arp: none |
| 1.3 | Warbler, Dimension, Digital reverb, new Grain | D cl, cf §4.2.3-4.2.5; S dsp/reverb/digital.hpp, gui/menu_item/reverb/*.h, mod_fx/*.h, l10n/english.json:648-653 | V U5nsEM77vLI (narration only); no demo video exists |
| 1.3 | Note/row editors, custom iterance | D note_noterow_editor.mdx, cl; S menus.cpp:1583-1677, iterance.cpp; PR #2751 #4131 #4178 #4844 | V U5nsEM77vLI (narration), xvmyK0y9FMk (iterance/probability use); no editor demo |
| 1.3 | Save/load patterns | D save_load_patterns.mdx | V U5nsEM77vLI (narration only); no demo |
| 1.3 | MIDI device definitions, per-track MIDI Follow | D midi_device_definition_files.mdx, cl; S midi_follow.cpp:74-503, menus.cpp:1066-1145; PR #2823 #4526; V AsiUoHD9Lzk (ru, device catalog) | V U5nsEM77vLI (narration incl. CC 89/90); G424fN_hcsQ for c1.2 Follow basics; no 1.3 demo |
| 1.3 | Threshold recording, tempo automation in arranger | D cl; S menus.cpp:1015-1041, sample_recorder.cpp:321-336; PR #2808 | V U5nsEM77vLI (narration only); no demo |
| 1.3 | Overview | gh release v1.3.0 | V 7n1SutbgmCc, U5nsEM77vLI, UrrIAe4feRI (OLED), pFkQP6SuMaM (live-audio rig on 1.3 beta); SOr12Bh4tYg no subs |
| Official | Song/arranger/sequencer/sampling/synth/FX/MIDI/CV basics | D manual/* | V RSKT 01-14, aBeeDwukpTs, MZtHX1dEgwg, MrWiggly, Rezzonator (titles), Free Beat |
| Official | Wavetable (4.0) | D docs/menus/oscillator | V 3tYMxQtrEic, oSLIhBLWnJM, Q3MSScjkkj0, 3M_LwDUKYt8, rGBRG9TUTWk |
| Official | CV/gate | D manual/engines/cv_gate_engine.mdx; S gui/menu_item/cv/volts.h, gate/ | V baNWSA69ock, Cf509wo2GWg |
| Official | Looping, arming, overdubs, footswitch | guide p.176, 201-208 | V JoLCEb-pv-A, 2Q_xrdaLnWQ, nfrIi6TLys0 |
| Official | Clock follow/lead, nudge, tempo magnitude, sync scaling, USB host | guide p.242-252, 290 | V J6wCv4PXKNo |
| Official | Gain staging / master compressor | cf §4.1.1 | V Bj8W_7SSB5c |

## Cited by title only (found in search, no transcript pulled or available)
73e2O0QBbSU RSKT live looping performance · 76h5l1jcfp8 Ron Cavagnaro Multisamples (2.1) · C8DuDL4wPg0 Simon Jakobsson voice drum slicing · YDSA1AobDA4 Oakland Ghosts Synths for Dummies · bNX4QzWAwSE The Free Radikal DX7 presets · ba7aql0c4Wk euclidean melodies · ko5woAo1xkM Sean Good Vibes row-view looping c1.3 (still no subtitles) · siogBb_KIbw Nicholas Darde live looping 1.2 · tccByO_vTW4 Bay Mud mix via Reaper · xiBfueT6Xcs Ron Cavagnaro fat synth. Facts attributed to these are only what the title says; treat as pointers.

## Final gaps (after pass 10, 2026-11-14)
- **Fact-check (pass 10, 2026-11-14)**: every brain file was checked claim by claim by an unprimed reviewer against source, docs, transcripts and guide (about 1,600 claims), and fixes were re-verified by a second agent before editing; then one newcomer read of all files. Fixed: kit MIDI channel off-by-one (XML is 0-15), instant solo, note repeat, automation ramp knobs and clear/shift defaults, DX7 as osc type, ping-pong knob, decimation on CUSTOM 2/3, MIDI Follow kit root 36, unison max 8, swing interval in SONG menu, stutter never latches, r10 build, plus about 150 citations and duplicates. Left: about 26 near-duplicates across files that carry different era/detail (kept on purpose); the 17 `[unverified]` tags were all resolved in pass 11 (below).
- **Transcripts**: all 97 read word for word (pass 3 for RSKT 09-12/14/15, pass 2 and pass 10 for the rest; Z9s4UsW9vpo covered step by step in pass 1).
- **Guidebook**: all chapters read cover to cover (pass 10). Many guide-only items are official-4.1 statements not separately checked in 1.3.0 source; they carry `[guide p.N]` only.
- **Videos**: no demo exists (searched in English, French, German, Spanish, Japanese, Russian) for kit arp, Digital reverb, threshold recording, per-track MIDI Follow, pattern save/load. Pass 11: Z7xnkfJrVwY (Bay Mud 1.3 beta jam) now has en-CA subtitles and shows Warbler, Dimension (automated depth), Mutable reverb HPF/LPF, LFO3 to pan, 4 OLED params per screen; ko5woAo1xkM and C8DuDL4wPg0 auto-captions saved; ba7aql0c4Wk captions are music only. ihuawIIQ2mY and SOr12Bh4tYg still have no captions in any language (yt-dlp, 2026-11-17).
- **Community**: Reddit JSON endpoints 403; no 1.3-specific Reddit or Synthstrom-forum threads found; Discord not reachable.
- **On the device**: answered 2026-11-17, see device-checks.md: the r-build (r15, 1.3.0-dev-8db70422); saturation at kit level (not available; per-drum yes); CC 120/123 (do not silence held notes, note-offs do); MIDI Follow CCs record as automation (yes, when record is on, the clip is armed and active, no count-in). Still open: per-track MIDI Follow track numbering with clips that have no active clip (needs a settings change Alex reserves for himself); which cable/adapter works for USB host on the type-B port (physical).
- **Pass 11 (2026-11-17)**: PRs #4708 (c8a9dc6), #4526 (0b70de9), #2808 (2391ac9) are all ancestors of tag v1.3.0 (`git merge-base --is-ancestor` after `git fetch --unshallow`), so every claim that they ship in 1.3.0 stands. Update-guide wiki fetched.
- **KB corrections outside this folder**: none left. `docs/status.md:47` now says guard.py only sends CC 120/123 and does not load a safe song (the earlier firmware/README.md 1.1.1 note has since been fixed upstream: it now says 1.3.0).
