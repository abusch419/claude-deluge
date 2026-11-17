import colorsys
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
from upload import HDR, Deluge

SCREEN_PNG = os.path.expanduser("~/Desktop/claude-screenshots/deluge-screen.png")
PADS_W, PADS_H = 18, 8
HUES = ((15, "R"), (45, "O"), (75, "Y"), (165, "G"), (195, "C"), (255, "B"), (285, "P"), (345, "M"), (361, "R"))
SCREEN_REQ = [0xF0, 0x00, 0x21, 0x7B, 0x01, 0x02, 0x00, 0x00, 0xF7]
SCREEN_HDR = [0xF0, 0x00, 0x21, 0x7B, 0x01, 0x02, 0x40, 0x00, 0x00]
W, H = 128, 48


KNOBS = ("SELECT", "TEMPO", "X", "Y", "MOD_ENCODER_0", "MOD_ENCODER_1")
KNOB_BUTTONS = {"X": "X_ENC", "Y": "Y_ENC", "TEMPO": "TEMPO_ENC"}


def press_msg(button):
    return {"press": {"button": button.upper()}}


def input_msg(target, **flags):
    if "," in target:
        x, y = (int(v) for v in target.split(","))
        msg = pad_msg(x, y)
    else:
        b = target.upper()
        msg = press_msg(KNOB_BUTTONS.get(b, b))
    next(iter(msg.values())).update(flags)
    return msg


def combo_msgs(held, pressed):
    return input_msg(held, down=1), input_msg(pressed), input_msg(held, up=1)


def combo(d, held, pressed):
    down, tap, up = combo_msgs(held, pressed)
    run(d, down)
    try:
        r = d.call(tap)
    finally:
        time.sleep(0.06)
        run(d, up)
    if "err" in r:
        sys.exit(r["err"])


def pad_msg(x, y):
    if not (0 <= x <= 17 and 0 <= y <= 7):
        sys.exit("pad x must be 0-17, y 0-7")
    return {"pad": {"x": x, "y": y}}


def knob_msg(name, turn=0, press=False):
    if press and turn:
        sys.exit("knob takes a press or a turn, not both")
    if name.upper() not in KNOBS:
        sys.exit("knob must be one of " + ", ".join(KNOBS))
    args = {"name": name.upper(), "turn": turn}
    if press:
        args["press"] = 1
    return {"knob": args}


def load_msg(path):
    p = path.upper()
    if not p.startswith("SONGS/") or not p.endswith(".XML") or ".." in path or "//" in path or "\\" in path \
            or ":" in path or '"' in path or len(path) > 200 or len(path) <= 10:
        sys.exit(f"refusing path {path!r}: must be SONGS/.../NAME.XML")
    return {"loadSong": {"path": path}}


def unpack(data):
    out = []
    for i in range(0, len(data), 8):
        hi, chunk = data[i], data[i + 1:i + 8]
        out += [b | (0x80 if hi & (1 << j) else 0) for j, b in enumerate(chunk)]
    return out


def screen_pixels(msg):
    if msg[:len(SCREEN_HDR)] != SCREEN_HDR:
        return None
    img = unpack(msg[len(SCREEN_HDR):-1])[:W * H // 8]
    if len(img) != W * H // 8:
        return None
    return [[(img[(y >> 3) * W + x] >> (y & 7)) & 1 for x in range(W)] for y in range(H)]


def save_png(pixels, path, scale=4):
    from PIL import Image
    im = Image.new("L", (W, H))
    im.putdata([255 if p else 0 for row in pixels for p in row])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.resize((W * scale, H * scale), Image.NEAREST).save(path)


def screen(d, path=SCREEN_PNG):
    while d.i.get_message():
        pass
    d.o.send_message(SCREEN_REQ)
    end = time.time() + 3
    while time.time() < end:
        m = d.i.get_message()
        px = m and screen_pixels(m[0])
        if px:
            save_png(px, path)
            print(path)
            return
        time.sleep(0.002)
    sys.exit("no screen reply in 3s")


TAP_GAP = 0.06


def run(d, msg):
    r = d.call(msg)
    time.sleep(TAP_GAP)
    if "err" in r:
        sys.exit(f"{r['err']}" + (f"\nvalid: {r['valid']}" if "valid" in r else ""))
    print("ok")


def load_result(body, path):
    r = body.get("^loadSong") if isinstance(body, dict) else None
    if r and ("done" in r or "err" in r) and r.get("path", "").upper() == path.upper():
        return r
    return None


def load(d, path, timeout=120):
    run(d, load_msg(path))
    end = time.time() + timeout
    while time.time() < end:
        m = d.i.get_message()
        if m and m[0][:7] == [0xF0, 0, 0x21, 0x7B, 1, 4, 0]:
            try:
                r = load_result(json.loads(bytes(m[0][7:-1]).split(b"\x00")[0]), path)
            except ValueError:
                r = None
            if r:
                if "err" in r:
                    sys.exit(f"load failed: {r['err']}")
                print("loaded")
                return
        time.sleep(0.002)
    sys.exit(f"no load result in {timeout}s; check getSong")


def call_raw(d, cmd):
    while d.i.get_message():
        pass
    seq = d.seq
    d.o.send_message(HDR + [seq] + list(json.dumps(cmd, separators=(",", ":")).encode()) + [0xF7])
    if hasattr(d, "lo"):
        d.seq = d.lo if d.seq >= d.hi else d.seq + 1
    key = "^" + next(iter(cmd))
    end = time.time() + 5
    while time.time() < end:
        m = d.i.get_message()
        if m and m[0][:5] == [0xF0, 0, 0x21, 0x7B, 1] and m[0][5] in (4, 5):
            raw = bytes(m[0][7:-1])
            head, _, tail = raw.partition(b"\x00")
            try:
                body = json.loads(head)
            except ValueError:
                continue
            if "^queueFull" in body:
                sys.exit("queue full")
            if key in body:
                return body[key], list(tail)
        time.sleep(0.002)
    raise TimeoutError(cmd)


def state_lines(st, leds):
    if "err" in st:
        return [f"err: {st['err']}"]
    view = f"view {st.get('ui')} (root {st.get('root')})"
    if st.get("menu"):
        view += f" menu \"{st['menu']}\""
    if st.get("item"):
        view += f" item \"{st['item']}\""
    lines = [view, f"ui modes 0x{st.get('modes', 0):x}"]
    play = "stopped"
    if st.get("play"):
        play = f"playing {st['posOf']} pos {st['pos']}" if "pos" in st else "playing"
        play += f" (tick {st['tick']})" if "tick" in st else ""
    bpm = f", {st['bpm10'] / 10:g} bpm" if "bpm10" in st else ""
    flags = "".join(f", {name}" for k, name in (("resample", "resampling"), ("countIn", "count-in")) if st.get(k))
    lines.append(f"{play}, record {st.get('rec')}{flags}{bpm}")
    if "song" in st:
        lines.append(f"song: {st['song']}")
    if "clip" in st:
        clip = f"clip {st['clip']}"
        if "type" in st:
            clip += f" {st['type']} \"{st.get('name', '')}\""
        if "xScroll" in st:
            clip += f", x {st['xScroll']} zoom {st['xZoom']}"
        if "armed" in st:
            clip += f", armed {st['armed']} active {st['active']}"
        if "yScroll" in st:
            clip += f", y {st['yScroll']}"
        if "affectEntire" in st:
            clip += f", affect entire {'on' if st['affectEntire'] else 'off'}"
        lines.append(clip)
    if "drum" in st:
        lines.append(f"drum row {st['drum']} \"{st.get('drumName', '')}\"")
    if "songY" in st:
        song = f"song view {st['layout']} y {st['songY']}"
        if "arrX" in st:
            song += f"; arranger x {st['arrX']} zoom {st['arrZoom']} y {st['arrY']}"
        lines.append(song)
    shift = "stuck" if st.get("shiftStuck") else ("held" if st.get("shift") else "off")
    lines.append(f"shift {shift}, remote inputs held {st.get('held', 0)}")
    lines.append(f"output {st.get('dbL')} / {st.get('dbR')} dBFS" + (" (silent)" if max(st.get("dbL", -99), st.get(
        "dbR", -99)) < -31 else ""))
    lines.append(f"firmware {st.get('fw')}")
    if leds:
        lines.append("leds on: " + (leds.get("on") or "-"))
        lines.append("leds blinking: " + (leds.get("blink") or "-"))
        lines.append(f"knob rings {leds.get('knob0')} {leds.get('knob1')}")
    return lines


def state(d):
    st = d.call({"getState": {}})
    leds = d.call({"getLeds": {}}) if "err" not in st else None
    print("\n".join(state_lines(st, leds)))


def pad_code(r, g, b):
    v = max(r, g, b)
    if v < 16:
        return "."
    h, s, _ = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    letter = "W" if s < 0.25 else next(c for limit, c in HUES if h * 360 < limit)
    return letter + str(max(1, min(9, round(v * 9 / 255))))


def pad_colours(reply, tail):
    if "err" in reply:
        sys.exit(reply["err"])
    data = unpack(tail)[:PADS_W * PADS_H * 3]
    if len(data) != PADS_W * PADS_H * 3:
        sys.exit(f"short pad reply: {len(data)} bytes")
    return [[tuple(data[(y * PADS_W + x) * 3:(y * PADS_W + x) * 3 + 3]) for x in range(PADS_W)] for y in range(PADS_H)]


def pressed_rows(reply):
    return [int(v) for v in reply.get("pressed", "").split(",") if v]


def pad_lines(colours, pressed=()):
    lines = []
    for y in reversed(range(PADS_H)):
        mask = pressed[y] if y < len(pressed) else 0
        cells = [pad_code(*colours[y][x]).ljust(2) + ("*" if mask >> x & 1 else " ") for x in range(PADS_W)]
        lines.append(f"{y} " + "".join(cells[:16]) + "| " + "".join(cells[16:]).rstrip())
    return lines


def save_pads_png(colours, path, scale=24):
    from PIL import Image
    im = Image.new("RGB", (PADS_W, PADS_H))
    im.putdata([colours[PADS_H - 1 - y][x] for y in range(PADS_H) for x in range(PADS_W)])
    if os.path.dirname(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
    im.resize((PADS_W * scale, PADS_H * scale), Image.NEAREST).save(path)


def pads(d, path=None):
    reply, tail = call_raw(d, {"getPads": {}})
    colours = pad_colours(reply, tail)
    print("\n".join(pad_lines(colours, pressed_rows(reply))))
    if path:
        save_pads_png(colours, path)
        print(path)


def test():
    assert press_msg("play") == {"press": {"button": "PLAY"}}
    assert press_msg("back") == {"press": {"button": "BACK"}}
    assert pad_msg(16, 7) == {"pad": {"x": 16, "y": 7}}
    assert knob_msg("select", -3) == {"knob": {"name": "SELECT", "turn": -3}}
    assert knob_msg("tempo", 0, True) == {"knob": {"name": "TEMPO", "turn": 0, "press": 1}}
    p = "SONGS/CLAUDE/DRONE A.XML"
    assert load_result({"^loadSong": {"ok": 1}}, p) is None
    assert load_result({"^loadSong": {"done": 1, "path": p}}, p) == {"done": 1, "path": p}
    assert load_result({"^loadSong": {"done": 1, "path": "SONGS/OTHER.XML"}}, p) is None
    assert load_result({"^loadSong": {"done": 1}}, p) is None
    assert load_result({"^loadSong": {"err": "load failed", "path": p.lower()}}, p) == {"err": "load failed",
                                                                                      "path": p.lower()}
    assert load_msg("SONGS/CLAUDE/DRONE A.XML") == {"loadSong": {"path": "SONGS/CLAUDE/DRONE A.XML"}}
    for bad in ["SETTINGS/X.XML", "SONGS/../SETTINGS/X.XML", "deluge.bin", "/SONGS/A.XML", 'SONGS/A"B.XML']:
        try:
            load_msg(bad)
            raise AssertionError(bad)
        except SystemExit:
            pass
    assert knob_msg("mod_encoder_1", -2) == {"knob": {"name": "MOD_ENCODER_1", "turn": -2}}
    assert knob_msg("MOD_ENCODER_0", 0, True) == {"knob": {"name": "MOD_ENCODER_0", "turn": 0, "press": 1}}
    assert input_msg("shift", down=1) == {"press": {"button": "SHIFT", "down": 1}}
    assert input_msg("shift", up=1) == {"press": {"button": "SHIFT", "up": 1}}
    assert input_msg("x", down=1) == {"press": {"button": "X_ENC", "down": 1}}
    assert input_msg("3,4", down=1) == {"pad": {"x": 3, "y": 4, "down": 1}}
    assert input_msg("record") == {"press": {"button": "RECORD"}}
    assert combo_msgs("shift", "3,4") == ({"press": {"button": "SHIFT", "down": 1}}, {"pad": {"x": 3, "y": 4}},
                                          {"press": {"button": "SHIFT", "up": 1}})
    assert combo_msgs("17,2", "load") == ({"pad": {"x": 17, "y": 2, "down": 1}}, {"press": {"button": "LOAD"}},
                                          {"pad": {"x": 17, "y": 2, "up": 1}})
    for args in [("x", 2, True), ("mod1", 2), ("GOLD", 1)]:
        try:
            knob_msg(*args)
            raise AssertionError(args)
        except SystemExit:
            pass
    for bad in [(18, 0), (0, 8), (-1, 0)]:
        try:
            pad_msg(*bad)
            raise AssertionError(bad)
        except SystemExit:
            pass
    from upload import pack
    img = [0] * (W * H // 8)
    img[0] = 0x01
    img[W + 5] = 0x80
    img[5 * W + 127] = 0xFF
    assert unpack(pack(img)) == img
    px = screen_pixels(SCREEN_HDR + pack(img) + [0xF7])
    assert px[0][0] == 1 and px[15][5] == 1 and px[1][0] == 0 and all(px[y][127] for y in range(40, 48))
    assert sum(map(sum, px)) == 10
    assert screen_pixels([0xF0, 0, 0x21, 0x7B, 1, 5, 0, 0xF7]) is None
    out = os.path.join(os.environ.get("TMPDIR", "/tmp"), "deluge-screen-test.png")
    save_png(px, out)
    from PIL import Image
    im = Image.open(out)
    assert im.size == (W * 4, H * 4) and im.getpixel((0, 0)) == 255 and im.getpixel((4, 0)) == 0
    from upload import pack as pack7
    assert pad_code(0, 0, 0) == "." and pad_code(10, 10, 10) == "."
    assert pad_code(255, 0, 0) == "R9" and pad_code(0, 255, 0) == "G9" and pad_code(0, 0, 128) == "B5"
    assert pad_code(255, 255, 255) == "W9" and pad_code(255, 128, 0) == "O9" and pad_code(255, 255, 0) == "Y9"
    assert pad_code(0, 255, 255) == "C9" and pad_code(255, 0, 255) == "M9" and pad_code(128, 0, 255) == "P9"
    assert pad_code(255, 0, 40) == "R9" and pad_code(20, 0, 0) == "R1"
    raw = [0] * (PADS_W * PADS_H * 3)
    raw[0:3] = [255, 0, 0]
    raw[(7 * PADS_W + 17) * 3:(7 * PADS_W + 17) * 3 + 3] = [0, 0, 255]
    raw[(3 * PADS_W + 16) * 3 + 1] = 200
    colours = pad_colours({"w": 18, "h": 8}, pack7(raw))
    assert colours[0][0] == (255, 0, 0) and colours[7][17] == (0, 0, 255) and colours[3][16] == (0, 200, 0)
    assert pressed_rows({"pressed": "1,0,0,0,0,0,0,131072"}) == [1, 0, 0, 0, 0, 0, 0, 131072]
    lines = pad_lines(colours, pressed_rows({"pressed": "1,0,0,0,0,0,0,131072"}))
    assert len(lines) == 8 and lines[0].startswith("7 ") and lines[-1].startswith("0 R9*")
    assert lines[0].endswith("B9*") and "| " in lines[4] and lines[4].split("| ")[1].startswith("G7")
    for bad in [{"err": "remote off"}]:
        try:
            pad_colours(bad, [])
            raise AssertionError(bad)
        except SystemExit:
            pass
    try:
        pad_colours({}, pack7(raw[:30]))
        raise AssertionError("short")
    except SystemExit:
        pass
    pout = os.path.join(os.environ.get("TMPDIR", "/tmp"), "deluge-pads-test.png")
    save_pads_png(colours, pout)
    pim = Image.open(pout)
    assert pim.size == (18 * 24, 8 * 24) and pim.getpixel((0, 8 * 24 - 1)) == (255, 0, 0)
    assert pim.getpixel((17 * 24, 0)) == (0, 0, 255)
    st = {"ui": "sound_editor", "root": "instrument_clip", "modes": 0, "menu": "LPF", "item": "Frequency", "play": 1,
          "rec": "off",
          "shift": 0, "shiftStuck": 1, "held": 2, "fw": "1.3.0-dev-x", "dbL": -12, "dbR": -40, "tick": 96,
          "pos": 24, "posOf": "clip", "countIn": 1, "resample": 0, "armed": 1, "active": 0, "bpm10": 1205,
          "songY": 0, "layout": "rows", "clip": 3, "type": "kit", "name": "808", "xScroll": 0,
          "xZoom": 48, "yScroll": 2, "affectEntire": 1, "drum": 4, "drumName": "SNARE"}
    out_lines = state_lines(st, {"on": "PLAY,KIT", "blink": "", "knob0": 64, "knob1": 0})
    text = "\n".join(out_lines)
    assert 'menu "LPF" item "Frequency"' in text
    assert "playing clip pos 24 (tick 96), record off, count-in, 120.5 bpm" in text
    assert 'clip 3 kit "808"' in text and "armed 1 active 0" in text and "affect entire on" in text
    assert 'drum row 4 "SNARE"' in text and "resampling" not in text
    arr = {k: v for k, v in st.items() if k not in ("affectEntire", "item")}
    arr.update(root="session", resample=1, countIn=0, pos=7, posOf="arranger")
    no_ae = "\n".join(state_lines(arr, None))
    assert "affect entire" not in no_ae and "playing arranger pos 7" in no_ae and "resampling" in no_ae
    assert 'menu "LPF"' in no_ae and "item" not in no_ae
    gaps = []
    t0 = time.monotonic()
    run(type("D", (), {"call": lambda self, m: gaps.append(m) or {}})(), press_msg("play"))
    assert time.monotonic() - t0 >= TAP_GAP and gaps == [press_msg("play")]
    assert "shift stuck" in text and "held 2" in text and "silent" not in text and "leds on: PLAY,KIT" in text
    assert "leds blinking: -" in text and "knob rings 64 0" in text
    quiet = state_lines({"ui": "load_song", "root": "none", "modes": 0, "play": 0, "rec": "armed", "song": "loading",
                         "dbL": -99, "dbR": -99, "held": 0, "fw": "f"}, None)
    assert "song: loading" in quiet and "stopped, record armed" in quiet and quiet[-2].endswith("(silent)")
    assert state_lines({"err": "remote off"}, None) == ["err: remote off"]
    print("ok")


USAGE = """usage: deluge.py press <BUTTON>
       deluge.py pad <x 0-17> <y 0-7>
       deluge.py hold <BUTTON|x,y>          (releases itself after 10 s)
       deluge.py release <BUTTON|x,y>
       deluge.py combo <HELD> <PRESSED>     (BUTTON or x,y each)
       deluge.py knob <SELECT|TEMPO|X|Y|MOD_ENCODER_0|MOD_ENCODER_1> <turn> [--press]
       deluge.py load <SONGS/.../NAME.XML>
       deluge.py screen [out.png]
       deluge.py state
       deluge.py pads [out.png]
       deluge.py --test"""

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]:
        test()
    elif a[:1] == ["press"] and len(a) == 2:
        run(Deluge(), press_msg(a[1]))
    elif a[:1] == ["pad"] and len(a) == 3:
        run(Deluge(), pad_msg(int(a[1]), int(a[2])))
    elif a[:1] == ["hold"] and len(a) == 2:
        run(Deluge(), input_msg(a[1], down=1))
    elif a[:1] == ["release"] and len(a) == 2:
        run(Deluge(), input_msg(a[1], up=1))
    elif a[:1] == ["combo"] and len(a) == 3:
        combo(Deluge(), a[1], a[2])
    elif a[:1] == ["knob"] and len(a) in (3, 4) and a[3:] in ([], ["--press"]):
        run(Deluge(), knob_msg(a[1], int(a[2]), len(a) == 4))
    elif a[:1] == ["load"] and len(a) == 2:
        load(Deluge(), a[1])
    elif a[:1] == ["screen"] and len(a) in (1, 2):
        screen(Deluge(), *a[1:])
    elif a == ["state"]:
        state(Deluge())
    elif a[:1] == ["pads"] and len(a) in (1, 2):
        pads(Deluge(), *a[1:])
    else:
        sys.exit(USAGE)
