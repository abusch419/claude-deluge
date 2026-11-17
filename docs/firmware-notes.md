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
- `{"writeNotes":{"clip":i,"y":60,"notes":[[pos,len,vel]],"clear":0|1}}` → added, skipped (overlaps) or err. Needs session view, no UI mode. Refuses pitches outside the song scale on scale-mode clips. Max 32 notes per message; live.py sends 4. One undo step per message (r3).
- `python3 live.py song | notes <clip> | write <clip> <pitch> pos:len:vel ... [--clear]`.

## Remote control r16 (builds/deluge-v1.3.0-r16.bin, 1791236 bytes, sha256 dad51b29394b57e76ea0492c00a1ec1cc99ca53d3de39d077e35fdec608698eb, firmware branch claude/newclip b61a0356 (49f534c4 + b61a0356 on top of r15 8db70422), version string 1.3.0-dev-b61a0356, built 2026-11-17, NOT FLASHED YET, not run against the device)
Fixes the r15 lock-up while sampling into a kit row. Everything else behaves as r15.
- **What was wrong (read in code).** Sampling into a kit row (audition pad + RECORD), RECORD in the sample browser and the "Record audio" menu item all call `AudioRecorder::process()` (gui/ui/audio_recorder.cpp), a stock loop that only returns when the recording is finished. The loop pumps audio, the screen and the panel buttons itself and never runs the other tasks. The remote's RECORD press ran that loop inside the task that handles remote commands, so every later command (the pad release, `session`, `getState`, a BACK to stop it) waited behind the press that started it. The loop also never reads USB MIDI: with the task manager build, MIDI input is only read by the "midi routine" task, and during the loop the scheduler only runs inside card waits, where that task is held off. So notes, the screen request and the identity request went unanswered too, and stayed queued on the Mac.
- **The held pad was not the cause.** The recorder never looks at the audition pad. But the r13 release task also only got to run inside card waits during the loop, where it always defers, so both holds (the pad and the RECORD tap) stayed down for the whole recording. The r13 line "every held input lets go by itself after at most 10 s" was not true in this one loop.
- **The panel was not locked by the loop.** The loop reads the panel every pass and BACK, SELECT or RECORD end the recording (audio_recorder.cpp buttonAction). Nothing else in the code can end it and attach the sample, and the remote could not deliver a press, so Alex's BACK is what ended it, 7 min 29 s after RECORD (59,345,144 bytes of mono 24-bit audio). Inferred, not proven: the wait he saw after BACK was the stock "Working" pass, which rewrites the whole file to normalise it and holds off the panel and USB until it is done.
- **Stock behaviour a person can hit too:** while sampling into a kit row by hand, USB MIDI in (notes, clock, sysex) is dead until the recording is stopped, and after a long take the panel does nothing during "Working". The panel always stops the recording.
- **Fix 1, no remote press can block in the recorder.** When the press comes from the remote, `process()` returns at once and the "audio recorder slow" task runs one pass of the same loop per call until the recording is finished. The scheduler keeps running: replies, MIDI, releases and the panel all work while it records, and a remote `press BACK` (or SELECT, RECORD) stops it like a press at the panel. This covers all three ways into the recorder, by press or by release.
- **Fix 2, holds are released at their time during a recording started at the panel.** The stock loop now services remote releases each pass, right where it reads the panel buttons.
- **Release rule (unit tested):** a hold whose time is up, or whose `up` arrived, is released at the first pass with no card access and no song load running. Until then it stays pending: never dropped, never run inside the card routine. A release the firmware swallows (pads during a stem export) is retried instead of forgotten. The only waits left are a card routine or a song load in progress, and those end by themselves ("Working" after a long recording is the long one).
- **getState `menu`** is now the title the OLED shows (`MenuItem::getTitle`), so grouped horizontal pages read `LPF`, `ARP BASIC` and so on instead of `None`. For items whose list name and title differ, `menu` now gives the title.
- **getState `item`** (new): the highlighted child of a list menu, the selected item of a horizontal page (its full name; the screen shows a shortened column label), or the highlighted option of a context menu. Left out elsewhere. `python3 deluge.py state` prints it after the menu.
- Still stock in r16: a recording started at the panel keeps USB MIDI deaf until it is stopped; during "Working" nothing is answered; a remote-started recording runs until someone stops it (if the script dies, press BACK). A plain RECORD tap followed within 0.5 s by audition + RECORD also toggles record arm on the second release (stock short-press rule, hid/buttons.cpp), so leave half a second between them. Stop a sampling with BACK rather than RECORD.
- Unit tests 352/352 (5 new for the release rule: waits for its time, needs a safe point, released at the first safe pass and never earlier, pending and not dropped while the card stays busy, stop releases before the cap). They fail when the rule is broken (4 failures with the busy check removed, 1 with the already-up check removed). oled_handshake and oled_cv driver tests pass; the all_specs link failure is the old one. `python3 deluge.py --test` ok.
- **Re-test on the device after flashing (stopped, scratch song, nothing live):** 1. `hold 17,7`, `press RECORD`: the reply comes at once, `state` shows view audio_recorder and `held` falls to 0 within 10 s. 2. While it records: `state`, `screen` and a note on a learned channel all answer. 3. `press BACK`: recording stops, the row has the sample, view is back to instrument_clip. 4. Same start, but stop with the physical BACK. 5. Start at the panel with a remote hold down (`hold 17,6`, then Alex presses audition + RECORD): `held` is 0 when checked after he stops it, and the take is not cut short. 6. RECORD in the sample browser and the Record audio menu item by remote: start and stop. 7. A long take (2 min or more): after BACK, "Working" shows and everything answers again when it ends. 8. `state` on a shortcut page (SHIFT + LPF pad) shows `menu "LPF"` and an `item`; in the sound menu list `item` follows the SELECT turns; a context menu shows its option. 9. Repeat the r15 checks for resample and audio clip recording (unchanged code, same tasks).
- docs/dev/usb_remote_control.md in DelugeFirmware was updated for r16 in 49f534c4.

## Remote control r15 (builds/deluge-v1.3.0-r15.bin, 1789796 bytes, sha256 77a0a880acb7ad179ffc56fd220ac0921b50629b9a541e3723219d693d7d0b56, firmware branch claude/newclip 8db70422 (code 9893e7ec + 8db70422, docs a00151e0 between them), version string 1.3.0-dev-8db70422, built 2026-11-17, FLASHED 2026-11-17 by card reader (getState reports fw 1.3.0-dev-8db70422); same input rules as r13)
r14 (fbdace6b, builds/deluge-v1.3.0-r14.bin) was never flashed; r15 is r14 plus its review fixes and replaces it.
The remote can see what a person at the panel sees: which view and menu, SHIFT and AFFECT ENTIRE, record and count-in, which LEDs are lit, and the colour of every pad. All three read commands only read memory (no UI actions, no card), work in every view, while playing and during a load, and wait like every remote command while the card is busy.
- `{"getState":{}}` → `{"^getState":{ui, root, modes, menu?, play, rec, resample, countIn, shift, shiftStuck, held, fw, dbL, dbR, song?, tick?, bpm10, songY, layout, arrX?, arrZoom?, arrY?, clip, armed?, active?, pos?, posOf?, type, name, xScroll, xZoom, yScroll?, affectEntire?, drum?, drumName?}}`.
  - `ui`/`root`: view names such as `session`, `arranger`, `instrument_clip`, `audio_clip`, `keyboard_screen`, `automation`, `sound_editor`, `context_menu`, `load_song`, `performance`, or `none`. `modes`: currentUIMode bits (0 = no mode). `menu`: the sound editor item name or context menu title when one is open.
  - `rec`: `off`, `armed` (record on, stopped), `recording`, `arrangement`. `resample`: 1 while the output is being recorded to a file (RECORD+PLAY, SHIFT+RECORD or resample; audioRecorder.isCurrentlyResampling, true for the default OUTPUT source those use, hid/buttons.cpp:166-169 and 186-189, gui/ui/audio_recorder.h:37-38, definitions_cxx.hpp:875). `countIn`: 1 while a count-in runs (playing and ticksLeftInCountIn > 0). `bpm10`: tempo x 10.
  - `tick`: the raw swung tick counter since PLAY (playbackHandler); it is not a song position. `pos`: what a human sees, with `posOf`: `arranger` (song position in ticks, Song::getLivePos, when the arranger is playing) or `clip` (the current clip's playhead in ticks, Clip::getLivePos, when it is playing in session mode). Left out when stopped, or in session mode when the current clip is not active; the arranger position does not need a current clip.
  - `clip`: current clip index (same as getSong; -1 if none or arrangement-only). The current clip pointer is only used if it is in sessionClips or arrangementOnlyClips. `armed`: the clip will record (armedForRecording). `active`: the clip is playing or will play (Song::isClipActive). `type`, `name` (instrument), `xScroll`/`xZoom` (clip view), `yScroll` (instrument clips).
  - `affectEntire`: only sent when the root view is instrument clip view; anywhere else the AFFECT_ENTIRE LED in getLeds is the truth.
  - `drum` (kits): the note row index of the selected drum, the same index getNotes uses as `y` for kit rows, -1 if none. `drumName`: its name.
  - `songY`, `layout` (`rows`/`grid`): song view. `arrX`, `arrZoom`, `arrY`: only when the arranger is the root view.
  - `shift` (held), `shiftStuck` (sticky), `held` (remote inputs held), `fw` (version string), `dbL`/`dbR` (output level in dBFS from the engine's approximate RMS, -99 to 20; below about -31 means silent).
  - While a song loads or none is in place, the song fields are left out and `song` says `loading` or `no song`.
- `{"getLeds":{}}` → `{"^getLeds":{"on":"PLAY,KIT,...","blink":"RECORD,...","knob0":N,"knob1":N}}`. LED names are the button names `press` takes (SESSION_VIEW, CLIP_VIEW, ...) plus MOD1-MOD8; anything not listed is off. knob0/knob1: gold knob ring levels. Kept separate from getState so each reply stays under 1024 bytes.
- `{"getPads":{}}` → `{"^getPads":{"w":18,"h":8,"pressed":"m0,...,m7"}}`, a 0 byte, then 432 bytes packed like `read`: R, G, B per pad, row y 0 (bottom) first, x 0-17 in each row (16 = mute/status, 17 = audition), from the pad colour image the firmware keeps. `pressed`: one bit mask per row, bit x = pad down. One reply. Limits: no playhead (tick) squares, no flashing cursor and no greyout (those are added when the image is sent to the pads, PadLEDs prepareColour and setTickSquares, hid/led/pad_leds.cpp:136-302), and it may be caught mid-animation (zoom, scroll, view change).
- `getSong` clips gain `armed` (0/1, the clip will record). Existing fields and paging unchanged.
- **loadSong screen fix:** after a successful remote load the popup left from the old song is removed, the screen is redrawn and the sysex display mirror resends. Inferred fix: no difference between the hand and remote paths was found in the code (both go through LoadSongUI::performLoad and setUIForLoadedSong, which re-render the main image but never cancel a popup), so this clears any persistent popup and forces a redraw. Check on the device.
- **Firmware file guard narrowed:** the file API still refuses every `.bin`/`firmware`/`bootloader` path, except `open` (read or write), `delete` and `dir` of a card root file named exactly `deluge-claude-r<1-3 digits>.bin`, any case. Allowed forms: the name, optionally after `0:` and then any number of `/` (`deluge-claude-r15.bin`, `/deluge-claude-r15.bin`, `0:/DELUGE-CLAUDE-R15.BIN`, `0://deluge-claude-r15.bin`). Refused (`firmware path`): leading space (` deluge-claude-r14.bin`, `/ deluge-claude-r14.bin`, `0: deluge-claude-r14.bin`; r14 let these through and FatFs would have made a file with a leading space), `\`, `./`, `1:/`, `deluge.bin`, `SONGS/deluge-claude-r14.bin`, `deluge-claude-r14.bin.bak`, `deluge-claude-r14.bin.`, `deluge-claude-r1234.bin`, `bootloader.bin`, and the allowed name through rename/move/copy/mkdir/utime. SETTINGS/ writes, the reset menu and Dev sysex blocks are unchanged. So once r15 is on the device, `tools/upload.py <bin> /deluge-claude-r16.bin` can put the next build on the card (remove the old one first so only one .bin is there for the SHIFT-at-power-on flash).
- `python3 deluge.py state` prints the getState and getLeds result as readable lines, now with pos/posOf (tick in brackets), resampling, count-in, the clip's armed/active, and `drum row`. `python3 deluge.py pads [out.png]` prints the grid top row (y 7) first, `.` for off, otherwise a hue letter (R O Y G C B P M, W for white/grey) and brightness 1-9, `*` after a pressed pad, `|` before the mute and audition columns; with a path it also saves an 18x8 PNG scaled 24x.
- `deluge.py` waits 60 ms after every press, pad and knob command before returning, so two taps in a row never overlap into a combo (a RECORD tap then PLAY inside the 50 ms hold starts an output resample instead of arming record).
- Unit tests 347/347 (r15 new: leading-space firmware names refused, AFFECT ENTIRE only in instrument clip view, count-in, current clip must be in the song, pos source, drum row index, worst-case getSong clip entry with armed fits). The strict-name test fails with the r14 lenient check put back. oled_handshake and oled_cv driver tests pass. `python3 deluge.py --test` ok. Not run against the device.

## Remote control r13 (builds/deluge-v1.3.0-r13.bin, 1785448 bytes, sha256 3c1488f30ed09136d7dfba33359cbb86eec0ad0eec4331c058ea18583e6d9a46, firmware branch claude/newclip 888f4232, version string 1.3.0-dev-888f4232, built 2026-11-17, FLASHED 2026-11-17 (screen shows 1.3.0-DEV-888F4232); replaces r12, which was never flashed)
Claude can now work the Deluge like a person at the panel. The r5-r12 allowlist is gone.
- **Every input in every view and menu.** Every button (now also SAVE and LEARN), every pad (main grid x 0-15, mute/status x 16, audition x 17), every knob press and turn including both gold knobs (`MOD_ENCODER_0`, `MOD_ENCODER_1`; a turn of 1 is one full cycle, up to 16), SHIFT, RECORD, SELECT presses in any view and in menus.
- **Holds and combos are back.** `press`/`pad` take `"down":1` (hold), `"up":1` (let go) or `"hold":N` (1-10000 ms). Nothing else is refused because something is held, a UI mode is on, SHIFT is down, record is armed or the song plays. Every held input lets go by itself after at most 10 s, from its own task ("remote input releases"), so nothing sticks. At most 8 held at once (`too many held`); `up` on something not held → `not held`.
- `deluge.py hold <BUTTON|x,y>`, `release <BUTTON|x,y>`, `combo <HELD> <PRESSED>` (e.g. `combo SHIFT 3,4`, `combo 17,2 LOAD`; combo always sends the release, even if the middle press fails), `knob MOD_ENCODER_0 <turn>`, `knob <any> 0 --press`. Knob names X, Y, TEMPO map to the X_ENC, Y_ENC, TEMPO_ENC buttons for hold.
- **Now allowed that r12 refused:** anything that wipes undo or deletes content (BACK as undo, clear combos, deleting clips and rows by hand gestures, sound editor, performance view). Alex's song backups to GitHub before each session cover this. Browser LOAD/SELECT presses in "last opened" startup mode now update the startup song in SETTINGS/CommunityFeatures.XML, like a load by hand; changing settings through menus also saves them the way the device always does. Only the file API is blocked from SETTINGS/.
- **Still refused (hard):**
  - Stock file commands that write under SETTINGS/ (open with write, delete, mkdir, rename from or to, copy to, move from or to, utime) → `settings read only`. Reading SETTINGS/ still works. Leading `/`, `0:`, `\`, `./`, trailing dots, any case are all caught; any `..` → `bad path`. Applies even with USB Remote Control off.
  - Any file command (including read and dir) on a path containing `.bin`, `firmware` or `bootloader`, any case → `firmware path`. **This means a future firmware .bin can no longer be put on the card over USB with tools/upload.py; copy it with a card reader.**
  - Injected input in Settings > Reset settings: a SELECT on any of its five items (reset flash, community features, MIDI follow, MIDI devices, factory reset) → `menu item blocked`; inside the reset confirm menu everything except BACK and knob turns → `factory reset`. Backstop: the reset item and the confirm action ignore any injected press or release, whatever path it takes.
  - Dev sysex setting: SELECT presses and turns on it → `menu item blocked`. It only matters for firmware load over sysex, which this build does not include (`ENABLE_SYSEX_LOAD:BOOL=OFF` in DelugeFirmware/build/CMakeCache.txt; option default OFF, CMakeLists.txt:74).
  - There is no firmware update menu item in v1.3.0: gui/menu_item/firmware/ only has version.h, which shows the version. Updates happen through the bootloader at power-on.
- **Unchanged:** loadSong, getSong, getNotes, writeNotes, rowSettings, saveSong, newClip, deleteClip, setVolume, screen; off by default (Settings > Community Features > USB Remote Control); USB only; `busy` / `loading` / `no song` are the only other input refusals; 32-message queue cap.
- Unit tests 333/333 (r12's input allowlist tests replaced by combo, RECORD, menu SELECT, auto-release, SETTINGS/ write and reset menu tests; the SETTINGS/ and reset tests fail when their guard is removed). `python3 deluge.py --test` ok. Not run against the device.
- docs/dev/usb_remote_control.md in DelugeFirmware was updated for r13 and r14 in 59918aa7 and for r15 in a00151e0.

## Remote control r12 (builds/deluge-v1.3.0-r12.bin, 1784184 bytes, sha256 44710a62ea92a249fcdc588dfb6cf86b34ddb632fbdbd9c239bede89df47eb43, firmware branch claude/newclip 48b93cd6, built 2026-11-14, not flashed yet; replaces r11, which was never flashed)
Same as r11 plus:
- `newClip` takes optional `vol` 0-50 (Deluge knob scale, default 30). It sets the new track's own volume, the same param the LEVEL knob turns (synth: patched volume; kit: kit-level volume), saved in the song as `volume`. A vol outside 0-50 → `bad vol` and no clip is made. If the clip is made but the volume can't be set, the reply has `clip` plus `volErr`. Undo history is cleared after newClip as before, so no undo step for the volume. `python3 newtrack.py KITS/808.XML 10 --vol 25`.
- `{"setVolume":{"clip":i,"name":..,"clipName":..,"vol":0-50}}` → `{clip,vol}` or err: `bad vol`, `bad clip`, `clip changed`, not in session view / ui mode active, `recording`, `not synth or kit`, `automated` (volume has automation; refused so automation is never written), `no volume`. Works like a knob turn: one undo step, and repeats merge into it. `python3 live.py volume <clip> <0-50>`.
- Unit tests 339/339.

## Remote control r11 (builds/deluge-v1.3.0-r11.bin, 1783204 bytes, sha256 3c9a872b5ec6f660f7b075ef3e18b38e9acf3681d291f01e9a82bc18758fb726, firmware branch claude/newclip da5f8e1f, built 2026-11-14, not flashed yet)
Same as r10 plus:
- `{"deleteClip":{"clip":i,"name":..,"clipName":..}}` → `{clip}` or err. Runs the same code as deleting a clip by hand (hold clip + SAVE/DELETE in session view): the instrument is deleted, or hibernated if edited, when no other clip uses it; a clip also placed in the arranger stays there. Clears undo history like the hand delete (no undo step). Refuses: not in session view / ui mode active (so never while a clip view or arranger is open), `recording` (record on, or the clip is armed, an overdub or recording), `arranger playing`, `last clip`, `sync scaling clip`, `clip changed` (name check), `bad clip`. `python3 live.py delete <clip>` (no retry on timeout, on purpose: a lost reply plus retry could hit the next clip).
- `newClip` accepts `KITS/....XML` too (drum rows set up like a kit made by hand). `python3 newtrack.py KITS/808.XML 10`.
- Unit tests 338/338.

## USB file read/write timeouts while the song plays (read 2026-11-14, cause partly inferred, not tested on the device)
- File commands (open/read/write/close) are run by the "Handle pending SysEx traffic" task (deluge.cpp, priority 12, needs the SD card). It is skipped whenever the card is busy, and while a song plays the card is busy streaming samples (cluster loading runs at higher priority and inside the audio routine). So each request waits for a gap in streaming; with sample-heavy songs a gap can take long. Inferred from the scheduler code; not measured.
- Likely client bug (not fixed): tools/upload.py and tools/download.py match replies by command name only, so after one timeout a late reply can be taken as the answer to the next request. A first fix matching byte 6 (seq) on every reply broke connecting on the device (the `session` handshake reply does not carry the sent seq) and was reverted 2026-11-14. A retry would scope seq matching to read/write replies and be tested against the real handshake first.
- No firmware change: raising the sysex task's priority would take card time from sample streaming and risk dropouts during a jam.
- Safe workaround: do file transfers with playback stopped; while playing, expect slow transfers and keep retries.

## Remote control r10 (builds/deluge-v1.3.0-r10.bin, 1781612 bytes, sha256 6ce70ad9dd2c2948..., firmware branch claude/newclip 21a06279, built 2026-11-14, not flashed yet)
Same as r9 plus: RECORD press allowed in every view that allows PLAY (Alex: Claude may use RECORD). Unit tests 335/335.

## Remote control r8 (builds/deluge-v1.3.0-r8.bin, 1781644 bytes, sha256 20bc8759..., firmware branch claude/newclip 6c46b8d7, not flashed yet)
Replaces r7. Same rules as r7 except:
- Instrument clip grid pads are refused (`recording`) while the arrangement is recording.
- `writeNotes` reply adds `failed`: notes not added for lack of memory, counted apart from overlap `skipped`.
- If out of memory leaves a `writeNotes`/`rowSettings` edit changing nothing, the empty undo step is deleted. Redo history is still lost in that case.

## Remote control r7 (builds/deluge-v1.3.0-r7.bin, 1781300 bytes, sha256 2858dda3..., firmware branch claude/newclip 5dc1f2e1, superseded by r8)
Replaces r6. Same rules as r6 except:
- **PLAY refused whenever record is armed** (`record armed`), playing or stopped. Stopping with record armed deletes clips waiting to become overdubs.
- `writeNotes` with no notes and no clear → `no notes`; `clear:1` with no notes on an empty row → `nothing to clear` (live.py treats that as done). If every note overlaps an existing one and nothing is cleared, the reply is `added:0, skipped:n` with no undo step, so redo history stays.
- `getNotes`: a row with no notes but its own rowLen/dir counts as one item in total/count/offset, so it shows on exactly one page and paging always advances (r6 could stall on many such rows).
- `getSong` clips also carry `clip`: the clip's own name (often empty). Note commands take `clipName` next to `name`; either mismatch → `clip changed`. live.py sends both.
- A `name`/`clipName` containing `\` is refused (`bad name`). Names with `"`, `\` or non-ASCII come back escaped from getSong and can never match, so guarding on them fails closed: rename the clip or instrument to plain ASCII.
- Remote LOAD/SELECT presses in the song browser get the same TEMP/empty refusals and open-before-delete check as `loadSong` (refusal is a popup; the press reply is still ok). Manual loads are stock.
- Undo exceptions (cleared on purpose, like by hand): `newClip`, and any song load (`loadSong` or a browser load).

## Remote control r6 (builds/deluge-v1.3.0-r6.bin, 1780368 bytes, sha256 0f36268a..., firmware branch claude/newclip 8bdd62a1, superseded by r7)
Replaces r5. Same rules as r5 except:
- **BACK only in the song browser.** Outside it BACK is undo, and the next edit deletes the redo log, so a remote BACK could make a change permanent.
- `writeNotes`/`rowSettings` check undo is possible before starting the undo step, so a refusal keeps redo history (only out-of-memory while creating the step can still lose it, then `undo unavailable`).
- `writeNotes` `clear:1` clears notes only; the row's MPE expression stays. If the undo snapshot fails it refuses (`undo unavailable`) and leaves the row alone.
- `rowSettings` with a shorter length trims the row's notes and automation past the new end (one undo step).
- `getNotes`, `writeNotes`, `rowSettings` take `"name"`: the clip name exactly as `getSong` returned it (long names come back cut to 24 + `~`). Mismatch → `clip changed` (indices shift when clips are added/deleted/moved). live.py always sends it, fetching it from getSong first; `live.py undo` also refuses a snapshot taken of a differently named clip.
- `getNotes` lists rows with no notes when they have their own rowLen or dir (such a row can repeat across pages).
- `loadSong` refuses names starting with TEMP (any case, `temp file`) and 0-byte files (`empty file`); a file that does not open as a song fails before the current song is deleted. A remote load still drops unsaved edits, like a load by hand: save first.
- An injected LOAD press in the browser arms the song swap at once, so the sysex channel can't hang waiting for the deferred release.
- While record is armed or recording: TEMPO turns and status pads are refused (`recording`).
- Gold knobs removed from `knob` (SELECT, TEMPO, X, Y only); deluge.py knob refuses the rest.
- The 32-message queue cap (`queueFull`) also applies to stock file commands: wait for each reply.

## Remote control r5 (builds/deluge-v1.3.0-r5.bin, firmware branch claude/newclip bf176509, superseded by r6)
Replaces r4. Do not use r4 or older for press/pad/knob: r4 let a SELECT press in clip views open the sound editor (wipes undo) and KEYBOARD open performance view (wipes undo, can write SETTINGS/).
- **Default deny.** An injected input lands only if its (view, input) pair is on this list; anything else gets `not allowed`. Song view: PLAY, BACK, SONG, CLIP, TAP_TEMPO presses; X, Y, TEMPO, SELECT turns; the status pad (x 16) of an existing clip that is not a pending overdub, rows layout only (launch/mute). Arranger: PLAY, BACK, SONG, TAP_TEMPO; X, Y, TEMPO turns. Instrument clip view: PLAY, BACK, SONG, TAP_TEMPO; X, Y, TEMPO turns; main-grid pads (x 0-15) on an existing row (one undoable note edit). Audio clip view: PLAY, BACK, SONG, TAP_TEMPO; X, TEMPO turns. Keyboard and automation (clip) view: PLAY, BACK, SONG, TAP_TEMPO; TEMPO turn. Load song browser: BACK, SELECT, LOAD presses, SELECT turns (old playing / last-opened rules). Automation over the arranger, performance view and every menu: nothing.
- Refused now, allowed in r4: SELECT presses outside the browser, KEYBOARD, CLIP outside song view, SHIFT, RECORD, AFFECT_ENTIRE, TRIPLETS, CROSS_SCREEN_EDIT, every knob press, both gold knobs, song view main-grid and section pads, audition/mute pads.
- **Taps only.** `hold`, `down` and `up` are gone (`taps only`); `deluge.py press <BUTTON>` and `pad <x> <y>` only tap (50 ms).
- PLAY is refused while stopped with record armed (`record armed`).
- `knob` turn range is checked before anything is multiplied (r4 could overflow on a huge `turn`).

## Remote control r4 (builds/deluge-v1.3.0-r4.bin, firmware branch claude/newclip 40a60dfe, superseded by r5)
Replaces r3. Changes from r3:
- **More refusals** (one input would delete content or wipe undo): every `pad` in arranger (`no pads in arranger`; a tap deletes a clip instance); a pad on an empty song view slot or an empty kit row (`pad would add a clip or row`); in clip, keyboard and automation views SELECT turns (`would change preset`), SYNTH/KIT/MIDI/CV (`would change instrument`) and SCALE_MODE (`would clear undo`); SYNC_SCALING everywhere (`would clear undo`). Arranger buttons still work.
- **Releases** run from their own task, so a held remote input is always released (r3 could freeze the sysex channel on a grid pad tap).
- **Undo** of `writeNotes`/`rowSettings` reverts the edited clip from any view (r3 could freeze with E177 or edit the current clip instead). `rowSettings` `dir` is now undoable too, in the same step as a length change. A call that changes nothing makes no undo step.
- `newClip` needs `ch` 1-16 (`bad channel` otherwise). It clears undo only once the clip is in.
- `^queueFull` now names the dropped command: `{"^queueFull":{"err":"queue full","cmd":"press"}}`.
- After a successful `loadSong` the browser state matches a load by hand, so next-song works.
- Stock file commands (`write`, `delete`, `rename`, `move`, `copy`, ...) are untouched and not covered by the remote rules; the install procedure uses stock `write`.

## Remote control r3 (builds/deluge-v1.3.0-r3.bin, firmware branch claude/newclip 1592c020, superseded by r4)
Replaces r2. Older builds (r2 and earlier) must not be used for press/pad/knob/loadSong: r2 let a remote X_ENC hold + BACK clear the arrangement or a clip.
- **Off by default.** Settings > Community Features > USB Remote Control (7SEG `REMO`) must be On. Every command below (newClip, getSong, getNotes, writeNotes, rowSettings, saveSong, loadSong, press, pad, knob) answers `{"err":"remote off"}` when it is off and `{"err":"usb only"}` from anything but the Deluge's own USB device port (DIN and USB-hosted devices are refused). Turning the setting off drops queued knob steps and releases held inputs. Stock file commands are unchanged.
- **Errors** stay strings in `err`; `ok:1` means accepted. `busy` = card access right now, try again in a moment. `loading` = a song load is queued or running. `ui mode active` = something is held or a mode is on (song commands and input alike). `not in session view`, `no memory`, `undo unavailable` (arranger is recording) mean what they say.
- **One input at a time.** A new press, pad or knob turn is refused while any button or pad is down (by hand or by the remote: `input held`), while any UI mode is on (`ui mode active`; holding X, a pad, SAVE, etc.), or while SHIFT is held or stuck (`shift held`). So the remote can never form a combo (X+BACK clear, SAVE+ stem export, etc.). Releases are never refused; during card access or a load they are delayed, not dropped. Queued knob steps are re-checked one step at a time: on `busy` they wait, on anything else the rest are dropped.
- `{"press":{"button":"PLAY"}}` = 50 ms tap. `"hold":N` = hold N ms (1-10000). `"down":1` = hold until `{"press":{"button":"PLAY","up":1}}`, or 10 s. An `up` answers ok even if the release has to wait for card access. Names as r2 (no SAVE, no LEARN).
- `{"pad":{"x":0-17,"y":0-7}}` same hold rules. In grid layout song view `down:1` is refused.
- `{"knob":{"name":"SELECT|TEMPO|X|Y|MOD_ENCODER_0|MOD_ENCODER_1","turn":N}}` or `{"knob":{...,"press":1}}`, not both (`press or turn, not both`). N up to +-64 detents on black knobs, +-16 cycles on gold knobs (a cycle is 4 queued steps, 64 max per knob). Checked before anything happens.
- **Allowlist.** Input only lands when every UI open is song, arranger, clip, keyboard or automation view, or the Load song browser on top of one. In the browser only BACK, SELECT, LOAD and SELECT turns work; SELECT/LOAD presses are refused while playing (`playing`, a press would start a song swap) and when the startup song mode is "last opened" (`would write settings`). Use `loadSong`.
- `{"loadSong":{"path":"SONGS/.../NAME.XML"}}`: first reply `ok:1` (normal reply, request seq). When the load and any song swap finish, the Deluge sends its own message, type 04 seq 0: `{"^loadSong":{"done":1,"path":"..."}}` or `{"err":"load failed","path":"..."}`. Match it by path. Needs song view, no UI mode, nothing held. A LOAD button held by hand during the load does not hang it. `python3 deluge.py load ...` waits for it (120 s).
- `{"saveSong":{"path":"SONGS/.../NAME.XML"}}` refuses an existing file (`exists`). `"overwrite":1` only works for the song that is loaded, at its own path (`overwrite only the loaded song`).
- **Remote save and load never write SETTINGS/.** The device's Save also writes CommunityFeatures.XML (startup song "last saved") and MIDIDevices.XML; its Load writes CommunityFeatures.XML ("last opened"). The remote versions skip those on purpose: remote input must never write settings, and for the same reason browser LOAD/SELECT presses are refused in "last opened" mode. So after a remote save or load the startup song is not updated.
- **Undo.** `writeNotes` (including `clear`) and a `rowSettings` length change are each one undo step on the device, like editing by hand; a trimmed row gets its notes back on undo. A direction change is not undoable in r3 (undoable in r4). `newClip` still clears undo history, exactly like making a clip by hand (`SessionView::createNewInstrumentClip`). Loading a song clears it too (stock).
- **Queue.** At most 32 JSON sysex messages wait; more get `{"^queueFull":{"err":"queue full"}}` with the request seq.
- `getSong` returns the song `name`. Names are escaped (`\"`, `\\`, `\u00XX`) and cut to 24 characters with a trailing `~` when cut. Paths with `"` are refused. Replies never pass 1024 bytes.
- `screen` is gone: use `F0 00 21 7B 01 02 00 00 F7` (`python3 deluge.py screen`).
- Reply means done for everything except loadSong (see above), held presses (release comes later) and knob turns (queued; one step per ~1 ms).
