---
name: meteorite-triggers
description: 8-bit arcade meteor/explosion sounds (Galaga-style zaps and pixel booms) played by Alex's drum triggers. Use for /meteorite-triggers, "/meteorite-triggers off", or "/meteorite-triggers <tweak>".
---

Goal: every drum hit is a little pixel rock streaking in and bursting. Stacks with others via /stack (owns one kit track only).

Default recipe (real params; first draft, tune by ear with Alex: sounds designed on paper come out wrong)
- Track: KIT "METEOR" learned as a whole to MIDI ch 10 from note 35, so Alex's triggers play it on the Deluge itself (per-row MIDI learn did not work; kit-level `<MIDIInput channel="10" note="35" />` did, Raga Drone 5). Rows: 35 kick, 36-37 spare, 38 snare, 39 spare, 40 rim, 41-42 spare, 43/45/48 toms.
- Each row = a synth sound (not a sample): osc A square (`oscAPhaseWidth` for the pulse), `noiseVolume` up, ENV1 attack 0, decay short-medium, sustain 0, release short.
- Pitch fall: ENV2 patched to pitch (patch cable env2 -> pitch), ENV2 attack 0, decay ~100-300 ms; cable depth sets 1-3 octaves. Velocity patched to that cable's depth and to volume (harder = bigger fall, louder).
- Impact burst: noise through its own short env is not separately enveloped on the Deluge (noise shares ENV1); the "burst at the end" is approximated by a second short row-layer... closest real thing: higher noiseVolume on kick/snare plus lpf patched from ENV2 so the noise opens as the pitch lands.
- Lo-fi: `bitcrushAmount` high, `sampleRateReduction` medium (fixed per row: velocity/LFO cannot drive them on this firmware).
- Rows: kick = lowest start pitch, deepest fall, most noise; snare = mid boom; toms 43/45/48 = three falling starts a 3rd apart (tom roll = meteor shower).
- Cymbals/hats: Alex's cymbals and hats have no triggers (only kick/snare/rim/toms send MIDI). Laser zaps go on the Simmons pads only if it is wired into the Deluge (today it is USB to the Mac only).

Build: write `tools/build_meteor.py` -> KITS/CLAUDE/METEOR.XML, add as a track (stack: On). Prove on the mixer with simulated hits (preview_kit.py style) before Alex hears it.

Tweaks: "longer fall" (ENV2 decay, file), "more crunch" (bitcrushAmount/sampleRateReduction +25), "less noise, more pitch" (noiseVolume down, pitch cable deeper), "toms a descending scale" (row transposes), "echo like in space" (delayFeedback <=55 + reverbAmount).
