# FX and mixing

Plain English: FX live at three levels: per sound (each synth/kit row), per clip/kit/audio track ("affect entire"), and per song (master bus, reached with AFFECT ENTIRE on in song/arranger view) [video: aBeeDwukpTs]. Chain order and every param: `../firmware/sound-engine.md` §4.

For Alex: song-level FX are the fastest live moves over his drums: master LPF/HPF sweeps, stutter, reverb throws, and they sit on performance view pads. Delay feedback on his clavichord is a knife edge (delay feedback (CC 52 on his map) at value 20 fades, 24 long tail, 27 runs away; keep it at 24 or below (tools/safe_check.py, agent-playbook.md)) (`docs/status.md`), so measure before using it live.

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
- Excluded: MIDI/CV tracks, empty clips, muted arranger tracks/drums. Loop point markers saved for DAW looping. [doc: audio_export.mdx]
- Writes to the card: an agent must not trigger it without Alex's yes [rule].
Videos [video: yaHdBgO0kJ8, IiwvwLqUmq4; BcfFJ1XAQLk title].

## Mixing out of the box
Mix a finished track and process it in a DAW [video: jAkylGafFqo (RSKT), tccByO_vTW4 title (Bay Mud)]. Alex routes the Deluge into his QU-16 (channels 7+8, `docs/status.md`), so final level checks happen on the mixer.

## Gain staging, loudest clean level (second pass) [video: Bj8W_7SSB5c, Bay Mud, c1.2.1]
Five level stages, in signal order: oscillator level (Shift + osc VOLUME pad; kit samples often already at 50 max) -> kit row level (AFFECT ENTIRE off, row selected, LEVEL gold; or audition + master volume) -> clip/kit/synth master volume (AFFECT ENTIRE on, or SELECT > Master volume; in song row view hold the clip row + LEVEL gold) -> song volume (song view, AFFECT ENTIRE on, LEVEL gold or SELECT > Master volume) -> the hardware output knob.
- Raise inner stages before the output knob; he keeps the output knob between 1/2 and 3/4 because higher clips downstream gear.
- Master compressor (song view, AFFECT ENTIRE on, SIDECHAIN gold) is one-knob threshold + auto makeup by default; 5-10 already gives audible glue and loudness. Press that knob for full mode: upper = threshold, lower = blend / ratio / attack / release / HPF. Blend fully down removes the compressor and lets the DAC clip; he advises leaving it on.
- Per-clip compressors (SELECT > Compressor in a kit) catch drum transients first so the master compressor works less.
For Alex: into the QU-16, set song volume and the master compressor on the Deluge, keep its output knob around 2/3, and gain the QU-16 channels 7+8 from there [inferred from video + docs/status.md routing].

## Effects details from RSKT Video Manual 04 (second pass) [video: UHJwmLQbf0E, official firmware era]
- Gold-knob LEDs flash when a param passes its default (centre) value: an easy way to reset by feel.
- **Delay amount past about the second LED enters self-feedback** and gets very loud fast: keep it low with headphones/PA. Analog delay uses more CPU than digital. For Alex this matches the clavichord knife edge (CC 20/24/27) [video + docs/status.md].
- **Dedicated sidechain trigger**: add a kick row, set its LEVEL to 0 (silent), keep its sidechain SEND (Shift + SEND pad in the sidechain column) at max, and set SEND to 0 on the audible kick. Now pumping follows only the silent row's pattern. The Deluge auto-sets SEND high on kick samples.
- Reverb gold press cycles small/medium/large; full control via Shift + the reverb column (room size, damping, width, pan, amount).
- Stutter: press and hold the gold STUTTER knob; turn it left while held and release, and the rate springs back to centre (turning right does not spring back). RSKT uses stutter mostly to resample rises/fills (Shift + RECORD) for later use.
- Custom gold slots: select a param (e.g. LFO1 rate), select CUSTOM, hold LEARN and turn the gold knob. Default custom 2/3 = decimation/bitcrush. Saturation has no gold slot (Shift + SATURATION pad).
- Record knob automation: RECORD while playing and turn a gold knob. Delete it: Shift + press that gold knob.
- Mod matrix tricks: ENV2 -> filter frequency (negative depth inverts); LFO1 can modulate the **depth of a cable** fed by LFO2 (select the cable, press SELECT, add LFO1); per-voice sources (LFO2, envelopes, velocity) can also modulate a cable's depth when that cable goes to a per-voice param such as filter cutoff, while global sources (LFO1, LFO3, sidechain) can modulate any cable [guide p.123-124; src: gui/menu_item/source_selection.cpp:272-283]; noise level patched to RANDOM gives random hat-like noise hits.

## The 1.3 mod FX and reverb in detail (second pass; no video deep dive exists, so from docs and source)
Reach: Shift + MOD FX TYPE pad (or press the upper gold MOD knob with AFFECT ENTIRE on) to pick the type; Shift + rate/depth/feedback/offset pads in the LFO1/mod FX column (x=12) for the params [src: gui/ui/menus.cpp:1919-1937 map].
- **Warbler** (c1.3): a randomly drifting vibrato plus a comb filter: tape wobble up to "chewed tape". Params rate/depth/feedback/offset. **Tape warble starting point: rate ~15, depth 5-10, feedback 0-2, offset 25** [cf §4.2.4]. Feedback is offered for Warbler (and flanger, phaser, grain) [src: gui/menu_item/mod_fx/feedback.h:30].
- **Dimension** (c1.3): Boss/Roland Dimension-style stereo widening chorus; same controls as chorus (rate, depth, offset; no feedback) [cf §4.2.3; src: gui/menu_item/mod_fx/offset.h:32, feedback.h:30].
- **Grain** (c1.0, reworked c1.3): MOD RATE = grain rate 0.5-180 Hz; DEPTH = grain **Mix** (dry/wet); FEEDBACK = **Pitch Spread** (min: unison and octaves only; higher adds 5ths and multi-octave jumps); OFFSET = **Density** (sparse up to 8 layered grains) [cf §4.2.5; src: gui/l10n/english.json:648-653]. The old 1.0 behaviour RSKT demoed (amount ranges = reversed octave-up / +1 oct / synced) is gone [video: fk2l-3OTRi4 describes c1.0].
- **Warble LFO** (c1.3): the warbler's random wave as an LFO shape for any LFO [cf §4.2.6].
- **Reverb models** (Song or sound FX > Reverb > Model): Freeverb (original), Mutable (Rings, default since c1.1), **Digital** (c1.3) [cl]. Digital is a Dattorro/Lexicon-style plate built on the Mutable engine [src: dsp/reverb/digital.hpp:9-24]. On Mutable and Digital the menu relabels ROOM SIZE as **Time** and WIDTH as **Diffusion** [src: gui/menu_item/reverb/room_size.h:35-39, width.h:35-39]; LPF and HPF only apply to those two [src: gui/menu_item/reverb/lpf.h:37, hpf.h:38]. Digital's decay is capped (0.1-0.9) so the top of the knob no longer rings for half a minute [src: dsp/reverb/digital.hpp:20-24].
For Alex: Digital reverb with its LPF down is a darker plate that sits behind live cymbals; Warbler on a pad or keys clip gives a lo-fi tape feel without touching his drums; both are song-level moves an agent can only make by menu (no default MIDI Follow CC for model/type) [inferred; check MIDIFollow.XML].

## Third pass: details from transcripts
- c1.1 changed the master compressor to reduce clipping, so c1.0 songs may come out at a different level; fix with AFFECT ENTIRE volume or Song menu > master volume [video: k_PtJMUhgh0].
- Stem export gotchas: special characters in a track name stop that file exporting; if a track won't render, turn offline rendering off (exports in real time); cancelling keeps the stems already written. NORMALIZE renders each stem as loud as possible (turn it off to keep your mix levels) [video: yaHdBgO0kJ8, BcfFJ1XAQLk, IiwvwLqUmq4].
- Filters in FM (c1.2) are switched on from the filter section of the FM sound, not the community settings menu [video: IiwvwLqUmq4].
- c1.0 master compressor UI: song view, AFFECT ENTIRE, SIDECHAIN gold knobs: upper sets amount, press upper toggles ONE (auto with makeup gain) / FULL, press lower for attack/release/sidechain HPF/ratio [video: fk2l-3OTRi4, P6d6wghIYNA]. 1.3 layout: see "The 1.3 mod FX and reverb in detail" and settings-and-shortcuts.md.
- Analog delay: press the delay gold knob; high feedback "will hurt your ears" [video: RGRlln8OW1s]. Same knife edge as Alex's CC 24 lesson.

## Pass 4: mod FX, Grain, Digital reverb from the v1.3.0 source and PRs
- Mod FX types in menu order: None, Flanger, Chorus, Phaser, Stereo chorus, **Warble** (shown as Warbler in docs), **Dimension**, **Grain**; default None [src: definitions_cxx.hpp:409-418; processing/sound/sound.cpp:90].
- **Warbler** (PR #2712, m-m-adams): a randomly drifting vibrato plus a comb filter. Depth 0 and feedback 0 = no effect. Feedback = comb filter amount ("super weird" when high); offset = comb length (does nothing at feedback 0); depth = drift on the delay time; rate = speed. Tape warble: rate ~15, depth 5-10, feedback 0-2, offset 25. Stereo automatically when the Deluge renders in stereo (PR #2873).
- **Dimension** (PR #2882): Boss Dimension C style; distinct from chorus even in mono, stereo when rendering in stereo. Selection saved with the song since PR #3572/3573.
- **Grain** (reworked PR #2815): output low-passed to hide pitch artefacts, a little reverb to cover discontinuities, all params scaled across their range. The five old presets became a sliding PITCH SPREAD (more chance of bigger shifts and reverse grains); size became DENSITY (near 0 up to 800% coverage, i.e. 8 grains at once) so rate no longer changes density. Labels: Grain Mix (depth), Pitch Spread (feedback), Density (offset) [src: gui/l10n/english.json:648-653].
- **Grain no longer needs a community setting on 1.3.0**: `EnableGrainFX` was in the 1.2.0 runtime settings (`git show v1.2.0:src/deluge/model/settings/runtime_feature_settings.h` line 60) and is gone from v1.3.0 [src: model/settings/runtime_feature_settings.h:48-74]. RSKT's "enable grain effects" step (c1.0) does not apply; Grain is always in the mod FX list [src: model/global_effectable/global_effectable.cpp:1185-1197].
- Grain fixes after 1.3.0 went to main (PR #4960 memory, #5007 "Fix/ Grain fx"); #4960 and #5007 are worth checking in the next release notes [inferred from merge dates 2026-10-05/13; confirm with `git tag --contains`].
- **Digital reverb** (PR #3277, stellar-aria). Post-release fixes to Mutable/Digital (damping curve #4936, right channel #4856/#4311, HPF on song load #5184/#5186 for release/1.3) [gh pr list].

## Pass 6: Guidebook 4.1 Effects chapter (p.214-233), with what community 1.3 changed
- FX chain per sound: oscillators > HPF/LPF > amp envelope > saturation > decimation/bitcrush > mod FX > EQ > delay > reverb send; kits add the same chain at kit level (no saturation), and the song adds another level plus stutter [guide p.214-215].
- Ranges (official): saturation OFF, 1-15 and **not available at kit level**; decimation and bitcrush 0-50 at sound, kit and song level [guide p.217]. EQ: 2 bands, fixed Q; bass ~0-300 Hz, treble ~2-16 kHz; amount 0-50 with **25 neutral**; frequency 0-50 [guide p.219]. Delay amount (feedback) 0-50, rate 0-50, sync OFF, 2 bar, 1 bar, 2nd ... 128th; analog delay costs more CPU and may reduce voices; ping-pong needs a stereo connection [guide p.222]. Reverb send 0-50 per sound; pan 32L-0-32R; width, damping, size 0-50 shared by the whole song [guide p.225].
- Reverb sidechain (Sound/Song > FX > Reverb > Reverb sidechain > Volume ducking): AUTO (default) borrows the sidechain settings of the sound with the most reverb; 0-50 overrides [guide p.228].
- Mod FX with gold knobs: MOD RATE/DEPTH pair, press upper = cycle type, press lower = which param the lower knob controls (depth/offset for chorus, feedback/depth for phaser, feedback for flanger). **Without AFFECT ENTIRE, in a sound the upper knob moves LFO1 rate and the lower moves vibrato** [guide p.231].
- Stutter is only on the gold knob (no menu, no shortcut pad) in official 4.1 [guide p.232].
- Song view effects: hold a clip pad, press AFFECT ENTIRE, then the gold pairs act on the whole song: mod FX, EQ, delay, reverb, stutter, decimation/bitcrush (custom 2/3) [guide p.233].
Community 1.3 changes to these pages: mod FX now has 7 types (adds stereo chorus, Warbler, Dimension, Grain) [src: model/global_effectable/global_effectable.cpp:1185-1197]; delay sync adds triplet and dotted (c1.0) [cl]; three reverb models instead of one [cl]; stutter has a menu with quantize, direction and a second-layer shortcut (c1.0-c1.3) [cl; PR #3760]; master compressor and per-clip compressors exist (c1.0/c1.1) [cl].

## Pass 10: full word-for-word transcript reads (2026-11-14, era noted per item; check 1.3.0 behaviour where marked unverified)
- Delay horizontal page (c1.3): one page button picks sync type (even / triplet / dotted), another the sync rate (2nd...16th), others amount and rate; ping-pong toggles from a page button. [video: AsiUoHD9Lzk, "тип delay, triplet, dotted", c1.3 nightly]
- Reverb horizontal pages: MODEL (Mutable / Digital ...), and for MI/Digital extra pages with HPF, LPF and reverb sidechain. [video: AsiUoHD9Lzk]
- Master compressor full mode: the gold knob LED ring becomes a gain-reduction meter [video: gxnK2XJthYo] "the LED is now a gain reduction meter" (c1.1).
- Clip/kit/row compressors are in SELECT menu > Compressor (below Arpeggiator), each an independent instance feeding the master compressor; in a clip the SIDECHAIN gold knob is sidechain ducking, not the compressor. Kit-wide: AFFECT ENTIRE on + SELECT > Compressor; per row: AFFECT ENTIRE off, select the row; use the compressor HPF so the kick's lows pass uncompressed [video: gxnK2XJthYo] "it's its own instance of a compressor" (c1.1).
- Negative sidechain amount (bipolar gold since c1.1) makes the sound jump UP with the kick instead of ducking [video: gxnK2XJthYo] "the synth is jumping up with the kick" (c1.1).
- Mutable reverb: room size small/medium/large still on the lower gold press; params Time, Dampen, Diffuse, HPF; low damping + high amount = dark cavernous reverb; reverb model is saved per song (old songs keep Freeverb, new songs default Mutable); reach SELECT > FX > Reverb > Mode [video: gxnK2XJthYo] "saved per song" (c1.1).
- Mix habits: pan two parts sharing a range slightly L/R (not hard, for mono safety); per-row snare saturation around 3-4 (AFFECT ENTIRE off); HPF/EQ out the lows of melodic parts; aim for about -12 dB peaks into the DAW [video: jAkylGafFqo] "saturation ... i think four is pretty good" (official era).
- Stem export from the arranger: every TRACKS stem starts and ends at the same point, so dropping them into a DAW lines up with no sync hit; the grid shows per-track export progress; SONG FX option prints song-level reverb/delay into the stems [video: BcfFJ1XAQLk] "start and end at the same time" (c1.2).
- Song master volume ~20 (song view, AFFECT ENTIRE, LEVEL) as a template headroom setting before turning up the master compressor [video: GQkwBQYBOyc] "set the master volume to 20" (c1.1).
- Master compressor FULL mode: the top gold LED becomes a gain-reduction meter; ratio steps 2:1 up to 256:1; attack 0-63 ms, release 50-363 ms, sidechain HPF 0-102 Hz (shown in Hz; ~102 Hz lets sub kick/bass through uncompressed). Pressing the upper knob again returns to ONE mode with settings remembered and the lower knob back on reverb [video: w7V77KJp5VE "all the way up to 256 to1"; ranges from fw-v1.3.0 community_features.mdx §4.1.1 lines 525-540]
- DELA (alt golden knob delay params, c1.0): pressing the lower delay gold knob cycles the delay sync rate (32nds, 64ths, 128, 256, 512, 1024, then 4ths ...), giving tempo-synced delay on AFFECT ENTIRE kit/song delays that otherwise have no sync shortcut [video: w7V77KJp5VE "switching between sync options"]
- Grain in 1.3/nightly is far cheaper on CPU than 1.2: roughly six Grain instances cost what one did in 1.2 (dev hearsay) [video: pmDlRK_uzLE] "you can use up to like six different grain effects". Brain's "CPU heavy, one track only" note is c1.0-era.
- Grain mix starting point ~15 so it doesn't take over the sound [video: pmDlRK_uzLE] "I usually do kind of a grain mix around 15".
- Stutter reverse/ping-pong live in sound FX > Stutter; a "Use Song Settings" option switches the clip to the song-level stutter settings (SONG > FX > Stutter). Ping-pong with reverse on plays reverse first, then forward [video: pmDlRK_uzLE] "If it's reversed, it will reverse first and then go forward". Checked: `STRING_FOR_USE_SONG` "Use Song Settings" exists in fw-v1.3.0 src/deluge/gui/l10n/english.json:297.
- Stacking mod FX: one mod FX per track, but audio clips set to input = a specific Track can be chained (several audio clips all fed from the same track), each adding its own mod FX/delay/reverb/automation; the source then sounds quieter as it's shared [video: pmDlRK_uzLE] "You can stack effects ... which is something that Deluge could not do before" (nightly; Track input is c1.2).
- Reverb LPF set very low keeps a long Mutable reverb in the background behind the sound [video: pmDlRK_uzLE] "so the reverb really stays in the background".
- Sidechain amount is bipolar: turning the sidechain gold knob the other way (negative) makes the sound LOUDER on each kick instead of ducking. [video: o1Qd8JCBEJ8] "now our bass is getting louder when the kick happens" (c1.1 beta; consistent with c1.1 full -50..+50 gold range, not source-checked).
- Double/triple tracking ("wall of sound"): record the same guitar part on two audio clips, pan hard L and R, a third quieter in the centre; HPF each take and record LPF sweeps per take for an analog feel. [video: e0uYA5MLdp0] "recording the same phrase a couple of times over" (official era)
- Analog delay type (press the delay gold knob) called "safer" than digital at high amounts. [video: RGRlln8OW1s] "analog delay so that'll be a little safer" (c1.x; unverified claim)
- Saturation on bass and drums so they cut through on phone speakers. [video: y9dxRvYyF48] "easier to cut through on smaller speakers" (official era)

## Pass 10: guidebook 4.1 read cover to cover (2026-11-14; [guide p.N] is official 4.1, 1.3.0 differences noted where checked)
- Mono detection: if only the L/MONO jack is plugged (no R, no headphones), everything is summed to mono: panning and ping-pong are off and stereo samples are folded. 1.3.0 same: stereo render only when headphones or R is plugged (or internal recording is happening) [guide p.8; src: src/deluge/deluge.cpp:145-146]. For Alex: the QU-16 feed must use both L and R cables or his ping-pong/pan moves vanish.
- Speaker turns on only when headphones, L and R are all unplugged [src: src/deluge/deluge.cpp:142-143].
- OUTPUT LEVEL (gold) sets main out and headphones together and has no on-screen value [guide p.17].
- Reverb room size is song-wide; reverb has its own sidechain ducking [guide p.85] (already partly in brain).
- Shortcut-pad routes per effect (official): Shift + DELAY column pads AMOUNT / RATE / SYNC / STEREO, then turn SELECT; Shift + REVERB pads PAN / WIDTH / DAMPENING / ROOM SIZE / REVERB SIDECHAIN / AMOUNT; Shift + MOD-FX pads TYPE / RATE / OFFSET (chorus) / FEEDBACK (flanger, phaser) / DEPTH (chorus, phaser); Shift + BASS/TREBLE ADJUST and Shift + BASS/TREBLE FREQUENCY pads for EQ. Menu route for all: SELECT > FX > (Delay | Reverb | Mod-FX | EQ | Saturation/Decimation/Bitcrush) [guide p.218, 220, 223, 226, 230]. 1.3.0: mod FX column pad map at gui/ui/menus.cpp:1919-1937 (already cited in brain).
- EQ on gold knobs: CUTOFF/RES pair, press upper to cycle LPF > HPF > EQ; in EQ mode upper = TREBLE, lower = BASS amount; AFFECT ENTIRE on = whole kit [guide p.221].
- Distortion on gold knobs: CUSTOM 1/2 (factory default) upper = decimation, lower = bitcrush; AFFECT ENTIRE on = whole kit [guide p.218].
- Saturation amount is shown OFF, 1-15 (not 0-50) [guide p.217].
- Reverb room size is shared by the whole song; only the per-sound send (AMOUNT) is per sound [guide p.224-225]. 1.3.0 unchanged for Freeverb; on Mutable/Digital ROOM SIZE is relabelled Time (brain already).
- Stutter in official 4.1: press STUTTER/CUSTOM 1 gold pair, press and hold upper gold to stutter, release to stop; press and turn while held to change length/speed [guide p.232]. 1.3.0 adds a menu and per-clip settings (brain already).
