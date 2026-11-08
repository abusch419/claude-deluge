# Deluge community firmware v1.3.0: UI and playback reference

Source: `fw-v1.3.0` (tag v1.3.0), read-only. All paths are relative to `fw-v1.3.0/src/deluge/` unless they start with `src/` or `docs/`.
Citations are `file:line`. Anything not read directly in code is marked **(inferred)**.

`docs/community_features.md` and `docs/menu_hierarchies.md` in this tag only hold stubs saying the pages moved to delugecommunity.com (`docs/community_features.md:1-4`, `docs/menu_hierarchies.md:1-4`). Everything below comes from the source code.

Conventions: pad `x` 0-15 is the main grid and 16-17 is the two sidebar columns (`kDisplayWidth` = 16). Pad `y` 0 is the bottom row **(inferred from the GridMode enum, where GREEN=7 is the top row)**. "Shift+X" means hold SHIFT and press X.

---

## 1. Views and modes

### 1.1 Song view (session), rows layout

What it's for: launching clips and sections live. Each row is one clip. Sidebar column 16 is the clip's **status (mute/launch) pad**. Column 17 is its **section pad**.

How to enter it: press SONG from a clip view (short press; see 1.4). From arranger, press SONG (`gui/views/arranger_view.cpp:204-215`).

Pads (`gui/views/session_view.cpp:701-1086`):
| Action | Result | Cite |
|---|---|---|
| Tap a clip's main pads (short press, release) | Opens that clip (clip view) | `session_view.cpp:944-965` |
| Hold a clip + press another row | Clones the clip into that row. **Clears undo history.** | `session_view.cpp:893-910` |
| Press an empty row | Creates a new clip. The type is the last one created or the default type; CV and audio fall back to synth | `session_view.cpp:833-876` |
| Hold TEMPO knob + press a clip | Takes the tempo from that clip | `session_view.cpp:804-806` |
| Hold RECORD + press a row | Creates a pending overdub under the clip above it (main pads = normal overdub) | `session_view.cpp:730-799` |
| Status pad | Toggles the clip's play/mute, quantized; Shift = instant | `gui/views/view.cpp:2801-2807` |
| Hold the X (horizontal) knob + status pad | Solo the clip; Shift = instant | `view.cpp:2828-2832` |
| Hold RECORD + status pad | Arms the clip for recording | `view.cpp:2794-2798` |
| Section pad (tap, release) | Launches the clip's section | `session_view.cpp:1196-1209` |
| Hold section pad + turn SELECT | Sets that section's repeat count | `session_view.cpp:1366-1369` |
| Shift + section pad | Moves the clip to the next section. **Clears undo.** | `session_view.cpp:1142-1183` |
| Any sidebar pad while the arranger is playing | Switches playback from arrangement to session | `session_view.cpp:1022-1030` |

Buttons (`session_view.cpp:208-687`):
- **CLIP**: opens the current clip (`:227-237`).
- **SONG** (tap): goes to the arranger. Hold SONG + turn SELECT switches between rows and grid layout (`:1372-1378`, `:3189-3216`).
- **RECORD + SONG** while stopped: starts recording into the arrangement (`:256-290`). Press SONG again to stop it (`:380-390`).
- **Hold a clip + SAVE**: deletes that clip and **clears undo** (`:482-503`).
- **Hold a clip + SYNTH/KIT/MIDI/CV**: changes the clip's type. Kit changes only work on empty clips. Add LOAD to pick a preset (`:566-663`).
- **Hold a clip + SELECT**: converts an instrument clip to an audio clip in rows layout, or opens clip settings in grid (`:530-544`).
- **SELECT press with nothing held**: opens the Song FX menu, and **also cancels every pending launch if one is armed** (`:543-562`).
- **KEYBOARD**: opens the performance view (`:665-669`).
- **SAVE (hold) + RECORD** while stopped: starts a stem export of clips (`:416-427`). BACK cancels it (`:448-458`).
- **Y knob held + turned**: transposes the whole song (`:1425-1426`).
- **Shift + Y knob turn while holding a clip**: changes the clip colour (`:1435-1446`).

### 1.2 Song view, grid layout

Clips sit in a grid, one column per track. Column 16 holds the section pads. Column 17 holds the **mode pads** (`session_view.cpp:3947-4001`, `src/definitions_cxx.hpp:1104-1112`):
- y=7 (top) **GREEN** = Launch mode
- y=6 **BLUE** = Edit mode
- y=4 **RED** = Loop command (same as the LOOP MIDI command). Only shown when the "Grid view loop pads" community feature is on.
- y=3 **MAGENTA** = Loop with continuous layering (same condition)

A **macros** mode also exists. You reach it from the song-macros context menu (`session_view.cpp:3260-3266`, `gui/context_menu/configure_song_macros.cpp`).

Launch mode (`session_view.cpp:4202-4470`):
- A section pad arms that section; Shift = immediate (`:4216-4235`).
- A clip pad toggles the clip; Shift = immediate (`:4423-4450`).
- While the arranger is playing, any press switches playback to session (`:4203-4209`).

Edit mode lets you select, create, clone and open clips (`:4040-4170`). Hold SONG + turn SELECT to switch layouts.

### 1.3 Arranger view

What it's for: a linear timeline of clip instances per track.

How to enter it: tap SONG in song view (`session_view.cpp:376-390`, `:689-693`).

Buttons (`gui/views/arranger_view.cpp:192-440`):
- **SONG**: back to song view. While holding an arrangement row it moves the clip to the session (`:204-215`).
- **CLIP**: opens the arranger automation view (`:219-229`).
- **CROSS SCREEN** (release): toggles auto-scroll (follow playhead) (`:244-258`).
- **SAVE (hold) + RECORD** while stopped: stem export, or a mixdown export if that option is set (`:262-281`).
- **Hold a row + SAVE**: **deletes the whole output/track** (`:311-321`).
- **KEYBOARD**: performance view (`:420-425`).
- **Hold an arrangement pad + PLAY**: starts playback from that pad (`playback/playback_handler.cpp:356-361`, `:403-405`).

### 1.4 Clip view (instrument clip: synth, kit, MIDI, CV)

What it's for: a step sequencer. x is time and y is pitch or drum row. Column 16 = mute pads, column 17 = audition pads (`gui/views/instrument_clip_view.cpp:1938-2010`).

How to enter it: tap a clip in song view, or press CLIP.

Buttons (`instrument_clip_view.cpp:250-860`):
- **SONG**: a short press goes back to song or arranger, wherever you came from (`:260-295`). Holding SONG past the long-press time turns the mute column into **song macro pads** (hold SONG + mute pad) (`:1946-1947`).
- **CLIP**: toggles into the automation view for this clip (`:299-311`).
- **KEYBOARD**: keyboard view (`:314-322`).
- **CROSS SCREEN** (release): toggles wrap editing (`:325-347`).
- **SCALE**: scale mode (`:255-257`).
- **Shift + X-knob press**: doubles the clip ("multiply") (`:732-760`).
- **Audition pad + TEMPO knob**: quantize/humanize. Needs the "Quantize" community feature (`:725-730`).
- **Shift + KIT + SAVE**: deletes unused kit rows. **Clears undo** (`:668-700`).
- **Drum randomizer**: LOAD + pad (15,2) in a kit (`:1888-1900`).

### 1.5 Audio clip view

Shows the waveform of an audio or looper clip. CLIP toggles its automation view (`gui/views/audio_clip_view.cpp:368-376`) and SONG goes back (`:338`). The "Trim from start of audio clip" feature changes edge-drag behaviour (`audio_clip_view.cpp:568`).

### 1.6 Keyboard view

What it's for: playing notes live on the pads.

How to enter it: press KEYBOARD in clip view (`instrument_clip_view.cpp:314-322`). Press KEYBOARD again to go back to clip or automation view (`gui/ui/keyboard/keyboard_screen.cpp:487-505`).

Change layout: **hold KEYBOARD + turn SELECT** (`keyboard_screen.cpp:728-732`, `:656-700`).

Layouts (`keyboard_screen.cpp:67-76`):
| Layout | Used for | Condition |
|---|---|---|
| Isomorphic | Instruments | always |
| In-Key | Instruments | always |
| Piano | Instruments | always |
| Chord | Instruments | only when "Chord keyboard" is on |
| Chord Library | Instruments | only when "Chord keyboard" is on |
| Velocity Drums | Kits only | always |
| Norns | Instruments | only when "Norns layout" is on |

Kit/instrument support comes from `gui/ui/keyboard/layout/*.h` `supportsKit/supportsInstrument`. The hidden layouts are skipped in `keyboard_screen.cpp:670-678`.

The sidebar column controls can be Velocity, Mod, Chord, Song chord memory, Chord memory, Scale mode, DX or Session (`gui/ui/keyboard/layout/column_control_state.h:31-42`).

### 1.7 Automation view

What it's for: drawing parameter automation per clip, or for the arranger/song.

How to enter it: press CLIP while already in clip view (instrument or audio), or press CLIP in the arranger (`instrument_clip_view.cpp:306`, `audio_clip_view.cpp:374`, `arranger_view.cpp:224-226`).

- The overview screen shows parameter shortcut pads. Shift + a pad picks a parameter (`gui/views/automation_view.cpp:1678-1682`).
- Shift + CLIP, or audition pad + CLIP, goes back to the overview (`automation_view.cpp:1342-1347`).
- CLIP returns to the clip or arranger view (`:1349-1366`).
- In the editor, columns are time steps and rows are value levels **(inferred)**.
- There is also a note/velocity editor (`gui/views/automation/editor_layout/note.cpp`).

### 1.8 Performance view (song-level FX)

What it's for: live "DJ" FX across the whole song.

How to enter it: press KEYBOARD in song view or arranger (`session_view.cpp:665-669`, `arranger_view.cpp:420-425`).
- A quick tap toggles the view on.
- **Holding KEYBOARD only peeks**: on release it goes back to song or arranger (`gui/views/performance_view.cpp:904-970`).
- Shift + KEYBOARD steps through the editing modes (`:904-940`).

Pads: each of the 16 columns is one song FX parameter. The default layout from left to right is LPF freq, LPF res, HPF freq, HPF res, Bass, Treble, Reverb send, Delay amount, Delay rate, ModFX rate, ModFX depth, ModFX feedback, ModFX offset, Sample-rate reduction, Bitcrush, Stutter rate (`performance_view.cpp:101-119`). Rows are value levels **(inferred)**.
- A **quick tap latches** the value ("held").
- A **long press is momentary** and reverts on release (`performance_view.cpp:1082-1160`, comments at 1122-1148).

Other controls:
- SAVE + KEYBOARD saves the layout and LOAD + KEYBOARD loads it (`:849-866`).
- SELECT opens the "Perform FX" menu (`:868-889`).
- Hold X + BACK resets held values (`:830-836`).

### 1.9 Global buttons (in any root view)

From `gui/views/view.cpp:137-470` and `hid/buttons.cpp:150-240`:
- **PLAY**: start or stop.
  - Holding X-knob (or CROSS SCREEN in accessibility mode) while playing **restarts** playback. In the arranger it **switches session→arrangement** at the next launch point (`playback_handler.cpp:193-276`).
  - RECORD + PLAY starts resampling with playback (`buttons.cpp:150-171`).
- **RECORD**: toggles record mode on short release (`buttons.cpp:180-207`). Shift + RECORD starts output resampling (`buttons.cpp:186-191`).
- **TAP**: tap tempo; Shift + TAP toggles the metronome (`view.cpp:144-181`).
- **TEMPO knob**:
  - Turn = tempo. The first detent only shows the popup on 7-seg.
  - Push + turn = the other of coarse/fine, depending on the "Fine tempo knob" feature.
  - Shift + turn = swing amount.
  - Hold TAP + turn = swing interval.
  - Hold X + turn = nudge clock.
  - Hold LEARN + turn = clock-out scale (`playback_handler.cpp:2278-2351`).
  - **Shift + TEMPO press = clear tempo automation** (`buttons.cpp:212-214`).
- **SAVE** (short press) opens Save Song. It is refused while overdubs are pending (`view.cpp:229-271`).
- **LOAD** (short press) opens Load Song. Shift + LOAD opens "Clear song" (`view.cpp:274-329`).
- **BACK** = undo and **Shift + BACK = redo** (`view.cpp:402-420`).
- **Shift + SELECT press** opens the **Settings menu**. It is blocked while recording to the arrangement (`view.cpp:447-463`).
- **SYNC-SCALING** button: by default it sets or clears the sync-scaling clip and **clears undo** (`view.cpp:362-399`). With the community setting "Sync scaling action = Fill" it becomes the **FILL** button (`view.cpp:332-357`).
- **LEARN**: hold it for MIDI learn (`view.cpp:183-194`). Hold LEARN + PLAY/RECORD/TAP, then send a MIDI note to learn that global command (`view.cpp:144-227`).
- **Shift + LEARN + AFFECT ENTIRE** swaps the OLED and 7-seg emulated display. Only works when "Emulated display" is not set to Hardware (`hid/buttons.cpp:109-118`).
- **Sticky shift** (community feature): a short press of SHIFT latches it (`hid/buttons.cpp:251-285`).

### 1.10 Display

There are two display types: OLED (`hid/display/oled.cpp`) and 7-segment (`hid/display/seven_segment.cpp`). An emulated-display option draws an OLED-style screen on 7-seg hardware (`deluge.cpp:818`).

The OLED song view shows the tempo and the root note/scale permanently. In song view and arranger the tempo knob edits tempo directly, with no popup first (`playback_handler.cpp:2318-2326`, `hid/buttons.cpp:218-224`).

Screensavers live in `hid/display/screensaver.cpp`, `starfield.cpp` and `rainfall.cpp`. You configure them under Defaults → Screensaver (`gui/ui/menus.cpp:1458`).

---

## 2. Settings menu

To open it, press **Shift + SELECT** (`view.cpp:447-463`). To leave it, press BACK. Leaving writes the flash settings, MIDI devices, `SETTINGS/CommunityFeatures.XML` and the MIDI-follow defaults to storage (`gui/ui/sound_editor.cpp:965-980`).

Root (`gui/ui/menus.cpp:1896-1914`):
1. Actions → Reset settings (`menus.cpp:1874-1879`)
2. CV
3. Gate
4. Trigger clock → In / Out (`:1272-1278`)
5. MIDI (`:1232-1245`):
   - Clock (Send clock, Receive clock, Tempo magnitude matching) (`:1223-1231`)
   - MIDI follow
   - Select kit row
   - Thru
   - Transpose
   - Takeover
   - **Commands** (`:1178-1184`): Play, Restart, Record, Tap, Undo, Redo, Loop, Loop layering, Fill, Transpose, Next song, Shift
   - Input differentiation
   - Devices
6. Defaults (`:1438-1460`): UI, automation, tempo, swing amount and interval, key, scales, velocity, magnitude, bend range, metronome volume, patch-cable polarity, startup song, pad brightness, slice mode, high-CPU indicator, hold time, screensaver
7. Pads (`:1007-1014`): shortcuts version, keyboard layout, colours
8. Sample preview
9. Play cursor (flash status)
10. Recording (`:1033-1042`): count-in, quantize, margins, monitor mode, threshold recording
11. **Community features** (`menus.cpp:1053`)
12. Battery level
13. Voice usage
14. **Firmware version**: shows `kFirmwareVersionString` (`menus.cpp:1048`, `gui/menu_item/firmware/version.h:29-40`)

Count-in defaults to 0 bars after a settings reset (`storage/flash_storage.cpp:336`). The value is stored in a flash byte (`storage/flash_storage.cpp:590`).

### 2.1 Community features

The menu order is in `gui/menu_item/runtime_feature/settings.cpp:78-103`. Defaults are in `model/settings/runtime_feature_settings.cpp:108-212`. Values are stored in `SETTINGS/CommunityFeatures.XML` (`runtime_feature_settings.cpp:28`).

| Feature (XML name) | Default | What it does (evidence) |
|---|---|---|
| Drum randomizer (`drumRandomizer`) | On | LOAD + pad (15,2) in a kit randomizes the drum samples (`instrument_clip_view.cpp:1888-1900`) |
| Fine tempo knob (`fineTempoKnob`) | On | Turning the tempo knob changes BPM in steps of 1; push + turn is coarse. When Off this is swapped (`playback_handler.cpp:2327-2343`) |
| Quantize (`quantize`) | On | Audition pad + TEMPO knob quantizes or humanizes notes (`instrument_clip_view.cpp:725-730`) |
| Catch notes (`catchNotes`) | On | Used in note playback (`model/note/note_row.cpp:426`, `:3164`). From the name: notes that started before the playhead arrived still sound **(inferred)** |
| Delete unused kit rows (`deleteUnusedKitRows`) | On | Enables Shift + KIT + SAVE (`instrument_clip_view.cpp:668`) |
| Alt golden-knob delay params (`altGoldenKnobDelayParams`) | Off | Swaps which delay params the gold knobs control (`model/global_effectable/global_effectable.cpp:344`, `processing/sound/sound.cpp:4508`) |
| Dev sysex allowed (`devSysexAllowed`) | Off | Handshake for loading firmware over sysex in debug builds (`io/midi/sysex.cpp:140`, `:183`) |
| Sync-scaling action (`syncScalingAction`) | SyncScaling | Can be set to Fill: the button becomes the FILL toggle (`view.cpp:332-357`) |
| Highlight incoming notes (`highlightIncomingNotes`) | On | Lights pads for MIDI notes coming in, in the keyboard layouts (`gui/ui/keyboard/layout/in_key.cpp:118`, `isomorphic.cpp:127`, `piano.cpp:105`) |
| Norns layout (`displayNornsLayout`) | Off | Shows the Norns keyboard layout (`keyboard_screen.cpp:670-671`) |
| Sticky shift (`stickyShift`) | Off | A short SHIFT press latches it (`hid/buttons.cpp:258-285`) |
| Light shift LED (`lightShift`) | Off | Lights the SHIFT LED while shift is held **(inferred from name)** |
| DX7 engine (`EnableDX7Engine`) | Off | Shows the DX7 synth engine and DX column (`gui/ui/sound_editor.cpp:153`, `column_controls.cpp:180`) |
| Emulated display (`emulatedDisplay`) | Hardware | Options are Hardware / Toggle / On boot. Toggle enables Shift + LEARN + AFFECT ENTIRE (`hid/buttons.cpp:109-118`, `deluge.cpp:818`) |
| Keyboard sidebar menu exit (`enableKeyboardViewSidebarMenuExit`) | Off | Exit behaviour of the keyboard sidebar menus (`column_controls.cpp:86`) **(details inferred)** |
| Launch event playhead (`enableLaunchEventPlayhead`) | On | Song view shows a countdown playhead until the next launch (`session_view.cpp:2468-2480`) |
| Chord keyboard (`displayChordKeyboard`) | Off | Shows the Chord and Chord Library layouts (`keyboard_screen.cpp:672-677`) |
| Alternative playback start (`alternativePlaybackStartBehaviour`) | Off | Plain PLAY starts from the current screen; X + PLAY starts from the beginning (`playback_handler.cpp:368-389`) |
| Grid view loop pads (`enableGridViewLoopPads`) | Off | Red and magenta loop pads in grid view (`session_view.cpp:3966-3986`) |
| Alternative tap tempo (`alternativeTapTempoBehaviour`) | Off | Tempo only changes after the 3rd tap (`view.cpp:172-176`, `playback_handler.cpp:2872`) |
| Horizontal menus (`enableHorizontalMenus`) | On | OLED-only horizontal menu style (`settings.cpp:72`) |
| Rounded corners (`roundedCorners`) | On | OLED drawing style (`settings.cpp:47`) |
| Trim from start of audio clip (`trimFromStartOfAudioClip`) | On | Changes audio clip edge-trim behaviour (`audio_clip_view.cpp:568`) |
| Show battery level (`ShowBatteryLevel`) | On | Battery indicator **(inferred from name)** |
| Shortcut overlay (`shortcutOverlay`) | MenuOnly | Options are Off / MenuOnly / MenuAndClip. Shows a shortcut overview (`runtime_feature_settings.h:45`, `instrument_clip_view.cpp:252`) |

---

## 3. Playback

### 3.1 Session vs arrangement mode

Playback mode is decided when playback starts (`playback/playback_handler.cpp:487-506`):
- **Arrangement** if the root view is the arranger, or if you entered the clip from the arranger, or if the clip only exists in the arrangement.
- **Session** otherwise.

`decideOnCurrentPlaybackMode` is called from `setupPlaybackUsingInternalClock` (`:332`).

Switching while playing:
- **Session → arranger**: hold X (restart shortcut) + PLAY in the arranger. This arms the switch for the next launch point (`playback_handler.cpp:226-243`, `playback/mode/session.cpp:1605-1630`).
- **Arranger → session**: press any status or section pad in song view (`session_view.cpp:1022-1030`), or send a learned clip or section MIDI command (`playback_handler.cpp:3028-3044`).
- Clip toggles do nothing while the arrangement is playing (`session.cpp:1001-1004`).

### 3.2 Launching and quantization

Clip toggle (`session.cpp:999-1157`):
- An armed clip is disarmed when pressed again.
- If any clip is soloed, a toggle only changes the clip's background state.
- When stopped, the clip turns on immediately.

Quantization (`session.cpp:1415-1571`):
- **When other clips are playing**, a launch waits for the end of the longest playing clip whose length is a multiple or factor of the new clip's length (`:1428-1431`). If the new clip divides evenly into that loop, the launch can happen at a subdivision (`:1556-1563`).
- **When nothing is playing**:
  - If external clock, MIDI clock out, metronome, gate clock, or arrangement recording is active, a launch quantizes to **1 bar** on internal clock. On external clock it quantizes to the sync scale doubled until it is at least 3 beats (`:1509-1541`).
  - Otherwise it launches now (`:1545-1547`).
- **Sections**: arming a section stops clips in other sections unless that section's repeats are set to "share" (negative). Exclusive (LAUNCH_EXCLUSIVE) clips are never stopped (`:1217-1276`, `:1278-1297`). Repeats are set with section pad + SELECT.
- **Shift with any launch** = instant toggle, no quantize (`view.cpp:2806`, `session_view.cpp:4216`).
- **Fill clips** launch at the next quantization point and can be disarmed before they start (`session.cpp:1011-1016`, `:1915-1998`).
- **Cancel everything pending**: press SELECT in song view (`session_view.cpp:543-556`).

### 3.3 Recording and overdub

- RECORD toggles `RecordingMode::NORMAL`. **Turning record off while playing deletes pending overdubs** (`playback_handler.cpp:279-324`).
- Record is refused while a song is pre-loaded for a swap (`:288-290`).
- **Count-in**: only runs when you start with RECORD on, a count-in value is set, no tempoless record, and the root UI is showing (`playback_handler.cpp:409-418`).
- **Tempoless record**: RECORD on, metronome off, starting from position 0, and only empty audio/looper clips active. The loop length then sets the tempo (`session.cpp:2183-2220`, `playback_handler.cpp:2733`).
- **LOOP command** (`playback_handler.cpp:3332-3400`):
  - When stopped, it starts record and playback.
  - During count-in, it **stops playback**.
  - In the arranger it does nothing.
  - If pending overdubs exist, it deletes them.
  - Otherwise it arms recording clips to stop and creates a new overdub.
- **Session → arrangement recording**: hold RECORD + press SONG while stopped (`session_view.cpp:256-290`). It **clears the arrangement beyond the start position** (`:269-272`).

### 3.4 Tempo and swing

- Tempo: tempo knob, tap tempo, or take it from a clip (`playback_handler.cpp:2240-2276`, `:2853-2888`).
- Swing amount runs from -49 to +49; the display adds 50 (`:2151-2158`). Swing interval comes from Shift / TAP + tempo knob (`:2283-2305`).
- **Clear tempo automation**: Shift + press the TEMPO knob (`hid/buttons.cpp:212-214`). There is no confirmation.

### 3.5 External clock

- MIDI Start/Continue/Stop/Clock are ignored unless "Receive clock" is on (`playback_handler.cpp:1672-1757`).
- **A MIDI Start while playing on internal clock ends internal playback and restarts following the external clock.** Start messages arriving within about 50 ms of the Deluge's own Start are treated as echo and ignored (`:1672-1707`).
- **A MIDI Stop stops the Deluge** when it is following external clock (`:1738-1745`).
- Song Position Pointer jumps playback while following, or is stored for the next Continue (`:1641-1670`).
- **Tempo knob edits are ignored while external clock is active** (`:2315-2349`). PLAY restart shows "following external clock" (`:247-252`).
- **Analog clock-in with auto-start**: PLAY cannot stop playback (`:261-264`), and playback stops on its own after about 0.5 s with no clock edges (`:154-158`).
- On internal clock with clock-out enabled, the Deluge sends Start/Continue/Stop (`:422-433`, `:586-588`).

---

## 4. Live-performance gotchas

What can stop playback:
- PLAY (unless analog auto-start is on).
- MIDI Stop from an external clock source (`:1738`).
- A MIDI Start while you are playing on internal clock: it restarts playback following the external clock (`:1686`).
- The analog clock dropping out while auto-start is on (`:154-158`).
- The LOOP command during count-in (`:3343-3344`).
- Loading a song when nothing is playing to sync to: the swap happens now, playback ends and restarts (`session.cpp:1573-1588`).

What can lose work or undo history:
- **Nothing autosaves.** A grep for `autosave` in `src/deluge` finds nothing. The song lives only in RAM until you SAVE (`view.cpp:229-271`). **Unsaved changes are lost on power-off (inferred from the absence of any autosave path).**
- **Load Song and Next Song show no "unsaved changes" warning.** No such check turned up in `gui/ui/load/` (grep for unsaved/dirty) **(negative claim from grep)**.
- **Actions that clear undo history** (`actionLogger.deleteAllLogs()`):
  - deleting a clip (`session_view.cpp:498`)
  - cloning a clip (`:906`)
  - changing a clip's section (`:1150`)
  - converting to audio (`:526`)
  - sync scaling (`view.cpp:394`)
  - scale toggle in keyboard view (`keyboard_screen.cpp:430`)
  - deleting unused kit rows (`instrument_clip_view.cpp:699`)
- Turning RECORD off deletes pending overdubs (`playback_handler.cpp:307-313`). Stopping playback also deletes them (`session.cpp:2141`).
- RECORD + SONG clears the arrangement after the start point (`session_view.cpp:269-272`).
- Hold an arranger row + SAVE deletes the whole track (`arranger_view.cpp:311-321`).
- Shift + TEMPO press clears tempo automation (`buttons.cpp:212`).

Accidental state changes:
- A SELECT press in song view cancels all pending launches (`session_view.cpp:543-556`).
- While recording to the arrangement, the settings menu, sync scaling, clip edits and clip-view entry are refused with a popup (`view.cpp:455`, `session_view.cpp:229-231`, and others).
- SAVE is refused while overdubs are pending (`view.cpp:254-257`).

Crashes:
- The code has 361 `FREEZE_WITH_ERROR` / `freezeWithError` call sites (grep count over `src/deluge`). These are hard freezes that show an error code. Which ones can be reached live was not analysed.

How saving works:
- **Songs**: SAVE opens the Save Song UI and writes XML to the SD card (`view.cpp:261`).
- **Settings**: written when you leave the settings menu (`sound_editor.cpp:965-980`), not when each value changes.
- **Community features**: stored in `SETTINGS/CommunityFeatures.XML` (`runtime_feature_settings.cpp:28`, `:320`).

---

## 5. What Claude can and can't do from the computer

The paths that exist:
1. **MIDI global commands**: notes, CCs or program changes learned in Settings → MIDI → Commands (`playback_handler.cpp:2890-2964`).
2. **MIDI-learned clip mute/launch and section launch** (`playback_handler.cpp:3015-3065`).
3. **MIDI learn to parameters, and MIDI Follow** (`:3229-3296`).
4. **MIDI clock / SPP** (section 3.5).
5. **Deluge sysex** `F0 00 21 7B 01 <cmd>` (`io/midi/sysex.h:38-58`, `io/midi/midi_engine.cpp:827-876`):
   - Ping
   - Popup (shows a fixed hello string)
   - HID:
     - 0 = request OLED image
     - 1 = request 7-seg
     - 2 = read block (`hid/hid_sysex.cpp:20-41`)
   - Debug (`io/midi/sysex.cpp:30-61`)
   - JSON file system: `open`, `close`, `dir`, `read`, `write`, `delete`, `mkdir`, `rename`, `copy`, `move`, `session`, `ping` (`storage/smsysex.cpp:798-848`)

There is **no sysex command for pressing buttons or pads.**

| UI action | From the computer? | How / why not |
|---|---|---|
| Start/stop playback | Yes | PLAY global command (`playback_handler.cpp:2911`), or MIDI Start/Stop with receive clock on |
| Restart from top | Yes | RESTART command (`:2905`) |
| Toggle record | Yes | RECORD command (`:2915`) |
| Tap tempo | Yes | TAP command, only on the root UI with no UI mode (`:2949-2955`) |
| Set exact tempo | Indirect | Follow external MIDI clock; there is no direct tempo message |
| Undo / redo | Yes | UNDO/REDO commands (`:2924-2934`) |
| Loop / loop-layering record | Yes | LOOP commands (`:2919`) |
| Fill on/off | Yes | FILL command (note on/off) (`:2936`, `:2986-2990`) |
| Transpose | Yes | TRANSPOSE command (channel) (`:2898-2902`) |
| Load next song in folder | Partly | NEXT_SONG queues the next song, **only while playing** (`model/song/song.cpp:968`, `gui/ui/load/load_song_ui.cpp:250-253`) |
| Shift held | Yes | SHIFT command (`:2944`, `:2991-2996`) |
| Launch/mute a specific clip | Yes, if learned | Learned on the device first: LEARN + status pad (`view.cpp:2755-2766`, `playback_handler.cpp:3039-3053`) |
| Launch a section | Yes, if learned | LEARN + section pad (`session_view.cpp:1062-1067`, `playback_handler.cpp:3026-3035`) |
| Play notes into clips | Yes | MIDI notes; recorded when record is on (`playback_handler.cpp:3067-3114`) |
| Tweak params / FX | Yes, if learned or via MIDI Follow | CC paths (`:3229-3296`) |
| Read the screen | Yes | HID sysex OLED/7-seg request (`hid/hid_sysex.cpp:43-160`) |
| Read/write files on SD (songs, kits, samples) | Yes | JSON sysex file ops (`storage/smsysex.cpp`) |
| Open a song file you wrote | No | Load Song UI is button-only; NEXT_SONG only works while playing |
| Save the song | **No** | SAVE is button-only (`view.cpp:229`); there is no command or sysex for it |
| Change views (song/clip/arranger/keyboard/automation/performance) | No | Buttons only |
| Swing, sync scaling, metronome | No | Buttons only (`view.cpp:166-168`, `:332`) |
| Settings menu / community features | No live control | Buttons only. You could edit `SETTINGS/CommunityFeatures.XML` over sysex file-write; it is read at boot **(inferred)** |
| Delete/clone/create clips, edit steps | No | Pads only |
| Stem export | No | SAVE + RECORD only (`session_view.cpp:416`) |

