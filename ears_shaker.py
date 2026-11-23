import threading, numpy as np, rtmidi, sounddevice as sd

SR = 48000
GAIN = 10 ** (-24 / 20)
rng = np.random.default_rng(1)


def shaker(loud):
    n = int(SR * 0.045)
    x = rng.standard_normal(n)
    x = np.diff(x, prepend=0)
    env = np.exp(-np.linspace(0, 6, n)) * np.minimum(1, np.arange(n) / (SR * 0.003))
    y = x * env
    return (y / np.abs(y).max() * GAIN * (1.0 if loud else 0.6)).astype(np.float32)


HITS = (shaker(True), shaker(False))
queue, lock = [], threading.Lock()
clock = [0]


def heard(e, _):
    b = e[0][0]
    if b == 0xFA:
        clock[0] = 0
    if b in (0xFA, 0xF8):
        if clock[0] % 12 == 0:
            with lock:
                queue.append([HITS[0 if clock[0] % 24 == 0 else 1], 0])
        clock[0] += 1


def play(out, frames, *_):
    buf = np.zeros(frames, np.float32)
    with lock:
        for h in queue:
            s, pos = h
            k = min(frames, len(s) - pos)
            buf[:k] += s[pos:pos + k]
            h[1] += k
        queue[:] = [h for h in queue if h[1] < len(h[0])]
    out[:] = np.repeat(buf[:, None], 2, axis=1)


assert abs(np.abs(shaker(True)).max() - GAIN) < 1e-6

if __name__ == "__main__":
    listener = rtmidi.MidiIn()
    listener.ignore_types(timing=False)
    listener.open_port(rtmidi.MidiIn().get_ports().index("Deluge Port 1"))
    import re, subprocess
    st = subprocess.run(["python3", "deluge.py", "state"], capture_output=True, text=True).stdout
    m = re.search(r"\(tick (\d+)\)", st)
    if m:
        clock[0] = round(int(m.group(1)) / 64) + 1
    listener.set_callback(heard)
    dev = [i for i, d in enumerate(sd.query_devices()) if d["name"] == "QU-16 Audio"][0]
    with sd.OutputStream(device=dev, samplerate=SR, channels=2, blocksize=128, latency="low", callback=play):
        print("ears shaker on", flush=True)
        threading.Event().wait()
