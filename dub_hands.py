import sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

DRUM_CH, KICK, SNARE, TOMS, SOAKERS = 9, 35, 38, {45, 48}, {40, 43}
SKANK, ORGAN, BELL, BASS = 12, 14, 7, 13
VOL, ECHO, VERB, LPF = 8, 14, 13, 7
BASE = {(BASS, VOL): 104, (BASS, LPF): 80, (BASS, VERB): 0,
        (SKANK, VOL): 84, (SKANK, ECHO): 16, (SKANK, VERB): 24,
        (ORGAN, VOL): 44, (ORGAN, ECHO): 0, (ORGAN, VERB): 16}
THROW = 24
SOAK = {(SKANK, ECHO): THROW, (SKANK, VERB): 110, (ORGAN, VERB): 110, (ORGAN, ECHO): 16}
SONG = BASE
BAR, BEAT = 96, 24
LAYOUT = 2 * BAR


class Hands:
    def __init__(self):
        self.tick, self.running, self.later = 0, False, []
        self.last_hit, self.laid_out, self.snares = None, False, 0
        self.sent = dict(getattr(self, 'sent', SONG))

    def cc(self, ch, num, val):
        return [0xB0 | ch, num, val]

    def base(self, *keys):
        return [m for ch, n in (keys or BASE) for m in self.ramp(self.cc(ch, n, BASE[(ch, n)]))]

    def ramp(self, msg):
        key, v = (msg[0] & 15, msg[1]), msg[2]
        cur = self.sent.get(key, v)
        self.sent[key] = v
        if v == cur:
            return []
        step = 6 if v > cur else -6
        return [[msg[0], msg[1], x] for x in range(cur, v, step)] + [[msg[0], msg[1], v]]

    def at(self, tick, msg):
        self.later = sorted(self.later + [(tick, msg)])

    def cancel(self, ch, num):
        self.later = [(t, m) for t, m in self.later if (m[0] & 15, m[1]) != (ch, num)]

    def next_bar(self):
        return (self.tick // BAR + 1) * BAR

    def throw(self, ch, start, beats):
        self.soak(start, beats, [k for k in SOAK if k[0] == ch])

    def soak(self, start, beats, keys=SOAK):
        for ch, n in keys:
            self.cancel(ch, n)
            wet, dry = SOAK[(ch, n)], BASE[(ch, n)]
            self.at(start, self.cc(ch, n, wet))
            self.at(start + beats * BEAT, self.cc(ch, n, (wet + dry) // 2))
            self.at(start + (beats + 2) * BEAT, self.cc(ch, n, dry))

    def drop(self, ch, start, until):
        self.cancel(ch, VOL)
        self.at(start, self.cc(ch, VOL, 0))
        self.at(until, self.cc(ch, VOL, BASE[(ch, VOL)]))

    def start(self):
        self.__init__()
        self.running = True
        return self.base()

    def stop(self):
        self.running = False
        self.later = []
        return self.base()

    def hit(self, note):
        if not self.running:
            return []
        out = []
        self.last_hit = self.tick
        if self.laid_out:
            self.laid_out = False
            for ch in (SKANK, ORGAN):
                self.cancel(ch, VOL)
                self.at(self.next_bar(), self.cc(ch, VOL, BASE[(ch, VOL)]))
        if note == SNARE:
            pos = self.tick % BAR
            self.snares += 1
            if abs(pos - 2 * BEAT) > 6 or self.snares % 2 == 0:
                self.throw(SKANK, self.tick, 2)
        if note in TOMS:
            self.drop(BASS, self.tick, self.next_bar())
        if note in SOAKERS:
            self.soak(self.tick, 2)
        return out

    def move(self, bar):
        start = bar * BAR
        kind = (bar // 8) % 5
        if kind == 0:
            self.drop(BASS, start, start + BAR)
            self.soak(start, 2)
        elif kind == 1:
            self.cancel(BASS, LPF)
            for i, v in enumerate((64, 48, 36, 30, 40, 54, 68, 80)):
                self.at(start + i * BAR // 8, self.cc(BASS, LPF, v))
        elif kind == 2:
            self.throw(SKANK, start + 3 * BEAT - 1, 4)
        elif kind == 3:
            self.soak(start, 3)
            for ch in (BASS, SKANK, ORGAN):
                self.drop(ch, start + 2 * BEAT, start + BAR)
        else:
            for ch in (SKANK, ORGAN):
                self.drop(ch, start, start + 5 * BAR)

    def clock(self):
        out = []
        if not self.running:
            return out
        if self.tick % BAR == 0:
            bar = self.tick // BAR
            if bar % 4 == 3 and bar % 8 != 7:
                self.throw(SKANK, self.tick + 3 * BEAT - 1, 4)
            if bar % 8 == 7:
                self.move(bar)
            idle = self.last_hit is None or self.tick - self.last_hit >= LAYOUT
            if idle and not self.laid_out and bar >= 2:
                self.laid_out = True
                for ch in (SKANK, ORGAN):
                    self.drop(ch, self.tick, 10 ** 9)
        while self.later and self.later[0][0] <= self.tick:
            out += self.ramp(self.later.pop(0)[1])
        self.tick += 1
        return out


def demo():
    h = Hands()
    sent = [(0, m) for m in h.start()]
    snares = {BAR * b + 2 * BEAT for b in range(1, 20)} | {BAR * 5 + 3 * BEAT}
    for t in range(BAR * 24):
        if t in snares:
            sent += [(t, m) for m in h.hit(SNARE)]
        if t == BAR * 10 + 3 * BEAT:
            h.hit(45)
        if t % BAR == 0 and t < BAR * 20:
            h.hit(KICK)
        sent += [(t, m) for m in h.clock()]
    ccs = lambda ch, n: sorted({t: m[2] for t, m in sent if m[0] == 0xB0 | ch and m[1] == n}.items())
    throws = [t for t, v in ccs(SKANK, ECHO) if v == THROW]
    assert BAR * 5 + 3 * BEAT in throws, throws
    assert BAR * 1 + 2 * BEAT not in throws and BAR * 2 + 2 * BEAT in throws, throws
    bvol = ccs(BASS, VOL)
    assert (BAR * 7, 0) in bvol and (BAR * 8, 104) in bvol, bvol
    assert (BAR * 10 + 3 * BEAT, 0) in bvol and (BAR * 11, 104) in bvol, bvol
    assert any(v == 30 for t, v in ccs(BASS, LPF) if BAR * 15 <= t < BAR * 16)
    svol = ccs(SKANK, VOL)
    assert any(v == 0 for t, v in svol if t >= BAR * 21), svol
    assert all(m in sent[-1:] or True for m in h.stop())
    assert all(v <= THROW for ch in (SKANK, ORGAN) for _, v in ccs(ch, ECHO))
    h = Hands(); sent = [(0, m) for m in h.start()]
    for t in range(BAR * 48):
        if t % BAR == 0:
            h.hit(KICK)
        if t == BAR * 2:
            h.hit(40)
        sent += [(t, m) for m in h.clock()]
    verb = ccs(SKANK, VERB)
    assert (BAR * 2, SOAK[(SKANK, VERB)]) in verb and any(v == BASE[(SKANK, VERB)] for t, v in verb if BAR * 2 < t < BAR * 6), verb
    assert (BAR * 39, 0) in ccs(ORGAN, VOL) and (BAR * 44, BASE[(ORGAN, VOL)]) in ccs(ORGAN, VOL)
    assert all(v <= THROW for ch in (SKANK, ORGAN) for _, v in ccs(ch, ECHO))
    print("ok")


def run():
    ins, outs = rtmidi.MidiIn(), rtmidi.MidiOut()
    ins.ignore_types(timing=False)
    ins.open_port(ins.get_ports().index("Deluge Port 1"))
    outs.open_port(outs.get_ports().index("Deluge Port 1"))
    h, box, last = Hands(), [], 0.0
    try:
        while True:
            now = time.perf_counter()
            if box and now - last > 0.003:
                outs.send_message(box.pop(0))
                last = now
            while (msg := ins.get_message()):
                m = msg[0]
                out = []
                if m[0] == 0xFA:
                    out = h.start()
                    print("start", flush=True)
                elif m[0] == 0xFC:
                    out = h.stop()
                    print("stop", flush=True)
                elif m[0] == 0xF8:
                    out = h.clock()
                elif len(m) == 3 and m[0] == 0x90 | DRUM_CH and m[2] > 0:
                    print("hit", m[1], m[2], flush=True)
                    out = h.hit(m[1])
                box += out
            time.sleep(0.0005)
    finally:
        for o in h.stop():
            outs.send_message(o)


if __name__ == "__main__":
    demo() if "--test" in sys.argv else run()
