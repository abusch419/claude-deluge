# Agent playbook: controlling Alex's Deluge over USB, safely

For any AI agent driving the Deluge from the Mac. Read README.md first (device facts), then this. Every command below is from this repo; the file:line says where. Repo root = `~/dev/deluge/claude-deluge`.

## 0. Before you touch anything
1. **Which firmware is running?** Stock community 1.3.0 plus a custom remote-control build (writeNotes and load worked on 2026-11-13; exact rN unknown) [README.md "Checked on the device"]. The firmware branch `claude/newclip` has moved past r9: 21a06279 (2026-11-14, RECORD press allowed wherever PLAY is) is built as r10: `~/dev/deluge/builds/deluge-v1.3.0-r10.bin` (1781612 bytes, 2026-11-14 17:22, same minute as the commit), marked "not flashed yet" [git log claude/newclip; ls builds; `docs/firmware-notes.md:54`]. Whether r9 or r10 is on the device is unknown. If a remote command answers `remote off`, the setting Settings > Community Features > USB Remote Control is off (`docs/firmware-notes.md` r3 section); tell Alex, don't work around it.
2. **Never flash, never update the bootloader, never send firmware-load or debug SysEx**; list in `../firmware/midi-usb-sysex.md` §8; `../never-brick.md`; `../../CLAUDE.md:29`. No firmware change right before a show.
3. **Card writes**: never write, move, rename or delete on the card or the backup without Alex's yes for that exact action. One standing exception from Alex: after a live edit, save the song that is loaded, at its own path: `python3 live.py save <loaded song path> --overwrite` (`../../CLAUDE.md:87`; the firmware only allows overwrite of the loaded song, `docs/firmware-notes.md` r3 `saveSong`). New songs go in `SONGS/CLAUDE/` named `YYYY.MM.DD Name` (`../../CLAUDE.md:54-56`). Never touch `SETTINGS/` (`../../CLAUDE.md:29`). Third-party "send preset to Deluge" apps are card writes too (midi-cv-and-remote.md:141, "Third-party apps that write to the card").
4. **Run the guard**: `guard.py` in the background for every jam and test (`../../CLAUDE.md:71`). It listens on the QU-16 (avfoundation :5, ch 7+8) and on a peak over -4 dB or a stuck steady tone for 4 s it kills the Mac's play scripts and sends CC 120 + CC 123 on all 16 channels to "Deluge Port 1" [guard.py:5, 25-35, 49]. KB note: `docs/status.md:47` says the guard also loads a safe song (the code does not, guard.py:25-35) and gives the threshold as -10 dB (the code says -4.0, guard.py:5). Whether CC 120/123 stop a looping sample on the Deluge is unverified; loading another song while stopped is the proven silencer (`../../CLAUDE.md:71`).
5. **Say what's in the song before pressing play**: anything already in its clips plays along (`../../CLAUDE.md:60`).

## 1. Safety lessons (each one cost a session)
| Lesson | Why | Source |
|---|---|---|
| Keep delay feedback at or below **value 24** (on the 0-127 CC scale; safe_check's limit). Runaway is per patch: clavichord 20 fades, 24 long tail, 27 runs away (`../status.md:48`); toms ran away near 69 (`../raga-drone.md:18`); check every song/preset XML with `python3 tools/safe_check.py <file.XML>` before loading. On Alex's map the delay feedback CC **number is 52** (CC number 24 is FM carrier 1 feedback, a different thing). | Runaway echo: "about to have my head explode" | tools/safe_check.py:3-20; MIDIFollow-on-card.XML:19, 41; ../taste.md:12. Raga drone capped toms at 55 (`../raga-drone.md:18`); 24 is the single safe cap, use it. |
| Looping samples (`loopMode="2"` on a sample osc) keep ringing after STOP. Stop, then load another song to silence. | Tanpura drone rang after stop | `../status.md:50`; tools/build_drone3.py:42 (loopMode 2) |
| Song XML stores learned MIDI channels 0-15, so `<MIDIInput channel="9" .../>` is MIDI ch 10, which Alex's drum triggers send on (ddrum module: kick 35, snare 38/40, toms 43/45/48); `channel="10"` is ch 11 and his drums can NOT fire it (used on purpose for preview kits). Remove a ch-10 learn from kits that must not follow his drums. | Kits fired on every hit | `../../CLAUDE.md:89`; `../status.md:35`; tools/build_dub_play3.py:158-159 strips it; tools/add_preview_kit.py:52 adds it on purpose; `../firmware/midi-usb-sysex.md:399`; ~/dev/deluge/fw-v1.3.0/src/deluge/io/midi/learned_midi.cpp:75, 107-108 (raw 0-15 channel); `../raga-drone.md:11` |
| **Stop before loading** a song. Never send remote load or press commands while playing: a load during playback hung on "SONG WILL BEGIN..." and needed a power cycle. | Hang | `../../CLAUDE.md:77` |
| After adding a clip with `newtrack.py`, **stop and restart playback** so the new clip starts in step with the others [rule from the task brief; mechanism inferred: a clip made while playing starts at its own position]. | Parts off the beat ("I hated that", ../taste.md:13) | caller instruction 2026-11-14; ../taste.md:13 |
| **No kits via newClip**: the firmware only accepts `SYNTHS/` paths (`bad path` otherwise). Kits come from a song file or Alex's hands. | Refused / wrong instrument | DelugeFirmware `claude/newclip:src/deluge/storage/song_sysex.cpp:86-111` (`cardPathIn(path, "SYNTHS")`) |
| `newClip` and any song load **clear undo** (like by hand). | Lost undo | `docs/firmware-notes.md` r3/r7 undo notes |
| Test a changed song as a new copy with a new name; never overwrite and reload the song Alex is using. | | `../../CLAUDE.md:78` |
| Every script releases its notes when stopped; the Mac never plays hidden notes (every part is a visible track he can mute). | Stuck notes | `../../CLAUDE.md:64, 88` |
| Lock tempo once a part starts; start low, quiet, sparse; one change at a time; always a clear low pulse first. | Drift, shrill leads | `../../CLAUDE.md:62, 72-73, 95`; ../taste.md:54 |
| Don't press remote buttons mid-session when a human press is clearer; Alex's newer rule is "do it yourself" for known jobs. | | `../../CLAUDE.md:79` vs `:89` (the 2026-11-13 rule is newer) |
| Don't use press/pad/knob/load on "hands" builds b242908e and older, or press/pad/knob on r2-r4 (hands builds could reach Settings > Reset; r4 let SELECT open the sound editor and KEYBOARD open performance view, which can write SETTINGS/). | Settings wipe | `../../CLAUDE.md:65`; `docs/firmware-notes.md:85` (r5) |

## 2. Common jobs, exact commands
Connection: USB "Deluge Port 1"; MIDI Follow channel A = 1 on his device; B, C and all track channels unassigned (256) [MIDIFollow-on-card.XML:87-102]; Port 3 does not answer JSON file commands (`docs/firmware-notes.md:39`).

| Job | Command | Works on |
|---|---|---|
| See the screen | `python3 deluge.py screen [out.png]` (HID SysEx `F0 00 21 7B 01 02 00 00 F7`, saves the 128x48 screen as a 512x192 PNG (4x) to ~/Desktop/claude-screenshots/deluge-screen.png) | stock 1.3.0 [deluge.py:9-12, 61-66, 69, 187-188] |
| List/read card files | stock JSON SysEx `session`, `dir`, `open`, `read` via `tools/upload.py`'s `Deluge` class | stock 1.3.0 (`docs/firmware-notes.md:7`, `:38-41`) |
| Upload a file (yes needed) | `python3 tools/upload.py <local> </SONGS/NAME.XML> [--overwrite]` (refuses overwrite unless asked) | stock 1.3.0 (`docs/firmware-notes.md:43-46`) |
| Read the song (bpm, scale, clips, play state) | `python3 live.py song` | r-build [live.py:77, 298] |
| Read a clip's notes | `python3 live.py notes <clip>` | r-build [live.py:85] |
| Write notes (one undo step per message) | `python3 live.py write <clip> <pitch or drum row> pos:len:vel[:prob[:iter[:fill]]] ... [--clear]` then `python3 live.py save <loaded path> --overwrite` | r-build [live.py:162, 298; CLAUDE.md:87] |
| Undo the last remote write | `python3 live.py undo` | r-build [live.py:141] |
| Row length / direction | `python3 live.py row <clip> <y> [--length N] [--dir forward|reverse|pingpong|none]` | r-build [live.py:175, 288] |
| Clear a clip | `python3 live.py clear <clip>` | r-build [live.py:134] |
| Add a synth track | `python3 newtrack.py SYNTHS/Name.XML <ch 1-16>`, then stop and restart playback | r-build [newtrack.py:20-22, 42-45] |
| Load a song (stopped only) | `python3 deluge.py load SONGS/.../NAME.XML` (waits up to 120 s for `^loadSong done`; path must be SONGS/...XML) | r-build [deluge.py:36-41, 99, 185-186] |
| Press a button / tap a pad / turn an encoder | `python3 deluge.py press <BUTTON>`, `pad <x 0-17> <y 0-7>`, `knob <SELECT|TEMPO|X|Y> <turn>` (turns only: r5+ refuses every knob press, and deluge.py exits on press plus a non-zero turn; taps only, allowlist per view, gold knobs refused) | r5+ build [deluge.py:15-34, 168-183; firmware-notes:87 r5, r6] |
| Launch/mute a clip | r-build: tap its status pad, `deluge.py pad 16 <y>`, song view **rows** layout only, not a pending overdub | firmware-notes r5 allowlist |
| Play/stop | `deluge.py press PLAY` (refused while record is armed, r7) or MIDI start/stop if Settings > MIDI > Clock > Input is On (`../../CLAUDE.md:47`) | r-build / stock |
| Tweak a sound live | CC on channel 1 to the selected clip per MIDIFollow-on-card.XML (e.g. CC 74 LPF cutoff, 52 delay feedback, 53 delay rate, 7 volume) | stock 1.3.0 |
| Check an XML is echo-safe | `python3 tools/safe_check.py <file>` (exit 1 if any delay feedback > 24) | Mac only [tools/safe_check.py:17-21] |
| Silence everything | stop playback, then load another song (stopped) | `../../CLAUDE.md:71` |

## 3. Can an agent reach each brain feature remotely today?
Buckets: **CC** = stock 1.3.0 over MIDI Follow / notes / clock; **R** = needs the r-build (live.py / deluge.py / newtrack.py); **File** = edit song/preset XML on the Mac and upload (Alex's yes per file, then load while stopped); **No** = hands only (tell Alex the button path).

| Feature (brain file) | Reach | How |
|---|---|---|
| Notes, step edits, probability/iterance/fill per note (sequencing) | R | `live.py write ... pos:len:vel:prob:iter:fill` |
| Row length / direction, euclid-style rows (sequencing) | R | `live.py row`; euclid generated on the Mac then written |
| Arp on/off, preset, note/octave mode (sequencing) | File / No | no CC for mode/preset; edit `<arpeggiator>` in XML or Sound menu by hand |
| Arp gate, rate, rhythm, seq length, ratchets, note/bass/chord prob, spreads, reverse prob (sequencing) | CC | CC 50, 51, 42, 43, 45/49, 46/47/48, 37/39/40, 36 [MIDIFollow-on-card.XML] |
| Kit arp, randomizer LOCK (sequencing) | No / File | no CC for kit arp mode or LOCK [inferred from the map] |
| Note/row editors, custom iterance (sequencing) | R (values) / No (menus) | iterance/fill values via `live.py write`; editor UI is hands only |
| Scale, root, transpose (sequencing) | No | read with `live.py song`; change by hand (writeNotes refuses out-of-scale pitches, firmware-notes "Live song commands") |
| Save/load patterns (sequencing) | File | pattern XML in PATTERNS/ (card write), load by hand |
| Filters, envelopes, LFO rates, osc levels/pitch, wavetable position, FM amounts, portamento (synth-engine; no unison CC on the map) | CC | MIDI Follow map, selected clip only |
| LFO3/4, ENV3/4, patch cables, LFO shape, osc type, filter mode (synth-engine) | File / No | XML or menus; no CC on the map for cable depths [inferred] |
| New synth track (synth-engine) | R | `newtrack.py SYNTHS/...` |
| Mod FX type (Warbler, Dimension, Grain), reverb model (fx) | File / No | no CC for type/model |
| Mod FX rate/depth/feedback/offset, delay, reverb send, EQ, stutter rate, compressor threshold (fx) | CC | mod FX rate/feedback/offset CC 16/17/18, delay feedback/rate 52/53, reverb send 91, bass/treble 86/87 (treble freq 85), stutter rate 20, compressor threshold 27 [MIDIFollow-on-card.XML:11-23, 41-42, 68-71] |
| Song-level FX, master compressor, performance view (fx, performance) | No | AFFECT ENTIRE / performance view are hands only (perf view blocked from remote, firmware-notes r5) |
| Stem export (fx) | No, and never without a yes | writes to the card |
| Kits, samples, slicing, multisample, kit row sounds (kits) | File / No | kit edits by XML; no kits via newClip |
| Audio clips, looping, threshold recording (kits, midi) | No | record/arm gestures are hands only (RECORD press only allowed from 21a06279 = r10, not flashed yet) |
| Launch/mute clips, sections (performance) | R (pads) / CC (track channels, not set up) | status pad tap via `deluge.py pad 16 y` in rows layout; per-track Follow CC 89/90 toggles exist but Alex's track channels are unassigned |
| Tempo (performance) | R / CC clock | `deluge.py knob TEMPO <n>`; or Mac sends MIDI clock if clock input is on |
| Record to arranger, arranger edits (views, performance) | No | arranger pads refused remotely; record-to-arranger clears the arrangement after the scroll point |
| Load / save songs (file-formats) | R | `deluge.py load` (stopped), `live.py save` (loaded song only, or new path) |
| Settings, community features, MIDI Follow setup, device definitions (settings, midi) | No | never remote; SETTINGS/ is off limits |
| Screen read, file read (views, file-formats) | CC-level stock SysEx | `deluge.py screen`; JSON `dir`/`read` |

## 4. Show-day checklist
No firmware or settings changes; songs saved; guard running; delay feedback checked; looping-sample songs noted; Alex knows the one gesture to kill sound: stop, then load any other song while stopped.
