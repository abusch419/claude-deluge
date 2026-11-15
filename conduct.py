import json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
COMPOSER = os.path.join(HERE, "composer")


def bars(note):
    m = re.search(r"(\d+)\s*bars?", note or "", re.I)
    return int(m[1]) if m else 16


def chain(song, playable):
    nodes = [n for n in song["nodes"] if n["mode"] in playable]
    ids = {n["id"] for n in nodes}
    links = [l for l in song["links"] if l["from"] in ids and l["to"] in ids]
    if not nodes:
        return []
    starts = [n for n in nodes if not any(l["to"] == n["id"] for l in links)] or nodes
    node = min(starts, key=lambda n: n["x"])
    by_id = {n["id"]: n for n in nodes}
    steps, seen = [], set()
    while node and node["id"] not in seen:
        seen.add(node["id"])
        outs = [l for l in links if l["from"] == node["id"]]
        steps.append((node, outs[0] if outs else None, outs[1:]))
        node = by_id[outs[0]["to"]] if outs else None
    if node:
        print(f"cable loops back to {node['id']}; stopping there")
    return steps


def song_path(m):
    return m["song"] if m["song"].upper().endswith(".XML") else m["song"] + ".XML"


def qu16_ok():
    import rtmidi
    return "QU-16 MIDI In" in rtmidi.MidiOut().get_ports()


def transition(kind):
    if kind in ("echo-wash", "drop-to-drone") and qu16_ok():
        import snare_throw
        snare_throw.throw(chans=snare_throw.DELUGE) if kind == "echo-wash" else snare_throw.drop()
    elif kind != "hard cut on bar 1":
        print(f"  {kind}: QU-16 MIDI port missing, fell back to a hard cut", flush=True)


def react(mode):
    subprocess.run(["pkill", "-f", "raga_react.py"])
    subprocess.run(["pkill", "-f", "drone.py"])
    if mode.get("react") == "drone":
        subprocess.Popen([sys.executable, "drone.py"], cwd=HERE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif mode.get("react"):
        subprocess.Popen([sys.executable, "raga_react.py", mode["react"]], cwd=HERE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def load(path):
    for _ in range(4):
        if subprocess.run([sys.executable, "deluge.py", "load", path], cwd=HERE).returncode == 0:
            return
        time.sleep(2)
    raise SystemExit(f"could not load {path}")


def main(dry, already_playing):
    modes = {m["id"]: m for m in json.load(open(os.path.join(COMPOSER, "modes.json")))}
    song = json.load(open(os.path.join(COMPOSER, "songs", "current.json")))
    steps = chain(song, {i for i, m in modes.items() if m.get("song") and m.get("soundcloud")})
    if not steps:
        sys.exit("nothing to play")
    if "--skip-first" in sys.argv:
        steps = steps[1:]
    playing = already_playing
    for i, (node, out, alts) in enumerate(steps):
        m = modes[node["mode"]]
        b = bars(node["note"])
        secs = b * 4 * 60 / m["bpm"]
        print(f"{i + 1}. {m['name']}: {b} bars at {m['bpm']} bpm = {secs:.0f}s, react {m.get('react') or 'none'}"
              f" -> {out['transition'] if out else 'end'}", flush=True)
        for a in alts:
            print(f"   alternative cable: {a['transition']} -> {modes[next(n['mode'] for n in song['nodes'] if n['id'] == a['to'])]['name']}")
        if dry:
            continue
        subprocess.run(["pkill", "-f", "raga_react.py"])
        subprocess.run(["pkill", "-f", "drone.py"])
        load(song_path(m))
        time.sleep(3)
        if peak_db() < -60:
            subprocess.run([sys.executable, "deluge.py", "press", "PLAY"], cwd=HERE, check=True)
        react(m)
        print(f"   playing, peak {peak_db():.0f} dB", flush=True)
        time.sleep(secs)
        if out:
            transition(out["transition"])
    if not dry:
        print("arrangement done; last mode keeps looping", flush=True)


def peak_db():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "avfoundation", "-i", ":5", "-t", "2", "-af",
                        "pan=stereo|c0=c6|c1=c7,astats=metadata=0", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    vals = [float(l.split(":")[-1]) for l in r.splitlines() if "Peak level dB" in l]
    return max(vals) if vals else -99


def test():
    assert bars("16 bars") == 16 and bars("reprise, 8 bars") == 8 and bars("") == 16 and bars(None) == 16
    assert bars("1 bar in") == 1
    n = lambda i, x, mode="a": {"id": i, "mode": mode, "x": x, "y": 0, "note": ""}
    l = lambda a, b, t="echo-wash": {"from": a, "to": b, "transition": t, "note": ""}
    s = {"nodes": [n("a", 50), n("b", 300), n("c", 10), n("d", 400), n("z", 0, "hidden")],
         "links": [l("a", "b"), l("b", "d"), l("b", "c")]}
    assert [x[0]["id"] for x in chain(s, {"a"})] == ["a", "b", "d"]
    assert [x["to"] for x in chain(s, {"a"})[1][2]] == ["c"]
    s["links"] = [l("a", "b"), l("b", "a")]
    assert [x[0]["id"] for x in chain(s, {"a"})] == ["c"]
    s["nodes"] = s["nodes"][:2]
    assert [x[0]["id"] for x in chain(s, {"a"})] == ["a", "b"]
    assert chain({"nodes": [], "links": []}, {"a"}) == []
    print("ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]:
        test()
    elif set(a) <= {"--dry-run", "--already-playing", "--skip-first"}:
        main("--dry-run" in a, "--already-playing" in a)
    else:
        sys.exit("usage: conduct.py [--dry-run] [--already-playing] | --test")
