import sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

DRUM_CH, KICK, SNARE, TOMS = 9, 35, 38, {43, 45, 48}
SKANK, BASS = 12, 15
ECHO, VERB, VOL = 14, 13, 8
ECHO_BASE, ECHO_THROW, BASS_VOL = 8, 24, 100
BEAT = 60 / 70


class Hands:
    def __init__(self):
        self.later = []
        self.last_snare = -9

    def setup(self):
        return [[0xB0 | SKANK, ECHO, ECHO_BASE], [0xB0 | SKANK, VERB, 50], [0xB0 | BASS, VOL, BASS_VOL]]

    def at(self, t, msg):
        self.later = sorted(self.later + [(t, msg)])

    def hit(self, now, note, vel):
        out = []
        if note == SNARE and now - self.last_snare > BEAT:
            self.last_snare = now
            self.later = [(t, m) for t, m in self.later if m[1] != ECHO]
            out.append([0xB0 | SKANK, ECHO, ECHO_THROW])
            self.at(now + 2 * BEAT, [0xB0 | SKANK, ECHO, 16])
            self.at(now + 3 * BEAT, [0xB0 | SKANK, ECHO, ECHO_BASE])
        if note in TOMS:
            self.later = [(t, m) for t, m in self.later if m[1] != VOL]
            out.append([0xB0 | BASS, VOL, 0])
            self.at(now + 4 * BEAT, [0xB0 | BASS, VOL, BASS_VOL])
        return out

    def tick(self, now):
        out = []
        while self.later and self.later[0][0] <= now:
            out.append(self.later.pop(0)[1])
        return out

    def reset(self):
        return [[0xB0 | SKANK, ECHO, ECHO_BASE], [0xB0 | BASS, VOL, BASS_VOL]]


def demo():
    h = Hands()
    assert h.hit(0, SNARE, 20) == [[0xBC, ECHO, ECHO_THROW]]
    assert h.hit(0.1, SNARE, 20) == []
    assert h.tick(2 * BEAT) == [[0xBC, ECHO, 16]] and h.tick(3 * BEAT) == [[0xBC, ECHO, ECHO_BASE]]
    assert h.hit(5, 45, 60) == [[0xBF, VOL, 0]] and h.tick(5 + 4 * BEAT) == [[0xBF, VOL, BASS_VOL]]
    print("ok")


def run():
    ins, outs = rtmidi.MidiIn(), rtmidi.MidiOut()
    ins.open_port(ins.get_ports().index("Deluge Port 1"))
    outs.open_port(outs.get_ports().index("Deluge Port 1"))
    h = Hands()
    for m in h.setup():
        outs.send_message(m)
    try:
        while True:
            now = time.perf_counter()
            while (msg := ins.get_message()):
                m = msg[0]
                if len(m) == 3 and m[0] == 0x90 | DRUM_CH and m[2] > 0:
                    for o in h.hit(now, m[1], m[2]):
                        outs.send_message(o)
                    print(f"hit {m[1]}", flush=True)
            for o in h.tick(now):
                outs.send_message(o)
            time.sleep(0.001)
    finally:
        for o in h.reset():
            outs.send_message(o)


if __name__ == "__main__":
    demo() if "--test" in sys.argv else run()
