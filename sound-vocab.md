# Sound vocabulary (English -> this Deluge's real knobs)

Knob names are MIDI Follow params (`python3 follow.py --list`), sent with `python3 follow.py <param> <0-127>` to the **selected** track. "More/less" = about 25 (of 127) unless a number is given. Add a row every time a word lands.

| Alex/Brent says | Knobs (MIDI Follow name) |
|---|---|
| darker / warmer | lpfFrequency down, treble down |
| brighter / sharper | lpfFrequency up, lpfResonance up a little, treble up |
| crunchier / dirtier / more 8-bit | bitcrushAmount up, sampleRateReduction up (both fixed per sound: velocity/LFO can't move them) |
| bigger / wider | reverbAmount up, modFXDepth up (unison/spread are menu-only, file edit) |
| tighter / snappier | envelope times are menu-only on this firmware: file edit or press-through-the-menu; quick fix = hpfFrequency up a bit |
| longer / washier | reverbAmount up, delayFeedback up (CAP 55: runaway starts ~69) |
| slower / faster (drone, glide, arp) | portamento (glide), arpRate, modFXRate, delayRate |
| more noise | noiseVolume up |
| more pitch / less pitch | pitch (whole track), oscAPitch / oscBPitch |
| more echo, "like it's in space" | delayFeedback (<=55) + reverbAmount |
| quieter / louder | volumePostFX |
