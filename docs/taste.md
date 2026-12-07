# Alex's taste (the shittiness filter)

Read this before choosing or shaping any sound, part or arrangement. When Alex reacts to something ("ugly", "hurts my head", "love it"), add a line here right away, with the date, what it was and his words. Never reuse anything on the "never again" list without asking him first. This is his ear, not a general measure of what people like.

## Never again

- 2026-11-10 Rich Saw Bass and FM Basic Bass as a bass: "ugly", "thats ugly too".
- 2026-11-10 Anything clipping or near clipping: "something is clipping", "still clipping".
- 2026-11-10 A hi-hat that skips or flams: "that skippy hi hat thing is bothering me".
- 2026-11-11 Synth waveforms (saw, square, driven filters) standing in for a drone: "farting loudly", "terrible".
- 2026-11-11 Leads up high: shrill and loud.
- 2026-11-12 Runaway echo or feedback: "I was about to have my head explode".
- 2026-11-12 A part that comes in on the wrong beat after his fill: "I hated that".
- 2026-11-12 A part that drifts in tempo when he holds steady.
- 2026-11-12 Dub that is quiet with too little delay: "not interesting or dubby enough".

- 2026-11-12 Dub Machine Play (2-bar Stalag bass, skank, organ bubble, 808 one-drop looping with no changes): "sounds boring as hell".

- Untested by Alex (2026-11-12): Dub Machine Play 2 choices: loud Plucky Sync bass, skank and organ quieter, sparse FM Bell melody with echo, 8-bar dub moves.

- Upright/acoustic bass for reggae (2026-11-12: "nobody plays standup in reggae"). Use fingered electric, round, low mids, tone rolled off.
- Swelly bells or pad-like swells in reggae (2026-11-12).
- Bass out of key: always measure the sample's real pitch against its zone root before using it.

- Play 4 song delay at cc24 alone was inaudible in a jam; per-sound delay even at feedback 34 sits 6-16 dB under the dry hit. Echo you can hear needs written echo repeats (notes) plus the delay.

- Liked (2026-11-12): "finally some legit echo" once headphones heard the main mix (ST1 PAFL off) with mixer FX2 throws on the Deluge channels.

- Liked (2026-11-12): the QU-16 FX2 tape-style echo throws on the Deluge channels are "awesome"; the Deluge's own per-sound echo gets buried in the full mix. Dub echo = mixer throws (snare_throw.py), not Deluge delay.

- Never (2026-11-12): raising the main LR fader at night (speakers wake his wife). Headphones run on Mix 1 with PAFL; LR stays down unless he asks.

- Never (2026-11-12): dropping the whole band out for a bar under his drumming (he loses the beat). Keep the groove; echo throws only, not too much.

- LOVED (2026-11-12): jamming for hours while Claude adds and takes away parts and throws things into the QU-16 echo, live, with the groove never dropping out. This is the target experience.

## Liked

- Moogsichord (bass and keys), "pretty and interesting".
- Brent Drone Success (Stars of the Bin pad drone, laser toms) and Brent Drone 4.
- Night Loom Drums and the Work Drift pad and bells.
- Quiet, sparse parts with slow parameter movement: "love it".
- Dub at about 75 BPM with plenty of room for delay.
- Inspiration for dub: GTA3 K-JAH radio (Scientist-era dub), https://www.youtube.com/watch?v=NUOeHoLCisw. Measured: 64-74 BPM, sits around 68-70, bass very loud, keys change per track.

## Principles

- Authentic first, weird later (2026-11-12): build the real roots/dub band (his drums, electric bass, guitar skank, organ bubble, percussion) before any odd sounds.
- Untested by Alex (2026-11-12, Dub Machine Play 3): FreePats CC0 fingered electric bass (Yamaha RBX), Telecaster Clean multisample skank, Linndrum congas + cabasa, VD late rim in heavy reverb, violent dry/soaked dub moves.
- 2026-11-13: Alex liked toms plucking the tanpura sample high (A/E/G) as sympathetic strings: 'nice, that tracks'. Rule: reactive voices should come from the drone's own timbre, not new instruments (no tablas, no hang drums).
- 2026-11-13: Black Moth 2 blessed as a mode (hazy A synths, rough shekere on HAT NOISE swung half-time, wet drums with synced echo, Raga kit, drums buried with sub kick kept). Next ask: same kind of thing, more energetic.
- 2026-11-13: Alex hates the TR-808 clave/woodblock ('awful'). Never use 808 Claves.
- 2026-11-13: Alex hates the TR-808 clave/woodblock ('awful'). Never use 808 Claves (kit RIM and KICK rows still use it in Raga Drone 5/6, Black Moth 2, Moth Run 1).
- 2026-11-14 (Alex, core rule): every mode needs a clear PULSE, a steady low hit he can lock to (he programmed one himself on a "Heavy Echo Drums" kit in Latin World: syncopated hits through the bar). Not that exact pattern, but always something like it. Build the pulse first, before bass lines, pads or percussion colour. A groove without a pulse is "boring, weird, fuzzy, hard to know where the groove goes".
- 2026-11-20 LIKED: echo mode (echo_mode.py): snare accents, tom fills and Simmons cymbals throw the Deluge into the QU-16 tape echo, loudness rides the Deluge level: 'really cool sounding echo stuff'.
- 2026-11-20 NEVER: lead.py on '139 Detuned Saw Pad' (Brent Drone 4 template) self-oscillated its own Deluge delay into feedback that kept going after notes-off and mixer echo off ('Really bad feedback', 'Rug pulled me'). Check a sound's delayFeedback before playing it live; first fix for any feedback = load another song (clears delay buffers).
- 2026-11-20 NEVER: '100 Noise Lead' as a lead: it sounds like static/feedback ('This static feedback is pissing me off'). For a Floyd-style lead use a clean tone, and test it alone before the band.
- 2026-11-20 LIKED: percussion that changes generatively section to section (groove.py re-rolls every 16 bars): 'Keep doing that. Do it generatively.'
- 2026-11-20 NEVER (as is): lead_react.py Prophet 1 Lead answering tom fills with slow canned E-dorian phrases + big reverb: 'ngl the lead sucks ass'. The fill trigger worked (9 answers in 4 min); the melody/sound is what failed.
- 2026-11-20 NEVER: Prophet 4 Flute low-octave lead ('sucks'); Prophet 1 Lead with long release + big reverb ('weirdly reverby like it's in a tube and droning'). Deluge preset leads keep failing for the Shine On lead: next try a real synth (Moog One / Grandmother) played by hand or MIDI.
- 2026-11-20 NEVER: Mt Saw^Square slow serious E-minor part ('terrible'); Ambient Occlusion Lead with glide ('cat like, not quite'). After 4 misses: let Alex pick the lead voice by ear (audition), don't guess.

- 2026-11-23: Latin Funk bass "close" = Worrell-style Minimoog: saw + square sub, ladder filter half open, low resonance, medium pluck, a little glide (groove.py `funk`). "Laser beamy" = too much resonance sweeping; avoid.

- HARD RULE (2026-11-23): never stream notes from the Mac into the Deluge. Music lives in the Deluge clips and plays from its transport; Claude only works it like a human (buttons, knobs, clip launch/mute, song file edits).
- 2026-11-23: Deluge jams use only the Deluge's onboard FX. No mixer FX sends (FX1/FX2) on the Deluge channels.
- Bootsy bass target: real electric bass samples + envelope-filter quack, no synth oscillators, no reverb/delay.
- 2026-11-23 funk synth bass that worked: triangle top + sine sub an octave down (no squares/saws = "abrasive"), filter mostly closed, low resonance, quick filter pluck, 2-voice unison, onboard chorus + a touch of reverb. Latin Funk 3.
- Alex counts 16ths as 1 e + a. "1e" = 16ths 1-2 of the beat, "+a" = 16ths 3-4.
- 2026-11-23 Latin Funk 8 (Alex's keeper): shaker = 808 Maraca (DRUMS/Shaker) in a kit row, only on "+" and "a" of beat 1 (2 hits per bar), row level ~22/50, filters open. Thin and tiny beats shekere/cabasa ("noisy, too thick").
- Deluge SAVE (SAVE then SELECT) writes a new numbered version (Latin Funk 5, 6, 7, 8...), never overwrites. Latest number = latest save.
- Alex likes the funk bass's percussive bite (filter snapping open on each note). Keep it.
- Bass click fix: ENV1 release 0 -> 5 on the funk bass (note endings clicked). Latin Funk 9 = keeper.
- Latin Funk 10 = section A: funk bass + maraca (+ a) + jam block rumba clave (Free slate Percussion Jam BlocksSmf7, row level 20, repeat ONCE). New kit rows default to LOOP: set ONCE.
- Latin Funk 11: section A (blue) = bass + maraca + rumba clave 3-2; section B (pink) = copies with clave reversed 2-3 (16ths 2,4,8,11,14). Launch with the section pads in song view.
- Latin Funk AB: one 2-bar kit clip, bar 1 = A (clave + a on beats 1 and 3), bar 2 = B (rumba clave, last hit moved to e of 4). Loops forever with plain PLAY; no section switching needed.
- Deluge lessons: launching a section starts every clip in it (old muted clips too); the song stops after the last section; SHIFT+turn X for clip length can jump many bars; undo is unreliable for that. Use PLAY, not section pads, unless sections are clean.
- Latin Funk AB 2: Alex set swing to taste on top of the A/B clave (saved in the song).
- Latin Funk AB 5 (keeper 2026-11-23): A bass = root held 2 beats + pickup (octave, b7, 5th) into the bar; B bass = original busy line; Alex likes B a lot.
- Latin Funk AB 6: one 8-bar bassline = groove bar (root held 2 beats + octave/b7/5th pickup) x3, then the busy line as a spice bar; twice. Bass EQ low boost +, bass track volume down so peaks stay ~-6 dB.
- Bass EQ low boost caused a boomy low "feedback" hum on held notes: keep bass EQ flat. Woodblock earworm (AB 8): small filter resonance, quiet 16th ping-pong echo, random->pitch tiny, velocity->filter.
- Alex LOVES the AB 8 jam-block timbre ("asmr-ey"): reuse this recipe for small perc.
- Bass "low feedback" hum = the chorus on the bass. Chorus off fixed it (AB 10). Keep bass chorus off.
- Alex wants the play cursor ON (Slow) to see where he is in the track.
- Bass sub: sine at the same octave as the triangle (not an octave down). An octave-down sine on low E gave a muddy resonance. Latin Funk AB 12 = keeper.
- "Obtuse" = weird you feel but cannot point at (subtle random filter/pan/resonance), not obviously weirder.
- Echo throws are for dub reggae only. Do not suggest them unless Alex asks; suggest effect ideas half as often. Hold off on tying FX to his kick/snare until he asks (2026-11-23).
- Latin Funk AB 20 (keeper): two maracas, dry hard left (level 5, plain + a groove) under the weird one hard right (~10, filter/echo/random). Dry layer keeps the groove pronounced. Back up AB 20 to songs/ when the Deluge is stopped.
- 2026-11-23: Alex calls 119 Stars Of The Bin Pad 'the accordion thing' and wants it gone. Never use it again (also Mt Wahm! as a lead). Fresh BMSR direction: grainy Panic Blooms rock; first new element kept: 098 Saturated Sync fuzz riff, low under the funk.
- 2026-11-23: Moth Funk 9 blessed ('cool as hell'): 140 Slow Aural Swells pad, 8 bars over the Latin Funk bass, Em9 | D/E | A13 | Asus2 x2, vol 10, written chord-by-chord to the bass. Clav-style fuzz (098 Saturated Sync) = miss.
- 2026-11-23: Moth Funk 16 + drum_react.py blessed ("i like it"): starts without the bass, a tom fill (4 tom hits in 1.5 s) brings the bass in on the next downbeat for the finale, another fill takes it out; playing big lifts the Slow Aural Swells pad and reverby 214-SPACEHARP stabs, soft pulls them back. Kit down about 8 dB in his phones so the Deluge perc leads. A Mac-made click from Deluge MIDI clock drifted ("random") - never again.
- 2026-11-23: Supadelic bass = anchoring roots E | D | A | A (x2) on 215-FUNK, vol 18: root on 1, ghost a fifth BELOW on 'a' of 2, root push on '+' of 3. Alex: octave-up ghosts sound weird; keep the bass low and bassy, every note checked against the pad chord. Bass enters at the start of the 3rd 8-bar round (drum_react.py).
- 2026-11-23: Supadelic 6 = keeper ('really cool'): 006 Vaporwave Bass (first use, very hot, vol 6) on the anchoring E|D|A|A roots with low fifth ghosts, Slow Aural Swells pad, reverby harp stabs, maracas/woodblock.
- 2026-11-23: 'clipping' Alex heard = sample clicks, not overs (recording peaked -14 dB). Cause: 808 Maraca row with release 0 cut off every hit (clicks on its grid). Fix: ENV1 release 3 on the row. Rule: every new percussion row gets a short release, not just play-once. Also the phones mix overloaded when Deluge sat at 0 dB in Mix 5-6 with the kit; keep Deluge 0x50 there.

- 2026-12-06 NEVER: "Santana Fest 1" quickie (139 BPM, A mixolydian, 215-FUNK tumbao root/octave/root A|D, FM Bell offbeat A/D stabs, nothing else): Alex "this is gay". Plain bass + bell stabs is not Santana energy.

- 2026-12-06 ask: tanpura overtone changes only every 6-20 bars, slow subtle swells (Ghostly Sines rows A/C#/E/G/A at 7/11/13/17/19-bar cycles, vel 45, track vol 10). Reaction pending.

- 2026-12-06 ICE WALL (Raga Swells 4): 056 FM Bell cascade, C maj pentatonic 96->60, accelerating spill, 47-bar rows, cascades at bars 0/11/29 (~22-36 snare hits apart). Reaction pending.

- 2026-12-06 dub bass (Alex pattern AAAAB B A A B BB / AAAAB B A A B B, quarters): wanted an octave down (A0/B0) and "clean plucks no wiggles": moved off the Ghostly Sines swell track onto 004 Dubby Bass, notes 60% of a quarter.

- 2026-12-06 NEVER: medley that fades the Deluge in and out every 30 s ("you keep fading in and out please stop that"). Stay on one song unless asked.

- 2026-12-06 LOVED: GoldenEye cover (VGMusic MIDI) on Real El Bass + Mellotron Strings + Telecaster carrying the melody, no Deluge drums, Alex drumming a breakbeat over it ("love this"). Mellotron brass melody = "chinese cheap keyboard"; Telecaster playing the distortion riff = "ridiculous".

- 2026-12-06: Linndrum closed hat on every beat as a guide = "annoying". Use a soft low kick on the one (+ quieter on 3) to show the downbeat instead.

- 2026-12-06 NEVER mid-jam: muting the Deluge on the board for level checks ("going in and out of my headphones ... annoying"). While he plays, make changes quietly (low velocity/volume) and raise in steps, measuring live instead of muting.

- 2026-12-06: headphone click = one identical short click on every 16th (mixed high/low/tick tones = "weird noise").

- 2026-12-06: headphone click = one identical short click on every 16th (mixed high/low/tick tones = "weird noise").

- 2026-12-06: when Alex gives an arrangement (ABCDABCDAAA) it plays ONCE and stops, never loops back into the start. Deluge clips loop, so pad rows with silence after the end.

- 2026-12-06 (Alex furious): an arrangement must STOP the Deluge at its end. Silence-padding is not enough (it loops back). Run `endstop.py <bars>` whenever a fixed arrangement plays.
- 2026-12-06 (Alex angry): arrangement sections must be even bar counts. Never add a 1-bar gap that makes a 9-bar phrase. GoldenEye ending he blessed: 2 bars stabs, 2 bars rest, x4 (Arrangement 5, 114 bars).
