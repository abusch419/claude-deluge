import json, sys, time

PORT = "Deluge Port 1"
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


def send(path, ch, timeout=5.0):
    import rtmidi
    o, i = rtmidi.MidiOut(), rtmidi.MidiIn()
    i.ignore_types(sysex=False)
    o.open_port(o.get_ports().index(PORT))
    i.open_port(i.get_ports().index(PORT))
    msg = frame(1, {"newClip": {"path": path, "ch": ch}})
    for _ in range(2):
        o.send_message(msg)
        end = time.time() + timeout
        while time.time() < end:
            m = i.get_message()
            if m:
                r = parse_reply(m[0], "newClip")
                if r is not None:
                    return r
            time.sleep(0.002)
    raise TimeoutError("no reply to newClip")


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
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) == 3:
        print(send(sys.argv[1], int(sys.argv[2])))
    else:
        sys.exit("usage: newtrack.py SYNTHS/Name.XML <midi channel 1-16> | --test")
