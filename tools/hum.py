"""Sing or hum a phrase, get it as notes in a Deluge clip.
usage: hum.py in.wav song.XML out.XML "track preset name" [--start SEC] [--octave N] [--scale 0,2,3,5,7,8,10] [--root 57]
       hum.py --test"""
import re, sys
import numpy as np, librosa
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_ether import rows_xml
from build_from_midi import rows

BEAT, BAR, S16 = 1536, 6144, 384


def song_bpm(x):
    t = int(re.search(r'timePerTimerTick="(\d+)"', x).group(1))
    f = int(re.search(r'timerTickFraction="(-?\d+)"', x).group(1)) % 2**32
    return 1722.66 / (t + f / 2**32)


def transcribe(y, sr, bpm, start=0.0, scale=None, root=0, octave=0):
    hop = 256
    f0, voiced, _ = librosa.pyin(y, fmin=65, fmax=1050, sr=sr, frame_length=2048, hop_length=hop)
    midi = np.where(voiced, librosa.hz_to_midi(np.nan_to_num(f0, nan=1.0)), np.nan)
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=hop)[0][:len(midi)]
    dt = hop / sr
    notes, cur = [], None
    for i, m in enumerate(np.append(midi, np.nan)):
        n = None if np.isnan(m) else int(round(m))
        if cur and (n is None or abs(m - np.median(cur[3])) > 0.7):
            notes.append(cur); cur = None
        if n is not None and cur is None:
            cur = [m, i, i, []]
        if cur:
            cur[2] = i; cur[3].append(m)
    out = []
    peak = max(rms.max(), 1e-6)
    for _, a, b, ms in notes:
        if (b - a + 1) * dt < 0.08: continue
        p = int(round(np.median(ms))) + 12 * octave
        if scale:
            p = min((q for q in range(p - 6, p + 7) if (q - root) % 12 in scale), key=lambda q: abs(q - p))
        s = round(((a * dt - start) * bpm / 60 * BEAT) / S16) * S16
        l = max(S16, round(((b - a + 1) * dt * bpm / 60 * BEAT) / S16) * S16)
        v = int(55 + 60 * min(1, rms[a:b + 1].mean() / peak))
        if s >= 0: out.append((p, s, l, v))
    merged = []
    for n in out:
        if merged and merged[-1][1] == n[1]:
            if n[2] > merged[-1][2]: merged[-1] = n
            continue
        merged.append(n)
    return merged


def write(x, track, notes):
    bars = max(1, -(-max(s + l for _, s, l, _ in notes) // BAR))
    L = bars * BAR
    m = re.search(r'<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(track), x, re.S)
    c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % L, m.group(0), 1)
    new = rows_xml(rows([(p, s, min(l, L - s), v) for p, s, l, v in notes]), L)
    c = re.sub(r"<noteRows>.*?</noteRows>", lambda _: new, c, 1, flags=re.S) if "<noteRows>" in c else c.replace("</columnControls>", "</columnControls>\n\t\t\t" + new, 1)
    return x[:m.start()] + c + x[m.end():], bars


def test():
    sr, bpm = 44100, 70
    want = [(57, 0, 2), (60, 2, 2), (64, 4, 4), (62, 8, 2), (60, 10, 6)]
    y = np.zeros(int(sr * 16 * 60 / bpm / 4) + sr)
    for p, s16, l16 in want:
        a, n = int(s16 * 15 / bpm * sr), int(l16 * 15 / bpm * sr * 0.9)
        t = np.arange(n) / sr
        hz = librosa.midi_to_hz(p) * 2 ** (0.3 * np.sin(2 * np.pi * 5.5 * t) / 12)
        ph = 2 * np.pi * np.cumsum(hz) / sr
        y[a:a + n] += 0.3 * (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * np.minimum(1, t / 0.02)
    y += 0.003 * np.random.default_rng(1).standard_normal(len(y))
    got = [(p, s // S16, l // S16) for p, s, l, _ in transcribe(y, sr, bpm)]
    print(got)
    assert [g[0] for g in got] == [w[0] for w in want], got
    assert [g[1] for g in got] == [w[1] for w in want], got
    print("ok")


if __name__ == "__main__":
    if sys.argv[1] == "--test": test(); sys.exit()
    args = sys.argv[1:]
    opt = lambda k, d: type(d)(args[args.index(k) + 1]) if k in args else d
    wav, src, dst, track = args[:4]
    x = open(src).read()
    bpm = song_bpm(x)
    y, sr = librosa.load(wav, sr=44100, mono=True)
    sc = [int(i) for i in opt("--scale", "").split(",")] if "--scale" in args else None
    notes = transcribe(y, sr, bpm, opt("--start", 0.0), sc, opt("--root", 0), opt("--octave", 0))
    names = " ".join(librosa.midi_to_note(p) for p, *_ in notes)
    x, bars = write(x, track, notes)
    open(dst, "w").write(x)
    print("%.1f BPM, %d notes, %d bars: %s" % (bpm, len(notes), bars, names))
