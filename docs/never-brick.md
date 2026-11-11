# Never brick the Deluge

Researched 2026-11-10, read-only. Code paths are in `~/dev/deluge/DelugeFirmware` (branch `claude/newclip`, on top of `v1.3.0`). **Proven** = read in code or quoted from a fetched page. **Inferred** = reasoning, not verified. Device: OLED, running 1.3.0 since 2026-11-09 (`docs/firmware-notes.md:38`).

## The short version
- The one thing that can turn the Deluge into a trip to New Zealand is a **bootloader** update. Never do one. **Proven** from the community wiki: "if the bootloader update process fails part-way through, your Deluge will be corrupted... you don't get a second chance" ([Bootloader precautions](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Bootloader-precautions-for-%22numeric%22-Deluge-developers)).
- A bad, crashing or half-flashed **app** `.bin` can be fixed: put a good `.bin` on the card and SHIFT+power again. That works because the bootloader runs before the app (inferred, details below).
- Our firmware and our sysex code cannot write the bootloader. The only code that writes flash at all is the settings save (proven, below).
- Anything wrong on the SD card is fixable on the Mac from the backup. The card is removable, so it can't block recovery.

## How it works (evidence)
- **Flash layout.** SPI flash is mapped at `0x18000000` (`linker_script_rz_a1l.ld:81`). The app image starts at `0x18080000`, so flash offset `0x80000`, "copied from bootloader" (`src/resetprg.c:80`). The bootloader sits below that (inferred: it is closed source, not in the repo). Issue [#134](https://github.com/SynthstromAudible/DelugeFirmware/issues/134) says the bootloader "splats the `.bin` file directly to flash" at `0x80_0000`; that number looks like a typo for `0x80000` given `resetprg.c`.
- **The bootloader checks the app before running it.** The image carries a `.BootLoad_ValidProgramTest.` signature the bootloader validates (`src/RZA1/compiler/asm/start.S:67`). Inferred: the bootloader reads SHIFT and flashes from the card before it ever jumps to the app, so a crashing app cannot stop SHIFT+power.
- **The only flash writer in our firmware** is `FlashStorage::writeSettings()`: one erase + one 256-byte program at fixed offset `0x80000 - 0x1000` (`src/deluge/storage/flash_storage.cpp:1140-1141`). Those are the only `R_SFLASH_EraseSector` / `R_SFLASH_ByteProgram` callers in `src/` (grep). Its erase opcode is `0xD8` (`src/RZA1/spibsc/sflash.h:53`); on many SPI chips that is a 64 KB block erase, so it may wipe `0x70000-0x7FFFF` (inferred). Either way it stays below the app and is the same write every Deluge has done on every settings save for years.
- **The old "overwrite bootloader" menu was deleted** from community firmware in `d3dd5d68` ("Remove option to overwrite bootloader", #560, 2023-09-22), before `release_1_0`. 1.3.0 has no path to write the bootloader.
- **Power loss during a settings save** leaves the settings sector blank. On boot `readSettings()` sees firmware type UNKNOWN and calls `resetSettings()` (`flash_storage.cpp:421-426`). Result: settings back to defaults, no brick. (Erased flash reads `0xFF`; that it maps to UNKNOWN is inferred.)
- **Firmware over sysex is off.** `ENABLE_SYSEX_LOAD` defaults OFF (`CMakeLists.txt:74`) and is OFF in our build (`build/CMakeCache.txt:351`). Even when on, it only loads into RAM (`src/deluge/util/chainload.cpp:31`, called from `io/midi/sysex.cpp:212`); a power cycle returns to the flashed firmware (inferred).
- **Our added sysex commands** (r3) add no flash calls: `git diff v1.3.0..claude/newclip` has no `SFLASH` or `writeSettings` on a remote path. They only run with the USB Remote Control setting On, and only from USB. `saveSong` writes under `SONGS/` through the stock save core (`SaveSongUI::writeSong`) and skips the SETTINGS writes the Save screen does. Injected buttons/pads/knobs only land in the play/edit views (allowlist), never in menus or context menus, so they cannot reach Settings > Reset. r3 also refuses any injected input while a button, pad or UI mode is held, so remote input cannot form a clear or stem-export combo. Worst case is a crash or lost unsaved work, fixed by a power cycle.
- **The stock sysex file API can change the card**: `write`, `delete`, `mkdir`, `rename`, `copy`, `move`, `utime` (`src/deluge/storage/smsysex.cpp:1126-1170`). That can lose data on the card, never the firmware in flash.
- **Files read at every boot**: `SETTINGS/CommunityFeatures.XML`, `SETTINGS/MIDIDevices.XML`, `SETTINGS/MIDIFollow.XML` (`src/deluge/deluge.cpp:839-843`). A corrupt one that crashes the parser would crash every boot (inferred; not tested). Pulling the card or restoring `SETTINGS/` from the backup fixes it.
- **Startup song has a crash guard.** Before loading the startup song, the firmware creates `SONGS/__STARTUP_OFF_CHECK_<song path with / as _>`; if that file still exists at the next boot it skips the song and shows "Startup fault F1" (`src/deluge/deluge.cpp:416-433, 444-491`). So a song that crashes on load can't trap the Deluge in a boot loop.
- **OLED is safe from the bad-.bin-size bug.** 0-byte or >3.5 MB `.bin` files brick only 7-segment bootloaders 0001-0005: "If you have an OLED Deluge, then you're fine" ([Bootloader precautions](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Bootloader-precautions-for-%22numeric%22-Deluge-developers); [Update guide](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide)). Community firmware is one `.bin` for both OLED and 7-seg ([Update guide](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide)), so there is no wrong-screen file to pick.
- **Old OLED bootloaders** (no animated logo, static at boot) can't run community firmware, and the fix comes from Synthstrom ([Update guide](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide), issue [#1358](https://github.com/SynthstromAudible/DelugeFirmware/issues/1358)). Alex's unit already flashed and runs 1.3.0, so its bootloader is fine (inferred from `docs/firmware-notes.md:38`).
- **A worn SHIFT pad kills recovery.** If SHIFT doesn't register, SHIFT+power can't flash. Test mode: hold LEVEL/PAN + CUTOFF/RES + ATTACK/DECAY gold-knob buttons together, then press SHIFT (issue [#3316](https://github.com/SynthstromAudible/DelugeFirmware/issues/3316)).
- **OLED shows nothing while flashing.** It stays blank until the update finishes; turning it off then is the classic interrupted-flash story ([forum](https://forums.synthstrom.com/discussion/comment/22124), search summary, page not fully read). Inferred: an interrupted app flash is still fixed by SHIFT+power again.

## Never do
1. Never update the bootloader, even if a guide or Synthstrom file suggests it. Only Synthstrom-guided, with Alex present, and only if the Deluge can't run firmware at all. [wiki](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Bootloader-precautions-for-%22numeric%22-Deluge-developers)
2. Never cut power, pull the card or unplug USB power while it is flashing (blank screen after SHIFT+power), saving, or receiving a sysex file write. [forum](https://forums.synthstrom.com/discussion/comment/22124), `flash_storage.cpp:1140`
3. Never leave more than one `.bin` in the card root, and never leave any `.bin` there day to day (a SHIFT held at power-on flashes it). `.github/workflows/publish.yml:56-83`
4. Never build with `ENABLE_SYSEX_LOAD`, set the "Dev sysex" key, or send `F0 00 21 7B 01 03 ...`. `CMakeLists.txt:74`, `docs/firmware/midi-usb-sysex.md` section 8
5. Never add code that calls `R_SFLASH_EraseSector`, `R_SFLASH_ByteProgram` or `writeSettings()` from our sysex commands. Review every firmware diff for those names. `flash_storage.cpp:1140-1141`
6. Never sysex `write`/`delete`/`rename`/`move`/`copy` anything in `SETTINGS/`, the song that's loaded, or the card root, and never without a fresh backup and Alex's yes. `smsysex.cpp:1126-1170`
7. Never format the Deluge's card or edit the backups. Restores go to a copy or the spare card.
8. Never change firmware right before a show.

## Before every firmware install
1. Full card copy to `~/DelugeBackups/sd-<date>`; check the file count matches the card.
2. Known-good `.bin` files on the Mac, off the card: official 1.3.0 `~/dev/deluge/builds/deluge-c1_3_0-official.bin`, 1.1.1 `~/dev/deluge/card-backups/2026-11-09/deluge-c1_1_1.bin`.
3. Check the new `.bin` is a normal size (1.1.1 is 1.18 MB, 1.3.0 is 1.76 MB; never 0 bytes, never over 3 MB). [Update guide](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide)
4. For our own builds: `git diff v1.3.0..<branch>` has no flash writes and `ENABLE_SYSEX_LOAD` is OFF in `build/CMakeCache.txt`.
5. Plugged into steady DC power, not a laptop that might sleep. [wiki](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Bootloader-precautions-for-%22numeric%22-Deluge-developers) ("USB or 9-12V")
6. SHIFT works (test mode above) and the logo animates at boot. [#3316](https://github.com/SynthstromAudible/DelugeFirmware/issues/3316), [Update guide](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide)
7. Spare SD card ready with only the official 1.3.0 `.bin` in its root (FAT32, inferred format).
8. Write down MIDI Follow channels and MIDI Thru settings (an upgrade can reset them; `CLAUDE.md:40`).
9. Exactly one `.bin` in the root, SHIFT+power, hands off until it boots, then check Settings > Firmware Version (`src/deluge/gui/menu_item/firmware/version.h`). Delete the `.bin` from the root after.

## If it won't boot
1. Wait a few minutes. The OLED is blank during a flash. [forum](https://forums.synthstrom.com/discussion/comment/22124)
2. Power off, take the card out, power on. If it boots, the problem is on the card (inferred: firmware boots without a card).
3. Card problem: on the Mac, copy the card first, then restore `SETTINGS/` (and the song) from `~/DelugeBackups`. `deluge.cpp:839-843`
4. "Startup fault F1": the startup song crashed once and is being skipped. Delete `SONGS/__STARTUP_OFF_CHECK_*` once the song is fixed. `deluge.cpp:429-433`
5. Still crashing: spare card with the official 1.3.0 `.bin`, SHIFT+power. Then try 1.1.1 if 1.3.0 fails. This also fixes an interrupted or bad app flash (inferred).
6. Settings look reset after a power cut: that's the blank-settings path, re-enter them. `flash_storage.cpp:421-426`
7. No logo, static, nothing on SHIFT+power with a known-good card: likely bootloader or hardware. Stop, try nothing else, contact Synthstrom. [Update guide](https://github.com/SynthstromAudible/DelugeFirmware/wiki/Update-guide)

## Hardware
- CV/gate outputs go through the Deluge's own DAC (`processing/engines/cv_engine.h:75,110`); software can't push them beyond what the circuit allows (inferred). Check volts-per-octave and gate type before patching to modular gear; wrong values hurt tuning, not hardware.
- Audio out at full level can hurt speakers and ears, not the Deluge. Start low.
- Flash wear: one block erase per settings save (`flash_storage.cpp:1140`); fine at human rates. Never put `writeSettings()` in a loop or a sysex handler.
- Power: steady DC (USB or 9-12V per the wiki). Inferred: don't hot-swap power supplies mid-session, and use the supplied adapter.
