# Checked on the device

Results of hands-on checks run on Alex's Deluge over USB. Each line says what was done, what happened, and the date. Topic files cite this file as `[device: N]`.

## 2026-11-17, firmware r13 (1.3.0-dev-888f4232), scratch song SONGS/CLAUDE/ZZ SCRATCH.XML (copy of Psych Run 1)

1. **Firmware.** Before the flash the Firmware Version screen read `1.3.0-DEV-3E032C92-DIRTY` (an r8/r9-era build). After the flash it reads `1.3.0-DEV-888F4232` (r13). RECORD, SHIFT combos, holds, menus and gold-knob names all go through.
2. **Saturation is not available at kit level.** Kit clip, AFFECT ENTIRE on, SELECT press opens KIT FX: ACTIONS, MASTER, KIT ARPEGGIATOR, COMPRESSOR, FILTERS, FX, SIDECHAIN. FX holds EQ, DELAY, REVERB, STUTTER, MOD-FX, DISTORTION. DISTORTION shows only DECIMATION and BITCRUSH (two empty slots). SHIFT + the SATURATION pad (x 6, y 7) does nothing; SHIFT + LPF FREQ (x 8, y 7) opens the kit LPF page, so the combo itself works. Matches the source: `paramShortcutsForKitGlobalFX[6][7]` is empty (gui/ui/menus.cpp:1996).
3. **CC 120 and CC 123 do not silence a held note.** A note-on sent from the Mac on the Drone Pad's learned channel sustained at about -33 dB peak. CC 123 then CC 120 on all 16 channels changed nothing (-32 dB). A note-off for that note, or note-offs for all 128 notes on all 16 channels (0.2 s to send), let it fade to silence in about 4 s. `guard.py` now sends the note-offs as well.
4. **After STOP, Psych Run's sound is a fading tail, not a stuck loop**: -9 dB, -24 dB, -42 dB peak over three 3-second windows.
5. **MIDI Follow CCs are recorded as automation.** Clip 119 Stars Of The Bin Pad (saved with record arming on), RECORD tap, PLAY, three notes on its learned channel and a CC 74 sweep on channel 1, stop, save, download: the clip went from 12 to 14 notes and its `lpfFrequency` went from a plain value to a 1194-character automation string. The same test on Drone Pad recorded nothing, notes or automation, because that clip is saved with `isArmedForRecording="0"`; there the CC only set the value. The gates in the source: record on, clip armed, clip active, no count-in running (modulation/automation/auto_param.cpp:109-117, model/instrument/melodic_instrument.cpp:137, 178). In Psych Run 16 of 22 clips are saved with arming off (the build scripts write it, tools/build_drone.py:93), so by-hand recording on those tracks does nothing until the clip is armed.
6. **Song menu.** Song view, SELECT press opens SONG: MASTER, FILTERS, FX. MASTER is a page with VOLUME and PAN. Psych Run's song volume is 35.

## How the remote behaves on r13 (lessons from the first session)
- **Tap on an empty song-view row creates a new clip** (default synth 000 Rich Saw Bass). The song view can be scrolled so row 0 is empty. Hold a row's pad for 0.7 s and read the screen to learn what it is before tapping; a hold does not open the clip.
- **BACK outside a menu is undo.** Count BACK presses when leaving menus.
- **SELECT turns**: in a list menu a turn of N moves N items. On a value, a turn of 1 is one step but bigger turns accelerate (5 moved 21 steps, -26 took volume from 34 to 0). Use single steps for exact values.
- **The screen is stale after a remote song load** until something redraws it (it kept the old clip name). Fixed in r14.
- **Holding an audition pad** shows the note name popup (A2) and sounds the note; in a kit it selects the drum.
- **The remote cannot see LEDs or pad colours on r13**, so it cannot tell whether AFFECT ENTIRE, SHIFT, RECORD or PLAY is on, or which rows hold clips or notes. r14 adds `getState`, `getLeds` and `getPads`.
- **Two taps in a row can overlap into a combo.** A tap is held 50 ms and the reply comes back at press-down, so RECORD then PLAY from one script starts an output resample to SAMPLES/RESAMPLE instead of arming record (hid/buttons.cpp:150-172). Leave 60 ms between taps (deluge.py does this from r15).
- **Level reading**: the QU-16 capture (avfoundation :5, channels 7+8) reads 0 dB peak, about -8 to -12 dB RMS, while Psych Run plays at song volume 35. On 2026-11-14 the same song read -9 dB peak, so the mixer input gain for the Deluge is hotter now, or the earlier reading was low.
