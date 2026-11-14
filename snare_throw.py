import rtmidi, time, threading, sys, random

CH2_FX2 = (0x21, 0x20, 0x11)
KIT = [(0x20 + c, 0x20, 0x11) for c in range(4)]
DELUGE = [(0x20 + c, 0x20, 0x11) for c in (6, 7)]
MIX = KIT + DELUGE
DEEP = 'deep' in sys.argv
BED = 45 if DEEP else 20
KITBED = 90 if 'wetdrums' in sys.argv else 0
FX2_MASTER = (0x01, 0x17, 0x07)
FX2_RET = (0x09, 0x17, 0x07)
UNITY = 0x62
MIX56_LEVEL = {0x20: 0x7F, 0x21: 0x7F, 0x22: 0x78, 0x23: 0x78, 0x26: 0x4A, 0x27: 0x4A, 0x09: 0x62}
out = rtmidi.MidiOut(); out.open_port(out.get_ports().index("QU-16 MIDI In"))
lock = threading.Lock()


def send(v, p=CH2_FX2):
    with lock:
        for cc, b in ((0x63, p[0]), (0x62, p[1]), (0x06, v), (0x26, p[2])):
            out.send_message([0xB0, cc, b])


def nrpn(ch, pid, va, vx):
    with lock:
        for cc, b in ((0x63, ch), (0x62, pid), (0x06, va), (0x26, vx)):
            out.send_message([0xB0, cc, b])


def setup():
    for c in range(0x20, 0x28):
        nrpn(c, 0x55, 0x01, 0x11)
    for c in range(0x20, 0x26):
        nrpn(c, 0x50, 0x01, 0x11)
    nrpn(0x09, 0x18, 0x01, 0x07)
    nrpn(0x30, 0x51, 0x00, 0x07)
    for c in (0x20, 0x21, 0x22, 0x23, 0x26, 0x27, 0x09):
        nrpn(c, 0x55, 0x01, 0x04)
        nrpn(c, 0x50, 0x01, 0x04)
        send(MIX56_LEVEL.get(c, 0x58), (c, 0x20, 0x04))
    send(0x62, (0x64, 0x17, 0x07))
    with lock:
        out.send_message([0x90, 0x64, 0x3F]); out.send_message([0x90, 0x64, 0x00])
    nrpn(0x60, 0x51, 0x00, 0x07)
    nrpn(0x64, 0x51, 0x01, 0x07)
    nrpn(0x09, 0x55, 0x01, 0x05)
    nrpn(0x09, 0x50, 0x00, 0x05)
    send(0x62, (0x09, 0x20, 0x05))
    send(0x62, (0x65, 0x17, 0x07))
    with lock:
        out.send_message([0x90, 0x65, 0x3F]); out.send_message([0x90, 0x65, 0x00])


def throw(top=100, hold=0.25, fall=1.6, chans=(CH2_FX2,)):
    print('send', top, len(chans), flush=True)
    for p in chans: send(top, p)
    time.sleep(hold)
    steps = 16
    for k in range(steps, -1, -1):
        for p in chans: send(max(int(top * k / steps), BED if p in DELUGE else KITBED if p in KIT else 0), p)
        time.sleep(fall / steps)


def drop():
    print('drop', flush=True)
    for p in DELUGE: send(120, p)
    with lock:
        for n in (0x26, 0x27):
            out.send_message([0x90, n, 0x7F]); out.send_message([0x90, n, 0x00])
    time.sleep(60 / 70 * 4)
    with lock:
        for n in (0x26, 0x27):
            out.send_message([0x90, n, 0x3F]); out.send_message([0x90, n, 0x00])
    for p in DELUGE: send(BED, p)


if __name__ == "__main__":
    setup()
    send(UNITY, FX2_MASTER)
    send(UNITY, FX2_RET)
    with lock:
        for note in (0x01, 0x09):
            out.send_message([0x90, note, 0x3F]); out.send_message([0x90, note, 0x00])
    for p in KIT: send(KITBED, p)
    for p in DELUGE: send(0 if sys.argv[1:] == ['zero'] else BED, p)
    with lock:
        for n in (0x26, 0x27):
            out.send_message([0x90, n, 0x3F]); out.send_message([0x90, n, 0x00])
    if sys.argv[1:] == ["zero"]:
        sys.exit()
    ins = []
    for name in rtmidi.MidiIn().get_ports():
        if 'Logic' in name: continue
        x = rtmidi.MidiIn(); x.open_port(rtmidi.MidiIn().get_ports().index(name)); x.ignore_types(timing=(name != 'Deluge Port 1')); ins.append(x)
    last = 0
    ticks = 0
    print("listening", flush=True)
    while True:
        m = next((y for y in (x.get_message() for x in ins) if y), None)
        if not m:
            time.sleep(0.001); continue
        s, n, v = (m[0] + [0, 0])[:3]
        if s == 0xFA:
            ticks = 0
        elif s == 0xF8:
            ticks += 1
            if ticks % (24 * (8 if DEEP else 16)) == 24 * (7 if DEEP else 15):
                group = random.choice([DELUGE, DELUGE, KIT, [CH2_FX2] + DELUGE, MIX])
                top = random.choice([65, 75, 85])
                threading.Thread(target=throw, args=(top, 0.4, random.choice([2.6, 3.4, 4.5] if DEEP else [1.8, 2.6, 3.4]), group), daemon=True).start()
        if s & 0xF0 == 0x90 and v > 0:
            print("hit", s & 15, n, v, flush=True)
        if s == 0x99 and n in (38, 40) and v >= 6 and time.time() - last > 1.0:
            last = time.time()
            big = v >= 25
            threading.Thread(target=throw, args=(95 if big else 70, 0.4 if big else 0.25, 3.0 if big else 1.8, MIX if big else (CH2_FX2,)), daemon=True).start()
