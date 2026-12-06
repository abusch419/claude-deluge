"""Check each sample zone in a Deluge multisample preset: does the file's measured pitch match its root note?
usage: check_samples.py <preset.XML> [...]   prints cents off per zone; |cents| > 30 = mistuned/mislabeled"""
import re, sys, wave, numpy as np
CARD = "/Users/alexandereversbusch/dev/deluge/card-backups/2026-11-09/"

def f0(path, expect):
    w = wave.open(path); sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels(); sw = w.getsampwidth()
    raw = w.readframes(min(n, sr * 2)); dt = {1: np.int8, 2: np.int16, 4: np.int32}.get(sw)
    if dt is None:  # 24-bit
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3); x = (b[:, 0].astype(np.int32) | b[:, 1].astype(np.int32) << 8 | b[:, 2].astype(np.int32) << 16); x = np.where(x >= 2**23, x - 2**24, x).astype(float)
    else: x = np.frombuffer(raw, dt).astype(float)
    x = x.reshape(-1, ch).mean(1)
    seg = x[int(sr * 0.2):int(sr * 0.2) + 32768]
    if len(seg) < 4096 or np.abs(seg).max() == 0: return None
    X = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))); fr = np.fft.rfftfreq(len(seg), 1 / sr); h = X.copy()
    for k in (2, 3, 4): h[:len(X) // k] *= X[::k][:len(X) // k]
    m = (fr > expect / 2.3) & (fr < expect * 2.3); return float(fr[m][h[m].argmax()])

def check(preset):
    s = open(preset).read(); out = []
    for top, fn, tr in re.findall(r'rangeTopNote="(\d+)"\s*fileName="([^"]+)"\s*transpose="(-?\d+)"', s):
        root = 60 - int(tr); hz = f0(CARD + fn, 440 * 2 ** ((root - 69) / 12))
        if hz is None: continue
        midi = 69 + 12 * np.log2(hz / 440); cents = (midi - root) * 100
        out.append((root, round(hz, 1), round(cents)))
    return out

if __name__ == "__main__":
    for p in sys.argv[1:]:
        r = check(p); bad = [x for x in r if abs(x[2]) > 30]
        print(p.split("/")[-1], "zones", len(r), "median cents", int(np.median([x[2] for x in r])) if r else None, "bad", len(bad), bad[:6])
