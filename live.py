import time
import os
import json, sys

PER_MSG = 4


def call(d, cmd, tries=3):
    for _ in range(tries - 1):
        try:
            return d.call(cmd)
        except TimeoutError:
            pass
    return d.call(cmd)


def connect():
    sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/tools")
    from upload import Deluge
    return Deluge()


def paged(fetch, key):
    out, offset = None, 0
    while True:
        r = fetch(offset)
        if "err" in r:
            sys.exit(r["err"])
        if out is None:
            out = r
        else:
            out[key] += r[key]
        n = r.get("count", len(r[key]))
        offset += n
        if offset >= r["total"] or n == 0:
            return out


def merge_rows(rows):
    merged = {}
    for row in rows:
        merged.setdefault(row["y"], []).extend(row["notes"])
    return merged


def row_settings(rows):
    return {row["y"]: {"length": row.get("rowLen", 0), "dir": row.get("dir", "none")}
            for row in rows if "rowLen" in row or "dir" in row}


def parse_note(s):
    vals = [int(x) for x in s.split(":")]
    if not 3 <= len(vals) <= 6:
        sys.exit(f"bad note {s}: want pos:len:vel[:prob[:iter[:fill]]]")
    return vals


def write_msgs(clip, name, y, notes, clear):
    msgs = []
    for i in range(0, max(len(notes), 1), PER_MSG):
        msgs.append({"writeNotes": {"clip": clip, **name, "y": y, "notes": notes[i:i + PER_MSG],
                                    "clear": 1 if clear and i == 0 else 0}})
    return msgs


def get_song(d):
    return paged(lambda o: call(d, {"getSong": {"offset": o}}), "clips")


def clip_name(d, clip):
    for c in get_song(d)["clips"]:
        if c["i"] == clip:
            return {"name": c["name"], "clipName": c.get("clip", "")}
    sys.exit("bad clip")


def song(d):
    s = get_song(d)
    print(f"bpm {s['bpm']}  root {s['root']}  scale {s['scale']} (mode {s['mode']:012b})  bar {s['bar']} ticks")
    print(f"{'#':>3} {'type':6} {'name':24} {'ch':>3} {'len':>6} play")
    for c in s["clips"]:
        print(f"{c['i']:>3} {c['type']:6} {c['name'][:24]:24} {c['ch']:>3} {c['len']:>6} {'yes' if c['play'] else ''}")


def notes(d, clip):
    name = clip_name(d, clip)
    r = paged(lambda o: call(d, {"getNotes": {"clip": clip, **name, "offset": o}}), "rows")
    print(f"clip {clip}  len {r['len']}  {sum(map(len, merge_rows(r['rows']).values()))} notes{'  (kit: y is drum row)' if r['kit'] else ''}")
    settings = row_settings(r["rows"])
    for y, ns in sorted(merge_rows(r["rows"]).items()):
        st = settings.get(y)
        extra = f"  [len {st['length'] or r['len']} {st['dir']}]" if st else ""
        print(f"{y:>4}: " + " ".join(":".join(map(str, n)) for n in ns) + extra)


SNAP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".snapshots")


def get_clip(d, clip, name):
    r = paged(lambda o: call(d, {"getNotes": {"clip": clip, **name, "offset": o}}), "rows")
    return r["len"], merge_rows(r["rows"]), row_settings(r["rows"])


def snapshot(d, clip, name):
    os.makedirs(SNAP_DIR, exist_ok=True)
    path = os.path.join(SNAP_DIR, f"{time.time():.3f}.json")
    _, rows, settings = get_clip(d, clip, name)
    json.dump({"clip": clip, "name": name, "rows": rows, "settings": settings}, open(path, "w"))


def check(r):
    if "err" in r:
        sys.exit(r["err"])
    return r


def restore_msgs(clip, name, clip_len, current, old):
    msgs = []
    for y in sorted(set(current) | set(old), key=int):
        st = old.get(y, {"length": 0, "dir": "none"})
        msgs.append({"rowSettings": {"clip": clip, **name, "y": int(y), "length": st["length"] or clip_len,
                                     "dir": st["dir"]}})
    return msgs


def put_rows(d, clip, name, rows):
    for y, ns in rows.items():
        for m in write_msgs(clip, name, int(y), ns, True):
            r = call(d, m)
            if "err" in r and r["err"] != "nothing to clear":
                sys.exit(r["err"])


def clear_clip(d, clip):
    name = clip_name(d, clip)
    snapshot(d, clip, name)
    put_rows(d, clip, name, {y: [] for y in get_clip(d, clip, name)[1]})
    print(f"cleared clip {clip}")


def delete_msg(clip, name):
    return {"deleteClip": {"clip": clip, **name}}


def delete_clip(d, clip):
    r = d.call(delete_msg(clip, clip_name(d, clip)))
    if "err" in r:
        sys.exit(f"delete refused: {r['err']}")
    print(f"deleted clip {clip}")


def volume_msg(clip, name, vol):
    return {"setVolume": {"clip": clip, **name, "vol": vol}}


def set_volume(d, clip, vol):
    r = call(d, volume_msg(clip, clip_name(d, clip), vol))
    if "err" in r:
        sys.exit(f"volume refused: {r['err']}")
    print(f"clip {clip} volume {vol}")


def undo(d):
    snaps = sorted(os.listdir(SNAP_DIR)) if os.path.isdir(SNAP_DIR) else []
    if not snaps:
        sys.exit("nothing to undo")
    path = os.path.join(SNAP_DIR, snaps[-1])
    snap = json.load(open(path))
    clip, old = snap["clip"], snap["rows"]
    name = clip_name(d, clip)
    if "name" in snap and snap["name"] != name:
        sys.exit(f"clip changed: snapshot is of {snap['name']!r}, clip {clip} is now {name!r}")
    clip_len, current, cur_settings = get_clip(d, clip, name)
    for m in restore_msgs(clip, name, clip_len, {str(y): v for y, v in cur_settings.items()},
                          snap.get("settings", {})):
        check(call(d, m))
    rows = {str(y): [] for y in current}
    rows.update(old)
    put_rows(d, clip, name, rows)
    os.remove(path)
    print(f"restored clip {clip} ({len(snaps) - 1} more undo steps)")


def write(d, clip, y, notes, clear):
    name = clip_name(d, clip)
    snapshot(d, clip, name)
    added = skipped = 0
    for m in write_msgs(clip, name, y, notes, clear):
        r = call(d, m)
        if "err" in r:
            sys.exit(r["err"])
        added += r["added"]
        skipped += r["skipped"]
    print(f"added {added}, skipped {skipped} (overlap)")


def row(d, clip, y, length, direction):
    name = clip_name(d, clip)
    snapshot(d, clip, name)
    args = {"clip": clip, **name, "y": y}
    if length is not None:
        args["length"] = length
    if direction is not None:
        args["dir"] = direction
    check(call(d, {"rowSettings": args}))
    print(f"row {y} of clip {clip} set")


def save_msg(path, overwrite):
    p = path.upper()
    name = path.rsplit("/", 1)[-1]
    if not p.startswith("SONGS/") or not p.endswith(".XML") or ".." in path or "//" in path or "\\" in path \
            or ":" in path or name.startswith(".") or len(name) <= 4 or len(path) > 200:
        sys.exit(f"refusing path {path!r}: must be SONGS/.../NAME.XML")
    args = {"path": path}
    if overwrite:
        args["overwrite"] = 1
    return {"saveSong": args}


def save(d, path, overwrite):
    msg = save_msg(path, overwrite)
    try:
        check(d.call(msg))
    except TimeoutError:
        sys.exit("no reply in 5s; check the card before retrying")
    print(f"saved {path}")


def test():
    sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/tools")
    from upload import HDR
    sitar = {"name": "Sitar", "clipName": ""}
    m = write_msgs(2, sitar, 60, [[0, 48, 100], [96, 48, 90], [192, 24, 80], [288, 24, 70], [384, 96, 127]], True)
    assert len(m) == 2
    assert m[0]["writeNotes"]["clear"] == 1 and m[1]["writeNotes"]["clear"] == 0
    assert m[1]["writeNotes"]["notes"] == [[384, 96, 127]]
    body = json.dumps(m[0], separators=(",", ":")).encode()
    assert body == b'{"writeNotes":{"clip":2,"name":"Sitar","clipName":"","y":60,"notes":[[0,48,100],[96,48,90],[192,24,80],[288,24,70]],"clear":1}}'
    frame = HDR + [9] + list(body) + [0xF7]
    assert len(frame) < 1024 and all(b < 0x80 for b in frame[1:-1])
    blank = {"name": "", "clipName": ""}
    assert write_msgs(0, blank, 36, [], True) == \
        [{"writeNotes": {"clip": 0, "name": "", "clipName": "", "y": 36, "notes": [], "clear": 1}}]
    assert parse_note("96:48:100") == [96, 48, 100]
    raw = b'{"^getSong": {\n"bpm": 120,\n"root": 0,\n"mode": 2741,\n"scale": "MAJOR",\n"bar": 384,\n"total": 3,\n"offset": 0,\n"clips": [{ "i": 0, "type": "synth", "name": "Sitar", "ch": 6, "len": 384, "play": 1},{ "i": 1, "type": "kit", "name": "000 TR-808", "clip": "Verse", "ch": 0, "len": 768, "play": 0}]}}'
    pages = [json.loads(raw)["^getSong"],
             {"bpm": 120, "total": 3, "offset": 2, "clips": [{"i": 2, "type": "audio", "name": "", "ch": 0, "len": 96, "play": 0}]}]
    seen = []
    s = paged(lambda o: (seen.append(o), pages[0] if o == 0 else pages[1])[1], "clips")
    assert seen == [0, 2] and [c["i"] for c in s["clips"]] == [0, 1, 2]
    n = [{"total": 3, "count": 2, "rows": [{"y": 60, "notes": [[0, 48, 100], [96, 48, 90]]}]},
         {"total": 3, "count": 1, "rows": [{"y": 60, "notes": [[192, 24, 80]]}, {"y": 64, "notes": []}]}]
    r = paged(lambda o: n[0] if o == 0 else n[1], "rows")
    assert merge_rows(r["rows"]) == {60: [[0, 48, 100], [96, 48, 90], [192, 24, 80]], 64: []}
    assert parse_note("0:96:100:10:1025:2") == [0, 96, 100, 10, 1025, 2]
    assert parse_note("0:96:100:138") == [0, 96, 100, 138]
    rows = [{"y": 36, "rowLen": 1536, "dir": "pingpong", "notes": [[0, 24, 100, 10, 0, 0]]}, {"y": 37, "notes": []},
            {"y": 38, "dir": "reverse", "notes": []}]
    st = row_settings(rows)
    assert st == {36: {"length": 1536, "dir": "pingpong"}, 38: {"length": 0, "dir": "reverse"}}
    snap = json.loads(json.dumps({"settings": st}))["settings"]
    kit = {"name": "Kit", "clipName": "A"}
    m = restore_msgs(1, kit, 384, {"37": {"length": 768, "dir": "forward"}}, snap)
    assert m == [{"rowSettings": {"clip": 1, "name": "Kit", "clipName": "A", "y": 36, "length": 1536, "dir": "pingpong"}},
                 {"rowSettings": {"clip": 1, "name": "Kit", "clipName": "A", "y": 37, "length": 384, "dir": "none"}},
                 {"rowSettings": {"clip": 1, "name": "Kit", "clipName": "A", "y": 38, "length": 384, "dir": "reverse"}}]
    assert save_msg("SONGS/CLAUDE/2026.11.10 Sitar Jam.XML", False) == \
        {"saveSong": {"path": "SONGS/CLAUDE/2026.11.10 Sitar Jam.XML"}}
    assert save_msg("SONGS/A.XML", True) == {"saveSong": {"path": "SONGS/A.XML", "overwrite": 1}}
    for bad in ["SETTINGS/X.XML", "SONGS/../SETTINGS/X.XML", "SONGS/a.bin", "deluge.bin", "SONGS/.XML", "/SONGS/A.XML"]:
        try:
            save_msg(bad, False)
            raise AssertionError(bad)
        except SystemExit:
            pass
    class Fake:
        def call(self, cmd):
            return pages[0] if cmd["getSong"]["offset"] == 0 else pages[1]
    assert clip_name(Fake(), 1) == {"name": "000 TR-808", "clipName": "Verse"}
    assert clip_name(Fake(), 2) == {"name": "", "clipName": ""}
    class Dev:
        def __init__(self):
            self.sent = []
        def call(self, cmd):
            self.sent.append(cmd)
            return {"err": "nothing to clear"} if cmd["writeNotes"]["y"] == 64 else {"added": 0, "skipped": 0}
    assert delete_msg(1, {"name": "000 TR-808", "clipName": "Verse"}) == \
        {"deleteClip": {"clip": 1, "name": "000 TR-808", "clipName": "Verse"}}
    class Del(Fake):
        def __init__(self, reply):
            self.reply, self.deletes = reply, 0
        def call(self, cmd):
            if "deleteClip" in cmd:
                self.deletes += 1
                return self.reply
            return Fake.call(self, cmd)
    ok = Del({"clip": 1})
    delete_clip(ok, 1)
    assert ok.deletes == 1
    bad = Del({"err": "recording"})
    try:
        delete_clip(bad, 1)
        raise AssertionError("refusal not reported")
    except SystemExit:
        assert bad.deletes == 1
    assert volume_msg(1, {"name": "000 TR-808", "clipName": "Verse"}, 25) == \
        {"setVolume": {"clip": 1, "name": "000 TR-808", "clipName": "Verse", "vol": 25}}
    dev = Dev()
    put_rows(dev, 1, kit, {"60": [], "64": []})
    assert [m["writeNotes"]["y"] for m in dev.sent] == [60, 64]
    assert all(m["writeNotes"]["clipName"] == "A" for m in dev.sent)
    print("ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]:
        test()
    elif a[:1] == ["song"]:
        song(connect())
    elif a[:1] == ["notes"] and len(a) == 2:
        notes(connect(), int(a[1]))
    elif a[:1] == ["clear"] and len(a) == 2:
        clear_clip(connect(), int(a[1]))
    elif a[:1] == ["delete"] and len(a) == 2:
        delete_clip(connect(), int(a[1]))
    elif a[:1] == ["volume"] and len(a) == 3:
        set_volume(connect(), int(a[1]), int(a[2]))
    elif a == ["undo"]:
        undo(connect())
    elif a[:1] == ["row"] and len(a) >= 3:
        opts = dict(zip(a[3::2], a[4::2]))
        if set(opts) - {"--length", "--dir"} or len(a[3:]) % 2:
            sys.exit("usage: live.py row <clip> <y> [--length N] [--dir forward|reverse|pingpong|none]")
        length = opts.get("--length")
        row(connect(), int(a[1]), int(a[2]), int(length) if length else None, opts.get("--dir"))
    elif a[:1] == ["save"] and len(a) in (2, 3) and a[2:] in ([], ["--overwrite"]):
        save(connect(), a[1], len(a) == 3)
    elif a[:1] == ["write"] and len(a) >= 4:
        clear = "--clear" in a
        a = [x for x in a if x != "--clear"]
        write(connect(), int(a[1]), int(a[2]), [parse_note(x) for x in a[3:]], clear)
    else:
        sys.exit("usage: live.py song | clear <clip> | delete <clip> | volume <clip> <0-50> | undo | notes <clip> | write <clip> <pitch|drum row> pos:len:vel[:prob[:iter[:fill]]] ... [--clear] | row <clip> <y> [--length N] [--dir D] | save <SONGS/...XML> [--overwrite] | --test")
