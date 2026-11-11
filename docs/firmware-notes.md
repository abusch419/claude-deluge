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

## Remote control r2 (builds/deluge-v1.3.0-r2.bin, firmware branch claude/newclip 27e3ccb8, not flashed yet)
Replaces the hands/hands3 notes. Older builds (b242908e and earlier) must not be used for press/pad/knob/loadSong.
- **Off by default.** Settings > Community Features > USB Remote Control (7SEG `REMO`) must be On. Every command below (newClip, getSong, getNotes, writeNotes, rowSettings, saveSong, loadSong, press, pad, knob) answers `{"err":"remote off"}` when it is off and `{"err":"usb only"}` from the DIN port. Stock file commands are unchanged.
- **Errors** stay strings in `err` (these commands never touch the card through FatFs directly, so there is no FRESULT to return). `ok:1` means accepted.
- `{"press":{"button":"PLAY"}}` = 50 ms tap. `"hold":N` = hold N ms (1-10000). `"down":1` = hold until `{"press":{"button":"PLAY","up":1}}`, or 10 s, whichever is first. `hold:1` is now just a 1 ms hold. An `up` for a button already released by hand answers ok and injects nothing. Names: AFFECT_ENTIRE SONG/SESSION_VIEW CLIP/CLIP_VIEW SYNTH KIT MIDI CV KEYBOARD SCALE_MODE CROSS_SCREEN_EDIT BACK LOAD TAP_TEMPO SYNC_SCALING TRIPLETS PLAY RECORD SHIFT SELECT/SELECT_ENC TEMPO_ENC X_ENC Y_ENC MOD_ENCODER_0 MOD_ENCODER_1 MOD1..MOD8 (gold-knob function buttons, MOD7 = the firmware's MOD7). SAVE and LEARN are gone.
- `{"pad":{"x":0-17,"y":0-7}}` same hold rules. In grid layout song view `down:1` is refused (use a timed hold).
- `{"knob":{"name":"SELECT|TEMPO|X|Y|MOD_ENCODER_0|MOD_ENCODER_1","turn":N,"press":1}}`: N detents (+-32) on black knobs, N cycles on gold knobs (MOD_ENCODER_0 lower). Exact, no acceleration. At most 64 queued steps per knob (a gold cycle is 4); more answers `too many queued`.
- **Allowlist.** Injected input only lands when every UI open is song, arranger, clip (instrument/audio), keyboard or automation view, or the Load song browser is on top of one. Anything else (menus, sound editor, context menus, save screens, performance view, MIDI learn, a song loading) answers `ui not allowed`/`busy`/`midi learn`, and queued knob steps are dropped the moment the UI stops qualifying. Nothing is injected while SHIFT is held (`shift held`). In the browser only BACK, SELECT, LOAD and SELECT turns work, and SELECT/LOAD are refused when the startup song mode is "last opened" (that path writes CommunityFeatures.XML); use `loadSong` instead. Releases are never refused. SHIFT is refused while Shift Is Sticky is on (a tap would latch shift).
- Unplugging the USB cable releases everything held and clears queued turns.
- `{"loadSong":{"path":"SONGS/.../NAME.XML"}}`: first reply `ok:1` = queued; a second `^loadSong` reply follows with `done:1` or `err` once the load (and any song swap) has finished. Needs song view, no UI mode, nothing held. While it runs, song and input commands answer `busy`; other sysex keeps flowing. `python3 deluge.py load ...` waits for the second reply (120 s).
- `{"saveSong":{"path":"SONGS/.../NAME.XML","overwrite":1}}`: same file write as the device's Save (samples moved, temp-file overwrite), but never writes SETTINGS (no LASTSAVED startup-song update, no MIDIDevices.XML).
- `newClip` path must be `SYNTHS/.../NAME.XML`. It, `writeNotes` and `rowSettings` clear the undo history (remote edits are not undoable). In grid layout the new clip goes in the top row of a new column.
- Song commands answer `busy` only while a load is queued or running (not just because the Load browser is open).
- `getSong` now also returns the song `name`. Names in replies are escaped (`\"`, `\\`, `\u00XX` for control or non-ASCII bytes) and cut to 24 characters; replies never pass 1024 bytes.
- `screen` is gone: use the stock HID request `F0 00 21 7B 01 02 00 00 F7` (`python3 deluge.py screen`).
- Reply means done for everything except loadSong (see above), held presses (release comes later) and knob turns (queued; one step per ~1 ms).
