# MIDI, CV and remote control (including from the Mac)

Plain English: the Deluge talks MIDI on 5-pin DIN in/out and USB (3 virtual ports when plugged into the Mac; USB host for keyboards too), sends 2 CV + 4 gate outputs, and takes clock in. You can map controllers to almost anything (MIDI learn), let one controller follow whatever clip is selected (MIDI Follow), trigger transport/loop commands from footswitches, and read/write files over SysEx (stock 1.3.0). Byte-level reference: `../firmware/midi-usb-sysex.md` (ports, routing order, CC table, clock, SysEx, never-send list).

For Alex: the Mac side (his Python tools: `deluge.py`, `live.py`, `dub.py`, `upload.py`) drives the Deluge mostly with notes and CCs over USB Port 1 (MIDI Follow channel 1), reads the screen and files over SysEx, and his drum triggers reach the Mac through the Deluge's DIN MIDI Thru (`CLAUDE.md:46`).

## Ports and channels
- USB: Port 1 (main), Port 2 (MPE or second device), Port 3 (reserved: companion apps) since c1.0 [cf:140]; port order fixed c1.0.1/c1.1 [cl]. Settings > MIDI > Devices lists them. On 1.3.0 JSON file commands answer on Ports 1 and 2, not 3 (`docs/firmware-notes.md:39`).
- c1.3 per-device settings: **MIDI Thru** per port (overrides the global switch once devices are set up) and **Use Relative CC** [cl c1.3]. Alex's fix: Shift+SELECT > MIDI > Devices > DIN ports > MIDI-Thru > On (`CLAUDE.md:46`).
- MIDI clips: pick channel with SELECT turn; program/bank/sub-bank (shown 0-127 since c1.3); gold knobs send CCs (gold + turn SELECT picks the CC); MIDI arp; MPE collapse (c1.1); CC renaming + device definition files (c1.3) [cl; video: aBeeDwukpTs].
- MIDI presets saved in `MIDI/` (c1.1) [cl].

## MIDI learn [doc: reference/shortcuts.mdx; cf §3.3]
- Clip/instrument note input: hold LEARN + hold the clip (or audition pad), play a note [guide p.244; video: J6wCv4PXKNo].
- Param to an external knob: hold LEARN + turn the hardware knob while the param is selected (gold slot or menu). Unlearn: Shift + LEARN.
- Song params and kit affect-entire params learnable (c1.1).
- Whole kit to one channel (c1.1).
- Clip/section launch: **Song menu > MIDI Learn** (c1.3; in grid view this menu learns launch; in row view launch and instrument). Hold a clip/section and send MIDI; press again to unlearn [cl c1.3].
- Learned params survive preset changes (c1.3 fix) [cl].

## Global MIDI commands (Settings > MIDI > Commands)
Exactly 12 [src: ../definitions_cxx.hpp:584-599]: Playback restart, Play, Record, Tap, Loop, Loop continuous layering, Undo, Redo, Fill, Transpose, Next song (c1.3), Shift (c1.3: note on / CC>0 = down). There is no separate Stop command (Play toggles) [inferred] [cl; ../firmware/midi-usb-sysex.md §4]. Learnable as notes, CCs (c1.0) or program changes (c1.1) [cl]. Quick learn of LOAD NEXT SONG: hold LEARN + LOAD and send [cf §3.3].
For Alex: a footswitch or a spare drum pad on LOOP / LAYERING LOOP / FILL is the hands-free control set while drumming [inferred]. NEXT SONG loads another song: treat as dangerous mid-jam (`../firmware/midi-usb-sysex.md` §8.6).

## MIDI Follow (c1.1, big c1.3 update)
- Settings > MIDI > MIDI-Follow: channels A (synth/MIDI/CV), B (kit), C (params), feedback channel/rate/filter, kit root note, display param [doc: midi_follow_mode.mdx; cf §3.3].
- Incoming notes play the selected/active clip; CCs set its params from a CC map. Map file: `SETTINGS/MIDIFollow.XML` in c1.3 (moved from flash; **delete old MIDIFollow.XML files when upgrading to 1.3** so it regenerates) [cl c1.3]. Alex's backup has the old root file from 1.1.1; check the SETTINGS/ copy on the card (read-only) before trusting CC numbers.
- [device: 2026-11-17] CC 120 (all sound off) and CC 123 (all notes off) do not silence a held note on the Deluge; note-offs do, so guard.py sends note-offs for all notes (device-checks.md r13 item 3).
- Feedback sends current values back as CCs when context changes (Alex's device does this, `docs/firmware-notes.md:40`).
- c1.3 per-track channels (up to 16): track 1 = bottom arranger row / left grid column; CC 89 toggles mute (with SHIFT = instant), CC 90 toggles solo; feedback modes TRACK, TRACK+A/B/C [cl c1.3].
- Kit arp params controllable by golden knobs and MIDI CC [doc: arpeggiator.mdx:59-62, 246-250]. Select Kit Row setting moves knob focus with incoming notes (c1.1) [cf §3.3].
- Grid view: the pulsing clip is the one MIDI Follow controls (c1.3) [cl].
- Videos: Bay Mud MIDI Follow with external gear [video: G424fN_hcsQ], Ron Cavagnaro basics and grid workflow [video: avUcqCHGcUs, WKI__I8qBIU].

## Takeover (Settings > MIDI > Takeover)
Jump (default), Pickup, Scale (c1.0), Relative (c1.1); relative per device c1.3 [cl:411-413, 450].

## MIDI transpose (c1.1)
See sequencing.md: a channel (command TRANSPOSE) or a MIDI clip set to "Transpose" changes the key of all scale clips [cf §3.3].

## Clock and sync
- Clock in/out over DIN and USB (24 PPQN, start/stop/continue/SPP); defaults on; much more stable clock in 1.3.0 on gate/USB/DIN [gh release v1.3.0 notes line 24; ../firmware/midi-usb-sysex.md §5].
- No tempo-by-CC; set tempo by clock or TAP command [../firmware/midi-usb-sysex.md §5, inferred there].
- Tempo magnitude matching and relative-speed settings [doc: manual/device_overview/controls.mdx].
- Nudge: HORIZONTAL + turn TEMPO [doc: reference/shortcuts.mdx].
For Alex: his Mac tempo follower (`tempo.py`) can follow his kick; sending MIDI clock from the Mac to the Deluge makes the backing follow him [inferred; matches CLAUDE.md plan order].

## CV and gate
- 2 CV out (1 V/oct), 4 gate out; gate 3 can carry run and gate 4 clock (`WHICH_GATE_OUTPUT_IS_RUN 2`, `..._CLOCK 3`, 0-indexed [src: processing/engines/cv_engine.h:25-26]); all four gates reset to V-trig [src: storage/flash_storage.cpp:296-298]; configurable in Settings > CV/Gate [video: baNWSA69ock; doc: manual/engines/cv_gate_engine.mdx].
- CV clip: SELECT turn picks CV 1, 2, or **both** (c1.3; CV2 source Off / Y / aftertouch / velocity); arp works on CV; CV clips nameable (c1.3) [cl c1.3].
- Kit rows to gates (audition + CV, lower gold picks gate) for triggering modular drums [doc: reference/shortcuts.mdx].
- Clock in jack.
- Tricks [video: baNWSA69ock, SynthDad]: Deluge as MIDI-to-CV converter (learn a CV track to a USB keyboard); CV2 as a modulation source by sequencing "notes" as voltages; the arpeggiator over 5 octaves as a tempo-synced sample&hold/ramp (random mode = stepped random); arp at very fast rates as an audio-rate sawtooth/triangle; gate outputs as audio-rate square waves (gate length = pulse width). (He calls the arp "LFO" in the video.)
- RSKT Video Manual 14 CV [video: Cf509wo2GWg], 13 MIDI [video: J6wCv4PXKNo].

## MIDI device definition files (c1.3)
Name CCs per MIDI instrument; files in `MIDI_DEVICES/DEFINITION/`; labels show on gold popups and automation [cl c1.3; doc: midi_device_definition_files.mdx].

## Third-party
LUMI Keys scale sync (c1.1) [cf §4.10.1]; Loopy Pro and TouchOSC MIDI Follow templates (c1.1) [cf §3.3]; Norns midigrid layout (c1.0). Mac-only stem upload tool by Michael Forrest [video: GxpPS_kQ960; sources.md:66]. Downrush (wireless card editing with a WiFi SD card) [video: aBeeDwukpTs]. Vuefinder / DEx companion apps [doc: resources/applications/overview.mdx].

## SysEx on stock 1.3.0 (what an agent can use today)
Full protocol: `../firmware/midi-usb-sysex.md` §7 and `fw-v1.3.0/docs/dev/SysExProtocolNotes.md`.
- Universal identity request: reply includes firmware version (c1.2) [cl]. Ping, popup.
- **Screen read** (HID 02): mirror the OLED or 7-seg to the Mac: `F0 00 21 7B 01 02 00 00 F7` (`python3 deluge.py screen`) (`docs/firmware-notes.md` r3 section).
- **JSON file API** (type 04): session, dir, open/read files; write exists but needs Alex's yes per file (`tools/upload.py`, refuses overwrite unless asked; drops last byte before F7 so it pads) (`docs/firmware-notes.md:43-46`).
- **Never send**: firmware load (03 01/03 02), any write/delete/rename/move/copy without Alex's yes, HID 02 00 04 mode swap on stage, request floods. List: `../firmware/midi-usb-sysex.md` §8.

## Alex's custom remote-control builds (r-builds, on top of 1.3.0)
Status: **r15 (`1.3.0-dev-8db70422`) is on the device since 2026-11-17** [device: 2026-11-17] (`docs/firmware-notes.md` r15; device-checks.md). Confirm with `python3 deluge.py state` (`fw`) before use.
Adds JSON SysEx commands (`docs/firmware-notes.md:48-121`):
- `getSong` (bpm, root, scale, clips with names/types/channels/play state/armed), `getNotes`, `writeNotes` (max 32 notes/message, one undo step each, refuses out-of-scale pitches on scale clips, reports skipped/failed), `rowSettings`, `newClip` (synth clip from preset with MIDI channel; clears undo), `saveSong` (refuses existing files except the loaded song's own path), `loadSong` (async done message), `press`/`pad`/`knob` (since r13 every input in every view, holds and combos, gold knobs, knob presses; refused: SETTINGS/ file writes, firmware paths, the reset menu, Dev sysex), and since r15 `getState`, `getLeds`, `getPads` (read the view, LEDs and pad colours). How an agent uses them: agent-playbook.md.
- Gate: Settings > Community Features > **USB Remote Control** (REMO), default Off; USB device port only. (`docs/firmware-notes.md`)
- Remote save/load never write SETTINGS/.
- Do not use press/pad/knob on "hands" builds b242908e and earlier (`CLAUDE.md:65`).
- CLI: `python3 live.py song | notes <clip> | write ...`, `python3 deluge.py load|screen|state|pads|press|pad|hold|release|combo|knob`, `python3 hands.py "<step>; ..."`.
For Alex: with an r-build an agent can rewrite the bass line between phrases (`writeNotes`, undoable), launch/mute clips via status pads, nudge tempo and work any menu, all without touching the card; on stock 1.3.0 use MIDI Follow CCs, notes, and learned commands only.

## CV details from RSKT Video Manual 14 (second pass) [video: Cf509wo2GWg]
- Volts per octave per output: Shift + SELECT > CV > CV output 1/2 (1 V/oct default, Hz/V option [src: gui/menu_item/cv/volts.h:45]); also per-output transpose [src: gui/menu_item/cv/transpose.h]. Gate outputs: Shift + SELECT > Gate: mode and minimum off-time per gate [src: gui/menu_item/gate/mode.h, off_time.h].
- Every CV output is taken once; a new CV clip says "no unused channels". Gate-only parts: a kit row set to CV (audition + CV) picks gate channel 3, 4...
- Sample-and-hold style CV: a CV clip with the arp in random mode.

## MIDI with external gear, from RSKT Video Manual 13 (second pass) [video: J6wCv4PXKNo, official firmware era]
- **USB host** (class-compliant keyboard into the Deluge's USB type-B port) needs the Deluge on its DC power adapter, with the USB device plugged in before the Deluge powers up [doc: manual/device_overview/ports.mdx:110-112]. Which adapter or cable works [device-check].
- Learn a keyboard to a sound: in clip view hold LEARN + hold an audition pad, press a key (pads flash white). From song view: hold LEARN + press the clip row, press a key. Same gesture again unlearns. One channel per sound: put each synth/kit on its own controller channel, then switching the controller's channel switches which Deluge part you play.
- Learn a knob: select the param (Shift + its pad), hold LEARN, turn the controller knob (LEARN shows). Unlearn: select the param, hold Shift + LEARN, turn the knob (UNL shows). Mappings are per sound and per channel.
- Kit rows to drum pads: hold LEARN + hold the row's audition pad, hit the controller pad. Launch/mute pads and section pads learn the same way (hold LEARN + hold the pad, send a note).
- With a keyboard, velocity (and aftertouch/MPE X/Y if the controller sends them) become mod sources: e.g. Shift + LFO2 RATE, Shift + VELOCITY pad, set depth (negative inverts).
- Learn transport for a full controller-only workflow: Settings > MIDI > Commands > PLAY / RECORD / ..., select, hold LEARN, press the controller pad.
- **External synth through the Deluge**: MIDI clip on the synth's channel + an audio clip with monitoring on (official era; 1.3.0: Looper/Sampler mode, see kits-and-samples.md) fed by the synth's audio into line in; the audio clip's FX (sidechain, reverb, decimation) apply live, and you can record takes into it. MIDI clip gold knobs send CCs: hold the gold knob, turn SELECT to pick the CC number; record or step-lock them like any automation. MIDI clips have no mod matrix.
- **External FX on one part**: the Deluge has one stereo out, so pan the part to process hard left and everything else hard right, and send only the left side through the pedal [video].
- **Clock to external sequencers**: the Deluge sends MIDI clock on DIN and USB; use the receiver's start/reset so its sequence restarts with the Deluge; the external sequencer can still be parameter-locked by silent notes in a Deluge MIDI clip carrying CC automation.
- iPad/DAW over USB: the Deluge appears as a class-compliant MIDI device [src: io/midi/r_usb_pmidi_descriptor.c:119-127, audio class, MIDI subclass] (name "Deluge"); map its gold-knob CCs in the DAW's MIDI-learn mode.
- In scale mode a MIDI drum clip may hide the note a DAW drum rack needs (e.g. closed hat): turn scale mode off for that clip (the official "hold audition, press-turn SELECT" semitone nudge may open the row editor on 1.3.0 [src: gui/views/instrument_clip_view.cpp:3873-3875]).
For Alex: the "one channel per part" learn trick is how a second controller (or an agent over USB) could play a chosen Deluge part without touching the selected clip; MIDI Follow per-track channels (c1.3) do the same for CCs [inferred].

## MIDI Follow in practice (second pass) [video: G424fN_hcsQ, Bay Mud, c1.2]
- Set channel A by learning: Settings > MIDI > MIDI-Follow > Channel > A, press LEARN and play a note on the controller (it picks the controller's channel).
- The **active clip** is the last one you entered or tapped in song view; tapping a clip row in song view makes it active without entering it.
- Kits: notes start at the **kit root note** (default 36 on 1.3.0 [src: io/midi/midi_follow.cpp:136]; the c1.2 video shows 48 = C3) and go up one row per semitone (lowest row first). Velocity-sensitive controller pads play kit rows with velocity.
- Default CC map follows common conventions (e.g. **CC 74 = LPF cutoff**), so many controllers work out of the box; otherwise remap the controller or edit `SETTINGS/MIDIFollow.XML` (Alex: read-only unless he says yes). With AFFECT ENTIRE on in a kit, Follow CCs hit the whole kit's global params; with it off they hit the selected row's sound [src: io/midi/midi_follow.cpp:580-615].
- **Follow and learn coexist**: a param learned the classic way (e.g. Song menu > FX > Reverb amount, hold LEARN, turn a knob) stays on that knob whatever clip Follow is on.
- **Learning two sounds to the same channel stacks them** (both play): useful for layering, a trap when you meant to swap; unlearn in song view (hold LEARN, learned rows blink, press one) [video: G424fN_hcsQ].
- Takeover **Scale** avoids jumps when Follow moves a knob between tracks with different values (he prefers it over Jump/Pickup).
- MIDI Follow plus per-device MIDI Thru (c1.3) [cl:414-416] lets a controller play an external synth through the Deluge's MIDI clip on that synth's channel.
For Alex: an agent sending Follow CCs should assume Jump unless the takeover setting says otherwise; with Scale, a sudden CC from the Mac moves proportionally, not absolutely [inferred from video; check his Takeover setting before relying on exact values].

## From the official Guidebook 4.1, MIDI chapter (second pass) [guide pages are printed numbers; PDF = +6]
- **Clock follower** (Settings > MIDI > Clock > IN on): tempo comes from the leader and can't be changed on the Deluge while playing; external start/stop drive transport, Deluge transport still works when the leader is idle [guide p.242]. **Leader**: Clock > OUTPUT on; following takes precedence over sending [guide p.242].
- **Nudge sync**: HORIZONTAL + turn TEMPO = one MIDI clock (1/96 note) per click, display NUDGE; as follower it shifts the Deluge, as leader it shifts the clock it sends [guide p.243]. For Alex: the fix when the Deluge drifts a hair against the Mac or a looper.
- **Tempo magnitude matching** (Clock menu): auto-corrects an incoming clock near double/half the song tempo; manual double/half: hold LEARN + turn TEMPO [guide p.250].
- **Sync scaling** (official meaning of the SYNC-SCALING button): squeezes the chosen clip's length into 1 (or 2/4/8) bars of incoming clock, e.g. a 7/8 clip against a 4/4 leader or a loop pedal that assumes 4/4. Button off = unlit, flashing blue = on for this clip, solid blue = on for another clip [guide p.251-252]. On 1.3.0 the community setting SCAL can make this button FILL instead; then the original is Shift + SYNC-SCALING [cf §5].
  - In practice (Easy Tiger, KECtG_niIA8): needs incoming MIDI clock; with a 3-step clip engaged, its 3 beats take as long as the master's 4 (7 steps = 7 over 4). A **blinking** SYNC-SCALING LED marks the clip that sets the factor; steady = on but set by another clip. Toggling it mid-play speeds/slows the Deluge instantly and the playhead snaps. Turning it off and on again makes the clip you are in the new factor clip. The delay follows the scaled clock (a straight delay becomes triplet-feel against the master) [video: KECtG_niIA8]. On 1.3 the button may be set to FILL instead (Community features > Sync scaling action) [src: model/settings/runtime_feature_settings.h:40].
- **Differentiate inputs** (Settings > MIDI): tells devices apart even on the same channel; advised on for MPE [guide p.238].
- MPE: hold a note + turn HORIZONTAL moves it with its expression data; hold a note on the Deluge while pressing the same note harder on the MPE controller to rewrite its recorded expression [guide p.262].
- **USB host needs DC power** (not battery), and **a reboot is required before connecting a computer again** after using host mode [guide p.290]. For Alex: if anyone plugs a USB keyboard into the Deluge at a gig, the Mac link (SysEx/remote, MIDI Follow) won't come back until a power cycle [inferred from guide].
- Reverb sidechain: see fx-and-mixing.md.
- **Incoming controller moves are recorded as automation** whenever RECORD is on and the clip is playing (learned params; velocity too). A param with automation shows a dot after its name when assigning a knob. Erase recorded CC automation: record again while holding Shift and moving the controller [guide p.246]. For Alex: if the Deluge is recording (record-to-arranger or a live take) while an agent sends MIDI Follow CCs, those moves likely land in the clip as automation [inferred: Follow CCs take the same param path; verify before relying on it either way]. [device: 2026-11-17]: confirmed, MIDI Follow CCs record as automation when record is on, the clip is armed and active, and no count-in is running; on an unarmed clip the CC only sets the value (device-checks.md r13 item 5).
- MIDI clip channel from song view: hold the clip row + turn SELECT (1-16; MIDI button flashes) [guide p.257].

## Third pass: details from transcripts
- MIDI Follow menu (c1.1): up to three controller channels (A/B/C), a feedback channel (set NONE if the controller can't take CCs back) and "display parameters" (shows the param name on screen when a CC arrives) [video: avUcqCHGcUs].
- c1.1 added MIDI learn of song and kit AFFECT ENTIRE params [video: k_PtJMUhgh0].
- Clock in from Ableton: Settings > T-CLOCK (trigger clock) input stays AUTO (PPQN is for analog clocks); MIDI > clock in ON [video: 50mt-7LorhQ].
- CV: S-trig pulls up to 5 V or 12 V set by a small switch on the top surface near the rear [guide p.268] (10k pull-up); V-trig = positive voltage while on. Gates 3/4 can carry trigger clock and run out with a PPQN setting. Volts/oct per output goes up to 2 V/oct or Hz/V [video: Cf509wo2GWg; guide CV chapter].

## Pass 4: per-track MIDI Follow, device definitions, threshold recording from the v1.3.0 source
**MIDI Follow menu** (Settings > MIDI > MIDI Follow): CHANNEL submenu = Follow Channel A, B, C plus **Track 1-16**; KIT ROOT NOTE; FEEDBACK (channel, automation, filter); DISPLAY PARAM [src: gui/ui/menus.cpp:1066-1145].
- Track channels forward CCs, notes, pitch bend and aftertouch to that track's **active clip**, whatever Alex has selected [PR #4526; src: io/midi/midi_follow.cpp:977-1007].
- **CC 89 = toggle that track's clip (launch/mute), CC 90 = solo**, on a track channel only, any value above 0; Shift held on the Deluge makes it immediate [src: io/midi/midi_follow.cpp:74-75, 989-999]. It is a toggle, not "set muted": send once per change and track state yourself.
- **Track numbering**: Track 1 = bottom track in arranger, leftmost in grid [doc: midi_follow_mode.mdx:140]. The code counts **only outputs that have an active clip**, from the end of the song's output list [src: io/midi/midi_follow.cpp:475-503]. A track with no active clip is skipped, so the numbers of the tracks above it shift down [inferred from that loop]. Re-check numbering after adding or deleting tracks.
- Feedback can go to TRACK, or TRACK + A/B/C (both) [doc: midi_follow_mode.mdx:78-82; fixed in PR #4758]. Since PR #4708 Follow no longer sends irrelevant MIDI to audio tracks.
- All MIDI Follow settings live in `MIDIFollow.XML` (PR #4526 to-do list).

**MIDI device definitions** (PR #2823, seangoodvibes): rename CCs in a MIDI clip (automation view, select the CC, Shift + NAME pad); saved with the song, a MIDI preset (SAVE + MIDI) or a definition file in `MIDI_DEVICES/DEFINITION/` [src: gui/ui/load/load_midi_device_definition_ui.cpp:36]. Load labels: LOAD + gold knob, or MIDI clip menu > Device Definition > File Linked; Hide Unlabeled CC hides the rest [doc: midi_device_definition_files.mdx:69-83; src: l10n/english.json:629-631]. The v1.3.0 repo ships **202 ready-made definitions** under `contrib/sd_card/MIDI_DEVICES/DEFINITION/` (30 Roland, 19 Korg, 16 Elektron, 10 Moog...) converted from the MIDI Guide templates [`git ls-tree v1.3.0`; PR #4437, #4355; video: AsiUoHD9Lzk]. They are not on Alex's card unless copied (his 2026-11-09 card backup, `~/dev/deluge/card-backups/2026-11-09`, has no MIDI_DEVICES folder). Copying them is a card write: Alex's yes first.

**Threshold recording** (PR #2808, in v1.3.0): audio recording from line in / mic waits until the input crosses a level; only for audio recorded to kit rows and the first "tempoless" audio clip [cl:233; cf:490]. Settings > Recording > Threshold Recording > Mode: OFF (default), LOW, MEDIUM, HIGH; per song in the Song menu; RECORD + turn SELECT shows and changes it temporarily [src: gui/ui/menus.cpp:1015-1041, 1816-1837; ../definitions_cxx.hpp:1061-1067]. Start thresholds 11.5 / 14.5 / 17.5 (LOW quiet sources, MEDIUM most sources incl. the built-in mic with gain off [cl:228], HIGH noisy or gained mics) [src: model/sample/sample_recorder.cpp:321-336]. Fixes in 1.3.0 for misaligned clips and tempoless recording (PR #4665, #4678). The better OLED UI (PR #5229, 2026-11-05) is **not** in v1.3.0.
For Alex: threshold recording on MEDIUM lets the first tempoless audio clip (or a kit-row recording) start on his first hit instead of a count-in [inferred; cl:233].


## Third-party apps that write to the card (agents: never use them on Alex's Deluge)
The 1.3 USB SysEx file access lets community apps mirror the screen and also **edit presets on the Mac and send them to the Deluge** (a web preset editor shown in video AsiUoHD9Lzk, 2026). Sending a preset is a card write over SysEx. Screen mirroring is read-only and fine; anything that uploads, saves or overwrites needs Alex's yes for that exact action, like `tools/upload.py` [video: AsiUoHD9Lzk; rule from ../../CLAUDE.md].
## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- MIDI and CV tracks use none of the Deluge's synth voices (sequencing external gear costs no polyphony). [video: MZtHX1dEgwg, official launch era, "doesn't spend any of your voice tracks"]
- MIDI clip CC automation step resolution: drawn CC values step at the current zoom, so zoom in (e.g. 16ths) before drawing to make steps finer. [video: KR3xTCeQj0Y, c1.0] (brain already notes c1.0 stepping; c1.3 interpolates)
- MIDI Follow settings menu saves and exits on any pad press. [video: avUcqCHGcUs, "I'm going to press any pad it's going to save the settings", c1.1]
- MIDI device catalog workflow (c1.3): LOAD + gold knob > pick maker (Elektron, Arturia, Moog...) > device; then press a gold knob and turn SELECT through the labelled CCs (labelled = CCs the device really has). SAVE + MIDI stores channel + knob map as a MIDI preset; LOAD + MIDI recalls it. [video: AsiUoHD9Lzk; brain has the pieces, this is the end-to-end order]
- Michael Forrest's "Deluge Stems Uploader" (Mac [sources.md:66], paid): file names must follow his `<song><section> <bars>` convention, the SD card volume must be named DELUGE, it lays stems out as sections with colours, and it does not set the song tempo (edit and save on the Deluge) [video: GxpPS_kQ960 "your sd card has to be called deluge"]
- MIDI clip automation view (c1.1) loads the param-to-CC map from MIDI Follow; reach those params with Shift + the shortcut pad in the first grid column (second pad from top) [video: k_PtJMUhgh0] "load the parameter to CC mappings from the midi follow mode".
- MIDI clip channel: turn SELECT left past channel 1 to reach the transpose ("internal transpose") channel [video: VKbAr3fZe5I, hRVOVK1HCqc] "just turn to the left we can see internal transpose" (c1.2).
- An arpeggiated MIDI clip routed into a synth whose own arp is on: the synth arpeggiates the incoming arp notes (arp of an arp) [video: VuAESUsW8bw] "sending midi into here and that is being translated through the arpeggiator" (c1.1).
- Each CV track drives its own gate: a CV track on CV1 fires gate 1, one on CV2 fires gate 2 (so two gate square-wave voices = two CV tracks). [video: baNWSA69ock] "duplicate this track set it to cv2 ... gate 1 ... k2 is on the right" (official era).
- MIDI learn of external knobs to kit params is per row: one hardware knob can be learned to the same param on several rows one by one so it moves all of them; set it up once and save the kit preset so the mappings come back. [video: gonDORY_rS0] "shift frequency learn turn it next sample frequency learn" (official era; on 1.3 kit AFFECT ENTIRE params are also learnable, c1.1).
- Some params refuse MIDI learn and show CAN'T (saturation). [video: gonDORY_rS0] "shift saturation hold down learn it'll say can't" (official era, not checked on 1.3).

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- MIDI implementation chart (official 4.1): transmits note on, channel aftertouch, pitch bend, CCs, bank select CC0/CC32, program change, SPP, clock/start/continue/stop (only when clock out is on); recognises note on, poly and channel aftertouch, pitch bend, learned CCs, All Notes Off, SPP, clock/start/continue/stop; does not recognise bank select or program change, SysEx, MTC, song select, active sensing [guide p.241]. 1.3.0 differs: SysEx is recognised (screen/file API, identity) [cl c1.2; brain]; program change is recognised for learned things/global commands [src: playback/playback_handler.cpp:3002-3013]; note-off is sent as a real note-off with velocity 1-127 [src: io/midi/midi_engine.cpp:422-438].
- MIDI clip gold-knob CCs: each of the 8 affect pairs gives 2 slots, 16 CCs per MIDI clip; hold the gold knob + turn SELECT; choices CC 0-119 plus pitch bend and aftertouch; NONE = unassigned [guide p.255]. 1.3.0 same range: real CCs 0-119, then fake 120 = pitch bend, 121 = aftertouch, 122 = Y axis/mod wheel, 123 = none [src: ../definitions_cxx.hpp:760-767]; with Hide Unlabeled CC on, the list skips unnamed CCs [src: model/instrument/midi_instrument.cpp:735-748].
- MIDI clip CC automation: RECORD + PLAY, turn the gold knob; the CC popup then says (AUTOMATED); Shift + press that gold knob deletes it [guide p.256].
- Two MIDI clips on the same channel get a suffix ("2A", "2B") so they count as separate instruments that can play at once [guide p.254]. 1.3.0 same: saved as channelSuffix / sub-slot, letter 'A' + n [src: model/instrument/instrument.cpp:67, 107].
- MIDI clip menu (official): PGM / BANK (CC0) / SUB-BANK (CC32) None,1-128; play direction; arpeggiator mode, sync (4 bar ... 64th), octaves 1-8, gate, rate [guide p.253]. 1.3.0 shows program/bank as 0-127 (brain already).
- Global command learn flow: Settings > MIDI > Commands > pick a command, press SELECT (LEARN blinks; display NONE if unassigned), hold LEARN + press the footswitch; display shows SET. Turning SELECT on the item clears it [guide p.248]. 1.3.0 same (NONE/SET, turning SELECT clears) [src: gui/menu_item/midi/command.cpp:94-112]; OLED also shows the learned device, channel/zone and note; FILL cannot be learned to a program change ("can't learn PC") [src: command.cpp:36-60, 131-138].
- Learning an external keyboard to a clip: audition pads blink/turn pink when mapped; repeat the gesture to unmap [guide p.244]. Unmap a learned knob: select the param (flashing pad), hold Shift + LEARN [guide p.245].
- Assigning a new MIDI param to a knob does not carry its existing automation over; copy/paste it by hand [guide p.246]. Recorded pitch bend and channel pressure stay with a MIDI/synth/CV clip across preset and clip-type changes; note-off velocity from a controller is recorded too [guide p.246].
- Trigger clock (Settings > Trigger clock): input PPQN (default 24) and AUTO start on/off; output PPQN (default 24) [guide p.240].
- USB host messages: "USB HUB ATTACHED", "USB DEVICE DETACHED"; no message and not working usually means power [guide p.236]. The device must be connected at boot in host mode, then can be replugged [guide p.236].
- MPE input: X = pitch bend (hard-wired; set bend range 0 to cancel it), Y and aftertouch are patchable mod sources. Kits: learn the controller note to a row; all three dimensions and bend range per row; kits cannot output MPE, but recorded aftertouch goes out as poly aftertouch for that row's note [guide p.259].
- MPE manual setup: Settings > MIDI > Devices > (DIN ports | Computer | named USB device) > MPE > IN or OUT > Lower zone (master ch 1) / Upper zone (master ch 16) > member channels OFF, 1-15; per-device default velocity also there; stored in MIDIDevices.XML [guide p.260-261]. 1.3.0: file is SETTINGS/MIDIDevices.XML [cl c1.3; brain file-formats.md:16].
- MPE out: the Deluge sends MCM (MPE configuration messages) when the output zone changes or at power-up; clips with recorded MPE replay it to an MPE synth [guide p.263]. 1.3.0 same [src: io/midi/midi_device_manager.cpp:78-84, midi_device.cpp:168].
- CV outputs swing 0 V to 10 V; each output settable 0.01-2.00 V/oct in 0.01 V steps or Hz/V; standards: 1 V/oct Moog/Roland/ARP/Doepfer, 1.2 V/oct Buchla/EML, 0.32 V/oct EMS, Hz/V Yamaha/Korg [guide p.267]. 1.3.0: default 1.00 V/oct and transpose 0 on both outputs after reset [src: storage/flash_storage.cpp:290-294].
- CV jack wiring: signal on tip, sleeve grounded, ring to ground through 10k [guide p.269].
- Trigger clock input accepts 3.3-12 V, counts rising edges, any PPQN; DIN SYNC pin 3 can be wired to the tip [guide p.268]. 1.3.0: input and output PPQN default 24, input auto-start on [src: storage/flash_storage.cpp:300-304].
- Gate 3 can be set to "run" (high while playing) and gate 4 to trigger clock out; once set they output no notes [guide p.268, 271]. 1.3.0 same: gate index 2 = run, 3 = clock, offered as a third mode option only on those gates [src: processing/engines/cv_engine.h:25-26; gui/menu_item/gate/mode.h:52-66].
- DIN SYNC and many clock inputs want 5 V max: set the gate voltage switch to 5 V before sending trigger clock [guide p.268].
- Gate minimum off-time 0.1-10 ms [guide p.271]. 1.3.0 same, default 1.0 ms [src: gui/menu_item/gate/off_time.h:24-26; processing/engines/cv_engine.cpp:43].
- Gates 1-2 follow CV 1-2 automatically (a CV clip on channel N gates on gate N) [guide p.270-271].
- Song view: hold a CV clip's pad + turn SELECT to switch it between CV 1 and 2; CV button flashes while held [guide p.272].
- Kit CV row: hold the row's audition pad to see its gate channel; turn LOWER gold while holding to pick gate 1-4; save the kit (SAVE + KIT) to keep it [guide p.272].
- Arpeggiator is the only sound-editor function on CV clips [guide p.269].
- MIDI Commands in the official list include RESTART (restart playback if playing) and LAYERING LOOP (loop with overdub layers) [guide p.276]; already in brain list as "Playback restart" / "Loop continuous layering".
- Learned external controller commands use MIDI notes, not CCs (official 4.1; community firmware also learns CCs since c1.0 and program changes since c1.1 [cl:1009, 894]); a learned clip need not be on screen to receive notes; holding LEARN alone flashes everything already learned [guide p.314].
- Changing a MIDI clip's gold-knob CC hides CCs that already have automation (shown with "."), so you cannot overwrite them by mistake [guide p.313].
