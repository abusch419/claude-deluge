"""Swap the loaded Deluge song gradually: fade the Deluge out of Alex's headphones over 5 s, load the new song
while muted, play, check level, fade back in over 5 s, then a vuvuzela horn in his phones (BlackHole -> zoom_to_phones.py bridge -> ST1; bridge must be running) so he knows.
usage: python3 swap.py "SONGS/CLAUDE/<name>.XML"  |  python3 swap.py --horn  |  python3 swap.py --test"""
import subprocess, sys, time
import numpy as np

def horn(sr=48000, secs=1.6):
    t = np.arange(int(sr * secs)) / sr
    f = 233 * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * t))            # B-flat-ish, wobbly
    ph = 2 * np.pi * np.cumsum(f) / sr
    w = sum(np.sin(k * ph) / k for k in range(1, 14))                # buzzy saw
    env = np.minimum(1, t / 0.08) * np.minimum(1, (secs - t) / 0.25)
    return (0.3 * w / np.abs(w).max() * env).astype(np.float32)     # about -10 dBFS; lands near Brent's loudest voice in the phones

def play_horn():
    import sounddevice as sd
    bh = [i for i, d in enumerate(sd.query_devices()) if d["name"] == "BlackHole 2ch"][0]
    h = horn(); sd.play(np.stack([h, h], 1), 48000, device=bh); sd.wait()   # zoom_to_phones.py carries BlackHole to ST1 (phones only)

def fade(a, b, secs=5, steps=20):
    for i in range(steps + 1):
        v = round(a + (b - a) * i / steps)
        for side in ("delugeL", "delugeR"): subprocess.run(["python3", "phones.py", "set", side, "%X" % v], capture_output=True)
        time.sleep(secs / steps)

def peak():
    import sounddevice as sd
    qu = [i for i, d in enumerate(sd.query_devices()) if d["name"] == "QU-16 Audio"][0]
    q = sd.rec(48000 * 4, 48000, channels=24, device=qu); sd.wait()
    return max(float(20 * np.log10(abs(q[:, c]).max() + 1e-9)) for c in (6, 7))

def run(cmd): return subprocess.run(["python3", "deluge.py", *cmd], capture_output=True, text=True).stdout

def swap(path, level=0x52):
    fade(level, 0)
    if "playing" in run(["state"]): run(["press", "play"])
    for _ in range(3):
        if "view session" in run(["state"]).splitlines()[0]: break
        run(["press", "SESSION_VIEW"]); time.sleep(1)
    print(run(["load", path]).strip()); time.sleep(3); run(["press", "play"]); time.sleep(2)
    p = peak(); print("new song peak %.1f dB" % p)
    if p > -6: print("TOO HOT, leaving it faded out"); return
    fade(0, level); play_horn(); print("swapped")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]:
        h = horn(); assert 0.29 < np.abs(h).max() <= 0.3 and len(h) == 76800; print("ok")
    elif a == ["--horn"]: play_horn()
    else: swap(a[0])
