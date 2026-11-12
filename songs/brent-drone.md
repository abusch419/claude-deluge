# 2026.11.10 Brent Drone

Card: /SONGS/CLAUDE/2026.11.10 Brent Drone Success.XML (also saved as Brent Drone.XML) (DRONE A + Stars pad ch7, FM bell ch8, Ghostly Sines ch11).
Play it: load the song, then `python3 drone.py`. Silent until the first drum hit.
- First hit: drone (Stars pad, A + E) comes in. Kick+snare+floor tom dead together toggles it.
- Toms: FM bell on A / E / G.
- Kick: every 25th wobbles the drone; every 5-12 kicks a ghost tone (A major 9, 2-10 s, 60% volume).

# 2026.11.11 Brent Drone 2

Card: /SONGS/CLAUDE/2026.11.11 Brent Drone 2.XML. Same rig, `python3 drone.py`.
- Drone is an octave down (A1 + E2). Each wobble (every 25th kick) moves it to the next waveform: Stars pad, triangle (ch14), saw (ch15), square (ch16).
- Overtones (every 5-12 kicks) follow a chord cycle that restarts every 32 bars (8 bars per chord, Deluge clock or 100 BPM if no clock): A major 9 (Ghostly Sines + Noise Lead track reshaped as pure noise sizzle; FM sounds ignore noise), A7 (Detuned Saw Pad hit, ch12), A minor 6 (Laser Toms), A major (real tanpura sample SAMPLES/CLAUDE/TANPURA_A.wav on ch9, from ragajunglism.org, plus C# on Ghostly Sines). Song: 2026.11.11 Brent Drone 3.

# 2026.11.11 Brent Drone Deluge (current)

Card: /SONGS/CLAUDE/2026.11.11 Brent Drone Deluge.XML (copy in songs/). Run: load it, `python3 drone.py --song`, press play.
- Song plays the 32-bar chord cycle (maj9 sines+noise, 7 saw hit, m6 laser, tanpura+third), softly.
- Drums: first hit brings in a low tanpura drone (SAMPLES/CLAUDE/TANPURA_LOW.wav); every 12th kick wobbles it and moves it to the next tanpura colour (open ch14, dark ch15, chorus ch16).
- Lesson: user samples loaded fine; they were just far too quiet (volume param). Measure via QU-16 Audio ch7/8 (Deluge) before asking Alex to play.

# 2026.11.12 Brent Drone 4 (use this one)

Built from Brent Drone Success (the one Alex liked) plus Brent's prompts, using only sounds that already worked.
Card: /SONGS/CLAUDE/2026.11.12 Brent Drone 4.XML. Run: load it, `python3 drone.py` (no --song). Silent until the first hit, like last night.
- Drone: Stars pad, one octave down (A2+E3), velocity 55. Every 25th kick wobbles it and swaps the waveform: Stars pad <-> sine (Ghostly Sines).
- Overtones every 5-12 kicks at 60%, chord follows a 32-bar cycle: maj9 (sines + noise sizzle), 7 (saw pad fuzz hit with echo), m6 (laser), major (low tanpura sample + C# on sines).
- Toms/ride/hats/combo toggle as last night.
- Measured on the mixer with simulated hits: every element sounds; drone and overtones sit at the same level (mean about -46 dB on QU-16 ch7), toms about 6 dB louder, nothing near clipping.
- 2026-11-12: Alex sent Brent Drone 4 to Brent. Known issue: tanpura sample loops and rings after stop; loading another song cuts it.
