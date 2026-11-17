# Deluge community firmware c1.3.0: MIDI, USB and SysEx reference

Source: `fw-v1.3.0` (tag v1.3.0). Every citation is relative to `src/deluge/` unless it starts with `src/` or `website/`.
Short names: `ME` = `io/midi/midi_engine.cpp`, `MF` = `io/midi/midi_follow.cpp`, `MDM` = `io/midi/midi_device_manager.cpp`, `MD` = `io/midi/midi_device.cpp`, `SM` = `storage/smsysex.cpp`, `HS` = `hid/hid_sysex.cpp`, `SX` = `io/midi/sysex.cpp`, `PH` = `playback/playback_handler.cpp`, `DEF` = `src/definitions_cxx.hpp`.
Anything marked **inferred** is not read directly in code.

---

## 1. USB ports, channels, MPE

### The three USB MIDI ports (Deluge as a USB device, plugged into the Mac)
The USB descriptor declares 3 virtual cables (`NCABLES 3`, `io/midi/r_usb_pmidi_descriptor.c:52`). In peripheral mode all three map onto one connected device (`MDM:303-306`).

| macOS port | Object | Defaults | Notes |
|---|---|---|---|
| Port 1 | `upstreamUSBMIDICable1{0, false, true}` (`MDM:66`) | no MPE, **receives clock** | `MIDICableUSBUpstream(portNum, mpe, clock_in)` (`io/midi/cable_types/usb_device_cable.h:24-32`) |
| Port 2 | `upstreamUSBMIDICable2{1, true, false}` (`MDM:67`) | **MPE on**, does not receive clock | MPE default: lower zone last member = 7, upper zone last member = 8, for both input and output (`usb_device_cable.h:25-30`) |
| Port 3 | `upstreamUSBMIDICable3{2, false, false}` (`MDM:68`) | no MPE, no clock in | Display name is "port 3 sysex" (`usb_device_cable.cpp:39-40`). The Deluge **never sends channel/clock data out on Port 3** (`ME:596-598`, `MDM:80`). |

- Every cable defaults `sendClock = true` (`MD:35`). On USB, system messages (clock/start/stop/SPP) go out only if `sendClock` is set (`io/midi/cable_types/usb_common.cpp:143-146`). So Deluge clock goes out on Port 1 and Port 2 by default.
- SysEx is accepted on **any** port; the reply goes back on the cable it came in on (`ME:801-875`, every handler calls `cable.sendSysex`). Port 3 exists so a SysEx tool can talk to the Deluge without receiving channel traffic.
- Port 2 MPE trap: with lower last-member 7 and upper last-member 8, `channelToZone()` maps channels 1-7 (0-indexed) to the lower zone and 8-15 to the upper zone (`MD:281-289`). Master channels are 0 (lower) and 15 (upper) (`MD:291-299`). In practice nearly every channel on Port 2 is treated as MPE. **Use Port 1 for plain one-channel-per-track control.**
- Input of channel messages from USB: each 4-byte USB-MIDI packet; cable number is the high nibble of byte 0 (`ME:925-926`). Cable numbers above the device's port count fall back to cable 0 (`ME:944-947`).
- MIDI thru: if a cable has `midi_thru` set, incoming messages are re-sent; messages that arrived over USB are **not** echoed back to USB, only DIN input is forwarded to USB (`ME:1116-1127`).

### Channel numbering
- Internally channels are 0-15; `MIDI_CHANNEL_MPE_LOWER_ZONE = 16`, `MIDI_CHANNEL_MPE_UPPER_ZONE = 17`, `NUM_CHANNELS = 18`, `MIDI_CHANNEL_NONE = 255` (`DEF:963-966`).
- CC-learned commands store channel as `channel + IS_A_CC` (`IS_A_CC = 18`), program changes as `channel + IS_A_PC` (`DEF:972-973`, `PH:3253`, `PH:3011`). `MIDI_CHANNEL_TRANSPOSE = IS_A_DEST + 1` (`DEF:975`).

### MPE
- Zones are configured from the host with an MCM: RPN 0/6 (MSB 0, LSB 6) data-entry on channel 1 (lower) or 16 (upper). Handled in `MIDICable::dataEntryMessageReceived` (`MD:54-135`): lower zone set when channel 0 (`MD:94-96`), upper when channel 15 (`MD:124-126`); bend ranges reset to 2 (zone) / 48 (finger) (`MD:101-105`, defaults `MD:41-45`).
- RPN state is tracked per input channel via CC 101/100 then CC 6; any other CC resets RPN to 127/127 (`ME:1061-1081`).
- Deluge sends its own MCMs with `sendAllMCMs()`: RPN on ch 0 and ch 15 (`MD:168-178`); RPN send = CC 0x64, 0x65, 0x06, then 0x64/0x65 = 0x7F (`MD:154-166`).
- CCs on an MPE **member** channel are treated as per-note Y (`defaultInputMPEValues[1] = (value-64)<<9`) and skip learning/commands (`PH:3231-3235`).

---

## 2. Incoming message routing (what a CC or note from the Mac hits, in order)

Entry point: `MidiEngine::midiMessageReceived` (`ME:996`).
1. Real-time (status 0xF): handled only if `cable.receiveClock` (`ME:1005`). 0xF2 SPP, 0xFA start, 0xFB continue, 0xFC stop, 0xF8 clock (`ME:1006-1027`).
2. Everything else is ignored unless a song is loaded (`ME:1031`). Note-on velocity 0 becomes note-off (`ME:1035-1041`). CC >= 120 is channel mode; only CC 123 value 0 (all notes off) is acted on (`ME:1086-1097`).

**Notes** (`PH:3067` `noteMessageReceived`):
MIDI learn mode (if active) -> learned things (global commands, section launch, clip mute) -> MIDI Follow -> every Output's own learned input (`PH:3067-3110`).

**CCs** (`PH:3229` `midiCCReceived`):
MPE member channel shortcut -> sound editor menu (if open, it may consume the CC) -> MIDI learn mode -> learned commands with `value > 0` as "on" (`PH:3240-3253`) -> MIDI Follow -> song-level learned params -> each Output with an active clip: learned params, then `offerReceivedCC` (`PH:3256-3292`).

**Program change**: in learn mode -> learn; otherwise treated as a learned "note" on `channel + IS_A_PC` (`PH:3002-3013`).

---

## 3. MIDI Follow

### How it routes
- Channel slots: A, B, C, then Track1..Track16 (`MF:76-95`). All start unset (`ME:224-226`); each is a `LearnedMIDI` with a cable + channel/zone.
- Match test: `LearnedMIDI::checkMatch` requires same cable **and** same channel/zone; returns CHANNEL, MPE_MASTER or MPE_MEMBER (`io/midi/learned_midi.cpp:27-44`). A/B/C are tried in order, first match wins (`MF:1598-1607`).
- **Notes on A/B/C** go to the **active clip of the current clip's output** (`MF:780-783`, `getActiveClip` `MF:460-472`). Note-offs are routed to whatever clip got the note-on (`clipForLastNoteReceived`, `MF:784-788`, `MF:862-870`). Notes to a muted output are dropped; note-offs always pass (`MF:833`). Audio clips are skipped (`MF:837-840`).
- **Kits**: drum row index = `note - midiFollowKitRootNote` (`MF:847-849`); root note default **36** (`ME:227`).
- **CCs on A/B/C** (`MF:906-974`): the target clip is `getSelectedOrActiveClip()` — the clip you are in, or the clip pad/audition pad you are holding in Song/Arranger/Performance/Automation view (`MF:396-454`); otherwise the active clip of the current output. The CC is looked up in the CC->param table (below) and applied with takeover rules (`MF:1055-1143`, `MidiTakeover::calculateKnobPos`). Then the same CC is also offered to the instrument (for MIDI/CV clips, mod wheel etc.) (`MF:956-972`). Only CHANNEL or MPE_MASTER matches can set params (`MF:929-930`). MIDI and CV clips never get param control (`MF:929`).
- Kits: CCs set kit-wide (global) params only when "affect entire" is on (`MF:692-713`, **inferred** that this gates global vs sound param choice inside `getModelStackWithParamForKitClip` `MF:581`).
- **Track1-16 channels**: each additionally routes notes/CCs to one specific track's active clip, skipping the track already handled by A/B/C (`MF:745-764`, `MF:887-902`). Track index counts only outputs that have an active clip, and index 0 is the **last** such output in `currentSong->firstOutput` order (`MF:489-504`; **inferred**: that is the bottom/first-created track — verify on the device).
- On Track channels only: **CC 89 (value > 0) toggles the clip's mute/launch; CC 90 (value > 0) solos it** (`MF:73-74`, `MF:989-1000`).
- Feedback filter: if feedback is on and `filter` is enabled, an incoming CC is ignored for 1 s after the Deluge sent feedback on that CC number (`MF:935-940`).
- With "display param" on, a popup shows param name/value (`MF:1137-1141`).
- **Recording**: MIDI Follow CCs are recorded as automation when record is on, the clip is armed (`isArmedForRecording`), the clip is active and no count-in is running (`modulation/automation/auto_param.cpp:109-117`, `model/instrument/melodic_instrument.cpp:137, 178`); on an unarmed clip the CC only sets the value. Checked on the device 2026-11-17 (`../deluge-brain/device-checks.md` r13 item 5).

### Takeover (applies to MIDI Follow and learned knobs)
`MidiTakeover::calculateKnobPos` (`io/midi/midi_takeover.cpp:39-...`). CC value maps to knob pos `cc - 64`, except **127 maps to +64** (`midi_takeover.cpp:56-59`). Modes: RELATIVE (also forced if the cable has `is_relative`; value >= 64 is negative: offset = value - 128) (`:70-80`), JUMP, PICKUP, SCALE (`:82-...`). JUMP is also forced while recording or step-editing (`:82`). Default mode = JUMP (`ME:233`).

### Default CC -> parameter table (`MidiFollow::initDefaultMappings`, `MF:163-388`)
"Sound" = synth/kit-row/MIDI-follow sound context (`ccToSoundParam`). "Global" = song, audio clip, or kit with affect-entire (`ccToGlobalParam`). Enum names as in code.

| CC | Sound param | Global param |
|---|---|---|
| 3 | LOCAL_PITCH_ADJUST (`MF:169`) | UNPATCHED_PITCH_ADJUST (`MF:336`) |
| 5 | UNPATCHED_PORTAMENTO (`MF:171`) | — |
| 7 | GLOBAL_VOLUME_POST_FX (`MF:173`) | UNPATCHED_VOLUME (`MF:338`) |
| 10 | LOCAL_PAN (`MF:175`) | UNPATCHED_PAN (`MF:340`) |
| 12 | LOCAL_OSC_A_PITCH_ADJUST | — |
| 13 | LOCAL_OSC_B_PITCH_ADJUST | — |
| 14 | LOCAL_MODULATOR_0_PITCH_ADJUST | — |
| 15 | LOCAL_MODULATOR_1_PITCH_ADJUST | — |
| 16 | GLOBAL_MOD_FX_RATE | UNPATCHED_MOD_FX_RATE |
| 17 | UNPATCHED_MOD_FX_FEEDBACK | UNPATCHED_MOD_FX_FEEDBACK |
| 18 | UNPATCHED_MOD_FX_OFFSET | UNPATCHED_MOD_FX_OFFSET |
| 19 | LOCAL_FOLD (wavefolder) | — |
| 20 | UNPATCHED_STUTTER_RATE | UNPATCHED_STUTTER_RATE |
| 21 | LOCAL_OSC_A_VOLUME | — |
| 23 | LOCAL_OSC_A_PHASE_WIDTH | — |
| 24 | LOCAL_CARRIER_0_FEEDBACK | — |
| 25 | LOCAL_OSC_A_WAVE_INDEX | — |
| 26 | LOCAL_OSC_B_VOLUME | — |
| 27 | UNPATCHED_COMPRESSOR_THRESHOLD | — |
| 28 | LOCAL_OSC_B_PHASE_WIDTH | — |
| 29 | LOCAL_CARRIER_1_FEEDBACK | — |
| 30 | LOCAL_OSC_B_WAVE_INDEX | — |
| 36 | UNPATCHED_REVERSE_PROBABILITY | — |
| 37 | UNPATCHED_SPREAD_VELOCITY | — |
| 39 | UNPATCHED_ARP_SPREAD_OCTAVE | — |
| 40 | UNPATCHED_ARP_SPREAD_GATE | — |
| 41 | LOCAL_NOISE_VOLUME | — |
| 42 | UNPATCHED_ARP_RHYTHM | — |
| 43 | UNPATCHED_ARP_SEQUENCE_LENGTH | — |
| 44 | UNPATCHED_ARP_CHORD_POLYPHONY | — |
| 45 | UNPATCHED_ARP_RATCHET_AMOUNT | — |
| 46 | UNPATCHED_NOTE_PROBABILITY | — |
| 47 | UNPATCHED_ARP_BASS_PROBABILITY | — |
| 48 | UNPATCHED_ARP_CHORD_PROBABILITY | — |
| 49 | UNPATCHED_ARP_RATCHET_PROBABILITY | — |
| 50 | UNPATCHED_ARP_GATE | — |
| 51 | GLOBAL_ARP_RATE | UNPATCHED_ARP_RATE |
| 52 | GLOBAL_DELAY_FEEDBACK | UNPATCHED_DELAY_AMOUNT |
| 53 | GLOBAL_DELAY_RATE | UNPATCHED_DELAY_RATE |
| 54 | LOCAL_MODULATOR_0_VOLUME | — |
| 55 | LOCAL_MODULATOR_0_FEEDBACK | — |
| 56 | LOCAL_MODULATOR_1_VOLUME | — |
| 57 | LOCAL_MODULATOR_1_FEEDBACK | — |
| 58 | GLOBAL_LFO_FREQ_1 | — |
| 59 | LOCAL_LFO_LOCAL_FREQ_1 | — |
| 60 | UNPATCHED_SIDECHAIN_SHAPE | UNPATCHED_SIDECHAIN_SHAPE |
| 61 | — (commented out, `MF:265-267`) | UNPATCHED_SIDECHAIN_VOLUME |
| 62 | UNPATCHED_BITCRUSHING | UNPATCHED_BITCRUSHING |
| 63 | UNPATCHED_SAMPLE_RATE_REDUCTION | UNPATCHED_SAMPLE_RATE_REDUCTION |
| 70 | LOCAL_LPF_MORPH | UNPATCHED_LPF_MORPH |
| 71 | LOCAL_LPF_RESONANCE | UNPATCHED_LPF_RES |
| 72 | LOCAL_ENV_0_RELEASE | — |
| 73 | LOCAL_ENV_0_ATTACK | — |
| 74 | LOCAL_LPF_FREQ | UNPATCHED_LPF_FREQ |
| 75 | LOCAL_ENV_0_DECAY | — |
| 76 | LOCAL_ENV_0_SUSTAIN | — |
| 77 | LOCAL_ENV_1_ATTACK | — |
| 78 | LOCAL_ENV_1_DECAY | — |
| 79 | LOCAL_ENV_1_SUSTAIN | — |
| 80 | LOCAL_ENV_1_RELEASE | — |
| 81 | LOCAL_HPF_FREQ | UNPATCHED_HPF_FREQ |
| 82 | LOCAL_HPF_RESONANCE | UNPATCHED_HPF_RES |
| 83 | LOCAL_HPF_MORPH | UNPATCHED_HPF_MORPH |
| 84 | UNPATCHED_BASS_FREQ | UNPATCHED_BASS_FREQ |
| 85 | UNPATCHED_TREBLE_FREQ | UNPATCHED_TREBLE_FREQ |
| 86 | UNPATCHED_BASS | UNPATCHED_BASS |
| 87 | UNPATCHED_TREBLE | UNPATCHED_TREBLE |
| 89 | (Track channels: mute/launch toggle) | |
| 90 | (Track channels: solo) | |
| 91 | GLOBAL_REVERB_AMOUNT | UNPATCHED_REVERB_SEND_AMOUNT |
| 93 | GLOBAL_MOD_FX_DEPTH | UNPATCHED_MOD_FX_DEPTH |
| 102-105 | LOCAL_ENV_2_ATTACK / DECAY / SUSTAIN / RELEASE | — |
| 106-109 | LOCAL_ENV_3_ATTACK / DECAY / SUSTAIN / RELEASE | — |
| 110 | GLOBAL_LFO_FREQ_2 | — |
| 111 | LOCAL_LFO_LOCAL_FREQ_2 | — |
| 112 | UNPATCHED_ARP_SWAP_PROBABILITY | — |
| 113 | UNPATCHED_ARP_GLIDE_PROBABILITY (`MF:330`) | — |

Unmapped by default: 0-2, 4, 6, 8-9, 11, 22, 31-35, 38, 61 (sound), 64-69, 88, 92, 94-101, 114-127. CC 1 (mod wheel), aftertouch and pitch bend are not params; they go to the instrument as expression (`MF:956-972`, `MF:1400`, `MF:1499`). CC 0/32 bank select, 6/38/98-101 RPN are processed in the engine first (`ME:1061-1081`).

**Bug in feedback mapping (code fact):** the reverse table sends global EQ feedback on the wrong CCs: `globalParamToCC[BASS_FREQ]=74`, `TREBLE_FREQ=81`, `BASS=71`, `TREBLE=82` (`MF:377-383`) while input is 84/85/86/87. **Inferred** effect: only matters for reverse lookups (`getCCFromParam`, `MF:671`) used when the Deluge itself changes those params; feedback-on-context-change uses the forward table (`MF:1331-1335`) and is correct.

### Feedback (Deluge -> controller)
- Modes stored in `<feedback><channel>`: `none`, `a`, `b`, `c`, `track`, `track_a`, `track_b`, `track_c` (`MF:97-105`). Default `none` (`ME:229`).
- Target resolution: `MF:1221-1274`; combined modes send Track first, then A/B/C, skipping a duplicate MIDI channel (`MF:1199-1205`). An unlearned slot gets nothing (`MF:1193-1196`).
- On context change (enter clip, change preset, etc.) it walks all 128 CCs and sends current knob pos for every mapped param (`MF:1282-1358`). On a knob turn on the Deluge it sends that CC (`MF:1364-1369`).
- Value sent = `knobPos + 64` (`kKnobPosOffset = 64`, `DEF:348`), CC number = mapped CC, channel = learned channel (MPE zone -> master channel) (`MF:1381-1397`). It goes through `midiEngine.sendCC` with the learned channel as output filter (`MF:1393`) — i.e. out on every cable whose filter accepts it (`ME:444-446`), **not only the learned device** (**inferred** from the sendMidi path).
- Automation feedback while playing: `disabled`/`low` 500 ms/`medium` 150 ms/`high` 40 ms (`DEF:1057-1059`, `gui/ui_timer_manager.cpp:187-200`); only params that are automated (`MF:1337`), not while step-editing (`MF:1316-1318`).

### SETTINGS/MIDIFollow.XML
Path `SETTINGS/MIDIFollow.XML` (`MF:56`). Created with defaults if missing (`MF:1825-1836`). Read once per boot (`MF:1818-1820`). Structure written by `MF:1632-1800`:

```xml
<defaults>
  <cc_mappings>
    <PARAM_NAME>CC</PARAM_NAME>   <!-- one per mapped CC; name = params::paramNameForFile(kind, id, true) -->
  </cc_mappings>
  <settings>
    <channels>
      <a><channel>N</channel><device port="upstreamUSB" .../></a>   <!-- also b, c, track_1 .. track_16 -->
    </channels>
    <kit_root_note><note>36</note></kit_root_note>
    <feedback><channel>none</channel><automation>disabled</automation><filter>0|1</filter></feedback>
    <display_param><popup>0|1</popup></display_param>
  </settings>
</defaults>
```
- `<channel>` is written as `channelOrZone + 1` (`MF:1764-1765`), read back as `value - 1` only if `0 <= value < 18` (`MF:1962-1966`). So 1-16 = MIDI ch 1-16, 17 = MPE lower zone. **Code fact:** upper zone (written 18) and "unset" (written 256) are rejected on read and stay unset.
- `<device>` uses the same reference format as MIDIDevices.XML (`port=` or `name`/`vendorId`/`productId`) (`MDM:330-382`).
- `cc_mappings` reading: the CC value is used as an array index with no range check (`MF:1888-1912`). **Never put a CC > 127 in this file** (**inferred** out-of-bounds write).
- Bools are written via `getNameFromBool` (`MF:2064`); exact strings not checked here.
- Factory reset deletes the file (`MF:126-143`).

---

## 4. MIDI learn, global commands, transpose

### MIDI learn
- Learn mode = `UI_MODE_MIDI_LEARN` (`gui/views/view.cpp:471-479`). Learnable "things": CLIP, NOTEROW_MUTE, PLAY_BUTTON, RECORD_BUTTON, TAP_TEMPO_BUTTON, SECTION, INSTRUMENT_INPUT, DRUM_INPUT (`DEF:133-143`).
- A CC with value != 0 learns as a note on `channel + IS_A_CC` (`view.cpp:788-791`). A CC held on a MIDI instrument learns its input channel (`view.cpp:772-784`).
- Global command learns are saved to flash on exiting learn (`view.cpp:482-486`).

### Global MIDI commands
Enum (`DEF:584-599`): PLAYBACK_RESTART, PLAY, RECORD, TAP, LOOP, LOOP_CONTINUOUS_LAYERING, UNDO, REDO, FILL, TRANSPOSE, NEXT_SONG, SHIFT. All are **unset by default** and must be learned (Settings > MIDI > Commands) — stored in flash (`storage/flash_storage.cpp:113-218`, `464-...`).
Actions on note-on / CC>0 (`PH:2890-2970`):
- PLAYBACK_RESTART: reset play position (not while arranger-recording) (`PH:2905-2909`)
- PLAY: same as pressing Play (`PH:2911-2913`); RECORD: Record button (`PH:2915-2917`)
- LOOP / LOOP_CONTINUOUS_LAYERING: loop command (`PH:2919-2922`)
- UNDO/REDO: queued, not run inline (`PH:2924-2934`)
- FILL: fill mode on; off on note-off (`PH:2936-2938`, off path `PH:2977-2998`)
- NEXT_SONG: `currentSong->loadNextSong()` (`PH:2940-2942`) — **changes the loaded song**
- SHIFT: toggles Shift; momentary off on note-off (`PH:2944-2947`, `PH:2977-2998`)
- TAP (default branch): tap tempo, only at the root UI with no UI mode (`PH:2949-2956`)
- TRANSPOSE: learned as a whole **channel**; any note on it transposes (`PH:2897-2901`)
- Section launch and clip mute learns are checked in the same pass (`PH:3015-3065`).

### MIDI transpose (`io/midi/midi_transpose.cpp:18-...`)
First transpose note after loading a song snaps to the nearest octave of the song root (`midi_transpose.cpp:22-33`). CHROMATIC mode transposes all scale-mode clips by semitones; INKEY mode only reacts to in-key notes and moves by scale degrees (`:35-60`). Note-off does nothing (`:83-86`).

---

## 5. Clock, start/stop, tempo

- **Clock in**: only on cables with `receiveClock` (Port 1 by default, `MDM:66`) and when global MIDI-in clock is enabled (`PH:1673`, `1710`, `1739`, `1748`; default on, `PH:108-109`). Start = play from 0 following external clock (`PH:1672-1695`); Continue = play from stored SPP (`PH:1709-1736`); Stop = stop only if following external clock (`PH:1738-1745`); clock ticks advance playback only if playing (`PH:1747-1755`).
- SPP: position = `((data2<<7)|data1) * 6` ticks, scaled by song tick magnitude (`PH:1641-1650`). Applied immediately if following external clock; otherwise stored for the next Continue (`PH:1654-1669`).
- Echo guard: a Start/Continue arriving < ~50 ms (50*44 samples) after the Deluge sent its own Start/Continue makes it ignore clock input (`PH:1697-1707`).
- **Clock out**: 24 PPQN realtime clock via `sendClock` (`ME:448-452`), Start/Continue/Stop/SPP (`ME:454-470`). When the Deluge starts or relocates it sends SPP, optional Continue, then catch-up clocks (`PH:2354-2399`). Global "MIDI out clock" default on (`PH:108`).
- Tempo magnitude matching (default off, `PH:110`): auto halves/doubles the inferred tempo (`PH:1472-1480`, `1596`). The Deluge does not accept tempo as a CC or SysEx (**inferred**: no such handler in the files above). Set tempo by sending clock, or tap via the TAP command.

---

## 6. SETTINGS/MIDIDevices.XML

Path `SETTINGS/MIDIDevices.XML` (`MDM:47`); legacy root file is moved there (`MDM:519-526`). Root tag `midiDevices` with firmwareVersion / earliestCompatibleFirmware 4.0.0 (`MDM:449-453`). Children: `dinPorts`, `upstreamUSBDevice`, `upstreamUSBDevice2`, `hostedUSBDevice` written (`MDM:462-479`); `upstreamUSBDevice3` is read but never written (`MDM:548-550`).
Per device attributes: `defaultVolumeVelocitySensitivity` (if set), `sendClock`, `receiveClock`, `is_relative`, `midi_thru` (`MD:226-235`), plus `<input>`/`<output>` with `<mpeLowerZone numMemberChannels=N/>` / `<mpeUpperZone numMemberChannels=N/>` (`MD:315-335`). Hosted devices add `name`, `vendorId`, `productId` (hex) (`MDM:572-586`). Device reference in songs/MIDIFollow uses `port="upstreamUSB" | "upstreamUSB2" | "upstreamUSB3" | "din"` (`MDM:351-364`).
**Code fact:** Port 3 writes its reference as `upstreamUSB2` (`usb_device_cable.cpp:25`, and `VENDOR_ID_UPSTREAM_USB2` in flash, `:30`), so a learn bound to Port 3 reloads as Port 2.
File is only written if something differs from defaults; otherwise deleted (`MDM:428-445`).

---

## 7. SysEx

### Transport and framing
- Deluge manufacturer ID: `00 21 7B`, device byte `01` (`io/midi/sysex.h:38-42`). Every Deluge message: `F0 00 21 7B 01 <cmd> ... F7`.
- Legacy dev ID `F0 7D <cmd> ...` is also accepted and the reply is re-headed as `F0 7D` (`ME:832-836`, `usb_common.cpp:103-110`). Use the 4-byte ID.
- Commands (`sysex.h:50-58`): `00` Ping, `01` Popup, `02` HID, `03` Debug, `04` Json, `05` JsonReply, `7F` Pong.
  **The website doc says Json=0x06 / JsonReply=0x07 (`website/src/content/docs/development/deluge/SysExProtocolNotes.md`). That is wrong for this code; use 04/05.**
- Dispatch: `ME:801-875`. Total length < 4 is dropped (`ME:802`). Handlers get `payload = data+5` (starting at the cmd byte).
- **Incoming size limit: 1024 bytes total including F0 and F7** per cable (`io/midi/midi_device.h:161`). On USB, a longer message is silently dropped (`ME:783-786`); on DIN it is truncated (`ME:680`, `697`).
- USB-MIDI packet CIN 0x4 = start/continue (3 bytes), 0x5/0x6/0x7 = end with 1/2/3 bytes (`ME:770-779`). `F0` in a CIN-4 packet resets the buffer (`ME:772-774`). python-rtmidi/CoreMIDI do this framing for you.
- Outgoing: `MIDICableUSB::sendSysex` requires len >= 6 and F0/F7 ends (`usb_common.cpp:80-83`). Display/debug replies use a 1024-byte buffer (`io/midi/midi_engine.h:136`).
- python-rtmidi: `MidiIn` ignores SysEx by default; call `midi_in.ignore_types(sysex=False)` (library behavior, not firmware).

### Universal identity request
`F0 7E 7F 06 01 F7` -> `F0 7E 7F 06 02 00 21 7B 01 00 00 00 <major> <minor> <patch> 00 F7` (`ME:807-823`). Device-ID byte must be `7F` (`ME:807`).

### 00 Ping (read-only)
Request `F0 00 21 7B 01 00 [id] F7`. Reply `F0 00 21 7B 01 7F <id> F7`; `<id>` echoes byte 6 if the message is >= 8 bytes, else `00` (`ME:845-852`).

### 01 Popup (harmless)
`F0 00 21 7B 01 01 F7` shows the fixed "hello sysex" popup (`ME:854-856`). No reply, no custom text.

### 02 HID (display read)
`payload[1]` = sub-command, `payload[2]` = arg (`HS:20-41`).

| Request | Effect | Reply |
|---|---|---|
| `F0 00 21 7B 01 02 00 00 F7` | OLED full frame, 7-bit packed (`HS:45-47`) | `F0 00 21 7B 01 02 40 00 00 <878 bytes> F7` (888 total) (`HS:100-131`) |
| `F0 00 21 7B 01 02 00 01 F7` | OLED full frame, RLE packed | `F0 00 21 7B 01 02 40 01 00 <rle> F7` |
| `F0 00 21 7B 01 02 00 02 F7` | Subscribe to OLED deltas for 2 s (`HS:50-55`) | `F0 00 21 7B 01 02 40 02 <start> <len> <rle> F7` whenever the screen changes (`HS:158-211`) |
| `F0 00 21 7B 01 02 00 03 F7` | Same, force first frame full; on 7-seg also sends 7-seg (`HS:52`, `57-59`, `67-69`) | as above |
| `F0 00 21 7B 01 02 00 04 F7` | **Swaps the UI display type OLED <-> 7-seg** (`HS:72-75`) | none. Changes what the device shows; don't send casually |
| `F0 00 21 7B 01 02 01 00 F7` | 7-segment read (only on 7-seg units/mode) (`HS:135-139`) | `F0 00 21 7B 01 02 41 00 00 <5 bytes = 4 packed digits> F7` (`HS:141-155`) |
| `F0 00 21 7B 01 02 02 xx F7` | Dumps 768 bytes of the storage read buffer, packed like a frame (`HS:213-238`) | same header as frame. Debug only |

- OLED buffer: 128 x 48, `oledCurrentImage[6][128]`, 768 bytes (`src/RZA1/cpu_specific.h:137`, `145`, `HS:62-63`). Byte index = `page*128 + x`; pixel `(x,y)` is bit `y & 7` of `image[y>>3][x]` (`hid/display/oled_canvas/canvas.cpp:101-102`). Top 5 rows are not visible (`OLED_MAIN_TOPMOST_PIXEL 5`, `cpu_specific.h:146`).
- Delta: `<start>` and `<len>` are in 8-byte units (`HS:190-191`, `201`); decode RLE into `image_bytes[8*start : 8*(start+len)]`. Delta stream stops 2 s after the last 02/03 request (`HS:55`, `82`) — **re-send `02 00 02` every ~1 s to keep it alive.** It throttles when the cable buffer is low (`HS:87-90`).
- Dense 7-bit packing (`util/pack.c:7-29`): groups of 7 source bytes -> 1 high-bit byte (bit j = MSB of byte j) + 7 low-7-bit bytes; last group may be short.
- RLE packing (`util/pack.c:94-151`), decoder `unpack_7to8_rle` (`util/pack.c:153-215`): read byte `first`:
  - `first < 64`: dense run. `<4` -> 2 bytes (off 0), `<12` -> 3 (off 4), `<28` -> 4 (off 12), `<60` -> 5 (off 28). `highbits = first - off`; next N bytes, byte j gets `|0x80` if bit j set.
  - `first >= 64`: repeat run. `f = first-64`; `high = f&1`; `run = f>>1`; if `run == 31`, `run = 31 + next_byte`; then value byte `v + 128*high` repeated `run` times.

### 03 Debug
- `F0 00 21 7B 01 03 00 01 F7`: route debug prints to this cable; `... 03 00 00 F7` stops (`SX:36-44`). Prints arrive as `F0 00 21 7B 01 03 40 00 <ascii> F7` (`SX:63-92`). Only builds with `ENABLE_TEXT_OUTPUT` print anything (`io/debug/print.cpp:123-134`, `io/debug/log.h:38-45`). Release builds: harmless no-op (**inferred** that v1.3.0 release is built without it).
- `03 01 ...` / `03 02 ...`: firmware load packets / check-and-run. Compiled only with `ENABLE_SYSEX_LOAD` (CMake option default OFF, `CMakeLists.txt:74`, `src/deluge/CMakeLists.txt:60-63`). See section 8.

### 04 Json (SD card file API)
Request: `F0 00 21 7B 01 04 <msgId> <JSON ascii> [00 <packed binary>] F7`.
Reply:   `F0 00 21 7B 01 05 <msgId> <JSON ascii> [00 <packed binary>] F7` (`SM:123-136`).
Exception: `session` replies with cmd **04** and msgId **00** (`SM:116-121`, `745`).

- `<msgId>`: 7-bit. Bits 3-6 = session number (`(id & 0x78) >> 3`), bits 0-2 = message counter 1..7 (`SM:65-72`, `77-80`). The Deluge just echoes it (`SM:791-794`, `126`). Use any 1..127 if you do not need sessions; use a distinct id per outstanding request.
- JSON body: one object, one key = command (`SM:796-851`). Keys/strings must be double-quoted; numbers are integers (`storage/JsonDeserializer.cpp:164-196`). Unknown keys inside a command are skipped. Unknown command: **no reply**.
- Reply JSON is valid JSON with newlines, e.g. `{"^open": {\n"fid": 1,\n"size": 1234,\n"err": 0}}` (`storage/JSONSerializer.cpp:79-99`, `164-188`). Strings are not escaped (`JSONSerializer.cpp:134-148`); non-ASCII file names would put bytes >= 0x80 in the SysEx (**inferred** — avoid non-ASCII names).
- Queueing: requests are queued and handled one per scheduler tick (`SM:772-779`, `deluge.cpp:586`), and **not while the card is busy** (`SM:785-786`). The queue is unbounded (`SM:63`). Send one request, wait for its reply, then send the next.
- `err` = FatFs FRESULT (`src/fatfs/ff.h:279-299`): 0 OK, 1 DISK_ERR, 2 INT_ERR, 3 NOT_READY, 4 NO_FILE, 5 NO_PATH, 6 INVALID_NAME, 7 DENIED, 8 EXIST, 9 INVALID_OBJECT, 10 WRITE_PROTECTED, 11 INVALID_DRIVE, 12 NOT_ENABLED (used here for "bad fid"), 13 NO_FILESYSTEM, 16 LOCKED, 17 NOT_ENOUGH_CORE, 18 TOO_MANY_OPEN_FILES, 19 INVALID_PARAMETER.
- Limits: max 4 open files; opening a 5th **silently closes the least-recently-used one** (`SM:35`, `97-114`). Block buffer 1024 (`SM:31`). Dir page max 25 lines (`SM:21`, `445-446`). Paths max 256 for auto-mkdir (`SM:177-179`).

#### Commands

| Command | Safety | Request fields | Reply |
|---|---|---|---|
| `ping` | read-only | `{"ping":{}}` | `{"^ping": {}}` (`SM:756-761`) |
| `session` | read-only (state only) | `{"session":{"tag":"str"}}` | cmd 04, id 00: `{"^session": {"sid":N,"tag":"str","midBase":N<<3,"midMin":(N<<3)+1,"midMax":(N<<3)+7}}`. sid 1..15; LRU reuse (`SM:716-754`) |
| `dir` | read-only | `path` (default `/`), `offset` (default 0), `lines` (default 20, max 25) | `{"^dir": {"list": [{"name","size","date","time","attr"}...], "err":E}}` (`SM:421-505`). attr bits: 0x01 RO, 0x02 hidden, 0x04 system, 0x10 dir, 0x20 archive (`SM:490-496`). date/time = FAT packed ints. Paging: ask with `offset` = number already received; same path + matching offset continues the open dir, else it reopens and skips (`SM:451-468`). End = fewer entries than `lines` |
| `open` (`write` = 0/absent) | read-only | `path`, `write:0` | `{"^open": {"fid":F,"size":S,"err":E}}`; fid 0 on failure (`SM:225-278`) |
| `open` (`write` != 0) | **DESTRUCTIVE** | `path`, `write`, optional `date`,`time` (only for created dirs) | as above. **Any non-zero `write` truncates/creates the file** (`write` read into a bool, `SM:226`, `235`; mode `FA_WRITE|FA_CREATE_ALWAYS`, `SM:143-148`). There is no append mode despite the website doc. Missing parent dirs are created (`SM:264-268`) |
| `read` | read-only | `fid`, `addr` (byte offset, default 0), `size` (default/max 1024) | `{"^read": {"fid","addr","size":actual,"err"}}` then `00` then 7-bit packed data (`SM:507-599`). Seeks if `addr` != last position (`SM:549-551`). `size` 0 in reply = EOF. Bad fid -> err 12, size 0 |
| `write` | **DESTRUCTIVE** | `fid`, `addr`, `size` = raw byte count (default/max 1024), then `00` + packed data | `{"^write": {"fid","addr","size":written,"err"}}` (`SM:601-670`). If the decoded length > `size`, the unpack returns 0 and **0 bytes are written** (`util/pack.c:39-41`, `SM:635`). Whole message must fit 1024 bytes (see limits) |
| `close` | safe (flushes writes) | `fid` | `{"^close": {"fid","err"}}` (`SM:280-304`). Bad fid -> err 9 |
| `delete` | **DESTRUCTIVE** | `path` | `{"^delete": {"err"}}` (`SM:306-334`). `f_unlink` deletes a file or an **empty** dir (FatFs behavior). Empty path: no reply |
| `mkdir` | modifies card | `path`, optional `date`,`time` | `{"^mkdir": {"path","err"}}` (`SM:336-379`) |
| `rename` | **DESTRUCTIVE** | `from`, `to` | `{"^rename": {"from","to","err"}}` (`SM:381-418`) |
| `copy` | **DESTRUCTIVE** (overwrites `to`) | `from`, `to`, optional `date`,`time` | `{"^copy": {"from","to","err"}}` (`SM:957-973`). Destination opened `FA_CREATE_ALWAYS` (`SM:909`); dirs created as needed (`SM:910-918`) |
| `move` | **DESTRUCTIVE** | `from`, `to`, optional `date`,`time` | `{"^move": {...}}` (`SM:975-1032`). Rename; on failure copy + delete source; if delete fails it deletes the copy (`SM:1001-1016`) |
| `utime` | modifies metadata | `path`, `date`, `time` (one must be non-zero) | `{"^utime": {"err"}}`; err 19 if missing (`SM:672-713`) |

Missing `from`/`to` on copy/move: no reply (`SM:960-962`, `978-980`).

#### Read data framing (exact)
After the JSON's closing `}` comes one `00` byte (`SM:574`), then for every 7 source bytes: `hi, b0&7F .. b6&7F` where bit i of `hi` = MSB of byte i; a short final group has `n+1` bytes (`SM:580-597`). Then `F7`. Decode: split the payload at the first `00` after the JSON (JSON never contains `00`), drop the trailing `F7`, unpack 8->7.
A full 1024-byte read = 147 groups = 1171 packed bytes (**inferred** arithmetic: 146*8 + (2+1)). Replies over 1024 bytes are fine host-side.

#### Write sizing
Incoming limit 1024 bytes total. Header 7 + JSON (~50) + `00` + packed + `F7`. **Keep raw write chunks <= 768 bytes** (878 packed) to stay well under 1024 (**inferred** arithmetic). Always `close` after writing (FatFs flushes on close; **inferred** that unclosed writes may be lost on power-off or LRU eviction mid-file).

### Custom r15 read commands (Claude's remote-control build only, not stock 1.3.0)
Alex's device runs r15 (`1.3.0-dev-8db70422`, flashed 2026-11-17). Besides the r-build commands (getSong, getNotes, writeNotes, press/pad/knob, loadSong, ...) it adds three read-only Json commands; they only read memory, work in every view, while playing and during a load. Full field lists: `../firmware-notes.md` r15.
- `{"getState":{}}` -> `{"^getState":{ui, root, modes, menu?, play, rec, resample, countIn, shift, shiftStuck, held, fw, dbL, dbR, song?, tick?, bpm10, songY, layout, arrX?, arrZoom?, arrY?, clip, armed?, active?, pos?, posOf?, type, name, xScroll, xZoom, yScroll?, affectEntire?, drum?, drumName?}}`. On the device `dbL`/`dbR` do not follow song volume and `menu` can read "None" on shortcut-pad pages (`../deluge-brain/device-checks.md` r15).
- `{"getLeds":{}}` -> `{"^getLeds":{"on":"PLAY,KIT,...","blink":"RECORD,...","knob0":N,"knob1":N}}` (button names plus MOD1-MOD8; gold knob ring levels).
- `{"getPads":{}}` -> `{"^getPads":{"w":18,"h":8,"pressed":"m0,...,m7"}}`, a 0 byte, then 432 packed bytes: R, G, B per pad, row y 0 (bottom) first, x 0-17. No playhead squares, cursor flash or greyout.
- CLI: `python3 deluge.py state`, `python3 deluge.py pads [out.png]`.

---

## 8. Dangerous — never send

1. **Firmware load: `F0 00 21 7B 01 03 01 ...` and `03 02 ...`.** Only exists in `ENABLE_SYSEX_LOAD` builds (`SX:46-56`, `CMakeLists.txt:74`) and needs the "Dev sysex" community setting to hold a non-zero key (`SX:140-143`, `gui/menu_item/runtime_feature/settings.cpp:59`). If enabled, a wrong key **freezes the device: `E997`** (`SX:153-155`); a bad packet offset/no buffer **`E999`** (`SX:164-166`); check-and-run with the setting off **`E996`** (`SX:184-186`); short packet or no buffer **`E995`** (`SX:189-191`). A valid one **replaces the running firmware in RAM** via `chainload_from_buf` (`SX:212`). Never generate these bytes.
2. **Json `open` with any `write` value other than 0, `write`, `delete`, `rename`, `move`, `copy`** on existing paths: data loss on the SD card (songs, kits, SETTINGS). Especially never touch `SETTINGS/MIDIFollow.XML`, `SETTINGS/MIDIDevices.XML`, or files of the loaded song while it is open (**inferred** risk).
3. **HID `02 00 04`** swaps OLED/7-seg UI mode (`HS:72-75`). Not destructive but confusing on stage.
4. **Flooding the Json queue**: the queue is unbounded and in RAM (`SM:63`, `777`). Hundreds of queued requests waste memory (**inferred**). One request in flight at a time.
5. **SysEx > 1024 bytes**: silently dropped on USB (`ME:783-786`). Not dangerous, just no reply.
6. **Global command NEXT_SONG** (if learned) loads another song (`PH:2940-2942`); unsaved changes handling not checked here.
7. Other FREEZE paths in this area are debug-only (`#if ALPHA_OR_BETA_VERSION`): `E405`, `E367` (`MDM:183-186`, `275-278`), `E429`, `E337` (`PH:1330-1335`, `1384-1386`), and `MISSED` under `MISSING_MESSAGE_CHECK 0` (`ME:990`, `1046-1048`). Not reachable on release builds.

---

## 9. Worked examples (hex)

### Ping
```
-> F0 00 21 7B 01 00 2A F7
<- F0 00 21 7B 01 7F 2A F7
```
Json-level ping (msgId 0x01):
```
-> F0 00 21 7B 01 04 01 7B 22 70 69 6E 67 22 3A 7B 7D 7D F7          {"ping":{}}
<- F0 00 21 7B 01 05 01 7B 22 5E 70 69 6E 67 22 3A 20 7B 7D 7D F7    {"^ping": {}}
```
(Reply JSON spacing per `JSONSerializer.cpp:164-188`; parse it as JSON, don't byte-match.)

### Read the OLED (one frame, raw)
```
-> F0 00 21 7B 01 02 00 00 F7
<- F0 00 21 7B 01 02 40 00 00 <878 bytes> F7
```
```python
def unpack87(b):
    out = bytearray()
    for i in range(0, len(b), 8):
        g = b[i:i+8]; hi = g[0]
        for j, v in enumerate(g[1:]):
            out.append(v | (0x80 if hi >> j & 1 else 0))
    return bytes(out)
img = unpack87(msg[9:-1])          # 768 bytes
px = lambda x, y: img[(y >> 3) * 128 + x] >> (y & 7) & 1   # 128 x 48, rows 0-4 hidden
```
Live view: send `F0 00 21 7B 01 02 00 03 F7` once, then `... 02 00 02 F7` every ~1 s; apply each `02 40 02 start len <rle>` delta at byte `8*start`.

### List /SONGS (msgId 0x02)
```
-> F0 00 21 7B 01 04 02 {"dir":{"path":"/SONGS","offset":0,"lines":25}} F7
   ascii: 7B 22 64 69 72 22 3A 7B 22 70 61 74 68 22 3A 22 2F 53 4F 4E 47 53 22 2C
          22 6F 66 66 73 65 74 22 3A 30 2C 22 6C 69 6E 65 73 22 3A 32 35 7D 7D
<- F0 00 21 7B 01 05 02 {"^dir": {"list": [{"name": "SONG001.XML", "size": 41233, "date": 22345, "time": 41000, "attr": 32}, ...], "err": 0}} F7
```
(Values illustrative.) If 25 entries came back, repeat with `"offset":25`, then 50, ... until fewer than 25.

### Read one file (msgIds 0x03..)
```
-> F0 00 21 7B 01 04 03 {"open":{"path":"/SONGS/SONG001.XML","write":0}} F7
<- F0 00 21 7B 01 05 03 {"^open": {"fid": 1, "size": 41233, "err": 0}} F7
-> F0 00 21 7B 01 04 04 {"read":{"fid":1,"addr":0,"size":1024}} F7
<- F0 00 21 7B 01 05 04 {"^read": {"fid": 1, "addr": 0, "size": 1024, "err": 0}} 00 <1171 packed bytes> F7
   ... repeat with addr += size until reply size == 0 or addr >= file size ...
-> F0 00 21 7B 01 04 05 {"close":{"fid":1}} F7
<- F0 00 21 7B 01 05 05 {"^close": {"fid": 1, "err": 0}} F7
```
```python
def split_reply(msg):            # msg = full SysEx incl. F0..F7
    body = bytes(msg[7:-1])
    z = body.find(b"\x00")
    js = body if z < 0 else body[:z]
    data = b"" if z < 0 else unpack87(body[z+1:])
    return json.loads(js), msg[6], data
```
Keep `write` out of every `open` you send unless you intend to overwrite.

## MIDI thru: hearing the ddrum on the Mac (verified 2026-11-08)

Alex's rig: drum triggers → ddrum module → 5-pin MIDI IN on the Deluge. With THRU on, the Deluge copies DIN input to USB, so the Mac sees every hit with no rewiring.
- Off by default. 1.1.1: SETTINGS > MIDI > THRU, one global switch (`midi_engine.cpp:218` sets false; menu `menus.cpp:866/994`, release_1_1_1). 1.3.0: same global switch plus a per-device THRU toggle (`menus.cpp:1060/1238`, `menus.cpp:1192/1201`, default from global at `midi_device.cpp:38`).
- No loop: thru only goes to USB when the message came from DIN (1.1.1 `midi_engine.cpp:1077-1081`, `shouldSendUSB = fromDevice == dinMIDIPorts`; 1.3.0 `midi_engine.cpp:1116-1127`). Notes from the Mac go out DIN only.
- Watch for double triggers: if a Deluge track listens on the ddrum's channel and the Mac also sends notes on that channel, it plays twice. Keep the Mac's output channels separate from the ddrum's (inferred).
