# Generative Deluge songs

Written 2026-11-10. Sources: Alex's card backup `~/dev/deluge/card-backups/2026-11-09/SONGS` (read only), firmware tag `v1.3.0` in `~/dev/deluge/DelugeFirmware` (all file:line below are at that tag unless marked "our branch"), and the web pages linked in section (b).

## In one paragraph

"Generative1" doesn't use any dice. Every note plays every time. It never seems to repeat because each drum row and each synth clip loops at a different odd length (9, 10, 11, 13, 14, 15 and 26 bars), and nearly all of them play pingpong (forward, then backward). Those cycles line up again only after tens of thousands of bars. On top of that sit a few slow free-running LFOs and a "random" mod source that nudges pitch and filter a little on every note. Dice shows up in his other songs: "06.30.26 Random" fills a grid with notes set to 5-35% probability, and "Synth Party", "Sick Beat" and "Gma Midi Ctrl 5" mix probability, iterance and "same coin as the previous note" links with odd row lengths.

## (a) Alex's recipe, from his own songs

### Generative1.XML (saved by firmware 4.1.3)

Drum kit "Subotnik", one clip, `length="5760"` (15 bars; 1 bar = 384 ticks, a note of `0x180` = 384 = one bar). Each row has its own `length` and `sequenceDirection="pingpong"`:

| row (drumIndex) | length | bars | hits |
|---|---|---|---|
| 0 | 4224 | 11 | 1 |
| 1 | (clip) | 15 | 4 |
| 2 | 3456 | 9 | 0 |
| 3 | 3840 | 10 | 1 |
| 4 | 3456 | 9 | 1 |
| 5 | 5376 | 14 | 3 |
| 6 | 4992 | 13 | 1 (long) |
| 7 | (clip) | 15 | 3 |

Synth clips (clip `length`, clip `sequenceDirection`, arp):

| preset | length | bars | direction | arp |
|---|---|---|---|---|
| 167 FM Metallic Bass Arp | 5760 | 15 | pingpong | up, 4 octaves, syncLevel 2 |
| 153 FM Modulation Pad | 9984 | 26 | forward | off |
| 160 Synthwave Bass Arp | 3840 | 10 | pingpong | down, 1 octave, syncLevel 2 |
| 156 Rich FM Pad 3 | 2880 | 7.5 | pingpong | off |
| 165 Acid Arp | 1440 | 3.75 | pingpong | up, 4 octaves, syncLevel 2 |

What each ingredient does, with the code that reads it:

1. **Very sparse notes.** 25 notes in the whole song, each a bar long, 1-4 per row. Two- or three-note chords into an arp; the arp does the moving.
2. **Probability: none.** Every note's last byte is `0x14` = 20 = `kNumProbabilityValues` (100%) (`src/definitions_cxx.hpp:709`). Format here is `noteDataWithLift`: 22 hex chars = pos(8) len(8) vel(2) lift(2) prob(2) (`src/deluge/model/note/note_row.cpp:3523-3524`, decode `:3398-3438`). So this song is deterministic.
3. **Odd per-row lengths (polymeter).** `length` on a noteRow sets `loopLengthIfIndependent` (`note_row.cpp:3253-3256`). Rows without it follow the clip.
4. **Pingpong.** `sequenceDirection` is parsed at `note_row.cpp:3259-3260`; values are forward/reverse/pingpong/obey-parent (`src/deluge/util/functions.cpp:1250-1279`). At each loop end a pingpong row flips direction and bumps its repeat count (`note_row.cpp:2083-2089`, `:2102-2105`). A pingpong row takes 2x its length to return to the start, so the drum cycles are 18, 20, 22, 26, 28, 30 bars. Their least common multiple is 180,180 bars (inferred, arithmetic). At ~120 BPM that is about 100 hours before the kit lines up the same way again (inferred; I did not convert `timePerTimerTick="22"` to BPM).
5. **Free-running LFOs.** Every `lfo1` has `syncLevel="0"` = `SYNC_LEVEL_NONE` (`src/deluge/model/sync.h:23`), so they drift against the bar. Cables: LFO1 to pitch on two synths (amount `0x03D70A3C`, `0x04800000`: small vibrato), LFO1 to FM modulator 1/2 volume, LFO2 to pan.
6. **Per-note random.** Three `random` cables: random to oscA and oscB pitch on "153 FM Modulation Pad" (amount `0x0147AE14`, about 1%: a tiny detune that differs per note), random to `lpfFrequency` on "165 Acid Arp" (`0x0CCCCCC8`, each arp note a slightly different brightness). The random source is a fresh noise value at each note-on (`src/deluge/model/voice/voice.cpp:163`).
7. **Note-tracking timbre.** `note` cables to LPF and FM feedback, so the 4-octave arps change tone as they climb.
8. **Plain stuff he leaves alone:** no swing (`swingAmount="0"`), no automation lanes, C major (`modeNote` 0 2 4 5 7 9 11), arp randomizer not used (file predates it).

### Other songs that look generative

Scan of all `SONGS/*.XML` for notes with probability < 100%, pingpong, rows with their own length, and `random` cables. Highlights:

- **06.30.26 Random.XML** (saved by c1.1.1, his current firmware): all 71 notes below 100%. Probability bytes: 1 (5%) x56, 7 (35%) x10, 6 (30%) x3, 4 (20%) x2. A dense grid of short hits on a kit and "056 FM Bell Modulation" in C minor/dorian-ish (`modeNote` 0 2 3 5 7 9 10), 16-bar clips. Each step rolls its own dice (`src/deluge/model/clip/instrument_clip.cpp:848-851`). Notes on the same step with the same probability share one roll (`:842-846`), so a stacked chord either all plays or all stays silent.
- **Synth Party.XML**: 70 of 138 notes on dice (probability 10-18 = 50-90%), 13 rows with odd lengths (12288 to 33792 ticks: 32 to 88 bars). Bytes 145 and 147 = 128 + 17/19: "follow previous": the note plays only if the earlier note with that probability won (`instrument_clip.cpp:821-829`).
- **Sick Beat.XML**: rows at 4992/5376/5760 (13/14/15 bars, same trick as Generative1) plus probability 10-19, and one byte 29 = legacy iterance preset (20 + 9) (`note_row.cpp:3418-3422`).
- **Gma Midi Ctrl 5/6.XML**: 12 independent row lengths (20-30 bars), 14 random cables, a few follow-previous notes.
- **Euclidean-Playground.XML**: rows at 288/312/336 ticks = 12/13/14 sixteenths against a 4-bar clip. Short polymeter, all 100%.
- Also worth a look: Xmasbreaks (pingpong + reverse + 9 row lengths), Psycamp, Tenebrous Sky, On It Flows.

**His recipe:** pick a scale, write very few long notes, give every row and clip its own odd length (13/14/15 bars, or 12/13/14 steps), set pingpong, let arps with 4 octaves do the melody, add slow unsynced LFOs and a little `random` on pitch or filter. When he wants dice he uses it hard: low probabilities (5-35%) on a dense grid.

## (b) Community techniques

- **Heptagen, "Spring - Minimal Generative Ambient (Deluge Standalone)"**, Synthstrom forum, Jan 2022: https://forums.synthstrom.com/discussion/comment/18320
  - Probability plus iteration ("every 4th out of 7").
  - 15 chord notes over 5 octaves in a 1-bar loop, each 10-20%: full chords, single notes or silence.
  - Every note over 2 octaves held into an arp in random mode, very slow rate, LFO on arp rate so the tempo drifts, slow LFO on note length.
  - Arp fires once per loop, delay repeats it twice before the next one.
  - Reply suggests a random cable to osc pitch for random notes (rough, not musical alone).
- **Same forum, other replies** (summarised by search, not fetched page by page): dense 1-bar pattern at 10% per note so roughly one random note plays per step; use "1 of 4"-style iterance so drums don't go stale. https://forums.synthstrom.com/discussion/comment/10347 , https://forums.synthstrom.com/discussion/comment/10353
- **RSKT - The Capable Musician, "Generating Grooves & Ideas on the Synthstrom Deluge"**: https://www.youtube.com/watch?v=P1XtP77zClA . Description: uses the two LFOs to modulate synth tracks into hi-hat grooves and synth parts. Chapters include "Generating hats", "Modulating LFOs" (LFO modulating LFO), "LFOs on the hat", "Custom mappings". Transcript unavailable: YouTube caption URLs returned empty without a session token and youtubetotranscript.com returned 403. Same channel has "Bloom - RSKT (Deluge, AE Modular, Zoia)" and a long series of Deluge feature tutorials (search results, not opened).
- **Free Beat, "Basic Deluge Generative Jam"**: https://www.youtube.com/watch?v=Bnfa7m_H4zg . Description: drums with shifting row lengths, "you never quite know how the different parts will line up". The same polymeter trick as Generative1. Transcript unavailable (same reason).
- **1[wild]rogue, "generative dystopian soundscape TRACK RUNDOWN"**: https://www.youtube.com/watch?v=W5K3zXahib8 . Chapters: "bass line & note variation via probability", lead, rhythm, arp synth. Transcript unavailable.
- **Tentacles, Eno-inspired Deluge + Eurorack** (Synthtopia): https://synthtopia.com/?p=105842 . "Generative melody created using probability and different lengths."
- **Algoritmarte, "Music for Airports 2/1 on the Deluge"**: https://forums.synthstrom.com/discussion/5316/tutorial-ambient-1-music-for-airports-2-1-on-the-deluge . The Eno tape-loop method (one note per clip, every clip a different length). The forum post only links a video and PDF; details not read.
- **Community arpeggiator docs (randomizer)**: https://mgabor3141.github.io/DelugeFirmware/features/arpeggiator (mirror of the delugecommunity.com docs; delugecommunity.com itself didn't come up in search). Lock, octave/gate/velocity spread, ratchet amount/probability, chord probability, note probability, bass probability, step (swap) probability, glide probability, reverse probability, rhythm (0-50 rest patterns), sequence length. In code: written at `src/deluge/modulation/arpeggiator.cpp:1927-1940`, lock at `:926`, velocity spread at `:608-621`, octave spread at `:859-861`.
- **No Rusty/rskt forum or GitHub posts found.** Search for "rskt deluge" returned nothing relevant; the YouTube channel is the only RSKT source.

## (c) What we can write, and what's missing

### Note-level fields (song file, 1.3.0 format)
1.3.0 writes `noteDataWithSplitProb`: 28 hex chars per note (`note_row.cpp:3591-3616`, read at `:3534-3535`, `:3404-3410`):

| chars | field | values |
|---|---|---|
| 0-7 | pos | ticks (384 per bar) |
| 8-15 | length | ticks |
| 16-17 | velocity | 1-127 |
| 18-19 | lift | 1-127, default 64 (`definitions_cxx.hpp:725`) |
| 20-21 | probability | 1-20 = 5%-100%; +128 = follow previous note with that value |
| 22-25 | iterance | `divisor<<8 | stepBits` (`src/deluge/model/iterance/iterance.cpp:58-70`). `0x0000` off, `0x0001` first loop only, `0x0002` last, `0x0401` = 1st of every 4, `0x0705` = steps 1 and 3 of 7. Checked against the row's repeat count (`iterance.h:27-38`, used at `instrument_clip.cpp:868-875`) |
| 26-27 | fill | 0 off, 1 not-fill, 2 fill (`definitions_cxx.hpp:727-731`). Fill notes play only while the fill button is held (`instrument_clip.cpp:885-893`) |

Row level: `length` (independent loop) and `sequenceDirection` on `<noteRow>`; clip level `sequenceDirection`. Instrument level: arp randomizer attributes (above), LFO `type` (now includes `SAMPLE_AND_HOLD`, `RANDOM_WALK`, `WARBLER`, `src/definitions_cxx.hpp:402-404`) and `syncLevel`, `patchCable source="random"`.

### Live `writeNotes` / `rowSettings` (our firmware branch `claude/newclip`, build `~/dev/deluge/builds/deluge-v1.3.0-gen.bin`, not yet on the device)
- `writeNotes` notes are `[pos,len,vel]` or `[pos,len,vel,prob,iter,fill]` (missing fields use the row defaults). Positions are checked against the row's own length, so a long row can take notes past the clip end.
- `getNotes` returns the extra three fields only when not default (prob 20, iter 0, fill 0), and per row `rowLen` / `dir` when the row has its own length or direction.
- `{"rowSettings":{"clip":i,"y":Y,"length":ticks,"dir":"forward|reverse|pingpong|none"}}` goes through `NoteRow::setLength` and `setSequenceDirectionMode`, the same calls the UI uses. Length equal to the clip length means "follow the clip". A shorter length trims notes past it. Not on the device's undo stack.
- `live.py write 0 36 0:24:100:10:1025:2`, `live.py row 0 36 --length 1536 --dir pingpong`; `undo` restores notes, fields, row lengths and directions.
- Arp randomizer: unpatched params, so MIDI CCs 46-49, 112, 113 already reach some live on 1.3.0 (`docs/firmware/midi-usb-sysex.md` CC table).

Until then: write the song file (with Alex's yes, card writes only), or set probability by hand on the device.

Note for the knowledge base: `docs/firmware/file-formats.md:92` names `noteDataWithSplitProb` but doesn't give the 28-char layout. Add the table above.

## (d) Three new pieces in his style

1. **"Thirteen Fourteen Fifteen" (drums + bell, deterministic).** Kit rows at 13, 14, 15, 11 and 9 bars, all pingpong, 1-3 hits each. One FM bell clip of 26 bars with a 3-note chord into arp up 4 octaves, unsynced LFO1 to pitch (tiny), `random` to LPF. No dice: it evolves for days. Easiest to write via a song file today.
2. **"Rain Grid" (his Random song, with memory).** 16-bar kit grid at 5-20% like "06.30.26 Random", but give the kick a `0x0401` iterance (first of every 4 loops) at 100% so there is an anchor, put fill-only notes (fill=2) on a busy hat row for live hand-played lifts, and link ghost snares to the main snare with follow-previous (prob +128).
3. **"Slow Arp Weather" (Heptagen meets Generative1).** Every scale note over 2 octaves held in one 15-bar pingpong clip into an arp with note probability ~60%, octave spread 2, velocity and gate spread up, randomizer lock off. LFO1 (RANDOM_WALK, unsynced) to arp rate so the tempo breathes; pad clip of 26 bars underneath with random to osc pitch at ~1%. Needs 1.3.0 for the randomizer; Alex is on 1.1.1 (`docs/firmware/README.md`), so either wait for the upgrade or swap the randomizer for per-note probability.
