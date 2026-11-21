import random, sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

CH = int(next((a[3:] for a in sys.argv if a.startswith("ch=")), 11))
BPM = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 96
BEAT = 60 / BPM * 1.5
NOTES = [64, 66, 67, 69, 71, 74, 76]
PHRASES = [
    [(4, 2), (3, 1), (4, 5)],
    [(2, 1.5), (3, 0.5), (4, 2), (2, 4)],
    [(6, 3), (5, 1), (4, 4)],
    [(0, 2), (2, 2), (3, 1), (4, 3)],
    [(4, 1), (5, 1), (6, 2), (4, 4)],
]

o = rtmidi.MidiOut()
o.open_port(o.get_ports().index("Deluge Port 1"))
cur = None
try:
    while True:
        phrase = random.choice(PHRASES)
        shift = random.choice([0, 0, -1, 1])
        for idx, beats in phrase:
            n = NOTES[max(0, min(len(NOTES) - 1, idx + shift))]
            o.send_message([0x90 + CH, n, random.randint(48, 62)])
            time.sleep(beats * BEAT * 0.95)
            o.send_message([0x80 + CH, n, 0])
            time.sleep(beats * BEAT * 0.05)
        print(time.strftime("%T"), "phrase", phrase, flush=True)
        time.sleep(BEAT * random.choice([4, 6, 8]))
finally:
    for n in range(40, 100):
        o.send_message([0x80 + CH, n, 0])
