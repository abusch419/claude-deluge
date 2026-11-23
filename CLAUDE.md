# claude-deluge

Let Claude jam with Alex on his Synthstrom Deluge: read his songs and samples, build new songs and tracks, pick voices, write bass/lead parts, and play/tweak them live over USB MIDI while he drums.

Personal hobby project. Not related to centcom or Opendate work.

## Memory

This repo is the memory, not any one chat session. Start every session by reading `docs/status.md`; before ending one, update it and push. Anything learned that matters later goes in a file here.

## Taste

`docs/taste.md` is Alex's own filter: read it before choosing or shaping any sound, and add to it the moment he reacts to something. His ear decides, not any model's score.

## Pieces

1. **Firmware fork** (`../DelugeFirmware`, community branch): add a "remote" command set over sysex so the computer can create a track, load a named synth/kit, write notes, set tempo and params. Firmware notes: `docs/firmware-notes.md`.
2. **MCP server** (this repo, Python + mido): tools Claude calls. Song tools (list/read songs, samples, synths, kits over the existing file-over-sysex API, so the SD card stays in the Deluge), and jam tools (new track, load voice, write notes, play, knobs, tempo).
3. **Style reader**: parse Alex's song XML to learn tempos, scales, sounds and part patterns he uses.

## Order

1. MCP server using what firmware already supports: file access over sysex, notes/CC/clock. Prove reading real songs off the Deluge.
2. Firmware: add `newClip` / `loadPreset` / `writeNotes` tags to the existing JSON sysex handler. Build, flash, test on the device.
3. Wire those into the MCP server; jam end to end.

## Rules

- Never brick the Deluge: follow docs/never-brick.md before any firmware install or card write. Never update the bootloader. Never touch SETTINGS/ on the card.
- Remote commands run from the queued task, never inside the MIDI handler (see notes).
- KISS.

## Alex's goals (2026-11-08)

1. Drum-triggered parts: each acoustic drum has a MIDI trigger. Go past "arp only on kick/snare": hits that step through chord progressions, velocity that drives filters, fills that trigger builds.
2. Tempo following: work out his base tempo from all drum hits (8th notes and fills must not double it), then drive the Deluge's clock.
3. Style-aware collaborator: learn what he likes from his own songs (read-only, from the card backup), then generate parts from a short brief while he drums, reacting to his playing.
4. On stage without a laptop: small box or phone runs the bridge; voice prompts via headset mic with push-to-talk pedal, maybe a silent-speech device (AlterEgo) later.

Order: tempo following + hit-reactive engine on the Mac first (no card writes), then the style profile from the backup, then the Claude collaborator loop, then firmware 1.3.0 for file writes, then stage hardware + voice.

## Starting a jam (do this, in order, every time)

1. Run `./jam.sh` in the background (stop it when Alex is done). It reconnects by itself if the Deluge restarts.
2. Check drum hits reach the Mac: `hit 35` / `hit 38` lines in its output within a few seconds of Alex playing. If none, the cause has always been Deluge settings, not code:
   - Firmware 1.3.0 keeps Thru per port. Set **SHIFT+SELECT → MIDI → Devices → DIN ports → MIDI-Thru → On**. The main MIDI → Thru switch alone does nothing until a restart, and a saved per-port Off overrides it.
   - For the Mac to start/stop the Deluge: **SHIFT+SELECT → MIDI → Clock → Input → On** (reset by firmware installs). Until then, ask Alex to press play.
   - **MIDI → MIDI Follow → Channel A = 1** ("Unassigned" means off; then the Deluge ignores the Mac's notes).
   - A firmware upgrade resets both. Re-check after any upgrade.
3. Alex selects a synth track and starts on the kick. The bass comes in on the next 1.

Tell Alex one fix at a time, the exact menu path, and never ask him to run commands.

## Song names

Name every new song `YYYY.MM.DD Name`, e.g. `2026.11.10 Funky lil thing`, and put it in `/SONGS/CLAUDE/` on the card. Never move or change his own songs.

## Lessons (2026-11-10)

- Before starting the Deluge playing, say what is already in the song's clips; anything written there plays along.
- Sounds designed on paper come out wrong. Tune new patches with Alex by ear, not during a recording.
- Leads up high get shrill and loud; start low, quiet and sparse.
- Check the drum hits arriving (listen.py) before blaming the logic; his snare trigger sends very little.
- Every script must release its notes when stopped.
- Do NOT use press/pad/knob/loadSong on the "hands" builds (b242908e and earlier): injected input could reach the Settings > Reset flash write and SETTINGS/ writes. The r2 build (allowlist, off by default, USB only) replaces them once Alex has reviewed and flashed it; see docs/firmware-notes.md.
- Community firmware PRs: per its CONTRIBUTING, agents must not open PRs and AI-sounding PRs get closed. Alex opens them and writes the descriptions; we help him understand each piece.

## Lessons (2026-11-11 and 12)

- Never ask Alex to play or listen until a recording off the mixer proves it works: record the Deluge (QU-16, avfoundation :5, channels 7+8) while sending simulated hits, and check level, silence after stop, and no runaway.
- Run `guard.py` in the background for every jam and every test. Sample-based sounds and high delay feedback can ring forever after a stop; loading another song (stopped) is the reliable way to silence the Deluge.
- Start from what Alex already liked and change one thing at a time. Sounds designed on paper keep coming out wrong.
- Lock tempo once a part starts; re-estimating on every hit makes it drift.

## Lessons (2026-11-12, Deluge got stuck)

- Use the Deluge like a human would. Never send remote load or press commands while it is playing; a load during playback hung on "SONG WILL BEGIN..." and needed a power cycle.
- Test any changed song file as a new copy with a new name, never by overwriting and reloading the song Alex is using.
- When a button press is needed mid-session, tell Alex which button instead of pressing it remotely.


## Dub jam
The proven dub setup (Deluge band + QU-16 dub engineer + Logic stems + bounce + SoundCloud) is in `docs/dub-recipe.md`; start it with `./dub.sh`. Use `/qu16` for mixer control.

## How Alex wants to work (2026-11-13, hard rules)

- Change the song live on the running Deluge (`live.py write`, knobs), then right away `live.py save <loaded song path> --overwrite` so the card always matches. Never make him reload a song to hear a change, and never ask before saving.
- Every part, digital drums included, is a visible Deluge track he can mute. The Mac never plays hidden notes.
- Do it yourself: you control the Deluge and know his kit notes (ch 10: kick 35, snare 38/40, toms 43/45/48). Don't ask him to press buttons or hit drums.
- Talk in one plain sentence unless he asks for more.
- Bounces: never open them in QuickTime; just save to ~/Desktop/claude jam archive/ and say the file name (Alex previews in Finder). (2026-11-13)
- Bounces: Alex's headphone mix (Logic track 'dub mix' = QU Mix 5-6) is the balance he hears and likes ('what I'm hearing in Logic is perfect'). Default bounce = that file, loudness-normalised. Let him hear a bounce before uploading to SoundCloud. (2026-11-13)
- Every bounce: trim leading/trailing silence (silencedetect -50 dB) before handing it over. (2026-11-13: Psych Run had 31 s of dead air.)

- Every mode starts with a clear pulse (a steady low hit Alex can lock to) before anything else. See docs/taste.md 2026-11-14.

## Deluge brain
Before using any Deluge feature, read `docs/deluge-brain/README.md` (full feature reference for community firmware 1.3.0, views, shortcuts, remote control).

- No dead tracks (Alex, 2026-11-14): when a sound is replaced or a part is dropped, remove its track, never leave an empty one. The remote cannot delete tracks, so strip empty clips/instruments from the song XML at the next stop-and-reload, or ask Alex to delete it on the Deluge.

- Clipping (Alex, 2026-11-14, many takes ruined): the Deluge clips INSIDE (sum of tracks), which the QU-16 USB meters cannot see (they read -13 dB while it audibly clipped). Every song Claude builds starts with every track volume <= 28/50, kit <= 28, unison <= 2, note velocities <= 80, reverb <= 30, then gets louder only on Alex's ask. Never assume a mixer reading means no clipping; Alex's ears and the Deluge VU meter (AFFECT ENTIRE + LEVEL/PAN twice) are the truth.

- Locked modes (Alex, 2026-11-14): Latin Psych (SONGS/CLAUDE/2026.11.14 Latin Psych 1), Psych Dream, Psych Fury. These are the versions on his three green Logic takes. Never edit these song files; make a new numbered copy for any change.

- Bounce mix (Alex blessed direction, 2026-11-14): stems mixed with `tools/bounce_chain.txt` (ffmpeg `-/filter_complex`; inputs kick, snare, oh l, oh r, deluge L, deluge R): drums inside the track (bus -11 dB, shared reverb, glue comp), kick click + 1 kHz knock and snare crack so they read on a phone, bright overheads for hats/ride/toms. Then loudnorm -14 LUFS / -1.5 dBTP, trim silence, fades. Replace files in place, never leave duplicates.

- Composer modes: a new mode = a SoundCloud upload + a composer/modes.json entry with its soundcloud URL (track title on SoundCloud = mode name).

## Modes must be repeatable (2026-11-14, Alex)
A mode = a Deluge song that sounds the same every time you load it and press PLAY, with nothing on the Mac running. No guard, react script or Mac-played note may be needed for its core sound. Before calling a mode done: load it cold with every Mac script stopped, record 30 s on the mixer, and compare to its SoundCloud take. Drum reactions are optional extras on top, never required.

## Working the Deluge together (2026-11-23)

- The Deluge plays itself. Never stream notes from the Mac into it (a hook, `~/bin/no-mac-notes-to-deluge`, blocks it). Work it like a human: buttons, pads, knobs, the browser, or song-file edits loaded with LOAD.
- Alex drums and listens; Claude drives the Deluge, mixer and Logic. He likes to hear changes while we work.
- Onboard Deluge FX only. No mixer FX sends on the Deluge channels.
- Percussion sits buried in the mix. New kit rows from the browser start on LOOP: set repeat to ONCE (SHIFT + pad 0,0) right away.
- Before picking a sound, search everything on the card: SAMPLES folders, sounds inside prebuilt KITS, SYNTHS (grep `card-backups/<latest>/`).
- After every knob turn or browser step, read the screen. Turn one step at a time; turns accelerate. Never turn SELECT unless the browser or menu is confirmed open (in clip view it flips presets).
- Don't launch section pads unless every clip in the section is wanted; the song stops after the last section. For A/B, put both in one longer clip and use PLAY.
- SAVE then SELECT writes a new numbered copy. Back up each save to `songs/` and push.
- Check the level after every change (`ffmpeg ... c6+c7 astats`); keep peaks under about -6 dB.
- Alex counts 16ths as 1 e + a.
