# The dub recipe (what worked, 2026-11-12: "so fucking sick")

Alex drums live; the Deluge plays the band; Claude is the dub engineer on the QU-16. Result on SoundCloud: "2026.11.12 Dub Machine Play 6 take 1 (warm drums)".

## Start it
0. QU-16 scene 7 "Dub" holds the whole board setup (incl. the hand-made USB patch: 21-22 = Mix 7-8 echo, 23-24 = Mix 5-6 headphones). `./dub.sh` recalls it first (Bank 1: `B0 00 00, B0 20 00`, then `C0 06`).
1. Deluge: load `SONGS/CLAUDE/2026.11.12 Dub Machine Play 6` (only while stopped). Clock IN is off on the Deluge (so Logic's spacebar doesn't start it).
2. `./dub.sh` (starts guard.py + snare_throw.py). Check the Deluge clock before pressing PLAY; Alex often starts it himself.
3. Logic project `~/Desktop/Claude Jams?.logicx`: all 8 tracks armed (kick in1, snare in2, OH R in3, OH L in4, deluge in7/8, "dub mix" in23-24, echo "Audio 8" in21-22). Never type into Logic via computer-use: letters fire key commands.

## What snare_throw.py does on start (setup())
- FX2 (2-tap delay, "Delay Vocal" preset) send master + return at 0 dB, unmuted; return assigned to LR.
- Kit 1-4 + Deluge 7/8 assigned to FX2, kit pre-fader.
- Headphones = stereo Mix 5-6 via PAFL (ST1 PAFL off). Mix 5-6: kick/snare at max, OH a bit less, Deluge well down (drum mics come in 15-30 dB under the Deluge). NEVER raise the main LR (speakers, wife asleep).
- Mix 7-8 = echo return only (echo stem on USB 21-22). USB 23-24 = Mix 5-6 (what he hears).
- Moves: any snare -> snare echo throw; firmer snare -> whole kit + Deluge throw; every 4 bars a random throw (Deluge / kit / snare+Deluge / whole mix) of random size; small echo bed on the Deluge. NO band drop-outs (he loses the beat).

## Bounce for sharing
Mix from the separate stems in Logic's Media/Audio Files (not the dub-mix track): drums at 40%, overheads low-passed ~5.5k + high-passed 120, kick light tape saturation, snare thinned (HP 280) and NOT saturated (it goes blocky), Deluge -3 dB, echo stem +2 dB, normalize -1 dBFS, 24-bit WAV + 256k MP3. Name `YYYY.MM.DD <Deluge song> take N`. Upload private via Claude in Chrome to soundcloud.com/n/upload (file input), add to "live synth engine generation nov 2026" (share link https://on.soundcloud.com/k2X83NKwL4qmShUrJF), log in docs/archive.md.

## Lessons
- Echo you can't hear is usually monitoring, not the effect: check what the headphones are on (PAFL) before touching the delay.
- The QU-16 can't be queried; set every level/mute/assign explicitly at start. Official protocol: docs/qu16-midi.md.
- The Deluge's own per-sound delay gets buried in a full mix; the mixer echo is the dub sound.
