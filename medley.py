"""Play a list of Deluge songs back to back, ~30 s each, fading through Alex's phones between them.
usage: python3 medley.py <seconds per song> "SONGS/...XML" ..."""
import sys, time, swap
LEVEL = 0x7A
secs = float(sys.argv[1])
songs = sys.argv[2:] if len(sys.argv) > 3 else ["SONGS/CLAUDE/2026.12.06 Spy Set %d.XML" % n for n in range(1, 11)]
for i, s in enumerate(songs):
    swap.fade(LEVEL, 0, secs=3, steps=12)
    if "playing" in swap.run(["state"]): swap.run(["press", "play"])
    for _ in range(3):
        if "view session" in swap.run(["state"]).splitlines()[0]: break
        swap.run(["press", "SESSION_VIEW"]); time.sleep(1)
    print(i + 1, swap.run(["load", s]).strip(), flush=True); time.sleep(2); swap.run(["press", "play"]); time.sleep(1)
    p = swap.peak(); print("  peak %.1f" % p, flush=True)
    if p > -6: print("  TOO HOT, skipping", flush=True); continue
    swap.fade(0, LEVEL, secs=3, steps=12)
    time.sleep(max(0, secs - 13))
print("medley done", flush=True)
