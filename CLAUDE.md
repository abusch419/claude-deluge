# claude-deluge

Let Claude jam with Alex on his Synthstrom Deluge: read his songs and samples, build new songs and tracks, pick voices, write bass/lead parts, and play/tweak them live over USB MIDI while he drums.

Personal hobby project. Not related to centcom or Opendate work.

## Pieces

1. **Firmware fork** (`../DelugeFirmware`, community branch): add a "remote" command set over sysex so the computer can create a track, load a named synth/kit, write notes, set tempo and params. Firmware notes: `docs/firmware-notes.md`.
2. **MCP server** (this repo, Python + mido): tools Claude calls. Song tools (list/read songs, samples, synths, kits over the existing file-over-sysex API, so the SD card stays in the Deluge), and jam tools (new track, load voice, write notes, play, knobs, tempo).
3. **Style reader**: parse Alex's song XML to learn tempos, scales, sounds and part patterns he uses.

## Order

1. MCP server using what firmware already supports: file access over sysex, notes/CC/clock. Prove reading real songs off the Deluge.
2. Firmware: add `newClip` / `loadPreset` / `writeNotes` tags to the existing JSON sysex handler. Build, flash, test on the device.
3. Wire those into the MCP server; jam end to end.

## Rules

- Never brick the Deluge: keep a known-good firmware file on hand; back up the SD card before first write.
- Remote commands run from the queued task, never inside the MIDI handler (see notes).
- KISS.
