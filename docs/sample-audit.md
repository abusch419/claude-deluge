# Sample audit (live card, 2026-12-08, 16,402 files)

Covered: Rhodes (6 TAL sets), Wurli, Pianet, pianos, Hammond B3 Jazz/Gospel + M100 (21 zones, static, no Leslie), synth bass, strings, Mellotron, brass, vibes/mallets, sitar loops (Artists/Michael Bulaw).
Real bass: SAMPLES/CLAUDE/EBASS_E/A/D (FreePats fingered, 3 notes, 1 layer); upright = Artists/Leonard Ludvigsen/Double bass Hi/Lo (21 notes, preset 169 Double Bass); Fairlight El.Bass/Double/Ac. (lo-fi).
Guitar: MULTISAMPLE/Telecaster clean only (37 notes, 1 layer).
Gaps: multi-layer electric bass, overdriven/acoustic/funk guitar, real clavinet, combo organ, Leslie organ.
Plan: studio mode first (Deluge clips -> USB MIDI -> Logic Studio Bass / Vintage EP / B3 / Clav), then fill Deluge gaps.

## 2026-12-18: Logic instruments sampled onto the card
Logic project ~/Music/Logic/Deluge Sampling.logicx. grid.mid (tools/render_grid.py: C1-C6 every 3 semitones, vel 100, 4 s on, 2 s off) played live into "Logic Pro Virtual In", then Bounce in Place (ctrl+B; the normal bounce save sheet is blocked for computer use). tools/split_render.py cuts each render (grid origin = first onset mod 6 s), tools/build_multisample.py (CARD=samples/card/) builds presets. Deluge has no velocity layers, so one medium-firm layer.
Card: SAMPLES/CLAUDE/LOGIC/<NAME>/ + SYNTHS/Logic *.XML: Studio Bass (Classic finger), Clav (Classic I, Treble), B3 Slow / B3 Fast (Leslie ~1.2 Hz measured for slow; --sustain envelope, notes 4.6 s so very long holds cut off), Acoustic (Steel String Acoustic, dry), Guitar Drive (Hard Rock), Guitar Clean (Classic Clean). All within a few cents of pitch.
USB sysex copy runs ~40 KB/s (75 MB ~ 45 min); an SD card reader would be faster.
