# Where things stand

Read this at the start of every session, and update it before ending one. Newest first.

## 2026-11-12

- **Dub Machine Play** (`tools/build_dub_play.py`, song `/SONGS/CLAUDE/2026.11.12 Dub Machine Play.XML`, uploaded and byte-verified). The dub parts live in the song as 2-bar clips, no Mac needed: Stalag bass on Plucky Sync, clavichord skank on 2 and 4, quiet FM organ bubble, TR-808 one-drop (kick + rim on 3, 8th hats), 70 BPM. Skank delay feedback written as `0xAC000000` = CC 22 (firmware: value = (cc-64)<<25). The old file value `0xC0000000` is CC 32, past the CC 27 runaway point, so the original Dub Machine song only stayed safe because dub.py set echo by CC. Not yet recorded off the mixer (that needs a load, which Alex does by hand): run guard.py while he first plays it.
  - Next: dub moves as session sections (full / drums+bass / echo-out), then the world-music percussion player.
- **Simulated drummer** (`sim_drums.py [bpm]`): plays a reggae part on the Dub Machine's TR-808 (kit learned as a whole to MIDI ch11 via kit-level `<MIDIInput channel="10" note="36" />`; per-drum `midiInput` did not work) and feeds the same hits into the dub machine, so Alex can hear a part before playing it. Kit notes: 36 kick, 37 snare, 38 closed hat, 41 rim, 46 low tom.

- **Ideas queued:** a world-music percussion player that plays along with Alex's drumming and keeps it interesting. Dub machine start cue built: play anything (fills, pickups) so it learns the tempo, then hit kick+snare+floor tom together on the 1; it comes in on that hit. Same combo stops it. Song tempo now 70 BPM (K-JAH sits 64-74).

- **Jam archive.** Bounces go in `~/Desktop/claude jam archive/` named `YYYY.MM.DD Name.wav` (Logic: select regions, Cmd+U, Cmd+B, PCM on, MP3 off, Include Audio Tail). Upload with Claude in Chrome (Alex approved; logged in as Deep Current): open https://soundcloud.com/upload, use the hidden file input on the /n/upload page with file_upload (10 MB limit per call), set Private, then add to the private playlist "live synth engine generation nov 2026" (https://soundcloud.com/deepcurrent/sets/live-synth-engine-generation). Alex shares the playlist's private link himself. Name each upload exactly like its Deluge song and add a row to `docs/archive.md`. The built-in browser cannot upload files.

- **Dub machine** (`dub.py`, song `/SONGS/CLAUDE/2026.11.12 Dub Machine.XML`). Built on the Benzi Box Cover tracks: Plucky Sync bass (MIDI ch14), clavichord skank (ch13, with live echo on CC14 and reverb on CC13), FM organ bubble (ch15). A minor / D minor, two bars each.
  - Start: about 6 steady kicks; tempo locks after that and only phase-nudges on kicks. The first kick after start decides where the bar is; kicks on the 1 are shifted so they land on the one-drop (beat 3).
  - Snare throws the skank into a longer echo for 2 beats. Toms drop bass and organ to the next bar. About 2 bars of silence stops it.
  - Alex's notes so far: needs much more delay character (the main thing in dub), tempo drifted (fixed by locking), kick on 2 confused it (fixed by one-drop alignment). Next: rebuild the parts from `docs/dub-style.md` research (Sister Nancy, King Tubby and others).
  - v2 (from docs/dub-style.md): Stalag-style 2-bar bass (Am then Dm), shorter darker skank, echo only on throws (snare = 2-beat throw, CC 24 then ramps 16 -> 8). Every 8th bar a dub move cycles: skank+organ drop, long echo tail on the last skank, full drop to drums. Simulated 66 s one-drop jam: about -47 dB, peak -30 dB, guard never fired, silent after stop.
  - Run: load the song, then `python3 dub.py`. Self-test: `python3 dub.py --test`.
- **Feedback guard** (`guard.py`). Always run it in the background during any jam: it listens to the Deluge on the QU-16 (avfoundation device :5, channels 7+8) and cuts every note and loads a safe song if the peak goes above -10 dB or a steady tone hangs for 4 s. Self-test: `python3 guard.py --test`.
- **Deluge echo is on a knife edge.** Clavichord delay feedback via CC: 20 fades fast, 24 fades slowly (long dub tail), 27 runs away and keeps growing. Measure any new echo setting with a single chord before using it (see `tools/` sweep in this commit's notes), never guess.
- **Listening models** (`tools/ears.py`, venv `../ears-venv`, models in `../ears-models`): Meta Audiobox Aesthetics + LAION-CLAP, CPU only (the GPU path crashes Python on this macOS). Not trustworthy yet: it scores all 22 mixer channels mixed together and CLAP warns about missing weights. Fix both and calibrate on known-good and known-bad recordings before relying on it.
- **Brent drone**: `2026.11.12 Brent Drone 4` is the one sent to Brent. Known issue: the tanpura sample loops and keeps ringing after stop; loading another song cuts it. See `songs/brent-drone.md`.

## Earlier

See `CLAUDE.md` (rules, jam checklist, lessons) and `docs/firmware-notes.md` (custom firmware r9, remote commands).
