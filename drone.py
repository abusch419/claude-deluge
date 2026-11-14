import json, math, os, random, sys, time
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

RULES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "songs", next((a.split("=",1)[1] for a in sys.argv if a.startswith("--rules=")), "DRONE A.rules.json"))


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
        v = self.r["drone_voices"]
        k += v.get("shift", [0] * len(v["channels"]))[v["channels"].index(self.drone_ch + 1)]
        return [n + k for n in self.r["drone"]["notes"]]

    def pluck(self, now, vel):
        ch = self.r["channels"]["sitar"] - 1
        out = []
        for n in self.chord():
            out += self.note(now, ch, n + 12, max(70, vel * 2 if vel < 64 else vel), 1.5)
        return out

    def kick_hit(self, now, vel):
        self.kicks = getattr(self, "kicks", 0) + 1
        o = self.r["overtones"]
        out = []
        if self.kicks % self.r["wobble_every_kicks"] == 0:
            self.start_wobble(now, vel)
            if len(self.r["drone_voices"]["channels"]) > 1:
                out += self.switch_voice()
        self.next_ghost = getattr(self, "next_ghost", random.randint(*o["every_kicks"])) - 1
        if self.on and self.next_ghost <= 0 and not getattr(self, "song_mode", False):
            self.next_ghost = random.randint(*o["every_kicks"])
            out += self.overtone(now)
        return out

    def beats(self, n):
        self.beat = getattr(self, "beat", 0) + n
        o = self.r["overtones"]
        self.stage = int(self.beat // (o["cycle_bars"] * 4 / len(o["stages"]))) % len(o["stages"])

    def overtone(self, now):
        st = self.r["overtones"]["stages"][getattr(self, "stage", 0)]
        vel = round(self.r["drone"]["velocity"] * self.r["ghost"]["volume"])
        length = random.uniform(*st["length_s"])
        out = []
        for i, ch in enumerate(st["channels"]):
            v = vel if i == 0 else round(vel * self.r["overtones"]["noise_volume"])
            for j, n in enumerate(st["notes"]):
                if "tanpura" in st["name"]:
                    t = now + j * 0.35
                    self.later.append((t, [0x90 | (ch - 1), n, v]))
                    self.later.append((t + length, [0x80 | (ch - 1), n, 0]))
                else:
                    out += self.note(now, ch - 1, n, v, length)
        if "third" in st:
            out += self.note(now, st["third"]["channel"] - 1, st["third"]["note"], round(vel * 0.7), length)
        return out

    def switch_voice(self):
        chs = self.r["drone_voices"]["channels"]
        old = self.drone_ch
        out = ([[0x80 | old, n, 0] for n in self.chord()] if self.on else []) + [[0xE0 | old, 0, 64]]
        self.drone_ch = chs[(chs.index(old + 1) + 1) % len(chs)] - 1
        self.sent = {}
        if self.on:
            out += [[0x90 | self.drone_ch, n, self.r["drone"]["velocity"]] for n in self.chord()]
        return out + self.brightness_ccs()

    def toggle(self):
        self.on = not self.on
        st = 0x90 if self.on else 0x80
        return [[st | self.drone_ch, n, self.r["drone"]["velocity"] if self.on else 0] for n in self.chord()]

    def snare_step(self):
        self.snares = getattr(self, "snares", 0) + 1
        self.bright += 0.03 + 0.12 * min(1.0, getattr(self, "snare_vel", 40) / 50)
        if not self.on or self.snares % 4 or self.r.get("hold_root"):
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
        t = self.r.get("tanpura_throw")
        if t:
            ch = self.r["channels"]["sitar"] - 1
            v = round(t["base"] + (t["max"] - t["base"]) * min(1.0, vel / 60))
            self.later.append((now + t["hold_s"], [0xB0 | ch, t["cc"], t["base"]]))
            return [[0xB0 | ch, t["cc"], v], [0xB0 | ch, 13, 70]] + self.echo(now, self.tom_ch, vel, e, (e["delay"], e["reverb"])) + self.note(now, self.tom_ch, self.toms[n], min(127, 60 + vel), self.r["note_length_s"]["toms"])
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
        elif n in (self.snare, 40):
            self.snare_vel = vel
            out += self.snare_step()
            if n == self.snare:
                self.pending = [p for p in self.pending if p[1] != n] + [(now, n, vel)]
                if {p[1] for p in self.pending} == {self.kick, self.snare, self.floor}:
                    self.pending = []
                    out += self.toggle()
        elif n in (self.kick, self.floor):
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
        chs = {self.tom_ch, self.ride_ch, self.hat_ch} | {c - 1 for c in self.r["drone_voices"]["channels"]}
        chs |= {c - 1 for st in self.r["overtones"]["stages"] for c in st["channels"]}
        out = [[0x80 | c, n, 0] for c in sorted(chs) for n in range(128)]
        return out + [[0xE0 | c, 0, 64] for c in sorted(chs)]


def demo():
    r = json.load(open(RULES))
    d = Drone(r)
    out = d.hit(0.0, 9, 35, 100)
    assert d.on and out[:2] == [[0x96, 45, 55], [0x96, 52, 55]], out
    t = 1.0
    seen = []
    for i in range(1, 51):
        out = d.kick_hit(t, 100)
        if i % 25 == 0:
            seen.append(d.drone_ch + 1)
            if d.drone_ch == 10:
                assert [0x86, 45, 0] in out and [0x9A, 33, 55] in out, out
            else:
                assert [0x8A, 33, 0] in out and [0x96, 45, 55] in out, out
    assert seen == [11, 7]
    d.stage = 0
    out = d.overtone(5)
    assert {m[0] for m in out} == {0x9A, 0x9C}
    d.stage = 3
    d.overtone(5)
    assert [0x98, 45, 33] in [m for _, m in d.later]
    d = Drone(r)
    d.beats(32)
    assert d.stage == 1
    print("ok")


def run():
    import rtmidi
    r = json.load(open(RULES))
    d = Drone(r)
    d.song_mode = "--song" in sys.argv
    ins, outs = rtmidi.MidiIn(), rtmidi.MidiOut()
    ins.open_port(ins.get_ports().index(r["port"]))
    ins.ignore_types(timing=False)
    kit = None
    if "Preview Kit" in " ".join(rtmidi.MidiIn().get_ports()):
        kit = rtmidi.MidiIn()
        kit.open_port(next(i for i, p in enumerate(kit.get_ports()) if p.startswith("Preview Kit")))
    last_clock = 0
    last_tick = time.perf_counter()
    outs.open_port(outs.get_ports().index(r["port"]))
    for m in d.brightness_ccs() + [[0xE0 | d.drone_ch, 0, 64]]:
        outs.send_message(m)
    playing = True
    try:
        while True:
            now = time.perf_counter()
            msgs = []
            while (msg := ins.get_message() or (kit and kit.get_message())):
                b = msg[0]
                if b == [0xFA]:
                    d.beat = 0
                    d.beats(0)
                    continue
                if b == [0xF8]:
                    last_clock = now
                    d.beats(1 / 24)
                    continue
                if len(b) == 3 and b[0] & 0xF0 == 0x90 and b[2] > 0:
                    print(f"{now:.3f} hit ch {(b[0] & 15) + 1} note {b[1]} vel {b[2]}", flush=True)
                    msgs += d.hit(now, b[0] & 15, b[1], b[2])
            if now - last_clock > 1:
                d.beats((now - last_tick) * r["bpm"] / 60)
            last_tick = now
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
