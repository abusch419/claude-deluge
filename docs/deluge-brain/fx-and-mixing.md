# FX and mixing

Plain English: FX live at three levels: per sound (each synth/kit row), per clip/kit/audio track ("affect entire"), and per song (master bus, reached with AFFECT ENTIRE on in song/arranger view) [video: aBeeDwukpTs]. Chain order and every param: `../firmware/sound-engine.md` §4.

For Alex: song-level FX are the fastest live moves over his drums: master LPF/HPF sweeps, stutter, reverb throws, and they sit on performance view pads. Delay feedback on his clavichord is a knife edge (CC 20 fades, 24 long tail, 27 runs away) (`docs/status.md`), so measure before using it live.

## Per-sound FX (all official unless noted)
- Distortion: saturation, bitcrush, decimation (sample-rate reduction), **wavefold** (c1.0, pre-filter, own pad between SATURATION and LPF) [cl c1.0].
- EQ: bass, treble (+ bass/treble frequency) [cl c1.1].
- Mod FX: flanger, chorus, phaser, **stereo chorus** (c1.0), **grain** (c1.0, much faster/reworked c1.3), **Warbler** (c1.3), **Dimension** (Boss/Roland style, c1.3). Gold MOD RATE/DEPTH; press knob for type and param. Default mod FX for songs/kits/audio is Disabled since c1.1 [cl].
- Delay: amount/time on gold; upper knob press = ping-pong, lower = digital/analog; alt setting DELA swaps to sync type and sync rate [cf §3.5]. Custom per-sound delay settings in menu [video: aBeeDwukpTs].
- Reverb: models Freeverb (original), **Mutable** (Rings, c1.1 default), **Digital** (c1.3); MI reverb LPF (c1.3); reverb HPF; reverb sidechain (duck); press lower gold on SIDECHAIN/REVERB to cycle room size presets [cl; doc: reference/shortcuts.mdx; video: Z9s4UsW9vpo].
- Compressor per synth/kit/kit row/audio clip (c1.1), blend for parallel (c1.2), grid shortcut + layered threshold/ratio (c1.3) [cl; cf §4.1.1].
- Sidechain: any sound's sidechain amount ducks it from the song's sidechain trigger (kick by default); attack/release/shape/sync [video: Z9s4UsW9vpo]. Sidechain is also a mod source.
- Stutter: STUTTER gold knob (rate), press = engage; quantized to 4th..64th (c1.0); c1.3 per-clip stutter with direction (forward/reverse/ping-pong) and quantize (on by default), song-level settings in SONG > FX > Stutter; stutter rate automatable (c1.0) [cl; cf §3.10].
- Pan, level, vibrato, portamento.

## Song / master
- Master compressor (c1.0): song view, AFFECT ENTIRE on, select SIDECHAIN/REVERB pair; upper gold = one-knob compressor with makeup; press it for full mode (ratio, attack, release, sidechain HPF via lower knob clicks), blend [cf §4.1.1].
- Song menu (c1.1): press SELECT in song/arranger view for song-level params, FX, stutter, active scales, macros, MIDI learn, export audio [cl].
- Song params MIDI-learnable (c1.1) [cl]: hold LEARN + move a controller while the song param menu item is open [cf §3.3 Loopy notes].
- Volume of the whole song via AFFECT ENTIRE + LEVEL in song view (needed after c1.1 compressor change for old 1.0 songs) [cl c1.1].
- VU meter in sidebar (c1.1): see views-and-visualization.md.
- Per-clip mixing in song view: hold a clip pad + turn gold knobs [doc: reference/shortcuts.mdx]. MIDI Follow per-track channels give instant mixer CC control of 16 tracks (c1.3) [cl].

## Audio export / stems (c1.2, more in c1.3)
- Start: SAVE + RECORD while stopped and not recording. Session view exports each clip, arranger exports each track, kit clip view exports each drum (c1.3). Or SONG > EXPORT AUDIO > START EXPORT. BACK cancels (confirm with SELECT) [doc: audio_export.mdx].
- Output: `SAMPLES/EXPORTS/<SONG>/<CLIPS|TRACKS|DRUMS>[##]/` with names like `SYNTH_TRACK_PRESET_120BPM_C-Major_000.WAV` (tempo/key in names c1.3) [doc: audio_export.mdx].
- Config (SONG > EXPORT AUDIO > CONFIGURE EXPORT): normalization (off), export to silence (on, stops after 60 s), song FX (off), offline rendering (on, faster than real time, silent), mixdown (c1.3, arranger only, off), kit FX (drum export) [doc: audio_export.mdx].
- Excluded: MIDI/CV tracks, empty clips, muted arranger tracks/drums. Loop point markers saved for DAW looping.
- Writes to the card: an agent must not trigger it without Alex's yes [rule].
Videos [video: yaHdBgO0kJ8, IiwvwLqUmq4; BcfFJ1XAQLk title].

## Mixing out of the box
Mix a finished track and process it in a DAW [video: jAkylGafFqo (RSKT), tccByO_vTW4 title (Bay Mud)]. Alex routes the Deluge into his QU-16 (channels 7+8, `docs/status.md`), so final level checks happen on the mixer.
