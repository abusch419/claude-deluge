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


def parse_note(s):
    pos, length, vel = (int(x) for x in s.split(":"))
    return [pos, length, vel]


def write_msgs(clip, y, notes, clear):
    msgs = []
    for i in range(0, max(len(notes), 1), PER_MSG):
        msgs.append({"writeNotes": {"clip": clip, "y": y, "notes": notes[i:i + PER_MSG],
                                    "clear": 1 if clear and i == 0 else 0}})
    return msgs


def song(d):
    s = paged(lambda o: call(d, {"getSong": {"offset": o}}), "clips")
    print(f"bpm {s['bpm']}  root {s['root']}  scale {s['scale']} (mode {s['mode']:012b})  bar {s['bar']} ticks")
    print(f"{'#':>3} {'type':6} {'name':24} {'ch':>3} {'len':>6} play")
    for c in s["clips"]:
        print(f"{c['i']:>3} {c['type']:6} {c['name'][:24]:24} {c['ch']:>3} {c['len']:>6} {'yes' if c['play'] else ''}")


def notes(d, clip):
    r = paged(lambda o: call(d, {"getNotes": {"clip": clip, "offset": o}}), "rows")
    print(f"clip {clip}  len {r['len']}  {r['total']} notes{'  (kit: y is drum row)' if r['kit'] else ''}")
    for y, ns in sorted(merge_rows(r["rows"]).items()):
        print(f"{y:>4}: " + " ".join(f"{p}:{l}:{v}" for p, l, v in ns))


SNAP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".snapshots")


def get_rows(d, clip):
    r = paged(lambda o: call(d, {"getNotes": {"clip": clip, "offset": o}}), "rows")
    return merge_rows(r["rows"])


def snapshot(d, clip):
    os.makedirs(SNAP_DIR, exist_ok=True)
    path = os.path.join(SNAP_DIR, f"{time.time():.3f}.json")
    json.dump({"clip": clip, "rows": get_rows(d, clip)}, open(path, "w"))


def put_rows(d, clip, rows):
    for y, ns in rows.items():
        for m in write_msgs(clip, int(y), ns, True):
            r = call(d, m)
            if "err" in r:
                sys.exit(r["err"])


def clear_clip(d, clip):
    snapshot(d, clip)
    put_rows(d, clip, {y: [] for y in get_rows(d, clip)})
    print(f"cleared clip {clip}")


def undo(d):
    snaps = sorted(os.listdir(SNAP_DIR)) if os.path.isdir(SNAP_DIR) else []
    if not snaps:
        sys.exit("nothing to undo")
    path = os.path.join(SNAP_DIR, snaps[-1])
    snap = json.load(open(path))
    clip, old = snap["clip"], snap["rows"]
    rows = {str(y): [] for y in get_rows(d, clip)}
    rows.update(old)
    put_rows(d, clip, rows)
    os.remove(path)
    print(f"restored clip {clip} ({len(snaps) - 1} more undo steps)")


def write(d, clip, y, notes, clear):
    snapshot(d, clip)
    added = skipped = 0
    for m in write_msgs(clip, y, notes, clear):
        r = call(d, m)
        if "err" in r:
            sys.exit(r["err"])
        added += r["added"]
        skipped += r["skipped"]
    print(f"added {added}, skipped {skipped} (overlap)")


def test():
    sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/tools")
    from upload import HDR
    m = write_msgs(2, 60, [[0, 48, 100], [96, 48, 90], [192, 24, 80], [288, 24, 70], [384, 96, 127]], True)
    assert len(m) == 2
    assert m[0]["writeNotes"]["clear"] == 1 and m[1]["writeNotes"]["clear"] == 0
    assert m[1]["writeNotes"]["notes"] == [[384, 96, 127]]
    body = json.dumps(m[0], separators=(",", ":")).encode()
    assert body == b'{"writeNotes":{"clip":2,"y":60,"notes":[[0,48,100],[96,48,90],[192,24,80],[288,24,70]],"clear":1}}'
    frame = HDR + [9] + list(body) + [0xF7]
    assert len(frame) < 1024 and all(b < 0x80 for b in frame[1:-1])
    assert write_msgs(0, 36, [], True) == [{"writeNotes": {"clip": 0, "y": 36, "notes": [], "clear": 1}}]
    assert parse_note("96:48:100") == [96, 48, 100]
    raw = b'{"^getSong": {\n"bpm": 120,\n"root": 0,\n"mode": 2741,\n"scale": "MAJOR",\n"bar": 384,\n"total": 3,\n"offset": 0,\n"clips": [{ "i": 0, "type": "synth", "name": "Sitar", "ch": 6, "len": 384, "play": 1},{ "i": 1, "type": "kit", "name": "000 TR-808", "ch": 0, "len": 768, "play": 0}]}}'
    pages = [json.loads(raw)["^getSong"],
             {"bpm": 120, "total": 3, "offset": 2, "clips": [{"i": 2, "type": "audio", "name": "", "ch": 0, "len": 96, "play": 0}]}]
    seen = []
    s = paged(lambda o: (seen.append(o), pages[0] if o == 0 else pages[1])[1], "clips")
    assert seen == [0, 2] and [c["i"] for c in s["clips"]] == [0, 1, 2]
    n = [{"total": 3, "count": 2, "rows": [{"y": 60, "notes": [[0, 48, 100], [96, 48, 90]]}]},
         {"total": 3, "count": 1, "rows": [{"y": 60, "notes": [[192, 24, 80]]}, {"y": 64, "notes": []}]}]
    r = paged(lambda o: n[0] if o == 0 else n[1], "rows")
    assert merge_rows(r["rows"]) == {60: [[0, 48, 100], [96, 48, 90], [192, 24, 80]], 64: []}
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
    elif a == ["undo"]:
        undo(connect())
    elif a[:1] == ["write"] and len(a) >= 4:
        clear = "--clear" in a
        a = [x for x in a if x != "--clear"]
        write(connect(), int(a[1]), int(a[2]), [parse_note(x) for x in a[3:]], clear)
    else:
        sys.exit("usage: live.py song | clear <clip> | undo | notes <clip> | write <clip> <pitch|drum row> pos:len:vel ... [--clear] | --test")
