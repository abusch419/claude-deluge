# Settings and shortcuts cheat sheet (community firmware 1.3.0)

Plain English: Shift + SELECT opens Settings from anywhere. SELECT alone opens the menu for whatever you're in (song menu in song/arranger view, sound menu in a clip). Hold BACK to leave any menu; SONG also jumps out (c1.3). Most things are "hold X + do Y". Older combos changed in 1.3 are flagged.
Sources: `[doc: reference/shortcuts.mdx]` (community shortcuts table, "Updated as of c1.0.0" [doc: reference/shortcuts.mdx:9]), [cl], [cf], source where marked. The device companion page (`reference/deluge_companion.mdx`, data under `website/src/components/deluge_companion/data/shortcuts/`) has the same by area.

## Settings menu (Shift + SELECT) top level [src: gui/ui/menus.cpp:1896-1912]
Actions (c1.3 reset menu) · CV · Gate · Trigger clock · MIDI · Defaults · Pads · Sample browser preview · Play cursor (labelled flash status in the source: Fast / Disabled / Slow [src: gui/ui/menus.cpp:1046; gui/menu_item/flash/status.h:37-39]; guide calls it Fast / Off / Slow [guide p.277]) · Recording · Community features · Battery level (c1.3) · Voice usage (c1.3) · Firmware version.
[device: 2026-11-17] Same list and order on Alex's device; the labels read SAMPLE PREVIEW and PLAY-CURSOR, and the menu reopens on the last item used. Voice Usage shows LIVE, AVG and MAX (14 / 14 / 18 while Psych Run plays). Count-in (Recording) is 1 bar (device-checks.md r15 row 20).
- MIDI [src: gui/ui/menus.cpp:1232]: Clock, MIDI Follow, Select kit row, Thru, Transpose, Takeover, Commands (global commands), Input differentiation, Devices (per port: thru and relative CC in c1.3 [cl]; MPE and clock per device [inferred]).
- Defaults [src: gui/ui/menus.cpp:1438]: UI (song layout + grid options, clip type, keyboard incl. sidebar controls and favourites, accessibility, use sharps [cl]), Automation, Tempo, Swing amount, Swing interval, Key, Scales (init scale, active scales), Velocity, Magnitude (resolution), Bend range, Metronome volume, Patch cable polarity, Startup song, Pad brightness, Slice mode, High CPU indicator (cl c1.2 says removed, but 1.3.0 source still has it, default off [src: gui/ui/menus.cpp:1413,1456; storage/flash_storage.cpp:374]), Hold press time, Screensaver.
- Recording [src: gui/ui/menus.cpp:1033]: Count-in, Quantize, Margins, Monitor mode, Threshold recording.

## Community features menu (Settings > Community Features; 7-seg FEAT) [cf §5]
Drum randomizer (DRUM) · Fine tempo knob (TEMP, on) · Quantize (QUAN) · Catch notes (CATC, on) · Delete unused kit rows (UNUS) · Alt golden knob delay params (DELA) · Allow insecure develop sysex (SYSX: firmware load, keep OFF) · Sync scaling action (SCAL: Fill) · Highlight incoming notes (HIGH) · Norns layout (NORN) · Sticky shift (STIC) · Light shift (LIGH) · DX7 engine (DX7) · Emulated display (EMUL) · KB view sidebar menu exit (EXIT) · Launch event playhead (PLAY) · Chord keyboards (CHRD) · Alt playback start (STAR) · Grid view loop pads (LOOP) · Alt tap tempo (TAPT) · Horizontal menus · Rounded corners · Trim from start of audio clips (TRIM) · Show battery level (BATT) · Shortcut overlay (OVER). Alex's r-builds add USB Remote Control (REMO, default off) (`docs/firmware-notes.md`).
Saved to `SETTINGS/CommunityFeatures.XML`.

## Global
| Action | Buttons |
|---|---|
| Settings | Shift + SELECT |
| Undo / redo | BACK / Shift + BACK |
| Exit menu | hold BACK (c1.1); SONG (c1.3) |
| Tempo / fine tempo | turn TEMPO / press-turn TEMPO (swapped by TEMP setting) |
| Swing amount / interval | Shift + turn TEMPO / hold TAP TEMPO + turn TEMPO (c1.2) [guide p.282] |
| Tap tempo | tap TAP TEMPO (4 taps with TAPT, c1.3) |
| Metronome | Shift + TAP TEMPO [guide p.282] |
| Nudge clock (one MIDI clock, shows NUDGE) | HORIZONTAL + turn TEMPO [guide p.243, p.282] |
| Pad brightness (temporary) | Shift + LEARN + turn VERTICAL [guide p.281]; persistent: Settings > Defaults > Pad Brightness, 4-100 in steps of 4, default 100 (c1.1) [src: gui/menu_item/defaults/pad_brightness.h:27-41; definitions_cxx.hpp:104-105; storage/flash_storage.cpp:740; video: gxnK2XJthYo] |
| Swap OLED / emulated 7-seg | Shift + LEARN + AFFECT ENTIRE (EMUL = Toggle) |
| Zoom / show zoom | press-turn HORIZONTAL / press HORIZONTAL |
| Play from screen | HORIZONTAL + PLAY (CROSSSCREEN + PLAY with accessibility setting, c1.3) |
| Play arranger from a clip pad | hold clip pad + PLAY (c1.3) |
| Threshold recording mode | RECORD + turn SELECT (c1.3) |
| Resample / loop resample | Shift + RECORD / RECORD + PLAY twice |
| Audio export (stems) | SAVE + RECORD while stopped (c1.2; in kit = drums c1.3) |
| Load song / at current tempo | LOAD, turn SELECT, LOAD / ... TEMPO + LOAD |
| New song | Shift + LOAD, then LOAD |
| Delete song (in browser) | Shift + SAVE |
| Favourite in browser | Shift + favourite pad; recolour Shift + turn VERTICAL (c1.3) [src: gui/ui/browser/browser.cpp:1672-1676] |

## Song view
| Action | Buttons |
|---|---|
| Row / grid layout | hold SONG + turn SELECT |
| To arranger and back | SONG [src via ../firmware/ui-and-playback.md §1.3] |
| Song menu | SELECT |
| Performance view | KEYBOARD (c1.2) |
| Record into arranger | hold RECORD + press SONG (clears arrangement after scroll point) [src: session_view.cpp:258-271] |
| Launch/mute armed / instant | launch pad / Shift + launch pad |
| Solo armed / instant | HORIZONTAL + launch pad / HORIZONTAL + Shift + launch pad [src: gui/views/view.cpp:2826-2832; guide p.283] (shortcuts.mdx:66 drops HORIZONTAL) |
| Section launch / repeats | tap section pad / section pad + turn SELECT |
| Change clip section (and colour) | Shift + section pad (moves the clip to the next section; clears undo history) [src: gui/views/session_view.cpp:1142-1183; guide p.301] |
| Move row | hold row pad + turn VERTICAL |
| Clone clip | hold clip + tap pad of another row |
| Delete clip | hold clip + SAVE |
| Clip settings (mode, name, convert to audio) | hold clip (grid) / status pad (row) + SELECT (c1.2) |
| Create audio clip | empty clip pad + SELECT |
| Audio input source | hold LEARN + press clip |
| Audio clip mode (player/sampler/looper) | hold audio clip + turn SELECT, or turn SELECT in audio clip view (c1.3) [src: gui/views/session_view.cpp:1345-1347, audio_clip_view.cpp:734-745; video: 7n1SutbgmCc] |
| Overdub take / layering | hold RECORD + pad (or audition pad) of the row below |
| Tempo from audio clip | TEMPO + clip pad |
| Master transpose / interval | press-turn VERTICAL / Shift + press-turn VERTICAL (c1.1) |
| VU meter | AFFECT ENTIRE on, select LEVEL/PAN, press it again (c1.1) |
| Master compressor | AFFECT ENTIRE on, SIDECHAIN/REVERB pair, upper gold [doc: reference/shortcuts.mdx:72]; press it for FULL mode [doc: features/community_features.mdx:528-530]; see fx-and-mixing.md |
| Grid modes | right sidebar pads: green launch, blue edit (tap = permanent, hold = temporary) |
| Grid instant row launch | Shift + section pad (green mode) |
| Macro from clip view | hold SONG + left sidebar pad (c1.2) |

## Arranger
Place instance: tap pad · length: hold start + tap end · move: hold + turn HORIZONTAL · change clip: hold + turn SELECT · unique white copy: Shift + pad · enter clip: tap a non-first pad of an instance · mute track: mute pad · solo: HORIZONTAL + mute pad · new/changed instrument: hold audition + turn SELECT or SYNTH/KIT/MIDI/CV · delete track: hold audition + SAVE · clear arrangement: HORIZONTAL + BACK · insert/delete time: Shift + HORIZONTAL (all automation, c1.3) · tempo automation: record + turn TEMPO; at a spot: hold pad + turn TEMPO (c1.3); delete: Shift + TEMPO (c1.2) · quantize/humanize track: hold audition + turn TEMPO. [doc: reference/shortcuts.mdx:87-110; insert/delete with all automation cl:255, cl:345; tempo automation cl:46-48, cl:655; guide p.283-284, p.310] Insert/delete time: counter-clockwise deletes (notes falling off the left are deleted, BACK undoes); applies to the visible screen [guide p.310; video: X0cVBUjX0c4].

## Clip view
Colour Shift + turn VERTICAL · preset/channel: turn SELECT · length Shift + turn HORIZONTAL · double Shift + press HORIZONTAL (zooms out first if not fully zoomed out) · shift contents VERTICAL + turn HORIZONTAL · clear HORIZONTAL + BACK · direction Shift + DIRECTION pad · name Shift + NAME pad (c1.2; kits need AFFECT ENTIRE [cl:583]; c1.3 opens Actions > Edit Name [cl:42, cl:69]) · note length hold start + tap end · velocity hold note + turn HORIZONTAL · repeat hold note + press-turn VERTICAL (plain turn moves pitch) · nudge hold note + press-turn HORIZONTAL · probability hold note + turn SELECT left · iterance hold note + turn SELECT right · fill hold note + SYNC-SCALING (c1.3) · note editor hold note + press SELECT (c1.3) · row editor hold audition + press SELECT (c1.3) · copy LEARN + HORIZONTAL · paste Shift + LEARN + HORIZONTAL · paste gently Shift + CROSSSCREEN + HORIZONTAL (c1.1) [doc: features/community_features.mdx:1181-1184, features/save_load_patterns.mdx:120] · per-note param hold note + gold · delete automation Shift + gold · copy/paste automation LEARN (+ Shift) + gold · euclid events hold audition + press-turn VERTICAL · row length hold audition + turn HORIZONTAL · rotate hold audition + press-turn HORIZONTAL · screen transpose HORIZONTAL + turn VERTICAL (c1.0; current screen only since c1.3 [cl:289]) · octave press-turn VERTICAL · semitone nudge Shift + press-turn VERTICAL · scale on/off SCALE · cycle scales Shift + SCALE · root SCALE + audition · show root/scale long-press SCALE (c1.3) · learn user scale LEARN + SCALE (c1.2) · automation view CLIP again / Shift + CLIP / audition + CLIP · velocity view audition + VELOCITY pad (c1.3) · save/load pattern SAVE/LOAD + HORIZONTAL (c1.3) · blank synth Shift + SYNTH · save preset SAVE + SYNTH/KIT · load preset LOAD + SYNTH/KIT/MIDI · sound menu SELECT or Shift + shortcut pad. [doc: reference/shortcuts.mdx; fill cl:78; note/row editor cl:79-81; show root/scale cl:284; learn user scale cl:595; velocity view cl:339; save/load pattern cl:243-245]

## Kit clip
Load sample audition + LOAD · synth into row audition + SYNTH · save row as synth audition + SAVE · row to MIDI audition + MIDI (upper gold note, lower gold channel) · row to gate audition + CV · row colour Shift + audition + turn VERTICAL · move row audition + mute pad + turn VERTICAL · delete row hold row + SAVE · delete unused rows KIT + Shift + SAVE · random sample LOAD + RANDOM pad (c1.3; LOAD + audition + RANDOM for chosen rows; LOAD + AFFECT ENTIRE + RANDOM for all) · record into row audition + RECORD · slicer Shift + KIT, choose, Shift + SELECT; lazy chop HORIZONTAL · kit FX menu AFFECT ENTIRE + SELECT · kit drum export SAVE + RECORD (c1.3). [doc: reference/shortcuts.mdx; random sample cl:313-316 (shortcuts.mdx:184 still has the old AUDITION + RANDOM); kit FX menu cl:834; kit drum export cl:240]

## Keyboard view
Enter KEYBOARD · layout KEYBOARD + turn SELECT · scroll turn HORIZONTAL · row step Shift + turn HORIZONTAL (shortcuts.mdx says "note offset"; 1.3.0 source changes row interval [src: gui/ui/keyboard/layout/isomorphic.cpp:59-68, in_key.cpp:55-64]) · root SCALE + turn SELECT · sidebar control: hold top sidebar pad + turn HORIZONTAL · kit pad size press-turn HORIZONTAL (c1.3). [doc: reference/shortcuts.mdx; sidebar control cl:844 (c1.1); kit pad size cl:366-368]

## Performance view
Tap = latch, hold = momentary · clear held HORIZONTAL + BACK · edit values/params Shift + KEYBOARD · save/load layout SAVE/LOAD + KEYBOARD · menu SELECT. [doc: features/performance_view.mdx:44,64,68,74,84-85,91]

## Gold knob presses
Cutoff/res: upper = LP/HP/EQ target, lower = slope · delay: upper = ping-pong, lower = digital/analog (DELA swaps to sync type/rate [cf:267-271]) · sidechain/reverb: upper = compressor sync, lower = room size · mod rate/depth (affect entire): upper = type, lower = depth/offset/feedback · stutter: upper = engage; press-turn = ramp. [doc: reference/shortcuts.mdx]

## Shift + pad shortcut map (sound shortcuts) [src: gui/ui/menus.cpp:1919-1937]
Columns x = 0..15 left to right; within a column, items listed from y = 0 (bottom row) to y = 7 (top) [y orientation inferred].
| x | y0 .. y7 |
|---|---|
| 0 | sample1: repeat, reverse, time stretch, pitch/speed, recorder, file, interpolation, start (end when editing) |
| 1 | sample2: same |
| 2 | osc1: volume, transpose, type, pulse width, phase, feedback, wave index, noise |
| 3 | osc2: volume, transpose, type, pulse width, phase, feedback, wave index, osc sync |
| 4 | mod1: volume, transpose, -, -, phase, feedback, -, sequence direction |
| 5 | mod2: volume, transpose, -, -, phase, feedback, mod destination, stutter rate (layer 2: y7 stutter direction) |
| 6 | volume, master transpose, vibrato, pan, synth mode, sample-rate reduction, bitcrush, saturation |
| 7 | portamento, polyphony, priority, unison detune, unison number, compressor threshold, -, wavefold (layer 2: y1 polyphonic voice count, y4 unison stereo spread, y5 compressor ratio) |
| 8 | ENV1 release, sustain, decay, attack; LPF morph, mode, resonance, frequency (layer 2: y0-3 ENV3 release, sustain, decay, attack) |
| 9 | ENV2 release, sustain, decay, attack; HPF morph, mode, resonance, frequency (layer 2: y0-3 ENV4 release, sustain, decay, attack) |
| 10 | sidechain release, sync, volume, attack, shape, send; bass, bass freq |
| 11 | arp rate, sync, gate, octaves, preset; edit name; treble, treble freq |
| 12 | LFO1 rate, sync, type; mod FX type, offset, feedback, depth, rate (layer 2: y0-2 LFO3 rate, sync, type) |
| 13 | LFO2 rate, sync, type; reverb amount, pan, width, damping, room size (layer 2: y0-2 LFO4 rate, sync, type) |
| 14 | delay rate, sync, analog, feedback, ping-pong, -, -, - |
| 15 | (mod source column; Shift + pad opens) -, velocity spread (VELOCITY pad), randomizer lock (RANDOM pad), randomizer note probability (NOTE pad), -, -, -, - (c1.3) [pad positions match cl:152-160 "new shortcuts", which calls the VELOCITY item "velocity probability"; source is spreadVelocityMenu] |
Layer 2 items come from the second-layer table [src: gui/ui/menus.cpp:1939-1956]. The source table has 16 x-columns (0-15); in column 15 a plain press is a patch-cable source, Shift + press opens these menus. Verify on the device before injecting presses by position [inferred y orientation].

## Extra combos found in the second pass (videos + docs)
| Action | Buttons | Source |
|---|---|---|
| New DX7 synth (only way to create one) | CUSTOM 1 (gold-strip button) + SYNTH | [doc: dx_synth.mdx:51-53; video: IiwvwLqUmq4] |
| Select a kit row / pad without sounding it | Shift + audition pad | [video: 7HK8_cKsAOY, 8nixFhgpAZ4] |
| Open any sound shortcut without Shift | audition pad + shortcut pad (instrument clip view; not after per-row editing while that pad is held) | [video: pd1KYLvXVuE; src: gui/ui/sound_editor.cpp:1489-1492, gui/views/instrument_clip_view.cpp:1909-1921] |
| Toggle an on/off menu item without entering it | press SELECT on the item (dot / checkbox = on, c1.2) | [video: IiwvwLqUmq4] |
| Velocity view: next row | turn VERTICAL while in velocity view | [video: IiwvwLqUmq4] |
| Learn a gold-knob param to a controller / unlearn | hold LEARN + turn controller knob / Shift + LEARN + turn (UNL) | [video: J6wCv4PXKNo] |
| Learn controller notes to a sound / unlearn | hold LEARN + hold audition pad (clip) or clip row (song), play a key; repeat to unlearn | [video: J6wCv4PXKNo] |
| Clone preset as a separate instance | LOAD + SYNTH/KIT, hold LOAD until CLONE, LOAD | [video: aNBUDid9FiU] |
| Save kit preset | hold SAVE + KIT | [video: 8LKPtX4o210] |
| Slice / multisample / wavetable on load | in the browser long-press SELECT: ALL / SLICE (kit), MULTI (folder), WAVE (file) | [video: 8LKPtX4o210, oSLIhBLWnJM, 3M_LwDUKYt8] |
| Clear an audio clip, keep its FX | HORIZONTAL (press) + BACK in the audio clip | [src: gui/views/audio_clip_view.cpp:425-436; video: wBb4Eganhpg] (sample cleared, knob/FX settings kept; automation cleared unless the automation-clear default says otherwise) [src: model/clip/audio_clip.cpp:1296-1313] |
| Delay an armed launch by N loops | hold launch pad while arming + turn SELECT | [video: aNBUDid9FiU] |
| Move clip song view <-> arranger | hold clip row (song) or instance tail (arranger) + SONG | [video: X0cVBUjX0c4, TR84StdwRrM] |
| Arm a track/clip for recording | hold RECORD + tap its launch/audition pad (state shown while RECORD held) | [guide p.176; video: JoLCEb-pv-A] |
| CPU warning | PLAY button blinks when voices are being culled (High CPU indicator setting, in Settings > Defaults, off by default) | [video: gxnK2XJthYo; src: processing/engines/audio_engine.cpp:507, gui/l10n/english.json:943] |
| Clear an armed launch countdown | press SELECT while the countdown number shows (turn SELECT to change it) | [guide p.140] |
| Rename a kit sound / an arranger track | Shift or audition + NAME pad / audition + NAME (arranger) | [guide p.30] |
| Manual tempo double/half against incoming clock | hold LEARN + turn TEMPO | [guide p.250] |

## Pass 6: Guidebook 4.1 System chapter (p.276-290), with community changes
- Settings defaults for new songs: tempo, swing, key, scale (incl. RANDOM), velocity (default 64), resolution (96...6144, default 384), bend range 0-96 semitones (default 12), swing interval (16th) [guide p.276]. Only swing interval is stored in the song; the rest are machine settings [guide p.277].
- Pad colours for mute/launch states (active, muted, stopped, soloed) in Settings > Pads > Colours [guide p.276, p.281].
- Display refresh for filming: hold CLIP + turn SELECT (keep between 8 and 200); not saved [guide p.281]. (Guide era: pad brightness was not saved either; 1.3 has the persistent Defaults item, see Global.)
- Factory reset: hold SELECT while powering on [guide p.277; src: deluge.cpp:770-793]. On 1.3 there is also Settings > Reset (flash, community features, MIDI Follow, MIDI devices, factory) [cl c1.3]. **Agents never do either.**
- Firmware update: one `.bin` in the card root, hold Shift while powering on [guide p.279-280]. **Never an agent action, and never before a show** (`../../CLAUDE.md`).
- CPU (official notes, still the right mental model on 1.3): under load the Deluge drops voices, releasing and oldest first. Rough capacity: ~110 plain sample voices or ~64 simple synth voices. Heaviest: analog delay, time stretch, independent pitch/speed (incl. live input), unison (multiplies), arps in POLY with long release. Every loaded sound costs a little even when silent; 50-100+ loaded sounds starts to hurt, so don't import huge sample folders as kits. A multisample counts as one sound [guide p.288]. On 1.3, check Settings > Voice usage [src: gui/ui/menus.cpp:1051].
- Interpolation: 16-point windowed sinc since official 2.1; under CPU overload it may fall back to linear [guide p.289].
- RAM 64 MB for synths, params and notes (over 2 million notes); samples stream from the card. Ejecting the card mid-play stops playing samples until reinserted [guide p.289]. Loading a sample-heavy song while another plays can drop sounds for the first seconds [guide p.289].
- USB host: needs DC power (not battery); one hub, up to four devices ("MAXIMUM NUMBER OF USB DEVICES ALREADY HOSTED"); reboot before reconnecting a computer [guide p.290].
- Official quick reference extras: 1 BPM steps = push-turn TEMPO (community fine tempo makes plain turns 1 BPM; push-turn is then coarse) [guide p.282; cl c1.0].

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Settings > Defaults > Automation has five toggles: Interpolation, Clear, Shift, Nudge Note, Disable Audition Pad Shortcuts. With Clear on (default), HORIZONTAL + BACK in arranger/clip view clears only clips/notes, not automation; clearing inside automation view clears only automation (kits: AFFECT ENTIRE on = kit-level lanes, off = row lanes). Set Clear to Disabled for the old "clear everything" behaviour. [video: rIPdeY7S2Kk, c1.1, "we can change that from shift select defaults automation and clear"; checked fw-v1.3.0 src/deluge/gui/ui/menus.cpp:1366-1391 and website docs features/automation_view.mdx:401-445]
- Shift + param pad edits silently; holding an audition/note pad + the same param pad edits while you hear the sound (better while sound-designing, Shift better live). [video: -ObZ4nY6agc, official v2, "if you hold shift down you don't hear the sound"]
- Sticky Shift (STIC, c1.0): a short tap latches Shift on (LED stays lit) so you can step through many Shift + pad params without holding; a long press acts as normal momentary Shift and does not latch. Docs: "tapping Shift will lock shift ON unless another button is also pressed" [cf §4 line 286]. Tap/hold threshold = Settings > Defaults > Hold press time (c1.1) [cf line 393] [video: w7V77KJp5VE "a long press means you don't want it sticky"]
- Accelerated Shift (c1.0): Shift + turn SELECT steps parameter values by 5, as well as menu lists (brain says "jump +/-5 in lists" only) [video: w7V77KJp5VE "if you hold shift ... this is by fives"; also J8hibZYJhoY "values and menus faster, 5 at a time"]
- Keyboard view (In-Key / isomorphic): SCALE + press SELECT changes the scale; SCALE + turn SELECT changes root (c1.0) [video: J8hibZYJhoY "hold down the scale button and press the selection button"; checked fw-v1.3.0 docs community_features.mdx:1024-1025, still documented]
- Once clip mode (c1.1): set it by holding a row's mute pad + SELECT [video: k_PtJMUhgh0] "holding the mute P of a row and then pressing select" (c1.2+ this is the clip settings menu).
- Automation view: turn SELECT inside the editor to scroll to any existing patch cable lanes (c1.1) [video: k_PtJMUhgh0] "use a select encoder while you're in the automation view Editor".
- Firmware update tip: after Shift + power-on shows UPDATING FIRMWARE, press nothing until done; pressing a button once caused an error [video: pmDlRK_uzLE] "one time I did run into an error".

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- Settings > RECORDING > QUANTIZATION choices: off (384th), 4 bar, 2 bar, 1 bar, 2nd, 4th, 8th, 16th, 32nd, 64th; default 32nd [guide p.46]. 1.3.0: sync levels relative to the song, no triplet/dotted [src: gui/menu_item/record/quantize.h:22-28].
- Save names: numbered slots 000-999 with sub-slots (e.g. 002 then 0022, 0023) so you never overwrite; named songs iterate NAME 2, NAME 3; backspacing the whole name returns to numbering [guide p.147-148].
- Song browsing previews each song on the grid [guide p.148].
- Collect media: SAVE, then hold SAVE before typing a name to get COLLECT MEDIA / CREATE FOLDER, then SAVE [video: aNBUDid9FiU]; writes a folder named after the song in SONGS/ with copies of all its samples; Deluge-recorded samples (REC00001.WAV) get random characters appended; to move it, copy both SONGNAME.XML and the SONGNAME folder into SONGS/; re-saving an imported song copies the samples back into SAMPLES/ at their original paths [guide p.151]. 1.3.0: menu strings "Collect media" / "Create folder" [src: gui/context_menu/save_song_or_instrument.cpp:37-38]. Card write: Alex's yes first.
- Shift + LOAD shows "CLEAR SONG: OK" [guide p.149]. 1.3.0 OLED text is "Clear song?" [src: gui/l10n/english.json:143].
- Settings > Sample preview: On / Off / Conditional (depends on playback) [guide p.277]. 1.3.0 same item [src: gui/ui/menus.cpp:1044].
- Settings > Recording > Loop margins: short fade at the loop point of audio clips to avoid clicks [guide p.277]. 1.3.0 "Margins" [src: gui/ui/menus.cpp:1033 per brain].
- Settings > Recording > Monitoring: On / Off / Conditional (conditional = monitor only with headphones in for mic, always for line in) [guide p.277].
- Settings > Defaults tempo/swing/key: turn HORIZONTAL inside the item to set a min-max range and get a random value for each new song; scale has RANDOM [guide p.276].
- Settings > Pads holds exactly Shortcuts version (1.0 / 3.0 faceplate), Keyboard for text (QWERTY/AZERTY/QWERTZ), Colours [guide p.31, p.276]. 1.3.0 same three [src: gui/ui/menus.cpp:1007-1014].
- Settings > MIDI > Clock holds Input, Output and Tempo magnitude matching [guide p.276]. 1.3.0 same [src: gui/ui/menus.cpp:1214-1229].
- Fast scroll in song browser: Shift + turn SELECT, which also skips numbered sub-slots [guide p.148, p.297].
- Song browser: a name followed by "." already exists and OVERWRITE flashes on save; A, B, C suffixes are versions of the same song [guide p.297].
- Text keyboard pops up when loading/saving; in the song loader it hides so you can scroll, tap the grid to bring it back [guide p.297].
- Undo/redo history is cleared when a preset is changed or the sound editor is entered [guide p.297].
- Delete clip in song view cannot be undone [guide p.301].
- Track rename is only possible in arranger [guide p.310].
- Clear arranger row: rows with unique (white) instances lose them completely when the row's instrument is deleted [guide p.310].
