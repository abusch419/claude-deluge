import math, sys, time, threading, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

CH = 8
LPF, VOL, VERB, ECHO, DRY = 7, 8, 13, 14, 15
BASE = {LPF: 80, VOL: 104, VERB: 48, ECHO: 0, DRY: 127, (2, 52): 10, (13, 1): 0}
ECHO_MAX = 24
KICK, SNARE, TOMS = 35, (38, 40), (43, 45, 48)
SPB = 60 / 70
SPB_W = 60 / 116
WOB = 13

MODES = {
    "echo": "snare drops the dry tanpura for a beat and leaves its echo ringing; toms soak it in reverb",
    "bloom": "toms open the tanpura bright; kick swells it",
    "bend": "kick sags the tanpura's pitch like a loosened string; snare nudges it up",
    "all": "echo + bloom + bend",
    "moth": "Black Moth: kick opens the bass pad, toms bend the detuned lead down like a tape slowing, hard snares nudge the bell up",
    "subtle": "steady drone; kick leans the pitch a hair, snares slowly warm the tone, toms open a little space",
    "fury": "Moth Fury: like wobble, plus the harder Alex plays over the last few seconds the darker the synth gets (mod wheel closes), easing back open when he plays softer",
    "wobble": "Latin synth: kick dips the synth's pitch, snare makes it warble and fade, toms bend it down slow and deep",
    "brent": "kick bends the tanpura (scaled to Alex's kick); snares, ghosts too, open its tone and it settles back; toms throw it into echo and space",
}


class React:
    def __init__(self, mode):
        self.mode, self.lock = mode, threading.Lock()
        self.o = rtmidi.MidiOut(); self.o.open_port(self.o.get_ports().index("Deluge Port 1"))
        self.now = dict(BASE)
        self.gen = {}

    def send(self, m):
        with self.lock:
            self.o.send_message(m); time.sleep(0.003)

    def glide(self, cc, top, up, down):
        g = self.gen[cc] = self.gen.get(cc, 0) + 1
        def run():
            for steps, a, b, dur in ((8, self.now[cc], top, up), (24, top, BASE[cc], down)):
                for i in range(1, steps + 1):
                    if self.gen[cc] != g: return
                    v = round(a + (b - a) * i / steps)
                    if v != self.now[cc]:
                        self.now[cc] = v; self.send([0xB0 | cc[0], cc[1], v] if isinstance(cc, tuple) else [0xB0 | CH, cc, v])
                    time.sleep(dur / steps)
        threading.Thread(target=run, daemon=True).start()

    def bend(self, cents, up, down, ch=CH):
        def run():
            for steps, a, b, dur in ((6, 0, cents, up), (20, cents, 0, down)):
                for i in range(1, steps + 1):
                    v = 8192 + round((a + (b - a) * i / steps) / 200 * 8191)
                    self.send([0xE0 | ch, v & 127, v >> 7]); time.sleep(dur / steps)
        threading.Thread(target=run, daemon=True).start()

    def warble(self, cents, cycles, dur, ch):
        def run():
            steps = cycles * 8
            for i in range(steps + 1):
                c = cents * (1 - i / steps) * (1 if (i // 4) % 2 == 0 else -1) * abs(((i % 4) - 2) / 2 - 0)
                v = 8192 + round(c / 200 * 8191)
                self.send([0xE0 | ch, v & 127, v >> 7]); time.sleep(dur / steps)
        threading.Thread(target=run, daemon=True).start()

    def hit(self, n, v):
        m, loud = self.mode, v / 127
        if m == "fury":
            now = time.time()
            self.energy = getattr(self, "energy", 0.0) * 0.5 ** ((now - getattr(self, "last", now)) / 8) + v / 127
            self.last = now
            base = round(90 - 70 * (1 - math.exp(-self.energy / 20)))
            if base != self.now[(WOB, 1)]:
                self.now[(WOB, 1)] = base; self.send([0xB0 | WOB, 1, base])
            BASE[(WOB, 1)] = base
            if n == KICK:
                self.bend(-round(25 + 35 * min(1, v / 70)), 0.02, SPB_W * 0.75, ch=WOB)
            if n in SNARE and v > 25:
                self.warble(round(20 + 40 * min(1, v / 90)), 6, SPB_W * 2, WOB)
            if n in TOMS:
                self.bend(-round(100 + 100 * min(1, v / 70)), SPB_W * 0.5, SPB_W * 4, ch=WOB)
            return
        if m == "wobble":
            if n == KICK:
                self.bend(-round(25 + 35 * min(1, v / 70)), 0.02, SPB_W * 0.75, ch=WOB)
                self.glide((WOB, 1), min(127, 60 + v), 0.03, SPB_W * 3)
            if n in SNARE and v > 25:
                self.warble(round(20 + 40 * min(1, v / 90)), 6, SPB_W * 2, WOB)
            if n in TOMS:
                self.bend(-round(100 + 100 * min(1, v / 70)), SPB_W * 0.5, SPB_W * 4, ch=WOB)
            return
        if m == "moth":
            if n == KICK:
                self.glide((1, 74), min(127, 70 + v), 0.02, SPB * 2)
            if n in TOMS:
                self.bend(-round(60 + 80 * min(1, v / 70)), 0.03, SPB * 3, ch=11)
            if n in SNARE and v > 30:
                self.bend(round(15 + 20 * min(1, v / 90)), 0.02, SPB, ch=7)
            return
        if m == "subtle":
            if n == KICK:
                self.bend(-round(4 + 8 * min(1, v / 60)), 0.05, SPB * 2)
            if n in SNARE:
                self.glide(LPF, min(100, self.now[LPF] + 1 + v // 30), 0.05, SPB * 8)
            if n in TOMS:
                self.glide(VERB, 75, SPB * 0.5, SPB * 8)
            return
        if m == "brent":
            if n == KICK:
                self.bend(-round(20 + 40 * min(1, v / 60)), 0.04, SPB * 1.5)
            if n in SNARE:
                self.open = min(127, self.now[LPF] + 3 + v // 6)
                self.glide(LPF, self.open, 0.02, SPB * 3)
            if n in TOMS:
                self.glide(ECHO, ECHO_MAX, 0.03, SPB * 4)
                self.glide(VERB, 100, SPB * 0.25, SPB * 6)
            return
        if m in ("echo", "all") and n in SNARE:
            self.glide(ECHO, round(16 + 8 * loud), 0.03, SPB * 4)
            self.glide(DRY, 0, 0.03, SPB * 1.5)
        if m in ("echo", "all") and n in TOMS:
            self.glide(VERB, 110, SPB * 0.5, SPB * 6)
        if m in ("bloom", "all") and n in TOMS:
            self.glide(LPF, 127, SPB * 0.25, SPB * 4)
        if m in ("bloom", "all") and n == KICK:
            self.glide(VOL, min(118, 104 + round(14 * loud)), 0.1, SPB * 2)
        if m in ("bend", "all") and n == KICK:
            self.bend(-round(15 + 25 * loud), 0.04, SPB * 1.5)
        if m in ("bend", "all") and n in SNARE:
            self.bend(round(10 * loud), 0.03, SPB)


def main(mode):
    r = React(mode)
    for cc, v in BASE.items():
        r.send([0xB0 | cc[0], cc[1], v] if isinstance(cc, tuple) else [0xB0 | CH, cc, v])
    ins = []
    for _ in range(20):
        if any(n.startswith("Preview Kit") for n in rtmidi.MidiIn().get_ports()):
            break
        time.sleep(0.25)
    for name in rtmidi.MidiIn().get_ports():
        if name.startswith("Deluge Port 1") or name.startswith("Preview Kit"):
            x = rtmidi.MidiIn(); x.open_port(rtmidi.MidiIn().get_ports().index(name)); ins.append(x)
    print("raga_react %s: %s (listening on %d ports)" % (mode, MODES[mode], len(ins)), flush=True)
    while True:
        m = next((y for y in (x.get_message() for x in ins) if y), None)
        if not m:
            time.sleep(0.0005); continue
        s, n, v = (m[0] + [0, 0])[:3]
        if s == 0x99 and v > 0:
            print("hit", n, v, flush=True); r.hit(n, v)


if __name__ == "__main__":
    assert BASE[ECHO] <= ECHO_MAX and round(12 + 12) <= ECHO_MAX
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
