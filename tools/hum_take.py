"""One sung take: Deluge plays the loaded song, you sing over it, the melody lands in a clip.
usage: hum_take.py SONG.XML "track preset name" BARS NAME [--octave N] [--voice-ch N]
Writes songs/NAME.XML, uploads to SONGS/CLAUDE/NAME.XML and loads it (Deluge stopped)."""
import subprocess, sys, time, os
import numpy as np, soundfile as sf, librosa
sys.path.insert(0, os.path.dirname(__file__))
from hum import song_bpm, transcribe, write, BAR
from upload import upload

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DELUGE_CH = (6, 7)


def deluge(*a):
    subprocess.run([sys.executable, os.path.join(ROOT, "deluge.py"), *a], check=True, cwd=ROOT)


def take(src, track, bars, name, octave=0, voice_ch=None):
    x = open(src).read()
    bpm = song_bpm(x)
    secs = (bars + 2) * 4 * 60 / bpm + 1
    wav = "/private/tmp/claude-501/s/591884961684/scratchpad/hum_%s.wav" % name.replace(" ", "_")
    rec = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "avfoundation", "-i", ":5", "-t", str(secs), wav])
    time.sleep(1.0)
    deluge("press", "PLAY")
    rec.wait()
    deluge("press", "PLAY")
    out, notes = analyze(*sf.read(wav), x, track, bars, octave, voice_ch)
    path = os.path.join(ROOT, "songs", name + ".XML")
    open(path, "w").write(out)
    upload(path, "SONGS/CLAUDE/%s.XML" % name)
    deluge("load", "SONGS/CLAUDE/%s.XML" % name)


def analyze(d, sr, x, track, bars, octave=0, voice_ch=None):
    bpm = song_bpm(x)
    band = d[:, DELUGE_CH[0]] + d[:, DELUGE_CH[1]]
    on = np.argmax(np.abs(band) > np.abs(band).max() * 0.1) / sr
    if voice_ch is None:
        peaks = {c: np.abs(d[:, c]).max() for c in range(16) if c not in DELUGE_CH}
        voice_ch = max(peaks, key=peaks.get)
    print("band starts %.2fs, voice on input %d, %.1f BPM" % (on, voice_ch + 1, bpm))
    y = librosa.resample(d[:, voice_ch].astype(np.float32), orig_sr=sr, target_sr=44100)
    notes = transcribe(y, 44100, bpm, start=on, octave=octave)
    assert notes, "heard no singing"
    first = notes[0][1] // BAR * BAR
    notes = [(p, s - first, l, v) for p, s, l, v in notes if s - first < bars * BAR]
    out, n = write(x, track, notes)
    print("%d notes, %d bars: %s" % (len(notes), n, " ".join(librosa.midi_to_note(p) for p, *_ in notes)))
    return out, notes


if __name__ == "__main__":
    a = sys.argv[1:]
    opt = lambda k, dflt: int(a[a.index(k) + 1]) if k in a else dflt
    take(a[0], a[1], int(a[2]), a[3], opt("--octave", 0), opt("--voice-ch", 0) - 1 if "--voice-ch" in a else None)
