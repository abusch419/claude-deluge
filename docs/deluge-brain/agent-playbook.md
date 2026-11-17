# Agent playbook: controlling Alex's Deluge over USB, safely

For any AI agent driving the Deluge from the Mac. Read README.md first (device facts), then this. Every command below is from this repo; the file:line says where. Repo root = `~/dev/deluge/claude-deluge`.

## 0. Before you touch anything
1. **Which firmware is running?** r15, version string `1.3.0-dev-8db70422` (stock community 1.3.0 plus Claude's remote-control commits, branch `claude/newclip`), flashed 2026-11-17; `getState` reports it as `fw` (`docs/firmware-notes.md` r15 heading; device-checks.md). Check it first: `python3 deluge.py state` prints `fw`. If a remote command answers `remote off`, Settings > Community Features > USB Remote Control is off (`docs/firmware-notes.md` r3 section); tell Alex, don't work around it.
   - **How a build gets on the device**: Claude only builds the .bin. Alex flashes it by holding SHIFT at power-on with exactly one .bin in the card root (r15 went on by card reader). From r15 the file API can put a root file named exactly `deluge-claude-rNNN.bin` on the card; every other `.bin`/`firmware`/`bootloader` path stays refused (`docs/firmware-notes.md` r15 "Firmware file guard narrowed"). Never the bootloader.
2. **Never flash, never update the bootloader, never send firmware-load or debug SysEx**; list in `../firmware/midi-usb-sysex.md` §8; `../never-brick.md`; `../../CLAUDE.md:29`. No firmware change right before a show.
3. **Card writes**: never write, move, rename or delete on the card or the backup without Alex's yes for that exact action. One standing exception from Alex: after a live edit, save the song that is loaded, at its own path: `python3 live.py save <loaded song path> --overwrite` (`../../CLAUDE.md:87`; the firmware only allows overwrite of the loaded song, `docs/firmware-notes.md` r3 `saveSong`). New songs go in `SONGS/CLAUDE/` named `YYYY.MM.DD Name` (`../../CLAUDE.md:54-56`). Never touch `SETTINGS/` (`../../CLAUDE.md:29`). Third-party "send preset to Deluge" apps are card writes too (midi-cv-and-remote.md:141, "Third-party apps that write to the card").
4. **Run the guard**: `guard.py` in the background for every jam and test (`../../CLAUDE.md:71`). It listens on the QU-16 (avfoundation :5, ch 7+8) and on a peak over -4 dB or a stuck steady tone for 4 s it kills the Mac's play scripts and sends CC 120 + CC 123 **and a note-off for all 128 notes** on all 16 channels to "Deluge Port 1" [guard.py:5, 25-38]. The note-offs are what work: on the device CC 120/123 did not cut a held note, note-offs did (device-checks.md, r13 item 3). Loading another song while stopped is still the proven silencer for looping samples (`../../CLAUDE.md:71`).
5. **Say what's in the song before pressing play**: anything already in its clips plays along (`../../CLAUDE.md:60`).

## 1. Safety lessons (each one cost a session)
| Lesson | Why | Source |
|---|---|---|
| **Look before every tap**: `deluge.py state` (or `st` in hands.py) and `deluge.py pads` first. Views scroll, so a sideways-scrolled clip puts a tap on another bar. | Taps landed somewhere else | device-checks.md "Lessons for driving" |
| **Empty rows create things**: a song-view row with no status pad is empty, and tapping it makes a new clip (default synth); in a kit it makes a new drum row. | Stray clips | device-checks.md r13 "How the remote behaves", r15 lessons |
| **BACK outside a menu is undo.** Count BACK presses when leaving menus. | Undid work | device-checks.md r13 lessons |
| **Value turns accelerate**: a SELECT turn of 1 is one step, bigger turns jump (5 moved 21 steps). Use single steps (`turn NAME n` in hands.py). | Volume went 34 to 0 | device-checks.md r13 lessons |
| **Two taps need 60 ms between them**, or RECORD then PLAY overlaps into RECORD+PLAY and starts an output resample to SAMPLES/RESAMPLE. deluge.py waits 60 ms itself from r15. | Resample instead of record | device-checks.md r13 lessons; `docs/firmware-notes.md` r15 |
| **Read a value before changing it**: open the parameter by its shortcut pad to see the number. A gold-knob turn changes it at once and turns are not always symmetric. | SIDE LEVEL 64 to 0 after +2 -2 | device-checks.md "Lessons for driving" |
| **The 1-bar count-in drops the first recorded notes**: wait until `countIn` is 0 before playing. | First tap not recorded | device-checks.md r15 row 11 |
| **Clips saved with `isArmedForRecording="0"` do not record** (notes or automation). Arm the clip first (hold RECORD + its pad, or check `armed` in `state`). 16 of 22 Psych Run clips are saved unarmed. | Take recorded nothing | device-checks.md r13 item 5 |
| Keep delay feedback at or below **value 24** (on the 0-127 CC scale; safe_check's limit). Runaway is per patch: clavichord 20 fades, 24 long tail, 27 runs away (`../status.md:48`); toms ran away near 69 (`../raga-drone.md:18`); check every song/preset XML with `python3 tools/safe_check.py <file.XML>` before loading. On Alex's map the delay feedback CC **number is 52** (CC number 24 is FM carrier 1 feedback, a different thing). | Runaway echo: "about to have my head explode" | tools/safe_check.py:3-20; MIDIFollow-on-card.XML:19, 41; ../taste.md:12. Raga drone capped toms at 55 (`../raga-drone.md:18`); 24 is the single safe cap, use it. |
| Looping samples (`loopMode="2"` on a sample osc) keep ringing after STOP. Stop, then load another song to silence. | Tanpura drone rang after stop | `../status.md:50`; tools/build_drone3.py:42 (loopMode 2) |
| CC 120/123 do not silence held notes; send note-offs (guard.py does). | Held note kept sounding | device-checks.md r13 item 3 |
| Song XML stores learned MIDI channels 0-15, so `<MIDIInput channel="9" .../>` is MIDI ch 10, which Alex's drum triggers send on (ddrum module: kick 35, snare 38/40, toms 43/45/48); `channel="10"` is ch 11 and his drums can NOT fire it (used on purpose for preview kits). Remove a ch-10 learn from kits that must not follow his drums. | Kits fired on every hit | `../../CLAUDE.md:89`; `../status.md:35`; tools/build_dub_play3.py:158-159 strips it; tools/add_preview_kit.py:52 adds it on purpose; `../firmware/midi-usb-sysex.md:399`; ~/dev/deluge/fw-v1.3.0/src/deluge/io/midi/learned_midi.cpp:75, 107-108 (raw 0-15 channel); `../raga-drone.md:11` |
| **Stop before loading** a song. Never send remote load or press commands while playing: a load during playback hung on "SONG WILL BEGIN..." and needed a power cycle. | Hang | `../../CLAUDE.md:77` |
| After adding a clip with `newtrack.py`, **stop and restart playback** so the new clip starts in step with the others [rule from the task brief; mechanism inferred: a clip made while playing starts at its own position]. | Parts off the beat ("I hated that", ../taste.md:13) | caller instruction 2026-11-14; ../taste.md:13 |
| **No kits via newClip**: the firmware only accepts `SYNTHS/` paths (`bad path` otherwise). Kits come from a song file or Alex's hands. | Refused / wrong instrument | DelugeFirmware `claude/newclip:src/deluge/storage/song_sysex.cpp:86-111` (`cardPathIn(path, "SYNTHS")`) |
| `newClip` and any song load **clear undo** (like by hand). | Lost undo | `docs/firmware-notes.md` r3/r7 undo notes |
| Test a changed song as a new copy with a new name; never overwrite and reload the song Alex is using. | | `../../CLAUDE.md:78` |
| Every script releases its notes when stopped; the Mac never plays hidden notes (every part is a visible track he can mute). | Stuck notes | `../../CLAUDE.md:64, 88` |
| Lock tempo once a part starts; start low, quiet, sparse; one change at a time; always a clear low pulse first. | Drift, shrill leads | `../../CLAUDE.md:62, 72-73, 95`; ../taste.md:54 |
| Don't use the remote on "hands" builds b242908e and older or on r2-r4 (they could reach Settings > Reset). On r15 the reset items, Dev sysex and SETTINGS/ file writes are refused in firmware, but menus still save settings the way the device always does, so don't change settings without Alex. | Settings wipe | `../../CLAUDE.md:65`; `docs/firmware-notes.md` r13 "Still refused" |

## 2. Common jobs, exact commands
Connection: USB "Deluge Port 1"; MIDI Follow channel A = 1 on his device; B, C and all track channels unassigned (256) [MIDIFollow-on-card.XML:87-102]; Port 3 does not answer JSON file commands (`docs/firmware-notes.md:39`). All rows below were run on r15 on 2026-11-17 unless marked (device-checks.md).

| Job | Command | Works on |
|---|---|---|
| See the screen | `python3 deluge.py screen [out.png]` (128x48 OLED as a 4x PNG in ~/Desktop/claude-screenshots/) | stock 1.3.0 [deluge.py] |
| See the view, mode, record state, clip, LEDs | `python3 deluge.py state` (getState + getLeds as lines: ui, play, rec, countIn, clip, armed, active, scroll, AFFECT ENTIRE, drum) | r15 |
| See the pads | `python3 deluge.py pads [out.png]` (grid top row first, hue letter + brightness, `*` = pressed) | r15 |
| Tap a button / pad | `deluge.py press <BUTTON>`, `deluge.py pad <x 0-17> <y 0-7>` (x 16 = status/mute, 17 = audition) | r15 |
| Hold, let go, combo | `deluge.py hold <BUTTON|x,y>` (lets go by itself after 10 s), `release <BUTTON|x,y>`, `combo <HELD> <PRESSED>` (e.g. `combo SHIFT 6,7`, `combo 17,2 LOAD`) | r15 |
| Turn or press any knob, gold knobs too | `deluge.py knob <SELECT|TEMPO|X|Y|MOD_ENCODER_0|MOD_ENCODER_1> <turn> [--press]`; MOD1-8 pick the gold knob pair | r15 |
| Many steps in one go | `python3 hands.py "<step>; <step>; ..."`: press, pad, hold, release, combo, knob, kpress, `turn NAME n` (single steps, no acceleration), `type TEXT`, wait, `st`, `pads`, `screen`, load, note, cc, noteoff-all (USAGE at hands.py:10-16) | r15 |
| Save under a new name, like a person | SAVE, then `type` on the pad keyboard (`<` = backspace, the first one clears the whole proposed name; `\n` = enter); new songs go in SONGS/CLAUDE/ | r15, device-checks.md row 18 |
| Load from the browser, like a person | stopped: LOAD, turn SELECT or `type` to search, LOAD | r15, device-checks.md row 19 |
| List/read card files | stock JSON SysEx `session`, `dir`, `open`, `read` via `tools/upload.py`'s `Deluge` class | stock 1.3.0 (`docs/firmware-notes.md:7`, `:38-41`) |
| Upload a file (yes needed) | `python3 tools/upload.py <local> </SONGS/NAME.XML> [--overwrite]` (refuses overwrite unless asked) | stock 1.3.0 (`docs/firmware-notes.md:43-46`) |
| Read the song (bpm, scale, clips, armed, play state) | `python3 live.py song` | r-build [live.py:77, 298] |
| Read a clip's notes | `python3 live.py notes <clip>` | r-build [live.py:85] |
| Write notes (one undo step per message) | `python3 live.py write <clip> <pitch or drum row> pos:len:vel[:prob[:iter[:fill]]] ... [--clear]` then `python3 live.py save <loaded path> --overwrite` | r-build [live.py:162, 298; CLAUDE.md:87] |
| Undo the last remote write | `python3 live.py undo` (or BACK outside a menu) | r-build [live.py:141] |
| Row length / direction | `python3 live.py row <clip> <y> [--length N] [--dir forward|reverse|pingpong|none]` | r-build [live.py:175, 288] |
| Clear a clip | `python3 live.py clear <clip>` | r-build [live.py:134] |
| Add a synth track | `python3 newtrack.py SYNTHS/Name.XML <ch 1-16>`, then stop and restart playback | r-build [newtrack.py:20-22, 42-45] |
| Load a song by path (stopped only) | `python3 deluge.py load SONGS/.../NAME.XML` (waits up to 120 s for `^loadSong done`) | r-build [deluge.py] |
| Launch/mute a clip | song view: tap its status pad, `deluge.py pad 16 <y>` | r15, device-checks.md row 13 |
| Play/stop, record | `deluge.py press PLAY`; record: RECORD, wait 60 ms, PLAY, wait out the count-in | r15, device-checks.md row 11 |
| Tweak a sound live | CC on channel 1 to the selected clip per MIDIFollow-on-card.XML (e.g. CC 74 LPF cutoff, 52 delay feedback, 53 delay rate, 7 volume); recorded as automation when record is on and the clip is armed and active | stock 1.3.0; device-checks.md r13 item 5 |
| Check an XML is echo-safe | `python3 tools/safe_check.py <file>` (exit 1 if any delay feedback > 24) | Mac only [tools/safe_check.py:17-21] |
| Silence everything | stop playback, then load another song (stopped); note-offs for held notes | `../../CLAUDE.md:71`; device-checks.md r13 item 3 |

## 3. Can an agent reach each brain feature remotely today?
On r15 the remote can press every button, pad and knob a person can, so every panel feature is reachable. What stays refused: writes under SETTINGS/ through the file API, firmware/.bin paths other than root `deluge-claude-rNNN.bin`, the Settings > Reset items, and Dev sysex (`docs/firmware-notes.md` r13 "Still refused", r15).
Buckets: **CC** = stock 1.3.0 over MIDI Follow / notes / clock; **R** = r-build commands (live.py / newtrack.py); **Panel** = button, pad and menu presses through deluge.py / hands.py; **File** = edit song/preset XML on the Mac and upload (Alex's yes per file, then load while stopped). **Verified** = exercised in device-checks.md (row or item number); **not yet exercised** = reachable but untried.

| Feature (brain file) | Reach | Status |
|---|---|---|
| Notes, step edits, probability/iterance/fill per note (sequencing) | R / Panel | verified: pad add/delete, length, velocity, probability (rows 2-5); `live.py write` used since r3 |
| Row length / direction, euclid-style rows (sequencing) | R / Panel | `live.py row`; euclidean menu not yet exercised |
| Arp on/off, preset, note/octave mode (sequencing) | Panel / File | verified: SHIFT + arp pad, PRESET OFF to UP and back (row 27); note/octave mode not yet exercised |
| Arp gate, rate, rhythm, seq length, ratchets, note/bass/chord prob, spreads, reverse prob (sequencing) | CC | CC 50, 51, 42, 43, 45/49, 46/47/48, 37/39/40, 36 [MIDIFollow-on-card.XML] |
| Kit arp, randomizer LOCK (sequencing) | Panel / File | not yet exercised |
| Note/row editors, custom iterance (sequencing) | R / Panel | not yet exercised as editors |
| Scale, root, transpose (sequencing) | Panel | verified: scale mode on/off, SHIFT + SCALE cycles 12 scales, Y_ENC transpose (rows 24-26); root change not yet exercised; writeNotes still refuses out-of-scale pitches |
| Undo / redo, zoom, scroll, clip length (sequencing, views) | Panel | verified (rows 6-8) |
| Record notes live, count-in (sequencing) | Panel | verified (row 11) |
| Save/load patterns (sequencing) | File / Panel | not yet exercised (card write) |
| Filters, envelopes, LFO rates, osc levels/pitch, wavetable position, FM amounts, portamento (synth-engine) | CC / Panel | verified: LPF by shortcut pad (row 10), gold knobs (row 9) |
| LFO3/4, ENV3/4, patch cables, LFO shape, osc type, filter mode (synth-engine) | Panel / File | not yet exercised |
| New synth track (synth-engine) | R / Panel | verified: tap an empty row, delete with clip pad + SAVE (row 14); `newtrack.py` |
| Mod FX type, reverb model, mod FX/delay/reverb/EQ/stutter/compressor values (fx) | CC / Panel | CC as before [MIDIFollow-on-card.XML:11-23, 41-42, 68-71]; menus not yet exercised |
| Per-drum distortion, kit FX (fx) | Panel | verified (row 17; r13 item 2) |
| Song-level FX, master volume (fx) | Panel | verified: SONG menu MASTER (r13 item 6) |
| Performance view (fx, performance) | Panel | verified: hold = momentary (row 22) |
| Stem export (fx) | Panel, never without a yes | writes to the card |
| Kits: select drum, mute row, add hit (kits) | Panel | verified (row 16) |
| Samples, slicing, multisample, audio clips, looping, threshold recording, sampling (kits, midi) | Panel | verified: create and delete an empty audio clip (row 30); recording and sampling not yet exercised, they write WAVs to the card, so need Alex's yes |
| Launch/mute clips, sections (performance) | Panel / CC | verified status pad (row 13); per-track Follow CC 89/90 needs track channels Alex has not set |
| Tempo, swing (performance) | Panel / CC clock | verified (row 15) |
| Arranger edits (views, performance) | Panel | verified place and remove an instance (row 21); record-to-arranger not yet exercised, it clears the arrangement after the scroll point |
| Record a knob or CC move as automation (sequencing, midi) | Panel / CC | verified gold knob (row 12) and MIDI Follow CC (r13 item 5) |
| Load / save songs (file-formats) | Panel / R | verified browser load and named save (rows 18-19); `deluge.py load`, `live.py save` |
| Settings menu (settings) | Panel, read only | verified browsing (row 20); changing settings, MIDI Follow setup and device definitions are Alex's |
| Preset change (synth-engine) | Panel | verified: turn SELECT in a synth clip (row 23) |
| MIDI learn (midi) | Panel | verified: LEARN + audition pad + a note from the Mac set the clip's channel (row 28) |
| Stutter (fx) | Panel | press held (row 29); the effect itself not measured |
| Per-track MIDI Follow, USB host (midi) | none yet | per-track Follow needs a settings change Alex reserves for himself; USB host needs a cable (device-checks.md "Still not exercised") |
| Screen, view, LED and pad read (views) | r15 SysEx | verified (`screen`, `state`, `pads`, every row) |

## 4. Show-day checklist
No firmware or settings changes; songs saved; guard running; delay feedback checked; looping-sample songs noted; Alex knows the one gesture to kill sound: stop, then load any other song while stopped.
