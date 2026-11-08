# Deluge sound engine and parameter reference (community firmware v1.3.0)

Source: `fw-v1.3.0` (tag v1.3.0). All paths are relative to `src/deluge/` unless they start with `src/`. "Inferred" marks anything not read directly in code.

## 1. Value scales you will see

| Scale | Where | Meaning |
|---|---|---|
| 0..50 | most menu params (`src/definitions_cxx.hpp:330`) | the on-screen knob value |
| -25..+25 | pan, pitch (`src/definitions_cxx.hpp:335`) | bipolar menu value |
| -5000..+5000 | patch cable depth (`src/definitions_cxx.hpp:339`), shown as -50.00..50.00 (inferred from x100) | modulation amount |
| knobPos -64..+64 | internal knob position (`src/definitions_cxx.hpp:348-349`) | MIDI CC value - 64; CC 127 = +64 (`io/midi/midi_takeover.cpp:43-61`) |

So CC 0 = min, CC 64 = middle (menu 25), CC 127 = max. Takeover mode (jump / pickup / scale / relative) decides how a CC that disagrees with the current value is applied (`io/midi/midi_takeover.cpp:41+`, `src/definitions_cxx.hpp:602`).

Internally a param value goes through one of four curves (`util/functions.cpp:185-259`):
- **Volume** (squared, for loudness-like params: osc/noise/modulator levels, volume, reverb send, mod FX depth).
- **Linear** (resonance, sustain, fold, morph, delay feedback, FM feedback).
- **Hybrid** (bipolar, centred at 0: pan, pulse width, wavetable position) (`modulation/params/param.h:94-99`).
- **Exp** (frequency/time-like: filter cutoff, pitches, LFO/arp/delay/modFX rates, envelope times; attack is inverted, decay/release use a lookup table, `util/functions.cpp:253-259`).

Neutral (default "centre") values are in `util/functions.cpp:86-172`, e.g. LPF cutoff neutral 2000000, resonance/morph/fold neutral `25*10737418` (menu 25, "room to be quadrupled").

## 2. Track types

`OutputType` = SYNTH, KIT, MIDI_OUT, CV, AUDIO (`src/definitions_cxx.hpp:232-239`).

- **Synth**: one `Sound` (`processing/sound/sound.h`) with voices. Full patched param set (LOCAL + GLOBAL) plus unpatched sound params.
- **Kit**: each row is a `SoundDrum`, a full Sound with its own synth engine, filters and FX (`processing/sound/sound_drum.h`). On top, the kit itself is a GlobalEffectable with its own unpatched FX chain (filters, mod FX, delay, reverb send, sidechain, compressor) (`model/global_effectable/global_effectable_for_clip.cpp:60-160`). MIDI Follow sends CCs to the selected row's Sound, or to the kit-level params when "affect entire" is on (`io/midi/midi_follow.cpp:588-611`). Portamento is blocked on kit rows (`io/midi/midi_follow.cpp:595-597`).
- **Audio track**: GlobalEffectableForClip, same kit-level chain applied to recorded/live audio (`global_effectable_for_clip.cpp:68-80`). Delay saturation is softer (5 vs 8) for audio (`global_effectable_for_clip.cpp:78-80`, `processing/sound/sound.cpp:2505`).
- **MIDI / CV track**: no internal audio. MIDI Follow does not apply internal params to them; CCs go to the melodic-instrument path instead (`io/midi/midi_follow.cpp:999-1010`). CV rendering: `processing/engines/cv_engine.cpp`.
- **Song (master)**: a GlobalEffectable on the master bus: filters, SRR/bitcrush, stutter, pan (`processing/engines/audio_engine.cpp:1077-1110`), and song mod FX/delay (`model/song/song.cpp:2560`). The **reverb is one shared engine**; each track only sets a send (`processing/engines/audio_engine.h:226`).

## 3. Synth architecture

### Synth modes
SUBTRACTIVE, FM, RINGMOD (`src/definitions_cxx.hpp:421-425`; `Sound::synthMode`, `processing/sound/sound.h:143`).

### Oscillators (2 per sound, `kNumSources = 2`, `src/definitions_cxx.hpp:508`)
`OscType`: SINE, TRIANGLE, SQUARE, ANALOG_SQUARE, SAW, ANALOG_SAW_2, WAVETABLE, SAMPLE, DX7, INPUT_L, INPUT_R, INPUT_STEREO (`src/definitions_cxx.hpp:358-371`). Only types up to WAVETABLE can be ring-modulated (`src/definitions_cxx.hpp:373`).
Per-source settings: oscType, transpose, cents, repeatMode, timeStretchAmount, DX7 patch, sample controls (`processing/source.h:36-51`). Oscillator code: `dsp/oscillators/*`; DX7 engine: `dsp/dx/*`.
- **Pulse width** (`oscAPhaseWidth`/`oscBPhaseWidth`) and **wavetable position** (`oscA/BWavetablePosition`) are hybrid bipolar params.
- **Osc sync**: `Sound::oscillatorSync` (`sound.h:150`); osc B is synced to osc A's phase (`model/voice/voice.cpp:1187-1210`).
- **Retrigger phase** per osc: `oscRetriggerPhase`, 0xFFFFFFFF = free-running (`sound.h:163`).

### Samples
`SampleRepeatMode`: CUT, ONCE, LOOP, STRETCH (`src/definitions_cxx.hpp:493-498`). Sample controls: interpolation mode, pitch/speed independent (time-stretch), reversed (`model/sample/sample_controls.h:27-30`). Transpose range -96..+24 semitones (`src/definitions_cxx.hpp:428-429`). Per-note reverse probability is an unpatched param (`reverseProbability`, CC36).

### FM
Two carriers (osc A/B as sines) plus two modulators. Modulator transpose defaults {0, -12}, cents per modulator, and `modulator1ToModulator0` routes mod 2 into mod 1 (`sound.h:135-144`; render in `voice.cpp:1440-1480`). Params: modulator1/2 Volume (amount), modulator1/2 Pitch, modulator1/2 Feedback, carrier1/2 Feedback. In FM mode, envelope 1 volume is applied inside the FM render, not at the VCA step (`voice.cpp:1536-1539`).

### Ringmod
Osc A x osc B (`voice.cpp:1321-1330`), fixed amplitude, compensated for filter gain.

### Noise
One white-noise generator per voice, rendered once for all unison voices (`voice.cpp:1133-1152`). Param `noiseVolume`.

### Unison
`numUnison` 1..8 (`kMaxNumVoicesUnison`, `src/definitions_cxx.hpp:272`; `sound.h:127`), `unisonDetune` default 8, `unisonStereoSpread` (`sound.h:128-129`). Each unison part has its own phase increments via detuners (`voice.cpp:511-520`). Stereo spread only when >1 unison and rendering stereo (`voice.cpp:1115`).

### Polyphony
`PolyphonyMode`: AUTO, POLY, MONO, LEGATO, CHOKE (`src/definitions_cxx.hpp:436-442`). Voice limit `maxVoiceCount` default 8 (`sound.h:121`, enforced `sound.cpp:4914`). Voice priority LOW/MEDIUM/HIGH (`sound.h:152`). Portamento is an unpatched sound param (`portamento`, CC5).

### Per-voice signal path (read from `model/voice/voice.cpp`)
1. Oscillators / samples / FM / ringmod + noise.
2. **Wavefold** (`waveFold`, pre-filter) (`voice.cpp:1517-1520`, `1599-1604`).
3. **Filters** (`filterSet.renderLong[Stereo]`, `voice.cpp:1522`, `1606`).
4. **VCA**: `LOCAL_VOLUME` x envelope 1 (`voice.cpp:988-990`), optional **saturation** (`clippingAmount`, tanh, `sound.h:294-301`).
5. **Pan** at voice level only if something is patched to pan; otherwise at sound level (`sound.cpp:2525-2527`).

### Filters
`FilterMode` (`model/mod_controllable/filters/filter_config.h:25-33`):
- LPF slot: TRANSISTOR_12DB, TRANSISTOR_24DB, TRANSISTOR_24DB_DRIVE (ladders), SVF_BAND, SVF_NOTCH.
- HPF slot: SVF_BAND, SVF_NOTCH, HPLADDER (`filter_config.h:35-40`).
- `FilterRoute`: HIGH_TO_LOW, LOW_TO_HIGH, PARALLEL (`filter_config.h:41-45`).
- Each filter has freq, resonance, morph. Morph's name changes per mode: e.g. "LPF Drive", "HPF FM" (`modulation/params/param.cpp:189-194`). On SVF morph sweeps the response (inferred from name).
- The LPF runs only if drive mode, something is patched to it, cutoff is below max, or morph is above min; HPF similarly (`sound.cpp:2534-2541`).

### Envelopes
4 envelopes (`kNumEnvelopes`, `src/definitions_cxx.hpp:268`), ADSR (HOLD is in the enum but commented out in `modulation/envelope.cpp:47`). Env 1 is hard-wired to amplitude (`voice.cpp:988-990`). Envs 2-4 are free patch sources (default routing of env 2 to filter is inferred, not read).

### LFOs
4 LFOs: LFO1 global, LFO2 per-voice (retriggers on note-on), LFO3 global, LFO4 per-voice (`src/definitions_cxx.hpp:377-395`, `LFO_ID`). Waves: SINE, TRIANGLE, SQUARE, SAW, SAMPLE_AND_HOLD, RANDOM_WALK, WARBLER (`src/definitions_cxx.hpp:397-405`). Each has syncType EVEN/TRIPLET/DOTTED and syncLevel NONE, whole..256th (`modulation/lfo.h:26-33`, `model/sync.h:11-32`). Rate params: lfo1Rate, lfo2Rate, lfo3Rate, lfo4Rate (`modulation/params/param.cpp`, file names).

### Patch cables (mod matrix)
Max 32 cables per sound (`src/definitions_cxx.hpp:276-277`). Sources (`src/definitions_cxx.hpp:298-316`): LFO_GLOBAL_1 (LFO1), LFO_GLOBAL_2 (LFO3), SIDECHAIN, ENVELOPE_0..3, LFO_LOCAL_1 (LFO2), LFO_LOCAL_2 (LFO4), X (MPE/expression X, i.e. pitch bend), Y (MPE Y / mod wheel, inferred), AFTERTOUCH, VELOCITY, NOTE, RANDOM. Each cable has UNIPOLAR/BIPOLAR polarity (`modulation/patch/patch_cable.h:29-32`). Destinations: any LOCAL_* or GLOBAL_* param (patched params); UNPATCHED params cannot be cable targets (`modulation/params/param.h:42-50`, `177-236`). Patching is performed per render in `modulation/patch/patcher.cpp` (`sound.cpp:2445-2447`).

### Sidechain
A sound can send a sidechain hit (`sideChainSendLevel`, `sound.h:118`). The SIDECHAIN source is rendered with `compressorShape` (`sound.cpp:2430-2441`). On kits/audio tracks/song the "sidechain volume" param ducks post-reverb volume directly (`global_effectable_for_clip.cpp:90-105`).

### Arpeggiator
Settings (`modulation/arpeggiator.h:74-96`): mode OFF/ARP, preset OFF/UP/DOWN/BOTH/RANDOM/WALK/CUSTOM (`src/definitions_cxx.hpp:523-531`), note mode UP, DOWN, UP_DOWN, RANDOM, WALK1-3, AS_PLAYED, PATTERN (`:533-543`), octave mode UP, DOWN, UP_DOWN, ALTERNATE, RANDOM (`:545-551`), numOctaves (default 2), step repeats, chord type, sync level/type, randomizer lock. Rate is GLOBAL_ARP_RATE (patched, so LFO-able); gate and all probability/spread/ratchet params are unpatched (`sound.cpp:2461-2475`). Rhythm patterns: `modulation/arpeggiator_rhythms.h`.

## 4. FX chain order

**Synth / kit row (Sound::render, `processing/sound/sound.cpp:2595-2625`)**
voices -> pan -> **SRR + bitcrush** (`:2608`) -> **mod FX** (or **grain**) -> **EQ bass/treble** -> **delay** (`model/mod_controllable/mod_controllable_audio.cpp:152-196`) -> **stutter** (`sound.cpp:2611`) -> **reverb send + post-FX volume** (`:2613`) -> **compressor** only if threshold > 0 (`:2615-2622`).

**Kit / audio track (GlobalEffectableForClip, `global_effectable_for_clip.cpp:113-160`)**
drums/audio -> **saturation** -> **filters** -> **SRR + bitcrush** -> mod FX/grain -> EQ -> delay -> **stutter** -> reverb send + volume + pan + sidechain ducking -> **compressor**.

**Master (`processing/engines/audio_engine.cpp:1077-1110`)**: song filters -> SRR/bitcrush -> stutter -> pan, after the reverb is mixed in.

### Each FX and its params
| FX | Params (file name) | Notes |
|---|---|---|
| Wavefold | waveFold | per-voice, pre-filter |
| Saturation | clippingAmount (setting) | tanh, `sound.h:294-301` |
| Decimation | sampleRateReduction, bitcrushAmount | `mod_controllable_audio.cpp:279` |
| Mod FX | type: NONE, FLANGER, CHORUS, PHASER, CHORUS_STEREO, WARBLE, DIMENSION, GRAIN (`src/definitions_cxx.hpp:409-418`); modFXRate, modFXDepth, modFXFeedback, modFXOffset | `model/mod_controllable/ModFXProcessor.cpp` |
| Grain | depth = grain amount, feedback = randomness, offset = density (`global_effectable.cpp:1205-1213`); rate | tempo-aware, also feeds reverb (`mod_controllable_audio.cpp:198-211`) |
| EQ | bass, treble, bassFreq, trebleFreq | shelf, `mod_controllable_audio.cpp:166-192` |
| Delay | delayRate, delayFeedback; settings pingPong (default on), analog (default off), syncLevel (default 16th), syncType (`dsp/delay/delay.h:66-72`) | feedback limited when `shouldLimitDelayFeedback` (`sound.cpp:2497-2501`) |
| Stutter | stutterRate; settings quantized (default on), reversed, pingPong (`model/fx/stutterer.h:28-32`) | |
| Reverb | send: reverbAmount. Global settings: model FREEVERB/MUTABLE/DIGITAL, room size, damping, width, HPF, LPF (`dsp/reverb/reverb.hpp:14-18`, `73-100`); reverb sidechain (`audio_engine.h:223-230`) | one shared reverb |
| Compressor | compressorThreshold (0 = off); ratio 2:1..256:1, attack 0.5..~70 ms, release 50..~400 ms, sidechain HPF 0..~100 Hz, blend dry/wet (`dsp/compressor/rms_feedback.h:76-160`; `CompParam` `src/definitions_cxx.hpp:566-573`) | |
| Sidechain duck | compressorShape, sidechainCompressorVolume | |

## 5. Full parameter list

Scope: **V** = per-voice patched (LOCAL_*), **S** = sound-wide patched (GLOBAL_*), **U** = unpatched (no cables; knob, automation, CC). **K** = kit/audio/song-level (UNPATCHED_GLOBAL). Enum: `modulation/params/param.h:68-236`. File names: `modulation/params/param.cpp:418-746`. CCs: default MIDI Follow map `io/midi/midi_follow.cpp:169-331` (sound) and `:336-386` (kit/audio/global); defaults can be overridden by a MIDIFollow XML (`midi_follow.cpp:69-71`). CC 89 = mute, CC 90 = solo (`midi_follow.cpp:74-75`).

| Internal | File name | Musical effect | Curve | Scope | CC |
|---|---|---|---|---|---|
| LOCAL_OSC_A_VOLUME | oscAVolume | osc A level | volume | V | 21 |
| LOCAL_OSC_B_VOLUME | oscBVolume | osc B level | volume | V | 26 |
| LOCAL_VOLUME | volume | per-voice level (velocity/env target) | volume | V | none |
| LOCAL_NOISE_VOLUME | noiseVolume | white noise level | volume | V | 41 |
| LOCAL_MODULATOR_0_VOLUME | modulator1Volume | FM mod 1 amount (brightness) | volume | V | 54 |
| LOCAL_MODULATOR_1_VOLUME | modulator2Volume | FM mod 2 amount | volume | V | 56 |
| LOCAL_FOLD | waveFold | wavefolder, harmonics/grit | linear | V | 19 |
| LOCAL_MODULATOR_0_FEEDBACK | modulator1Feedback | FM mod 1 self-feedback (noisy edge) | linear | V | 55 |
| LOCAL_MODULATOR_1_FEEDBACK | modulator2Feedback | FM mod 2 feedback | linear | V | 57 |
| LOCAL_CARRIER_0_FEEDBACK | carrier1Feedback | carrier A feedback | linear | V | 24 |
| LOCAL_CARRIER_1_FEEDBACK | carrier2Feedback | carrier B feedback | linear | V | 29 |
| LOCAL_LPF_RESONANCE | lpfResonance | LPF resonance | linear | V | 71 |
| LOCAL_HPF_RESONANCE | hpfResonance | HPF resonance | linear | V | 82 |
| LOCAL_ENV_0..3_SUSTAIN | env1..4Sustain | sustain level | linear | V | 76 / 79 / 104 / 108 |
| LOCAL_LPF_MORPH | lpfMorph | LPF drive / SVF morph | linear | V | 70 |
| LOCAL_HPF_MORPH | hpfMorph | HPF morph ("HPF FM") | linear | V | 83 |
| LOCAL_OSC_A_PHASE_WIDTH | oscAPhaseWidth | pulse width A | hybrid | V | 23 |
| LOCAL_OSC_B_PHASE_WIDTH | oscBPhaseWidth | pulse width B | hybrid | V | 28 |
| LOCAL_OSC_A_WAVE_INDEX | oscAWavetablePosition | wavetable scan A | hybrid | V | 25 |
| LOCAL_OSC_B_WAVE_INDEX | oscBWavetablePosition | wavetable scan B | hybrid | V | 30 |
| LOCAL_PAN | pan | stereo position | hybrid | V | 10 |
| LOCAL_LPF_FREQ | lpfFrequency | LPF cutoff | exp | V | 74 |
| LOCAL_PITCH_ADJUST | pitch | whole-sound pitch | exp | V | 3 |
| LOCAL_OSC_A_PITCH_ADJUST | oscAPitch | osc A pitch | exp | V | 12 |
| LOCAL_OSC_B_PITCH_ADJUST | oscBPitch | osc B pitch | exp | V | 13 |
| LOCAL_MODULATOR_0_PITCH_ADJUST | modulator1Pitch | FM mod 1 ratio | exp | V | 14 |
| LOCAL_MODULATOR_1_PITCH_ADJUST | modulator2Pitch | FM mod 2 ratio | exp | V | 15 |
| LOCAL_HPF_FREQ | hpfFrequency | HPF cutoff | exp | V | 81 |
| LOCAL_LFO_LOCAL_FREQ_1 | lfo2Rate | LFO2 (per-voice) rate | exp | V | 59 |
| LOCAL_LFO_LOCAL_FREQ_2 | lfo4Rate | LFO4 (per-voice) rate | exp | V | 111 |
| LOCAL_ENV_0..3_ATTACK | env1..4Attack | attack time | exp (inverted) | V | 73 / 77 / 102 / 106 |
| LOCAL_ENV_0..3_DECAY | env1..4Decay | decay time | exp (table) | V | 75 / 78 / 103 / 107 |
| LOCAL_ENV_0..3_RELEASE | env1..4Release | release time | exp (table) | V | 72 / 80 / 105 / 109 |
| GLOBAL_VOLUME_POST_FX | volumePostFX | track volume | volume | S | 7 |
| GLOBAL_VOLUME_POST_REVERB_SEND | volumePostReverbSend | post-reverb level (sidechain duck target) | volume | S | none (61 commented out, `midi_follow.cpp:262-263`) |
| GLOBAL_REVERB_AMOUNT | reverbAmount | reverb send | volume | S | 91 |
| GLOBAL_MOD_FX_DEPTH | modFXDepth | mod FX depth | volume | S | 93 |
| GLOBAL_DELAY_FEEDBACK | delayFeedback | delay amount/repeats | linear | S | 52 |
| GLOBAL_DELAY_RATE | delayRate | delay time | exp | S | 53 |
| GLOBAL_MOD_FX_RATE | modFXRate | mod FX speed | exp | S | 16 |
| GLOBAL_LFO_FREQ_1 | lfo1Rate | LFO1 (global) rate | exp | S | 58 |
| GLOBAL_LFO_FREQ_2 | lfo3Rate | LFO3 (global) rate | exp | S | 110 |
| GLOBAL_ARP_RATE | arpRate | arp speed | exp | S | 51 |
| UNPATCHED_STUTTER_RATE | stutterRate | stutter repeat length | - | U/K | 20 |
| UNPATCHED_BASS / TREBLE | bass / treble | shelf gain | - | U/K | 86 / 87 |
| UNPATCHED_BASS_FREQ / TREBLE_FREQ | bassFreq / trebleFreq | shelf corner | - | U/K | 84 / 85 |
| UNPATCHED_SAMPLE_RATE_REDUCTION | sampleRateReduction | aliasing / lo-fi | - | U/K | 63 |
| UNPATCHED_BITCRUSHING | bitcrushAmount | bit depth crush | - | U/K | 62 |
| UNPATCHED_MOD_FX_OFFSET | modFXOffset | mod FX offset (grain density) | - | U/K | 18 |
| UNPATCHED_MOD_FX_FEEDBACK | modFXFeedback | mod FX feedback (grain randomness) | - | U/K | 17 |
| UNPATCHED_SIDECHAIN_SHAPE | compressorShape | duck curve | - | U/K | 60 |
| UNPATCHED_COMPRESSOR_THRESHOLD | compressorThreshold | compressor amount; 0 = bypass | - | U/K | 27 (sound only; no kit/global CC) |
| UNPATCHED_ARP_GATE | arpGate | arp note length | - | U | 50 |
| UNPATCHED_ARP_RHYTHM | rhythm | arp rhythm pattern | - | U | 42 |
| UNPATCHED_ARP_SEQUENCE_LENGTH | sequenceLength | arp sequence length | - | U | 43 |
| UNPATCHED_ARP_CHORD_POLYPHONY | chordPolyphony | notes per arp chord | - | U | 44 |
| UNPATCHED_ARP_RATCHET_AMOUNT | ratchetAmount | ratchet count | - | U | 45 |
| UNPATCHED_NOTE_PROBABILITY | noteProbability | chance a note plays | - | U | 46 |
| UNPATCHED_REVERSE_PROBABILITY | reverseProbability | chance a sample plays reversed | - | U | 36 |
| UNPATCHED_ARP_BASS_PROBABILITY | bassProbability | chance of lowest note | - | U | 47 |
| UNPATCHED_ARP_SWAP_PROBABILITY | swapProbability | chance to swap steps | - | U | 112 |
| UNPATCHED_ARP_GLIDE_PROBABILITY | glideProbability | chance of glide | - | U | 113 |
| UNPATCHED_ARP_CHORD_PROBABILITY | chordProbability | chance of chord | - | U | 48 |
| UNPATCHED_ARP_RATCHET_PROBABILITY | ratchetProbability | chance of ratchet | - | U | 49 |
| UNPATCHED_ARP_SPREAD_GATE | spreadGate | random gate spread | - | U | 40 |
| UNPATCHED_ARP_SPREAD_OCTAVE | spreadOctave | random octave spread | - | U | 39 |
| UNPATCHED_SPREAD_VELOCITY | spreadVelocity | random velocity spread | - | U | 37 |
| UNPATCHED_PORTAMENTO | portamento | glide time (synth only) | - | U | 5 |
| UNPATCHED_MOD_FX_RATE / DEPTH | modFXRate / modFXDepth | kit/audio/song mod FX | - | K | 16 / 93 |
| UNPATCHED_DELAY_RATE / AMOUNT | delayRate / delayFeedback | kit/audio/song delay | - | K | 53 / 52 |
| UNPATCHED_ARP_RATE | arpRate | kit arp rate | - | K | 51 |
| UNPATCHED_PAN | pan | kit/audio/song pan | - | K | 10 |
| UNPATCHED_LPF_FREQ / RES / MORPH | lpfFrequency / lpfResonance / lpfMorph | kit/audio/song LPF | - | K | 74 / 71 / 70 |
| UNPATCHED_HPF_FREQ / RES / MORPH | hpfFrequency / hpfResonance / hpfMorph | kit/audio/song HPF | - | K | 81 / 82 / 83 |
| UNPATCHED_REVERB_SEND_AMOUNT | reverbAmount | kit/audio reverb send | - | K | 91 |
| UNPATCHED_VOLUME | volumePostFX | kit/audio/song volume | - | K | 7 |
| UNPATCHED_SIDECHAIN_VOLUME | sidechainCompressorVolume | sidechain duck depth | - | K | 61 |
| UNPATCHED_PITCH_ADJUST | pitch | kit/audio pitch | - | K | 3 |
| UNPATCHED_TEMPO | (tempo) | song tempo | - | K | none |

Kit/global CCs reuse the sound CC numbers so one controller layout works on both (`midi_follow.cpp:333-335` comment).

Non-param sound settings (menu / XML only, no CC): synth mode, osc types, transpose/cents, osc sync, retrigger phase, unison count/detune/spread, polyphony mode, max voices, voice priority, filter modes and route, mod FX type, saturation, LFO waves/sync, arp modes/octaves, delay ping-pong/analog/sync, stutter options, reverb model/room/damping/width, compressor ratio/attack/release/HPF/blend, sidechain send.

## 6. Musical cheat sheet (CC numbers are MIDI Follow defaults)

Mapping these to musical outcomes is my inference from what each param does; the CC numbers are read from code.

- **Build / riser**: open LPF cutoff CC74 slowly; raise resonance CC71; speed up LFO1 CC58 if it is cabled to cutoff or pitch; raise delay feedback CC52 and reverb send CC91; shorten stutter at the end CC20; raise HPF CC81 to thin out the bottom; push arp rate CC51 or ratchet amount CC45 / ratchet probability CC49.
- **Drop**: snap HPF CC81 back to 0, LPF CC74 fully open, delay feedback CC52 and reverb CC91 back down, sidechain shape CC60 / (kit) sidechain volume CC61 for pumping.
- **Breakdown**: LPF CC74 down to ~30-40 (CC 40-60), long env1 release CC72 and attack CC73 for pads, reverb CC91 up, note probability CC46 down to thin the pattern, mod FX depth CC93 up for movement.
- **Tension**: HPF resonance CC82, wavetable scan CC25/CC30, FM mod 1 amount CC54 or feedback CC55, osc B pitch CC13 detune against A, arp swap/glide probability CC112/CC113.
- **Warmth**: LPF CC74 down a little, LPF morph/drive CC70 up on the 24dB drive ladder, treble CC87 down, bass CC86 up, chorus/dimension mod FX with depth CC93, delay rate CC53 with analog delay mode on (setting).
- **Grit**: wavefold CC19, bitcrush CC62, sample-rate reduction CC63, FM feedback CC55/CC57, noise CC41, compressor threshold CC27, saturation (clippingAmount, menu only).
- **Per-song FX on everything**: use kit "affect entire" or song-level params; LPF/HPF/stutter/SRR/bitcrush also exist on the master bus (`audio_engine.cpp:1087-1094`).

## Which CC table applies to Alex's Deluge (checked 2026-11-08)

- The CC table above is the v1.3.0 built-in default. `midi_follow.cpp` changed a lot between release_1_1_1 and v1.3.0 (`git diff --stat`: +1528/-340), so do not assume it matches 1.1.1.
- His card has `MIDIFollow.XML` at the root (backup: `~/DelugeBackups/sd-2026-11-08/MIDIFollow.XML`, `<defaults><defaultCCMappings>` with entries like `<oscAVolume>21</oscAVolume>`). That file is the source of truth for the CCs on his device. Read it before sending CCs.
