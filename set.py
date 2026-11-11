import math, random, sys, time
import rtmidi
from deluge import Deluge, load_msg, press_msg

SONGS = ["01 0Riental Stroll", "02 It Flows", "03 Meditationmay7", "04 Meditationmay6",
         "05 Closer To Myself", "06 Porch", "07 Puddles", "Home With Drums",
         "Idgafaa W Drums", "My Boys New", "Valhala"]
SECONDS = 115


def cc(o, n, v):
    o.send_message([0xB0, n, max(0, min(127, round(v)))])


def play_song(d, o, name):
    r = d.call(load_msg(f"SONGS/SET/{name}.XML"))
    if "err" in r:
        print(name, r["err"], flush=True)
        return
    cc(o, 74, 30)
    d.call(press_msg("PLAY"))
    print("playing", name, flush=True)
    start = time.time()
    throw = start + random.uniform(25, 50)
    while (t := time.time() - start) < SECONDS:
        if t < 12:
            cc(o, 74, 30 + 97 * t / 12)
        elif t > SECONDS - 12:
            cc(o, 74, 127 - 97 * (t - (SECONDS - 12)) / 12)
        else:
            cc(o, 74, 112 + 15 * math.sin(t / 7))
        if time.time() > throw:
            cc(o, 91, 110)
            time.sleep(1.5)
            cc(o, 91, 40)
            throw = time.time() + random.uniform(25, 50)
        time.sleep(0.05)
    d.call(press_msg("PLAY"))
    cc(o, 74, 127)


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))
    d = Deluge()
    o = rtmidi.MidiOut()
    o.open_port(o.get_ports().index("Deluge Port 1"))
    try:
        for s in SONGS[int(sys.argv[1]) if len(sys.argv) > 1 else 0:]:
            play_song(d, o, s)
    finally:
        o.send_message([0xFC])
        cc(o, 74, 127)
