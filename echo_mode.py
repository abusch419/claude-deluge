import array, math, re, subprocess, sys, threading, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))
import snare_throw as qu

COOL = 4.0
last = {"snare": 0.0, "crash": 0.0, "fill": 0.0}
toms = []
deluge_db = [0x54]


def throw(kind, **kw):
    if time.time() - last[kind] < COOL:
        return
    last[kind] = time.time()
    print(time.strftime("%T"), kind, flush=True)
    threading.Thread(target=qu.throw, kwargs=kw, daemon=True).start()


def on_triggers(e, _):
    m = e[0]
    if len(m) != 3 or m[0] != 0x99 or not m[2]:
        return
    if m[1] == 38 and m[2] > 28:
        throw("snare", top=100, hold=0.2, fall=2.5, chans=qu.DELUGE + [qu.CH2_FX2])
    elif m[1] in (43, 45, 48):
        now = time.time()
        toms[:] = [t for t in toms if now - t < 1.5] + [now]
        if len(toms) >= 4:
            throw("fill", top=115, hold=0.8, fall=4, chans=qu.DELUGE + qu.KIT)


def on_simmons(e, _):
    m = e[0]
    if len(m) == 3 and m[0] == 0x99 and m[2] and m[1] in (49, 51, 52, 55, 57, 59):
        throw("crash", top=110, hold=0.5, fall=5, chans=qu.DELUGE)


def energy():
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-f", "avfoundation", "-i", ":5",
                           "-af", "pan=mono|c0=0.5*c2+0.5*c3", "-ar", "24000", "-f", "s16le", "-"],
                          stdout=subprocess.PIPE)
    level = -90.0
    try:
        while True:
            buf = array.array("h", ff.stdout.read(2400))
            db = 20 * math.log10((math.sqrt(sum(s * s for s in buf) / len(buf)) or 1) / 32768)
            level = level * 0.995 + db * 0.005
            cur = deluge_db[0]
            target = cur
            if level > -58 and cur != 0x5E:
                target = 0x5E
            elif level < -62 and cur == 0x5E:
                target = 0x54
            elif level < -70 and cur == 0x54:
                target = 0x4A
            elif level > -66 and cur == 0x4A:
                target = 0x54
            if target != cur:
                deluge_db[0] = target
                print(time.strftime("%T"), "deluge level", hex(target), "%.0f dB" % level, flush=True)
                for c in (0x26, 0x27):
                    qu.send(target, (c, 0x20, 0x04))
    finally:
        ff.terminate()
        for c in (0x26, 0x27):
            qu.send(0x54, (c, 0x20, 0x04))


TABLE = [(100, 0x44 * 128 + 0x31), (200, 0x54 * 128 + 0x22), (400, 0x64 * 128 + 0x05), (800, 0x73 * 128 + 0x70), (1360, 16383)]


def delay_value(ms):
    ms = max(100, min(1360, ms))
    for (a, va), (b, vb) in zip(TABLE, TABLE[1:]):
        if ms <= b:
            f = math.log2(ms / a) / math.log2(b / a)
            v = round(va + f * (vb - va))
            return v >> 7, v & 0x7F


def set_delay(bpm):
    beat = 60000 / bpm
    for vx, ms in ((0x05, beat * 0.75), (0x07, beat)):
        while ms > 1360:
            ms /= 2
        msb, lsb = delay_value(ms)
        qu.nrpn(0x01, 0x48, msb, vx)
        qu.nrpn(0x01, 0x49, lsb, vx)
    print(time.strftime("%T"), "echo synced to %d bpm" % bpm, flush=True)


def tempo_sync():
    bpm = None
    while True:
        st = subprocess.run([sys.executable, "deluge.py", "state"], capture_output=True, text=True).stdout
        m = re.search(r"(\d+) bpm", st)
        if m and int(m.group(1)) != bpm:
            bpm = int(m.group(1))
            set_delay(bpm)
        time.sleep(2)


assert delay_value(100) == (0x44, 0x31) and delay_value(400) == (0x64, 0x05) and delay_value(800) == (0x73, 0x70)
ins = []
for name, cb in (("Deluge Port 1", on_triggers), ("Simmons SD350", on_simmons)):
    i = rtmidi.MidiIn()
    if name in i.get_ports():
        i.open_port(i.get_ports().index(name))
        i.set_callback(cb)
        ins.append(i)
threading.Thread(target=tempo_sync, daemon=True).start()
print("echo mode on", flush=True)
energy()
