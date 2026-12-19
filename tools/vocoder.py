"""Robot vocals from typed lyrics: the Mac's free voice speaks the words, a synth vocoder sings them on your notes.
usage: vocoder.py "lyrics" "A3:4 C4:4 -:4 E4:8" BPM out.wav [--voice "Evan (Enhanced)"] [--bands 24] [--dry]
Notes are name:sixteenths, "-" is a rest. One word per note; words with hyphens (sun-shine) split into syllables.
vocoder.py --test"""
import os, subprocess, sys, tempfile
import numpy as np, librosa, soundfile as sf, scipy.signal as ss

SR = 44100


def parse(notes):
    out = []
    for tok in notes.split():
        n, l = tok.split(":")
        out.append((None if n == "-" else librosa.note_to_midi(n), int(l)))
    return out


def speak(word, voice, tmp):
    f = os.path.join(tmp, "w.aiff")
    subprocess.run(["say", "-v", voice, "-o", f, word], check=True)
    y, _ = librosa.load(f, sr=SR)
    y, _ = librosa.effects.trim(y, top_db=35)
    return y


def fit(y, n):
    if len(y) < 64: return np.zeros(n)
    y = librosa.effects.time_stretch(y, rate=len(y) / n)[:n]
    return np.pad(y, (0, n - len(y)))


def carrier(curve, rng):
    hz = librosa.midi_to_hz(curve)
    out = np.zeros(len(curve))
    for d, g in ((-7, 1), (0, 1), (7, 1), (-1200, 0.35)):
        ph = 2 * np.pi * np.cumsum(hz * 2 ** (d / 1200)) / SR + rng.uniform(0, 6)
        out += g * ss.sawtooth(ph)
    return out / 3.35 + 0.025 * rng.standard_normal(len(curve))


def pitch_curve(notes, s16, glide=0.045, vib_cents=22, vib_hz=5.2, vib_delay=0.18):
    target, onset = [], []
    last = next(m for m, _ in notes if m is not None)
    for m, l in notes:
        last = m if m is not None else last
        target += [last] * (l * s16)
        onset += list(np.arange(l * s16) / SR) if m is not None else [0.0] * (l * s16)
    target, onset = np.array(target, float), np.array(onset)
    a = np.exp(-1 / (glide * SR))
    curve = ss.lfilter([1 - a], [1, -a], target, zi=[target[0] * a])[0]
    depth = np.clip((onset - vib_delay) / 0.25, 0, 1) * vib_cents / 100
    return curve + depth * np.sin(2 * np.pi * vib_hz * np.arange(len(curve)) / SR)


def vocode(mod, car, bands=24):
    M = librosa.stft(mod, n_fft=1024, hop_length=256)
    C = librosa.stft(car, n_fft=1024, hop_length=256)
    fb = librosa.filters.mel(sr=SR, n_fft=1024, n_mels=bands, fmin=80, fmax=9000)
    fb = fb / np.maximum(fb.max(axis=1, keepdims=True), 1e-9)
    smooth = lambda X: (fb.T @ (fb @ np.abs(X))) / np.maximum(fb.sum(0), 1e-3)[:, None]
    env = ss.lfilter(np.ones(3) / 3, [1], smooth(M), axis=1)
    out = C / np.maximum(smooth(C), 1e-4) * env
    return librosa.istft(out, hop_length=256, length=len(mod))


def render(lyrics, notes, bpm, voice="Evan (Enhanced)", bands=24):
    s16 = int(SR * 60 / bpm / 4)
    words = lyrics.replace("-", " ").split()
    total = sum(l for _, l in notes) * s16
    mod = np.zeros(total)
    rng = np.random.default_rng(7)
    car = carrier(pitch_curve(notes, s16), rng)
    pos, w = 0, 0
    with tempfile.TemporaryDirectory() as tmp:
        for midi, l in notes:
            n = l * s16
            if midi is not None:
                sung = int(n * 0.97)
                fade = np.minimum(1, np.minimum(np.arange(sung), sung - np.arange(sung)) / (0.012 * SR))
                mod[pos:pos + sung] += fit(speak(words[w % len(words)], voice, tmp), sung) * fade
                w += 1
            pos += n
    y = vocode(mod, car, bands)
    return y / max(np.abs(y).max(), 1e-9) * 0.7


FX = "highpass=f=110,lowpass=f=6200,equalizer=f=3500:t=q:w=1.5:g=-3,chorus=0.6:0.8:45|60:0.35|0.3:0.4|0.6:2|1.5,aecho=0.8:0.6:260|410|690:0.22|0.15|0.1,asoftclip=type=tanh,loudnorm=I=-16:TP=-1.5"


def finish(y, out, dry=False):
    raw = out if dry else out + ".raw.wav"
    sf.write(raw, y, SR)
    if not dry:
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", raw, "-af", FX, "-ar", "44100", out], check=True)
        os.remove(raw)


def test():
    notes = parse("A3:4 C4:4 -:4 E4:8")
    y = render("hello moth rain", notes, 90, voice="Fred")
    s16 = int(SR * 60 / 90 / 4)
    f0, v, _ = librosa.pyin(y, fmin=100, fmax=600, sr=SR, hop_length=256)
    def pitch_at(a, b):
        m = librosa.hz_to_midi(f0[a * s16 // 256:b * s16 // 256][v[a * s16 // 256:b * s16 // 256]])
        return int(round(np.median(m)))
    got = [pitch_at(0, 4), pitch_at(4, 8), pitch_at(12, 20)]
    rest = np.abs(y[9 * s16:11 * s16]).max()
    print(got, "rest peak %.3f" % rest)
    assert [g % 12 for g in got] == [9, 0, 4], got
    assert rest < 0.05, rest
    print("ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--test": test(); sys.exit()
    opt = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    y = render(a[0], parse(a[1]), float(a[2]), opt("--voice", "Evan (Enhanced)"), opt("--bands", 24))
    finish(y, a[3], "--dry" in a)
    print("wrote", a[3], "%.1fs" % (len(y) / SR))
