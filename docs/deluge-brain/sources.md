# Sources

Everything in this folder came from the sources below. Raw transcripts (87 videos, cleaned text) are in the scratchpad: `/private/tmp/claude-501/-Users-alexandereversbusch-dev-centcom/149d2ac8-52e0-45a8-a1ee-eeb8a0e3b7a2/scratchpad/clean/<id>.txt` (VTTs in `.../scratchpad/transcripts/`). Scratchpad is session-temporary: re-pull with yt-dlp if needed.

## Primary (highest trust)
| Source | Used for |
|---|---|
| Firmware source v1.3.0, `~/dev/deluge/fw-v1.3.0/src/deluge/` | `[src:]` citations: settings menu tree (gui/ui/menus.cpp:1895-1912), shortcut pad map (menus.cpp:1919-1937), screensaver + voice usage (menus.cpp:1051,1426-1458; l10n/english.json:463-468), audio output modes (processing/audio_output.h:32), global MIDI commands (definitions_cxx.hpp:584-598), record-to-arranger clears arrangement (gui/views/session_view.cpp:258-271) |
| Community docs site source bundled with v1.3.0: `~/dev/deluge/fw-v1.3.0/website/src/content/docs/` (version-matched copy of https://delugecommunity.com) | changelog `changelogs/CHANGELOG.mdx` `[cl]`; `features/community_features.mdx` `[cf]`; features/*.mdx (performance_view, midi_follow_mode, automation_view, audio_export, chord_keyboard, looping_in_grid_view, save_load_patterns, dx_synth, arpeggiator, midi_device_definition_files); reference/shortcuts.mdx, menu_hierarchies.mdx, tips_and_tricks.mdx (headings); manual/* (community port of the official manual) |
| GitHub releases, `gh release list/view -R SynthstromAudible/DelugeFirmware` (https://github.com/SynthstromAudible/DelugeFirmware/releases) | release dates; v1.3.0 headline notes |
| Repo history `~/dev/deluge/DelugeFirmware` (branch claude/newclip = v1.3.0 + 31 commits, HEAD 581a684c) | Alex's r-builds |
| Alex's KB: `../firmware/*.md`, `../firmware-notes.md`, `../../CLAUDE.md`, `../status.md` | device state, r-build commands, never-send list, MIDI thru fix, live lessons |
| Official Synthstrom guidebook 4.1 OLED PDF: on the card backup root `~/DelugeBackups/sd-2026-11-08/Deluge-Guidebook-4p1-OLED.pdf`; product/downloads https://synthstrom.com/product/deluge/ ; https://synthstrom.com/product/official-manual-oled-edition | text extracted read-only with pypdf (338 pages) to the scratchpad `manual/guide.txt`; contents page read and record-to-arranger cross-checked (guide p.167, PDF p.173). Most official-manual facts still come from the community port under website/.../manual/ [gap: guide not read in depth] |
| `~/DelugeBackups/sd-2026-11-08/The_Unofficial_Deluge_Video_Manual.txt` | points to RSKT's series playlist https://www.youtube.com/watch?v=RfDnbN5VDdI&list=PLrIHpKJ98bAit7QCezdDLIGzmLJ1eYDRr |

## Guidebook 4.1 page map (printed page; PDF page = printed + 6)
Overview 1 · Basic operation 11 · Sequencing 33 · Synthesizers 73 · Kits 107 · Modulation 117 · Song view 135 · Arranger view 153 (record from song view into arranger: p.167) · Audio 169 · Looping 199 · Effects 213 · MIDI 235 · CV 265 · System & general 275 · Community guide 295 · Index 323. Covers official firmware 4.1.0 only; community features are not in it.

## Forums and press (low trust, used for gotchas only)
| URL | Used for |
|---|---|
| https://www.elektronauts.com/t/synthstrom-audible-deluge-inc-open-source-development/29613?page=186 (May 2025, 1.3 beta era) | transpose combos (press-turn VERTICAL octave, Shift + press-turn semitone; master transpose moved to song view), root note via SCALE + audition, scale change affects all scale clips |
| https://www.elektronauts.com/t/synthstrom-audible-deluge-inc-open-source-development/29613 (search snippets, many pages) | context: Synthstrom recommends community firmware; warranty unaffected |
| https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide (via search snippet, not fetched) | one .bin for OLED + 7-seg; bootloader hint [unverified] |
| https://synthstromaudible.github.io/DelugeFirmware (via search snippet) | community songs don't load on official firmware |
| https://ask.audio/articles/synthstrom-releases-deluge-13-update-whats-new-video | 403, not used |
| Synthstrom forum https://forums.synthstrom.com, r/synthstrom, r/DelugeUsers, Discord | searched; nothing 1.3-specific surfaced; not used (gap) |

## Videos (87 transcripts, 24 creators)
Special flags:
- **"The one Alex watched"**: [New Deluge 1.3 Community Firmware! My Favourite UI Features](https://www.youtube.com/watch?v=7n1SutbgmCc) (Bay Mud). Every feature in it is covered: audio clip player/sampler/looper modes (kits-and-samples.md), trim audio clip start + scrub (views, kits), horizontal menus + page buttons (views, synth-engine), layered shortcuts incl. compressor and stutter pads (synth-engine, settings-and-shortcuts), shortcut overlay (views), favourites + banks + colours + KEYBOARD pin (views), arranger play from held pad (views, shortcuts), voice usage (views, synth-engine), battery level (views, performance), screensaver (views, version-history), randomizer and MIDI device definitions mentioned (sequencing, midi). Also flagged by Alex: [loopop DELUGE 3 full walkthrough](https://www.youtube.com/watch?v=aBeeDwukpTs), [Simon Jakobsson making synths from scratch](https://www.youtube.com/watch?v=Z9s4UsW9vpo) (covered step by step in synth-engine.md), the RSKT Video Manual series (all 15 episodes pulled), [SynthDad CV and gates](https://www.youtube.com/watch?v=baNWSA69ock) (midi-cv-and-remote.md), [Alex's playlist](https://www.youtube.com/playlist?list=PLQvVnhG7o2yTabzBZM0Uz2pU4ep5aF31i) (10 of 11 Ron Cavagnaro 1.2 videos pulled; KnMBQccIP24 has no subtitles).
- Searches used (yt-dlp ytsearch): "deluge community firmware", "synthstrom deluge 1.3/1.2/1.1 firmware", "deluge community firmware 1.0 amadeus", "deluge 1.3 derbyshire", "deluge performance view", "deluge grid view", "deluge arranger automation", "deluge midi follow", "deluge stem export", "deluge keyboard chord mode", "deluge tutorial", "deluge dx7", "deluge arpeggiator community", "deluge 1.3 arpeggiator", "deluge 1.3 lfo envelope", "deluge automation view", "deluge midi device definition", "deluge threshold recording", "deluge favourites browser" (no hits), "deluge wavetable tutorial", "deluge sampling tutorial", "deluge looping live", "rskt deluge video manual", "loopop synthstrom deluge", "Simon Jakobsson deluge"; RSKT channel uploads listed via its channel URL.
- No transcript available (no subtitles), used by title only: Bay Mud "Deluge 1.3 Community Firmware Makes the OLED Display a Must-Have" (UrrIAe4feRI), Ron Cavagnaro "Reading the c1.3 changelist" (U5nsEM77vLI) and "c1.2 changelist" (KnMBQccIP24), Synthstrom "Deluge - 1.3.0 Firmware Update" (SOr12Bh4tYg), Sean Good Vibes "Audio Looping in Row View c1.3.0" (ko5woAo1xkM), Bay Mud "1.3 Beta Jam" (Z7xnkfJrVwY), Oakland Ghosts "Arranger Mode for Dummies" (7GyAUC9v6Gs), "Chords for Dummies" (U1duqjGFOpg), Easy Tiger "Arpeggio Tips" (P9e9Ftzu3_k), RSKT "Making complex beats" (jSXGYWC41tc).

### Tier 1: basics (how the Deluge works) (17)

| Video | Creator | Transcript |
|---|---|---|
| [Exploring Deluge Audio Clips!](https://www.youtube.com/watch?v=IvGtocOL0qs) | Free Beat | `IvGtocOL0qs.txt` |
| [Synthstrom Deluge Triplets View](https://www.youtube.com/watch?v=oh7uixHXWew) | Free Beat | `oh7uixHXWew.txt` |
| [The Synthstrom Deluge Isomorphic Keyboard is Awesome!](https://www.youtube.com/watch?v=xnxtueSoPOQ) | Free Beat | `xnxtueSoPOQ.txt` |
| [SYNTHESISER BASICS ON THE SYNTHSTROM DELUGE](https://www.youtube.com/watch?v=-ObZ4nY6agc) | MrWiggly | `-ObZ4nY6agc.txt` |
| [SYNTHSTROM DELUGE - SAMPLING BASICS](https://www.youtube.com/watch?v=7HK8_cKsAOY) | MrWiggly | `7HK8_cKsAOY.txt` |
| [Let's make some music with the Synthstrom Deluge - RSKT](https://www.youtube.com/watch?v=61_IFFxCJic) | RSKT - The Capable Musician | `61_IFFxCJic.txt` |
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
| [Grain FX / Deluge Firmware](https://www.youtube.com/watch?v=9W70SZYMKXo) | Alt | `9W70SZYMKXo.txt` |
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

## Coverage table: release x headline feature x source found
D = community doc/changelog, S = firmware source checked, V = video transcript.
| Release | Feature | Docs/source | Videos |
|---|---|---|---|
| 1.0 | Grid view | D cf §4.1.5 | V WU07jmudBVQ, 3LgkCNt-AhE, 8AePh07zH_c |
| 1.0 | Automation view | D automation_view.mdx | V k_xzvAN6Qzg, IZ2tYS0CDfo, RGRlln8OW1s, KR3xTCeQj0Y |
| 1.0 | New filters, wavefold, stereo chorus, grain | D cl | V 9W70SZYMKXo (grain), w7V77KJp5VE |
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
| 1.2 | Track recording, grid overdub, tempo automation | D cl | V wBb4Eganhpg, IBIPGdaVrDs (title), TR84StdwRrM (title) |
| 1.2 | Alt playback start | D cf §5 | V hUF1IV93PvA |
| 1.2 | Overview | D cl, gh | V eJ0k9gYtznw, Jc2ntpQP1mc, IiwvwLqUmq4 (KnMBQccIP24 no subs) |
| 1.3 | Audio clip modes, trim start | D cl, S audio_output.h:32 | V 7n1SutbgmCc, 2Q_xrdaLnWQ |
| 1.3 | Horizontal menus, layered shortcuts, overlay, favourites | D cl, cf §2 | V 7n1SutbgmCc |
| 1.3 | Voice usage, screensaver | S menus.cpp (not in changelog) | V 7n1SutbgmCc |
| 1.3 | Grid loop/layer pads with modes | D looping_in_grid_view.mdx | V 2Q_xrdaLnWQ |
| 1.3 | LFO3/4, ENV3/4, warble, patch polarity | D cl | V 7n1SutbgmCc (mention only); no deep-dive found |
| 1.3 | Arp 2.0, kit arp, randomizer | D arpeggiator.mdx, cl | none transcribed (gap) |
| 1.3 | Warbler, Dimension, Digital reverb, new Grain | D cl | none (gap) |
| 1.3 | Note/row editors, custom iterance | D note_noterow_editor.mdx, cl | forum p186 only (gap) |
| 1.3 | Save/load patterns | D save_load_patterns.mdx | none (gap) |
| 1.3 | MIDI device definitions, per-track MIDI Follow | D midi_device_definition_files.mdx, cl | none (gap) |
| 1.3 | Threshold recording, tempo automation in arranger | D cl | none (gap) |
| 1.3 | Overview | gh release v1.3.0 | V 7n1SutbgmCc (U5nsEM77vLI, SOr12Bh4tYg no subs) |
| Official | Song/arranger/sequencer/sampling/synth/FX/MIDI/CV basics | D manual/* | V RSKT 01-14, aBeeDwukpTs, MZtHX1dEgwg, MrWiggly, Rezzonator (titles), Free Beat |
| Official | Wavetable (4.0) | D docs/menus/oscillator | V 3tYMxQtrEic, oSLIhBLWnJM, Q3MSScjkkj0, 3M_LwDUKYt8, rGBRG9TUTWk |
| Official | CV/gate | D manual/engines/cv_gate_engine.mdx | V baNWSA69ock, Cf509wo2GWg |

## Cited by title only (found in search, no transcript pulled or available)
73e2O0QBbSU RSKT live looping performance · 76h5l1jcfp8 Ron Cavagnaro Multisamples (2.1) · C8DuDL4wPg0 Simon Jakobsson voice drum slicing · IBIPGdaVrDs Ron Cavagnaro guitar audio loop box (1.2) · TR84StdwRrM Ron Cavagnaro record entire songs (1.2) · YDSA1AobDA4 Oakland Ghosts Synths for Dummies · bNX4QzWAwSE The Free Radikal DX7 presets · ba7aql0c4Wk euclidean melodies · ko5woAo1xkM Sean Good Vibes row-view looping c1.3 · siogBb_KIbw Nicholas Darde live looping 1.2 · tccByO_vTW4 Bay Mud mix via Reaper · xiBfueT6Xcs Ron Cavagnaro fat synth. Facts attributed to these are only what the title says; treat as pointers.
