# Sequencing

Plain English: every clip is a looping pattern of any length. You paint notes on the grid, play them in live (record), or let generators (arp, euclidean, probability, randomizer) vary them. Clips run independently, so a 7-step clip against a 16-step clip makes polyrhythms [video: Z9s4UsW9vpo].

For Alex: backing parts that vary a little each bar (probability, iterance, fill, arp randomizer) sound less like a loop under live drums. Fill notes on SYNC-SCALING (or a footswitch MIDI command) let him trigger a drum-fill-friendly variation while playing. Remote note writing (`writeNotes`) needs an r-build; see midi-cv-and-remote.md.

## Step editing (official)
In clip view [doc: reference/shortcuts.mdx]:
- Tap pad = add/remove note. Hold start + tap end (same row) = length. Hold first column + tap last = full-screen drone. [guide: sequencing chapter p.33+]
- Hold note + turn HORIZONTAL = velocity. Hold note + press-turn HORIZONTAL = nudge. Hold note + press-turn VERTICAL = note repeat (ratchet-like); a plain VERTICAL turn while holding a note moves its pitch. [src: gui/views/instrument_clip_view.cpp:6730-6744 velocity/nudge; 6416-6425 note repeat (VERTICAL pressed branch), 6441-6447 plain turn]
- Hold note + gold knob = per-note parameter lock (automation on that step) [video: aBeeDwukpTs].
- Shift + turn HORIZONTAL = clip length; Shift + press HORIZONTAL = double clip and copy content (only when already fully zoomed out; otherwise the first press zooms out to the whole clip, the second doubles [src: instrument_clip_view.cpp:743-752]); VERTICAL + turn HORIZONTAL = shift whole clip; HORIZONTAL + BACK = clear clip. [doc: reference/shortcuts.mdx; src: gui/views/instrument_clip_view.cpp:735-748 Shift + press HORIZONTAL doubles]
- Copy notes LEARN + HORIZONTAL; paste Shift + LEARN + HORIZONTAL; paste gently (keep existing) Shift + CROSSSCREEN + HORIZONTAL (c1.1); copy a single row (c1.1) [cf §4.5.4-4.5.5].
- Zoom: press-turn HORIZONTAL; deeper zoom in c1.2 [cl].
- TRIPLETS view and CROSSSCREEN (edit all screens at once) [video: aBeeDwukpTs].
- Play from here: HORIZONTAL + PLAY starts from the current screen [video: Z9s4UsW9vpo] (STAR setting swaps this, c1.2 [cf §5]).

## Probability, iterance, fill (official; independent and stackable in c1.3)
- Probability: hold note + turn SELECT left. Iterance ("1 of 3" etc.): hold note + turn SELECT right. c1.3: **both apply together**, and to fill [cl c1.3].
- Custom iterance (c1.3): scroll iterance fully right to CUSTOM, press SELECT, set DIVISOR 1-8 and toggle each iteration [cl c1.3].
- Fill: hold note + press SYNC-SCALING to cycle fill modes (c1.3) [cl]. FILL notes play only while fill is held; NOT FILL (c1.1) only when it isn't [cl c1.1]. Fill trigger = SYNC-SCALING when community setting SCAL = Fill (original sync-scaling then Shift + SYNC-SCALING), or the FILL global MIDI command [cf §5].
- Row probability (c1.0): hold audition pad + turn SELECT [cf §4.3.6].
- Note editor (c1.3): hold note + press SELECT; selected note blinks; edited notes show yellow. Row editor: hold audition + press SELECT [cl c1.3].
- New grid shortcuts c1.3: Shift + NOTE pad (patch source column) = note probability; Shift + VELOCITY pad = velocity probability; Shift + RANDOM pad = randomizer lock [cl c1.3].
- Hold all notes + turn SELECT left = "dependence on first note" (official) [doc: reference/shortcuts.mdx].

## Euclidean / row length (official)
Per-row length independent of clip: hold audition + turn HORIZONTAL. Events: hold audition + press-turn VERTICAL. Rotate: hold audition + press-turn HORIZONTAL [doc: reference/shortcuts.mdx]. RSKT also covers melody generation with different row lengths [video: ba7aql0c4Wk title only, P1XtP77zClA].
Row play direction (c1.1): hold audition while entering PLAY DIRECTION menu; clip direction via Shift + DIRECTION pad [cl c1.1].

## Quantize / humanize (c1.0)
Hold audition + turn TEMPO: right quantize, left humanize, per row; in arranger per track; setting QUAN [cf §4.3.3, §5].

## Arpeggiator (official, redesigned c1.1, Arp 2.0 in c1.3)
Reach: Shift + ARP pad (voice section) or Sound menu > Arpeggiator; horizontal menu on OLED (c1.3) [doc: arpeggiator.mdx].
- Presets: Off, Up, Down, Both, Random, Walk (c1.3), Custom (separate Octave Mode and Note Mode) [doc: arpeggiator.mdx].
- Basic: gate, sync (off..128th, triplets/dotted), rate. Pattern: octaves, octave mode, note mode (c1.3 adds Walk1-3, Pattern), step repeat 1-8, rhythm, sequence length, ratchets [cl].
- c1.3 randomizer: note, bass, swap, glide, chord probability + chord polyphony, reverse probability, velocity/gate/octave spread, LOCK to freeze the random pattern [cl c1.3].
- MPE-aware (c1.1). Works on synth, MIDI and CV clips; c1.3 also on MIDI/gate kit rows, plus a **Kit Arpeggiator** across rows (Affect Entire on, SELECT > Kit Arpeggiator; rows opt out with "Include in Kit Arp"; rows with no note tails are excluded) [doc: arpeggiator.mdx].
- Chord simulator on kit rows (c1.3) emulates a held chord so note mode works on a single row [cl].
For Alex: a kit arp with LOCK gives a repeatable but non-robotic shaker/percussion layer an agent can toggle via MIDI Follow [inferred; kit arp params are MIDI Follow controllable per doc: arpeggiator.mdx].

## Randomizer submenu (c1.3)
Sound menu > Randomizer: Lock, Velocity Spread, Note Probability, Reverse Probability; affects sequenced and arpeggiated notes [cl c1.3].

## Scales and key
- SCALE toggles scale mode; Shift + SCALE cycles scales; SCALE + audition pad = root note; KEYBOARD view: SCALE + turn SELECT = root [doc: reference/shortcuts.mdx; forum: elektronauts p186].
- c1.1: 5/6-note scales and 8 new scales. c1.2: user scale (LEARN + SCALE learns notes from this and all scale clips) and Song > Active Scales to pick the Shift+SCALE rotation [cl].
- c1.3: long-press SCALE shows root/scale safely; sharps vs flats setting [cl].
- Scale change in one clip changes the key of all scale-mode clips (gotcha) [forum: elektronauts p186].

## Transpose
- In a clip: press-turn VERTICAL = octave; Shift + press-turn VERTICAL = nudge notes a semitone (c1.1 changed so it no longer changes the song key) [cl c1.1].
- Song views: press-turn VERTICAL = master transpose of all scale clips; Shift + press-turn sets the interval (c1.1) [cf §4.1.7]. Master transpose cents (c1.3) [cl].
- Screen transpose (c1.3): HORIZONTAL + turn VERTICAL; press-turn keeps octave (voice leading) [cl].
- **MIDI transpose (c1.1)**: learn Settings > MIDI > CMD > TRANSPOSE to a channel, or set a MIDI clip's channel to "Transpose"; chromatic or in-scale mode; first note per song picks the octave; transposing cuts sounding notes [cf §3.3].
For Alex: a bass pedal or pad on his kit sending notes on the transpose channel could move the whole backing to a new key between songs [inferred].

## Recording notes live
- Arm record (RECORD), play pads, an external keyboard, or keyboard view while playing; count-in bars 1-4 (c1.1); metronome Shift + TAP TEMPO (toggle during count-in c1.2) [cl].
- Linear recording ("auto extend"): unmute an armed empty clip while recording; drone notes record cleanly (c1.2/c1.3) [cl].
- Grid quick record (c1.1): Settings > Defaults > UI > Song > Grid > Empty pads > Create + Record; in green mode while playing+recording, tap an empty pad to record a new take from the next bar [doc: looping_in_grid_view.mdx].
- MIDI learn a clip's input: hold LEARN + hold the clip, play a key [video: aBeeDwukpTs].

## Save / load patterns (c1.3)
Pattern files keep notes with velocity, probability, lift, iterance, fill [doc: save_load_patterns.mdx].
- Melodic: SAVE + HORIZONTAL / LOAD + HORIZONTAL; LOAD + CROSSSCREEN + HORIZONTAL = add without overwrite; LOAD + SCALE + HORIZONTAL = no stretch. Hold PLAY in the load menu to preview. [doc: save_load_patterns.mdx:53-70]
- Kit: same with AFFECT ENTIRE on; single drum row: AFFECT ENTIRE off, select the row first. [doc: save_load_patterns.mdx:72-117]
- Folders: `PATTERNS/MELODIC`, `PATTERNS/RHYTHMIC/KIT`, `PATTERNS/RHYTHMIC/DRUM`. MIDI files convert via `contrib/midi2deluge` (web app + python). [src: gui/ui/save/save_pattern_ui.cpp:40-42; doc: save_load_patterns.mdx:43]
For Alex: an agent could build a library of backing grooves as pattern XML on the Mac; loading them onto the card needs his explicit yes per file (card write) [inferred].

## Song macros (c1.2)
See performance-and-live.md.

## Seq transpose and velocity mode videos
Ron Cavagnaro covers 1.2 velocity view sequencing and seq transpose [video: VKbAr3fZe5I], chord memory [video: lBg1vCwBG0o, WRPPImHKUEI], alt playback on long clips [video: hUF1IV93PvA], user scales [video: hRVOVK1HCqc].

## Generative drum tricks (second pass) [video: EWOhHb9-OlA, Bay Mud]
- Euclidean start, then nudge: hold audition + press-turn VERTICAL adds evenly spaced hits; hold audition + press-turn HORIZONTAL rotates the row so two euclidean rows don't line up.
- Pitch movement without automation: Shift + TRANSPOSE on a kit row, then Shift + LFO1 pad, depth about -20; sync LFO1 slow (e.g. 2 bars) for a melodic drift; unsynced for a never-repeating one.
- Per-row lengths: hold audition + turn HORIZONTAL one step shorter/longer so rows phase against each other.
- Per-row play direction: AFFECT ENTIRE off, select a row, Shift + DIRECTION pad -> ping-pong only that row (AFFECT ENTIRE on changes the whole kit).
- Chord phasing: record one chord into a synth clip, then shorten individual note rows (the three chord notes become three independent rhythms).
- Keep a copy of the starting clip (clone in song view) so a "wild" and a "plain" variation sit side by side as sections.
For Alex: the plain/wild clip pair is an easy section switch under his drums; per-row length phasing on a shaker row keeps the backing from sounding looped [inferred].

## Official 1.3-era basics still worth knowing (second pass) [video: sxB4jr1tGLs, Ron Cavagnaro, official firmware 1.3 (2017), not community 1.3]
- Pressing HORIZONTAL shows "screen x of y".
- Undo works in layers: notes pressed together undo together; while recording, each record on/off sets an undo boundary, and you can undo while playing.
- Recording quantize is a setting (Settings > Recording > Quantize; 1.3.0: song-relative sync levels, no triplets or dotted [src: gui/menu_item/record/quantize.h:22-28]; guide default 32nd [guide p.46]) and is not tied to zoom.
- MIDI clip program change: SELECT > PGM in a MIDI clip; a clone of the clip in another section with a different PGM switches the external synth's patch when that section launches.

## Clip-view tricks from RSKT Video Manual 02-03 (second pass) [video: p3giyVHjiIw, aNBUDid9FiU]
- Play from a bar: zoom so the bar fills the screen, hold HORIZONTAL (press) + PLAY.
- Copy/paste works across clips: LEARN + press HORIZONTAL in one clip, open another clip (even another synth), Shift + LEARN + press HORIZONTAL.
- A white note pad means more notes are hidden at this zoom; zoom in to see them.
- Two notes at the same step both at 50% probability: usually one or the other plays, rarely both (dependence) [video: p3giyVHjiIw].
- Hold Shift while generating euclidean hits or rotating so the auditioned row stays silent.
- Per-row play direction on a synth clip: RSKT's old workaround (convert to KIT, set row directions, convert back) no longer works, since c1.1 blocks converting a non-empty synth/MIDI/CV clip to a kit [video: k_PtJMUhgh0]. Use the c1.1 row direction instead: hold the row's audition pad while entering PLAY DIRECTION (see Euclidean / row length above) [video: p3giyVHjiIw for the old trick].
- Triplets view takes the grid resolution active when you turn it on: zoom first, then press TRIPLETS.
- Recording: with a fixed clip length, live recording loops and overdubs; on an empty clip it extends until stopped. Quantize applies only to new recording.

## Scales detail from RSKT Video Manual 05 (second pass) [video: SQRtzz7EKJY]
- Alter one scale degree (official gesture): in scale mode hold that row's audition pad, press and turn SELECT; the display shows e.g. "G." (sharpened); it refuses to move into the next degree. **On 1.3.0, audition + press SELECT opens the row editor** when one row is held [src: gui/views/instrument_clip_view.cpp:3873-3875], so this gesture may not reach the old nudge; verify on the device, or use LEARN + SCALE (user scale) instead.
- Playing an out-of-scale note while recording (keyboard view) adds it; toggling scale mode then shows OTHER (a learned custom scale), and Shift + SCALE says CAN'T because the notes don't fit a built-in scale.
- Recording counter on keyboard view: red = unlimited length; white = fixed clip length, recording loops.
- A song-view clip row shown as a rainbow = an empty synth clip ready for keyboard play; leaving one ready makes live jamming instant.
- Scale changes re-map existing notes to the nearest notes of the new scale; turning scale mode off keeps the pitches.

## Arp 2.0 and randomizer in practice (second pass) [video: xvmyK0y9FMk, Route749, v1.3; the only 1.3 arp video with subtitles found]
- Build a chord shape, then split it across bars with iterance instead of drawing more bars: hold note + turn SELECT right once = iterance (1 of 2 / 2 of 2 alternating); left = probability. Probability can be "latching" (shown differently from plain 60%) so linked notes fall together.
- Arp setup he uses: Arpeggiator > enable, sync 8th, rate ~35, octaves 2, note mode **Walk 1** (three Walk variants = fixed step routes through the notes), a long custom rhythm; then the randomizer pages: velocity spread up, gate/octave spread left alone, **ratchet probability** up, **chord probability** with 4-voice chord polyphony, note probability down live to thin the part out (makes FX like delay stand out), reverse probability unused.
- Gotcha: the community "Deluge display" screen-mirror app froze whenever he opened the arp/randomizer menus [video: xvmyK0y9FMk]. For Alex: if a screen-mirror reader stalls on arp pages, that may be the same issue [inferred].
For Alex: riding arp **note probability** down and up is a one-knob "sparser/denser" control for backing under drums; MIDI Follow covers arp params per doc: arpeggiator.mdx (check the CC in MIDIFollow.XML) [inferred].

## From the official Guidebook 4.1, sequencing (second pass)
- **Scale detection**: with notes already in a chromatic clip, turning SCALE on picks the best-fit scale and root from those notes and flashes its name [guide p.51].
- **Copy automation between params**: select the source pair (e.g. LEVEL/PAN), LEARN + press the gold knob for that param ("AUTOMATION COPIED"); select the destination pair, Shift + LEARN + press its gold knob ("AUTOMATION PASTED"); one param at a time, undoable. Stutter can't be automated (official) [guide p.69].

## Third pass: details from transcripts
- Recording MIDI from a DAW: the Deluge quantizes recorded notes to the record quantization; set it finer (32nds) or fast notes land wrong, then crop the clip to length with Shift + turn HORIZONTAL [video: ttQjEc0mUtE].
- Zoomed out, a white pad means "a note is in this span but not exactly on the shown step"; zoom in to see it. Clips can be thousands of bars long (alt playback start helps there) [video: hUF1IV93PvA].
- Humanize/quantize (hold audition + turn TEMPO, c1.0) is destructive: original positions are not kept [video: fk2l-3OTRi4].
- Automation with exact ramp ends: hold two step pads, lower gold sets the left value, upper gold the right value [video: fk2l-3OTRi4]. The interpolation toggle (1.3.0: Shift + interpolation pad; plain SELECT press opens the sound menu [src: gui/views/automation_view.cpp:1244-1246; doc: features/automation_view.mdx:190]) only affects newly drawn automation; redraw after switching [video: fk2l-3OTRi4, P6d6wghIYNA].
- MIDI clips' CC lanes drew stepped in c1.0 (no interpolation when drawn); recorded knob motion is smooth [video: KR3xTCeQj0Y].
- c1.1: keyboard views retrigger a held note when pressed again; converting a non-empty synth/MIDI/CV clip to a kit (or back) is blocked; changing preset in song or arranger view changes every clip of that instrument, in clip view only that clip [video: k_PtJMUhgh0].
- c1.1 added scales incl. melodic minor, Hungarian minor, Marva, Indian, Arabian, Hirajoshi, blues, pentatonic minor, plus 5- and 6-note scales [video: k_PtJMUhgh0].
- Chord keyboard row mode intervals were "still in development" in c1.2 [video: lBg1vCwBG0o]; check `chord_keyboard.mdx` for 1.3.

## Pass 4: Arp 2.0, kit arp, randomizer, note/row editors from the v1.3.0 source
Source root `~/dev/deluge/fw-v1.3.0/src/deluge/`. Values are on the usual 0-50 menu scale unless noted.

**Arp menu tree** (Sound menu > Arpeggiator; Shift + ARP pad) [src: gui/ui/menus.cpp:375-449]:
- MODE (on/off) [src: definitions_cxx.hpp:518-521 `ArpMode {OFF, ARP}`].
- BASIC page: PRESET, GATE, SYNC, RATE (kits use a separate unpatched kit rate) [src: gui/ui/menus.cpp:376-380].
- PATTERN page: OCTAVES 1-8 (default 2), STEP REPEAT 1-8 (default 1), OCTAVE MODE, NOTE MODE (kit rows: NOTE MODE FOR DRUMS + CHORD TYPE), RHYTHM, SEQUENCE LENGTH [src: menus.cpp:387-394; gui/menu_item/arpeggiator/octaves.h:53-54, step_repeat.h:53-54; modulation/arpeggiator.h:83-86].
- MPE > VELOCITY source: OFF / AFTERTOUCH / MPE Y [src: definitions_cxx.hpp:553-557].
- INCLUDE IN KIT ARP (kit rows only, default ON) [src: menus.cpp:289; gui/menu_item/arpeggiator/include_in_kit_arp.h:72-82; arpeggiator.h:76].
- Kit Arpeggiator (AFFECT ENTIRE menu) = MODE, BASIC, PATTERN, RANDOMIZER [src: menus.cpp:436-447].

**PRESET** (default OFF) sets octave mode + note mode in one go [src: modulation/arpeggiator.cpp:1990-2027]:
| Preset | Octave mode | Note mode |
|---|---|---|
| UP | Up | Up |
| DOWN | Down | Down |
| BOTH | Alternate | Up |
| RANDOM | Random | Random |
| WALK | Alternate | Walk 2 |
| CUSTOM | starts Up/Up, then free | free |
Octave modes: Up, Down, Up-Down, Alternate, Random [src: definitions_cxx.hpp:545-551]. Note modes: Up, Down, Up-Down, Random, Walk1, Walk2, Walk3, As Played, Pattern [src: definitions_cxx.hpp:533-543]; kit rows get Up..Walk3 only [src: gui/menu_item/arpeggiator/note_mode_for_drums.h:69-76].
**CHORD TYPE** (kit rows, c1.3): None, Fifth, Sus2, Minor, Major, Sus4, Minor7, Dominant7, Major7: the row arpeggiates as if that chord were held [src: gui/menu_item/arpeggiator/chord_type.h:72-81; PR #2985].
**RHYTHM**: 0-50, 51 preset rhythms; 0 plays every step, 1 is the first 3-step pattern with rests [src: gui/menu_item/arpeggiator/rhythm.h:33-34; modulation/arpeggiator_rhythms.h:28, 82-86; PR #1467].
**Defaults on a new sound** [src: model/mod_controllable/mod_controllable_audio.cpp:113-127; processing/sound/sound.cpp:155]: gate middle (25), arp rate middle (25), note probability 100%, every other randomizer amount (bass, swap, glide, reverse, chord prob, ratchet prob/amount, chord polyphony, sequence length, rhythm, velocity/gate/octave spread) at 0.

**Kit arpeggiator rules** [PR #3388, author soymonitus]: the kit arp decides which rows get note-ons; rows can run their own arps on top. Rows holding a ONCE sample are skipped automatically; only synth rows or samples in CUT/LOOP mode take part. Opt a row out with INCLUDE IN KIT ARP.

**Randomizer page** (kit arp menu and Sound > Randomizer): LOCK, SPREAD gate / octave (synth only) / velocity, RATCHETS amount and probability, CHORD polyphony and probability (non-kit sounds), NOTE probability, SWAP, BASS, GLIDE, REVERSE probability [src: gui/ui/menus.cpp:292-373]. LOCK freezes the current random draws so the variation repeats [src: arpeggiator.h:96-123].

**Note editor** (hold a note + press SELECT): VELOCITY, PROBABILITY, ITERANCE, FILL [src: gui/ui/menus.cpp:1617-1630]. **Row editor** (hold audition + press SELECT): SEQUENCE DIRECTION, PROBABILITY, ITERANCE, FILL [src: menus.cpp:1664-1677]. Audition + the sequence-direction pad opens the row editor focused on direction (horizontal menus only) [PR #4178]. Since PR #4131 you no longer hold Shift to edit notes inside the row editor.
**Custom iterance**: pick CUSTOM in ITERANCE and press SELECT: DIVISOR plus STEP 1-8 toggles (e.g. divisor 8, steps 1 and 8 = play only the first and last of 8 loops) [src: menus.cpp:1583-1612; PR #2751]. FIRST and LAST presets (play only on the first loop, or only on the final loop when the clip is queued to stop) [PR #4844; src: model/iterance/iterance.cpp:29, 124]. Older songs' iterance values are migrated on load [src: model/iterance/iterance_migration.cpp].
PR numbers above were checked as contained in tag v1.3.0-rc (`git tag --contains`).

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Multitrack MIDI recording from a DAW: give each Deluge synth clip its own channel (hold LEARN + hold the clip, play a note on that channel), then press RECORD in song view and start the DAW: every clip records its channel in one pass. Clip channel assignment is saved with the song, so a template song with clips pre-learned to channels 1..N saves setup. [video: 50mt-7LorhQ, "it should record all of these at once"]
- Grid view (c1.1 era) blue mode: hold a section pad + turn SELECT sets that section row's repeat count (1 = play once and move to the next row; INFINITE default). [video: rIPdeY7S2Kk, c1.1, "in blue mode I can change the amount of loops on each section"; not checked in 1.3 source]
- Hold a note + turn VERTICAL (not pressed) moves the held note up/down in pitch, auditioning as it goes; note repeat needs press-turn VERTICAL. Checked fw-v1.3.0 instrument_clip_view.cpp:6417-6425 (Y_ENC pressed + notes held = editNoteRepeat) and 6441-6447 (unpressed = scrollVertical while dragging held notes). [video: hUF1IV93PvA] "hold down a note ... go up and down till I find the note" (c1.2)
- Gotcha: press-turn VERTICAL in a synth clip (octave transpose, Shift = row nudge) wipes the undo history: commandTransposeKey calls actionLogger.deleteAllLogs() "Can't undo past this" [src: gui/views/instrument_clip_view.cpp:6453-6470]. (Source only; no video.)
- Shift + press HORIZONTAL first zooms out to the whole clip if not already there, and only doubles the clip on the next press [src: instrument_clip_view.cpp:743-752 zoomToMax() else doubleClipLengthAction]; [video: hUF1IV93PvA] "now it just zoomed out to the full clip ... now it just duplicated it" (c1.2)
- A note drawn while zoomed out takes the step length of that zoom (tap at 8th-note zoom = note two 16ths long), so zoom out to enter 8ths without skipping pads [video: hUF1IV93PvA] "the note has a tail that's actually two steps" (c1.2)
- Enable Alt playback start: Shift + SELECT > Community Features > scroll to Alternative playback start behaviour, press SELECT to tick, BACK saves ("SAVING SETTINGS") [video: hUF1IV93PvA] ~start (c1.2)
- Iterance "4 of 4" on the last kick/snare of a 1-bar loop works as a simple every-4th-bar fill without the FILL button [video: hUF1IV93PvA, Z9s4UsW9vpo] "iteration dependence four of four"
- Recording into a step-recorded automation: releasing the gold knob stops recording and the param glides back to the stored values; tapping a step pad and turning the knob overrides recorded motion for that step only [video: k_xzvAN6Qzg] "smoothly transition back to the values that were stored" (official era)
- c1.1 arp on 7-seg: Shift + arp MODE pad cycles Up/Down/Both/Random/Custom; Custom then asks octave mode, then note mode; RHYTHM shows as a pattern of 0s and dashes (0 = play, dash = rest); SEQUENCE LENGTH 0 = plays straight through, N = repeat after N steps; ratchet amount roughly 0-4 none, higher = more ratchets, only heard once ratchet probability > 0 [video: gxnK2XJthYo] "fill with zeros and dashes" (c1.1; 1.3 layout per pass 4).
- Recording from a DAW: learn each Deluge synth to its own MIDI channel (hold LEARN + audition pad while the DAW is sending; audition pads flash white = learned), then arm RECORD once and play the DAW: all clips record at once [video: ttQjEc0mUtE] "record them all at once" (official era).
- Set the clip length before recording external MIDI and the take ends at the clip end; otherwise the clip gets an odd length and needs Shift + turn HORIZONTAL cropping [video: ttQjEc0mUtE] "automatically stop the recording at the end" (official era).
- Ping-pong + per-row lengths for generative melody: Shift + the unlabelled 5th pad on the top row = play direction (forward/reverse/ping-pong); then shorten/lengthen each note row (Shift + audition pad, turn HORIZONTAL) so rows phase [video: sJAac73T3Pc] "the fifth one on the top row" (official 4.0; matches shortcut map x=4 y7).
- Row probability (c1.0) also reaches iterance: hold audition + turn SELECT left = probability %, right = iterations [video: P6d6wghIYNA] "go down in probability or up to iterations" (c1.0).
- Generative arps/percussion with row probability: fill a row with 16ths (or stack more chord notes than you want), then hold each audition pad + turn SELECT to ~50%; each loop a different subset plays [video: J8hibZYJhoY "generative percussion soup", c1.0]
- Row-level fill (c1.0): hold audition + turn SELECT fully left gives FILL for the whole row [video: J8hibZYJhoY "turning the selection knob fully to the left, I will get fill"]; on 1.3 use the row editor (hold audition + press SELECT > FILL) [already in brain via src]
- Arp RHYTHM can be learned to a gold knob and automated, so the arp steps through all rhythm patterns over the bar [video: pmDlRK_uzLE] "you can learn to one of the gold knobs ... and also automate" (nightly Feb 2025, pre-1.3).
- Arp SEQUENCE LENGTH: 0 = play the whole rhythm pattern; e.g. 3 = loop only the first 3 steps of the chosen rhythm [video: pmDlRK_uzLE] "At zero, it just runs through the pattern entirely".
- Arp BASS probability high = mostly the lowest note with occasional higher notes/octaves, an "instant bassline"; ~25 gives about half bass notes [video: pmDlRK_uzLE] "Let's just throw it around 25 so it's about 50%".
- Velocity view: hold the first and last velocity pads of a span = linear velocity ramp between them [video: VKbAr3fZe5I] "hold the first velocity pad and then the last and it'll make a ramp" (c1.2).
- Velocity view is a full sequencing view: tap a column to add a note at that height's velocity; notes can't be shortened there, only turned off and redrawn; hold note + gold knob, hold note + turn VERTICAL (repeats), hold audition + press-turn VERTICAL (euclid), VERTICAL press + turn HORIZONTAL (rotate) and CROSSSCREEN all still work [video: VKbAr3fZe5I] "we can't short the note we can just turn it off and then redraw" (c1.2).
- Velocity view: press CLIP to see all notes (normal clip view), press CLIP again to return to velocity view [video: VKbAr3fZe5I] "press clip again now we're back in this view" (c1.2; 1.3 entry is audition + VELOCITY pad).
- User scale: only one user scale per song; LEARN + SCALE overwrites it. To edit it: press SCALE (back to chromatic), add/remove notes, LEARN + SCALE again [video: hRVOVK1HCqc] "we can only have this one user scale per song" (c1.2).
- In-Key keyboard plus a user scale means every pad is in the scale; Shift + turn HORIZONTAL changes the row offset so octaves line up vertically [video: hRVOVK1HCqc] "straighten this out by holding down shift and ... turn left right knob" (c1.2).
- Triplets view hides the last (16th) column, which shows as unused, and groups the remaining columns in threes; it only changes the view grid, existing notes stay put (off-grid ones show white) [video: oh7uixHXWew] "it takes the last 16th note off of the grid" (official era).
- Chord memory (sidebar): BACK does not undo a cleared chord memory slot; re-enter by holding notes and tapping the slot [video: VuAESUsW8bw] "if I press back it's not going to undo it" (c1.1).
- Quantize/humanize ALL rows at once: hold an audition pad + PRESS-turn TEMPO (plain turn = that row only). Checked 1.3.0 source: instrument_clip_view.cpp:727-729 ("audition + tempo press is how quantize/humanize all starts"), :6805 `encoderButtonPressed ? QUANTIZE_ALL : QUANTIZE`. [video: o1Qd8JCBEJ8] "hold it in and humanize all of them" (~c1.0 recap).
- Fill notes trigger from any view, song view included, by holding SYNC-SCALING (with SCAL = Fill). [video: o1Qd8JCBEJ8] "trigger these at any time, even from song view" (c1.0; on 1.3 the fill mode itself is set with hold note + SYNC-SCALING, per brain).
- Arp rhythm (and other arp menu params) can be drawn in automation view: press CLIP in the synth, pick the arp param, draw values per step. [video: o1Qd8JCBEJ8] "press clip, go into automation view ... change this on the fly" (c1.1 beta).
- Odd arp SEQUENCE LENGTH against the clip gives polyrhythmic arp patterns. [video: o1Qd8JCBEJ8] "change the sequence length to be slightly odd" (c1.1 beta).
- Swing below 50 swings backwards ("reverse swing"); Shift + turn TEMPO. [video: 7HK8_cKsAOY] "there's a reverse swing" (official era)
- Velocity groove across a bar fast: zoom in so one beat fills the screen, turn on CROSSSCREEN, set velocities on one screen and they copy to every screen. [video: 7HK8_cKsAOY] "anything I put in this screen will be copied across" (official era)
- A sample longer than one bar placed on step 1 shows its tail across the whole clip; in STRETCH mode one note fills and time-fits the bar. [video: 7HK8_cKsAOY] "it fills the whole part here" (official era)
- Arp riser/speed-up trick: arp on, 1 octave, SYNC OFF, then ride or automate ARP RATE (learn it to a controller) so the arp speeds up and slows down freely. [video: OoAxBegsbbg] "make it off with the rate" (c1.1 era)
- Round-robin feel on a kit: load the same snare (or hat) on two rows, detune one a few cents, split hits between them (probability). [video: y9dxRvYyF48] "pitched down a few cents" (official era)

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- PLAY toggles play/stop in any view; after stop, playback restarts from the beginning [guide p.17].
- In clip view while stopped, tapping a pad to add a note also plays the sound; while playing, adding a note is silent [guide p.20].
- Undo/redo covers note placement, mute/unmute and gold-knob param edits: BACK/UNDO, Shift + BACK = REDO [guide p.20-21, p.27].
- Synth clip: the audition column shows the root note lit (two pads lit if a full octave is on screen); mute column green = unmuted, yellow = muted [guide p.21].
- Play direction menu (Shift + DIRECTION) offers FORWARD / REVERSE / PING-PONG, default FORWARD; a kit row (AFFECT ENTIRE off) also gets NONE = follow the clip's direction [guide p.36-37]. 1.3.0 same: NONE only appears when a single note row is selected [src: gui/menu_item/sequence/direction.h:95-105, 128 OBEY_PARENT].
- Note velocity: hold one or more note pads + turn HORIZONTAL; default 64, and the last velocity you set is used for the next note you place [guide p.45].
- Note repeat: hold pad + press-turn VERTICAL; the repeats are spaced evenly inside that pad's time span [guide p.45].
- Clear clip (HORIZONTAL + BACK) shows "CLIP CLEARED" and removes notes outside the view and the clip's automation too [guide p.46, p.68].
- Triplets view greys out every 4th column; it keeps the zoom it was turned on at; to change division, leave triplets, rezoom, re-enter [guide p.47].
- Note longer than a screen: hold start pad, scroll to the next screen, tap the end pad on the same row; a note from first to last column of the clip is a special case that sustains across the loop without retriggering (drone) [guide p.48].
- Shift whole clip (VERTICAL + turn HORIZONTAL) moves notes and automation one zoom step; events falling off one edge wrap to the other [guide p.49, p.61].
- Single-note nudge (hold pad + press-turn HORIZONTAL) moves at the song's resolution, default 384th notes [guide p.49].
- Note copy (LEARN + HORIZONTAL) copies the visible time range including rows above/below the view; works across clips and songs; paste lands transposed if the view is transposed, is truncated if the destination is shorter, and is stretched/squeezed to the destination zoom [guide p.49].
- New synth, MIDI and CV clips start in scale mode, major scale [guide p.50].
- Custom scale: notes that fit none of the 7 built-in scales show OTHER; Shift + SCALE then shows "CUSTOM SCALE WITH MORE THAN 7 NOTES IN USE" when more than 7 notes are used [guide p.50, p.53]. 1.3.0 has more scales and 5/6-note scales (already in brain), so the "7 scales" count in the guide is outdated.
- Scale-degree nudge (hold audition + press-turn SELECT) can be done silently with Shift + audition; SCALE flashes when a move is refused [guide p.53]. On 1.3.0 see Contradictions (audition + press SELECT opens the row editor).
- Clip length (Shift + turn HORIZONTAL): display shows bars:beats:16ths; columns past the end light dim grey; auto-scroll when extending past the right edge, auto-zoom when shrinking below half the grid [guide p.60].
- Double clip (Shift + press HORIZONTAL) auto-zooms out (e.g. 16th to 8th) and rewrites iterance on copied notes so the doubled clip sounds the same as before [guide p.61]. 1.3.0 same [src: model/note/note_row.cpp:2776 generateRepeats, 3096 new Iterance].
- Horizontal scroll moves a full 16-step page and does nothing if the clip has no more length; vertical scroll moves one row [guide p.58].
- Zoom range: in to 128th notes; press HORIZONTAL shows current resolution (e.g. 32ND-NOTES); position readout is bar:beat:16th [guide p.56-59].
- Cross-screen edit mode is stored per clip together with the zoom it was set at; turning it on in one clip does not turn it on in others [guide p.62].
- Probability: 5-100 % in 5 % steps [guide p.64]. 1.3.0 same: 20 steps [src: definitions_cxx.hpp:709 kNumProbabilityValues = 20]. Notes on the same step whose probabilities add to 100 % play exactly one of them; notes sharing the same % get a LATCHING option (display shows LATCHING, e.g. 65&65) so a note only plays if the earlier equal note played [guide p.64].
- Iterance presets run 1 of 2 up to 8 of 8 [guide p.65] (custom iterance in 1.3.0 already in brain).
- Live knob automation: overwrites on each loop pass while you turn; after you stop, it glides back to the original value so the loop stays smooth; turning an automated knob by hand overrides it until you let go; automation survives deleting the notes [guide p.66].
- Step automation (hold pad + turn gold knob) holds that value until the next note/step; any automated region makes the whole clip count as automated for that param [guide p.66, p.68].
- Automation copy/paste uses the time range of the view and rescales to the zoom; "NO AUTOMATION TO COPY" / "NO AUTOMATION TO PASTE" if empty; undo with BACK [guide p.67, p.69]. 1.3.0 string exists [src: gui/views/instrument_clip_view.cpp:1114].
- Delete one param's automation: Shift + press its gold knob shows "AUTOMATION DELETED" [guide p.69]. 1.3.0 [src: gui/views/automation_view.cpp:1604].
- New note velocity defaults to the last velocity used; range 0-127, default 64 [guide p.299] (Settings default velocity range 1-127 [guide p.276]).
- Copy/paste notes covers all notes in the visible columns at the current zoom, including rows above/below the screen [guide p.299].
- Two notes at the same probability form a group following the first note; "." on screen marks a probability group [guide p.299].
