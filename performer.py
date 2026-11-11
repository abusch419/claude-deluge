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


def clip_info(name, n):
    try:
        xml = open(f"{BACKUP}/{name}.XML", errors="ignore").read()
    except OSError:
        return []
    out = []
    for m in re.finditer(r"<(?:instrumentClip|audioClip)\b(.*?)>", xml, re.S):
        sec = re.search(r'\bsection="(\d+)"', m.group(1))
        path = re.search(r'\bfilePath="([^"]*)"', m.group(1))
        out.append((int(sec.group(1)) if sec else 0, (path.group(1) if path else "").lower()))
    return out[:n]


def song_sections(info):
    order, groups = [], {}
    for i in reversed(range(len(info))):
        sec = info[i][0]
        if sec not in groups:
            order.append(sec)
        groups.setdefault(sec, set()).add(i)
    return [groups[k] for k in order]


def playing(d):
    return {c["i"] for c in get_song(d)["clips"] if c["play"]}


def go(d, want, label):
    flip(d, playing(d) ^ want)
    print(f"  {label} {sorted(want)}", flush=True)


def perform(d, name, tease=True):
    print(name, flush=True)
    if tease:
        print("  load:", load(d, f"SONGS/SET/{name}.XML"), flush=True)
    s = get_song(d)
    n = len(s["clips"])
    if not any(c["play"] for c in s["clips"]):
        send(d, press_msg("PLAY"))
    bar = 4 * 60 / max(s["bpm"], 40)
    info = clip_info(name, n)
    vocal = {i for i, (_, p) in enumerate(info) if re.search(r"vox|vocal|voc\b|voice", p)}
    secs = [x for x in song_sections(info) if len(x) > 1] or [set(range(n))]
    *build, land = secs if len(secs) > 1 else [set(), secs[0]]
    per = (SONG_SECONDS * 0.6) / max(1, len(build)) if tease else 0
    for part in (build if tease else []):
        go(d, part, "section")
        end = time.time() + max(per, bar * 4)
        while time.time() < end:
            time.sleep(bar * random.choice([1, 2]))
            loose = sorted(part - vocal)
            if len(loose) > 1:
                c = random.choice(loose)
                flip(d, [c])
                print(f"  vary {c}", flush=True)
    keep = (land & vocal) or set(sorted(land)[:1])
    go(d, keep, "breakdown")
    time.sleep(bar * 2)
    go(d, land, "DROP")
    time.sleep(max(bar * 8, SONG_SECONDS * 0.35))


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
