import json, sys

HDR = [0xF0, 0x00, 0x21, 0x7B, 0x01, 0x04]


def frame(seq, cmd):
    return HDR + [seq & 0x7F] + list(json.dumps(cmd, separators=(",", ":")).encode()) + [0xF7]


def parse_reply(msg, key):
    if msg[:5] != [0xF0, 0, 0x21, 0x7B, 1] or msg[5] not in (4, 5) or msg[-1] != 0xF7:
        return None
    try:
        body = json.loads(bytes(msg[7:-1]).split(b"\x00")[0])
    except ValueError:
        return None
    return body.get("^" + key)


def valid_path(path):
    return path.upper().startswith(("SYNTHS/", "KITS/")) and path.upper().endswith(".XML")


def send(path, ch):
    if not valid_path(path):
        sys.exit("path must be SYNTHS/....XML or KITS/....XML")
    import live
    return live.call(live.connect(), {"newClip": {"path": path, "ch": ch}})


def test():
    m = frame(1, {"newClip": {"path": "SYNTHS/Sitar.XML", "ch": 6}})
    assert m[:7] == [0xF0, 0x00, 0x21, 0x7B, 0x01, 0x04, 0x01]
    assert m[-1] == 0xF7
    assert bytes(m[7:-1]) == b'{"newClip":{"path":"SYNTHS/Sitar.XML","ch":6}}'
    assert all(b < 0x80 for b in m[1:-1])
    assert len(m) < 128
    reply = [0xF0, 0, 0x21, 0x7B, 1, 5, 1] + list(b'{"^newClip":{"clip":3}}') + [0xF7]
    assert parse_reply(reply, "newClip") == {"clip": 3}
    assert parse_reply(reply, "ping") is None
    assert parse_reply([0xF0, 0, 0x21, 0x7B, 1, 5, 1, 0x7B, 0xF7], "newClip") is None
    k = frame(2, {"newClip": {"path": "KITS/808.XML", "ch": 10}})
    assert bytes(k[7:-1]) == b'{"newClip":{"path":"KITS/808.XML","ch":10}}'
    assert valid_path("SYNTHS/Sitar.XML") and valid_path("KITS/808.XML") and valid_path("kits/sub/a.xml")
    assert not valid_path("SONGS/A.XML") and not valid_path("KITSX/A.XML") and not valid_path("KITS/A.WAV")
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) == 3:
        print(send(sys.argv[1], int(sys.argv[2])))
    else:
        sys.exit("usage: newtrack.py SYNTHS/Name.XML|KITS/Name.XML <midi channel 1-16> | --test")
