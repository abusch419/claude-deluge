import math, subprocess, sys, time, array, threading, rtmidi
import snare_throw as qu
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

SAW, DRONE = 11, 1
ROCK_ROWS = (1, 2, 4)
CHORD = [42, 49, 54, 61, 66]
RATE, WIN = 24000, 1200
UP_DB, DOWN_DB, HOLD = -58, -66, 3
SIMMONS_CYMBALS = {49, 51, 52, 55, 57, 59}

o = rtmidi.MidiOut()
o.open_port(o.get_ports().index("Deluge Port 1"))
sim = rtmidi.MidiIn()
sim_hit = [0]
if "Simmons SD350" in sim.get_ports():
    sim.open_port(sim.get_ports().index("Simmons SD350"))
    sim.set_callback(lambda e, _: e[0][0] & 0xF0 == 0x90 and e[0][2] and e[0][1] in SIMMONS_CYMBALS and sim_hit.__setitem__(0, time.time()))


def cc(ch, n, v):
    o.send_message([0xB0 + ch, n, int(v)])


def mutes():
    for y in ROCK_ROWS:
        subprocess.run([sys.executable, "deluge.py", "pad", "16", str(y)], capture_output=True)


def bloom(on):
    threading.Thread(target=mutes).start()
    if on:
        threading.Thread(target=qu.throw, kwargs={"top": 90, "hold": 0.5, "fall": 3, "chans": qu.DELUGE}).start()
    for n in CHORD:
        o.send_message([(0x90 if on else 0x80) + SAW, n, 90 if on else 0])
    print("BLOOM" if on else "calm", flush=True)


def main():
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-f", "avfoundation", "-i", ":5",
                           "-af", "pan=mono|c0=0.5*c2+0.5*c3", "-ar", str(RATE), "-f", "s16le", "-"],
                          stdout=subprocess.PIPE)
    level, filt, state, last_loud = -90.0, 60.0, False, 0
    mutes()
    try:
        while True:
            buf = array.array("h", ff.stdout.read(WIN * 2))
            rms = math.sqrt(sum(s * s for s in buf) / len(buf)) or 1
            db = 20 * math.log10(rms / 32768)
            level = max(db, level * 0.97 + db * 0.03)
            loud = level > UP_DB or time.time() - sim_hit[0] < 0.1
            if loud:
                last_loud = time.time()
            if loud and not state:
                state = True
                bloom(True)
            elif state and level < DOWN_DB and time.time() - last_loud > HOLD:
                state = False
                bloom(False)
            filt += ((120 if state else 60) - filt) * 0.08
            cc(DRONE, 74, filt)
            if len(sys.argv) > 1:
                print("%.1f %s" % (level, state), flush=True)
    finally:
        ff.terminate()
        if not state:
            mutes()
        for n in CHORD:
            o.send_message([0x80 + SAW, n, 0])
        cc(DRONE, 74, 60)


main()
