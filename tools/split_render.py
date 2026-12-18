"""Cut a Logic render of grid.mid into one WAV per note, named for build_multisample.py.
usage: split_render.py <render.aif> <out folder> <NAME> [--stereo] [--hold SECONDS]"""
import os, re, subprocess, sys
src, out, name = sys.argv[1:4]
stereo = "--stereo" in sys.argv
hold = float(sys.argv[sys.argv.index("--hold") + 1]) if "--hold" in sys.argv else 4.6
NAMES = "c c# d d# e f f# g g# a a# b".split()
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=n=-50dB:d=0.8", "-f", "null", "-"], capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
first = starts[0] % 6.0
os.makedirs(out, exist_ok=True)
n = 0
for k, note in enumerate(range(24, 85, 3)):
    t = first + 6.0 * k
    if not any(abs(s - t) < 0.3 for s in starts):
        continue
    f = "%s/%s-%03d--%s%d.wav" % (out, name, note, NAMES[note % 12], note // 12 - 1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % (t - 0.01), "-t", "%.2f" % hold, "-i", src,
                    "-af", "afade=t=out:st=%.2f:d=0.15" % (hold - 0.15), "-ar", "44100", "-sample_fmt", "s16",
                    "-ac", "2" if stereo else "1", f], check=True)
    n += 1
print(n, "notes ->", out)
