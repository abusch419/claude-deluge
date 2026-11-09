# Prior art (searched 2026-11-09)

Nobody has published remote clip creation or preset loading for the Deluge, or an AI playing it live.

## Remote control
- The JSON SysEx file API is the only path today. New `newClip` / `loadPreset` tags fit its framing (issue #37).
- Requests longer than 48 bytes on USB port 3 were dropped about half the time (issue #4762). PR #4633 only half fixes it. Keep commands short, or retry with timeouts.
- Maintainers want a companion-tool platform that can change the song (discussion #495), but nothing has shipped.
- Discussion #3379 proposes a MIDI remote-control mode for the pads only. It is just an idea.

## Following tempo
- Only one forum thread asks for drum-trigger clock (forum comment 14297, 2021). It warns about time-stretch artifacts and delay repeats when the tempo moves. Smooth the clock, and avoid long stretched audio clips.
- The Deluge's screen misreads the tempo it's following (issue #4899). Check timing against a recording, not the screen.
- With MIDI clips that have pitch bend, mod wheel or pressure automation, the Deluge froze while following an outside clock (issue #4734, now fixed). Clock and MIDI timing fixes landed in Oct 2026 (#4687, PR #5009). Use a build from after October 2026.
- Nobody has measured how fast the Deluge starts after MIDI Start. We'll measure it ourselves.

## Testing without the hardware
- QEMU Deluge emulator: https://github.com/gramster/delugemu (not reviewed yet). It could test firmware commands without the real Deluge.
- An AI-built Java emulator: discussion #4631.
