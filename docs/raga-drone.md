# Raga Drone (mode)

From Brent's "raga machine" email (2026-11-13, tanpura.zip): his own tanpura engine (C++, waveguide strings with jivari buzz, Pa-Sa-Sa-low Sa pluck cycle).

- Sample: `samples/BRENT_TANPURA_A.wav` = his engine compiled on the Mac (`render_wav.cpp` + `TanpuraEngine.cpp`, untouched) and rendered `render out.wav 60 110 56` (60 s, Sa = A2 110 Hz, 56 plucks/min), mono 16-bit. Card: `/SAMPLES/CLAUDE/BRENT_TANPURA_A.wav`.
- Song: `songs/2026.11.13 Raga Drone 1.XML`, built by `tools/build_raga_drone.py` from Brent Drone 4. 70 BPM, one 16-bar TANPURA clip (the sample, note C3 = native pitch, one note per loop, no sample looping, release shortened so stop is clean). A sine bass on Sa was tried and dropped: it beat against the tanpura.
- Ceiling: pluck rate is baked into the render, so it doesn't follow tempo. Re-render with a different ppm (4th arg) for another feel, or Sa (3rd arg) for another key.
- His .exe files were never run; only his C++ source was compiled.
- Proven on the mixer 2026-11-13: playing mean -25 dB, max -13 dB; silent within about a second of stop.
- Open: exact tuning on the Deluge is unconfirmed. FFT peaks on the mixer don't line up cleanly with the render (buzz partials move). Trust Alex's ear; tune with `transpose`/`cents` in the builder.
