import sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))
from dub import Dub, KICK, SNARE

KIT_CH = 10
SOUND = {"kick": 36, "rim": 41, "hat": 38, "tom": 46, "snare": 37}
TRIGGER = {"kick": [KICK], "rim": [SNARE], "snare": [SNARE], "tom": [45], "hat": []}
VEL = {"kick": 70, "rim": 60, "hat": 35, "tom": 65, "snare": 45}


def part(bpm=70, bars=16):
    q = 60 / bpm
    ev = [(i * q / 4, "snare") for i in range(4)]
    for b in range(2):
        t = q + 4 * q * b
        ev += [(t + i * q / 2, "hat") for i in range(8)] + [(t + 2 * q, "kick"), (t + 2 * q, "rim")]
    cue = q + 8 * q
    ev += [(cue, "cue")]
    for b in range(bars):
        t = cue + 4 * q * b
        ev += [(t + i * q / 2, "hat") for i in range(8)] + [(t + 2 * q, "kick"), (t + 2 * q, "rim")]
        if b % 8 == 7:
            ev += [(t + 3 * q + i * q / 4, "tom") for i in range(4)]
    ev += [(cue + 4 * q * bars, "cue")]
    return sorted(ev)


def run(bpm=70, bars=16):
    o = rtmidi.MidiOut()
    o.open_port(o.get_ports().index("Deluge Port 1"))
    d, t0, ev = Dub(), time.perf_counter(), part(bpm, bars)
    try:
        while ev or d.running:
            now = time.perf_counter() - t0
            while ev and ev[0][0] <= now:
                _, kind = ev.pop(0)
                hits = [("kick", KICK), ("snare", SNARE), ("tom", 43)] if kind == "cue" else [(kind, n) for n in TRIGGER[kind]] or [(kind, None)]
                for k, (snd, trig) in enumerate(hits):
                    o.send_message([0x90 | KIT_CH, SOUND[snd], VEL[snd]])
                    o.send_message([0x80 | KIT_CH, SOUND[snd], 0])
                    if trig is not None:
                        d.hit(now + k * 0.01, trig)
            for m in d.tick(now):
                o.send_message(m)
            if not ev and now > 60 * 60:
                break
            time.sleep(0.001)
    finally:
        for m in d.silence():
            o.send_message(m)


if __name__ == "__main__":
    run(float(sys.argv[1]) if len(sys.argv) > 1 else 70)
