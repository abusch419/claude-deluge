import random, sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

o = rtmidi.MidiOut()
o.open_port(o.get_ports().index("Deluge Port 1"))
STEP = 60 / 100 / 4
PAD, ZAP, RIDE, HAT = 1, 2, 3, 4
SCALE = [57, 59, 61, 64, 66, 67, 69, 71, 73, 76]
ROOTS = [45, 50, 43, 47]
on = set()


def note(ch, n, v):
    o.send_message([0x90 + ch, n, v])
    on.add((ch, n))


def off(ch, n):
    o.send_message([0x80 + ch, n, 0])
    on.discard((ch, n))


def run(minutes):
    end = time.time() + 60 * minutes
    zap = [random.random() < 0.35 for _ in range(11)]
    hat = [random.random() < 0.5 for _ in range(7)]
    ride = [random.random() < 0.3 for _ in range(13)]
    pad, step, t = [], 0, time.time()
    while time.time() < end:
        if step % (16 * random.choice([8, 12, 16])) == 0 or not pad:
            for n in pad:
                off(PAD, n)
            r = random.choice(ROOTS)
            pad = [r, r + 7, r + 12]
            for n in pad:
                note(PAD, n, 70)
        if step % 64 == 0:
            for pat in (zap, hat, ride):
                i = random.randrange(len(pat))
                pat[i] = not pat[i]
        if zap[step % 11] and random.random() < 0.8:
            n = random.choice(SCALE)
            note(ZAP, n, random.randint(50, 110))
            o.send_message([0x80 + ZAP, n, 0])
        if hat[step % 7]:
            note(HAT, 60, random.randint(30, 90))
            o.send_message([0x80 + HAT, 60, 0])
        if ride[step % 13] and random.random() < 0.6:
            note(RIDE, 60, random.randint(40, 80))
            o.send_message([0x80 + RIDE, 60, 0])
        step += 1
        t += STEP * (1 + random.uniform(-0.03, 0.03))
        time.sleep(max(0, t - time.time()))


try:
    run(float(sys.argv[1]) if len(sys.argv) > 1 else 60)
finally:
    for ch, n in list(on):
        o.send_message([0x80 + ch, n, 0])
    for ch in range(16):
        o.send_message([0xB0 + ch, 123, 0])
