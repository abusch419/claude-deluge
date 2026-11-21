import random, sys, threading, time, rtmidi
import snare_throw as qu
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

CH = 12
BPM = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 96
BEAT = 60 / BPM
NOTES = [64, 66, 67, 69, 71, 74, 76]
PHRASES = [
    [(4, 2), (3, 1), (4, 5)],
    [(2, 1.5), (3, 0.5), (4, 2), (2, 4)],
    [(6, 3), (5, 1), (4, 4)],
    [(0, 2), (2, 2), (3, 1), (4, 3)],
    [(4, 1), (5, 1), (6, 2), (4, 4)],
]
BUSY = 5.5

o = rtmidi.MidiOut()
o.open_port(o.get_ports().index("Deluge Port 1"))
hits, toms = [], []
cue = threading.Event()
loud = [64]


def on_hit(e, _):
    m = e[0]
    if len(m) != 3 or m[0] != 0x99 or not m[2]:
        return
    now = time.time()
    hits.append(now)
    loud[0] = loud[0] * 0.9 + m[2] * 0.1
    if m[1] in (43, 45, 47, 48, 50):
        toms[:] = [t for t in toms if now - t < 1.5] + [now]
        if len(toms) >= 4:
            toms.clear()
            print(time.strftime("%T"), "fill heard: answering", flush=True)
            cue.set()


def rate():
    now = time.time()
    hits[:] = [t for t in hits if now - t < 6]
    return len(hits) / 6


def phrase():
    p = random.choice(PHRASES)
    shift = random.choice([0, 0, -1, 1])
    v = max(30, min(60, int(25 + loud[0] * 0.5)))
    threading.Thread(target=qu.throw, kwargs=dict(top=118, hold=sum(b for _, b in p) * BEAT, fall=9, chans=qu.DELUGE), daemon=True).start()
    prev = None
    for idx, beats in p:
        n = NOTES[max(0, min(len(NOTES) - 1, idx + shift))]
        o.send_message([0x90 + CH, n, v])
        o.send_message([0x90 + CH, n - 12, int(v * 0.85)])
        if prev:
            time.sleep(0.4)
            o.send_message([0x80 + CH, prev, 0])
            o.send_message([0x80 + CH, prev - 12, 0])
        time.sleep(beats * BEAT)
        prev = n
    time.sleep(0.5)
    o.send_message([0x80 + CH, prev, 0])
    o.send_message([0x80 + CH, prev - 12, 0])


ins = []
for name in ("Deluge Port 1", "Simmons SD350"):
    i = rtmidi.MidiIn()
    if name in i.get_ports():
        i.open_port(i.get_ports().index(name))
        i.set_callback(on_hit)
        ins.append(i)
print("lead waiting: play a tom fill, or play busy, to bring it in", flush=True)
try:
    while True:
        answered = cue.wait(0.5)
        if answered:
            cue.clear()
            time.sleep(BEAT * 0.5)
            phrase()
            cue.clear()
        elif rate() > BUSY:
            print(time.strftime("%T"), "busy: lead in", flush=True)
            phrase()
            time.sleep(BEAT * random.choice([2, 4]))
finally:
    for n in range(40, 100):
        o.send_message([0x80 + CH, n, 0])
