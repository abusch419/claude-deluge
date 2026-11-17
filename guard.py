import math, subprocess, sys, time, rtmidi
import numpy as np

RATE, BLOCK = 8000, 800
LOUD_DB, STUCK_DB, STUCK_S, FLAT_DB = -4.0, -50.0, 4.0, 1.5


def db(x):
    return 20 * math.log10(max(float(np.sqrt(np.mean(x * x))), 1e-9))


class Judge:
    def __init__(self):
        self.hist = []

    def feed(self, level, peak):
        if peak > LOUD_DB:
            return f"too loud ({peak:.0f} dB)"
        self.hist = (self.hist + [level])[-int(STUCK_S * RATE / BLOCK):]
        if len(self.hist) * BLOCK / RATE >= STUCK_S and min(self.hist) > STUCK_DB and max(self.hist) - min(self.hist) < FLAT_DB:
            return f"stuck steady sound ({level:.0f} dB for {STUCK_S:.0f}s)"
        return None


def panic(why):
    print(f"GUARD: {why} -> cutting sound", flush=True)
    subprocess.run(["pkill", "-f", "[Pp]ython.* (dub|drone|tempo|dubprobe)\\.py"])
    o = rtmidi.MidiOut()
    if "Deluge Port 1" not in o.get_ports():
        print("GUARD: Deluge not connected, nothing to cut", flush=True)
        return
    o.open_port(o.get_ports().index("Deluge Port 1"))
    for c in range(16):
        o.send_message([0xB0 | c, 120, 0])
        o.send_message([0xB0 | c, 123, 0])
        for n in range(128):
            o.send_message([0x80 | c, n, 0])
        time.sleep(0.01)


def demo():
    j = Judge()
    assert all(j.feed(-30 + (i % 7) * 3, -20) is None for i in range(100))
    assert j.feed(-40, -2).startswith("too loud")
    j = Judge()
    r = [j.feed(-44.6, -41) for _ in range(41)]
    assert r[-1] and r[-1].startswith("stuck"), r[-1]
    print("ok")


def run():
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "avfoundation", "-i", ":5", "-af", "pan=mono|c0=0.5*c6+0.5*c7",
                           "-ar", str(RATE), "-f", "f32le", "-"], stdout=subprocess.PIPE)
    j, last = Judge(), 0
    while True:
        buf = ff.stdout.read(BLOCK * 4)
        if len(buf) < BLOCK * 4:
            break
        x = np.frombuffer(buf, np.float32)
        level, peak = db(x), 20 * math.log10(max(float(np.abs(x).max()), 1e-9))
        if time.time() - last > 5:
            print(f"level {level:.0f} dB peak {peak:.0f} dB", flush=True)
            last = time.time()
        why = j.feed(level, peak)
        if why and why.startswith("stuck") and subprocess.run(["pgrep", "-f", "[Pp]ython.* (drone|raga_react)\\.py"], capture_output=True).returncode == 0:
            why = None
        if why:
            panic(why)
            j = Judge()


if __name__ == "__main__":
    demo() if "--test" in sys.argv else run()
