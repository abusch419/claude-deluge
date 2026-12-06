"""Turn a knob on the Deluge's selected track by its real param name, via MIDI Follow (ch 1).
usage: python3 follow.py <param> <0-127> [...more param value pairs]   |  python3 follow.py --list"""
import re, sys
MAP = dict((n, int(c)) for n, c in re.findall(r"<(\w+)>(\d+)</\1>", open(__file__.rsplit("/", 1)[0] + "/docs/deluge-brain/MIDIFollow-on-card.XML").read()) if n not in ("channel", "note"))

def msgs(pairs):
    out = []
    for name, v in pairs:
        if name not in MAP: sys.exit(f"no MIDI Follow knob '{name}'. Known: {', '.join(sorted(MAP))}")
        out.append([0xB0, MAP[name], max(0, min(127, int(v)))])
    return out

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--list"]: print("\n".join(f"{k} cc{v}" for k, v in sorted(MAP.items(), key=lambda x: x[1]))); sys.exit()
    if a == ["--test"]:
        assert msgs([("lpfFrequency", 200)]) == [[0xB0, 74, 127]] and MAP["bitcrushAmount"] == 62; print("ok"); sys.exit()
    import rtmidi
    o = rtmidi.MidiOut(); o.open_port(o.get_ports().index("Deluge Port 1"))
    for m in msgs(zip(a[::2], a[1::2])): o.send_message(m); print("sent", m)
