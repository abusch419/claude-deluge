# Space mode (2026-11-20): chill drums, pads that do big things, generative bed

Alex: "pink floyd style chill drums ... tap into my spdsx and simmons and have amazing shit happen ... generative stuff behind it ... stays interesting for a long ass time".

Run: Ether 2 loaded, 68 BPM, then `python3 -u space.py` in the background. One script owns all Deluge mutes (don't run bloom.py or edrums.py with it). Ctrl-C/kill unmutes everything and resets the filter.

- Generative bed: every 8/12/16 bars the conductor flips one layer (toms, ride, hat, pad, bells). Drone and pulse never drop; at least 2 layers stay on. Plus the song's own odd-length loops and dice.
- Bloom: overheads loud (full band > -58) or a Simmons cymbal pad: pad/ride/toms in, Deluge into QU-16 echo, saw chord, drone filter opens. Back to calm 3 s after it drops below -66.
- SPD-SX (arrives on Deluge Port 1, ch 10): 60 bell cascade, 61 echo throw on everything (Deluge + kit, 5 s fall), 62 two-bar chord swell, 63 drop to drone/pulse for 2 bars, 64 high shimmer, 65 laser tom fall, 66 filter sweep, 67 pad layer on/off, 68 re-roll the layers.
- Simmons: 38/43/45 play laser toms in key, 46 hat noise, cymbals ride sizzle + bloom.
- Logic in headphones: ST1 (CH 0x40; stereo channels are 40-42, inputs 20-3F) sends pre-fader to Mix 5-6 at 0x58, set 2026-11-20. Silent when Logic is stopped.
