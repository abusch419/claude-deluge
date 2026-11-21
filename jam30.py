import random, sys, threading, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

DRONE, TOMS, RIDE, HAT, PAD, BELL, BASS, SAW, NOISE = 1, 2, 3, 4, 6, 7, 10, 11, 12
BPM = 118
STEP = 60 / BPM / 4
PROG = [(38, [62, 65, 69, 72]), (43, [59, 62, 67, 71]), (45, [60, 64, 69, 72]), (48, [60, 64, 67, 71])]
MELODY = [74, 76, 77, 79, 81, 84, 86]

SECTIONS = [
    ("dawn", 3, {"drone", "pulse", "bells"}, 0),
    ("groove", 4, {"drone", "pulse", "bass", "hat", "bells"}, 0),
    ("build", 4, {"pulse", "bass", "hat", "arp", "ride", "pad"}, 0),
    ("breakdown", 2, {"drone", "pad", "riser"}, 0),
    ("peak", 4, {"pulse", "bass", "hat", "arp", "ride", "pad", "saw", "bells"}, 0),
    ("type2", 4, {"pulse", "bass", "hat", "arp", "grit", "bells"}, 2),
    ("space", 3, {"drone", "half", "bass", "pad", "bells"}, 2),
    ("peak2", 4, {"pulse", "bass", "hat", "arp", "ride", "pad", "saw", "bells"}, 0),
    ("comedown", 2, {"drone", "pad", "bells"}, 0),
]

o = rtmidi.MidiOut()
o.open_port(o.get_ports().index("Deluge Port 1"))
held = set()
energy = [0.0]


def on(ch, n, v):
    o.send_message([0x90 + ch, n, max(1, min(127, int(v)))])
    held.add((ch, n))


def off(ch, n):
    o.send_message([0x80 + ch, n, 0])
    held.discard((ch, n))


def hit(ch, n, v):
    on(ch, n, v)
    off(ch, n)


def release(ch):
    for c, n in list(held):
        if c == ch:
            off(c, n)


def listen():
    i = rtmidi.MidiIn()
    hits = []

    def cb(e, _):
        m = e[0]
        if len(m) == 3 and m[0] == 0x99 and m[2]:
            hits.append(time.time())
    for name in ("Deluge Port 1", "Simmons SD350"):
        x = rtmidi.MidiIn()
        if name in x.get_ports():
            x.open_port(x.get_ports().index(name))
            x.set_callback(cb)
            listeners.append(x)
    while True:
        now = time.time()
        hits[:] = [t for t in hits if now - t < 8]
        energy[0] = len(hits) / 8
        time.sleep(0.5)


listeners = []


def plan():
    t, out = 0, []
    for name, minutes, parts, shift in SECTIONS:
        bars = int(minutes * 60 / (STEP * 16)) // 8 * 8
        out.append((t, t + bars, name, parts, shift))
        t += bars
    return out


def run(start_section=0):
    sections = plan()[start_section:]
    offset = sections[0][0]
    bar, t0 = offset, time.time()
    arp_i, chord_i, prev_root = 0, -1, None
    for s0, s1, name, parts, shift in sections:
        print(time.strftime("%T"), "section", name, "bars", s0, "-", s1, flush=True)
        if "riser" in parts:
            on(NOISE, 62, 70)
        else:
            release(NOISE)
        while bar < s1:
            if energy[0] > 3.5 and name in ("build", "breakdown") and (bar - s0) % 8 == 0 and bar - s0 >= 16:
                print(time.strftime("%T"), "big playing: moving on early", flush=True)
                break
            ci = (bar // 2) % 4
            root, chord = PROG[ci]
            root, chord = root + shift, [n + shift for n in chord]
            if ci != chord_i:
                chord_i = ci
                for ch in (PAD, SAW, DRONE):
                    release(ch)
                if "pad" in parts:
                    for n in chord:
                        on(PAD, n, 38)
                if "saw" in parts:
                    for n in chord:
                        on(SAW, n - 12, 45)
                if "drone" in parts:
                    on(DRONE, root + 12, 50)
            for step in range(16):
                beat = step % 4 == 0
                half = "half" in parts
                if "pulse" in parts and beat:
                    hit(BASS, root - 12, 95 if step == 0 else 75)
                if half and step in (0, 10):
                    hit(BASS, root - 12, 90)
                if "bass" in parts and step in (3, 6, 11, 14):
                    hit(BASS, root + (12 if step == 6 else 7 if step == 14 else 0), 60 + random.randint(-6, 6))
                if "hat" in parts and step % 2 == 1:
                    hit(HAT, 60, random.randint(28, 48))
                if "ride" in parts and beat:
                    hit(RIDE, 60, 35)
                if "arp" in parts:
                    tones = chord + [n + 12 for n in chord]
                    if random.random() < (0.9 if name.startswith("peak") else 0.7):
                        hit(BELL, tones[arp_i % len(tones)], 40 + (12 if beat else 0))
                    arp_i += 1
                elif "bells" in parts and step in (0, 6, 10) and random.random() < 0.35:
                    hit(BELL, random.choice(MELODY) + shift, random.randint(30, 50))
                if "grit" in parts and step in (2, 7, 13) and random.random() < 0.5:
                    hit(TOMS, random.choice([50, 53, 57, 60]) + shift, random.randint(45, 70))
                if (bar - s0) % 8 == 7 and step >= 12 and "pulse" in parts:
                    hit(TOMS, 62 - step, 60)
                t0 += STEP * (1 + (0.04 if step % 2 else -0.04) * ("groove" == name))
                time.sleep(max(0, t0 - time.time()))
            bar += 1
    for ch in (PAD, SAW, DRONE, NOISE):
        release(ch)
    print(time.strftime("%T"), "done", flush=True)


def selfcheck():
    p = plan()
    total = p[-1][1] * STEP * 16 / 60
    assert 28 <= total <= 31, total
    assert all(s1 > s0 and (s1 - s0) % 8 == 0 for s0, s1, *_ in p)
    print("plan ok, %.1f min" % total)


if __name__ == "__main__":
    selfcheck()
    if "--check" in sys.argv:
        sys.exit()
    threading.Thread(target=listen, daemon=True).start()
    try:
        run(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    finally:
        for c, n in list(held):
            off(c, n)
        for ch in range(16):
            o.send_message([0xB0 + ch, 123, 0])
