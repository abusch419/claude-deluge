# Sequencing

Plain English: every clip is a looping pattern of any length. You paint notes on the grid, play them in live (record), or let generators (arp, euclidean, probability, randomizer) vary them. Clips run independently, so a 7-step clip against a 16-step clip makes polyrhythms [video: Z9s4UsW9vpo].

For Alex: backing parts that vary a little each bar (probability, iterance, fill, arp randomizer) sound less like a loop under live drums. Fill notes on SYNC-SCALING (or a footswitch MIDI command) let him trigger a drum-fill-friendly variation while playing. Remote note writing (`writeNotes`) needs an r-build; see midi-cv-and-remote.md.

## Step editing (official)
In clip view [doc: reference/shortcuts.mdx]:
- Tap pad = add/remove note. Hold start + tap end (same row) = length. Hold first column + tap last = full-screen drone. [guide: sequencing chapter p.33+]
- Hold note + turn HORIZONTAL = velocity. Hold note + press-turn HORIZONTAL = nudge. Hold note + turn VERTICAL = note repeat (ratchet-like). [src: gui/views/instrument_clip_view.cpp:6730-6744 velocity/nudge; 6422-6425 note repeat]
- Hold note + gold knob = per-note parameter lock (automation on that step) [video: aBeeDwukpTs].
- Shift + turn HORIZONTAL = clip length; Shift + press HORIZONTAL = double clip and copy content; VERTICAL + turn HORIZONTAL = shift whole clip; HORIZONTAL + BACK = clear clip. [doc: reference/shortcuts.mdx; src: gui/views/instrument_clip_view.cpp:735-748 Shift + press HORIZONTAL doubles]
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
- Recording quantize is a setting (Settings > Recording > Quantize: 16th, 32nd, 64th, zoom, off) and is not tied to zoom.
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
- Automation with exact ramp ends: hold two step pads, lower gold sets the left value, upper gold the right value [video: fk2l-3OTRi4]. The interpolation toggle (press SELECT in automation view) only affects newly drawn automation; redraw after switching [video: fk2l-3OTRi4, P6d6wghIYNA].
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
