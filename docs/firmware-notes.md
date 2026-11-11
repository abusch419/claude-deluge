# Deluge firmware notes (community branch, bef6d9d, read 2026-11-07)

Paths are relative to `DelugeFirmware/src/deluge`.

## What already works over USB, no firmware change

- **SD card file access over sysex** (`storage/smsysex.cpp`, sysex id 4 "Json"). Header `F0 00 21 7B 01 04 <seq> {json}`. Tags: open, close, dir, read, write, delete, mkdir, rename, copy, move, utime, session, ping. Replies: `F0 00 21 7B 01 05 <seq> ...`. Binary is 7-bit packed. The commands are queued and run from a repeating task (`deluge.cpp:634`). So songs, synths, kits and samples can be read and written with the card left in the Deluge.
- Notes, CC, clock/start/stop. MIDI Follow sends notes to the selected clip only.
- Max incoming sysex is 1024 bytes. Bigger messages are dropped silently (`cable_types/usb_common.cpp:38`).

## What does not exist

Nothing over MIDI or sysex creates a clip, loads a preset, selects a clip, or presses buttons. Global commands are play/record/undo/etc. only. HID sysex only reads the display.

## Plan: add tags to the JSON sysex handler

Add to the `strcmp` chain in `smSysex::handleNextSysEx` (smsysex.cpp:793-845). That reuses its queue, parser and replies.

- `newClip {type: synth|kit, path}`
  - Build it from `SessionView::createNewInstrumentClip` (gui/views/session_view.cpp:1717).
  - Load the preset by path: `StorageManager::fileExists(path,&fp)`, then `loadInstrumentFromFile(currentSong, nullptr, type, false, &inst, &fp, &name, &dir)` (storage_manager.cpp:326).
  - Then do what session_view.cpp:1605-1640 does: `loadAllAudioFiles(true)`, `setAudioInstrument`, `setupAsNewKitClipIfNecessary`, `addOutput`, `setActiveClip`.
  - Set the instrument's `midiInput` to a channel so notes reach it without UI selection.
- `writeNotes {clip, notes:[[pos,len,note,vel]]}`: `getOrCreateNoteRowForYNote` (instrument_clip.cpp:1076), then `NoteRow::attemptNoteAdd` (note_row.cpp:721). Positions are in ticks.
- `tempo {bpm}`: `Song::setBPM` (song.cpp:2967).

## Gotchas

- SD reads yield to the scheduler (deluge.cpp:1003-1060), so UI and MIDI can run mid-load. Only run from the queued task.
- Refuse while `currentUIMode != UI_MODE_NONE` or while the load/save browser is open.
- Out-of-memory paths: copy the existing cleanup (storage_manager.cpp:358-364). The current code already leaks on `setAudioInstrument` failure (session_view.cpp:1622).
- `insertAndResyncNewClip` crashes on an empty song (index 0). Grid layout places the clip differently.
- Loading the same preset twice makes duplicate outputs. Check first.
- `createNewInstrumentClip` wipes undo history.

## Alex's Deluge (checked 2026-11-08)

- Firmware on the device: 1.3.0 (upgraded 2026-11-09; old 1.1.1 .bin is in ~/dev/deluge/card-backups/2026-11-09). Full card backup in the same folder.
- On 1.3.0: identity request answers 1.3.0. JSON file commands (session, dir) work on Ports 1 and 2; Port 3 does not answer them.
- MIDI Follow is on, channel 1, Port 1. It sends the current knob values back as CCs.
- Port 3 also answers ping.

## File upload over USB (tools/upload.py, verified 2026-11-09 on 1.3.0)
- `python3 tools/upload.py <local> </SONGS/NAME.XML> [--overwrite]`. Refuses to overwrite unless asked.
- The write command drops the last byte before F7, so the uploader sends one padding byte after the packed data. Without it each 700-byte block wrote 699.
- Replies come back as type 04 or 05 with seq 0 for session; match replies by their `^command` key.

## Live song commands (branch claude/newclip, builds/deluge-v1.3.0-live.bin, not flashed yet)
- `{"getSong":{"offset":N}}` → bpm (rounded), root, mode (12-bit mask), scale, bar (ticks), total, offset, clips `[{i,type,name,ch,len,play}]`. Paged by reply size; next offset = offset + len(clips).
- `{"getNotes":{"clip":i,"offset":N}}` → clip, kit, len, total, offset, count, rows `[{y,notes:[[pos,len,vel]]}]`. Kit rows use y = drum row index. A row can span pages.
- `{"writeNotes":{"clip":i,"y":60,"notes":[[pos,len,vel]],"clear":0|1}}` → added, skipped (overlaps) or err. Needs session view, no UI mode. Refuses pitches outside the song scale on scale-mode clips. Max 32 notes per message; live.py sends 4. No undo.
- `python3 live.py song | notes <clip> | write <clip> <pitch> pos:len:vel ... [--clear]`.

## Hands commands (branch claude/newclip, builds/deluge-v1.3.0-hands.bin, not flashed yet)
- `{"press":{"button":"PLAY","hold":H}}`: H 0 = tap (50 ms), 1 = hold until `{"press":{"button":"PLAY","up":1}}`, N = hold N ms (max 10000). Unknown name replies `err` plus `valid` (comma list). Names: AFFECT_ENTIRE SONG/SESSION_VIEW CLIP/CLIP_VIEW SYNTH KIT MIDI CV KEYBOARD SCALE_MODE CROSS_SCREEN_EDIT BACK LOAD SAVE TAP_TEMPO SYNC_SCALING TRIPLETS PLAY RECORD SHIFT SELECT/SELECT_ENC TEMPO_ENC X_ENC Y_ENC MOD_ENCODER_0 MOD_ENCODER_1 MOD0..MOD7 (the 8 gold-knob function buttons).
- `{"pad":{"x":0-17,"y":0-7,"hold":H}}`: same hold rules; x 16-17 are the sidebar columns.
- `{"knob":{"name":"SELECT|TEMPO|X|Y|MOD0|MOD1","turn":N,"press":1}}`: N detents (±32) on black knobs, N cycles on gold knobs (MOD0 lower, MOD1 upper). There are only two gold encoders; MOD0..MOD7 under `press` are buttons.
- `{"loadSong":{"path":"SONGS/..../NAME.XML"}}`: same load as the device's Load browser. Needs session view, no UI mode, nothing held.
- `{"screen":{}}` or the stock HID request `F0 00 21 7B 01 02 00 00 F7`: reply `F0 00 21 7B 01 02 40 00 00 <768 bytes 7-bit packed> F7`; 6 pages x 128 columns, bit 0 = top row of the page. No text form exists.
- Refused: LEARN, SELECT while SHIFT is held (opens settings), anything while in the settings menu or MIDI learn (leaving those writes flash), anything while the card routine runs.
- `python3 deluge.py press|pad|knob|load|screen ... | --test`. `screen` writes ~/Desktop/claude-screenshots/deluge-screen.png.

## Reply semantics (builds/deluge-v1.3.0-hands3.bin, firmware b242908e, not flashed yet)
- Reply means **done**: open, close, dir, read, write, delete, mkdir, rename, copy, move, utime, session, ping, newClip, getSong, getNotes, writeNotes, rowSettings, saveSong, screen. The work finished before the reply was sent.
- Reply means **started**: `loadSong` (ok = queued; the load runs right after as its own task, and every other sysex waits until it ends; poll `getSong` or `screen` to see it land). `press`/`pad` with a hold (ok = pressed; the release comes later). `knob` turns (ok = queued; the firmware steps one detent per ~1 ms, one gold edge per ~1 ms, so a turn of 32 lands within ~130 ms).
- `knob` turns are exact: N detents move exactly N steps, with no encoder acceleration and no gold-knob wiggle filter. Physical knobs still accelerate as before.
- The handler copies and pops each message before running it and never runs two at once, so a command that waits on the card or the scheduler (an injected press that opens a load, grid clip creation, saving) can't be processed twice. Held presses still release on time while one runs.
