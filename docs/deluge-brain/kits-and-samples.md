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
