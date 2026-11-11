import random, sys, time
from live import connect, get_song, call
from deluge import load, press_msg, pad_msg, knob_msg

SET = ["01 0Riental Stroll", "02 It Flows", "03 Meditationmay7", "04 Meditationmay6",
       "05 Closer To Myself", "06 Porch", "07 Puddles", "Home With Drums",
       "Idgafaa W Drums", "My Boys New", "Valhala"]
SONG_SECONDS = 120


def send(d, msg):
    r = call(d, msg)
    return r.get("err") if isinstance(r, dict) else None


def toggle(d, clip, n):
    send(d, knob_msg("Y", -64))
    time.sleep(1)
    if clip:
        send(d, knob_msg("Y", clip))
        time.sleep(0.2 + clip * 0.01)
    err = send(d, pad_msg(16, 7))
    time.sleep(0.2)
    return err


def target(frac, n):
    curve = [0.25, 0.5, 0.75, 1.0, 0.4, 1.0, 0.6, 0.25]
    return max(1, round(n * curve[min(int(frac * len(curve)), len(curve) - 1)]))


def perform(d, name):
    print(name, flush=True)
    print("  load:", load(d, f"SONGS/SET/{name}.XML"), flush=True)
    s = get_song(d)
    clips, n = s["clips"], len(s["clips"])
    if not any(c["play"] for c in clips):
        send(d, press_msg("PLAY"))
    bar = 4 * 60 / max(s["bpm"], 40)
    start = time.time()
    while (left := SONG_SECONDS - (time.time() - start)) > 0:
        on = {c["i"] for c in get_song(d)["clips"] if c["play"]}
        off = set(range(n)) - on
        want = target((SONG_SECONDS - left) / SONG_SECONDS, n)
        flips = []
        if len(on) < want and off:
            flips = random.sample(sorted(off), min(len(off), random.choice([1, 2])))
        elif len(on) > want:
            flips = random.sample(sorted(on), min(len(on) - 1, random.choice([1, 2])))
        elif on and off:
            flips = [random.choice(sorted(on)), random.choice(sorted(off))]
        for c in flips:
            err = toggle(d, c, n)
            if err:
                print(f"  clip {c}: {err}", flush=True)
        print(f"  flipped {flips}", flush=True)
        time.sleep(min(bar * random.choice([1, 2]), max(0, left)))


if __name__ == "__main__":
    d = connect()
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    while True:
        for name in SET[first:]:
            perform(d, name)
        if "--loop" not in sys.argv:
            break
        first = 0
