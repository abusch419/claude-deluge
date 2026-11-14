import os, subprocess, sys, tempfile, wave
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
import live, deluge


def clicks(x, rate=48000):
    hp = np.diff(x, 3)
    env = np.convolve(np.abs(hp), np.ones(48) / 48, "same")
    base = np.median(env) + 1e-9
    spikes = np.where(np.abs(hp) > 25 * base)[0]
    out, last = [], -rate
    for i in spikes:
        if i - last > rate // 50:
            out.append(i)
        last = i
    return len(out)


def record(seconds):
    path = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "avfoundation", "-i", ":5", "-t", str(seconds),
                    "-af", "pan=mono|c0=0.5*c6+0.5*c7", "-ar", "48000", path], check=True)
    w = wave.open(path)
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    os.remove(path)
    return x


def playing(d):
    return {c["i"]: c["play"] for c in live.get_song(d)["clips"]}


def pad_map(d):
    m = {}
    for y in range(8):
        before = playing(d)
        if "err" in d.call(deluge.pad_msg(16, y)):
            continue
        after = playing(d)
        changed = [i for i in after if after[i] != before.get(i)]
        d.call(deluge.pad_msg(16, y))
        if changed:
            m[changed[0]] = y
    return m


def main(seconds=8):
    d = live.connect()
    names = {c["i"]: c["name"] for c in live.get_song(d)["clips"]}
    base = clicks(record(seconds))
    print(f"all tracks: {base} clicks in {seconds}s")
    for i, y in pad_map(d).items():
        d.call(deluge.pad_msg(16, y))
        n = clicks(record(seconds))
        d.call(deluge.pad_msg(16, y))
        print(f"muted {names[i]:28} -> {n} clicks ({base - n:+d})")


if __name__ == "__main__":
    t = np.zeros(48000)
    t[1000] = 1.0
    t[30000] = -1.0
    assert clicks(t + 1e-4 * np.sin(np.arange(48000) / 10)) == 2
    if sys.argv[1:] != ["--test"]:
        main()
