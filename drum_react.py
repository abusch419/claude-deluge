import array, math, re, subprocess, threading, time, rtmidi

PAD, HARP, BASS, BASS_VOL = 15, 16, 8, 18
LEVELS = {"soft": (10, 6), "mid": (10, 6), "big": (13, 8)}
BAR = 6144
TOMS = (43, 45, 48)
toms, busy = [], threading.Lock()


def log(*a):
    print(time.strftime("%T"), *a, flush=True)


def vol(clip, v):
    subprocess.run(["python3", "live.py", "volume", str(clip), str(v)], capture_output=True)


def tick():
    s = subprocess.run(["python3", "deluge.py", "state"], capture_output=True, text=True).stdout
    m = re.search(r"tick (\d+)", s)
    return int(m.group(1)) if m else None


def wait_downbeat():
    t = tick()
    if t is not None:
        time.sleep(((BAR - t % BAR) / BAR) * 2.5)


bass_in = [False]
big_since = [None]
ARM_AFTER = 20


def drop_bass():
    if bass_in[0]:
        return
    if (big_since[0] is None or time.time() - big_since[0] < ARM_AFTER):
        log("fill ignored: not taking off yet")
        return
    if not busy.acquire(blocking=False):
        return
    try:
        bass_in[0] = True
        wait_downbeat()
        vol(BASS, BASS_VOL)
        log("fill: bass IN (finale)")
        time.sleep(2.5)
    finally:
        busy.release()


ROUND = 8 * BAR
ENTER_AT = 2 * ROUND
SEC_PER_TICK = 2.5 / BAR


def rounds():
    last = 0
    while True:
        t = tick()
        if t is None:
            time.sleep(0.5)
            continue
        if t < last:
            bass_in[0] = False
            vol(BASS, 0)
            log("restart: bass out")
        last = t
        if not bass_in[0] and ENTER_AT - BAR // 4 <= t < ENTER_AT + BAR:
            time.sleep(max(0, (ENTER_AT - t) * SEC_PER_TICK - 0.05))
            bass_in[0] = True
            vol(BASS, BASS_VOL)
            log("round 3: bass IN")
        time.sleep(0.1)


def heard(e, _):
    m = e[0]
    if len(m) == 3 and m[0] & 0xF0 == 0x90 and m[2] and m[1] in TOMS:
        now = time.time()
        toms[:] = [t for t in toms if now - t < 1.5] + [now]
        if len(toms) >= 4:
            toms.clear()
            threading.Thread(target=drop_bass, daemon=True).start()


def state_for(level, cur):
    if level > -58:
        return "big"
    if level < -70:
        return "soft"
    if cur == "big" and level < -62 or cur == "soft" and level > -66:
        return "mid"
    return cur


assert state_for(-50, "mid") == "big" and state_for(-75, "mid") == "soft"
assert state_for(-60, "big") == "big" and state_for(-64, "big") == "mid"

if __name__ == "__main__":
    listener = rtmidi.MidiIn()
    listener.open_port(rtmidi.MidiIn().get_ports().index("Deluge Port 1"))
    threading.Thread(target=rounds, daemon=True).start()
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-f", "avfoundation", "-i", ":5", "-af",
                           "pan=mono|c0=0.5*c2+0.5*c3", "-ar", "24000", "-f", "s16le", "-"], stdout=subprocess.PIPE)
    level, cur = -90.0, "mid"
    vol(BASS, 0)
    log("drum react on, bass out")
    try:
        while True:
            buf = array.array("h", ff.stdout.read(2400))
            db = 20 * math.log10((math.sqrt(sum(s * s for s in buf) / len(buf)) or 1) / 32768)
            level = level * 0.995 + db * 0.005
            new = state_for(level, cur)
            if new != cur:
                cur = new
                big_since[0] = time.time() if cur == "big" else None
                if cur == "soft" and bass_in[0]:
                    bass_in[0] = False
                    vol(BASS, 0)
                    log("soft: bass out")
                p, h = LEVELS[cur]
                log(cur, "%.0f dB" % level, "pad", p, "harp", h)
                vol(PAD, p)
                vol(HARP, h)
    finally:
        ff.terminate()
        vol(PAD, 10)
        vol(HARP, 6)
        vol(BASS, BASS_VOL)
