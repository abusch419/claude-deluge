<div align="center">

# 🥁 claude-deluge

**A drummer with no band builds one out of his studio.**

Acoustic drums in. A hacked Synthstrom Deluge plays the band. The mixer rides itself like a dub engineer.

![Demo](docs/media/demo.gif)

[**Download v1.0**](https://github.com/abusch419/claude-deluge/releases/tag/v1.0) (code, custom firmware, demo video) · [Start here](docs/START-HERE.md) · [Full handoff](docs/HANDOFF.md)

</div>

---

## What this is

I play drums. Everything else in the room reacts.

- **The Deluge plays the band** from its own clips: bass, keys, pads, percussion. Songs live on the SD card and sound the same with or without a laptop.
- **My drums talk to the studio.** Triggers on the kit send every hit as MIDI. Small Python scripts listen and react.
- **The mixer is a bandmate.** On the dub setup, every snare hit throws echo on the Allen & Heath QU-16, and the reverb swells and falls on its own.
- **Claude Code is the studio tech.** I give creative direction in plain English. Claude writes clips onto the Deluge, turns its knobs, sets the mixer, records and bounces in Logic.

I'd never written firmware or C++. With AI I wrote a custom Deluge firmware in about three days so software could use the box exactly like a person does: every button, every knob, every pad.

## How it fits together

```mermaid
flowchart LR
  K[Acoustic kick, snare, toms<br/>with triggers] --> T[ddrum trigger box]
  S[Roland SPD-SX] --> M[MIDI merger]
  T --> M --> D[Synthstrom Deluge<br/>custom firmware]
  D -- 5-pin MIDI --> G[Moog Grandmother]
  D <-- USB: drum hits + remote control --> MAC[Mac<br/>Claude Code + Python]
  MAC <-- USB MIDI + 24ch audio --> Q[Allen & Heath QU-16]
  D -- audio --> Q
  MICS[Drum mics] --> Q
  Q -- USB audio --> L[Logic]
  Q -- headphone mix --> H[🎧 me]
```

The loop:

1. **Hit** → trigger box → Deluge MIDI IN → MIDI-Thru → USB → Mac.
2. **Script reacts** → NRPN messages over USB MIDI → QU-16 echo sends and reverb return move.
3. **Claude edits the band** → custom sysex over USB → the Deluge changes notes, presses buttons, saves.
4. **Everything records** → QU-16 USB audio → Logic, one track per mic plus the Deluge.

## The custom firmware

Community firmware 1.3.0 plus 42 commits (about 3,900 lines across 39 files) that add a USB sysex remote:

| Command | What it does |
|---|---|
| Read song | Tracks, clips, sounds, tempo, as JSON |
| Read / write clip notes | Edit any clip's notes while the song runs |
| Press | Any button, pad or knob turn a person can do |
| Read screen / LEDs / pads | See exactly what the Deluge shows |
| Card files | Upload, download, delete, back up |
| Save | Save the song like pressing SAVE |

**Safety walls, built in:** no writes to `SETTINGS/` or firmware paths, no reset menu, no dev sysex, and remote input is refused while I'm holding a button. The bootloader can't be touched. Rollback is the official build on the card plus SHIFT+power. See [never-brick.md](docs/never-brick.md).

The build (`r15`) and its source are in the [v1.0 release](https://github.com/abusch419/claude-deluge/releases/tag/v1.0).

## Key pieces

| File | Does |
|---|---|
| [`deluge.py`](deluge.py) | Remote hands: `press`, `pad`, `hold`, `knob`, `load`, `state`, `screen` |
| [`live.py`](live.py) | Edit the running song: read and write notes, clear, undo, volume, save |
| [`snare_throw.py`](snare_throw.py) | The dub engineer. Snare hits push the delay sends, plus random throws every 4 bars |
| [`tools/reverb_swells.py`](tools/reverb_swells.py) | Swells the reverb return every 10 to 18 seconds |
| [`phones.py`](phones.py) | Builds my headphone mix on the board |
| [`drum_react.py`](drum_react.py) | Arrangement that follows how hard I play. Tom fills bring the bass back |
| [`guard.py`](guard.py) | Listens for runaway feedback and cuts it |
| [`dub.sh`](dub.sh) | One command: dub scene, guard, dub engineer |

Mixer control is plain USB MIDI to the QU-16: scene recalls, fader and send moves as NRPN. Full map in [qu16-midi.md](docs/qu16-midi.md).

## Rules learned the hard way

- **The Deluge plays itself.** The Mac never streams notes into it. A Claude Code hook blocks it. Claude works it like a person: buttons, knobs, clip edits, save.
- **Never load a song while one plays.** It hung and needed a power cycle.
- **The Deluge clips inside**, where the mixer can't see it. New songs start quiet. Each percussion sound gets its own track.
- **Check new sounds muted** before they reach my ears.
- **Delay feedback runs away** past a point. Measure, don't guess.
- **One change at a time.** My ear decides.

## Get going

1. Grab the [v1.0 release](https://github.com/abusch419/claude-deluge/releases/tag/v1.0) and open **START HERE**.
2. `pip install python-rtmidi numpy sounddevice`, plus `ffmpeg`.
3. Flash `r15` (back up the card first), turn on MIDI-Thru, plug in USB.
4. `python3 deluge.py state`. If it prints your song, Claude can drive it.

Deep dives: [studio wiring](docs/HANDOFF.md#2-studio-wiring) · [dub recipe](docs/dub-recipe.md) · [firmware notes](docs/firmware-notes.md) · [how an agent drives the Deluge](docs/deluge-brain/README.md)
