# Where things stand

Read this at the start of every session, and update it before ending one. Newest first.

## 2026-12-19

- **Robot vocals (`tools/vocoder.py`), Alex: "extremely strong, needs refinement, more musical".** Typed lyrics -> macOS `say` voice -> saw vocoder on given notes, glide, delayed vibrato, octave-down double, echoes. v2 on card: `SAMPLES/CLAUDE/VOCALS/CEREAL_BOWL_V2.wav` (D minor, 92 BPM). Next: he tries v2 on a track; then voice choice, harmony stack, fit to a real song.
- **Next (Alex, this afternoon): sing-to-clip test.** `tools/hum_take.py "songs/2026.12.18 Logic Band Test.XML" "000 Rich Saw Bass" 4 "Hum 1"` presses PLAY, records the QU-16, finds the voice (loudest input other than Deluge 7-8), aligns to the Deluge's bar 1, writes the clip, uploads and loads it. Needs a mic on a free input (e.g. 9). Ask him which sound the melody track should use first. Only tested on synthetic audio (`tools/hum.py --test`).

## 2026-11-12

- **Next session (Alex, morning of 2026-11-13):**
  1. Card cleanup he asked for: "if it's not on SoundCloud we don't need it". On SoundCloud: Brent Drone 4, Dub Machine Play 6. Proposed deletes from SONGS/CLAUDE on the card (all have repo copies): Mixolydian Vamp, Saw Bass Groove, Brent Drone Deluge, Brent Drone 2/3, Dub Machine, Dub Machine Play 1-5, Night Loom, Night Loom Drums, Work Drift 1/2, Sitar Jam, Remote Test, Benzi Box Cover, zz skank test, zz P5 readback, plus stray /x and unused SAMPLES/CLAUDE/UPRIGHT_A1.wav. KEEP Claude-Control (his hook song) and anything outside SONGS/CLAUDE. List the card (firmware sysex "dir"/"delete" exist in smsysex.cpp) and get his OK on the exact list before deleting.
  2. He's choosing the next style: Latin "world magical" music vs Black Moth Super Rainbow style. Suggest which fits the rig and start there.

- **THE RECIPE IS SAVED: docs/dub-recipe.md + ./dub.sh.** Read it before any dub/jam work.

- **WORKING DUB RIG (Alex: "so fucking sick").** Deluge plays Dub Machine Play 5; `snare_throw.py` is the dub engineer on the QU-16 (snare/kit/Deluge FX2 echo throws, varied 4-bar throws, no drop-outs). Headphones = stereo Mix 5-6 via PAFL (never raise LR at night). Logic track "dub mix" records USB 23-24 = Mix 5-6, echo included. Film the engineer: press FX2, faders 7-8 (Deluge) and 1-4 (kit) move. Next: Play 6 without the clip drop-outs; live add/take-away of Deluge parts while he plays.

- Deluge MIDI clock IN set to Off by Alex (2026-11-12) so Logic's spacebar no longer starts/stops the Deluge. Clock OUT is unaffected (fine for clocking the Moogs). dub_hands follows the Deluge's own clock, so it still works.

- **Dub Machine Play 5** (`tools/build_dub_play5.py`, from Play 4; card `SONGS/CLAUDE/2026.11.12 Dub Machine Play 5.XML`). The dub lives in the clips, no Mac needed: skank clip is 32 bars with written echo repeats (dotted-8th, velocity x0.62 each) after every throw chord, plus delayFeedback/reverbAmount automation (dry cc8 base, throws to cc34 for half a beat to a beat on the bar's beat 4, every other bar; 6 repeats and a 1-beat hold every 8th bar); organ delay automated the same, capped lower; bass volume drops for the last half of bars 8/16/24; kit (PERC) volume out bars 25-28 and kit delay throws a beat after the skank. Song-wide delay back to 0 so dry stretches are dry.
  - Automation format (v1.3.0, AutoParam::writeToFile): `0x` + current value (8 hex), then per node value (8 hex) + pos (8 hex, bit 31 = interpolate toward this node). Nodes strictly increasing, pos < clip length. Verified by saving the loaded song back: the Deluge kept every node.
  - Per-sound delay is quiet by design: at feedback 26-34 the echo tail sits 6-16 dB under the dry hit. That's why the echo repeats are written as notes.

- **Dub Machine Play 3** (use this one; `tools/build_dub_play3.py Play2.XML out.XML <Telecaster Clean.XML>`, card `/SONGS/CLAUDE/2026.11.12 Dub Machine Play 3.XML`). Every note is in a Deluge clip; the Mac only sends knob CCs and PLAY. Tracks: Moogv. Plucky Sync slot now plays the CC0 FreePats fingered electric bass (`SAMPLES/CLAUDE/EBASS_E/A/D.wav`, transpose = 60 - root, measured in tune: A1 55.2 Hz), 190-CLAVICHORD2 slot plays the card's Telecaster Clean multisample as a muted skank, 090 FM Organ bubble, 000 TR-808 kit rows swapped to Linndrum congas/cabasa and a VD late rim in full reverb (32-bar perc clip: 16 sparse bars, 16 busy bars with fills into turnarounds). FM Bell removed (Alex: no swelly bells). Empty 000 Rich Saw Bass track left as is. Kit MIDI learn (ch10) removed so his live kit can't fire 808 rows.
  - `dub_hands.py`: logs every hit; DRY base (skank echo 8, reverb 24) vs SOAKED slam (echo 24, reverb 110) pulling back over 2-4 beats. Note 40 (rim) and 43 (floor tom) soak everything (cymbals never reach the Mac); 45/48 drop the bass to the next bar; off-pattern snares throw the skank. 8-bar rotation: bass drop + soak, bass filter sweep, skank echo tail, everything cut but delay tails for half a bar, 4-bar bass-only "version".
  - Arrangement (in clips): 32-bar bass (Stalag riff 16 bars, Real Rock-style riff 16 bars, turnarounds and a rest bar), 32-bar organ with an 8-bar break (bars 24-31), 32-bar PERC clip (named PERC; sparse 16, busy 16 with cabasa layer and fills), 6-bar skank. Echo: skank delay 16 always on, throw to 24 every 4 bars and on every 2nd backbeat, congas carry delay 14. Proof 44 bars: peak -11 dB, guard never fired, silence after stop.
  - Sample pitch rule: Deluge `transpose = 60 - root MIDI note`; `cents` did not seem to apply. Measure every sample on the mixer.

- **Dub Machine Play 2** (use this one; `tools/build_dub_play2.py`, card `/SONGS/CLAUDE/2026.11.12 Dub Machine Play 2.XML`). The band lives in the Deluge as clips, 70 BPM, no drums (Alex plays them): 16-bar Stalag bass with turnarounds and a rest bar (loud, leads like K-JAH), 6-bar skank, 10-bar organ bubble, 14-bar quiet FM Bell melody. Odd lengths so it keeps evolving.
  - `dub_hands.py` is the dub engineer: it follows the Deluge's own clock (start/stop with PLAY) and rides mapped knobs. Off-pattern snares (and every 4th backbeat) throw the skank into echo; toms drop the bass to the next bar; every 8th bar a move (bass drop, bass filter sweep, long echo tail on skank + bell, organ/skank drop); 2 bars of no drumming lays out skank + organ until he plays again.
  - Deluge knobs use pickup: a CC sweep must start at the knob's current value, and messages must be paced (about 3 ms apart) or the Deluge drops them. The original Plucky knobs on ch16 did nothing; the bass now has its own knobs on its input channel (ch14: CC8 volume, CC7 filter).
  - Proof (simulated hits, mixer recording): bass drops of about 40 dB land on cue, guard never fired, peak about -18 dB. Balance vs K-JAH: bass leads (good); mids and highs are lighter because K-JAH has drums and vocals, which Alex's kit fills live.
  - To play: load the song while stopped, run `python3 dub_hands.py` in the background with `guard.py`, press PLAY.
  - Open question for Alex: his acoustic drums get no dub reverb/delay. Either a QU-16 FX send on his drum channels, or a Deluge kit row learned to his snare that adds a reverb-drenched rim (not done without his OK).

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
- **Feedback guard** (`guard.py`). Always run it in the background during any jam: it listens to the Deluge on the QU-16 (avfoundation device :5, channels 7+8) and cuts every note (CC 120/123; it does NOT load a safe song, and nobody has checked that this stops a looping sample) if the peak goes above -10 dB or a steady tone hangs for 4 s. Self-test: `python3 guard.py --test`.
- **Deluge echo is on a knife edge.** Clavichord delay feedback via CC: 20 fades fast, 24 fades slowly (long dub tail), 27 runs away and keeps growing. Measure any new echo setting with a single chord before using it (see `tools/` sweep in this commit's notes), never guess.
- **Listening models** (`tools/ears.py`, venv `../ears-venv`, models in `../ears-models`): Meta Audiobox Aesthetics + LAION-CLAP, CPU only (the GPU path crashes Python on this macOS). Not trustworthy yet: it scores all 22 mixer channels mixed together and CLAP warns about missing weights. Fix both and calibrate on known-good and known-bad recordings before relying on it.
- **Brent drone**: `2026.11.12 Brent Drone 4` is the one sent to Brent. Known issue: the tanpura sample loops and keeps ringing after stop; loading another song cuts it. See `songs/brent-drone.md`.

## Earlier

See `CLAUDE.md` (rules, jam checklist, lessons) and `docs/firmware-notes.md` (custom firmware r9, remote commands).
- **Mode composer v1** (`composer/`): `cd composer && python3 server.py`, open http://localhost:8765. Arranging board for talking arrangements with Claude (no triggering). Live arrangement autosaves to composer/songs/current.json; see composer/README.md. Self-check: `node composer/selfcheck.mjs`.
- 2026-11-13: Psych Pop 1 song built (file only, untested); see docs/black-moth.md.

- 2026-11-13: Raga Drone mode from Brent's tanpura.zip (his engine rendered in A). Song SONGS/CLAUDE/2026.11.13 Raga Drone 1.XML, sample SAMPLES/CLAUDE/BRENT_TANPURA_A.wav. See docs/raga-drone.md. upload.py now retries a timed-out chunk.

## 2026-11-14 morning pickup
- New modes tonight: Raga Dub, Steady Drone, Psych Pop 2, Psych Run (all on SoundCloud playlist), Latin World (in progress).
- Latin World 2 (A Dorian, 116): last pass simplified for Alex to find the groove: bass on 1 and 3 with a pickup, congas low on 1 and 3, open tones on 2/4, cabasa 8ths accented on 2 and 4, bell removed, NO dub echo. Not yet played to. Refs (YouTube audio in scratchpad): Trilok Gurtu "Shobharock", Cochemea "Maso Ye'eme", Masekela "Stimela".
- Old SoundCloud uploads of Psych Pop 2 / Psych Run (not in playlist) still up; deleting needs Alex's OK.
- 2026-11-14 ~00:30: Latin World needs an audible, punchy bass. Tried: FM Bell low (too thin, -57 dB in the bass band), Rich Saw Bass copied from Dub Machine (sound block has no params in that song file, near silent), tanpura low (not punchy, note numbers clash with the A Dorian scale check). Next: load a real bass preset from SYNTHS/ on the card into the song (full sound XML), prove it in the 60-250 Hz band on the mixer before telling Alex.
- Bass fix lead: card SYNTHS presets (backup ~/dev/deluge/card-backups/2026-11-09/SYNTHS/, e.g. '000 Rich Saw Bass.XML', '002 Basic Square Bass.XML') are old element-format: <defaultParams> holds the params; in a song those go in the clip's <soundParams>. Also the groove needs a pulse: kick-like low thump on every beat (Alex: 'still doesn't have a pulse').
- Morning start: Latin World 3 has Alex's own pulse on a new kit track '0001 Heavy Echo Drums' (clip 0, 127 BPM). If the save above says 'not in session view', save it first thing. Then: real bass (see bass lead above) under his pulse.

- Stashed for Latin Psych (Alex, 2026-11-14): 4) swap the Moog for the Black Moth detuned saw / Stars pad sounds, 5) a filtered, wobbly vocoder-ish lead.

## 2026-11-14 night: set fixed for tomorrow
- Root cause of "drones play a second then just perc": SAMPLES/CLAUDE/BRENT_TANPURA_A.wav on the card had been replaced by a 5 s file (corrupt upload; MIDI floods "MidiInCore: message queue limit reached" can corrupt transfers, so always byte-verify and retry). Re-uploaded the 60 s original (verified) and, because the Deluge keeps the old copy in memory until a power cycle, also uploaded BRENT_TANPURA_A60.wav and pointed Steady Drone 1 and Raga Drone 6 at it. Old card copies kept in scratchpad/fix/*.orig.XML; 5 s file in samples/BRENT_TANPURA_A.card-5s-backup.wav.
- guard.py stays OFF during sets (it cut held drones).
- Brent Drone 4 needs drone.py (Mac plays the drone, silent until first hit). Verified with simulated hits via a virtual "Preview Kit" port. Not yet self-contained; rebuild as a pure Deluge song is still owed.
- Rehearsed the set (conduct.py) on the mixer: Steady Drone -15, Raga Dub -12, Psych Run -9, Psych Pop -11, Latin Psych -15, Psych Dream -18, Psych Fury -23 dB, all sustained, silence after stop.

## 2026-11-20 night: "Latin funk space" jam (pick up here tomorrow)
Alex liked it and wants to keep working on it. To restart exactly:
1. Deluge: `deluge.py press SESSION_VIEW`, `deluge.py load "SONGS/CLAUDE/2026.11.20 Latin Groove.XML"`, set tempo to 96 (song loads at 100: `knob TEMPO -4`), `press PLAY`.
2. Mixer: Deluge (0x26/27) in Mix 5-6 at 0x54, post-fader (his faders work). ST1 (Logic, CH 0x40) is MUTED since the feedback hunt; FX2 return 0x09 unmuted; Deluge also sent to FX1 at 0x58 (assumed reverb, unconfirmed).
3. Cables: Deluge MIDI OUT -> Grandmother MIDI IN only. Grandmother THRU -> Moog One is UNPLUGGED (it looped back into the Deluge = the first "feedback").
4. `python3 -u groove.py 96 gma perc lead`: Grandmother plays the funk bass (via the song's MIDI track, input ch 14), bass alone 16 bars, then congas + buried shaker build in; percussion re-rolls every 16 bars (he loves that). Lead (Alex's "Mt Wahm!" Minitaur patch, doubled an octave down) enters section 2, every other section, then always from section 7. Tom fills add a run + echo throw; busy playing makes it fuller.
5. Grandmother patch: set by hand (16' saw, low cutoff + env amount, short decay, mid resonance).
Liked: the groove, generative perc changes, Mt Wahm as "closest so far", echo mode. Hated tonight: Noise Lead (static), Detuned Saw lead (self-feedback), Prophet leads, loud shaker (RIDE SIZZLE noise, now buried), canned lead phrases, perc dropping in and out.
Next: (a) lead "more spacey, serious, Shine On" still not nailed; consider a real synth (Moog One) for it. (b) Sound map page of all his synth patches (his idea) so voices are picked by ear/character. (c) Simmons as Latin perc (simmons_latin.py) needs the Simmons on USB.

## 2026-12-06: remote jam with Brent over Zoom
- New skill `/remote-jam` (~/.claude/skills/remote-jam) + `tools/remote_jam.sh`: Brent in Alex's headphones via `tools/zoom_to_phones.py` (BlackHole -> QU USB 17-18 = ST1, ST1 off the mains, big buffer). Took 90 min to find; next time is one pass.
- Misses: Santana Fest 1 quickie (deleted from card, logged in taste.md). Deluge left on a blank new song for Brent to prompt.
- Bridge may still be running after the call: `pkill -f zoom_to_phones; python3 phones.py set logic 00`.
- Later 2026-12-06: Raga Swells 1-6 (overtone swells, meteor floor tom, ice wall, Simmons toms, dub bass on 004 Dubby Bass), shifting tanpura render (samples/TANPURA_A_SHIFT.wav, NOT yet on the card: upload got paused; Raga Swells 6 points at it). Spy Theme 1/2 and Spy Set 1-10 (original spy style; real-instrument presets in presets/). swap.py = fade swaps + vuvuzela; medley.py exists but Alex hates auto-fading. Zoom bridges stopped after Brent left.
