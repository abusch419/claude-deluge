# Views and visualization: every way to see the music

Plain English: the Deluge is a 16x8 RGB pad grid plus two side columns (left = mute/launch, right = audition/section), two black encoders (scroll/zoom), two gold knobs, a SELECT encoder and a small screen. The grid is a window onto something bigger: you scroll and zoom it [video: aBeeDwukpTs]. Each "view" reuses the grid differently. Deeper reference: `../firmware/ui-and-playback.md` §1.

For Alex: while he drums, the most useful views are **song grid view** (launch whole sections with one tap), **performance view** (punch-in FX), and the **VU meter** to watch level. An agent can read which view is showing via the screen mirror SysEx (see midi-cv-and-remote.md).

## Song view (session), two layouts
Reach: press SONG. Switch layouts: hold SONG + turn SELECT, or `Song + Select` turn [cf §4.1.5]; default layout in Settings > Defaults > UI > Song > Layout.
- **Row layout** (classic). Each row is a clip; left column mutes/launches (green playing, red muted, flashing = armed); right column = section pads (colour = section). Tap a section pad to launch that section; Shift + section = immediate. Hold a clip + turn gold knobs edits that clip [doc: reference/shortcuts.mdx]. Official since forever.
- **Grid layout** (c1.0) [cf §4.1.5]. Columns = tracks (instruments), rows = clip variations, Ableton-style, up to 128 clips visible without scrolling. Right sidebar pads choose the mode:
  - Green = launch mode: pads arm/launch/mute like row-view launch pads; Shift + section pad launches a whole row now.
  - Blue = edit mode: pads open/create/delete clips; hold a clip + tap empty slot copies it; hold clip + turn VERTICAL = track colour.
  - Tap a mode pad = permanent; hold it = temporary.
  - Launched = full colour, unlaunched dim, soloing greys others.
  - c1.2: tapping an empty pad in a new track pops a clip-type picker (turn SELECT or press SYNTH/KIT/MIDI/CV; BACK cancels) [cl c1.2]. c1.3: default type setting in Settings > Defaults > UI > Clip Type [cl c1.3].
  - c1.3: the selected clip pulses; that is the clip MIDI Follow controls and the loop-recording target [cl c1.3].
  - c1.2 optional red/magenta loop pads (community setting LOOP) [cf §5].
  - Only one clip per section per track is visible in grid; arranger copy is row-view only [cf §4.1.5].
- Launch feedback (c1.2): white playhead over the last 16 steps before a scheduled launch (setting PLAY) and a bars/beats-remaining countdown on screen [cl c1.2].
- OLED song/arranger screen shows song name, tempo, root and scale (c1.2) [cl].

## Arranger view
Reach: tap SONG while in song view; tap SONG again to go back [src: gui/views/session_view.cpp:376-390, 689-693, via ../firmware/ui-and-playback.md §1.3].
- One row per instrument (track), time runs left to right; clip instances are placed by tapping pads, length by hold start + tap end, colour = which clip [doc: reference/shortcuts.mdx]. Shift + pad = unique "white" clip that exists only in the arranger [video: aBeeDwukpTs].
- Rendering (c1.2): bright head, dim loop points, dim blurred tails [cl].
- Start playback from the held clip pad (c1.3): hold a clip pad + PLAY [cl c1.3; video: 7n1SutbgmCc].
- Tempo automation lane (c1.2 record, c1.3 per-position edit: hold pad + turn TEMPO) [cl].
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
| Isomorphic | official | rows a 4th apart (row step default 5, adjustable 1-16) like a bass neck [video: aBeeDwukpTs] |
| In-Key | c1.0 | only scale notes |
| Piano | c1.3 | classic piano layout [cl c1.3] |
| Chord | c1.2 | in-scale chords, Column mode (substitutions) and Row mode (Launchpad Pro style); needs community setting CHRD; major-scale modes only [doc: chord_keyboard.mdx] |
| Chord Library | c1.2 | 12 chromatic columns, chord types stacked vertically; hold row + press-turn HORIZONTAL = voicing [doc: chord_keyboard.mdx] |
| Norns | c1.0 | monome grid emulation via midigrid on channel 16 (setting NORN) |
| Drum / kit velocity keyboard | c1.0, c1.3 zoom 13 levels | kit rows as blocks, velocity across the block; press-turn HORIZONTAL resizes [cl c1.3] |
- Sidebar controls (c1.1) [cf §4.4.1.5]: each sidebar column gets a control; hold its top pad + turn HORIZONTAL to change. Options: Velocity (red, momentary hold / tap sets default), Mod wheel (blue), Chords (green: play one note, get 5th/sus2/min/maj/sus4/m7/7/maj7), Song Chord Memory (cyan: hold chord + tap pad to store, saved in song; Shift + pad clears), Clip Chord Memory (purple), Scale Mode (yellow: hold = temporary scale), Song Macros. Demo [video: VuAESUsW8bw, WRPPImHKUEI].
- Highlight incoming notes (c1.0, setting HIGH): pads light with incoming MIDI velocity. For Alex: with his drum triggers routed in, the kit keyboard view would flash his hits [inferred].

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
Load screens for synths, kits, songs, samples show a QWERTY keyboard on the grid. A row above it holds **16 favourites** per file type: Shift + pad saves/clears, Shift + turn VERTICAL recolours. Settings > Defaults > UI > Keyboard > Favourites: off / 16 / 16 banks x 16 [cl c1.3; video: 7n1SutbgmCc].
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
- OLED can emulate 7-seg: community setting EMUL; in Toggle mode Shift + LEARN + AFFECT ENTIRE swaps [cf §5; src via ../firmware/ui-and-playback.md: hid/buttons.cpp:109-118].
- Everything non-display in 1.3 also works on 7-seg [video: 7n1SutbgmCc].

## Status screens worth knowing
- Settings > Voice usage: live / average / max voices while on that screen (c1.3, not in changelog) [src: gui/ui/menus.cpp:1051; video: 7n1SutbgmCc].
- Settings > Battery level (c1.3, setting BATT) [cl].
- Long-press SCALE shows root and scale without toggling (c1.3) [cl].
- Press HORIZONTAL shows zoom level; hold TAP TEMPO + press TEMPO shows swing interval [doc: reference/shortcuts.mdx, cf §3.4].

## Arranger workflow from RSKT Video Manual 06 (second pass) [video: X0cVBUjX0c4]
- Arranger rows follow track creation order, not song-view order; hold an audition pad and turn VERTICAL to reorder.
- An instance's first pad colour = the song-view section it came from. Tap the **tail** of an instance to enter that clip. Editing a coloured instance edits the song clip everywhere it's used; for a one-off (fill, automation for one passage) make it white first: Shift + tap the instance.
- While placing an instance, keep holding and turn SELECT to cycle that track's clips (by section colour) or a blank white clip.
- Clones of a clip in song view collapse onto one arranger row (same instrument).
- Move a clip between views: in song view hold a clip row and press SONG, then (still holding) slide it to a time position; in the arranger hold an instance's tail and press SONG to make it a song-view clip with a new section colour.
- Insert/delete time: scroll to the spot, Shift + turn HORIZONTAL right (insert) or left (delete).
- **Jam in the middle of an arrangement**: while the arrangement plays, press SONG to drop into song view and launch clips live; then return to the arranger, scroll to where you want to resume, HORIZONTAL (press) + PLAY, and it picks up once the current song-view loops finish [video: X0cVBUjX0c4].
- Shift-launched (instant) clips during record-to-arranger land wherever you hit them; nudge the instance afterwards (hold + turn HORIZONTAL).
For Alex: an arrangement for the fixed parts of a song plus a song-view jam for the open section is a strong live shape for drums + backing; the resume-at-a-point move keeps it on the bar [inferred from video].

## Automation editor extras (second pass) [video: fk2l-3OTRi4, RSKT on c1.0]
- In the automation editor, tapping one pad then another draws an interpolated ramp; press SELECT in the editor to toggle interpolation off/on before drawing.
- Hold a column and turn the upper gold knob to set an exact value; Shift + gold knob deletes that param's automation; HORIZONTAL + BACK still clears notes.
- Shift + CLIP returns to the overview, where automated params are lit; works per kit row (select the row, then CLIP).
- In song view, hold Shift + hold a clip and turn VERTICAL to recolour without entering it (c1.0).

## Recording audio into the arranger with stop points (second pass) [video: TR84StdwRrM, IBIPGdaVrDs, Ron Cavagnaro, c1.2]
- Turn on community setting Alt playback start (STAR): PLAY starts from the first column on screen; HORIZONTAL + PLAY then starts from the top of the song.
- Arranger audio take: hold an empty track's pad + press SELECT (audio), LEARN + pad for input with monitoring, hold RECORD and tap the track to arm it. Place an empty white "dummy" instance where the take should end; recording stops automatically when the playhead reaches it. Without a dummy, record until a reverb tail dies.
- Hold the new instance and press SONG twice to make it a song-view clip with a section colour (reusable, loopable); Shift + tap an instance makes a white one-off variation.
- Grid template for live instruments (IBIPGdaVrDs): one kit beat copied down every section row; one audio clip per column set up once (input, level, sidechain, pan L25 / centre / R25), then copied down all rows; save as a template song. Each row is then a section to fill with takes.
For Alex: the dummy-clip stop point lets an agent or bandmate punch in a fixed-length take without anyone touching the Deluge at the end [inferred].
