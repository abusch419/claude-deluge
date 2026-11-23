# Driving Alex's QU-16 from the Mac

Ports: send on `QU-16 MIDI In`, listen on `QU-16 MIDI Out` (USB). MIDI channel 1 (B0/90).
Full official doc text: `docs/qu-midi-protocol-v1.9.txt` (source: https://www.allen-heath.com/content/uploads/2023/06/Qu_MIDI_Protocol_V1.9.pdf).

CH numbers: FX send master 1-2 = 00-01, FX return 1-4 = 08-0B, input 1-16 = 20-2F, Main LR = 67.

- Fader: `B0 63 CH, B0 62 17, B0 06 VA, B0 26 07`, VA 00 = -inf, 62 = 0 dB, 7F = +10 dB.
- Input send to FX1/FX2: `B0 63 CH, B0 62 20, B0 06 VA, B0 26 10|11`.
- Mute on: `90 CH 7F, 90 CH 00`. Mute off: `90 CH 3F, 90 CH 00`.
- Delay FX time is settable (ID 48/49, taps VX 05/07); feedback and other FX params are NOT controllable over MIDI.
- NEVER send `B0 63 00, B0 62 5F` (Remote Shutdown: needs a hard power reset).

The mixer does not report state when asked; it only reports controls a person moves. So set what you need (levels, mutes) explicitly at start instead of assuming.

Alex's setup (2026-11-12): snare on input 2, kit inputs 1-4 (inferred from Logic), Deluge on inputs 7-8. FX2 = "2 tap delay". `snare_throw.py` is the mixer dub engineer.

## Send setup (from the manual, applied by snare_throw.py on start)
- Mix Assign: `63 CH, 62 55, 06 01, 26 11` turns an input's FX2 send on.
- Pre/Post: `63 CH, 62 50, 06 01|00, 26 11` = pre|post fader for FX2. Kit inputs are set PRE so the echo works even with drum faders down (he hears the acoustic kit in the room).
- LR Assign: `63 CH, 62 18, 06 01, 26 07` (used on FX2 return, CH 09).
- PAFL select: `63 CH, 62 51, 06 00|01, 26 07` (so the Mac can turn PAFL off).
- Confirmed in Logic's mixer: kick = in 1, snare = in 2, OH R = in 3, OH L = in 4, Deluge = in 7/8.

## Open (2026-11-12 evening)
- Alex monitors on headphones with ST1 PAFL on (ST1 = Logic playback over USB). PAFL solos ST1, so the live board's FX2 return never reaches his ears: that alone explains "no echo" on the snare tonight. Fix: make the main LR mix (live kit + Deluge + FX returns) what he hears, not a PAFL of Logic.
- USB sends to the Mac: 1-16 inputs, 17-18 and 19-20 carry stereo (which is LR vs ST is unconfirmed). Prove the FX2 return shows up on one of them with a source playing before claiming it works.

## Working setup (proven by ear 2026-11-12)
- Alex's headphones = Mix 1 via PAFL (never the main LR: speakers, wife asleep). Mix 5-6 (stereo) holds kit 1-4, Deluge 7-8 and the FX2 return, all pre-fader at 0x58.
- `snare_throw.py` setup() builds that every start: FX2 assign + pre on kit, FX2 master/return at 0 dB and unmuted, ST1 PAFL off, Mix 5-6 PAFL on. It never raises LR.
- Ear test that proved it: Deluge FX2 send 127 for 4 s bursts -> "sick, yes it's working".

- Scene recall: `B0 00 00, B0 20 00, C0 SS` (SS = scene-1). Scene 7 = "Dub" (saved 2026-11-12). Scene 3 = "drumz", the drum recording setup (saved 2026-11-23): recall with `B0 00 00, B0 20 00, C0 02`. Scenes can be recalled but not stored over MIDI.
- FX2 delay time over MIDI (2026-11-13): CH 01, ID 48 (MSB)/49 (LSB), VX 05 left / 07 right, 06 link. 14-bit value ~= 8753 + 2030*log2(ms/100) (manual table: 100ms 44/31, 200ms 54/22, 400ms 64/05, 800ms 73/70, 1.36s 7F/7F). Black Moth 92 BPM: left 652 ms (quarter), right 435 ms (swung). Not yet confirmed by ear that CH 01 is FX2.
