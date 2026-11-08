# Deluge on-card file formats (community firmware v1.3.0)

Source of truth: `/Users/alexandereversbusch/dev/deluge/fw-v1.3.0` at tag `v1.3.0`. Citations are
`path:line`, relative to `src/deluge/` unless they start with `src/`. Anything marked **(inferred)** was
reasoned from the code but not run on hardware.

---

## 1. Card layout and naming

| Folder | Holds | Source |
|---|---|---|
| `SONGS/` | Song `.XML` files; may contain subfolders | `gui/ui/load/load_song_ui.cpp:110`, `util/functions.cpp:1323` |
| `SYNTHS/` | Synth presets (`<sound>` root) | `util/functions.cpp:1314` |
| `KITS/` | Kit presets (`<kit>` root) | `util/functions.cpp:1317` |
| `MIDI/` | MIDI-instrument presets (`<midi>` root) | `util/functions.cpp:1320` |
| `SAMPLES/` | Audio. Firmware-created subfolders: `SAMPLES/CLIPS`, `SAMPLES/RECORD`, `SAMPLES/RESAMPLE`, `SAMPLES/EXPORTS` | `storage/audio/audio_file_manager.h:44-47` |
| `SONGS/<SongName>/` | "Collect media" folder for a song's samples (see §5) | `storage/audio/audio_file_manager.cpp:435-479` |
| `PATTERNS/RHYTHMIC/KIT`, `PATTERNS/RHYTHMIC/DRUM`, `PATTERNS/MELODIC` | Saved note patterns | `gui/ui/load/load_pattern_ui.cpp:35-37` |
| `MIDI_DEVICES/DEFINITION` | MIDI device definitions | `gui/ui/load/load_midi_device_definition_ui.cpp:36` |
| `DX7/` | DX7 `.syx` cartridges for the DX7 engine | `gui/ui/browser/dx_browser.cpp:52` |
| Card root | `MIDIDevices.XML`, `MIDIFollow.XML`, `CommunityFeatures.XML`, firmware `.bin` | seen on backup card; writers in `io/midi/midi_device_manager.cpp:459`, `model/settings/runtime_feature_settings.cpp:327` |

Naming rules:
- Browsers list only files ending `.XML` or `.Json`, case-insensitive (`gui/ui/browser/browser.cpp:67`, `:592-603`). Files without an extension are hidden.
- Default names when saving: `SONG…`, `SYNT…`, `KIT…`, `MIDI…` prefixes plus a number (`gui/ui/save/save_instrument_preset_ui.cpp:98-108`; song letter-suffix rule `gui/ui/browser/browser.cpp:757`). Free-form names are fine; the backup card is full of them.
- A song/preset is referred to by **name without extension plus folder path**, e.g. `presetName="0001 Heavy Echo Drums" presetFolder="KITS"`. Matching is case-insensitive on both (`model/instrument/instrument.h:56-66`).
- The serializer always writes XML; JSON writing is compiled off (`storage/storage_manager.cpp:71` `writeJsonFlag = false`). The loader picks the JSON reader only if the filename contains `.Json` (`storage/storage_manager.cpp:740-752`). **Write XML.**

## 2. How the XML is read and written

- Writer: `storage/Serializer.cpp`. Every file starts `<?xml version="1.0" encoding="UTF-8"?>\n` (`storage/storage_manager.cpp:192-194`). Attribute values are written raw between double quotes with **no escaping** (`storage/Serializer.cpp:118-132`).
- Reader: a hand-written streaming tokenizer, not a real XML parser (`storage/Deserializer.cpp`). Consequences:
  - Attributes and child elements are interchangeable: `readNextTagOrAttributeName()` returns either (`storage/Deserializer.cpp:235`). Old files use `<type>sample</type>` children; new ones use `type="sample"` attributes. Both load.
  - `<?...?>` is skipped (`storage/Deserializer.cpp:95`). Comments (`<!-- -->`) and entities (`&amp;`) are not handled anywhere in the file (no code for `!` or `&`) → **don't use comments or entities (inferred: they would be read as garbage tags/values)**.
  - Tag/attribute names and plain values are read into a 256-byte buffer (`kFilenameBufferSize`, `src/definitions_cxx.hpp:183`; truncation at `storage/Deserializer.cpp:108`, `:454`). Long hex blobs (notes, automation) are streamed in fixed-size chunks so they have no length limit.
  - Unknown tags are skipped with `exitTag()` (e.g. `model/song/song.cpp:2116`, `processing/sound/sound.cpp:1313`). Extra tags are harmless; missing ones fall back to defaults.
- Save is crash-safe-ish: a song is written to a temp name, re-opened, size checked, and the first/last bytes compared against `<?xml ...>\n<song\n` and `\n</song>\n` (`gui/ui/save/save_song_ui.cpp:478-480`, `storage/storage_manager.cpp:1013-1083`), then the old file is unlinked.

### Number encodings used throughout
- Plain ints: decimal (`storage/Serializer.cpp:78-84`).
- Params: `"0x"` + 8 hex digits of a signed 32-bit value (`modulation/automation/auto_param.cpp:2005-2014`). The reader also accepts plain decimal (`auto_param.cpp:2051-2060`).
- Hex is read with fixed-width fields by `hexToIntFixedLength` → `hexCharToHalfByte`, which only handles `0-9A-F`: any char ≥ `'A'` becomes `c − 55`, so a lowercase `a` decodes as 42 and corrupts the value (`util/d_stringbuf.cpp:27-34`, `:56-66`). **Notes, params, automation and clipInstances must be UPPERCASE hex.** The firmware writes uppercase (`util/d_stringbuf.cpp:18-25`). (Only the rarely used `readTagOrAttributeValueHexBytes` path, which DX7 patches use, accepts lowercase: `storage/Deserializer.cpp:672-686`.)

## 3. Song XML (`<song>`)

Written by `Song::writeToFile` (`model/song/song.cpp:1158-1425`), read by `Song::readFromFile` (`model/song/song.cpp:1426-2330`). Element order as written:

```
<song firmwareVersion earliestCompatibleFirmware previewNumPads preview
      [inArrangementView | currentTrackInstanceArrangementPos xScrollSongView xZoomSongView]
      arrangementAutoScrollOn xScroll xZoom yScrollSongView yScrollArrangementView
      xScrollArrangementView xZoomArrangementView
      timePerTimerTick timerTickFraction rootNote inputTickMagnitude swingAmount swingInterval
      [tripletsLevel] affectEntire activeModFunction [lastSelectedParam*]
      <global-effectable attrs: modFXType, lpfMode, hpfMode, filterRoute, ...>
      songGridScrollX songGridScrollY sessionLayout>
  <modeNotes><modeNote>0</modeNote>...</modeNotes>          scale, semitones from root
  <reverb roomSize dampening width hpf lpf pan model><compressor .../></reverb>
  <delay/> <sidechain/> <audioCompressor/> ...             global FX (globalEffectable tags)
  <songParams ...>                                         song-level params incl. "tempo"
  <instruments> <sound/> | <kit/> | <midi/> | <cvChannel/> | <audioTrack/> ... </instruments>
  <sections> <section id numRepeats [midiCommandChannel midiCommandNote]/> x24 </sections>
  <sessionClips> <instrumentClip/> | <audioClip/> ... </sessionClips>
  [<arrangementOnlyTracks> clips used only in arranger </arrangementOnlyTracks>]
  [<chordMem>] [<sessionMacros>]
  <scales><userScale/><disabledPresetScales/></scales>
</song>
```

`preview` is the pad-grid thumbnail as RGB hex, 3 bytes per pad (`song.cpp:1171-1188`); the reader ignores it (`song.cpp:1633-1636`), so it can be omitted.

### Tempo, ticks, swing, key
- **Timeline unit is the tick.** One bar (4/4) = `96 << inputTickMagnitude` ticks (`model/song/song.cpp:5791-5793`), so **one quarter note = `24 << inputTickMagnitude` ticks.** The magnitude is per-song. The backup song I checked uses `inputTickMagnitude="6"` → 1536 ticks per quarter, 6144 per bar, and its one-bar clips have `length="6144"`. The firmware default for new songs comes from settings (`model/song/song.cpp:140`, default 2 at `storage/flash_storage.cpp:350`). **Always read `inputTickMagnitude` before reading any position or length.**
- Tempo is stored as a 32.32 fixed-point "samples per timer tick": `timePerTimerTick` = integer part, `timerTickFraction` = fraction × 2³² (`song.cpp:1211-1212`, read `:1673-1683`). BPM = `110250 / (timePerTimerTick.fraction × 2^inputTickMagnitude)` (`model/song/song.h:444-455`). To write tempo B: `t = 110250 / (B × 2^m)`, `timePerTimerTick = floor(t)`, `timerTickFraction = round(frac(t) × 2^32)`. Check: B=120, m=6 → 14 and 1526726656, exactly what the backup song holds. After load the firmware recomputes BPM from these (`song.cpp:2133-2137`).
- `swingAmount`: −49…49, clamped (`song.cpp:1696-1700`). `swingInterval` is a file sync level: internal = file + 1 − magnitude, clamped 1…9 (`song.cpp:5866-5883`), only applied when firmwareVersion ≥ 3.1.0-alpha2 (`song.cpp:2124-2129`). Internal levels: 1 = whole … 9 = 256th (`model/sync.h:22-33`). Every `syncLevel` attribute in synths/arps/LFOs uses the same file encoding (`storage/Serializer.cpp:38-40`).
- `rootNote` is a MIDI note number (C = 0 mod 12); `modeNotes` lists scale degrees in semitones above the root (`song.cpp:1242-1246`, read `:1791-1805`).

### Outputs (`<instruments>`)
Each child is one track: `sound` (synth), `kit`, `midi`, `cvChannel`, `audioTrack` (`song.cpp:2000-2072`). A synth or kit inside a song is the **full preset body inline** plus song-only attributes: `presetName`, `presetFolder`, `defaultVelocity`, `isArmedForRecording`, `activeModFunction`, `colour`, optional `isMutedInArrangement`/`isSoloingInArrangement`, and `clipInstances` (`model/instrument/instrument.cpp:70-86`, `model/output.cpp:255-310`). The song does not reference the `.XML` preset on disk; it carries its own copy.

### Clips
`<instrumentClip>` attributes (`model/clip/instrument_clip.cpp:2327-2395`, `model/clip/clip.cpp:660-690`): `clipName`, `inKeyMode`, `yScroll`, `instrumentPresetName` + `instrumentPresetFolder` (synth/kit) or `midiChannel` / `cvChannel`, `isPlaying`, `isSoloing`, `isArmedForRecording`, `length` (loop length in ticks), `colourOffset`, `section`, optional `sequenceDirection`, `launchStyle`, plus keyboard-view attributes. Children: `arpeggiator`, `kitParams` (kit) or `soundParams` (synth), expression params, `columnControls`, `noteRows`.

The clip finds its track by matching `instrumentPresetName`/`instrumentPresetFolder` against the `presetName`/`presetFolder` of an entry in `<instruments>` (`instrument_clip.cpp:3003-3017`, `:3902-3919`). **No match = `FILE_CORRUPTED`, so the song fails to load** (`instrument_clip.cpp:3916-3918`).

### Note rows and the note hex format
`<noteRow>` attributes (`model/note/note_row.cpp:3564-3650`):
- synth/MIDI/CV rows: `y` = MIDI note number (`model/note/note_row.h:117`). Rows must be in **ascending, unique `y`**: the reader forces each `y` ≥ previous + 1 (`note_row.cpp:3551-3552`).
- kit rows: `drumIndex` = index into the kit's `<soundSources>` list (0-based, file order), plus `colourOffset`, optional `soundParams` (per-row overrides), `bendRange`.
- optional `muted`, `length` (independent row length), `sequenceDirection`.
- notes: `noteDataWithSplitProb="0x…"`.

**`noteDataWithSplitProb`** (written by 1.3.0, `note_row.cpp:3586-3619`; read at `:3533-3536`, `:3407-3416`): `0x` followed by one **28-hex-char record per note**, no separators:

| chars | field | values |
|---|---|---|
| 0-7 | `pos` | tick offset from clip start |
| 8-15 | `length` | ticks, ≥1 |
| 16-17 | velocity | 1-127 (0 or >127 → 64) |
| 18-19 | lift (note-off velocity) | 1-127 (0 or >127 → 64) |
| 20-21 | probability | 20 = always (`kNumProbabilityValues`, `src/definitions_cxx.hpp:709`, and the default for legacy notes at `note_row.cpp:3345`); lower values mean less likely, **5 % per step (inferred)**; bit 7 (0x80) = "based on a previous note" (`model/note/note.h:63`). The reader accepts 0-20 and 128-147 (`note_row.cpp:3494`) |
| 22-25 | iterance | high byte = divisor 1-8, low byte = bitmask of which repeats play; `0000` = off, `0001` = first only, `0002` = last only (`model/iterance/iterance.cpp:58-70`, `src/definitions_cxx.hpp:713-719`) |
| 26-27 | fill | 0 off, 1 not-fill, 2 fill (`src/definitions_cxx.hpp:727-731`) |

Example, a quarter note at the start of a clip with magnitude 6 (1536 ticks), velocity 100, default everything else: `0000000000000600644014000000`.

Reader rules (`note_row.cpp:3487-3515`): notes must be **sorted by pos and must not overlap**; a note whose `pos` is less than the previous note's `pos + length` is **dropped silently**. Invalid probability resets to 20 and invalid fill resets to off. Iterance garbage resets to off. Reading 1.3.0 does not check that notes fall inside the clip length **(inferred: notes past `length` simply never play)**.

Older note formats still read by 1.3.0:
- `noteData`: 20 chars, `pos8 len8 vel2 prob2` (V1.4 to 3.1, `note_row.cpp:3359-3361`).
- `noteDataWithLift`: 22 chars, `pos8 len8 vel2 lift2 prob2`. Here the probability byte also packed fill (0 = fill, 128 = not-fill) and iterance presets (21…57) (`note_row.cpp:3422-3445`). **Only accepted when the file's firmwareVersion < c1.3.0** (`note_row.cpp:3522-3526`). This is what the user's c1.1.1 card files contain.

> **The `firmwareVersion` you declare decides which note tag 1.3.0 reads.** `firmwareVersion="c1.3.0"` with `noteDataWithLift` loads with **zero notes, and nothing tells you**. `firmwareVersion="c1.1.1"` with `noteDataWithLift` loads on both 1.1.1 and 1.3.0. `noteDataWithSplitProb` is read regardless of version, but only firmware ≥ 1.3.0 knows it.
- `noteDataWithIteranceAndFill`: 26 chars, a 1.3 nightly format (`note_row.cpp:3527-3531`).
- `<notes><note pos length velocity/></notes>`: pre-V1.4 XML children (`note_row.cpp:3296-3356`).

### Audio tracks and audio clips
- `<audioTrack name mode inputChannel outputRecordingIndex …>` plus the Output attributes (`clipInstances`, `colour` …) and global-effectable FX (`processing/audio_output.cpp:306-325`). `outputRecordingIndex` = index into `<instruments>`, −1 = none. On load it is only used when `inputChannel` is the specific-track option, and out-of-range indices become "none" (`song.cpp:2267-2275`).
- `<audioClip clipName trackName filePath startSamplePos endSamplePos pitchSpeedIndependent [linearInterpolation] [reversed] attack priority [transpose cents] overdubsShouldCloneAudioTrack …>` + the common clip attributes, and a `<params>` child with the clip's FX params (`model/clip/audio_clip.cpp:1059-1109`). The clip binds to its track by `trackName` = the `<audioTrack name>`; no match = `FILE_CORRUPTED` (`audio_clip.cpp:1224-1233`). `filePath` is card-relative like `fileName` (§5).
- MIDI-instrument clip CC/automation data (`midiParams`, `instrument_clip.cpp:2401`, read `:2824`) is not covered here.

### Arranger: sections and clip instances
- `<sections>` has one `<section id="0..23" numRepeats="…"/>` per section, optionally with a MIDI launch note (`song.cpp:1296-1320`, read `:1936-1990`). `kMaxNumSections = 24` in 1.3.0 (`src/definitions_cxx.hpp:450`); it was 12 in 1.1.1 and 1.2.0 (`git show v1.2.0:src/definitions_cxx.hpp`). A clip's `section` attribute is clamped to 0…23 (`model/clip/clip.cpp:716-719`).
- Arranger placement lives on each **output**, not on clips: `clipInstances="0x…"` with **24 hex chars per instance**: `pos8 length8 clipCode8` (`model/output.cpp:265-306`, read `:353-414`). `clipCode` = index into `<sessionClips>`; set bit 31 to index `<arrangementOnlyTracks>` instead; `FFFFFFFF` = empty instance. Instances must be ascending and non-overlapping, otherwise they're skipped (`output.cpp:398-403`). An instance pointing at another track's clip, or at an index out of range, is dropped (`song.cpp:2232-2262`). Each arrangement-only clip must be used by exactly one instance, otherwise it's deleted on load (`song.cpp:2297-2316`).

### Global FX and song params
- `reverb`: `roomSize`, `dampening`, `width`, `hpf`, `lpf` are floats × 2³¹ as decimal ints, `pan`, `model` (0 = freeverb is the default for files missing it) (`song.cpp:1249-1280`, `:1446-1527`).
- `delay`, `sidechain`, `audioCompressor`, filter modes, mod FX type: shared `GlobalEffectable` code (`model/global_effectable/global_effectable.cpp:791-880`).
- `<songParams>` holds master params as `0x` values with optional automation: `volume`, `pan`, `reverbAmount`, `modFXDepth/Rate`, `lpfMorph`, `hpfMorph`, `tempo`, delay/LPF/HPF sub-tags (`global_effectable.cpp:811-880`).

### Automation encoding (any `0x` param)
`"0x" + current8` followed, if automated, by repeated `value8 pos8` pairs where bit 31 of `pos` = interpolate to next node (`modulation/automation/auto_param.cpp:2005-2030`). Nodes must be strictly ascending in `pos`. Nodes at or beyond the clip/row length are dropped (`auto_param.cpp:2097-2125`).

## 4. Synth (`<sound>`) and kit (`<kit>`) presets

### Synth preset
Root `<sound firmwareVersion earliestCompatibleFirmware …>` (`processing/sound/sound_drum.cpp:119-129` for the drum-as-synth path; `Output::writeToFile` `model/output.cpp:243-259` for presets). Body from `Sound::writeToFile` (`processing/sound/sound.cpp:4173-4300`):

```
<sound polyphonic="poly|mono|legato|choke|auto" voicePriority mode="subtractive|fm|ringmod"
       [transpose cents] <modFX/filter attrs> maxVoices>
  <osc1 .../> <osc2 .../>
  <lfo1 type syncLevel syncType/> … <lfo4/>              lfo3/lfo4 new in 1.3
  [<modulator1/> <modulator2/>]                           FM only
  <unison num detune spread/>
  <defaultParams …0x attrs…>
     <envelope1..4 attack decay sustain release/>         envelope3/4 new in 1.3
     <patchCables><patchCable source destination polarity amount/>…</patchCables>
     <equalizer/> …
  </defaultParams>
  <arpeggiator …/>
  <modKnobs> 16 × <modKnob controlsParam [patchAmountFromSource]/> </modKnobs>
  <midiOutput channel noteForDrum/>
  <delay/> <sidechain/> <audioCompressor/> …
</sound>
```

Oscillators (`sound.cpp:3629-3720`, read `:3353-3470`):
- Synth oscillator: `type` (e.g. `sine`, `triangle`, `square`, `saw`, `analogSaw`, `wavetable`, `sample`, …), `transpose`, `cents`, `retrigPhase`, `oscillatorSync` on osc2. In FM mode there is no `type`.
- Sample oscillator: `type="sample" loopMode reversed timeStretchEnable timeStretchAmount [linearInterpolation]` with either a single `fileName="SAMPLES/…" [transpose cents]` plus `<zone startSamplePos endSamplePos [startLoopPos endLoopPos]/>`, or a `<sampleRanges>` list of `<sampleRange rangeTopNote fileName…><zone/></sampleRange>` (the last range has no `rangeTopNote`). Positions are sample frames.
- DX7 engine: `dx7patch` (hex bytes), `dx7randomdetune`, `dx7enginemode` (`sound.cpp:3398-3420`).

`defaultParams` names (`sound.cpp:4065-4171`): `oscAVolume`, `oscBVolume`, `oscAPulseWidth`, `oscBPulseWidth`, `oscA/BWavetablePosition`, `noiseVolume`, `volume`, `pan`, `lpfFrequency`, `lpfResonance`, `hpfFrequency`, `hpfResonance`, `lfo1Rate…lfo4Rate`, `modulator1/2Amount`, `modulator1/2Feedback`, `carrier1/2Feedback`, `pitchAdjust` and per-osc pitch adjusts, `modFXRate`, `modFXDepth`, `delayRate`, `delayFeedback`, `reverbAmount`, `arpeggiatorRate`, `portamento`, `compressorShape`, `lpfMorph`, `hpfMorph`, `waveFold`, plus the mod-controllable set (`bitCrush`, `sampleRateReduction`, `stutterRate`, `modFXOffset`, `modFXFeedback`, `compressorThreshold`, EQ).

### Param value scale (the `0x…` numbers)
Params are signed 32-bit, so `0x80000000` = minimum and `0x7FFFFFFF` = maximum:
- **Standard 0-50 knob/menu value** `v`: `v=0 → 0x80000000`, `v=50 → 0x7FFFFFFF`, otherwise `v × 85899345 − 2³¹` (`gui/menu_item/value_scaling.cpp:22-33`). So `0x00000000` = 25 (middle), and each step is `0x051EB851`. Reverse: `((x + 2³¹) × 50 + 2³¹) >> 32` (`value_scaling.cpp:6-8`). Example from the card: `volume="0x4CCCCCA8"` → 40, **assuming volume uses the standard menu class (inferred: I didn't trace which menu item class each param uses)**.
- **Pan**: −32…+32 relative, `0x00000000` = centre (`value_scaling.cpp:14-16`, `:47-57`).
- **Pulse width and compressor params** use half precision: 0…50 maps to 0…`0x7FFFFFFF` (`value_scaling.cpp:35-45`).
- **Patch-cable `amount`**: ±`0x40000000` = ±50.00 (display ×100 internally, `gui/menu_item/patch_cable_strength.cpp:206`, `src/definitions_cxx.hpp:339`).
- Internally a mod knob spans −64…+64 positions = `knobPos << 25` (`modulation/params/param_collection.cpp:55-68`). The menu numbers above are what the user sees.
- These are positions, not physical units: how `lpfFrequency` maps to Hz is done in the DSP code and not covered here.

### Kit preset
`Kit::writeDataToFile` (`model/instrument/kit.cpp:98-244`), reader `kit.cpp:255-330`:
```
<kit firmwareVersion earliestCompatibleFirmware <global-effectable attrs>>
  <defaultParams> kit-level volume/pan/FX params + <delay/> <lpf/> <hpf/> <equalizer/> </defaultParams>
  <delay/> <sidechain/> <audioCompressor/> …
  <soundSources>
     <sound name="KICK" path="…" …full Sound body as above…/>    per drum (SoundDrum)
     <midiOutput …/> | <gateOutput …/>                            non-audio drums
  </soundSources>
  <selectedDrumIndex>n</selectedDrumIndex>
</kit>
```
Drum entries may also be tagged `sample` or `synth` (legacy aliases, `kit.cpp:265`). The order of `<soundSources>` is what `drumIndex` in a song's kit note rows refers to. **Saving a kit preset from the device only writes drums that have a note row in the song** (`kit.cpp:185-192`).

## 5. Sample references
- `fileName` is a card-root-relative path, normally `SAMPLES/...`, read verbatim (`sound.cpp:3446-3456`). Case-insensitive on FAT **(inferred from FatFS)**.
- Lookup order when a song loads: try `SONGS/<SongName>/` (the "collect media" folder), first by the long name (path after `SAMPLES/` with `/` → `_`), then by bare filename, then the literal path (`storage/audio/audio_file_manager.cpp:656-760`, alternate dir set at `gui/ui/load/load_song_ui.cpp:430`). Presets do the same against a folder named after the preset (`model/instrument/instrument.cpp:175-182`).
- Hard limits: 0-byte audio file → `FILE_CORRUPTED`; > 1 GB (`kMaxFileSize = 0x40000000`) → `FILE_TOO_BIG` (`audio_file_manager.cpp:763-773`, `src/definitions_cxx.hpp:856`). A missing file → `FILE_UNREADABLE` for that sample (`audio_file_manager.cpp:755-757`) **(inferred: the rest of the song still loads; not traced through the UI)**.

## 6. Versions and compatibility

- Every song and preset root carries `firmwareVersion` (the writer's version, `"c1.3.0"` for this build: `storage/Serializer.cpp:42-44`, `version/CMakeLists.txt:24`) and `earliestCompatibleFirmware` (hard-coded `"4.1.0-alpha"` for songs/presets: `model/song/song.cpp:1169`, `model/output.cpp:248`, `processing/sound/sound_drum.cpp:123`).
- Version compare (`util/firmware_version.h.in`, `util/firmware_version.cpp`): a leading `c` = community. Type is compared before the number, so **every community version is newer than every official one** (`c1.1.1` > `4.1.4`). A string that doesn't parse becomes type UNKNOWN (255) = newer than everything.
- `firmwareVersion` matters for loading: it sets a global `song_firmware_version` that triggers ~20 legacy conversions (`grep song_firmware_version`): arp mode split before c1.1.0 (`modulation/arpeggiator.cpp:1753`), FM filter reset before c1.2.0 (`processing/sound/sound.cpp:3262`), and the swing/sync-level remap before 3.1.0 (`song.cpp:2124`). **If `firmwareVersion` is missing, the version resets to official 0.0.0** (`storage/Deserializer.cpp:62`), so every old-file conversion runs, and with 1.3.0 a `noteDataWithLift` row would still load. A hand-written file should declare `firmwareVersion="c1.3.0"`.
- `earliestCompatibleFirmware` refusal ("Your firmware version is too old to open this file", `gui/l10n/g_english.cpp:29`): a synth or kit returns `FILE_FIRMWARE_VERSION_TOO_NEW` when the value > current (`storage/Deserializer.cpp:865-871`, propagated at `processing/sound/sound.cpp:1309-1312`, `model/instrument/kit.cpp:321-324`). **For songs, when it is an attribute on `<song>` (the modern layout), the return value is ignored** (`model/song/song.cpp:1629-1632`), and the same is true in v1.2.0 (`git show v1.2.0:src/deluge/model/song/song.cpp`, line 1505). The helper does call `closeWriter()` before returning TOO_NEW (`storage/Deserializer.cpp:869`), so what an over-new song actually does to the rest of the load is **not examined**. Since 1.3.0 writes `4.1.0-alpha`, the check never fires for 1.3.0 files on older firmware; they load with whatever that firmware understands. Always write `earliestCompatibleFirmware="4.1.0-alpha"`. An **unparseable** version string becomes type UNKNOWN (255), which ranks above the current version, so a preset with a typo there is refused (`util/firmware_version.cpp`, parse fallback).
- **A song saved by 1.3.0 loads on 1.1.x/1.2.x with no notes (inferred, not run on hardware).** 1.3.0 writes only `noteDataWithSplitProb` (`note_row.cpp:3590`). v1.2.0 and the 1.1.1 bump commit `71287c39` read only `noteData` and `noteDataWithLift` (`git show v1.2.0:src/deluge/model/note/note_row.cpp` lines 3249, 3341), so the new tag gets skipped as unknown. The beta-only compatibility write of `noteDataWithLift` was deleted before release in commit `14366c40` ("1.3 songs therefore cannot be loaded with previous firmwares").
- The user's card was written by c1.1.1 (46 files say `firmwareVersion="c1.1.1"`, and the card has `deluge-c1_1_1.bin`), along with older official 3.0.0 to 4.1.4-alpha files. **His device is probably on 1.1.1 (inferred). Files for it should use `noteDataWithLift` (22 chars) and avoid 1.3-only features, or he should upgrade first.**

File-affecting changes between 1.1.1 and 1.3.0. I diffed the string literals at `write…("…")` call sites between commit `71287c39` (1.1.1 bump, 2024-07-04), `v1.2.0` and `v1.3.0`, then checked each tag with `git grep` at all three. Tags that only show up later were added there:
| Change | First in |
|---|---|
| `sessionMacros`, `scales/userScale/disabledPresetScales`, `columnControls`, `clipName`, `compBlend`, `tempo` song param, DX7 `dx7patch` | 1.2.0 |
| `noteDataWithSplitProb` (custom iterance, split probability/fill) replaces `noteDataWithLift` for writing | 1.3.0 |
| `lfo3`/`lfo4`, `envelope3`/`envelope4`, drum `midiOutput noteForDrum`, `kitArp`, `stutter` tags | 1.3.0 |
| Sections 12 → 24 (`kMaxNumSections`) | 1.3.0 (12 in v1.2.0) |
| Arp locked-probability tag spelling fixed (`locke…` → `locked…`, old spelling still read) | commit `a5b4d3bc`, in 1.3.0 |
| Audio clip names saved | commit `2506643f`, 1.3.0 |
Older firmware skips the tags it doesn't know **(inferred from the skip-unknown pattern)**: extra LFOs/envelopes vanish and sections ≥ 12 get clamped (`clip.cpp:716-719` pattern).

## 7. Writing a file the Deluge will load: checklist

1. Start with `<?xml version="1.0" encoding="UTF-8"?>`. Root `<song>`, `<sound>` or `<kit>`, with `earliestCompatibleFirmware="4.1.0-alpha"` and a `firmwareVersion` that **agrees with the note tag you use**: `c1.3.0` + `noteDataWithSplitProb` (needs 1.3.0), or `c1.1.1` + `noteDataWithLift` (loads on 1.1.1 and 1.3.0).
2. Plain ASCII in names: no `&`, `<`, `"`, comments or entities. Keep names/values under 255 chars.
3. Song: every clip's `instrumentPresetName` + `instrumentPresetFolder` must match a `presetName` + `presetFolder` in `<instruments>`, or the load fails with corrupted-file.
4. Song tempo: compute `timePerTimerTick`/`timerTickFraction` from BPM *and* `inputTickMagnitude` (§3). Positions and lengths are in ticks at that magnitude.
5. Notes: hex records exactly 28 chars (1.3.0) or 22 chars (≤1.2), **UPPERCASE only**, sorted, non-overlapping, length ≥ 1, velocity 1-127. Synth rows in ascending `y`. Kit rows' `drumIndex` < number of `soundSources`.
6. Kit: each `<sound>` drum needs a full Sound body (osc1/osc2 + `defaultParams`), or the load fails with "param manager missing" `FILE_CORRUPTED` (`storage/storage_manager.cpp:390-405`). **(inferred: a drum with no `defaultParams` never creates a ParamManager.)** Safest route: copy an existing drum block and edit it.
7. Samples: paths start `SAMPLES/` and must exist and be non-empty, at most 1 GB.
8. Params: `0x` + exactly 8 UPPERCASE hex digits, using the §4 scale.
9. Arranger: `clipInstances` in 24-char records, ascending and non-overlapping, indices valid.
10. Easiest safe path: take a file the device saved, change values in place, and keep the structure.

## 8. Sanity check against the backup card (shapes only)

Read-only `python3 -I` with `xml.etree` over `/Users/alexandereversbusch/DelugeBackups/sd-2026-11-08`:
- **Song** (`SONGS/`, c1.1.1, 66 KB): `<song>` root with the attributes in §3. `timePerTimerTick=14`, `timerTickFraction=1526726656`, `inputTickMagnitude=6` (= 120 BPM by the §3 formula). Children: `modeNotes, reverb, delay, sidechain, audioCompressor, songParams, instruments, sections, sessionClips`. Two instruments (a kit with `presetFolder="KITS"`, a synth in a nested `SYNTHS/...` folder), 12 sections, 2 clips with `length="6144"` (one bar at magnitude 6). Each clip's `instrumentPresetName/Folder` matches an instrument, as required. Note rows use `noteDataWithLift` with 22-char records (e.g. `pos=0, length=0x180`: a 16th note at 1536 ticks per quarter). Kit rows carry `drumIndex` and `colourOffset`; synth rows carry `y`.
- **Kit** (`KITS/`, c1.1.1): `<kit>` → `defaultParams` (with `delay/lpf/hpf/equalizer`), `delay`, `sidechain`, `audioCompressor`, `soundSources` (21 `<sound name path …>` drums, each with `osc1 type="sample" fileName="SAMPLES/..."`, `defaultParams`, `arpeggiator`, `modKnobs`), `selectedDrumIndex`. Matches §4.
- **Synth** (`SYNTHS/`, c1.1.1): `<sound mode="subtractive" polyphonic="poly" maxVoices="8" …>` → `osc1/osc2` (`type`, `transpose`, `cents`, `retrigPhase`), `lfo1/lfo2`, `unison`, `defaultParams` (with `envelope1/2`, `patchCables`, `equalizer`), `arpeggiator`, 16 `modKnob`, FX blocks. Param values like `volume="0x4CCCCCA8"` (40 of 50) and `pan="0x00000000"` (centre).
- **Old official file** (`SYNTHS/`, 3.0.0-alpha, 611 lines): `<firmwareVersion>` and `<earliestCompatibleFirmware>` are **sibling elements before `<sound>`**, and all fields are child elements. That's the layout `XMLDeserializer::openXMLFile` checks before the root tag (`storage/Deserializer.cpp:831-855`).
- Firmware versions across the card: `3.0.0` ×25, `3.1.5` ×41, `4.0.1` ×14, `4.1.3` ×67, `4.1.4-alpha` ×62, `c1.1.1` ×46.
