# Checked on the device

Results of hands-on checks run on Alex's Deluge over USB. Each line says what was done, what happened, and the date. Topic files cite this file as `[device: N]`.

## 2026-11-17, later: third batch on r15, and one lock-up

**Lock-up (remote bug, not fixed yet).** To test sampling into a kit row the remote held an audition pad (`hold 17,7`), pressed RECORD, then tried to release the pad. The recording started (screen RECORDING, BACK and RECORD blinking), and from then on the Deluge answered nothing over USB (no JSON reply, no screen, no identity reply) and ignored Alex's physical BACK press. It stayed like that for several minutes, then processed the queued messages in one burst (the release, four `session` requests, a BACK press) and returned to the kit view with the new sample (REC1) on the row. Result on the card: `SAMPLES/RECORD/ZZ SCRATCH/IntMic_000.wav`, 59,345,144 bytes of built-in-mic audio. Cause (read in code, r16 notes in firmware-notes.md): audition + RECORD runs the stock sample recorder, a loop that does not return until the take stops. The remote's RECORD press ran it inside the task that handles remote commands, so every later command, the screen request and all USB MIDI input waited behind it; the held pad was not the cause. Alex's physical BACK ended the take (about 7.5 minutes of mic audio); the minutes of silence after it were most likely the stock "Working" pass that normalises the file. A person can hit the same deaf USB MIDI on stock 1.3.0 by sampling into a kit row. **Until this is fixed: never have a remote hold down when a recording starts, and do not sample into a kit row by remote.**

| # | What a person does | How the remote did it | Result |
|---|---|---|---|
| 31 | Arm a track for recording | hold RECORD, tap the clip's launch pad | `armed` 0 to 1 and back; record itself stays off |
| 32 | Stutter | MOD7, hold MOD_ENCODER_1 (the lower knob's press) while playing | `modes` 0x10000000 (stuttering) while held; mixer level rose 5 dB. A repeat pattern did not show in a simple audio check, so the sound itself is confirmed only as "changed" |
| 33 | Parameter pages (c1.3) | SYNTH / KIT / MIDI / CV pick item 1-4 on the page, CROSS_SCREEN_EDIT / SCALE_MODE flip pages, SELECT turn changes the picked item | LFO 3: shape triangle to square, SYNC off to 8th-notes, RATE 30 to 31; Oscillator 1 page 1/2 and 2/2, type saw to analog saw; LPF mode 24dB to drive; all put back |
| 34 | Sound menu, top level (synth) | SELECT press in a synth clip, turn | ACTIONS, MASTER, ARPEGGIATOR, RANDOMIZER, COMPRESSOR, FILTERS, FX, SIDECHAIN, OSCILLATOR 1, OSCILLATOR 2, OSC MIXER, ENVELOPE 1-4, LFO 1-4, VOICE, BEND RANGE, MOD MATRIX, PLAY DIRECTION |
| 35 | Mod matrix, mod FX, reverb, compressor, randomizer, voice | open each from the sound menu | MOD MATRIX lists cables (VELO 50.0 LEVEL, PRES 33.0 LEVEL, NOTE 7.00 LPF FREQ); MOD-FX type list (DISABLED, FLANGER, CHORUS, ...); REVERB 1/2 AMNT ROOM DAMP WDTH, 2/2 MODL (FREE) PAN SIDECHAIN; COMPRESSOR 1/2 THRE RATI BLEN ATK; RANDOMIZER LOCK VELO NOTE RVRS; VOICE 1/2 PRIO MODE VCNT PRTA |
| 36 | Per-row length | hold audition + turn X | row length 24576 to 23040 and back |
| 37 | Euclidean fill and rotate | hold audition + hold Y_ENC + turn Y; hold audition + hold X_ENC + turn X | three evenly spaced hits (0, 7680, 15360); rotate moved them by one step |
| 38 | Note editor, row editor | hold a note + SELECT press; hold audition + SELECT press | NOTE EDITOR: VELO, PROB, ITER, FILL (iterance set to FIRST); ROW EDITOR: PLAY (direction), PROB, ITER, FILL (direction set to ping-pong) |
| 39 | Nudge, note repeat | hold note + hold X_ENC + turn X; hold note + hold Y_ENC + turn Y | position 1536 to 1537; one note became three of a third the length |
| 40 | Root note | hold SCALE_MODE + audition pad | root moved to C sharp and the scale name changed to LOCRIAN with the same notes |
| 41 | Copy, clear, paste notes | LEARN + X_ENC press; X_ENC + BACK; LEARN + SHIFT + X_ENC press | popups NOTES COPIED, NOTES PASTED; 5 notes, 0, 5 again |
| 42 | Triplets view, clip type | TRIPLETS; on an empty clip MIDI, CV, SYNTH, KIT | LED on and off; type MIDI, CV, synth, kit (0000 Subotnik). On a clip with notes KIT answers CLIP NOT EMPTY |
| 43 | Section repeats; launch now; queued stop | hold a section pad + turn SELECT; SHIFT + launch pad while playing; plain tap | repeats popup; `play` flips at once with SHIFT; with a plain tap the clip stops at its loop end |
| 44 | Record a performance into the arranger | hold RECORD + SESSION_VIEW while stopped, mute and unmute a clip, stop | `rec` arrangement while it ran; the arranger then showed the recorded instances |
| 45 | Clone a clip | hold the clip's pad, tap an empty row | new clip with the same notes on a new section colour; deleted afterwards |
| 46 | Resample the output | SHIFT + RECORD while playing, RECORD to stop | state said resampling, RECORD LED blinking; file `SAMPLES/RESAMPLE/ZZ SCRATCH/output_000.wav` (1,653,950 bytes). On 1.3.0 recordings go in a folder named after the song |
| 47 | Record an audio loop | audio clip on an empty row, RECORD, PLAY, wait past the count-in, tap the clip's launch pad, wait for the loop to close | waveform in the clip; file `SAMPLES/CLIPS/TEMP/ZZ SCRATCH/IntMic_000.wav` (input was the built-in mic). Stopping playback before the loop closed threw the take away |
| 48 | Keyboard layouts | hold KEYBOARD + turn SELECT | ISOMORPHIC, IN-KEY, PIANO |
| 49 | Velocity view | hold audition + the VELOCITY pad (x 15, y 1) | bars per note, height = velocity; tapping an empty column added a note at that velocity; CLIP_VIEW leaves |
| 50 | Automation overview and editor | SHIFT + CLIP_VIEW, tap a parameter's pad, tap pads in the editor, X_ENC + BACK | LPF FREQUENCY (NOT AUTOMATED) 28, then (AUTOMATED) after two taps, then NOT AUTOMATED again after the clear |
| 51 | Save and load a pattern | SAVE + X_ENC press, type a name, enter; LOAD + X_ENC press, LOAD | `PATTERNS/MELODIC/Zz Pattern.XML` (435 bytes) written; after clearing the clip the load brought back all 7 notes with their probability and iterance |
| 52 | Sample browser on a kit row | hold audition + LOAD, turn SELECT, BACK until out | browser opened on the last recording; `drumName` followed each previewed file and kept the last one after backing out. Whether the row's sound changed was not settled by ear |

| 53 | Kit arpeggiator | AFFECT ENTIRE on, SELECT press, KIT ARPEGGIATOR, SELECT press on ENABLED | checkbox on and off; BASIC and PATTERN pages below it |
| 54 | Song view layout | hold SESSION_VIEW + turn SELECT | `layout` rows to grid and back (grid put the 13 clips on one row, one column per track) |
| 55 | Multisample load menu | in a synth, hold audition + LOAD, long-press SELECT | context menu LOAD FILE(S): MULTISAMPLES, BASIC. Opened only, nothing loaded |
| 56 | New kit from a sample | SHIFT + KIT on a new clip | clip became kit KIT1 with the sample browser open on the last recording |
| 57 | Slicer | in that browser pick a file, long-press SELECT, SLICE, set the count, SELECT | menu SAMPLE(S): LOAD ALL, SLICE; `ui` slicer; with 8 slices the kit came back with 8 drum rows named 1 to 8 |

Files this session added to the card: `SONGS/CLAUDE/ZZ SCRATCH.XML`, `SONGS/CLAUDE/ZZ SCRATCH B.XML`, `PATTERNS/MELODIC/Zz Pattern.XML`, `SAMPLES/RESAMPLE/ZZ SCRATCH/output_000.wav`, `SAMPLES/CLIPS/TEMP/ZZ SCRATCH/IntMic_000.wav`, `SAMPLES/RECORD/ZZ SCRATCH/IntMic_000.wav` (59 MB, from the lock-up), and `deluge-claude-r15.bin` in the card root.

Still not done: sampling into a kit row and stem export (both wait for the lock-up fix in r16; stem export also writes one WAV per track), threshold recording and per-track MIDI Follow (settings, Alex's), USB host (cable).

## 2026-11-17, firmware r15 (1.3.0-dev-8db70422): the remote can see, full hands-on pass

r15 adds `getState`, `getLeds` and `getPads`, so every step below was checked by reading the view, lights, pads or the screen after it, the way a person would. Driver: `python3 hands.py "<step>; <step>; ..."` (one process, many steps; `st` prints a one-line state, `pads` the pad grid, `screen` the OLED). Song: ZZ SCRATCH at song volume 23.

| # | What a person does | How the remote did it | Result |
|---|---|---|---|
| 1 | Move between views | SESSION_VIEW, CLIP_VIEW, KEYBOARD presses; a row's pad in song view | `ui` read session, instrument_clip, keyboard_screen, automation (CLIP_VIEW from clip view), arranger (SESSION_VIEW from song view), performance (KEYBOARD from song view or arranger) |
| 2 | Add / delete a note | tap a grid pad | note count 14 to 15 and back; pad lights up |
| 3 | Note length | hold the note's pad, tap a later pad in the row | length 1536 to 6144 |
| 4 | Velocity | hold the note, turn X | popup VELOCITY: 66 |
| 5 | Probability | hold the note, turn SELECT | popup PROBABILITY 95% |
| 6 | Undo / redo | BACK; SHIFT + BACK | length went back, then forward |
| 7 | Zoom, scroll | hold X_ENC + turn X; turn X; turn Y | zoom 1536 / 3072; x 0 / 24576; y 37 / 39 |
| 8 | Clip length | SHIFT + turn X | first turn only scrolls to the end of the clip; next turns change the length (49152 to 47616 and back) |
| 9 | Gold knobs and mod buttons | MOD1-8 press, `knob MOD_ENCODER_0/1` | LED moves to the pressed MOD button; ring value and popup follow (BASS: 32; SIDE->SIDE LEVEL) |
| 10 | Shortcut pad into a parameter | SHIFT + pad, turn SELECT, BACK | LPF page, FREQUENCY 36 to 34 and back |
| 11 | Record notes live | RECORD, PLAY, hold audition pads | `rec` armed then recording; note recorded. The first tap fell in the 1-bar count-in and was not recorded |
| 12 | Record a knob move | same pass, gold knob turns | `bass` became an automated parameter in the saved file |
| 13 | Mute / unmute a clip | status pad (x 16) in song view | pad green to red and back |
| 14 | New clip, delete clip | tap an empty row; hold the clip's pad + SAVE | 11 to 12 clips and back to 11 |
| 15 | Tempo, swing | turn TEMPO; SHIFT + turn TEMPO | 116 / 117; SWING: OFF / 49 (the first shifted turn only shows the value) |
| 16 | Kit: select drum, mute row, add hit | audition pad, row's status pad, grid pad | `drum` and `drumName` follow (HATO); pads show mute and the hit |
| 17 | Per-drum distortion | AFFECT ENTIRE off, SHIFT + saturation pad | DISTORTION page with SATU, BITC, DECI, WAVE. Kit level (AFFECT ENTIRE on) has only DECI and BITC |
| 18 | Save under a new name | SAVE, type on the pad keyboard, enter | SAVE SONG proposed ZZ SCRATCH 2; first backspace clears the whole proposed name; typed ZZ SCRATCH B; file of 190624 bytes appeared in SONGS/CLAUDE |
| 19 | Load from the browser | LOAD, turn SELECT, type to search, LOAD | list scrolls, typing jumps to the match, song loaded and the screen redrew |
| 20 | Settings menu, read only | SHIFT + SELECT press, turn, BACK | top level is ACTIONS, CV, GATE, TRIGGER CLOCK, MIDI, DEFAULTS, PADS, SAMPLE PREVIEW, PLAY-CURSOR, RECORDING, COMMUNITY FEATURES, BATTERY LEVEL, VOICE USAGE, FIRMWARE VERSION. Same list and order as settings-and-shortcuts.md. The menu reopens on the last item used |
| 21 | Arranger | SESSION_VIEW twice, tap a pad on a track row, tap again | instance placed (pad lit) and removed |
| 22 | Performance view | KEYBOARD from song view, hold a pad | LPF FREQUENCY 21 and BITCRUSH 36 while held, back to normal on release |

Other facts read off the device in this pass:
- **Count-in is 1 bar** (Settings > Recording > Count-in bars). `modes` reads 0x2d during it.
- **Voice usage while Psych Run plays: live 14, average 14, max 18** (Settings > Voice Usage).
- **The PLAY light blinks while Psych Run plays** (26 of 71 readings in 12 s on the real song). That is the stock high-CPU warning: a voice was dropped (processing/engines/audio_engine.cpp:505-510). None of the Claude builds touch lights or the audio engine (`git diff v1.3.0..8db70422` shows no change under processing/, dsp/ or model/voice/), and the only added task (release of held remote inputs, 5 ms) was already in the build the device ran before. Whether it blinked on the older build is unknown.
- **Level**: Psych Run and ZZ SCRATCH clip at the QU-16 capture (over 1200 samples at full scale in 8 s; RMS about -10 dB), and Alex hears clipping. On 2026-11-14 Psych Run peaked near -9 dB and Steady Drone near -15 dB on the same capture; Steady Drone now reads -12 dB RMS. The song files and the audio code are unchanged, so the gain between the Deluge and the capture went up (Deluge volume knob or mixer input gain).
- `getState` `dbL`/`dbR` do not follow the song volume (about -8 dB at volume 23 and -6 dB at 35), so they show that sound is being made, not how loud the output is.
- `getState` `menu` reads "None" on some pages reached by a shortcut pad (the LPF page); the screen still shows the page.

Lessons for driving:
- **Look before every tap**: `st` and `pads` first. A row with no status pad is empty, and tapping it makes a new clip (song view) or a new drum row (kit). Views scroll: a clip view scrolled sideways puts a tap on a different bar.
- **Read a value before changing it**: open the parameter by its shortcut pad to see the number. A gold-knob turn changes it at once, and turns are not always symmetric (SIDE->SIDE LEVEL went 64 on the ring to 0 after +2 then -2).
- **Still not exercised**: recording into an audio clip and sampling (they write WAVs to the card and need an input), per-track MIDI Follow (needs a settings change, which Alex's rules reserve for him), USB host (needs a cable and a device plugged in).

Second batch, same session (a throwaway clip made on an empty row, deleted afterwards):

| # | What a person does | How the remote did it | Result |
|---|---|---|---|
| 23 | Change preset | turn SELECT in a synth clip | 000 Rich Saw Bass to 001 Sync Bass and back (`name` follows) |
| 24 | Scale mode on / off | SCALE_MODE press | LED off and on; y scroll 37 / 57 |
| 25 | Change scale | SHIFT + SCALE_MODE | cycles the song's scale and moves every clip's notes with it. Order on this device, 12 scales: Mixolydian, Locrian, Melodic Minor, Harmonic Minor, Hungarian Minor, Marva, Arabian, Major, Minor, Dorian, Phrygian, Lydian, back to Mixolydian. A full cycle put the notes back exactly |
| 26 | Transpose | hold Y_ENC + turn Y; SHIFT + hold Y_ENC + turn Y | one octave (62 to 74); one scale step in scale mode (62 to 64) |
| 27 | Arpeggiator | SHIFT + arp pad (x 11, y 4), turn SELECT | ARP BASIC page 1/3, PRESET OFF to UP and back |
| 28 | MIDI learn | hold LEARN, hold an audition pad, send a note from the Mac on channel 15 | `modes` 0xb with LEARN blinking; the clip's channel in getSong went 0 to 15 |
| 29 | Stutter | MOD7, hold the upper gold knob's press while playing | the press is held (`held 1`); the effect itself was not measured |
| 30 | Create an audio clip | hold an empty row's pad + SELECT press | clip "AUDIO1", type audio; opening it shows the audio clip view; deleted with pad + SAVE |

## 2026-11-17, firmware r13 (1.3.0-dev-888f4232), scratch song SONGS/CLAUDE/ZZ SCRATCH.XML (copy of Psych Run 1)

1. **Firmware.** Before the flash the Firmware Version screen read `1.3.0-DEV-3E032C92-DIRTY` (an r8/r9-era build). After the flash it reads `1.3.0-DEV-888F4232` (r13). RECORD, SHIFT combos, holds, menus and gold-knob names all go through.
2. **Saturation is not available at kit level.** Kit clip, AFFECT ENTIRE on, SELECT press opens KIT FX: ACTIONS, MASTER, KIT ARPEGGIATOR, COMPRESSOR, FILTERS, FX, SIDECHAIN. FX holds EQ, DELAY, REVERB, STUTTER, MOD-FX, DISTORTION. DISTORTION shows only DECIMATION and BITCRUSH (two empty slots). SHIFT + the SATURATION pad (x 6, y 7) does nothing; SHIFT + LPF FREQ (x 8, y 7) opens the kit LPF page, so the combo itself works. Matches the source: `paramShortcutsForKitGlobalFX[6][7]` is empty (gui/ui/menus.cpp:1996).
3. **CC 120 and CC 123 do not silence a held note.** A note-on sent from the Mac on the Drone Pad's learned channel sustained at about -33 dB peak. CC 123 then CC 120 on all 16 channels changed nothing (-32 dB). A note-off for that note, or note-offs for all 128 notes on all 16 channels (0.2 s to send), let it fade to silence in about 4 s. `guard.py` now sends the note-offs as well.
4. **After STOP, Psych Run's sound is a fading tail, not a stuck loop**: -9 dB, -24 dB, -42 dB peak over three 3-second windows.
5. **MIDI Follow CCs are recorded as automation.** Clip 119 Stars Of The Bin Pad (saved with record arming on), RECORD tap, PLAY, three notes on its learned channel and a CC 74 sweep on channel 1, stop, save, download: the clip went from 12 to 14 notes and its `lpfFrequency` went from a plain value to a 1194-character automation string. The same test on Drone Pad recorded nothing, notes or automation, because that clip is saved with `isArmedForRecording="0"`; there the CC only set the value. The gates in the source: record on, clip armed, clip active, no count-in running (modulation/automation/auto_param.cpp:109-117, model/instrument/melodic_instrument.cpp:137, 178). In Psych Run 16 of 22 clips are saved with arming off (the build scripts write it, tools/build_drone.py:93), so by-hand recording on those tracks does nothing until the clip is armed.
6. **Song menu.** Song view, SELECT press opens SONG: MASTER, FILTERS, FX. MASTER is a page with VOLUME and PAN. Psych Run's song volume is 35.

## How the remote behaves on r13 (lessons from the first session)
- **Tap on an empty song-view row creates a new clip** (default synth 000 Rich Saw Bass). The song view can be scrolled so row 0 is empty. Hold a row's pad for 0.7 s and read the screen to learn what it is before tapping; a hold does not open the clip.
- **BACK outside a menu is undo.** Count BACK presses when leaving menus.
- **SELECT turns**: in a list menu a turn of N moves N items. On a value, a turn of 1 is one step but bigger turns accelerate (5 moved 21 steps, -26 took volume from 34 to 0). Use single steps for exact values.
- **The screen is stale after a remote song load** until something redraws it (it kept the old clip name). Fixed in r14.
- **Holding an audition pad** shows the note name popup (A2) and sounds the note; in a kit it selects the drum.
- **The remote cannot see LEDs or pad colours on r13**, so it cannot tell whether AFFECT ENTIRE, SHIFT, RECORD or PLAY is on, or which rows hold clips or notes. r14 adds `getState`, `getLeds` and `getPads`.
- **Two taps in a row can overlap into a combo.** A tap is held 50 ms and the reply comes back at press-down, so RECORD then PLAY from one script starts an output resample to SAMPLES/RESAMPLE instead of arming record (hid/buttons.cpp:150-172). Leave 60 ms between taps (deluge.py does this from r15).
- **Level reading**: the QU-16 capture (avfoundation :5, channels 7+8) reads 0 dB peak, about -8 to -12 dB RMS, while Psych Run plays at song volume 35. On 2026-11-14 the same song read -9 dB peak, so the mixer input gain for the Deluge is hotter now, or the earlier reading was low.

**Threshold recording, r16, 2026-11-18.** Kit-row sampling (hold audition + RECORD) from the built-in mic, nothing plugged in, quiet room, Alex clapped about 10 s in. On Medium (27 s file) and High (23 s file) the file ran the whole take from the moment RECORD was pressed: the take never waited for the clap. Code: the threshold applies to this path (`sample_recorder.cpp:308`, skipped only for internal resampling) and the menu writes the open song's mode at once (`threshold_mode.h:44-48`). Likely the built-in mic's noise floor is above even the High threshold (inferred, not measured raw: the stock finalize normalises the file). Untested with a line or external mic input.

**Per-track MIDI Follow numbering (from code, not run on the device).** Only outputs with an active clip count; inactive tracks are skipped and the rest renumbered (`midi_follow.cpp:475-503`). Menu: Settings > MIDI > MIDI-Follow > Channel Track.

**Deluge plays the Grandmother over DIN MIDI, r16, 2026-11-18.** Deluge MIDI out to Moog Grandmother MIDI in; Grandmother audio is on QU-16 channel 16. New MIDI clip (song view: tap an empty row, then MIDI) defaults to channel 1, which the Grandmother answers. Held audition pad: note at about -15 dB on ch 16, silent on release. Four-note clip soloed (hold X knob + mute pad) and played about 9 s: -14.5 dB on ch 16, Deluge's own channel silent, ch 16 silent after stop. Alex confirmed by ear. USB host check skipped: Alex has no USB-only MIDI devices.

**Sampling the Grandmother through line in, r16, 2026-11-18.** QU-16 Mix 1 out to the Deluge line in (XLR to jack). Mix 1 fed only by input 16 (Grandmother); Deluge inputs 7-8 taken off Mix 1 so the Deluge never hears itself. Line-in takes are mono 24-bit.
- Mix 1 send level: at 0 dB (VA 0x62) the Deluge showed "clipping occurred" (25,376 full-scale samples); at VA 0x40, 76; at VA 0x34 no warning on screen. Keep 0x34.
- Kit row (hold audition + RECORD while the Grandmother clip plays): works, stop with remote BACK.
- Audio clip loop: audio clip must not be muted by another clip's solo (solo it too). RECORD, PLAY, wait the count-in, tap the clip's launch pad once and let the loop close by itself; a second tap threw the take away. Waveform on the row, played back at -9 dB.
- Resample output (SHIFT + RECORD while playing, RECORD to stop): `SAMPLES/RESAMPLE/ZZ SCRATCH/output_002.wav`.
- Threshold (Medium) from line in: screen shows WAITING in silence; the file started when the Grandmother came in (about 4 s of an 8 s take). So threshold works with a real input; the built-in mic is just too noisy.
- Sample browser (hold audition + LOAD, then RECORD): recorder opens, BACK stops, sample lands on the row (REC9).
