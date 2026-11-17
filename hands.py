import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import rtmidi

import deluge
from upload import Deluge

USAGE = """usage: hands.py "<step>; <step>; ..."
steps: press B | pad x y | hold T | release T | combo HELD PRESSED | knob NAME turn | kpress NAME
       turn NAME n      (n single steps, no acceleration)
       type TEXT        (pad keyboard in name screens; < is backspace, \\n is enter)
       exit             (BACK until no menu or browser is open; never presses BACK as undo)
       wait secs | st | state | pads | screen [name] | load SONGS/..XML
       note ch pitch vel secs | cc ch num val | noteoff-all"""
SHOTS = os.path.expanduser("~/Desktop/claude-screenshots")
KEY_ROWS = ("1234567890-", "QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM,.")
KEY_PADS = {c: (3 + x, 5 - row) for row, chars in enumerate(KEY_ROWS) for x, c in enumerate(chars)}
KEY_PADS.update({" ": (5, 1), "<": (14, 5), "\n": (14, 3)})


def brief(d):
    st = d.call({"getState": {}})
    leds = d.call({"getLeds": {}})
    if "err" in st:
        return f"err {st['err']}"
    parts = [st.get("ui", "?") + ("/" + st["root"] if st.get("root") != st.get("ui") else "")]
    if st.get("menu"):
        parts.append(f"menu \"{st['menu']}\"")
    parts.append(("PLAY" if st.get("play") else "stop") + f" rec {st.get('rec')}")
    if "clip" in st:
        c = f"clip {st['clip']} {st.get('type', '')} \"{st.get('name', '')}\" armed {st.get('armed')} active {st.get('active')}"
        if "yScroll" in st:
            c += f" y {st['yScroll']}"
        if "xScroll" in st:
            c += f" x {st['xScroll']} z {st['xZoom']}"
        if "affectEntire" in st:
            c += " AE " + ("on" if st["affectEntire"] else "off")
        if "drum" in st:
            c += f" drum {st['drum']} \"{st.get('drumName', '')}\""
        parts.append(c)
    if "songY" in st:
        parts.append(f"songY {st['songY']}")
    if st.get("modes"):
        parts.append(f"modes 0x{st['modes']:x}")
    if st.get("shift") or st.get("shiftStuck") or st.get("held"):
        parts.append(f"shift {st.get('shift')} stuck {st.get('shiftStuck')} held {st.get('held')}")
    parts.append(f"out {max(st.get('dbL', -99), st.get('dbR', -99))} dB")
    parts.append("leds " + (leds.get("on") or "-") + (" blink " + leds["blink"] if leds.get("blink") else ""))
    parts.append(f"rings {leds.get('knob0')} {leds.get('knob1')}")
    return " | ".join(parts)


def midi_out():
    o = rtmidi.MidiOut()
    o.open_port(o.get_ports().index("Deluge Port 1"))
    return o


def call(d, msg):
    r = d.call(msg)
    time.sleep(deluge.TAP_GAP)
    return r.get("err", "ok") + (f" valid: {r['valid']}" if "valid" in r else "")


def step(d, words):
    op, a = words[0], words[1:]
    if op == "press":
        return call(d, deluge.press_msg(a[0]))
    if op == "pad":
        return call(d, deluge.pad_msg(int(a[0]), int(a[1])))
    if op == "hold":
        return call(d, deluge.input_msg(a[0], down=1))
    if op == "release":
        return call(d, deluge.input_msg(a[0], up=1))
    if op == "combo":
        down, tap, up = deluge.combo_msgs(a[0], a[1])
        r = [call(d, down), call(d, tap)]
        time.sleep(0.06)
        return " ".join(r + [call(d, up)])
    if op == "knob":
        return call(d, deluge.knob_msg(a[0], int(a[1])))
    if op == "kpress":
        return call(d, deluge.knob_msg(a[0], 0, True))
    if op == "turn":
        n = int(a[1])
        out = [call(d, deluge.knob_msg(a[0], 1 if n > 0 else -1)) for _ in range(abs(n))]
        return "ok" if set(out) == {"ok"} else " ".join(out)
    if op == "type":
        text = " ".join(a).upper().replace("\\N", "\n")
        out = [call(d, deluge.pad_msg(*KEY_PADS[c])) for c in text]
        return "ok" if set(out) == {"ok"} else " ".join(out)
    if op == "exit":
        for _ in range(8):
            st = d.call({"getState": {}})
            if st.get("ui") == st.get("root"):
                return "ok"
            call(d, deluge.press_msg("BACK"))
            time.sleep(0.25)
        return "still in " + str(st.get("ui"))
    if op == "wait":
        time.sleep(float(a[0]))
        return None
    if op == "st":
        return brief(d)
    if op == "state":
        deluge.state(d)
        return None
    if op == "pads":
        deluge.pads(d)
        return None
    if op == "screen":
        deluge.screen(d, os.path.join(SHOTS, (a[0] if a else "d") + ".png"))
        return None
    if op == "load":
        deluge.load(d, " ".join(a))
        return None
    if op == "note":
        o = midi_out()
        ch, pitch, vel = int(a[0]) - 1, int(a[1]), int(a[2])
        o.send_message([0x90 | ch, pitch, vel])
        time.sleep(float(a[3]))
        o.send_message([0x80 | ch, pitch, 0])
        return "ok"
    if op == "cc":
        midi_out().send_message([0xB0 | int(a[0]) - 1, int(a[1]), int(a[2])])
        return "ok"
    if op == "noteoff-all":
        o = midi_out()
        for c in range(16):
            for n in range(128):
                o.send_message([0x80 | c, n, 0])
            time.sleep(0.01)
        return "ok"
    sys.exit(f"unknown step {op!r}\n{USAGE}")


def main(script):
    d = Deluge()
    for raw in script.split(";"):
        words = raw.split()
        if not words:
            continue
        r = step(d, words)
        if r is not None:
            print(f"[{raw.strip()}] {r}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(USAGE)
    main(sys.argv[1])
