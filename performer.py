import os, random, re, sys, time
from live import connect, get_song, call
from deluge import load, press_msg, pad_msg, knob_msg

SET = ["01 0Riental Stroll", "02 It Flows", "03 Meditationmay7", "04 Meditationmay6",
       "05 Closer To Myself", "06 Porch", "07 Puddles", "Home With Drums",
       "Idgafaa W Drums", "My Boys New", "Valhala"]
SONG_SECONDS = 120
BACKUP = os.path.expanduser("~/dev/deluge/card-backups/2026-11-09/SONGS/SET")


def send(d, msg):
    r = call(d, msg)
    return r.get("err") if isinstance(r, dict) else None


def flip(d, clips):
    clips = sorted(clips)
    if not clips:
        return
    send(d, knob_msg("Y", -64))
    time.sleep(1)
    k = 0
    for c in clips:
        if c > k:
            send(d, knob_msg("Y", c - k))
            time.sleep(0.2 + (c - k) * 0.01)
            k = c
        err = send(d, pad_msg(16, 7 - (k - c)))
        time.sleep(0.15)
        if err:
            print(f"  clip {c}: {err}", flush=True)


def sections(name, n):
    try:
        xml = open(f"{BACKUP}/{name}.XML", errors="ignore").read()
    except OSError:
        return {}
    secs = re.findall(r'<(?:instrumentClip|audioClip)\b[^>]*?\bsection="(\d+)"', xml)
    groups = {}
    for i, sec in enumerate(secs[:n]):
        groups.setdefault(int(sec), set()).add(i)
    return groups


def playing(d):
    return {c["i"] for c in get_song(d)["clips"] if c["play"]}


def perform(d, name, tease=True):
    print(name, flush=True)
    if tease:
        print("  load:", load(d, f"SONGS/SET/{name}.XML"), flush=True)
    s = get_song(d)
    n = len(s["clips"])
    if not any(c["play"] for c in s["clips"]):
        send(d, press_msg("PLAY"))
    bar = 4 * 60 / max(s["bpm"], 40)
    groups = sections(name, n)
    chorus = max(groups.values(), key=len) if groups else set(range(0, n, 2))
    tease_end = time.time() + (SONG_SECONDS * 0.45 if tease else 0)
    while time.time() < tease_end:
        on = playing(d)
        off = set(range(n)) - on
        want = max(1, round(n * random.choice([0.2, 0.3, 0.4, 0.5])))
        if len(on) < want and off:
            f = random.sample(sorted(off), min(len(off), random.choice([1, 2])))
        elif len(on) > want:
            f = random.sample(sorted(on), min(len(on) - 1, random.choice([1, 2])))
        else:
            f = [random.choice(sorted(on)), random.choice(sorted(off))] if on and off else []
        flip(d, f)
        print(f"  tease {f}", flush=True)
        time.sleep(bar * random.choice([1, 2]))
    keep = set(sorted(chorus)[:1])
    flip(d, playing(d) ^ keep)
    print(f"  breakdown {sorted(keep)}", flush=True)
    time.sleep(bar * 2)
    flip(d, playing(d) ^ chorus)
    print(f"  DROP chorus {sorted(chorus)}", flush=True)
    time.sleep(max(bar * 8, SONG_SECONDS * 0.4))
    for _ in range(3):
        on = playing(d)
        if len(on) > 1:
            f = random.sample(sorted(on), max(1, len(on) // 3))
            flip(d, f)
            print(f"  outro {f}", flush=True)
        time.sleep(bar * 2)


if __name__ == "__main__":
    d = connect()
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    land = "--land" in sys.argv
    while True:
        for i, name in enumerate(SET[first:]):
            perform(d, name, tease=not (land and i == 0))
        if "--loop" not in sys.argv:
            break
        first, land = 0, False
