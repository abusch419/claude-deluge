# Alex's style profile ("Deep Current" favorites)

Read 2026-11-09 from the card backup `~/dev/deluge/card-backups/2026-11-09/SONGS` (read-only). Files: Transmutation Dynamo, Home Without Drums, On It Flows, Lazylaker Snynth (guessed as "Lake Minor"), April 8 Morning (guessed as "Morning Promise"). BPM is computed from `timePerTimerTick`/`timerTickFraction`/`inputTickMagnitude` (formula in docs/firmware/file-formats.md §3).

## Tempo and key
- Tempos: Transmutation Dynamo 122, Home Without Drums 115, On It Flows 120, April 8 Morning 120, Lazylaker Snynth 81.2. So mostly 115-122; one slow outlier.
- Every song has `rootNote="0"` (C) and swing 0. Scales: C major in Home, On It Flows, Lazylaker; C mixolydian in Transmutation Dynamo (modeNote 10); C lydian in April 8 Morning (modeNote 6).
- The real tonal centre is often not C: On It Flows holds an E pedal under G-B-C; Lazylaker sits on D then C with an A-minor arp; Transmutation's lead is G-Bb-F-C. Harmony is modal vamps, not chord changes in the pop sense.

## Rhythm fingerprint
- A recurring 3-3-2 figure: hits at beat 0, 0.75 and 1.5. It is the bass and brass in April 8 Morning (Sweet Mono Bass, WAHBRASS), the lead in Transmutation Dynamo (Distant Porta) and the kick in Home Without Drums (TR-808 at 0, 0.75, 1.5, 2.5).
- Phrases repeat three times and change on the fourth (Transmutation Dynamo's lead: same bar x3, then C6 and Bb5 pushed off the beat at 14.12 and 15.12).
- Odd loop lengths: 3-bar clips (April 8 bass, lead, glockenspiel), 1.5-bar clips (Lazylaker arp, mono bass).
- Bass notes short (about half a beat), with one long held note per phrase (April 8: F#3 held 2.5 and 4.6 beats).

## Sounds
- Synths: 005 Sweet Mono Bass (mono, saw + square sub, unison 4), 204-WAHBRASS, 203-FUNNYCAT, 030 Distant Porta, 144 Sweep Chords, 170 Sitar (sampled), 033 Rich Square, 165 Acid Arp, 160 Synthwave Bass Arp, 023 Analog Mono Wow, plus his own sampled "Moog Gms Glockenspiel" (April 8).
- Kits: 0000 Subotnik (On It Flows, April 8), 000 TR-808 (Home, On It Flows, Lazylaker). Breaks/loop kits (Lumiabreaks, Waterbeats, RSKT Fillz) hold one long note playing a loop.
- Much of the music is audio: Home Without Drums is 20 audio tracks of his own recordings (SAMPLES/Home/A,B,C), and Transmutation Dynamo is mostly kits that each play one long resampled stem. The Deluge is a clip launcher for his recordings as much as a sequencer.

## Effects and layout
- Reverb almost always off at the clip level (`reverbAmount="0x80000000"` on nearly every sound in all four synth songs); flanger is the go-to mod FX; delays are set to ping-pong almost everywhere (pingPong="1" on 30-57 delay tags per song, only On It Flows has two pingPong="0").
- Sections are used as song parts (A/B/C in Transmutation and Home: section 0, 1, 2, 3).
- No synth track had a MIDI input channel set (no `inputMidiChannel` in any of the five).
