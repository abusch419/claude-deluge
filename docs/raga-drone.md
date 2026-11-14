# Raga Drone (mode)

From Brent's "raga machine" email (2026-11-13, tanpura.zip): his own tanpura engine (C++, waveguide strings with jivari buzz, Pa-Sa-Sa-low Sa pluck cycle).

- Sample: `samples/BRENT_TANPURA_A.wav` = his engine compiled on the Mac (`render_wav.cpp` + `TanpuraEngine.cpp`, untouched) and rendered `render out.wav 60 110 56` (60 s, Sa = A2 110 Hz, 56 plucks/min), mono 16-bit. Card: `/SAMPLES/CLAUDE/BRENT_TANPURA_A.wav`.
- Song: `songs/2026.11.13 Raga Drone 1.XML`, built by `tools/build_raga_drone.py` from Brent Drone 4. 70 BPM, one 16-bar TANPURA clip (the sample, note C3 = native pitch, one note per loop, no sample looping, release shortened so stop is clean). A sine bass on Sa was tried and dropped: it beat against the tanpura.
- Ceiling: pluck rate is baked into the render, so it doesn't follow tempo. Re-render with a different ppm (4th arg) for another feel, or Sa (3rd arg) for another key.
- His .exe files were never run; only his C++ source was compiled.
- Proven on the mixer 2026-11-13: playing mean -25 dB, max -13 dB; silent within about a second of stop.
- Open: exact tuning on the Deluge is unconfirmed. FFT peaks on the mixer don't line up cleanly with the render (buzz partials move). Trust Alex's ear; tune with `transpose`/`cents` in the builder.
- Preview drummer: `songs/2026.11.13 Raga Drone 1 Drums.XML` adds a DRUMS kit (VD Late acoustic samples, learned to MIDI ch 11 from note 36, so Alex's ch 10 kit can't fire it). `preview_kit.py` follows the Deluge clock: plays the groove on that kit and sends Alex's own kit notes (ch 10: kick 35, snare 38, toms 43/45/48) on a virtual port "Preview Kit", so anything listening to his drums reacts the same. His turn: `pkill -f preview_kit.py`. Hats/cymbals sound only (his don't send MIDI).

## Raga Drone 2: Brent's full drum design on the tanpura (2026-11-13)
- Song `SONGS/CLAUDE/2026.11.13 Raga Drone 2.XML` = Raga Drone 1 Drums with the always-on Sitar note removed, so the drums play the drone.
- Run: `preview_kit.py` (digital drummer), then `python3 drone.py --rules=RAGA.rules.json` (Brent's rules: kick+snare+floor tom toggle, kick wobble, ghost overtones and chord cycle, laser toms, ride brightens, hat darkens). Tanpura is the drone voice (ch 9, note 60 = A); every 25th kick swaps it with Ghostly Sines.
- Live `writeNotes` can't remove a note outside the song's scale (firmware `rowTargetError`), so that one change went through a new song file.
- guard.py was summing L+R (+6 dB) and fired "too loud" constantly, killing drone.py and cutting sound. Now averages; pkill pattern only matches python processes.
- Feedback runaway 2026-11-13: tom echo CC 52 went up to 100 on hard hits (runaway starts ~CC 69). Capped at 55 (toms) / 50 (hat). Song reload was the only thing that silenced it.
- Raga Drone 3: the Detuned Saw Pad (dominant-7 overtone) had delayFeedback 0x30000000 (CC 88), same self-oscillation as Black Moth's lead. Set to 0xD2000000 (CC 41); tested: echo gone 5 s after the notes. Drums cleared.
- Raga Drone 5: kit learned ch10 from note 35 so Alex's kick plays a low clave tick, snare (38) a cabasa shaker, rim (40) a clave, toms (43/45/48) tanpura plucks. Shaker pulse + woody tick clips on HAT NOISE / LASER TOMS. Mac only turns knobs (raga_react brent).
- Raga Dub mode (2026-11-13, Alex: "that's a mode"): Raga Drone 6 + raga_react brent + dub.sh echo throws.
