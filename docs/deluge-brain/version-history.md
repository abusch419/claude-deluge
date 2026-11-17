# Version history: what each release added

Plain English: the Deluge started on Synthstrom's official firmware (up to 4.1.x). In 2023 Synthstrom open-sourced it; community releases are named after composers/places and numbered c1.x. Alex is on **c1.3.0**. Everything below up to 1.3.0 is available to him.

Sources: `[cl]` = bundled CHANGELOG.mdx (it still labels 1.3.0 "Upcoming"; the final word on what shipped is `gh release view v1.3.0`), `[cf]` = community_features.mdx. Dates from `gh release list -R SynthstromAudible/DelugeFirmware`.

## Official firmware (background) [video: aBeeDwukpTs, 3tYMxQtrEic, MZtHX1dEgwg, RSKT series]
- 3.0: audio clips (press SELECT on an empty clip pad), looping in song view, named presets, record song performance into arranger, USB host for keyboards (needs power + OTG adapter) [video: aBeeDwukpTs].
- 4.0: wavetable oscillator type [video titles: 3tYMxQtrEic, Q3MSScjkkj0]; other 4.0 additions not checked [gap].
- 4.1: last official; Synthstrom guidebook 4.1 (OLED edition PDF is on Alex's card backup root).

## c1.0.0 "Amadeus" (GitHub tag dates: release_1_0 2024-01-09, release_1_0_1 2024-01-08; original release late 2023 [forum snippet, unverified])
Audio: master compressor; stereo chorus; Grain mod FX; wavefold distortion (pre-filter); unison stereo spread; SVF notch/bandpass filters; LPF/HPF morph; filter routing (HPF->LPF, LPF->HPF, parallel); LFO shapes random walk and sample&hold; sync triplets/dotted. [cl]
Sequencing: **automation view** (draw automation on the grid); probability by row; quantize/humanize; FILL notes. [cl]
Keyboard: drum keyboard view (kit rows across grid, velocity spread); in-key layout; row step 1-16; highlight incoming notes; Norns layout. [cl]
MIDI: CC1 for collapsed MPE Y; extra USB MIDI ports [cl] (3 total, `../firmware-notes.md:39-41`); CCs learnable to global commands (footswitch friendly); takeover modes jump/pickup/scale. [cl]
UI: **grid view** (Ableton-style session layout); lazy chop (manual slicing); synth presets into kit rows; gold-knob value popups; mod matrix menu; FILL clip launch mode; Shift+Select fast scroll; stutter quantize; fine tempo knob option; sticky shift; metronome volume; alt gold delay params; catch-notes toggle; waveform loop lock; random sample from folder; batch delete unused kit rows; shift audio waveforms in clips; large SysEx (7SEG/OLED emulation, firmware load over USB, gated by a setting). [cl]
c1.0.1: USB port order fix, MIDI-learn corruption fix, crash fixes. [cl]

## c1.1.0 "Beethoven" (2024-07-01), c1.1.1 (2024-08-27)
Sound: Mutable Instruments (Rings) reverb, default for new songs; compressors on synths, kits, rows, audio clips; Max Voices menu (new synths default 8); default song mod FX now Disabled. [cl]
UI: pad brightness saved; hold-press time setting; menu hierarchy doc; holding BACK exits menus; OLED shows param names, view names, note names; 7-seg emulation on OLED (Shift+Learn+AffectEntire when set to Toggle); mod button popups; gold knobs reach full -50..+50 patch range; bipolar gold LEDs; **startup song** (new/template/last opened/last saved, with crash canary); **performance view** (KEYBOARD from song/arranger); automation view for audio clips, arranger, patch cables; count-in bars 1-4; **song menu** (SELECT in song/arranger); grid create+record; **master transpose** of scale clips from song views; **VU meter**; once-clip launch mode; not-fill notes; row copy/paste and paste gently; MIDI presets (MIDI folder); kit FX menu; save kit row as synth preset; keyboard sidebar controls; arp 1.0 redesign (octave mode, note mode, rhythm, sequence length, ratchets, MPE). [cl]
Scales: 5/6-note scales, 8 new scales (melodic minor, hungarian minor, marva, arabian, whole tone, blues, pentatonic minor, hirajoshi). [cl]
MIDI: **MIDI Follow** + feedback; MPE collapse; learn song and kit-affect-entire params; learn a whole kit to one channel; program change for global commands; LUMI Keys scale sync; relative takeover; **MIDI transpose** (learnable command / MIDI clip routed to Transpose); Select Kit Row. [cl]
c1.1.1: bass/treble frequency in performance view, perf-view stuck stutter fix, VU fixes, MIDI-follow crash fix on song load, grid section order fix. [cl]

## c1.2.0 "Chopin" (2024-12-26), c1.2.1 (2025-05-12)
Sound: **DX7 engine** (load .syx banks); audio clips can record a specific **track's output** (TRACK / TRACK (FX)); in-place overdub for grid audio clips via LOOP/LAYER commands; compressor blend; filters in FM mode; reverb HPF save fix. [cl]
MIDI: universal SysEx identity reply with firmware version; MPE Y to CC1 option; MPE auto-learn removed; MIDI loopback removed; takeover fixes; follow edits while step-editing. [cl]
UI: deeper zoom; alt playback start (STAR); toggle menus show checkbox; OLED song/arranger show song name, tempo, root/scale; **audio export / stems** (SAVE+RECORD); metronome during count-in; record-arm respected; launch-event playhead + bars-remaining countdown; audio source from clip menu; set clip length = sample length (VERTICAL+HORIZONTAL); LFO2 sync per note; **clip names** (Shift+NAME pad); **velocity view**; **user scale learn** (LEARN+SCALE) and active scales menu; **song macros**; clip settings menu (hold clip + SELECT); new clip-type picker in grid; grid loop/layer pads; perf view moved to KEYBOARD (pink mode removed); arranger tempo automation; arranger MIDI track rename; simpler arranger rendering; **chord keyboard and chord library** layouts (community setting CHRD); kit velocity keyboard load sample + row select. [cl]
c1.2.1: click fix when recording audio and scrolling waveforms. [cl]

## c1.3.0 "Derbyshire" (2026-11-04) — Alex's version
Headline (release notes): LFO 3/4 and envelopes 3/4 via layered shortcuts; Warble LFO; unipolar/bipolar patch cables; Warbler, Dimension, faster Grain, Digital reverb, MI reverb LPF; reworked sample loading/caching (big performance gain over 1.2.1); **Arp 2.0**; independent probability/iterance/fill with note and note-row editors; randomizer; save/load patterns + MIDI-file conversion; tempo automation in arranger; **OLED horizontal menus**; much more stable clock (gate/USB/DIN); **MIDI device definition files**; interpolated CC automation. [gh release view v1.3.0]
Full list [cl]:
- Audio clips: **player / sampler / looper modes** replace "(monitoring)" input entries (turn SELECT in an audio clip); trim from start (community setting TRIM); Edit Name menu. [cl c1.3]
- Arranger: record tempo automation (turn tempo while recording, or hold a pad + turn tempo); start playback from the held clip pad; Shift+HORIZONTAL inserts/deletes time for all automation. [cl c1.3]
- Session: default new clip type setting + "use last clip type"; sections 12 -> 24; **Launch Exclusively** sections; grid clip enter via pad+CLIP; selected clip pulses (shows MIDI Follow / loop target). [cl c1.3]
- MIDI Follow: settings moved to `SETTINGS/MIDIFollow.XML` (delete old copies when upgrading); per-track channels (up to 16) with CC 89 mute / CC 90 solo; feedback TRACK+A/B/C; mixed relative/absolute devices. [cl c1.3]
- Notes: velocity shown as brightness; independent prob/iter/fill; note editor (hold note + press SELECT), row editor (hold audition + press SELECT); custom iteration (divisor 1-8). [cl c1.3]
- Layered shortcuts: ENV1/3, ENV2/4, LFO1/3, LFO2/4, unison number/spread, compressor threshold/ratio, stutter rate/direction. [cl c1.3]
- Sound: master transpose cents; Warbler/Dimension/Grain; MI reverb LPF, Digital reverb; Warble LFO; LFO3 (global) and LFO4 (per voice); ENV3/4; patch cable polarity; per-clip stutter with direction (reverse, ping-pong) and quantize (on by default). [cl c1.3]
- UI: settings reset menu (Reset Flash / Community Features / MIDI Follow / MIDI Devices / Factory); SONG exits menus; new grid shortcuts (compressor threshold, stutter rate, note probability, randomizer lock, velocity probability); accessibility menu (crossscreen+play, menu bar highlight); OLED load/save animation; horizontal menus; clip names with section prefix ("3: CHORUS") and copy suffixes; 4-tap tap tempo option (TAPT); **threshold recording** (Record + turn SELECT); audio export mixdown, kit drum export (SAVE+RECORD in kit), tempo/key in file names; **save/load patterns**; **favourites** in the browser (16, or 16 banks x 16); screen transpose (HORIZONTAL + turn VERTICAL); long-press SCALE shows root/scale; randomizer submenu; drone notes in linear recording; sample browser auto-load; **sounds can send MIDI notes** (SOUND > MIDI); MIDI/gate kit rows get arps; Affect Entire edits all kit params; drum randomize shortcut changes (LOAD + RANDOM pad); CV both channels + CV2 source; CV clip names; MIDI CC renaming + CC labels in popups; program numbers shown 0-127; velocity view only via audition + VELOCITY pad; automation copy/paste (LEARN+HORIZONTAL); automate X/Y/Z expression; kit velocity keyboard zoom 13 levels; **piano keyboard layout**; sharps/flats setting; battery level. [cl c1.3]
- Sequencer: Arp 2.0 (note/bass/swap/glide/chord probability, chord polyphony, step repeat, reverse probability, spreads + lock, walk1-3/pattern modes, **kit arpeggiator**). [cl c1.3]
- MIDI: per-device Use Relative CC and per-device **MIDI Thru**; Song > MIDI Learn menu for clip/section launch; learnable LOAD NEXT SONG and SHIFT commands. [cl c1.3]
- SD card: `SETTINGS/` folder (MIDIDevices, MIDIFollow, PerformanceView, CommunityFeatures XML move there); `MIDI_DEVICES/DEFINITION/`. [cl c1.3]
- In source but **missing from the changelog**: Settings > Defaults > Screensaver (mode Blank/Starscape/Deluge, timeout) [src: gui/ui/menus.cpp:1426-1458, gui/l10n/english.json:463-468] and Settings > Voice usage (live/average/max voices) [src: gui/ui/menus.cpp:1051,1911]. Both shown in [video: 7n1SutbgmCc].

## After 1.3.0
Nightly and beta builds exist (2026-11-14) with unreleased features; the live delugecommunity.com may describe them. Don't assume anything there is on Alex's device.
Alex's custom remote-control builds (r3..r10) sit on top of 1.3.0: see midi-cv-and-remote.md.

## Pass 7: known issues on 1.3.0 and what's coming (GitHub, 2026-11-14)
Read-only via `gh issue list/view`, `gh pr list`, `gh release list` on SynthstromAudible/DelugeFirmware.

**Open issues that matter for Alex's live use** (status open on 2026-11-14 unless noted):
- #5316 hard freeze on the 1.3 branch while editing an audio clip's FX from the arranger (2026-11-14). #5250 freeze scrolling audio clip options (reported on an old beta; maintainer asked for a retest on 1.3.0, still open with no reply as of 2026-11-17 [gh issue #5250]). #5207 crash loading samples into a kit (open, no comments as of 2026-11-17 [gh issue #5207], 2026-10-29). Treat audio-clip FX editing in arranger and kit sample loading as "not mid-show" [inferred].
- #4826 under heavy CPU load, **kit and audio clips drift behind the beat** instead of dropping voices (stretched drum loops in kits reproduce it). Relevant to backing tracks under live drums: watch Voice usage, avoid many STRETCH loops at once [inferred].
- #4975 in row view, status pad + SELECT (enter clip settings) also toggles the clip's mute; with playback on you get a countdown. Agents and Alex: expect a mute change when using that gesture.
- #4978 UNDO after a looper take can unmute the previously selected track.
- #4749 MIDI CC automation whose whole lane is 0 never sends the 0.
- #3250 record count-in always clicks the metronome, even with the metronome off.
- #4294 MIDI program change skipping values on 1.3 beta (a patch may already be merged; unconfirmed).
- #4740 dragging tempo very low with a synced delay at high amount clicks; maintainers call it expected ("don't do that").
- #4804 threshold recording to an audio clip glitches at the end of a take (plays back fine).
- #4926 drone notes ignore probability/iterance/fill; #2939 master transpose cuts drone notes until retriggered.

**Fixed after 1.3.0 on the release/1.3 branch** (merged 2026-11-08..13; would come as a 1.3.x build, none released yet): sound editor undo crash (#5265), always send note-off before note-on (#5266), Windows 11 USB clock CIN 0x5 (#5286), sample randomization crash (#5287), session row audio input source menu crash (#5293), USB host recovery (#5294), preset scrolling section name (#5295), sound editor crash from the settings menu (#5302), CV clip automation SELECT (#5310) [gh pr list --base release/1.3].

**Coming on main (nightly), not in 1.3.0**: envelope curves (#5296), better threshold recording OLED UI (#5229), faster reverb (#5256), faster interpolation (#5252), voice culling based on predicted margin (#5277), time-stretch hop fix (#5273). Feature requests opened this week: arranger looping (#5304), move sections in grid (#5303), edit all clips of a track (#5305). The main-branch changelog has no "next version" section yet (diff against the 1.3.0 copy only flips the "Latest release" badge). Releases: nightly and beta builds dated 2026-11-14 exist; latest stable is v1.3.0 [gh release list].
Rule unchanged: no firmware change right before a show.

**GitHub Discussions** (graphql, 10 newest): #5306 adding an out-of-scale note flips the isomorphic keyboard to a user scale and there is no lock; maintainer's answer is the In-Key layout. #5057 an underpowered DC supply drained the battery over hours, then the Deluge boot-looped noisily and **corrupted the last saved song**: keep Alex's Deluge on a proper supply for long sessions. #5201 cloning a track has no undo (delete it with hold + DELETE). The rest are feature requests.

**Forums and Reddit**: Reddit JSON endpoints (www and old.reddit) returned HTTP 403 on 2026-11-14; web search found no 1.3-specific Reddit threads. Synthstrom forum hits were older (official 4.1.3 OLED freezes, c1.0 arranger crash, low battery glitching, an interrupt-controller freeze bug developers asked beta users to test). Nothing 1.3-specific; gap stays open.
Sources: https://forums.synthstrom.com/discussion/comment/22274 , https://www.elektronauts.com/t/synthstrom-audible-deluge-inc-open-source-development/29613?page=147

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Release channels (Bay Mud, c1.0/1.1 era): "stable" = feature-locked, not just bug-free; beta = features locked, polishing; nightly features can change or vanish; per-PR test builds are downloadable from GitHub PRs [video: XfGUyXBSFZM] "feature locked anything that's on that firmware is now supported"
- Community firmware runs fine on 7-segment units; old bootloaders were not a problem for him (only matters when swapping cards a lot) [video: XfGUyXBSFZM] "had the oldest boot loader possible ... never had an issue"
- Official firmware last release 4.1.4 (unified the two displays); Synthstrom maintains bug fixes only, no new features, no back-porting of community features [video: XfGUyXBSFZM] ~middle
- c1.1 removed converting an audio clip to an instrument clip (Synth/Kit/MIDI/CV) because it was buggy [video: k_PtJMUhgh0]; checked fw-v1.3.0 CHANGELOG.mdx:809 "Removed ability to convert an Audio Clip to an Instrument Clip".
- Nightly crashes reported mostly when switching modes fast while playing (e.g. changing keyboard layout while in the DX7 menu); save often on non-release builds [video: pmDlRK_uzLE] "I was just trying to change the chord keyboard off while also in the DX7 menu".
