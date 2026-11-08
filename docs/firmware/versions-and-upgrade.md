# Deluge community firmware: versions, compatibility, upgrade

Researched 2026-11-08 against `/Users/alexandereversbusch/dev/deluge/DelugeFirmware` (read-only, git objects only) and `gh release view` / `gh issue list` on `SynthstromAudible/DelugeFirmware`. Anything not backed by a command or file is marked **inferred**.

## 1. What "1.1.1-DEV-9FBD773A" means

- `9fbd773a` is a real commit, and it is exactly the `release_1_1_1` tag:
  - `git cat-file -t 9fbd773a` → `commit`
  - `git log -1 9fbd773a` → `9fbd773ac590… Thu Aug 8 2024 — Merge pull request #2394 from seangoodvibes/Update-111-change-log`
  - `git log -1 --format=%h release_1_1_1` → `9fbd773a`
- The string is built by CMake (`release_1_1_1:CMakeLists.txt:15-61`): for any `RELEASE_TYPE` other than `release`, `BUILD_VERSION_STRING = "${PROJECT_VERSION}-${RELEASE_TYPE}-${GIT_COMMIT_SHORT}"` (line 60), where `PROJECT_VERSION` is `1.1.1` (line 8) and the hash is `git rev-parse --short HEAD`. A true `release` type build shows `c1.1.1` instead (line 56). A `-dirty` suffix is added if the tree had local changes (lines 65-69); yours has none.
- The 1.1.1-era CI build workflow defaults `build-tag` to `dev` (`release_1_1_1:.github/workflows/build.yml:13`). **Inferred:** the official `deluge-community-release-1_1_1.zip` asset (864,087 bytes, `gh release view release_1_1_1`) was built with that default, which is why an official 1.1.1 shows `1.1.1-dev-9fbd773a` (the display upper-cases it). Either way: your unit runs the exact 1.1.1 release source, not a random dev branch.

## 2. Release timeline

| Version | Tag / commit | Published | Notes source |
|---|---|---|---|
| 1.1.1 "Beethoven" | `release_1_1_1` / `9fbd773a` | 2024-08-27 | bugfix on 1.1.0 |
| 1.2.0 "Chopin" | `v1.2.0` / `1c39a9f4` | 2024-12-26 | big feature release |
| 1.2.1 "Chopin" | `release_1_2_1` / `c23bc2fe` | 2025-05-12 | one bugfix (audio clicks when recording / scrolling) |
| 1.3.0 "Derbyshire" | `v1.3.0` / `156500e7` | 2026-11-04 | "biggest release yet" |

(`gh release list -R SynthstromAudible/DelugeFirmware`; `release_1_2_0` has no GitHub release, the 1.2.0 release is on tag `v1.2.0`.)

## 3. What changed, for a performer and for computer control

### 1.1.1 → 1.2.0 (from `gh release view v1.2.0`)
Removed / changed behavior (the part that can bite you on stage):
- **MPE zone auto-learn removed**; MPE must be configured in the menu.
- **MIDI LOOPBACK removed.**
- **Pink Grid Mode removed**; Performance View from Song Grid View is now the KEYBOARD button.
- New-clip creation in Grid View: turn SELECT before releasing the pad to choose type (default set in `SETTINGS > DEFAULTS > UI > CLIP TYPE`).
- PLAY in Arranger with cross-screen auto-scroll now starts from the current scroll position.
- Toggle menus flip ON/OFF by pressing SELECT without entering them.
- Clip max zoom no longer capped at clip length.

New: multi-track/stem audio export, velocity automation and velocity view, DX7 engine (behind a community-features toggle), compressor blend, filters with FM, audio clips recording from a specific track, synced LFO2, custom scales (`LEARN+SCALE`), Active Scales menu, tempo automation in Arranger, chord keyboards, clip naming, grid macros, grid loop pads, metronome during count-in.

1.2.1 adds only the click fix above.

### 1.2.1 → 1.3.0 (from `gh release view v1.3.0`, full list at delugecommunity.com/changelogs/changelog)
- Sound: LFO 3/4, Envelopes 3/4, Warble LFO, unipolar/bipolar cables, Warbler, Dimension, reworked Grain, Digital Reverb, LPF on MI reverb; reworked sample loading/caching ("performance should be hugely improved over 1.2.1").
- Sequencing: Arp 2.0; probability, iteration and fill now independent; note/row editor menus; randomizer submenu; save/load patterns and MIDI-file to pattern.
- UI: horizontal OLED menus; tempo automation recording in Arranger.
- MIDI/CV: much more stable clock (gate/USB/DIN); MIDI device definition files to name CCs; interpolated CC/CV automation.

### Computer control
- **USB file access over SysEx (smsysex / vuefinder web app) is new in 1.3.0.** Added by `7759705a` "Add SysEx protocol for file browsing and transfer… 'vuefinder'" (#2853, 2024-11-11). `git tag --contains 7759705a` lists only `v1.3.0`, its RCs, `beta`, `nightly` — not `v1.2.0` or `release_1_2_1`; `git ls-tree release_1_2_1 src/deluge/storage/` has no smsysex file. So 1.1.1 and 1.2.x cannot do it. Follow-ups in 1.3.0: `189e95ed` (multiple browser windows, #3013), `339c9696` (faster MIDI during sysex loading, #4140), `b93a9cfc` (USB MIDI receive packet loss + chainload corruption, #4633), `e5b7f2c8` (USB MIDI send ring, #4886), `332df8f6` (dbt load-firmware fix on Mac, #4835).
- **MIDI Follow** (`git log -i --grep="midi follow" release_1_1_1..v1.3.0`):
  - `0d79ad6f` (#3257) reworked Follow CC assignments to cover all automatable params; `98e95fd9` removed Volume Post Reverb Send from Follow.
  - `0b70de9b` (#4526, 2026-06-15) Follow control for specific tracks, and **moved Follow settings out of internal flash into `SETTINGS/MIDIFollow.XML`** on the card.
  - `d9f65554` (#4758) feedback can go to both track and regular channel.
  - `59936c42` (#4693, 2026-10-12, in `v1.3.0`): migration that reads the old flash Follow settings once when upgrading from c1.1/c1.2 and writes them to `MIDIFollow.XML`. Its commit message: without it "every follow channel at MIDI_CHANNEL_NONE… MIDI keyboards stop playing anything", and "the first settings write on 1.3 destroys the old values" (flash bytes 126-145 are zeroed). Gate constants at `v1.3.0:src/deluge/storage/flash_storage.cpp:64-67`.
  - Fixes for Follow not reading the MIDI device (`9a3cd9e5`), wrong audio-track MIDI (`c8a9dc6f`), device assignment not persisting (#4757, closed).
  - Templates for Melbourne Instruments ROTO-CONTROL (`70e53ac2`, `72974004`).

## 4. Song / preset file compatibility

How the gate works (same logic in both versions):
- On load, if a file's `earliestCompatibleFirmware` is newer than the running firmware, loading stops with `FILE_FIRMWARE_VERSION_TOO_NEW` (`release_1_1_1:src/deluge/storage/storage_manager.cpp:1228-1235`; `v1.3.0:src/deluge/storage/Deserializer.cpp:864-872`). Missing tag = "old firmware so is ok".
- 1.3.0 still stamps songs, synth/kit presets and kit rows with `earliestCompatibleFirmware="4.1.0-alpha"` (an old official-firmware version) (`v1.3.0:src/deluge/model/song/song.cpp:1169`, `model/output.cpp:248`, `processing/sound/sound_drum.cpp:123`). `firmwareVersion` is written as the short string, e.g. `c1.3.0`.
- Songs are still XML: `writeJsonFlag = false` (`v1.3.0:src/deluge/storage/storage_manager.cpp:71`).

**Can a song saved on 1.3.0 load on 1.1.1?** It will open (the 4.1.0-alpha gate passes), but **notes are lost**:
- 1.3.0 writes note data under the tag `noteDataWithSplitProb` (`v1.3.0:src/deluge/model/note/note_row.cpp:3591`), introduced by `655127d6` (custom iterance, #2751, 2024-10-17).
- 1.1.1 only understands `noteData` and `noteDataWithLift` (`release_1_1_1:src/deluge/model/note/note_row.cpp:3083, 3175`); any other tag falls through to `exitTag()` (line 3189) and is skipped. 1.2.1 is the same (`release_1_2_1:…/note_row.cpp:3249, 3341`).
- **Inferred from that code (not run on hardware):** a 1.3.0-saved song on 1.1.1 or 1.2.x loads with empty synth/kit/MIDI clips, and any 1.3-only settings (LFO 3/4, new FX, Arp 2.0) are silently dropped as unknown tags. Saving it again on 1.1.1 makes that loss permanent. Treat 1.3.0 saves as one-way.

**Does 1.3.0 rewrite old songs on load?** No evidence it writes on load; files are written by the save UIs (`v1.3.0:src/deluge/gui/ui/save/save_song_ui.cpp:459-480`). **Inferred:** an old song on the card stays readable by 1.1.1 until you save over it on 1.3.0. On load, 1.3.0 applies version-gated conversions in memory, e.g. turns filters off in FM patches older than c1.2.0 (`v1.3.0:src/deluge/processing/sound/sound.cpp:3262`), still reads `noteDataWithLift` for older songs (`note_row.cpp:3522`). Issue #4890 (old "1 of 2" iteration notes loading as FIRST/LAST in the 1.3 beta) was closed 2026-10-07, before the release.

Rule: use **Save As** (new name) on 1.3.0 for anything you might need on 1.1.1, and back up the whole card first.

## 5. Upgrade steps

Source: the official release `v1.3.0`, asset `v1.3.0.zip` (1,174,373 bytes) on github.com/SynthstromAudible/DelugeFirmware/releases/tag/v1.3.0 (also linked from delugecommunity.com/downloads). The zip contains `README.txt`, the `.bin` firmware file(s) and an `.elf` (`v1.3.0:.github/workflows/release-build.yml:99`); the separate `deluge-c1_3_0_here_for_debugging_only.elf` asset is not for flashing. **Inferred:** if the zip has separate OLED and 7-segment `.bin` files, use the one for your screen type.

Procedure, from the README the release pipeline ships (`v1.3.0:.github/workflows/publish.yml:56-83`):
1. Back up the entire SD card to a computer.
2. Read the official update guide (github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide), especially about updating the **bootloader** first if you never have; the README warns an old bootloader risks "rendering your Deluge inoperable". (Bootloader details are not in the repo; not verified here.)
3. Copy the `.bin` to the **top level** of the SD card. Remove any other `.bin` files there, or the Deluge cannot tell which to use.
4. Power off, insert the card.
5. Hold **SHIFT** and power on; release once the update starts.
6. Confirm: `SETTINGS > FIRMWARE VERSION` (`v1.3.0:src/deluge/gui/ui/menus.cpp:1048`) should read `c1.3.0` (release builds use the `c<version>` form, `CMakeLists.txt` line 56 logic). The firmware does not expose a bootloader version; **inferred:** check that per the wiki guide.
7. Right after first boot, check MIDI Follow channels in the MIDI settings menu and that your keyboard plays a track, before touching other settings. Confirm `SETTINGS/MIDIFollow.XML` now exists on the card.

## 6. Rollback

Same procedure with `deluge-community-release-1_1_1.zip` from the `release_1_1_1` release: back up card, one `.bin` on the card root, SHIFT + power on, confirm `1.1.1-DEV-9FBD773A` (or the matching string) in Firmware Version.

What does not roll back cleanly:
- Songs/presets saved on 1.3.0 (section 4): notes missing on 1.1.1. Restore the pre-upgrade card backup instead.
- **Inferred from `59936c42`:** once 1.3.0 writes settings, the flash block 1.1.1 reads its MIDI Follow channels from is zeroed, so after rollback Follow channels will need re-entering by hand. Note them down before upgrading.
- Other flash settings added in 1.3 (e.g. screensaver at byte 197, `flash_storage.cpp:860`) are just ignored by 1.1.1 (**inferred**).

## 7. Known risks in 1.3.0 (as of 2026-11-08)

Open, reported on 1.3.0 release or its betas (`gh issue list --search "1.3.0"`):
- #5264 (2026-11-07, 1.3.0 release, OLED): freeze while adjusting the stutter menu, once, no repro steps.
- #5250 (2026-11-05): freeze scrolling audio-clip options, reported on an older 1.3.0-beta; maintainer asked to retest on the release.
- #4899: BPM display ~3% off when slaved to external clock (audio timing is correct, display only), on a 1.3 beta.
- #4800: some community wavetables play octaves too high; maintainer asked for retest.
- Older open items: #3985 (can't delete multiple notes at once in velocity view), #3984 (audio-clip monitoring gain jump), #4454 (brightness).
Closed before release: Performance View broken in RC2 (#5092), USB-A missing in RC settings (#5199), MIDI Follow device assignment not persisting (#4757), iteration migration (#4890).

The release is four days old; a `nightly` (2026-11-08) and `beta` already sit on top of it, so a 1.3.x bugfix is plausible (**inferred**).

## 8. Recommendation: perform on 1.1.1 tonight, upgrade after?

Facts:
- Your firmware is the exact 1.1.1 release source (section 1); nothing about it is a risky dev build.
- 1.3.0 is four days old with an open freeze report on the release build (#5264).
- Upgrading changes stage behavior (MPE auto-learn, MIDI loopback and Pink Grid Mode gone; new clip-creation gesture; Follow settings moved to the card).
- Saves made on 1.3.0 are not usable on 1.1.1 without losing notes (section 4, inferred from code).
- USB file transfer over SysEx needs 1.3.0.

Recommendation (inference from the above): **yes, play tonight on 1.1.1 and do not upgrade before the gig.** After the show: back up the card, write down MIDI Follow channels, upgrade to 1.3.0, check MIDI Follow first, then rehearse your set on 1.3.0 using Save As copies. Keep the 1.1.1 zip and the card backup until you have played at least one rehearsal on 1.3.0 without problems; if a 1.3.1 appears in the meantime, take that instead.

## Alex's rollback plan (only if a release is badly buggy)

1. Before any upgrade: fresh verified card backup (`~/DelugeBackups/sd-<date>`), keep the old firmware zip, write down MIDI Follow channels.
2. On the new firmware, for the first few weeks: "Save As" a new name for any song you change, so the originals stay readable by the old firmware.
3. To go back: flash the old `.bin` (same SHIFT-boot procedure), re-enter MIDI Follow channels, and open the original songs, not the ones re-saved on the new version. Any song only saved on the new version: restore its pre-upgrade copy from the backup.
