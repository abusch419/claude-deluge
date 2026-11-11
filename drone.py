import json, math, os, random, sys, time
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

RULES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "songs", "DRONE A.rules.json")


class Drone:
    def __init__(self, rules):
        self.r = rules
        ch = rules["channels"]
        self.drone_ch, self.tom_ch, self.ride_ch, self.hat_ch = ch["drone"] - 1, ch["toms"] - 1, ch["ride"] - 1, ch["hat"] - 1
        d = rules["drums"]
        self.drum_ch = d["channel"] - 1
        self.kick, self.snare, self.floor = d["kick"], d["snare"], d["toms"]["low"]
        self.toms = {d["toms"][k]: rules["tom_notes"][k] for k in ("low", "mid", "high")}
        self.rides = set(d["ride"])
        self.hats = set(d["hats"].values())
        self.window = rules["combo"]["window_ms"] / 1000
        b = rules["brightness"]
        self.step = 1 / (b["full_scale_bars"] * 4)
        self.bright = b["start"]
        self.sent = {}
        self.pending = []
        self.later = []
        self.wobble = None
        self.last_bend = 0
        self.on = False

    def brightness_ccs(self):
        b = self.r["brightness"]
        x = min(1.0, max(0.0, self.bright))
        cut = min(b["cutoff_max"], round(b["cutoff_min"] + (b["cutoff_max"] - b["cutoff_min"]) * x))
        rich = min(b["richness_max"], round(b["richness_min"] + (b["richness_max"] - b["richness_min"]) * x))
        out = []
        for cc, v in ((b["cutoff_cc"], cut), (b["richness_cc"], rich)):
            if self.sent.get(cc) != v:
                self.sent[cc] = v
                out.append([0xB0 | self.drone_ch, cc, v])
        f = round(25 + 95 * x)
        if self.sent.get("follow") != f:
            self.sent["follow"] = f
            out.append([0xB0, 74, f])
        return out

    SHIFTS = [0, 5, -2, 7]

    def chord(self):
        k = self.SHIFTS[getattr(self, "pos", 0) % 4]
        return [n + k for n in self.r["drone"]["notes"]]

    def pluck(self, now, vel):
        ch = self.r["channels"]["sitar"] - 1
        out = []
        for n in self.chord():
            out += self.note(now, ch, n + 12, max(70, vel * 2 if vel < 64 else vel), 1.5)
        return out

    OVERTONES = [73, 76, 80, 81, 83, 85, 88, 92, 93, 95]

    def kick_hit(self, now, vel):
        self.kicks = getattr(self, "kicks", 0) + 1
        self.kmax = max(getattr(self, "kmax", 1), vel)
        f = vel / self.kmax
        out = []
        if self.kicks % 25 == 0:
            self.start_wobble(now, vel)
        self.next_ghost = getattr(self, "next_ghost", random.randint(5, 12)) - 1
        if self.on and self.next_ghost <= 0:
            self.next_ghost = random.randint(5, 12)
            g = self.r["ghost"]
            vel = round(self.r["drone"]["velocity"] * g["volume"])
            out += self.note(now, g["channel"] - 1, random.choice(self.OVERTONES), vel, random.uniform(2, 10))
        return out

    def toggle(self):
        self.on = not self.on
        st = 0x90 if self.on else 0x80
        return [[st | self.drone_ch, n, self.r["drone"]["velocity"] if self.on else 0] for n in self.chord()]

    def snare_step(self):
        self.snares = getattr(self, "snares", 0) + 1
        self.bright += 0.08
        if not self.on or self.snares % 4:
            return self.brightness_ccs()
        out = [[0x80 | self.drone_ch, n, 0] for n in self.chord()]
        self.pos = getattr(self, "pos", 0) + 1
        return out + [[0x90 | self.drone_ch, n, self.r["drone"]["velocity"]] for n in self.chord()]

    def start_wobble(self, now, vel):
        w = self.r["wobble"]
        self.kmax = max(getattr(self, "kmax", 1), vel)
        f = vel / self.kmax
        self.wobble = (now, w["min_depth"] + (w["max_depth"] - w["min_depth"]) * f, w["min_s"] + (w["max_s"] - w["min_s"]) * f)

    def bend_at(self, now):
        t0, depth, dur = self.wobble
        t = now - t0
        if t >= dur:
            return 8192
        return 8192 + round(depth * math.sin(2 * math.pi * self.r["wobble"]["rate_hz"] * t) * (1 - t / dur) ** 2)

    def note(self, now, ch, n, vel, length):
        self.later.append((now + length, [0x80 | ch, n, 0]))
        return [[0x90 | ch, n, vel]]

    def echo(self, now, ch, vel, cfg, ccs):
        v = round(cfg["min"] + (cfg["max"] - cfg["min"]) * vel / 127)
        return [[0xB0 | ch, cc, v] for cc in ccs]

    def flush(self, now, force=False):
        out = []
        if self.pending and (force or now - self.pending[0][0] > self.window):
            for t, n, vel in self.pending:
                if n == self.kick:
                    out += self.kick_hit(t, vel)
                elif n == self.floor:
                    out += self.tom(t, n, vel)
            self.pending = []
        return out

    def tom(self, now, n, vel):
        e = self.r["echo_cc"]
        return self.echo(now, self.tom_ch, vel, e, (e["delay"], e["reverb"])) + self.note(now, self.tom_ch, self.toms[n], min(127, 60 + vel), self.r["note_length_s"]["toms"])

    def hit(self, now, ch, n, vel):
        out = []
        if not getattr(self, "started", False) and ch == self.drum_ch:
            self.started = True
            out += self.toggle()
        if n in self.rides:
            self.bright += self.step
            out += self.note(now, self.ride_ch, n, vel, self.r["note_length_s"]["ride"]) + self.brightness_ccs()
        elif n in self.hats:
            self.bright -= self.step
            h = self.r["hat_delay_cc"]
            out += self.echo(now, self.hat_ch, vel, h, (h["cc"],)) + self.note(now, self.hat_ch, n, vel, self.r["note_length_s"]["hat"]) + self.brightness_ccs()
        elif ch != self.drum_ch:
            return out
        elif n in (self.kick, self.snare, self.floor):
            out += self.flush(now)
            self.pending = [p for p in self.pending if p[1] != n] + [(now, n, vel)]
            if {p[1] for p in self.pending} == {self.kick, self.snare, self.floor}:
                self.pending = []
                out += self.toggle()
        elif n in self.toms:
            out += self.tom(now, n, vel)
        self.bright = min(1.0, max(0.0, self.bright))
        return out

    def tick(self, now):
        out = self.flush(now)
        if self.wobble and now - self.last_bend >= 1 / self.r["wobble"]["update_hz"]:
            self.last_bend = now
            v = self.bend_at(now)
            out.append([0xE0 | self.drone_ch, v & 0x7F, v >> 7])
            if v == 8192 and now - self.wobble[0] >= self.wobble[2]:
                self.wobble = None
        if now - getattr(self, "last_decay", 0) >= 0.1:
            self.last_decay = now
            self.bright = max(0.0, self.bright - 0.012)
            out += self.brightness_ccs()
        due = [m for t, m in self.later if t <= now]
        self.later = [(t, m) for t, m in self.later if t > now]
        return out + due

    def stop(self):
        out = [[0x80 | c, n, 0] for c in (self.drone_ch, self.tom_ch, self.ride_ch, self.hat_ch) for n in range(128)]
        return out + [[0xE0 | self.drone_ch, 0, 64]]


def demo():
    r = json.load(open(RULES))
    d = Drone(r)
    out = d.hit(0.0, 9, 35, 100) + d.hit(0.01, 9, 38, 90) + d.hit(0.03, 9, 43, 110)
    assert [m[1] for m in out] == r["drone"]["notes"] and all(m[0] == 0x91 for m in out) and d.on
    out += d.tick(0.2) + d.tick(1.0)
    assert d.wobble is None and not any(m[0] == 0x92 for m in out)
    assert [m[0] for m in d.hit(1.0, 9, 35, 1) + d.hit(1.01, 9, 38, 1) + d.hit(1.02, 9, 43, 1)] == [0x81] * 3 and not d.on

    d = Drone(r)
    assert d.hit(0.0, 9, 35, 127) == [] and d.tick(0.03) == []
    out = d.tick(0.06)
    assert d.wobble and d.wobble[2] == r["wobble"]["max_s"] and d.wobble[1] == r["wobble"]["max_depth"]
    soft = Drone(r)
    soft.hit(0.0, 9, 35, 1)
    soft.tick(0.06)
    assert soft.wobble[2] < d.wobble[2] and soft.wobble[1] < d.wobble[1]
    assert r["wobble"]["min_s"] >= 2 and r["wobble"]["max_s"] <= 5
    peak = max(abs(d.bend_at(t / 1000) - 8192) for t in range(0, 500))
    late = max(abs(d.bend_at(4 + t / 1000) - 8192) for t in range(0, 500))
    assert 0 < late < peak <= r["wobble"]["max_depth"] and d.bend_at(r["wobble"]["max_s"]) == 8192
    t, last = 0.06, None
    while d.wobble and t < 10:
        for m in d.tick(t):
            if m[0] == 0xE1:
                last = m
        t += 0.005
    assert last == [0xE1, 0, 64] and 4.9 < t < 5.2

    d = Drone(r)
    d.hit(0.0, 9, 35, 100)
    d.hit(0.01, 9, 38, 100)
    d.tick(0.07)
    assert d.wobble and not d.on
    d = Drone(r)
    d.hit(0.0, 9, 35, 100)
    d.hit(0.02, 9, 38, 100)
    d.hit(0.08, 9, 43, 100)
    out = d.tick(0.2)
    assert not d.on and d.wobble and [0x92, 45, 100] in out
    d = Drone(r)
    d.hit(0.0, 9, 43, 80)
    out = d.tick(0.06)
    assert [0x92, 45, 80] in out and [0xB2, 52, round(20 + 80 * 80 / 127)] in out
    assert d.hit(1.0, 9, 48, 90)[-1] == [0x92, 55, 90] and d.hit(1.0, 9, 45, 90)[-1] == [0x92, 52, 90]
    offs = d.tick(1.2)
    assert [0x82, 55, 0] in offs and [0x82, 52, 0] in offs
    assert d.hit(1.0, 0, 45, 90) == []

    d = Drone(r)
    b = r["brightness"]
    for i in range(32):
        d.hit(i * 0.5, 3, 51, 100)
    assert d.bright == 1.0 and d.sent[b["cutoff_cc"]] == b["cutoff_max"] and d.sent[b["richness_cc"]] == b["richness_max"]
    d.hit(20, 9, 51, 100)
    assert d.bright == 1.0 and d.sent[b["cutoff_cc"]] <= b["cutoff_max"]
    d.bright = 5.0
    d.brightness_ccs()
    assert d.sent[b["cutoff_cc"]] == b["cutoff_max"] and d.sent[b["richness_cc"]] == b["richness_max"]
    d.bright = 1.0
    for i in range(40):
        out = d.hit(30 + i * 0.5, 9, 42, 64)
    assert d.bright == 0.0 and d.sent[b["cutoff_cc"]] == b["cutoff_min"] and d.sent[b["richness_cc"]] == b["richness_min"]
    assert out[0][0] == 0xB4 and [0x94, 42, 64] in out
    d.hit(60, 9, 51, 100)
    assert abs(d.bright - 1 / 32) < 1e-9
    print("ok")


def run():
    import rtmidi
    r = json.load(open(RULES))
    d = Drone(r)
    ins, outs = rtmidi.MidiIn(), rtmidi.MidiOut()
    ins.open_port(ins.get_ports().index(r["port"]))
    ins.ignore_types(timing=False)
    outs.open_port(outs.get_ports().index(r["port"]))
    for m in d.brightness_ccs() + [[0xE0 | d.drone_ch, 0, 64]]:
        outs.send_message(m)
    playing = True
    try:
        while True:
            now = time.perf_counter()
            msgs = []
            while (msg := ins.get_message()):
                b = msg[0]
                if len(b) == 3 and b[0] & 0xF0 == 0x90 and b[2] > 0:
                    print(f"{now:.3f} hit ch {(b[0] & 15) + 1} note {b[1]} vel {b[2]}", flush=True)
                    msgs += d.hit(now, b[0] & 15, b[1], b[2])
            if playing:
                msgs += d.tick(now)
            for m in msgs:
                outs.send_message(m)
            time.sleep(0.001)
    finally:
        for m in d.stop():
            outs.send_message(m)


if __name__ == "__main__":
    demo() if "--test" in sys.argv else run()
