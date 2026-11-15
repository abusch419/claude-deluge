# Files on the SD card

Plain English: everything lives on the SD card as folders of XML files plus WAV samples. Songs reference presets and samples by path, so moving or renaming a sample breaks songs that use it. Byte-level formats (song/kit/synth XML, note hex, param encoding, safe-writing checklist): `../firmware/file-formats.md`.

Rule: agents never write, move, rename or delete anything on the card or the backups (`~/DelugeBackups/sd-2026-11-08`, `~/dev/deluge/card-backups/2026-11-09`; both exist) without Alex's yes for that exact action. Reading the backup is fine.

## Folders (1.3.0)
| Path | What | Since |
|---|---|---|
| `SONGS/` | song XML; Alex's agent-made songs go in `SONGS/CLAUDE/` named `YYYY.MM.DD Name` (`CLAUDE.md`) | official |
| `KITS/`, `SYNTHS/` | kit and synth presets (named presets since official 3.0) | official |
| `MIDI/` | MIDI instrument presets | c1.1 [cl] |
| `SAMPLES/` | WAVs; `SAMPLES/RESAMPLE/` resamples; `SAMPLES/RECORD/` recordings [src: storage/audio/audio_file_manager.h:45-46] | official |
| `SAMPLES/EXPORTS/<SONG>/<CLIPS|TRACKS|DRUMS>NN/` | audio export / stems | c1.2 [doc: audio_export.mdx] |
| `PATTERNS/MELODIC`, `PATTERNS/RHYTHMIC/KIT`, `PATTERNS/RHYTHMIC/DRUM` | saved patterns (auto-created) | c1.3 [doc: save_load_patterns.mdx] |
| `SETTINGS/` | `CommunityFeatures.XML`, `MIDIDevices.XML`, `MIDIFollow.XML`, `PerformanceView.XML` (moved from card root in c1.3) | c1.3 [cl] |
| `MIDI_DEVICES/DEFINITION/` | MIDI device definition files (CC names) | c1.3 [cl] |
| card root | firmware `.bin` for updating; Synthstrom guidebook PDF | official |
- Alex's backup (taken on 1.1.1) has the settings files at the **root**; 1.3.0 uses `SETTINGS/`. Going back to older firmware means moving them back to the root [cl c1.3].
- Delete old `MIDIFollow.XML` files when moving to 1.3 so it regenerates in the new format [cl c1.3]. Whether Alex did this is unverified.

## Settings files
- `SETTINGS/CommunityFeatures.XML`: community features menu values [cf §5].
- `SETTINGS/MIDIFollow.XML`: MIDI Follow CC map (source of truth for CC numbers on his device) [cl c1.3; ../firmware/midi-usb-sysex.md §3].
- `SETTINGS/MIDIDevices.XML`: per-device settings (thru, relative CC, MPE, clock) [../firmware/midi-usb-sysex.md §6].
- `SETTINGS/PerformanceView.XML`: performance view layout; delete to reset [doc: performance_view.mdx].
- Flash memory (not a file) holds the main Settings menu values; c1.3 Settings > Actions > Reset Settings can reset flash, community features, MIDI Follow, MIDI devices, or factory reset [cl c1.3]. Never trigger these remotely.

## Compatibility
- Community-firmware songs don't load on official firmware [forum: synthstromaudible.github.io via search].
- Songs saved on 1.3.0 don't load on older community builds (v1.3.0 `model/note/note_row.cpp` has no old-format writer; 14366c40 is not in v1.3.0's history).
- One firmware `.bin` covers OLED and 7-seg; very old units may need a bootloader update (logo doesn't animate / static at boot) [forum: GitHub wiki Update-guide via search]. Upgrade/rollback procedure: `../firmware/versions-and-upgrade.md`.

## File-type features
- Pattern files: notes with velocity, probability, lift, iterance, fill; MIDI files convert with `contrib/midi2deluge` [doc: save_load_patterns.mdx].
- DX7 `.syx` patch banks load into the DX7 engine (c1.2) [doc: dx_synth.mdx].
- Export WAVs carry loop-point markers [doc: audio_export.mdx].
- Wavetables are mono WAV/AIFF files used as osc type wavetable (official 4.0) [video: 3tYMxQtrEic for the 4.0 date; guide synth chapter for file rules; src: storage/audio/audio_file.cpp:258-272 Serum `clm ` chunk].
- Over USB (1.3.0 JSON SysEx): list dirs and read files; write only with Alex's yes via `tools/upload.py` (`docs/firmware-notes.md:43-46`).
