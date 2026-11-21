import random, sys, threading, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

DRONE, TOMS, RIDE, HAT, BELL, BASS, SAW = 1, 2, 3, 4, 7, 10, 11
DAFT = "daft" in sys.argv
GMA = "gma" in sys.argv
PERC = "perc" in sys.argv or not ("gma" in sys.argv)
if GMA:
    BASS = 13
BPM = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 100
STEP = 60 / BPM / 4
VAMP = [(40, [64, 67, 71, 74]), (40, [64, 67, 71, 74]), (45, [61, 64, 67, 71]), (45, [61, 64, 67, 71])]
BASSLINES = [
    {0: (0, 112, .5), 3: (0, 55, .3), 4: (12, 100, .4), 6: (10, 92, .4), 7: (0, 50, .3), 10: (7, 96, .5), 11: (0, 66, .3), 12: (12, 106, .4), 14: (10, 84, .4), 15: (9, 70, .3)},
    {0: (0, 112, .6), 2: (0, 58, .3), 3: (12, 98, .3), 6: (0, 90, .4), 8: (7, 80, .3), 9: (10, 96, .4), 11: (12, 104, .3), 13: (0, 60, .3), 14: (3, 88, .5)},
    {0: (0, 115, .4), 1: (0, 50, .2), 4: (0, 96, .3), 5: (12, 100, .3), 7: (10, 88, .4), 10: (0, 94, .3), 12: (7, 100, .4), 13: (5, 70, .3), 15: (-2, 80, .3)},
]

o = rtmidi.MidiOut()
o.open_port(o.get_ports().index("Deluge Port 1"))
held = set()


def hit(ch, n, v, gate=0.0):
    o.send_message([0x90 + ch, n, max(1, min(127, int(v)))])
    if gate:
        held.add((ch, n))
        threading.Timer(gate, lambda: (o.send_message([0x80 + ch, n, 0]), held.discard((ch, n)))).start()
    else:
        o.send_message([0x80 + ch, n, 0])


def roll():
    return {"line": random.randrange(len(BASSLINES)), "tom_len": random.choice([5, 7]),
            "tom": [random.random() < 0.45 for _ in range(7)], "ride_len": random.choice([3, 6]),
            "hat_open": random.choice([7, 11]), "stab": random.random() < 0.7}


def run():
    t0 = time.time()
    st = roll()
    step_n = 0
    bar = next((int(a[4:]) for a in sys.argv if a.startswith("bar=")), 0)
    while True:
        if bar % 16 == 0 and bar:
            st = roll()
            print(time.strftime("%T"), "bar", bar, "new variation", st["line"], st["tom_len"], flush=True)
        root, chord = VAMP[bar % 4]
        if bar % 4 == 0 and not GMA:
            hit(DRONE, root + 12, 40, gate=STEP * 16 * 4 * 0.95)
        line = BASSLINES[st["line"]]
        sweep = 0.5 - 0.5 * __import__("math").cos(2 * 3.14159 * (bar % 8 + 0.5) / 8)
        for s in range(16):
            if DAFT:
                if s % 2 == 0:
                    iv = (0, 12, 0, 12, 0, 12, 10, 12)[s // 2] if bar % 4 != 3 else (0, 12, 7, 12, 10, 12, 7, 5)[s // 2]
                    pump = 1.0 if s % 4 == 2 else 0.72
                    hit(BASS, root + iv, (55 + 50 * sweep) * pump, gate=STEP * 1.6)
                    hit(SAW, root + iv + 12, (25 + 45 * sweep) * pump, gate=STEP * 1.2)
            elif s in line:
                iv, v, g = line[s]
                hit(BASS, root + iv - (12 if GMA else 0), v * 0.82 + random.randint(-5, 5), gate=STEP * g * 2)
            v = (70, 30, 48, 34)[s % 4] + random.randint(-6, 6)
            layer = 0 if not PERC else min(3, bar // 16) if GMA else 3
            if layer == 0:
                step_n += 1
                t0 += STEP * (1.08 if s % 2 == 0 else 0.92)
                time.sleep(max(0, t0 - time.time()))
                continue
            if not GMA or s % 2 == 0:
                hit(HAT, 60 if step_n % st["hat_open"] else 64, max(4, v * (0.05 if GMA else 1)))
            tumbao = {4: (64, 80), 7: (52, 65), 12: (64, 85), 14: (52, 70), 15: (52, 55)} if GMA else {0: (57, 40), 2: (57, 30), 4: (64, 85), 6: (57, 45), 7: (52, 70), 8: (57, 38), 10: (57, 30), 11: (52, 60), 12: (64, 90), 14: (52, 75), 15: (52, 65)}
            if layer >= 2 and s in tumbao and random.random() < 0.92:
                n, v = tumbao[s]
                hit(TOMS, n, (v + random.randint(-8, 8)) * (0.6 if GMA else 1))
            elif not GMA and st["tom"][step_n % st["tom_len"]] and s % 2 and random.random() < 0.3:
                hit(TOMS, random.choice([60, 64]), random.randint(30, 55))
            if layer >= 3 and s in ((0, 10) if GMA else (0, 3, 6, 10, 12)) and random.random() < 0.4:
                hit(RIDE, 60, random.randint(22, 38))
            if st["stab"] and not GMA and s in (6, 14) and random.random() < 0.6:
                for n in chord[1:]:
                    hit(BELL, n, 42, gate=STEP * 0.8)
            step_n += 1
            t0 += STEP * (1.08 if s % 2 == 0 else 0.92)
            time.sleep(max(0, t0 - time.time()))
        bar += 1


try:
    print("groove on", BPM, flush=True)
    run()
finally:
    time.sleep(0.2)
    for n in range(24, 100):
        o.send_message([0x80 + BASS, n, 0])
    for c, n in list(held):
        o.send_message([0x80 + c, n, 0])
    for ch in range(16):
        o.send_message([0xB0 + ch, 123, 0])
