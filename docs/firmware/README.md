# Deluge firmware knowledge base

Read by the `deluge-firmware-expert` agent (~/.claude/agents/deluge-firmware-expert.md). Written 2026-11-08 from community firmware v1.3.0 (`~/dev/deluge/fw-v1.3.0`), history in `~/dev/deluge/DelugeFirmware`. Every fact cites file:line; "inferred" means not read in code.

## Alex's device right now
- Community firmware 1.3.0 since 2026-11-09, plus Claude's remote-control layer (custom build; see ../firmware-notes.md). Was 1.1.1 before.
- MIDI Follow on, channel 1, Port 1. CC map: his card's `MIDIFollow.XML`, not the 1.3.0 defaults.
- Verified card backup: `~/DelugeBackups/sd-2026-11-08` (33,445 files).

## Topics
- [midi-usb-sysex.md](midi-usb-sysex.md): ports, MIDI Follow + CC table, learn, clock, every SysEx message, file API, never-send list.
- [file-formats.md](file-formats.md): card layout, song/kit/synth XML, note and param encoding, writing files safely.
- [sound-engine.md](sound-engine.md): synth/kit architecture, FX chain, ~90 params with CCs, musical cheat sheet.
- [ui-and-playback.md](ui-and-playback.md): views, button combos, settings, launching/recording, live gotchas, what's remote vs button-only.
- [versions-and-upgrade.md](versions-and-upgrade.md): 1.1.1 → 1.3.0 changes, compatibility, upgrade and rollback.

## Top rules
- 1.3.0-saved songs can't load on older firmware (commit 14366c40). Save As after upgrading.
- No autosave; no remote save. Load Song has no unsaved-changes warning.
- Never send firmware-load/debug SysEx. Never write the card without Alex's explicit yes.
- Updating this base: fix the doc in place, keep the citation, commit.
