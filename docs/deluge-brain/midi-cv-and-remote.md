# MIDI, CV and remote control (including from the Mac)

Plain English: the Deluge talks MIDI on 5-pin DIN in/out and USB (3 virtual ports when plugged into the Mac; USB host for keyboards too), sends 2 CV + 4 gate outputs, and takes clock in. You can map controllers to almost anything (MIDI learn), let one controller follow whatever clip is selected (MIDI Follow), trigger transport/loop commands from footswitches, and read/write files over SysEx (stock 1.3.0). Byte-level reference: `../firmware/midi-usb-sysex.md` (ports, routing order, CC table, clock, SysEx, never-send list).

For Alex: the Mac side (his Python tools: `deluge.py`, `live.py`, `dub.py`, `upload.py`) drives the Deluge mostly with notes and CCs over USB Port 1 (MIDI Follow channel 1), reads the screen and files over SysEx, and his drum triggers reach the Mac through the Deluge's DIN MIDI Thru (`CLAUDE.md:46`).

## Ports and channels
- USB: Port 1 (main), Port 2 (MPE or second device), Port 3 (reserved: companion apps) since c1.0; port order fixed c1.0.1/c1.1 [cl]. Settings > MIDI > Devices lists them. On 1.3.0 JSON file commands answer on Ports 1 and 2, not 3 (`docs/firmware-notes.md:39`).
- c1.3 per-device settings: **MIDI Thru** per port (overrides the global switch once devices are set up) and **Use Relative CC** [cl c1.3]. Alex's fix: Shift+SELECT > MIDI > Devices > DIN ports > MIDI-Thru > On (`CLAUDE.md:46`).
- MIDI clips: pick channel with SELECT turn; program/bank/sub-bank (shown 0-127 since c1.3); gold knobs send CCs (gold + turn SELECT picks the CC); MIDI arp; MPE collapse (c1.1); CC renaming + device definition files (c1.3) [cl; video: aBeeDwukpTs].
- MIDI presets saved in `MIDI/` (c1.1) [cl].

## MIDI learn [doc: reference/shortcuts.mdx; cf §3.3]
- Clip/instrument note input: hold LEARN + hold the clip (or audition pad), play a note.
- Param to an external knob: hold LEARN + turn the hardware knob while the param is selected (gold slot or menu). Unlearn: Shift + LEARN.
- Song params and kit affect-entire params learnable (c1.1).
- Whole kit to one channel (c1.1).
- Clip/section launch: **Song menu > MIDI Learn** (c1.3; in grid view this menu learns launch; in row view launch and instrument). Hold a clip/section and send MIDI; press again to unlearn [cl c1.3].
- Learned params survive preset changes (c1.3 fix) [cl].

## Global MIDI commands (Settings > MIDI > Commands)
Exactly 12 [src: definitions_cxx.hpp:584-598]: Playback restart, Play, Record, Tap, Loop, Loop continuous layering, Undo, Redo, Fill, Transpose, Next song (c1.3), Shift (c1.3: note on / CC>0 = down). There is no separate Stop command (Play toggles) [inferred] [cl; ../firmware/midi-usb-sysex.md §4]. Learnable as notes, CCs (c1.0) or program changes (c1.1) [cl]. Quick learn of LOAD NEXT SONG: hold LEARN + LOAD and send [cf §3.3].
For Alex: a footswitch or a spare drum pad on LOOP / LAYERING LOOP / FILL is the hands-free control set while drumming [inferred]. NEXT SONG loads another song: treat as dangerous mid-jam (`../firmware/midi-usb-sysex.md` §8.6).

## MIDI Follow (c1.1, big c1.3 update)
- Settings > MIDI > MIDI-Follow: channels A (synth/MIDI/CV), B (kit), C (params), feedback channel/rate/filter, kit root note, display param [doc: midi_follow_mode.mdx; cf §3.3].
- Incoming notes play the selected/active clip; CCs set its params from a CC map. Map file: `SETTINGS/MIDIFollow.XML` in c1.3 (moved from flash; **delete old MIDIFollow.XML files when upgrading to 1.3** so it regenerates) [cl c1.3]. Alex's backup has the old root file from 1.1.1; check the SETTINGS/ copy on the card (read-only) before trusting CC numbers.
- Feedback sends current values back as CCs when context changes (Alex's device does this, `docs/firmware-notes.md:40`).
- c1.3 per-track channels (up to 16): track 1 = bottom arranger row / left grid column; CC 89 toggles mute (with SHIFT = instant), CC 90 toggles solo; feedback modes TRACK, TRACK+A/B/C [cl c1.3].
- Kit arp params controllable [doc: arpeggiator.mdx]. Select Kit Row setting moves knob focus with incoming notes (c1.1) [cf §3.3].
- Grid view: the pulsing clip is the one MIDI Follow controls (c1.3) [cl].
- Videos: Bay Mud MIDI Follow with external gear [video: G424fN_hcsQ], Ron Cavagnaro basics and grid workflow [video: avUcqCHGcUs, WKI__I8qBIU].

## Takeover (Settings > MIDI > Takeover)
Jump (default), Pickup, Scale (c1.0), Relative (c1.1); relative per device c1.3 [cf §3.3].

## MIDI transpose (c1.1)
See sequencing.md: a channel (command TRANSPOSE) or a MIDI clip set to "Transpose" changes the key of all scale clips [cf §3.3].

## Clock and sync
- Clock in/out over DIN and USB (24 PPQN, start/stop/continue/SPP); defaults on; much more stable clock in 1.3.0 on gate/USB/DIN [gh release v1.3.0; ../firmware/midi-usb-sysex.md §5].
- No tempo-by-CC; set tempo by clock or TAP command [../firmware/midi-usb-sysex.md §5, inferred there].
- Tempo magnitude matching and relative-speed settings [doc: manual/device_overview/controls.mdx].
- Nudge: HORIZONTAL + turn TEMPO [doc: reference/shortcuts.mdx].
For Alex: his Mac tempo follower (`tempo.py`) can follow his kick; sending MIDI clock from the Mac to the Deluge makes the backing follow him [inferred; matches CLAUDE.md plan order].

## CV and gate
- 2 CV out (1 V/oct), 4 gate out; gates 3/4 default to clock and run, configurable in Settings > CV/Gate [video: baNWSA69ock; doc: manual/engines/cv_gate_engine.mdx].
- CV clip: SELECT turn picks CV 1, 2, or **both** (c1.3; CV2 source Off / Y / aftertouch / velocity); arp works on CV; CV clips nameable (c1.3) [cl c1.3].
- Kit rows to gates (audition + CV, lower gold picks gate) for triggering modular drums [doc: reference/shortcuts.mdx].
- Clock in jack.
- Tricks [video: baNWSA69ock, SynthDad]: Deluge as MIDI-to-CV converter (learn a CV track to a USB keyboard); CV2 as a modulation source by sequencing "notes" as voltages; the arpeggiator over 5 octaves as a tempo-synced sample&hold/ramp (random mode = stepped random); arp at very fast rates as an audio-rate sawtooth/triangle; gate outputs as audio-rate square waves (gate length = pulse width). (He calls the arp "LFO" in the video.)
- RSKT Video Manual 14 CV [video: Cf509wo2GWg], 13 MIDI [video: J6wCv4PXKNo].

## MIDI device definition files (c1.3)
Name CCs per MIDI instrument; files in `MIDI_DEVICES/DEFINITION/`; labels show on gold popups and automation [cl c1.3; doc: midi_device_definition_files.mdx].

## Third-party
LUMI Keys scale sync (c1.1) [cf §4.10.1]; Loopy Pro and TouchOSC MIDI Follow templates (c1.1) [cf §3.3]; Norns midigrid layout (c1.0). Mac-only stem upload tool by Michael Forrest [video: GxpPS_kQ960]. Downrush (wireless card editing with a WiFi SD card) [video: aBeeDwukpTs]. Vuefinder / DEx companion apps [doc: resources/applications/overview.mdx].

## SysEx on stock 1.3.0 (what an agent can use today)
Full protocol: `../firmware/midi-usb-sysex.md` §7 and `fw-v1.3.0/docs/dev/SysExProtocolNotes.md`.
- Universal identity request: reply includes firmware version (c1.2) [cl]. Ping, popup.
- **Screen read** (HID 02): mirror the OLED or 7-seg to the Mac: `F0 00 21 7B 01 02 00 00 F7` (`python3 deluge.py screen`) (`docs/firmware-notes.md` r3 section).
- **JSON file API** (type 04): session, dir, open/read files; write exists but needs Alex's yes per file (`tools/upload.py`, refuses overwrite unless asked; drops last byte before F7 so it pads) (`docs/firmware-notes.md:43-46`).
- **Never send**: firmware load (03 01/03 02), any write/delete/rename/move/copy without Alex's yes, HID 02 00 04 mode swap on stage, request floods. List: `../firmware/midi-usb-sysex.md` §8.

## Alex's custom remote-control builds (r-builds, on top of 1.3.0)
Status: built on branch `claude/newclip`; latest bin `~/dev/deluge/builds/deluge-v1.3.0-r9.bin` (r8 + 581a684c, loadSong UI fix); firmware-notes marks r3..r8 "not flashed yet"; `docs/status.md:54` refers to "custom firmware r9". **Confirm what's flashed before use**: a stock 1.3.0 device answers these commands with no reply or an error [inferred].
Adds JSON SysEx commands (`docs/firmware-notes.md:48-125`):
- `getSong` (bpm, root, scale, clips with names/types/channels/play state), `getNotes`, `writeNotes` (max 32 notes/message, one undo step each, refuses out-of-scale pitches on scale clips, reports skipped/failed), `rowSettings`, `newClip` (synth clip from preset with MIDI channel; clears undo), `saveSong` (refuses existing files except the loaded song's own path), `loadSong` (async done message), `press`/`pad`/`knob` (taps only, default-deny allowlist per view, no SHIFT/RECORD/SAVE/LEARN, no gold knobs since r6, no arranger pads, refuses while record armed).
- Gate: Settings > Community Features > **USB Remote Control** (REMO), default Off; USB device port only.
- Remote save/load never write SETTINGS/.
- Do not use press/pad/knob on "hands" builds b242908e and earlier (`CLAUDE.md:65`).
- CLI: `python3 live.py song | notes <clip> | write ...`, `python3 deluge.py load|screen|press|pad|knob`.
For Alex: with an r-build an agent can rewrite the bass line between phrases (`writeNotes`, undoable), launch/mute clips via status pads in row layout, and nudge tempo, all without touching the card; on stock 1.3.0 use MIDI Follow CCs, notes, and learned commands only.
