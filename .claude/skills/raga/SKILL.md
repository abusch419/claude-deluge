---
name: raga
description: Raga Machine - Brent's tanpura drone engine on the Deluge, played inside a raga scale. Use for /raga, "/raga off", "/raga <tweak>" (e.g. "/raga bhairavi", "/raga root D", "/raga more buzz").
---

Defaults come from what we already built (docs/raga-drone.md):
- Drone: `SAMPLES/CLAUDE/BRENT_TANPURA_A60.wav` = Brent's own tanpura engine (waveguide strings, jivari buzz, Pa-Sa-Sa-low Sa cycle) rendered 60 s, **Sa = A2 (110 Hz)**, 56 plucks/min. Track TANPURA (note C3 = native pitch). Proven songs: Raga Drone 6 (kit learned ch10 from 35: kick = low tick, snare = shaker, rim = clave, toms 43/45/48 = tanpura plucks A/E/G) and Raga Dub (+ dub.sh echo).
- Reactions: the kit already reacts on the Deluge itself (toms pluck the tanpura). `raga_react.py` is blocked by the no-Mac-notes hook (it sends notes); do not start it.
- Root: A (baked into the render). Scale: song scale set to the raga.

On: load Raga Drone 6 as the working song if the stack is empty (stopped only), else add the TANPURA track + kit.

Ragas -> Deluge scales (song scale, live via SHIFT+SCALE or file):
- Yaman = LYDIAN (default). Bhairavi = PHRYGIAN. Kafi = DORIAN. Khamaj = MIXOLYDIAN. Asavari = MINOR.
- Bhairav / "morning raga" (double harmonic: b2, 3, b6): not a built-in scale here; use USER scale (learn it from notes) and confirm on the device before promising it.

Tweaks and limits
- "slower drone", "Ma instead of Pa", root change: the pluck rate, string tuning and Sa are baked into the render. Re-render with Brent's engine (`render out.wav 60 <Sa Hz> <ppm>`), upload (ask "go"), point the track at it. Pitch knob can shift it a few semitones live but the buzz smears.
- "more buzz": treble/trebleFreq up, lpfResonance a touch; "darker": lpfFrequency down.
- Meend (slides): `portamento` on any melodic track playing scale notes; gamak = LFO1 -> pitch, small depth (menu/file).
- "kick plucks the drone": that's Raga Drone 6's kit (toms already pluck it); move it to kick by changing the learned note.

## Carry into every new song (Alex 2026-12-06: "apply all of these each time I create one")
When Alex starts a new song in a raga session, build it from the latest Raga Swells (now `songs/2026.12.06 Raga Swells 3.XML`) so it keeps everything:
- Tanpura (170 Sitar track) an octave down (`transpose -12`), darker (lpf knob 30), reverb 22, ENV1 release 30, volume 46.
- Ghostly Sines overtone swells: A/C#/E/G/A rows on 7/11/13/17/19-bar cycles (60% on), vel 45, track vol 13; plus a held low A (row 45) on a 16-bar cycle, vel 60.
- Floor tom (note 43, kit row METEOR) = 8-bit Galaga meteor (`tools/build_meteor_row.py`), medium volume, poly so each plays out.
- Then add whatever the new song asks for. Measure muted on the QU first; save as the next numbered name.
