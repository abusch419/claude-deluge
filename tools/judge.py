"""Score what the Deluge sounds like right now (QU-16 USB ch 7/8): numbers for the things Alex hears as goofy.
usage: python3 tools/judge.py [seconds] [label]    (appends to docs/judge-log.md)
- dropouts/min: sudden level drops (>18 dB within 30 ms, from a playing level) = jagged/skippy notes
- clicks/min: sample jumps far above the local signal = clicky cut-offs
- low/mid/high %: energy below 250 Hz, 250-4k, above 4k (thin/boomy/harsh)
- rms dBFS / peak dBFS"""
import sys, time, numpy as np, sounddevice as sd

def measure(secs=20):
    qu = [i for i, d in enumerate(sd.query_devices()) if d["name"] == "QU-16 Audio"][0]
    q = sd.rec(int(48000 * secs), 48000, channels=24, device=qu); sd.wait()
    return q[:, 6:8].mean(1)

def score(x, sr=48000):
    win = int(sr * 0.01); n = len(x) // win
    env = 20 * np.log10(np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(1)) + 1e-9)
    loud = env > env.max() - 30
    drops = sum(1 for i in range(n - 3) if loud[i] and env[i] - env[i + 3] > 18)
    d = np.abs(np.diff(x)); ref = np.convolve(np.abs(x), np.ones(480) / 480, "same")[1:] + 1e-6
    clicks = int(((d / ref) > 6).sum() // 50)
    X = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / sr); tot = X[f > 30].sum() + 1e-12
    mins = len(x) / sr / 60
    return {"dropouts/min": round(drops / mins, 1), "clicks/min": round(clicks / mins, 1),
            "low%": round(100 * X[(f > 30) & (f < 250)].sum() / tot), "mid%": round(100 * X[(f >= 250) & (f < 4000)].sum() / tot),
            "high%": round(100 * X[f >= 4000].sum() / tot), "rms": round(float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)), 1),
            "peak": round(float(20 * np.log10(np.abs(x).max() + 1e-9)), 1)}

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        sr = 48000; t = np.arange(sr * 4) / sr; s = 0.3 * np.sin(2 * np.pi * 110 * t)
        gated = s * (np.floor(t * 8) % 2 == 0)                       # hard on/off chops
        assert score(gated)["dropouts/min"] > score(s)["dropouts/min"] + 50; print("ok"); sys.exit()
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 20; label = " ".join(sys.argv[2:]) or "take"
    r = score(measure(secs)); print(label, r)
    open("docs/judge-log.md", "a").write("- %s %s: %s\n" % (time.strftime("%Y-%m-%d %H:%M"), label, r))
