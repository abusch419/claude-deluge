---
name: stack
description: The sound stack for Deluge sound skills. /stack lists active skills; "/stack clear" turns all off back to baseline; "/stack save <name>" saves a tweaked skill as a new skill; "/stack undo" reverts the last change.
---

State: `~/dev/deluge/claude-deluge/sound-stack.json` (song path, baseline snapshot, active skills in order with their track + knob values, history of every change for undo). Vocab: `sound-vocab.md`. Knobs: `python3 follow.py <param> <0-127>`.

How the stack works on this Deluge
- One working song, `SONGS/CLAUDE/YYYY.MM.DD Sound Stack N.XML`. Each skill owns its own track(s); skills never touch each other's tracks, so they layer.
- **On**: add the skill's track with `newtrack.py <preset path> <ch> --vol 25` (needs the preset on the card: first time only, show a one-line summary and wait for "go" before uploading). Snapshot that track's knob values into `baseline` first.
- **Tweak**: select that track (press its clip pad / audition), then `follow.py` the knobs from sound-vocab.md. Live knob turns go straight through, no "go" needed. Record old+new value in `history`.
- **Off**: mute the track, set knobs back from `baseline`, drop it from `active`. Delete the track (`live.py delete`) only when stopped (no dead tracks).
- Conflict = two active skills on the same track+param: one line, ask which wins.
- `/stack`: one line per active skill: name, track, key knob values.
- `/stack clear`: every active skill off as above.
- `/stack save <name>`: write `.claude/skills/<name>/SKILL.md` copying the skill with its current knob values as defaults, and save the song as a new numbered copy.
- `/stack undo`: pop `history`, send the old value.

Hard rules (Alex's): the Deluge plays itself, the Mac only turns knobs and presses buttons, never sends notes. Nothing reaches his ears unmeasured: mute Deluge 7/8 on the QU (phones.py mute) and check peak < -10 dB before unmuting. No loads/presses while playing except knob CCs. One-line replies.

## Song swaps (Alex 2026-12-06)
Every song swap uses `python3 swap.py "SONGS/CLAUDE/<name>.XML"`: Deluge fades out of his phones over 5 s, loads, level check, fades back in over 5 s, then a loud vuvuzela horn so he knows it happened. Never a hard cut.
