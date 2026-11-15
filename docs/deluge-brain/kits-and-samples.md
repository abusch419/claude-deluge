# Kits, samples, audio clips and looping

Plain English: a **kit** is a clip whose rows are separate sounds (samples or full synth patches, or MIDI/gate outputs). **Samples** can also be a synth oscillator (multisamples, wavetables). **Audio clips** are tracks of recorded audio for looping and arranging. Deluge records from line in, mic, its own output, or a single track.

For Alex: his drums can be sampled into kit rows or looped into audio clips; the backing kit should leave room for his live kit (thin or no kick/snare in the Deluge part, or sidechain to his kick if it comes in on line in) [inferred].

## Kits
- New kit: Shift + KIT; add a sound on an empty row with KIT again (browser) [video: Z9s4UsW9vpo]. Load a sample into a row: audition + LOAD [doc: reference/shortcuts.mdx].
- Synth preset into a kit row: audition + SYNTH (c1.0); save a row back as synth preset: audition + SAVE (c1.1) [cl].
- Kit row to MIDI: audition + MIDI, then upper gold = note, lower gold = channel. To gate: audition + CV [doc: reference/shortcuts.mdx]. These rows get arps in c1.3 [cl].
- Affect Entire (button): gold knobs and menus hit the whole kit; c1.3 holding AFFECT ENTIRE while editing a row param applies it to **all** rows (except osc type and cable strengths) [cl c1.3]. Kit FX menu: AFFECT ENTIRE on + SELECT (c1.1) [cl].
- Delete row: hold row pad + SAVE; delete all unused rows: KIT + Shift + SAVE (setting UNUS) [doc: reference/shortcuts.mdx].
- Learn a whole kit to one MIDI channel (c1.1): from song/arranger, learn the kit; the sent note = first row, chromatic upward [cf §3.3]. Settings > MIDI > Select Kit Row makes incoming notes select the row (gold knobs follow) [cf §3.3].
For Alex: if his ddrum/trigger module sends notes on one channel, learning a Deluge kit to it lets his pads fire Deluge samples (layering an 808 under his kick, or triggering one-shots/stabs) [inferred; his snare trigger sends low velocity, CLAUDE.md lessons].
- Kit velocity keyboard view: see views-and-visualization.md.

## Drum randomizer (c1.0, shortcuts changed c1.3)
c1.3: LOAD + RANDOM pad = random sample from the same folder for the selected drum; LOAD + audition + RANDOM = chosen rows; LOAD + AFFECT ENTIRE + RANDOM = all active rows [cl c1.3]. Setting DRUM [cf §5].

## Slicing
Shift + KIT, pick a sample, Shift + SELECT for the slicer, set slice count; press HORIZONTAL for **lazy chop** (tap pads while it plays to drop slice points live, c1.0) [doc: reference/shortcuts.mdx; cl]. Default playback mode for new slices (c1.1) [cl]. Voice-sample drum kit by slicing [video: C8DuDL4wPg0 title].

## Sample engine
- Multisamples: long-press a folder in the browser to load all samples as one multisampled instrument [video: aBeeDwukpTs, 76h5l1jcfp8 title].
- Time stretch: per sample, follows tempo; pitch/speed linked or independent [video: aBeeDwukpTs].
- Repeat modes: cut, once, loop, stretch. Reverse. Loop points with loop lock (c1.0) [cl].
- c1.3: sample browser **auto-load** (press LOAD while browsing to hear it in place) [cl]; favourites [cl]; reverse probability per note (randomizer) [cl].
- Make a multisample from any sound: kit drum audio export in c1.3 [doc: audio_export.mdx "Multi-Sampling using Kit Audio Export"].

## Recording samples
- Into a kit row: audition + RECORD, RECORD again to stop [doc: reference/shortcuts.mdx].
- Resample the whole output: Shift + RECORD (WAV in `SAMPLES/RESAMPLE`) [doc: reference/shortcuts.mdx; video: aBeeDwukpTs]. Loop resample: RECORD + PLAY twice.
- Synth resample: RECORD + audition pad [doc: reference/shortcuts.mdx].
- **Threshold recording (c1.3)**: Settings > Recording > Threshold Recording > Mode (Off/Low/Medium/High); temporary change: RECORD + turn SELECT. Applies to kit-row recording and the first "tempoless" audio clip (sets tempo from first sound to stop) [cl c1.3].
For Alex: threshold Medium lets a loop start exactly on his first hit instead of on a button press [inferred from cl].

## Audio clips (official 3.0, big changes c1.2/c1.3)
- Create: song view, press an empty clip pad + SELECT (row view); grid: tap empty pad and pick Audio, or hold clip + SELECT > Convert to Audio (c1.2) [doc: reference/shortcuts.mdx; cl c1.2].
- Input source: hold LEARN + press the clip; options Left, Right, Stereo, Balanced, Mix (pre-FX), Output (resample), **Track / Track (FX)** to record one track (c1.2) [video: aBeeDwukpTs, 7n1SutbgmCc; cl c1.2]. Also from the clip menu (SELECT > Audio Source, c1.2).
- **Modes (c1.3)**: hold the clip and turn SELECT (or turn SELECT inside the clip): **Player** (no monitoring), **Sampler** (monitors only while the clip is empty, then switches off automatically), **Looper** (always monitors and overdubs on top of itself). The old "(monitoring)" input entries are gone [cl c1.3; src: processing/audio_output.h:32; video: 7n1SutbgmCc, 2Q_xrdaLnWQ].
- Record: arm, RECORD, PLAY; tap the clip's launch pad to close the loop; HORIZONTAL + launch pad = close + solo [doc: reference/shortcuts.mdx]. First recorded clip with nothing else playing sets the tempo ("tempoless") [video: 2Q_xrdaLnWQ].
- Overdub into new clips: hold RECORD + press the pad (or audition pad) of the row below; player/sampler disperse takes into new clips, looper layers in one clip [video: 7n1SutbgmCc; doc: reference/shortcuts.mdx].
- Clip length = sample length: VERTICAL + HORIZONTAL; length without stretching: Shift + press-turn HORIZONTAL (c1.2) [cl].
- Trim start without reversing (c1.3, setting TRIM); non-destructive [cl; video: 7n1SutbgmCc].
- Grab tempo from a clip: TEMPO + clip pad [doc: reference/shortcuts.mdx].
- Edit Name in Actions menu, Shift + NAME pad (c1.3) [cl].
Deep how-tos: Sean Good Vibes grid and row looping on 1.3 [video: 2Q_xrdaLnWQ; ko5woAo1xkM had no transcript], RSKT Video Manual 08 Audio & Looping [video: JoLCEb-pv-A], Ron Cavagnaro guitar loop box and DAW-like audio [video: IBIPGdaVrDs, TR84StdwRrM].

## Grid looping without a controller (c1.2)
Community setting LOOP lights a red (LOOP) and magenta (LAYERING LOOP) pad in grid view sidebar. Red: starts a new recording, press again to stop. Magenta: uses the selected clip as a template (length and FX) and keeps auto-creating fixed-length takes in new clips. Same commands are learnable as MIDI global commands (footswitch) [doc: looping_in_grid_view.mdx; video: 2Q_xrdaLnWQ].
For Alex: learn LOOP/LAYER to a kick-drum-side footswitch or a spare trigger pad so he can loop a drum phrase hands-free, then keep playing over it [inferred].

## Live-audio template song (second pass) [video: pFkQP6SuMaM, Chromatic Farmer, 1.3 beta]
He sets the startup song (Settings > Defaults > Startup Song = template) to a template with one audio clip per live instrument, each with its own colour, filters, EQ and reverb already set, plus a time-stretched percussion loop as a metronome. He uses **Sampler** mode for almost everything: monitoring is on until the take is recorded, then off, so instrument noise doesn't keep bleeding through.
For Alex: a template song with drum-mic audio clips pre-set to Sampler mode (HPF on, reverb off) would make "loop my groove" a one-pad action at a show [inferred].

## Looper details: arming, overdubs, footswitch (second pass) [Guidebook 4.1 p.176, 201-208; video: JoLCEb-pv-A]
- **Arm status**: hold RECORD in song view; launch pads show: flashing section colour (e.g. magenta) = empty, armed; **flashing red** = armed, keeps looping but **mutes when a new overdub records**; solid/dim = not armed. RECORD + launch pad toggles arming (guide p.176, 202). RSKT: cycling the state picks whether overdubs play together (purple) or replace (red) [video: JoLCEb-pv-A].
- **First loop**: RECORD on, PLAY, play; press the clip's launch pad to close the loop. With no other clip playing and the metronome off, the Deluge **sets the tempo from the loop length** ("pedal style", guide p.204); with metronome or other clips running it keeps the tempo and stops at the end of the next bar [video: JoLCEb-pv-A].
- **Regular overdub**: RECORD + main pad of the row below the playing loop: starts when the original loop restarts, stops on launch pad. **Continuous layering**: RECORD + section/audition pad of the row below: keeps creating fixed-length takes in new rows until you press the armed (all-red) row [guide p.203-205].
- Each overdub is its own audio clip: mute, delete, FX and undo per take [guide p.205].
- **Global LOOP / LAYERING LOOP commands** (footswitch): if stopped, start playback and record; if recording, close the take (or the tempo-setting first loop); if playing, start an overdub below the last take; hold a clip's main pad while sending LOOP to choose the source clip; sending LOOP while an overdub is pending (all-red row) deletes it. Map in Settings > MIDI > Commands: select the command, hold LEARN, press the footswitch; display shows SET [guide p.206-208].
- **Trim the end of an audio clip without stretching**: in clip view press the last column you want to keep (end marker). Changing clip length with Shift + HORIZONTAL or moving the end in waveform view **time-stretches** the audio [video: JoLCEb-pv-A]. (Trim start: c1.3 TRIM setting; the old trick was reverse, move the end, un-reverse.)
- Input **Mix** records all tracks pre-FX at unity level (clean bounce); **Output** records post-FX (= resample) [video: JoLCEb-pv-A].
- Recording into the arranger: hold RECORD and tap a track's audition/launch pad until it flashes red (armed), then RECORD + PLAY [video: JoLCEb-pv-A].
- **Live input through Deluge FX without recording**: an empty audio clip with monitoring on passes the input through that clip's FX (reverb, sidechain, saturation). RSKT uses it to hear an external synth played by a Deluge MIDI clip [video: JoLCEb-pv-A]. On c1.3 use Looper mode (always monitors) or Sampler (monitors until a take exists) [cl c1.3].
- Kit rows play samples at the row velocity (default 64), so a resample sounds quieter in a kit row than in an audio clip; raise velocity (about 100) to match [video: JoLCEb-pv-A].
- Quick found-sound kit: Shift + KIT, BACK out of the browser, then audition + RECORD (built-in mic if nothing is in line in). A new empty row needs a sound first (audition + LOAD, BACK) before audition + RECORD works; set repeat to ONCE so one tap = one hit [video: JoLCEb-pv-A].
- Metronome: RSKT says its volume can't be changed (official era); 1.3.0 has Settings > Defaults > Metronome volume [src: gui/ui/menus.cpp:1403,1451]. A hi-hat clip on quarters is his quieter alternative.
For Alex: (1) a Looper-mode audio clip on his drum mic channel puts his live kit through Deluge reverb/delay with no recording, [inferred, watch latency and feedback]; (2) LOOP on one footswitch and UNDO on another is the minimum hands-free looper; (3) metronome off + nothing playing lets his first recorded drum loop set the song tempo.

## Sampling engine details from RSKT Video Manual 07 (second pass) [video: 8LKPtX4o210]
- **Repeat modes**: CUT stops at note end; ONCE plays the whole sample whatever the note length; LOOP repeats while the note is held; STRETCH time-stretches the sample to the note length (so a 3-bar loop drawn over 4 bars plays slower and stays in sync with tempo).
- **Pitch/speed**: LINKED = classic sampler (stretch lowers pitch, fewer artefacts, tighter snares); INDEPENDENT = pitch stays, can flam. In CUT mode the speed param changes playback speed directly.
- **Interpolation**: SINC (highest quality, default, more CPU) or LINEAR (lo-fi, cheaper) per sample.
- **Choke group for hats**: Shift + POLYPHONY on both the open and closed hat rows -> CHOKE; they cut each other off. Options: auto, poly, mono, legato, choke.
- **Save a kit preset**: hold SAVE + press KIT, name it. New presets are at the end of the list: scroll SELECT backwards from the first preset to reach them.
- **Slice on load**: in the kit sample browser long-press SELECT, choose SLICE (vs ALL), press again, set count (default 16) and confirm.
- With AFFECT ENTIRE on in a kit, CUSTOM 1 defaults to pitch for every row (quick whole-kit tuning). Exact tuning of one row: Shift + TRANSPOSE (osc section), turn SELECT for semitones, scroll right for cents.
- **Sustain loop**: in waveform view (Shift + WAVEFORM) hold the red end marker and tap = purple loop end; hold the green start marker and tap = blue loop start. In ONCE mode the note loops between them while held, then plays on after release.
- **Multisample**: in a synth, audition + LOAD ("bottom to top"), then hold a folder until MULTI shows and press again. Velocity-layer libraries ship as separate folders; pick one.
- Portamento works on sample synths too.
- **Resample variants**: Shift + RECORD = start now, RECORD to stop (includes silence). RECORD + PLAY = starts with playback; RECORD + PLAY again stops at the loop end (cuts tails). To keep a reverb/delay tail, mute the clips and press RECORD after the tail. Files go to `SAMPLES/RESAMPLE`; the browser opens there next time.
- **Recording length**: RECORD then PLAY (with count-in) on a clip extends it while you play (red marker); PLAY first, then RECORD, records inside the current length (white marker).
- Re-resampling with more reverb each pass stacks effects beyond their maximum.
- Tempo from a loop: put it in an audio clip, then hold TEMPO + press the clip row; BPM snaps to the loop.

## Live-instrument habits from Simon Jakobsson (second pass) [video: e0uYA5MLdp0, thhT8aZT7eQ, 3tYMxQtrEic, sJAac73T3Pc]
- Before each take, hold RECORD and check that only the target clip is flashing (armed); other clips solid, or they record too [video: e0uYA5MLdp0, 3tYMxQtrEic].
- Turn monitoring off after recording (input without the dot, or Sampler mode on 1.3.0) so the input doesn't keep bleeding; with nothing in line in, the built-in mic takes over and can feed back [video: thhT8aZT7eQ].
- A quiet line-in source: a little Shift + SATURATION on the audio clip is a clean-ish boost; more distorts. HPF every recorded track to clean the low end [video: e0uYA5MLdp0].
- **Reuse an audio clip's FX for a new take**: in the audio clip, HORIZONTAL (press) + BACK clears the audio but keeps the FX chain [video: thhT8aZT7eQ, 3tYMxQtrEic].
- Retune an audio clip with Shift + TRANSPOSE (e.g. -7) [video: 3tYMxQtrEic].
- Found-sound kit from a live instrument: Shift + KIT, BACK, audition + RECORD, hit the drum, RECORD; Shift + WAVEFORM to set start/end (press-turn HORIZONTAL to zoom) [video: thhT8aZT7eQ].
- Resample a hum/clap jam (Shift + RECORD, PLAY, RECORD), then Shift + KIT (opens on the last resample), long-press SELECT -> SLICE x16 [video: thhT8aZT7eQ].
- Humanise without velocity pads: Shift + master LEVEL, Shift + RANDOM, depth ~6-11 (random velocity-like level per note); also patch RANDOM to pan, release and pulse width for per-note variation [video: e0uYA5MLdp0, sJAac73T3Pc].
- Limitation (Simon's wishlist, official 4.0): audio clips have no LFO/mod matrix, so filter or pan movement on a recorded guitar is automation only [video: tP4tRwe8tew; still true on 1.3.0 inferred, audio clips have no patch cables in the menu].

## Grid loop pads, exact behaviour on 1.3 (second pass) [video: 2Q_xrdaLnWQ, Sean Good Vibes, c1.3; he wrote MIDI Follow and the loop pads]
- From stopped with an empty first audio clip, one press of the **red LOOP pad** arms, starts playback and records; the second press closes it and the song tempo is detected from the take ("tempoless" first track).
- **Magenta LAYERING LOOP** uses the selected clip as a template: same length and **same FX settings** (e.g. a clip filtered to 25% makes every new take filtered to 25%), creating fixed-length takes in new clips one after another until stopped; the screen counts bars/beats left.
- In **Looper** mode the red pad overdubs into the same clip (pedal-style sound-on-sound); in **Player**/**Sampler** each take goes to a new clip.
- Select a different clip first to change the template; new takes land in the first unused clip of that column.
For Alex: set a template audio clip with his drum-bus FX once, then each LAYERING LOOP press stacks a new fixed-length drum layer he can mute per take [inferred from video].

## Third pass: details from transcripts
- Manual ("lazy") slicing (c1.0): after OK there is no way back into the slicer; edit slices row by row afterwards [video: fk2l-3OTRi4].
- Kit row randomizer (audition + RANDOM) picked from only 25 files per folder in c1.0; from c1.1 it uses the whole folder [video: fk2l-3OTRi4].
- KIT + Shift + DELETE removes all unused rows; hold a row + DELETE removes one [video: fk2l-3OTRi4].
- Resampling writes into a `RESAMPLE` folder on the card [video: 7HK8_cKsAOY].
- DX7 patches: changing to another patch goes back through the DX7 load browser; the knob doesn't step through patches [video: T0hJ3IyWAuE].
- c1.1: new slices get their playback mode from a default setting (one-shot under 2 s) [video: k_PtJMUhgh0].

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Audio clip monitoring is per clip: with one clip already monitoring the input you still hear it while recording a second audio clip without monitoring. [video: IvGtocOL0qs, official 3.x, "we don't need to set monitoring since we can still hear"; on 1.3 this maps to Player vs Sampler/Looper modes, inferred]
- Load a file straight into an audio clip: in the audio clip, Shift + BROWSE pad, pick a WAV; it auto time-stretches to song tempo. Shift + turn HORIZONTAL then rescales it (e.g. to 4 bars, plays faster). [video: WU07jmudBVQ, "hold down shift browse we can load that right in", c1.0]
- Name the audio track (not just the clip): in the audio clip, Shift + NAME pad shows TRACK NAME; clip name is separate (hold clip + SELECT > Clip name). [video: wBb4Eganhpg, "it says track name", c1.2]
- Audio clip copied down a grid column keeps its input source, length and FX; every new take recorded into a copy goes through those same FX. Clear the copy with HORIZONTAL + BACK and it keeps its length. [video: wBb4Eganhpg, "that's applying all the same effects as we applied here"]
- Slice a resample into a kit, then set all slices at once: Shift + REPEAT-mode pad, and with AFFECT ENTIRE held turn SELECT to CUT (applies to every row). [video: WU07jmudBVQ, "hold down effect entire turn it to cut"]
- Fixed-length audio loop: set the empty audio clip's length first (Shift + turn HORIZONTAL, e.g. 2 bars), PLAY, RECORD: recording starts on the next loop and stops by itself after that length; mute the source and the loop carries on seamlessly. Used track-by-track to loop a whole OP-XY jam [video: 0o8omWxdk_E] "set it to two bars ... just wait for it to start recording" (community c1.x, pre-1.3 input-with-dot UI)
- Click at the loop seam on sustained/overlapping notes: Shift + WAVEFORM in the audio clip, zoom (press-turn HORIZONTAL), move start (green)/end (red) markers toward a zero crossing (centre line); only a small improvement [video: 0o8omWxdk_E] "as close as this middle line because there should be the zero crossing"
- Looping quality: latest community firmware loops without the clicks older firmware needed fixing by hand [video: 0o8omWxdk_E] "back then I really had to adjust every waveform" (opinion)
- Grid resample-loop workflow: in blue mode hold an empty column pad + press SELECT = AUDIO TRACK; LEARN + pad, source = Deluge output post FX; copy the empty audio clip down the column (hold + tap slot); in green mode RECORD + launch records the Deluge's own output into that clip; copying an audio clip carries its FX/automation to the next take [video: GQkwBQYBOyc] "Deluge output post effects" (c1.1).
- Gotcha: in that grid looping workflow avoid pressing section colour pads; launches got chaotic [video: GQkwBQYBOyc] "make sure not to press any of the section colors" (c1.1).
- After slicing a resample: Shift + bottom-left pad (sample repeat mode) while holding AFFECT ENTIRE, turn to CUT, sets every slice row at once [video: GQkwBQYBOyc] "hold effect and tire and turn to cut" (c1.1).
- Drum randomizer c1.0: hold one or more audition pads + press RANDOM pad; whole kit with AFFECT ENTIRE (c1.3 moved it to LOAD + RANDOM, brain has this) [video: P6d6wghIYNA] (c1.0).
- Sampler mode detail (c1.3): clearing a recorded clip (HORIZONTAL + BACK) turns monitoring back on, since the clip is empty again; Player mode still records, you just don't hear the input (useful when monitoring via a submixer) [video: 7n1SutbgmCc "player clips can still record"]
- Lazy chop: after slicing, a slice's start time can be moved and transposed per slice before pressing SELECT to finish [video: w7V77KJp5VE ~grain section]
- An empty kit row showing NONE can record directly: audition the row + RECORD, hit the source, RECORD [video: thhT8aZT7eQ] "hit the next audition pad one step up and then it says none". See Contradictions.
- Silent sidechain trigger variant: instead of kit LEVEL 0, hold each kick note and turn HORIZONTAL to velocity 0/minimum [video: thhT8aZT7eQ] "dial it all the way down to zero ... sets the volume too imperceptible".
- Lazy chop (manual slicer): before pressing OK you can select a slice point and fine-tune its position with a gold knob and transpose that slice with the lower knob. [video: o1Qd8JCBEJ8] "using this fine tune it can even transpose things with the bottom knob" (c1.0).
- Name sample folders/files with the important word first; the small screen cuts long names. [video: 7HK8_cKsAOY] "put the import bit of the name at the beginning" (official era)
- Monitor a source before sampling into a kit row: keep a synth clip with input osc + drone note playing, then in the new kit row press RECORD to sample. [video: 7HK8_cKsAOY] (official era)
- Truncate a loop: resample with RECORD + PLAY (starts at pattern start), RECORD + PLAY again stops exactly at the loop end, then slice the resample cleanly; slicing an untrimmed sample slices the wrong range. [video: 7HK8_cKsAOY] "there is no current truncate function" (official era; adds the "why" to existing resample notes)

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- Shift + KIT opens the browser for the first row; press a blank MUTE pad to exit quickly and keep an empty kit [guide p.112].
- Replace a row's sample: Shift + BROWSE (row selected) keeps the row's parameters; audition + LOAD (or audition + KIT) resets them to defaults [guide p.113]. 1.3.0 not checked in source [unverified].
- Load a whole folder into rows: Shift + KIT, highlight a folder, hold SELECT until the menu, choose ALL, SELECT [guide p.114]. 1.3.0 kit menu: Load all / Slice; ALL works on a file or folder, Slice only on a file [src: gui/context_menu/sample_browser/kit.cpp:38-48]. Guide suggests about 8 samples per folder [guide p.114].
- Bulk edit without AFFECT ENTIRE mode: hold AFFECT ENTIRE while turning SELECT on POLYPHONY, REPEAT MODE, REVERSE, SPEED, PITCH/SPEED to apply to every row [guide p.111]. 1.3.0 extends this to all params except osc type and cable strengths (already in brain) [cl c1.3].
- Default kit preset when pressing KIT is "000 TR-808" [guide p.110]; rows without a sound show an unlit MUTE pad [guide p.110].
- In play mode, kit step pads enter silently; when stopped they also audition [guide p.109]. Factory loop samples time-stretch to tempo and span several steps [guide p.109].
- Rename a row: select row, Shift + NAME, type, RETURN = the delay-amount pad [guide p.115].
- Delete a sample: in the file browser, Shift + SAVE on the highlighted file, then SAVE or SELECT to confirm [guide p.173]. 1.3.0: the sample browser refuses with "audio file is used in current song" if the current song uses it, and folders cannot be deleted. The guide's warning that the Deluge won't tell you if songs use it still applies to other songs [src: gui/ui/browser/browser.cpp:1582-1596; gui/ui/browser/sample_browser.cpp:431-447].
- Load a file into an audio clip: in the audio clip's clip view press Shift + BROWSE (opens in the folder last used), or press SELECT > SAMPLE > file browser; the highlighted file plays as a preview [guide p.172].
- Converting a row to audio (hold pad + SELECT) fails if the instrument row already has notes (OLED shows a message, 7-seg "CANT") [guide p.175, 177].
- Arming in the arranger (hold RECORD): flashing red mute pad = armed; dim grey-red = "semi-armed" (armed but won't record because the track already has audio); dim colour = not armed. Tracks start disarmed. RECORD + mute pad toggles. Stop with RECORD; playback goes on to the end of the clip [guide p.178].
- Audio clip recording has no length limit; the length is fixed only when the clip already has audio [guide p.176, 178].
- Quick edit in an audio clip's clip view: Shift + turn HORIZONTAL time-stretches the clip longer/shorter. Press the last waveform column (flashes red = loop point), then a new column: to the right adds silence, to the left trims; this does not stretch. Press the red column again to drop the cursor [guide p.179-180].
- Waveform view (Shift + WAVEFORM): green = start, red = end; press the marker column then a new column, or turn SELECT; OLED shows the position in ms and samples. Turn HORIZONTAL to scroll, press-turn to zoom. Move the end marker first, zoom out then in. Loop markers exist for samples only, not audio clips [guide p.191-193].
- Moving waveform markers on an audio clip time-stretches it (length is tied to tempo); TEMPO + clip pad afterwards brings tempo back to the clip's natural length [guide p.192].
- Sample loop playback: plays from START, jumps at LOOP END (or END) back to LOOP START [guide p.193]. Delete a loop marker by repeating the hold-start/end + tap gesture on it [guide p.193].
- Default repeat mode on load: 2 seconds or shorter = ONCE, longer = CUT [guide p.194]. 1.3.0 same, threshold under 2002 ms [src: gui/ui/browser/sample_browser.cpp:1073-1075].
- WAV/AIFF loop-point tags and root-note tags are read; note tags override pitch detection [guide p.188, 194].
- Pitch detection on synth samples cross-checks the files' alphabetical order; name multisample files low to high (it understands note names like B#2 < A3, Eb < E) [guide p.188].
- Kit recording ends normalised [guide p.181, 186].
- Record into a synth oscillator: SELECT > OSCILLATOR 1/2 > RECORD AUDIO, pick range (BOTTOM-TO-TOP), SELECT starts, RECORD ends [guide p.186].
- Multisample load fills gaps if the sample set doesn't cover the whole range [guide p.185].
- Sampling monitoring setting: Settings > Recording > Sampling Monitoring: Conditional (default: mic only with headphones in; line in always), On, Off [guide p.182]. 1.3.0 same three options [src: gui/ui/menus.cpp:1021,1039; gui/menu_item/monitor/mode.h:34-36].
- Speed (time stretch) range -48..+48, default 0; not available when repeat mode is STRETCH; STRETCH makes pitch/speed independent automatically, set PITCH/SPEED back to LINKED for a "record speeding up" effect [guide p.196-197].
- Live input as an oscillator: Shift + TYPE on osc 1, choose IN (or line in options); C3 plays the input at its own pitch, other notes pitch-shift it [guide p.195].
- Re-sampling with RECORD + audition pad (or keyboard pad) plays the note and records it [guide p.189].
- After recording a sample into a kit row (audition + RECORD), the Deluge normalises it to full level; audio clip recordings are not normalised [guide p.303]. 1.3.0: sample recorder still has a normalisation path [src: model/sample/sample_recorder.cpp:709].
- Only one sliced sample per kit; you can add plain samples to a sliced kit but not slices to an existing kit [guide p.303].
- Loading samples into a synth (in browser, hold SELECT and turn): MULTI (folder of multisamples), BASIC (no pitch detection), SINGLE (single cycle); plain press = chromatic with pitch detection [guide p.307]. 1.3.0: options Multisamples, Basic, Single-cycle, Wavetable [src: gui/context_menu/sample_browser/synth.cpp:39-45].
- Samples under 20 ms auto-transpose to C and loop; pitch is detected from audio, not the filename; order multisamples low to high on the card [guide p.307].
- Multisample ranges: BOT-TOP is the default single range; turn SELECT left/right to pick lower/upper range, insert or delete ranges; a C3 drone note helps match pitch [guide p.307].
- Synth oscillator from external audio: OSC1 type IN L / OSC2 IN R; a stereo-to-mono split lets two sources feed the two oscillators [guide p.307].
- Waveform view loop points: hold the green start bar + tap right to create loop start, hold the red end bar + tap left for loop end; hold loop bar + press start/end bar to delete [guide p.308].
- Audio clip end trimming: tap the rightmost column to move the red end point; the clip still time-stretches to fit, so you may need "grab tempo" afterwards [guide p.304].
- Loop recordings live only in RAM until you save the song (or Collect) [guide p.315].
- Hold RECORD + PLAY while playing to quantise the start of a loop resample to the loop start [guide p.303].
