# claude-deluge: handoff

A jam partner built from software. Alex plays acoustic drums. A Synthstrom Deluge plays the band from its own clips. Claude Code drives the Deluge, the Allen & Heath QU-16 mixer and Logic from a Mac, and small Python scripts turn drum hits into mixer moves (dub echo throws, reverb swells).

Demo: `~/Desktop/claude-videos/2026.12.03 Dub Machine demo.mp4` (on Alex's Mac). Takes: private SoundCloud playlist "live synth engine generation nov 2026" (Alex shares the link).

Repo: `github.com/abusch419/claude-deluge` (private; Alex has to invite you). Firmware fork: `~/dev/deluge/DelugeFirmware`, branch `claude/newclip`.

## 1. The idea in one paragraph

Alex spends his time on creative direction: the sounds, the parts, how the band should react. Claude does the plumbing: writes notes into Deluge clips, turns knobs, sets the mixer, records and bounces. The music lives on the Deluge, so a song sounds the same every time it is loaded, with no laptop. The laptop only adds reactions on top (echo throws off the snare, reverb swells).

## 2. Studio wiring

### MIDI
```
Acoustic kick, snare, 3 toms (triggers) ─> ddrum trigger box ─┐
Roland SPD-SX pad ────────────────────────────────────────────┴─> MIDI merger ─> Deluge 5-pin MIDI IN
Deluge 5-pin MIDI OUT ─> Moog Grandmother MIDI IN
   (Grandmother THRU ─> Moog One is unplugged: it looped back into the Deluge)
Deluge <─USB─> Mac   (Deluge MIDI-Thru forwards the drum triggers to the Mac)
QU-16  <─USB─> Mac   (MIDI ports "QU-16 MIDI In/Out" + 24-channel USB audio "QU-16 Audio")
Simmons e-kit ─USB─> Mac   (not used in jams yet)
```
- Drum notes arrive on MIDI channel 10, Deluge Port 1 (Port 2 duplicates them, ignore it): kick 35, snare 38 (40 = rim), toms 43/45/48. SPD-SX: 60-68 seen, 60 and 62-65 mapped. No hi-hat or cymbal triggers.
- Drum hits only reach the Mac if the Deluge has **SHIFT+SELECT > MIDI > Devices > DIN ports > MIDI-Thru = On** (firmware 1.3.0 keeps Thru per port). Firmware upgrades reset it.
- Deluge MIDI clock IN is Off on purpose, so Logic's spacebar doesn't start the Deluge.
- MIDI Follow is on, channel 1, Port 1 (the Mac turns the selected track's knobs with CCs).

### Audio (QU-16 inputs)
| Input | Source |
|---|---|
| 1 | Kick mic (polarity flipped on the board) |
| 2 | Snare mic |
| 3 / 4 | Overhead R / L |
| 5 / 6 | Moog One |
| 7 / 8 | Deluge L / R |
| 11 / 12 | Ensoniq |

(An older map put a record player on 1/2; the drum mics replaced it.)

Preamp gains: kick +20, snare +21, overheads +20 dB. All QU-16 channels go to Logic over USB.

### What Alex hears
- Headphones only: the QU-16 phone jack = **Mix 5-6 via PAFL**. Never the main LR (speakers; people asleep).
- `phones.py setup` builds Mix 5-6: kit, Deluge, and ST1 (Logic playback), pre-fader.
- While recording a take, ST1's send to Mix 5-6 goes off so old takes don't double the live Deluge.

### Board scenes
- Scene 3 "drumz": drum recording setup.
- Scene 7 "Dub": the dub setup, including a hand-made USB patch: USB 21-22 = Mix 7-8 (echo return only), USB 23-24 = Mix 5-6 (what Alex hears).
- Recall over MIDI: `B0 00 00, B0 20 00, C0 <scene-1>`. Scenes can't be saved over MIDI.

### Logic
Project `~/Desktop/Claude Jams?.logicx`. Tracks: kick (in 1), snare (2), OH R (3), OH L (4), Deluge (7/8), "dub mix" (USB 23-24, the headphone mix with echo), "Audio 8" = echo (21-22). Drums sit in a summing stack with a light chain: 60 Hz low cut on snare/OHs, Vintage VCA bus comp (2.1:1, -21 dB), ChromaGlow at 10%. Raw and natural beat every heavy chain tried.

## 3. Software

### On the Deluge
- Community firmware 1.3.0 plus a custom build, **r15 (`1.3.0-dev-8db70422`)**, flashed 2026-11-17. It adds USB sysex commands: read the song, read/write clip notes, press any button/pad/knob a person can, read the screen, LEDs and pads, save. r16 (fixes a lock-up when sampling into a kit row) is built but not flashed.
- Safety walls in the build: no writes to `SETTINGS/`, no firmware paths, no reset menu, no dev sysex, remote input refused while a button or UI mode is held. See `docs/never-brick.md` (never update the bootloader).

### Main scripts (repo root)
| File | Does |
|---|---|
| `deluge.py` | Remote hands: `press`, `pad`, `hold`, `release`, `combo`, `knob`, `load`, `state`, `screen`, `pads` |
| `live.py` | Song edits on the running Deluge: `song`, `notes`, `write`, `clear`, `delete`, `undo`, `row`, `volume`, `save` (save failed outside session view once) |
| `snare_throw.py` | The dub engineer: snare hits push the QU-16 FX2 (2-tap delay) sends, random throws every 4 bars. Its `setup()` sets every send/assign it needs |
| `tools/reverb_swells.py` | Slowly swells the FX1 return every 10-18 s |
| `phones.py` | Headphone mix (Mix 5-6): `setup`, `set`, `solo`, `all` |
| `guard.py` | Listens to the Deluge on the mixer and cuts all notes on runaway feedback. Kept off during sets (it cut held drones) |
| `drum_react.py` | Drum-reactive arrangement for Supadelic (soft/big playing, tom fills bring the bass back) |
| `dub.sh` | Recalls scene 7, starts guard + snare_throw |
| `tools/upload.py`, `tools/download.py`, `tools/backup.py` | Card file transfer over USB sysex, git backup of the card |
| `composer/` | Local arranging board (`python3 server.py`, localhost:8765) |

Python 3 with `mido` / `python-rtmidi`, `numpy`; `ffmpeg` for recording and bounces (mixer audio is avfoundation device `:5`, Deluge on channels 7+8).

### Mixer control (QU-16 over USB MIDI, channel 1, NRPN)
Full table in `docs/qu16-midi.md`. Examples: fader `B0 63 CH, B0 62 17, B0 06 VA, B0 26 07` (VA 0x62 = 0 dB); mute on `90 CH 7F, 90 CH 00`. The board can't be queried, so scripts set everything explicitly at start. **Never send `B0 63 00, B0 62 5F`**: it is Remote Shutdown and needs a hard power reset.

## 4. Running a dub jam
1. Deluge stopped. Load `SONGS/CLAUDE/2026.11.12 Dub Machine Play 6`.
2. `./dub.sh` (scene 7, guard, dub engineer). Optional: `python3 tools/reverb_swells.py`.
3. Arm Logic, record, press PLAY on the Deluge, drum.
4. Bounce from Logic to `~/Desktop/claude jam archive/YYYY.MM.DD Name.wav`, Alex listens, then a private SoundCloud upload, then a row in `docs/archive.md`.

Full recipe: `docs/dub-recipe.md`. Other songs ("modes") in `SONGS/CLAUDE/`: Latin Psych, Supadelic 16, Latin Funk AB 20, Moth Funk 9.

## 5. Rules that came from real failures
- **The Deluge plays itself.** Never stream notes from the Mac into it; a Claude Code hook (`~/bin/no-mac-notes-to-deluge`) blocks it. Work it like a person: buttons, knobs, clip edits, then save.
- **Never load a song while it plays.** It hung on "SONG WILL BEGIN" and needed a power cycle.
- **The Deluge clips inside**, where the mixer meters can't see it. New songs start quiet (track volumes about 28/50, velocities 80 or less) and get louder on request. Each percussion voice gets its own kit track (shaker + woodblock in one track clipped).
- **Check new sounds muted** (record off the mixer, measure) before they reach the headphones.
- **Delay feedback runs away** above about CC 27 on the Deluge. Measure, never guess.
- One change at a time; Alex's ear decides (`docs/taste.md`).
- Never write to `SETTINGS/`, the card root, or the loaded song's file by hand; back up first.

## 6. Where to read next
1. `CLAUDE.md`: rules and the jam checklist (read by every Claude session).
2. `docs/status.md`: running log (older entries first in places; dates are on every block).
3. `docs/deluge-brain/README.md`: what the Deluge can do and how an agent drives it.
4. `docs/firmware-notes.md`: every custom build, hash and test list.
5. `docs/studio-rig.md`, `docs/qu16-midi.md`, `docs/drum-map.md`: wiring and mixer detail.

## 7. Open / rough edges
- r16 firmware not flashed.
- Simmons e-kit, SPD-SX pads, hi-hats and cymbals aren't used as inputs yet.
- `tools/dub_feed.sh` (live hit display) uses `strftime`, which macOS awk lacks; it crashes.
- `docs/status.md` and `CLAUDE.md` contain some older lines that later notes override (for example the first headphone setup on Mix 1). Trust the newest dated line.
