import math, random, subprocess, sys, threading, time, array, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))
import snare_throw as qu

DRONE_CH, TOMS, RIDE, HAT, BELL, SAW = 1, 2, 3, 4, 7, 11
ROWS = {"drone": 0, "toms": 1, "ride": 2, "hat": 3, "pad": 4, "bells": 5, "pulse": 6}
ALWAYS = ("drone", "pulse")
LAYERS = ("toms", "ride", "hat", "pad", "bells")
SCALE = [54, 56, 57, 59, 61, 63, 64, 66, 68, 69, 71, 73, 75, 76, 78, 80, 81]
CHORD = [42, 49, 54, 61, 66]
BPM = 68
BAR = 240 / BPM
UP_DB, DOWN_DB, HOLD = -58, -66, 3
SIM_TOMS = {38: 61, 43: 54, 45: 57}
SIM_CYMBALS = {49, 51, 52, 55, 57, 59}

out = rtmidi.MidiOut()
out.open_port(out.get_ports().index("Deluge Port 1"))
lock = threading.Lock()
muted = {}
want = {k: k in ALWAYS or k in ("hat", "bells") for k in ROWS}
bloom_on = False
filt = [60.0]
filt_target = [60]


def note(ch, n, v, dur=0.0):
    out.send_message([0x90 + ch, n, v])
    if dur:
        threading.Timer(dur, out.send_message, ([0x80 + ch, n, 0],)).start()
    else:
        out.send_message([0x80 + ch, n, 0])


def read_mutes():
    txt = subprocess.run([sys.executable, "deluge.py", "pads"], capture_output=True, text=True).stdout
    for line in txt.splitlines():
        if "|" in line and line[:1].isdigit():
            muted[int(line[0])] = line.split("|")[1].split()[0].startswith("R")


def apply():
    with lock:
        read_mutes()
        for name, y in ROWS.items():
            on = want[name] or (bloom_on and name in ("toms", "ride", "pad"))
            if muted.get(y) == on:
                subprocess.run([sys.executable, "deluge.py", "pad", "16", str(y)], capture_output=True)


def later(fn, *a):
    threading.Thread(target=fn, args=a, daemon=True).start()


def cascade():
    start = random.randrange(0, 6)
    for i in range(8):
        note(BELL, SCALE[start + i], 70 - i * 4, 0.3)
        time.sleep(BAR / 8)


def throw_all():
    qu.throw(top=110, hold=0.6, fall=5, chans=qu.DELUGE + qu.KIT)


def swell():
    for n in CHORD:
        out.send_message([0x90 + SAW, n, 95])
    time.sleep(BAR * 2)
    for n in CHORD:
        out.send_message([0x80 + SAW, n, 0])


def drop():
    saved = dict(want)
    for k in LAYERS:
        want[k] = False
    apply()
    time.sleep(BAR * 2)
    want.update(saved)
    apply()


def shimmer():
    for n in (78, 81, 85, 88):
        note(BELL, n if (n - 6) % 12 in (0, 2, 3, 5, 7, 9, 10) else n - 1, 55, BAR)
        time.sleep(0.12)


def tom_fall():
    for n in (66, 63, 61, 59, 57, 54):
        note(TOMS, n, 80, 0.2)
        time.sleep(BAR / 6)


def sweep():
    filt_target[0] = 127
    time.sleep(BAR * 2)
    filt_target[0] = 120 if bloom_on else 60


def toggle_pad():
    want["pad"] = not want["pad"]
    apply()


def reroll():
    for k in LAYERS:
        want[k] = random.random() < 0.5
    apply()


SPDSX = {60: cascade, 61: throw_all, 62: swell, 63: drop, 64: shimmer, 65: tom_fall, 66: sweep, 67: toggle_pad, 68: reroll}


def on_deluge(e, _):
    m = e[0]
    if len(m) == 3 and m[0] == 0x99 and m[2] and m[1] in SPDSX:
        print("spdsx", SPDSX[m[1]].__name__, flush=True)
        later(SPDSX[m[1]])


sim_hit = [0.0]


def on_simmons(e, _):
    m = e[0]
    if len(m) != 3 or m[0] != 0x99 or not m[2]:
        return
    if m[1] in SIM_TOMS:
        note(TOMS, SIM_TOMS[m[1]], m[2])
    elif m[1] == 46:
        note(HAT, 57, m[2])
    elif m[1] in SIM_CYMBALS:
        note(RIDE, 54, m[2])
        sim_hit[0] = time.time()


def set_bloom(on):
    global bloom_on
    bloom_on = on
    filt_target[0] = 120 if on else 60
    print("BLOOM" if on else "calm", flush=True)
    for n in CHORD:
        out.send_message([(0x90 if on else 0x80) + SAW, n, 90 if on else 0])
    if on:
        later(qu.throw, 90, 0.5, 3, qu.DELUGE)
    later(apply)


def conductor():
    while True:
        time.sleep(BAR * random.choice([8, 12, 16]))
        k = random.choice(LAYERS)
        want[k] = not want[k]
        if sum(want[x] for x in LAYERS) < 2:
            want[random.choice([x for x in LAYERS if not want[x]])] = True
        print("conductor", k, want[k], flush=True)
        apply()


def listen():
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-f", "avfoundation", "-i", ":5",
                           "-af", "pan=mono|c0=0.5*c2+0.5*c3", "-ar", "24000", "-f", "s16le", "-"],
                          stdout=subprocess.PIPE)
    level, last_loud = -90.0, 0
    try:
        while True:
            buf = array.array("h", ff.stdout.read(2400))
            db = 20 * math.log10((math.sqrt(sum(s * s for s in buf) / len(buf)) or 1) / 32768)
            level = max(db, level * 0.97 + db * 0.03)
            loud = level > UP_DB or time.time() - sim_hit[0] < 0.1
            if loud:
                last_loud = time.time()
            if loud and not bloom_on:
                set_bloom(True)
            elif bloom_on and level < DOWN_DB and time.time() - last_loud > HOLD:
                set_bloom(False)
            filt[0] += (filt_target[0] - filt[0]) * 0.08
            out.send_message([0xB0 + DRONE_CH, 74, int(filt[0])])
    finally:
        ff.terminate()


def main():
    ins = []
    for name, cb in (("Simmons SD350", on_simmons), ("Deluge Port 1", on_deluge)):
        i = rtmidi.MidiIn()
        if name in i.get_ports():
            i.open_port(i.get_ports().index(name))
            i.set_callback(cb)
            ins.append(i)
    apply()
    later(conductor)
    print("space on", flush=True)
    try:
        listen()
    finally:
        for n in CHORD:
            out.send_message([0x80 + SAW, n, 0])
        out.send_message([0xB0 + DRONE_CH, 74, 60])
        for k in want:
            want[k] = True
        global bloom_on
        bloom_on = False
        apply()


main()
