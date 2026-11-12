# Dub style guide for the Deluge script

Goal: the Deluge plays bass, skank, bubble and effects moves that sound like 1970s/80s Jamaican dub while a drummer plays acoustic kit. Numbers are starting points; tune by ear.

Sources fetched for this doc:
- [W-dub] https://en.wikipedia.org/wiki/Dub_music
- [W-onedrop] https://en.wikipedia.org/wiki/One_drop_rhythm
- [W-riddim] https://en.wikipedia.org/wiki/Riddim
- [W-tubby] https://en.wikipedia.org/wiki/King_Tubby
- [W-teng] https://en.wikipedia.org/wiki/Under_Mi_Sleng_Teng
- [W-bambam] https://en.wikipedia.org/wiki/Bam_Bam_(Sister_Nancy_song)
- [W-perry] https://en.wikipedia.org/wiki/Lee_%22Scratch%22_Perry

Anything not tagged with one of these is marked "(from memory)". Most of the BPMs, grids and effect settings are from memory: the fetched pages give history and structure, not numbers.

Grid notation: 16 steps per bar, step 1 = beat 1, steps 1/5/9/13 = beats 1-4. `X` = note on, `-` = rest, `.` = held from the previous note.

## 1. Who to model and what to borrow

| Source | Borrow |
|---|---|
| King Tubby | Vocals out, drums and bass pushed up, parts pulled out and put back [W-dub]. The "big knob" high-pass sweep on his MCI desk, thinning a part down to "a thin squeal" [W-tubby]. Heavy echo, reverb and phase from outboard units [W-tubby]. Spring reverb crash from kicking the unit (from memory). |
| Lee "Scratch" Perry / Black Ark | Four-track bouncing, so a dense, murky, saturated sound [W-perry]. Dub effects printed onto the backing track before vocals [W-perry]. Phaser on everything, hissy tape echo, odd found sounds (from memory). Borrow: a phaser/flanger on the skank and hi-hat, low-passed and slightly dirty overall. |
| Scientist | Listed as a pioneer [W-dub]. From memory: cleaner, more extreme early-80s mixes, big hard reverb on the snare, echoes run into self-oscillation, laser-like sweeps. Borrow: long echo throws that build to feedback then get cut. |
| Augustus Pablo | Brought the melodica to dub [W-dub]. From memory: minor keys, "Far East" modal melodies, sparse. Borrow: an optional melodica-like lead (reedy square/pulse, slight vibrato) playing a minor-pentatonic phrase every 8 or 16 bars. |
| Sly & Robbie | Produced the Bam Bam riddim [W-riddim]. From memory: tight rockers drumming (Sly), heavy, syncopated, short bass (Robbie), early synth drums. Borrow: rockers feel and shorter, punchier bass notes. |
| Sister Nancy "Bam Bam" (1982, Winston Riley) | Built on the Stalag riddim from Ansell Collins' "Stalag 17" (1973/74, Techniques label) [W-bambam]. Borrow: the Stalag bass and organ as a pattern preset. |
| Studio One (Coxsone Dodd) | Real Rock is a Coxsone Dodd riddim, the backing of a 1960s song of that name [W-riddim]. Borrow: warm, round, simple bass lines that get recycled endlessly. |
| Channel One (Hoo-Kim brothers) | Not covered in fetched sources. From memory: "rockers" sound with the Revolutionaries, double-tap militant snare, crisp hi-hat. Borrow: rockers bass with eighth-note drive. |
| Sleng Teng (1985, King Jammy) | Came from a "rock" preset on a Casio MT-40, slowed down by Jammy [W-teng]. Bass line was designed to be easy to toast over [W-teng]. Borrow: a digital dancehall mode with a mono synth bass and drum-machine sparseness. |

## 2. Tempo ranges (all from memory)

| Feel | BPM (quarter note as counted by most DAWs) |
|---|---|
| Roots / one-drop | 66-80 (many classic tunes ~72-76) |
| One-drop counted in "double time" | 132-160 (same music, drummer counts 8ths as beats) |
| Rockers | 70-85 |
| Steppers | 70-80 half-time, or 140-160 when counted double |
| Dub (mix of above) | 65-80 |
| 80s digital dancehall (Sleng Teng era) | 85-100 |
| Later dancehall | 90-110 |

Script rule: carry one internal tempo and allow a "half/double" flag. A drummer playing one-drop at 150 "in 4" and one at 75 are the same groove. The Sleng Teng article confirms only that Jammy slowed it down [W-teng].

## 3. Drum feels and how to detect them

Definitions from [W-onedrop]: one drop has kick and cross-stick together on beat 3, beat 1 empty. Rockers adds kick on every quarter. That page calls steppers kick on every eighth; in practice most players and listeners call steppers four-on-the-floor kick (every quarter) with the snare or rim on 3, and rockers a busier, syncopated kick that still keeps 3 strong (from memory). Treat the naming as fuzzy and detect by kick density instead.

Grids at the slow (half-time) count, one bar:

```
One drop     kick  ---- ---- X--- ----
             rim   ---- ---- X--- ----
             hat   X-X- X-X- X-X- X-X-  (often swung or triplet)
Rockers      kick  X--- ---- X--- --X-  (varies; 3 always hit)
             snare ---- ---- X--- ----
             hat   X-X- X-X- X-X- X-X-  (or 16ths, open hat on the "and")
Steppers     kick  X--- X--- X--- X---
             snare ---- ---- X--- ----
```

Counting: a drummer who feels the tune in double time hears that kick on beats 2 and 4 of a fast bar, which is why many call the one-drop kick "on the 2" or "on the 4". In the slow count it is beat 3. Same grid, two names (from memory).

Detection from MIDI/audio onsets (from memory, heuristic):
- Find the strongest recurring kick+snare coincidence. That onset is beat 3 of the slow bar (or 2/4 of the fast bar).
- Kicks per slow bar: about 1 = one drop, about 4 evenly spaced = steppers, 2-3 irregular with beat 3 always present = rockers.
- Kick on beat 1 with snare on 2 and 4 of the same bar = straight rock/pop backbeat, not reggae; fall back to a plain groove.
- Swing: measure hat 8ths. Ratio near 2:1 = shuffled one-drop; near 1:1 = straight (rockers/steppers usually straighter).
- Use a rolling window of 2-4 bars and add hysteresis (need 2 bars of a new feel before switching), because drummers fill.

## 4. Bass

Register (from memory): electric bass E1-G2, MIDI 28-43, with most roots lines living in 28-40. Fundamentals well below 100 Hz. Mono, low-passed (cutoff around 400-800 Hz), almost no attack click. Octave jumps up to MIDI ~45 as a fill.

Feel: the bass is the melody. It leaves space: beat 1 is often a rest or a pickup lands on it, and there is almost always at least one beat of silence per bar. Notes mix short stabs (one 16th, gate ~60-80%) and held notes (2-4 steps). Velocity flat-ish, 90-110.

Patterns (from memory; reconstructions, not transcriptions; key shown as scale degrees with an example in A minor, root A1 = MIDI 33):

Generic roots one-drop line (i, 1 bar):
```
step  1234 5678 9012 3456
note  ---- X.X- X..- X-X-
deg        1 1  b7    5 b3
```
MIDI: 33 (steps 5-6), 33 (7), 31 (9-11), 28 (13), 36 (15).

Stalag-style (two bars, i then IV-ish; from memory):
```
bar1  X..- --X- X--- X-X-   deg 1 . . 5 1 b3 4
bar2  X..- --X- X--- ----   deg 4 . . 1 4, then rest
```

Real Rock-style (one bar repeated, from memory): rest on 1, short pickup into a held root, a walk down.
```
step  1234 5678 9012 3456
note  --X- X... X-X- X---
deg     5  1     b7 5  b3
```

Sleng Teng-style (digital, from memory): busier repeating 1-bar riff, mostly 16th/8th stabs, ending with a run up into the next bar.

Dub drop in/out (from memory):
- Bass is the last thing to leave and the first to return. Drop it for 1, 2 or 4 bars, usually at the end of an 8-bar phrase, then bring it back on beat 1 (or the pickup) of the next phrase for impact.
- A classic move: everything drops except drums and bass for 8 bars; or bass out, drums only, for 2 bars before the turnaround.
- Do not echo the bass. Keep it dry and centered.

## 5. Skank guitar / keys

- Chop on the offbeats of the slow count: steps 5 and 13 (beats 2 and 4). In double-time count, the "and" of every beat (from memory).
- Chop length: very short, one 16th or less, gate 30-50%. Scratchy, muted, mid-high register.
- Voicings (from memory): triads high on the neck, around MIDI 60-76, three notes, often first inversion. Guitar and piano often double the chop; piano can add a second hit one 16th later (steps 5,6 and 13,14) for a "double skank".
- Effect: light spring reverb, phaser for Perry flavor, echo throws on single chops.

```
skank  ---- X--- ---- X---
double ---- XX-- ---- XX--
```

Organ "bubble" (from memory): Hammond-type, two-handed alternation. Low hand plays the chord on the offbeat 8ths, high hand fills the 16ths in between, short and percussive.
```
step     1234 5678 9012 3456
low      -X-X -X-X -X-X -X-X   (chord, gate ~40%)
high     X-X- --X- X-X- --X-   (higher chord or single notes)
```
Simpler working version: organ chord on every offbeat 16th `-X-X-X-X-X-X-X-X` with accents on 6 and 14. Volume well under the skank.

## 6. Dub mixing moves

Tools named in sources: Roland Space Echo for echo, reverb, dropouts, sound effects and shouted studio noises [W-dub]; the high-pass "big knob" [W-tubby]; phase effects [W-tubby]. Settings below are from memory.

Delay
- Times: quarter note or dotted 8th of the slow tempo. At 75 BPM: quarter = 800 ms, dotted 8th = 600 ms, 8th = 400 ms. Triplet quarter (533 ms) also common.
- Feedback: 30-50% normal; 70-90% for a throw that keeps repeating; push past 100% briefly for runaway self-oscillation, then pull it down or mute the return.
- Tone: band-limited repeats (high-pass ~200 Hz, low-pass ~3 kHz), slightly darker each repeat, slight pitch wobble. Change the delay time while it repeats for the pitch-bend swoop.
- Throws: open the send for one hit only, then close it. Targets: the snare/rim on beat 3 (ours: the drummer's backbeat is acoustic, so throw a Deluge rim or skank instead), a single skank chop, a single organ chord, a melodica phrase end.

Reverb
- Spring reverb, decay 2-3 s, used in hits not as a constant wash. Occasional "spring crash" (short noisy burst) as a transition.

Filter
- High-pass sweep on the whole mix or a part, 20 Hz up to ~1-2 kHz over 1-4 bars, then snap back on beat 1. Low-pass close on skank for a "behind the wall" sound.

Mutes / drop-outs
- Mute groups of parts on bar lines. Common states: full band; drums+bass only; drums only; bass+echo tail only.
- Changes happen on phrase boundaries: every 4 or 8 bars, with the biggest moves on the last 1-2 bars of an 8- or 16-bar section (the turnaround) and the return on beat 1.

Siren and FX
- Rising/falling sine or square siren (LFO 2-6 Hz on pitch), usually entering on the turnaround and feeding the echo. Use sparingly, once per 16-32 bars.

Density guide for a script
- About one noticeable move every 2-4 bars, one big move (dropout, sweep or runaway echo) every 8 bars, never two big moves at once.

## 7. Keys, chords, sections (from memory)

- Keys: minor is common for roots/dub: A minor, E minor, G minor, D minor, C minor. Major tunes often in G, C, D, F, A. Pick keys that keep the bass root inside MIDI 28-40.
- Progressions:
  - One-chord vamp on i (very common in dub).
  - Two-chord vamps: i-iv, i-VII, i-bVI, I-IV, I-V.
  - Four-bar: i-iv-i-V, I-IV-V-IV.
- Chord rhythm: one chord per 1 or 2 bars; two-chord vamps usually 2 bars each or 1 bar each.
- Sections: 4-, 8- and 16-bar blocks. A dub version keeps the song's section map (intro 4/8, verse 8/16, chorus 8) but the engineer decides what plays in each block.
- Riddims are reused under many songs [W-riddim], so the script can loop one riddim for the whole set and vary only the mix.

## 8. Recipe: rules that make it dub, ranked

1. Bass is loud, low, dry and mono, with rests. It carries the tune; leave at least one beat of silence most bars.
2. Lock to the drummer's beat 3 (the kick+rim drop). Never put weight on beat 1 of the slow bar unless the drummer does (steppers).
3. Skank is very short and only on the offbeats (2 and 4 of the slow count). No sustained chords.
4. Mutes and drop-ins on phrase boundaries (every 4/8 bars). Returning parts land on beat 1 of a new phrase.
5. Echo throws, not constant echo. One hit sent to tempo-synced tape-style delay, 30-90% feedback, then closed.
6. Do one big move per 8 bars (high-pass sweep, dropout to drums+bass, runaway echo), timed to the turnaround.
7. Keep it slow: 66-85 BPM in the slow count. Faster feels like ska or pop.
8. Stay on one or two chords. Long vamps let the mix be the arrangement.
9. Darken everything: low-pass the skank and organ, filter the echo repeats, add phaser/spring for Black Ark grit.
10. Use sirens, melodica and FX rarely, once per 16-32 bars, so they stay events.
