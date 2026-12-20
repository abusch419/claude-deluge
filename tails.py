"""Echo tails on Alex's own drums (QU-16 FX2, kit inputs only; the Deluge stays dry).
Snare accent -> snare tail. Hit after a gap (space) -> long kit tail. Tom fill -> longest kit tail.
usage: python3 tails.py        (--test for the decision self-check)"""
import sys, threading, time

SNARE, TOMS = (38, 40), (43, 45, 48)
COOL = {"snare": 3.0, "space": 4.0, "fill": 6.0}
SHAPE = {"snare": dict(top=95, hold=0.2, fall=2.5), "space": dict(top=105, hold=0.4, fall=5), "fill": dict(top=112, hold=0.6, fall=6)}


class Brain:
    def __init__(self):
        self.last_hit, self.toms, self.fired = -99.0, [], {k: -99.0 for k in COOL}

    def hit(self, note, vel, now):
        gap, self.last_hit = now - self.last_hit, now
        kind = None
        if note in TOMS:
            self.toms = [t for t in self.toms if now - t < 1.5] + [now]
            if len(self.toms) >= 3: kind = "fill"
        if kind is None and note in SNARE + TOMS and gap >= 1.0: kind = "space"
        if kind is None and note in SNARE and vel > 28: kind = "snare"
        if kind and now - self.fired[kind] >= COOL[kind]:
            self.fired[kind] = now
            return kind


def test():
    b = Brain()
    assert b.hit(38, 60, 0.0) == "space"
    assert b.hit(35, 90, 0.25) is None
    assert b.hit(38, 20, 0.5) is None
    assert b.hit(38, 60, 4.5) == "space"
    assert b.hit(38, 60, 4.75) == "snare"
    assert b.hit(38, 60, 5.0) is None
    assert b.hit(38, 60, 9.0) == "space"
    b.hit(43, 60, 20.0); b.hit(45, 60, 20.2)
    assert b.hit(48, 60, 20.4) == "fill"
    print("ok")


def main():
    import rtmidi, snare_throw as qu
    qu.setup()
    for p in qu.DELUGE:
        qu.send(0, p)
        qu.send(0x50, (p[0], 0x20, 0x04))
    kit = qu.KIT + [qu.CH2_FX2]
    chans = {"snare": [qu.CH2_FX2], "space": kit, "fill": kit}
    brain = Brain()

    def cb(e, _):
        m = e[0]
        if len(m) == 3 and m[0] == 0x99 and m[2]:
            kind = brain.hit(m[1], m[2], time.time())
            if kind:
                print(time.strftime("%T"), kind, flush=True)
                threading.Thread(target=qu.throw, kwargs=dict(chans=chans[kind], **SHAPE[kind]), daemon=True).start()

    i = rtmidi.MidiIn()
    i.open_port(rtmidi.MidiIn().get_ports().index("Deluge Port 1"))
    i.set_callback(cb)
    print("tails on (kit only)", flush=True)
    while True:
        time.sleep(1)


if __name__ == "__main__":
    test() if "--test" in sys.argv else main()
