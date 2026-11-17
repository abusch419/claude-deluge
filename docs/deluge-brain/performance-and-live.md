# Performance and live use

Plain English: live, the Deluge is a clip launcher (song view), a live FX pad (performance view), and a looper. Everything quantizes to the bar/loop, so launches land on time even if pressed early. The arranger can capture a performance.

Alex's use: he plays live drums; the Deluge plays backing. Priorities: never stop the music by accident, launch whole sections with one action, keep transitions on the bar, add FX moves he can trigger hands-free, and keep levels safe (run `guard.py`, `CLAUDE.md` lessons).

## Launching clips and sections (official + community)
- Row view: left column pads launch/mute (arms for the next loop); Shift + pad = instant [doc: reference/shortcuts.mdx]. Section pads (right column) launch every clip of that colour; set repeats per section (section pad + turn SELECT), and share/non-exclusive modes [doc: reference/shortcuts.mdx].
- Grid view green mode: tap clips to arm; Shift + section pad = launch the row now [cf §4.1.5].
- Solo: see settings-and-shortcuts.md (HORIZONTAL + launch pad; add Shift for instant; plain Shift + launch pad is instant launch/mute [src: gui/views/view.cpp:2821, 2826-2832]).
- c1.2 countdown: bars/beats to the next launch on screen and a white playhead over the last bar (setting PLAY) [cl c1.2].
- Sections: 24 since c1.3 (was 12) [cl c1.3]. **Launch Exclusively** (c1.3, left of "launch non-exclusively" in the repeats setting): that section ignores all other launch activity [cl c1.3; cf §4.2.10].
- Catch notes (c1.0, on by default): instant switches play in-progress notes late; turn off (CATC) for drums to avoid flams [cf §4.1.4].
- Clip modes (hold clip + SELECT > Clip Settings > Clip Mode, c1.2 menu): **Infinite**, **Fill** (c1.0: starts so it ends at the next loop start, a drum-fill-style turnaround), **Once** (c1.1: plays one loop then stops; soloing works for one loop) [cf §4.1.3].
For Alex: a Fill clip of a bass turnaround, launched any time in the last bar, lands its end on the downbeat while he plays his own fill [inferred from cf §4.1.3].

## Song macros (c1.2)
Song menu > Configure Macros: 8 slots on the left sidebar; select a slot, tap a clip repeatedly to cycle Clip macro (launch/mute that clip) / Output macro (cycle clips of a track) / Section macro. Play them from any clip view: hold SONG + tap the left sidebar; in keyboard view as a sidebar control; Shift = immediate; AFFECT ENTIRE + macro jumps to edit [cf §4.1.9; video: JxBpF0DBMiE].
For Alex: macros let him (or an agent watching) switch backing sections while staying in a clip view [inferred].

## Performance view (c1.1; entry moved to KEYBOARD in c1.2)
Reach: KEYBOARD from song or arranger view [doc: performance_view.mdx].
- 16 columns = one song-level FX each, 8 pads = 8 values. Short tap (< hold time, default 100 ms) latches, except the stutter column, which is always momentary [src: gui/views/performance_view.cpp:1127,1148]; long press is momentary, snaps back on release. HORIZONTAL + BACK clears all held values. [device: 2026-11-17]: holding a pad was momentary (LPF FREQUENCY 21 and BITCRUSH 36 while held, back on release; device-checks.md r15 row 22). [doc: performance_view.mdx; src: storage/flash_storage.cpp:376-377 default hold 2/20 s = 100 ms]
- Default columns: 1-2 LPF cutoff/res, 3-4 HPF cutoff/res, 5-6 bass/treble EQ, 7 reverb amount, 8-9 delay amount/rate, 10-13 mod FX rate/depth/feedback/offset, 14 decimation, 15 bitcrush, 16 stutter rate + trigger. Unassigned extras: LPF/HPF morph, bass/treble frequency (c1.1.1). [doc: performance_view.mdx]
- Edit values [src: gui/views/performance_view.cpp:849-858 SAVE/LOAD + KEYBOARD, 904-925 Shift + KEYBOARD toggles value/param editing]: Shift + KEYBOARD (value mode); press again for param mode (hold a param shortcut pad + tap columns to assign). SAVE + KEYBOARD saves layout to `SETTINGS/PerformanceView.XML`; LOAD + KEYBOARD reloads. Undo/redo supported. BACK exits edit mode (c1.2). [doc: performance_view.mdx]
- Master transpose and VU meter work here too [cf §4.1.7-4.1.8].
Videos [video: YykJfzpjMIM, pmDlRK_uzLE; gxnK2XJthYo title].
For Alex: performance view is the "dub mixer": momentary delay-amount and HPF pads for throws while he drums. Saving a layout writes SETTINGS/ on the card: needs his yes [rule].

## Tempo live
- Turn TEMPO; press-turn for the other step size (fine tempo knob option, default fine) [cf §3.4]. Tap tempo (c1.3 option: 4 taps to engage, TAPT) [cl c1.3]. Swing: Shift + turn TEMPO; swing interval: hold TAP TEMPO + turn TEMPO (c1.2) [cf §3.4].
- Nudge clock: HORIZONTAL + turn TEMPO [doc: reference/shortcuts.mdx].
- External clock in follows a master; Alex's Mac tempo work: `tempo.py` (status.md: "lock tempo once a part starts") [inferred link].

## Live looping (see kits-and-samples.md for buttons)
- Audio clip modes (c1.3): Player / Sampler / Looper. Sampler for "hear it while recording, then hear the take"; Looper for pedal-style layering [cl c1.3; video: 7n1SutbgmCc].
- Grid loop pads (c1.2, setting LOOP) or learned LOOP/LAYERING LOOP commands on a footswitch [doc: looping_in_grid_view.mdx; video: 2Q_xrdaLnWQ].
- Threshold recording (c1.3) starts a loop on the first sound [cl c1.3].
- Live looping performances and breakdowns [video: y9dxRvYyF48, 73e2O0QBbSU (RSKT) title, 0o8omWxdk_E, siogBb_KIbw title].

## Recording a performance into the arranger
Hold RECORD + press SONG (while stopped) in song view: playback starts and every launch, mute and knob move is recorded into the arranger; knob moves create unique white clips [video: aBeeDwukpTs, nkRGmWao0wE; Guidebook 4.1 p.167: during recording you cannot switch to clip/arranger view or delete clips; held-pad knob moves create cloned clips]. **Gotcha: it clears the arrangement from the scroll position onward first** (one undo step) [src: gui/views/session_view.cpp:258-271]. Tempo changes are recorded too (c1.2) [cl].
For Alex: record a jam's backing moves into the arranger, then export stems (SAVE + RECORD) to mix against his recorded drums [inferred].

## Startup and safety
- Startup song (c1.1): Settings > Defaults > Startup Song = new / template / last opened / last saved; canary file disables it after a crash at startup [cl c1.1]. Remote load/save in r-builds deliberately don't update "last opened/saved" (`docs/firmware-notes.md` r3).
- LOAD NEXT SONG learnable command queues the next song in the folder while playing (c1.3) [cf §3.3].
- Silence fast: loading another song (stopped) is the reliable way to stop ringing samples or runaway delay (`docs/status.md`, `CLAUDE.md` 2026-11-11 lessons).
- Battery level in Settings (c1.3); check before a set [video: 7n1SutbgmCc].
- Settings > Voice usage (c1.3) to find CPU-hungry voices before a show [src: gui/ui/menus.cpp:1051].
- Never change firmware right before a show.

## Recipes for Alex (drums live, Deluge backing) [inferred unless cited]
1. **Section switching by foot**: Song menu > MIDI Learn, hold each section pad, hit a spare trigger/footswitch note. One hit launches that section on the bar [cl c1.3, CHANGELOG.mdx:424-425].
2. **Hands-free FILL**: learn the FILL command to a footswitch; program FILL notes (bass pickups, extra percussion) that only play while held [cf §4.3 Fill Mode: SETTINGS > MIDI > CMD > FILL].
3. **Turnaround**: make a Fill-mode clip for the last bar; launch it any time in the bar before.
4. **Dub throws**: performance view momentary delay-amount pads; or an agent sends MIDI Follow delay/reverb CCs on snare hits (Alex's `dub.py` / `snare_throw.py` do this today with measured values).
5. **Keep the backing alive**: note probability 60-90% and the Sound > Randomizer menu with LOCK on percussion layers (c1.3, works with the arp off) [cf §4.3.9].
6. **Follow him**: drive the Deluge from the Mac's tempo follower via MIDI clock, lock tempo after the groove settles (`docs/status.md`).
7. **Loop his groove**: threshold recording (Settings > Recording > Threshold Recording) + Sampler-mode audio clip [cl c1.3] on his drum mic feed, then play over the loop.

## Song view habits and gotchas from the RSKT Video Manual (second pass)
- **One clip per instrument at a time.** Clones share the instrument (same "track"), so launching a clone stops the original. To play two clips of the same preset together, load a separate instance: in the clip, LOAD + KIT/SYNTH, hold LOAD until CLONE shows, press LOAD again (preset becomes e.g. "0A") [video: aNBUDid9FiU].
- **Delay an armed launch**: while playing, hold a launch pad as you arm it and turn SELECT to make it wait extra loops (screen counts down) [video: aNBUDid9FiU].
- **Solo for breathing room**: solo gestures: see settings-and-shortcuts.md. RSKT says soloing helps when performing [video: aNBUDid9FiU].
- **Fill via section repeats**: section pad + turn SELECT sets repeats (infinite by default); a one-loop "fill" section of a cloned drum clip plays once then hands back [video: aNBUDid9FiU].
- **Song versions and sets**: SAVE on an existing song offers NAME_2 (scroll left with SELECT to overwrite instead). He names set songs SET, SET2 (short load list [inferred]); LOAD a new song while playing and it starts when the current one ends; TEMPO + LOAD keeps the current tempo [video: aNBUDid9FiU].
- **Collect**: hold SAVE until COLLECT shows, then SAVE: writes the song plus every sample it uses into its own folder (portable to another Deluge). Writes to the card: Alex's yes first [video: aNBUDid9FiU; rule].
- Delete a song in the browser: Shift + SAVE (DELETE), confirm [video: aNBUDid9FiU].
- Colour discipline (drums blue, bass purple, pads green, leads yellow) makes songs readable at a glance on stage [video: aNBUDid9FiU].
For Alex: the "next song starts when this one ends" load is the cleanest between-songs change in a set; SET/SET2 naming keeps the browser short [inferred from video].

## Sampling your own drumming into a processed break (second pass) [video: nfrIi6TLys0, Simon Jakobsson; closest video to Alex's setup]
1. Song view: tap an empty row, press SELECT to make it an audio clip; LEARN + tap the clip, choose STEREO with the dot (monitoring) (on 1.3.0: pick the input, then hold the clip and turn SELECT to Sampler or Looper).
2. Make a simple bass clip, tap tempo, metronome on (Shift + TAP TEMPO).
3. In the audio clip press RECORD (count-in), play the drums, stop. Let cymbals ring; then trim the clip (not the audio) to 8 bars by tapping the last column, scrolling back and tapping the column at the end of bar 8.
4. **Pump a live drum loop**: new kit with the 808 kit, kick on four-on-the-floor, kit LEVEL to 0 (silent trigger), then raise SIDECHAIN on the drum audio clip; Shift + sidechain VOLUME (duck amount) down a bit, Shift + sidechain RELEASE slower (towards 50).
5. Layer an unexpected percussion one-shot kit (he uses a Casio VL-1 sample) with delay and a little sidechain.
6. Record LPF automation on the break (RECORD + PLAY, turn the gold knob); Shift + press the gold knob deletes it to retry.
7. Retune the whole break: in the audio clip Shift + TRANSPOSE (master column). Add chorus (mod FX) or decimation for a produced, big-beat feel.
8. In song view hold any clip and turn gold knobs (sidechain, reverb, delay) to tweak it without entering it [guide p.144; doc: reference/shortcuts.mdx:58].
For Alex: this is the "loop my own groove, then make it sound produced" path; an agent can do steps 6-8 by MIDI Follow CCs on the drum clip (filter, sidechain, reverb) once he's recorded it [inferred].

## LFO "stutter" gate (second pass) [video: 8nixFhgpAZ4, Simon Jakobsson, official 4.0]
Patch LPF FREQUENCY to LFO1 at full depth with the cutoff all the way down, set LFO1 shape to **square** and sync it (Shift + LFO1 SYNC, e.g. 16th): the sound gates on and off in time, polyphonically (unlike an arp). Changing the LFO1 sync rate live is the performance move; combine with ping-pong direction and per-row lengths. Tip: Shift + a note pad selects that note without sounding it.
For Alex: a pad or keys part gated this way gives rhythmic backing that follows the clock without notes to program; an agent can change the gate rate between sections by menu or (r-build) by injected presses [inferred].

## Record-to-arranger and grid tips from Ron Cavagnaro (second pass) [video: nkRGmWao0wE, rIPdeY7S2Kk, WU07jmudBVQ, 3LgkCNt-AhE, yaHdBgO0kJ8]
- During record-to-arranger, **performance view moves are recorded too** (as song-level automation in the arranger); the stutter *trigger* is not recorded (rate is) [video: rIPdeY7S2Kk, nkRGmWao0wE]. Stop automation recording with SONG or RECORD [video: nkRGmWao0wE].
- Shift + SONG in the arranger opens the **arranger automation overview** (song-level params over time, e.g. master LEVEL fades in/out); CROSSSCREEN follows the playhead; HORIZONTAL + BACK clears that automation [video: rIPdeY7S2Kk].
- Section repeats work while recording to the arranger: hold the section pad and turn SELECT for how many times it plays before moving on [video: nkRGmWao0wE].
- Grid view: **learn one clip to a key/pad** so that key launches it [video: WU07jmudBVQ, c1.0]. **On 1.3.0 the gesture moved**: clip/section launch learning is in Song menu > MIDI Learn (hold the clip or section, send the note); LEARN + pad in grid green mode now learns the instrument / audio source instead [cl c1.3, CHANGELOG.mdx:426; video: U5nsEM77vLI]. See the MIDI learn bullets in midi-cv-and-remote.md. Shift + launch = immediate.
- Grid blue mode: hold a clip + tap an empty slot copies it; hold a column + turn VERTICAL recolours the track [video: WU07jmudBVQ].
- Export all clips: stop, hold SAVE + press RECORD (don't press RECORD first) [video: yaHdBgO0kJ8].
- Name clips (hold pad + SELECT > Clip name, e.g. "INTRO"); the arranger shows the names when placing [video: wBb4Eganhpg].
For Alex: learning each backing clip (or section) to a spare drum-trigger note via Song menu > MIDI Learn gives him foot/stick control of launches without MIDI Follow; launches quantize to the loop unless Shift [inferred].

## Third pass: details from transcripts
- Record to arranger: mute toggles are captured on bar boundaries, so rapid on/off mutes won't print. Sequence fast mutes inside a clip instead [video: nkRGmWao0wE].
- Song view sections: hold a section colour pad and turn to set how many times it repeats before moving on (a verse twice, then the chorus) [video: nkRGmWao0wE].
- Arranger: recording automation into one instance of a clip changes every instance that shares it. Shift + press an instance makes it a standalone (white) copy first [video: EvJcnfoPGxU].
- Grid view: Shift + launch switches immediately instead of at the loop end; deleting a clip in grid has no undo, save first [video: 3LgkCNt-AhE (immediate launch), WU07jmudBVQ (no undo); guide p.143]. Clips cannot be reordered in grid; grid columns follow the arranger track order, so move tracks there [cf §4.1.5, community_features.mdx:593-594].
- Hold-vs-tap timing for momentary pads: Settings > Defaults > Hold press time [video: rIPdeY7S2Kk].
- Performance view in c1.1 saved its layout to one `PerformanceView.XML` default, not per song [video: YykJfzpjMIM]; see file-formats.md for 1.3.
- A fast-blinking PLAY button when an old song plays is the voice-culling warning; it does not always mean audible loss [video: gxnK2XJthYo; inferred meaning]. [device: 2026-11-17]: on 1.3 it is the high-CPU warning, a voice was dropped [src: processing/engines/audio_engine.cpp:505-510]; the PLAY light blinks while Psych Run plays on Alex's device (device-checks.md r15).

## Pass 6: Guidebook 4.1 Song view chapter (p.136-151) details
- Armed clips show a loop countdown on screen; turn SELECT while it shows to wait more or fewer loops, press SELECT to cancel the arm [guide p.139-140].
- Solo a clip: see settings-and-shortcuts.md; press the launch pad again to un-solo [guide p.141].
- Only one clip per instrument plays at a time: two clips on the same preset stop each other [guide p.137]. To reuse a preset as a separate instrument: LOAD + SYNTH/KIT, pick it, hold LOAD until CLONE (e.g. 10A) [guide p.144].
- Section repeats: hold a section pad + turn SELECT: INFINITE (default), a number, or LAUNCH NON-EXCLUSIVELY [guide p.145-146] (1.3 adds Launch Exclusively sections [cl c1.3]).
- Loading a song while playing waits for the current loop; hold LOAD to finish loading first, release to arm ("SONG WILL BEGIN..."); TEMPO + LOAD keeps the current tempo [guide p.150]. For Alex's set changes this is the gapless way to switch songs; an agent must not do it without his yes.
- Deleting a clip in song view has no undo [guide p.143].

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Grid: with a section's repeats set (hold section pad in blue mode + turn SELECT), a section set to 1 plays once then moves to the next section row. [video: WU07jmudBVQ, "if I hold down blue on a section color that's the repeats"]
- Song macros config: Song menu > Configure Macros, finish by pressing the OK pad; a slot pad goes white when selected; tap a clip once = clip macro, again = cycle its column (track), again = section, again = none. [video: JxBpF0DBMiE, c1.2]
- Performance view menu (press SELECT in performance view): Editing mode Disabled / Value / Parameters. Value: hold a pad + turn the knob to set its stored value. Parameters: hold a pad shows its param name (e.g. LPF FREQUENCY); tapping a pad clears it; hold a param shortcut pad and tap pads to fill the column. SAVE blinks in Parameters page; pressing it writes PerformanceView.XML. BACK out to Disabled to play [video: YykJfzpjMIM] ~mid (c1.1)
- Trick: hold a stutter pad (momentary) and meanwhile latch other FX pads (reverb, delay, mod FX) so the repeat changes colour; release to exit [video: YykJfzpjMIM] "while it's repeating you can add say some different effects" (c1.1)
- In performance view you can still press the upper MOD gold knob to cycle mod FX type (incl. Grain) and change reverb model from the song FX menu; old songs come up on Freeverb [video: YykJfzpjMIM] "this is on an older song file so it was set to freb"; [video: gxnK2XJthYo] "old songs that used freeb will continue to have freeb" (c1.1)
- Row view (official): cloning a clip (hold clip + tap another row) puts the copy muted in a new section; one instrument plays only one clip at a time [guide p.137]; recolour a clip's section to move it to another section [video: aBeeDwukpTs] "this second version is muted ... in a different section"
- Performance view stutter column can't latch (momentary only), unlike other columns [video: gxnK2XJthYo] "stutter can't be latched" (c1.1; same on 1.3.0 [src: gui/views/performance_view.cpp:1127,1148]).
- Performance view SAVE + KEYBOARD saves the default layout (1.3.0 popup "Defaults Saved" [src: gui/views/performance_view.cpp:852; gui/l10n/english.json:909]; "save this as default" [video: YykJfzpjMIM]); c1.1 edit modes were entered with SELECT (value edit / param edit), exit with Shift + KEYBOARD; in param edit white pads = assigned params, dim = assignable; replace a column by selecting a param pad then the target column (he swapped bass EQ for HPF morph) [video: gxnK2XJthYo] "if you press select when you're in performance view" (c1.1; 1.3 source says Shift + KEYBOARD enters, see brain).
- Arranger playback stops by itself at the end of the last placed instance; song view keeps looping clips instead [video: uHQm8NfkYf4 "plays it stops when it reaches the end", official era]
- Record-to-arranger stop (SONG or RECORD) is not quantized to the bar: stop near the bar end or the arrangement gets a gap. [video: nkRGmWao0wE] "it does not lock to the end of the bar" (official 2.1).
- Record-to-arranger in passes: scroll the arranger to the bar where the next part goes (screen shows bar.beat, e.g. 29.1), go back to song view and record again from there (remember: it clears from the scroll point on). [video: nkRGmWao0wE] "go forward to 29 ... then we'll go back into the song view" (official 2.1).
- Notes played live from an external keyboard on an instrument with no clip in the song get recorded during record-to-arranger as a white (arranger-only) instance, CCs too. [video: nkRGmWao0wE] "it's actually going to record that as a white instance" (official 2.1).
- Make every clip about 8 bars (duplicate short loops) so an audition/launch press mid-phrase never comes in early or out of step. [video: y9dxRvYyF48] "everything always comes in at the right time" (official era)
- Fade-in parts: leave a clip playing with its level at 0, then raise it live (or ride a CUSTOM knob such as env release). [video: y9dxRvYyF48] "the level is dropped all the way" (official era)
- Grid view: launching a section (row) pad does nothing while stopped; transport must be running. [video: 8AePh07zH_c] "I have to have the sequencer going" (c1.x, 7-seg)
- Grid view: stopping a playing clip shows a countdown to the stop point too, not only for launches. [video: 8AePh07zH_c] "3 2 1 stop" (c1.x)
- Keep an empty (no automation) copy of a clip in grid to copy down for new variations, because copying a clip copies its automation. [video: RGRlln8OW1s] "copy down a blank automation" (c1.x)
- Live-loop vocal/instrument template: a "dummy" audio clip with FX set, cleared of audio, then overdub takes into rows below inherit its FX. Already covered; this video adds that he kept practice and final copies as song versions (SAVE increments NAME_2). [video: y9dxRvYyF48]

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- Tempo: turn TEMPO (bigger steps at high BPM), press-turn for 1 BPM steps (1.3.0 default FINE TEMPO KNOB on inverts this: unpushed = 1 BPM [cf §3.4]); press TEMPO to show current BPM [guide p.38].
- Tap tempo gets more accurate the more taps you give; button flashes green [guide p.38].
- Metronome: high click on bar start, low on beats; volume follows OUTPUT LEVEL (official) [guide p.38]. 1.3.0 also has a metronome volume setting (already in kits-and-samples.md).
- Swing: Shift + turn TEMPO, 1-99, 50 = off, above 50 = late, below 50 = early [guide p.39]. 1.3.0 same range [src: playback/playback_handler.cpp:1116; default-for-new-songs setting gui/ui/menus.cpp:1396 IntegerRange 1-99].
- Swing interval: Settings > SWING INTERVAL: 2 bar, 1 bar, 2nd ... 128th, default 16th; saved in the song [guide p.39]. 1.3.0: moved to SONG > SWING INTERVAL (c1.2); Settings keeps only a default for new songs [cf §3.4; src: gui/ui/menus.cpp:987,1835,1397; gui/menu_item/swing/interval.h:27].
- Count-in is skipped when recording starts on a single audio clip that will auto-detect tempo [guide p.44].
- Song-view launch pad colours: green = playing, red = stopped, flashing green = armed to stop at loop end, flashing red = armed to start [guide p.139]. Muted pads in 1.3.0 use palette yellow-orange, and the "active" colour is a setting [src: gui/colour/palette.h:37; gui/views/view.cpp:2737].
- Clone a clip in song view: hold its pad + tap a pad on the destination row; the clone is a full copy of the notes on the same instrument, gets the next section colour and is not launched [guide p.143]. 1.3.0: section = old section + 1 [src: gui/views/session_view.cpp:2192 (cloneClip at 2162)].
- Move a clip row: hold its pad + turn VERTICAL [guide p.143].
- Hold an occupied clip pad: instrument button flashes and screen shows its type/preset; while holding, press SYNTH/KIT and turn SELECT to change it; holding an empty row shows what a tap would create [guide p.142].
- Official 4.1: hold a clip pad + press SELECT turns it into an audio clip, refused if it has notes [guide p.143]. 1.3.0: on grid clips / row status pads it opens CLIP SETTINGS (Convert to Audio); only an empty row-view main pad converts directly [doc: features/community_features.mdx:445-448].
- Save and load work while playing; a load switches at the loop end [guide p.147].
- TEMPO + LOAD while playing keeps the tempo: with tempo magnitude matching on it may use a multiple of the old tempo; as a clock follower the tempo stays regardless [guide p.150].
- Playing from song view hands transport to the arranger and back: while the arrangement plays, song-view pads are dim; launching any clip or section there takes over from the arranger [guide p.165].
- Record-to-arranger ends with RECORD, PLAY or SONG; while recording you cannot switch view or delete clips; gold-knob moves or external MIDI notes on a clip make a cloned (white) instance; Shift + LAUNCH instant launches are placed as if played from the loop start; undo restores the old arrangement [guide p.167].
- Loop margins: Settings > Recording > Loop Margins (on by default). Records a few ms before and after the take (from a buffer) so the loop point crossfades without a click; only for external inputs, not MIX/OUTPUT. The extra audio is in the WAV with tags; turn it off if the WAVs go to other software [guide p.209]. 1.3.0 same menu, default on [src: gui/ui/menus.cpp:1018-1019,1038; storage/flash_storage.cpp:335].
- First play of an audio clip can click at the start; audio clips have an attack (short fade-in) set slightly on when margins were recorded, off otherwise [guide p.209]. 1.3.0 [src: model/clip/audio_clip.cpp:248,1075].
- Continuous layering stops by pressing the main pad of the row currently armed (all red) [guide p.205, 211].
- Instrument loop recording: arm states differ from audio: flashing red = empty, armed, auto-extend; dim solid green = armed, fixed length. Instrument overdubs always mute the original (same instrument). Stop with launch pad or RECORD. Metronome recommended for the first loop [guide p.210-211].
- Global MIDI commands list on the guide also includes RESTART and TAP TEMPO for a footswitch [guide p.206]. (brain midi-cv already lists 12.)
- Plug a MIDI footswitch in while the Deluge is off, then power up [guide p.207]. To unmap, turn SELECT on the command or learn a new input [guide p.207].
- Record to arranger: while active you cannot switch to clip or arranger view; unmuting a clip after its start places the whole instance [guide p.307].
- Append recording in arranger: move the play bar to a point, everything right of it is deleted and the new take appended (undoable) [guide p.308].
- Loop-pedal tempo detection: start from a blank song, metronome off; tempo is estimated from the loop length on close [guide p.315].
- Preset tempo for loop recording: make a new synth/kit row first; no notes needed, loops then fit that tempo [guide p.316].
