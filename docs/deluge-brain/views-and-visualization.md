# Views and visualization: every way to see the music

Plain English: the Deluge is a 16x8 RGB pad grid plus two side columns (left = mute/launch, right = audition/section), two black encoders (scroll/zoom), two gold knobs, a SELECT encoder and a small screen. The grid is a window onto something bigger: you scroll and zoom it [video: aBeeDwukpTs]. Each "view" reuses the grid differently [guide p.156]. Deeper reference: `../firmware/ui-and-playback.md` §1.

For Alex: while he drums, the most useful views are **song grid view** (launch whole sections with one tap), **performance view** (punch-in FX), and the **VU meter** to watch level. An agent can read which view is showing via the screen mirror SysEx (see midi-cv-and-remote.md).

## Song view (session), two layouts
Reach: press SONG ([device: 2026-11-17]: SESSION_VIEW gave `ui` session; SESSION_VIEW again in song view gave arranger; CLIP_VIEW in clip view gave automation; KEYBOARD in a clip gave keyboard_screen and in song view or arranger gave performance; a row's pad opened instrument_clip; device-checks.md r15 row 1). Switch layouts: hold SONG + turn SELECT, or `Song + Select` turn [cf §4.1.5]; default layout in Settings > Defaults > UI > Song > Layout.
- **Row layout** (classic). Each row is a clip; left column mutes/launches (green playing, red muted, flashing = armed); right column = section pads (colour = section). Tap a section pad to launch that section; Shift + section pad changes the clip's section/colour [src: gui/views/session_view.cpp:1142-1182; doc: reference/shortcuts.mdx:59]. Hold a clip + turn gold knobs edits that clip [doc: reference/shortcuts.mdx]. Official since forever.
- **Grid layout** (c1.0) [cf §4.1.5]. Columns = tracks (instruments), rows = sections (right column) [doc: features/community_features.mdx:591-592], Ableton-style, up to 128 clips visible without scrolling. Right sidebar pads choose the mode:
  - Green = launch mode: pads arm/launch/mute like row-view launch pads; Shift + section pad launches a whole row now.
  - Blue = edit mode: pads open/create/delete clips; hold a clip + tap empty slot copies it; hold clip + turn VERTICAL = track colour.
  - Tap a mode pad = permanent; hold it = temporary.
  - Launched = full colour, unlaunched dim, soloing greys others.
  - c1.2: tapping an empty pad in a new track pops a clip-type picker (turn SELECT or press SYNTH/KIT/MIDI/CV; BACK cancels) [cl c1.2]. c1.2: default type in Settings > Defaults > UI > Clip Type > New Clip Type [cl c1.2]; c1.3 extends it to row view [cl c1.3].
  - c1.3: the selected clip pulses; that is the clip MIDI Follow controls and the loop-recording target [cl c1.3].
  - c1.2 optional red/magenta loop pads (community setting LOOP) [cf §5].
  - Only one clip per section per track is visible in grid; arranger copy is row-view only [cf §4.1.5].
- Launch feedback (c1.2): white playhead over the last 16 steps before a scheduled launch (setting PLAY [cf §5]) and a bars/beats-remaining countdown on screen [cl c1.2].
- OLED song/arranger screen shows song name, tempo, root and scale (c1.2) [cl].

## Arranger view
Reach: tap SONG while in song view; tap SONG again to go back [src: gui/views/session_view.cpp:376-390, 689-693, via ../firmware/ui-and-playback.md §1.3].
- One row per instrument (track), time runs left to right; clip instances are placed by tapping pads, length by hold start + tap end, colour = which clip [doc: reference/shortcuts.mdx]. Shift + pad = unique "white" clip that exists only in the arranger; use it for a one-off (fill, automation for one passage) since editing a coloured instance edits the song clip everywhere [doc: reference/shortcuts.mdx:96; video: aBeeDwukpTs, X0cVBUjX0c4, TR84StdwRrM].
- Rendering (c1.2): bright head, dim loop points, dim blurred tails [cl].
- Start playback from the held clip pad (c1.3): hold a clip pad + PLAY [cl c1.3; video: 7n1SutbgmCc].
- Tempo automation lane (c1.2 record [cf §3.4]; c1.3 per-position edit: hold pad + turn TEMPO [cl c1.3]).
- Automation view for arranger (c1.1): song-level params over time [cl].
- Cross-screen auto-scroll follows the playhead (CROSSSCREEN button) [doc: manual/device_overview/controls.mdx].

## Clip view (instrument clip timeline)
Reach: tap a clip (row view: the clip pad; grid: blue mode or pad+CLIP in green with "select in green mode") or press CLIP. [doc: reference/shortcuts.mdx; cl c1.3]
- Synth/MIDI/CV: rows = pitches (scale mode shows only scale notes; SCALE toggles). Kit: rows = drum sounds. Columns = steps at current zoom. [guide p.33+]
- c1.3: note brightness = velocity (head stands out from tail in proportion) [cl c1.3]. Notes with changed prob/iter/fill turn yellow in the note editor [cl].
- TRIPLETS view button, CROSSSCREEN edits both screens at once [video: aBeeDwukpTs].
- Clip name shown with section prefix ("3: CHORUS"), unnamed = "SECTION N" (c1.3) [cl].

## Keyboard view (play live)
Reach: KEYBOARD in a clip. Change layout: KEYBOARD + turn SELECT [doc: chord_keyboard.mdx].
| Layout | Added | What it is |
|---|---|---|
| Isomorphic | official | rows a 4th apart (row step default 5 [guide p.54], adjustable 1-16 [src: gui/ui/keyboard/layout/column_controls.h:27-28, isomorphic.cpp:63-64]) like a bass neck [video: aBeeDwukpTs] |
| In-Key | c1.0 | only scale notes |
| Piano | c1.3 | classic piano layout [cl c1.3] |
| Chord | c1.2 | in-scale chords, Column mode (substitutions) and Row mode (Launchpad Pro style); needs community setting CHRD; major-scale modes only [doc: chord_keyboard.mdx] |
| Chord Library | c1.2 | 12 chromatic columns, chord types stacked vertically; hold row + press-turn HORIZONTAL = voicing [doc: chord_keyboard.mdx] |
| Norns | c1.0 | monome grid emulation via midigrid on channel 16 (setting NORN) |
| Drum / kit velocity keyboard | c1.0, c1.3 zoom 13 levels | kit rows as blocks, velocity across the block; press-turn HORIZONTAL resizes [cl c1.3] |
- Sidebar controls (c1.1) [cf §4.4.1.5]: each sidebar column gets a control; hold its top pad + turn HORIZONTAL to change. Options: Velocity (red, momentary hold / tap sets default), Mod wheel (blue), Chords (green: play one note, get 5th/sus2/min/maj/sus4/m7/7/maj7), Song Chord Memory (cyan: hold chord + tap pad to store, saved in song; Shift + pad clears), Clip Chord Memory (purple), Scale Mode (yellow: hold = temporary scale), Song Macros. Demo [video: VuAESUsW8bw, WRPPImHKUEI].
- Highlight incoming notes (c1.0, setting HIGH): In-Key and Isomorphic layouts light pads with incoming MIDI velocity; the kit keyboard is not one of them [cf §4.4.1.3]. For Alex: to see his drum hits, route them to a melodic clip in one of those layouts [inferred].

## Automation view
Reach: press CLIP again until it flashes blue, or Shift + CLIP, or audition + CLIP [doc: reference/shortcuts.mdx]. c1.0 for synth/kit/MIDI; c1.1 audio clips, arranger, patch cables [cl].
- Overview: every automatable param shown at its shortcut pad (lit if automated). Tap one to open the editor; columns = steps, height = value (bipolar params split top/bottom) [cl c1.1].
- Editor: tap a pad = set column; hold start + tap end = ramp; Shift + interpolation pad toggles smooth ramps; Shift + waveform pad = pad selection mode [cl c1.1].
- c1.3: copy LEARN + HORIZONTAL, paste Shift + LEARN + HORIZONTAL; MIDI CCs interpolate; X/Y/Z expression automatable [cl c1.3].

## Velocity view (c1.2, shortcut changed c1.3)
Reach (c1.3): hold an audition pad + press the VELOCITY pad [cl c1.3]. Edits velocity (and other per-note params) of one row like an automation lane [cl c1.2].

## Performance view (c1.1)
Reach: KEYBOARD in song or arranger view [cl c1.2: moved from pink grid mode]. 16 FX columns x 8 values; tap = latch, hold = momentary. Full details in performance-and-live.md.

## Waveform / sample views
- Shift + WAVEFORM pad in a sample sound shows the waveform; pads set start/end, loop start/end; hold loop start + tap loop end = loop lock (c1.0; lock icon on OLED c1.1) [cl].
- Audio clip view shows the recorded waveform across the grid; c1.3 press the start column to trim the start (setting TRIM), non-destructive; hold VERTICAL + turn HORIZONTAL scrubs [video: 7n1SutbgmCc, cl c1.3].
- Slicer: Shift + KIT, choose sample, Shift + SELECT for slice count; HORIZONTAL = lazy chop live (c1.0) [doc: reference/shortcuts.mdx].
- Browsing songs and samples shows a preview of the layout/waveform on the grid; press KEYBOARD to pin the keyboard/favourites instead (c1.3) [video: 7n1SutbgmCc].

## Browser and favourites (c1.3)
Load screens for synths, kits, songs, samples show a QWERTY keyboard on the grid. A row above it holds **16 favourites** per file type: Shift + pad saves/clears [video: 7n1SutbgmCc], Shift + turn VERTICAL recolours the selected favourite [src: gui/ui/browser/browser.cpp:1672-1681]. Settings > Defaults > UI > Keyboard > Favourites: off / 16 / 16 banks x 16 [cl c1.3; video: 7n1SutbgmCc].
For Alex: put his go-to backing songs on song favourites so a bandmate or agent can find them in one tap [inferred].

## Mod matrix on the grid
Shift + a destination pad, then Shift + a source pad (LFO, ENV, velocity, random, aftertouch, note, sidechain) and turn SELECT for depth; tapping a destination lights every source feeding it [video: aBeeDwukpTs]. Sound > Mod Matrix menu lists all active cables (c1.0) [cl]. c1.3 shortcut overlay: hold Shift to see the grid colour-grouped by section (setting OVER: menu only / menu + clip) [cf §5; video: 7n1SutbgmCc].

## VU meter (c1.1)
In song/arranger/performance view: turn AFFECT ENTIRE on, select the LEVEL/PAN gold button, press it again. Sidebar shows dB below clipping; top red = hard clip, second yellow = soft clip; keep at or below the 3rd pad from top (-4.5 dB) [cf §4.1.8].
For Alex: a quick check that the backing isn't clipping into the QU-16 before a jam [inferred].

## Screen: OLED vs 7-segment
- Two hardware screens: 4-character 7-seg (original) or 128x48 OLED (later units / retrofit). One .bin serves both [forum: github wiki Update-guide via search].
- OLED-only extras: horizontal menus (c1.3, up to 4 params at once; SYNTH/KIT/MIDI/CV pick an item, SCALE/CROSSSCREEN page, Shift + those jump menus; on by default) [cl c1.3]; custom icons/envelope/filter graphics [video: 7n1SutbgmCc]; param names on gold popups; song name/tempo/scale on song view; rounded corners option; load/save corner animation; screensaver (Blank, Starscape, Deluge) [src: gui/l10n/english.json:463-468].
- 7-seg conventions: a trailing dot = toggle on / unipolar cable / accidental / loop lock; root note on SCALE press, scale on release [cl].
- OLED can emulate 7-seg: community setting EMUL; when EMUL is not Hardware (Toggle or 7SEG), Shift + LEARN + AFFECT ENTIRE swaps [cf §5; src via ../firmware/ui-and-playback.md: hid/buttons.cpp:109-118].
- Everything non-display in 1.3 also works on 7-seg [video: 7n1SutbgmCc].

## Status screens worth knowing
- Settings > Voice usage: live / average / max voices while on that screen (c1.3, not in changelog) [src: gui/ui/menus.cpp:1051; video: 7n1SutbgmCc].
- Settings > Battery level (c1.3, setting BATT) [cl].
- Long-press SCALE shows root and scale without toggling (c1.3) [cl].
- Press HORIZONTAL shows zoom level; hold TAP TEMPO + press TEMPO shows swing interval [doc: reference/shortcuts.mdx, cf §3.4].

## Arranger workflow from RSKT Video Manual 06 (second pass) [video: X0cVBUjX0c4]
- Arranger rows follow track creation order, not song-view order [src: model/song/song.cpp:3322-3337, arranger rows are the output list; inferred that song-view clip moves do not touch it]; hold an audition pad and turn VERTICAL to reorder [guide p.161].
- An instance's first pad colour = the song-view section it came from. Tap the **tail** of an instance to enter that clip.
- Clones of a clip in song view collapse onto one arranger row (same instrument).
- Move a clip between views: in song view hold a clip row and press SONG, then (still holding) slide it to a time position; in the arranger hold an instance's tail and press SONG to make it a song-view clip with a new section colour.
- Insert/delete time: scroll to the spot, Shift + turn HORIZONTAL right (insert) or left (delete).
- **Jam in the middle of an arrangement**: while the arrangement plays, press SONG to drop into song view and launch clips live; then return to the arranger, scroll to where you want to resume, HORIZONTAL (press) + PLAY, and it picks up once the current song-view loops finish [video: X0cVBUjX0c4].
- Shift-launched (instant) clips during record-to-arranger land wherever you hit them; nudge the instance afterwards (hold + turn HORIZONTAL).
For Alex: an arrangement for the fixed parts of a song plus a song-view jam for the open section is a strong live shape for drums + backing; the resume-at-a-point move keeps it on the bar [inferred from video].

## Automation editor extras (second pass) [video: fk2l-3OTRi4, RSKT on c1.0]
- In the automation editor, tapping one pad then another draws an interpolated ramp; toggle interpolation with Shift + interpolation pad before drawing (1.3.0; plain SELECT opens the sound menu [src: gui/views/automation_view.cpp:1244-1246; doc: features/automation_view.mdx:190]).
- Shift + gold knob deletes that param's automation; HORIZONTAL + BACK still clears notes.
- Shift + CLIP returns to the overview, where automated params are lit; works per kit row (select the row, then CLIP).
- Recolour without entering: row view hold a clip's pad + Shift + turn VERTICAL [doc: reference/shortcuts.mdx:60]; grid view hold a column pad + turn VERTICAL, no Shift [video: fk2l-3OTRi4] (c1.0).

## Recording audio into the arranger with stop points (second pass) [video: TR84StdwRrM, IBIPGdaVrDs, Ron Cavagnaro, c1.2]
- Turn on community setting Alt playback start (STAR): PLAY starts from the first column on screen; HORIZONTAL + PLAY then starts from the top of the song.
- Arranger audio take: hold an empty track's pad + press SELECT (audio), LEARN + pad for input with monitoring (c1.2; 1.3.0 monitoring is the Player/Sampler/Looper mode, see kits-and-samples.md), hold RECORD and tap the track to arm it. Place an empty white "dummy" instance where the take should end; recording stops automatically when the playhead reaches it. Without a dummy, record until a reverb tail dies.
- Hold the new instance and press SONG twice to make it a song-view clip with a section colour (reusable, loopable).
- Grid template for live instruments (IBIPGdaVrDs): one kit beat copied down every section row; one audio clip per column set up once (input, level, sidechain, pan L25 / centre / R25), then copied down all rows; save as a template song. Each row is then a section to fill with takes.
For Alex: the dummy-clip stop point lets an agent or bandmate punch in a fixed-length take without anyone touching the Deluge at the end [inferred].

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Arranger: clearing the arrangement (HORIZONTAL + BACK) leaves the song-level arranger automation in place; open Shift + SONG (arranger automation overview) and HORIZONTAL + BACK there to clear it (see Defaults > Automation > Clear in settings-and-shortcuts.md). [video: rIPdeY7S2Kk, c1.1, "everything was preserved"]
- Song view (row or grid): holding a clip shows its track type and preset name on screen; holding an arranger audition pad shows the row's instrument type. [video: rIPdeY7S2Kk, c1.1, "we can see what track type it is and the pre set"]
- Isomorphic keyboard (row step 5) interval shapes: octave = 2 rows up + 2 right (or 3 up + 3 left); fifth = 1 up + 2 right; fourth = next row up (or 5 right); major third = 1 up + 1 left (or 4 right); minor third = 1 up + 2 left (or 3 right); minor 7th = 2 up from root; tritone = 1 up + 1 right. Chord shapes stay the same in every key. [video: vH12J-K8T9k, official era, "the major third is one diagonal left or four right"]
- Grid defaults (Shift + SELECT > Defaults > UI > Song > Grid): **Default active mode** = Green / Blue / Selection (Selection = whichever mode pad you last touched sticks), plus **Select in green mode** and **Empty pads = Unarm** (tap an empty pad in green mode to stop that track's clip) vs Create + Record. [video: WU07jmudBVQ, "change the default active mode to Green", c1.0; checked v1.3.0 src: gui/l10n/english.json:444-449, all four strings still there]
- Grid: hold one pad of a track column + turn VERTICAL recolours the whole track (any pad of the column works). [video: WU07jmudBVQ, "hold down that column you can change it to a different color"; also wBb4Eganhpg]
- Grid, c1.1-era: in blue mode, hold an empty pad (don't let go) and turn SELECT to pick a preset without entering the clip; while holding, press KIT for a kit clip or press SELECT for an audio clip. (c1.2+ shows a clip-type picker instead.) [video: avUcqCHGcUs, "hold it down so it doesn't jump in I can turn this"; WU07jmudBVQ]
- Velocity view, second way in: in clip view press CLIP to reach the automation overview, then tap the VELOCITY pad; the row's audition pad blinks to show which row you're editing. c1.2 only: on 1.3.0 that overview pad is Velocity Spread automation and velocity view is audition + VELOCITY only [cl c1.3]. [video: IiwvwLqUmq4, "press the track button again ... select the velocity pad", c1.2]
- Velocity view layout: each column is one note, pad height = velocity from 1 (bottom, almost silent) to 127 (top); tapping an empty column adds a note at that velocity; note tails show. [video: IiwvwLqUmq4, "each column starts from minimum to maximum velocity"]
- Velocity view ramp: hold one note's pad, then tap a different height on another note; velocities ramp between the two. [video: IiwvwLqUmq4, "it ramps the velocities between those two values"]
- New notes drawn in clip view take the last velocity you entered (not a fixed default). [video: IiwvwLqUmq4, "it remembered the last velocity I entered"]
- Launch countdown counts whole bars, then quarter notes during the last bar; the PLAY-setting mini playhead also shows inside **performance view**. [video: IiwvwLqUmq4, "in the last bar it counts quarter notes", c1.2]
- Chord keyboard, column mode: each column is a scale degree with in-scale chords stacked upward (maj, maj7, 6...); after the 7th degree the next column is the root an octave up. Two pads on the grid switch column/row mode; row mode has a yellow row of example chords. [video: IiwvwLqUmq4, c1.2]
- Chord Library: bottom row = single notes, chords stacked above; scroll VERTICAL; the last 2 columns change colour every 8 chords to show where you are [doc: features/chord_keyboard.mdx:111, 115]. With scale mode off it shows all 12 roots and every chord; press SCALE to light only the in-scale chords and dim the rest. [video: IiwvwLqUmq4, "press scale and now you'll see the lit pads are the ones that work"]
- c1.2 velocity view entry was: AFFECT ENTIRE off, hold the row's audition pad + press the VELOCITY pad; CLIP returns to clip view (brain already says c1.3 is audition + VELOCITY pad; this confirms the gesture and the CLIP exit) [video: hUF1IV93PvA] "hold down the high hat and press velocity" (c1.2)
- In c1.1 grid view, performance view was the pink sidebar pad: tap toggles, hold = momentary peek, release returns to grid (moved to KEYBOARD in c1.2) [video: YykJfzpjMIM] "if I hold the pad down we can see we're in performance" (c1.1)
- Chord keyboard: switch between COLUMN and ROW mode with Shift + turn HORIZONTAL (also cycles via KEYBOARD + SELECT); checked in 1.3 docs `features/chord_keyboard.mdx:89` [video: lBg1vCwBG0o] "switch modes by holding shift and turning left right" (c1.2).
- Chord keyboard and chord library feed the arpeggiator: with arp on, a pressed chord pad arpeggiates [video: lBg1vCwBG0o] ~mid video (c1.2).
- Automation editor: both gold knobs set the same selected param (they are identical there); hold a step pad + turn a gold knob to set that step's exact value and audition it [video: P6d6wghIYNA, fk2l-3OTRi4] "the two knobs are actually identical" (c1.0).
- Automation view status: CLIP button solid = clip view, blinking = automation view; grey pads = automatable params [video: P6d6wghIYNA] "if it's blinking we're in automation view" (c1.0).
- VU meter: the c1.1 video also shows it in keyboard view; 1.3.0: Song/Arranger/Performance only, AFFECT ENTIRE on [doc: features/community_features.mdx:672-681]; reach: press the LEVEL/PAN (volume) pair button twice until it blinks, press again to hide; he keeps the top two pad rows (top 4 pads) unlit for mastering headroom [video: gxnK2XJthYo] "press it again so that it's blinking" (c1.1; brain says AFFECT ENTIRE on first, not mentioned here).
- Kit velocity keyboard (KEYBOARD in a kit clip): blocks per row, lower-left pad = lowest velocity, upper-right = highest; turn VERTICAL to reach other kit rows; KEYBOARD again exits [video: P6d6wghIYNA] "lower left pads are lowest velocity" (c1.0).
- In the automation editor, Shift + another param's shortcut pad switches straight to editing that param without going back to the overview [video: J8hibZYJhoY "hold down the shift key and select a different parameter", c1.0]
- Gold-knob value popups (c1.0) are the way to read AFFECT ENTIRE kit/song values (e.g. kit master volume) so two copies of a kit can be matched exactly; those affect-entire params have no Shift+pad shortcut [video: w7V77KJp5VE ~mid "now it's as easy as just taking note of the value"]
- Horizontal menus (c1.3): a Shift + param pad (e.g. Shift + REVERB AMOUNT) opens that param's whole menu page with it selected, so the neighbouring params are one SYNTH/KIT/MIDI/CV press away [video: 7n1SutbgmCc "opens the reverb menu with amount selected"]
- Settings > Battery level shows a rough percentage plus millivolts; reads FULL while on USB power; accuracy drops as the battery gets low [video: 7n1SutbgmCc "rough battery percentage remaining with millivolts"]
- Audio clip trim start (c1.3): the start column turns green when pressed; UNDO restores the full clip [video: 7n1SutbgmCc "the column turns green"]
- Automation editor: turn SELECT to step to the next automatable param without going back to the overview [doc: reference/shortcuts.mdx:213; video: o1Qd8JCBEJ8, P6d6wghIYNA]. "just use this knob to switch to the next feature" (c1.0).
- Keyboard view (isomorphic): holding a pad lights every octave of that note; with scale mode off only the root-note pads are lit. [video: xnxtueSoPOQ] "if we hold down that note ... the octaves for that note light up" (official era).
- Keyboard view: set the root by holding SCALE and pressing a keyboard pad (not only SCALE + turn SELECT). [video: xnxtueSoPOQ] "i'm going to hold scale and press e" (official era; not checked in 1.3 source).
- Chord Library layout: turn VERTICAL for more chord types, the last 2 columns change colour every 8 chords [doc: features/chord_keyboard.mdx:111, 115]; 32 chords per root in all. [video: Jc2ntpQP1mc] "in all there are 32 different chords" (c1.2)
- Kit velocity keyboard (c1.2): selecting a pad selects that kit row, so you can edit its FX (reverb, delay) right there. Brain lists "row select" only. [video: Jc2ntpQP1mc] "you do have the ability to tailor The Sounds" (c1.2)
- Automation editor pad selection: pick two columns, then lower gold sets the left value and upper gold the right (exact values) [doc: features/automation_view.mdx:285-287, :309; src: gui/views/automation/editor_layout/mod_controllable.cpp:668-673]; see sequencing.md. this video toggles it by pressing an encoder (which one unclear). [video: RGRlln8OW1s] "if I click down on this knob we have pad selection on" (c1.x)

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- Keyboard view: pressing a note also lights the same note an octave up and down [guide p.54].
- Guide says scale mode and keyboard view are not available for kits [guide p.110]. 1.3.0 differs: kit keyboard views exist (kit pad size press-turn HORIZONTAL c1.3) [cl c1.3; brain settings-and-shortcuts.md:78].
- Arranger zoom: press HORIZONTAL to show the grid resolution, press-turn it to change (2nd ... 64th); guide says 2nd is default [guide p.160].
- Arranger PLAY plays from the start; hold HORIZONTAL + PLAY plays from the scroll position; muted rows show yellow in the playhead column [guide p.159].
- Entering a clip from an instance tail and pressing PLAY there starts the arrangement from that instance; SONG returns to the arranger [guide p.158, 165].
- New instances default to the section colour of the last placed instance [guide p.158].
- Hold an instance pad + turn SELECT to cycle that track's clips (by section colour) or WHITE, a blank empty clip not shown in song view, on that row's instrument [guide p.159, 162; video: X0cVBUjX0c4].
- Arranger audition pads play the synth root note or kit sound (audio tracks silent); holding shows the preset name [guide p.156, 158].
- Delete a track: hold audition + SAVE; the screen says so if the instrument cannot be deleted [guide p.161].
- Clips can't go to clip view via CLIP from the arranger; go through song view or tap an instance tail [guide p.157].
- Isomorphic keyboard chord shapes chart (intervals, triads, sus2/sus4, aug, dim) [guide p.319-320]; pictures only, no text worth copying.
