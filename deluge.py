import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
from upload import Deluge

SCREEN_PNG = os.path.expanduser("~/Desktop/claude-screenshots/deluge-screen.png")
SCREEN_REQ = [0xF0, 0x00, 0x21, 0x7B, 0x01, 0x02, 0x00, 0x00, 0xF7]
SCREEN_HDR = [0xF0, 0x00, 0x21, 0x7B, 0x01, 0x02, 0x40, 0x00, 0x00]
W, H = 128, 48


def hold_args(hold):
    if hold == "up":
        return {"up": 1}
    if hold == "down":
        return {"down": 1}
    return {"hold": int(hold)} if hold else {}


def press_msg(button, hold=None):
    return {"press": {"button": button.upper(), **hold_args(hold)}}


def pad_msg(x, y, hold=None):
    if not (0 <= x <= 17 and 0 <= y <= 7):
        sys.exit("pad x must be 0-17, y 0-7")
    return {"pad": {"x": x, "y": y, **hold_args(hold)}}


KNOB_ALIASES = {"MOD0": "MOD_ENCODER_0", "MOD1": "MOD_ENCODER_1"}


def knob_msg(name, turn=0, press=False):
    if press and turn:
        sys.exit("knob takes a press or a turn, not both")
    args = {"name": KNOB_ALIASES.get(name.upper(), name.upper()), "turn": turn}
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


def run(d, msg):
    r = d.call(msg)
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


def test():
    assert press_msg("play") == {"press": {"button": "PLAY"}}
    assert press_msg("shift", "down") == {"press": {"button": "SHIFT", "down": 1}}
    assert press_msg("shift", "up") == {"press": {"button": "SHIFT", "up": 1}}
    assert press_msg("back", "800") == {"press": {"button": "BACK", "hold": 800}}
    assert pad_msg(17, 7, "200") == {"pad": {"x": 17, "y": 7, "hold": 200}}
    assert knob_msg("select", -3) == {"knob": {"name": "SELECT", "turn": -3}}
    assert knob_msg("tempo", 0, True) == {"knob": {"name": "TEMPO", "turn": 0, "press": 1}}
    assert knob_msg("mod1", 2) == {"knob": {"name": "MOD_ENCODER_1", "turn": 2}}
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
    try:
        knob_msg("x", 2, True)
        raise AssertionError("press and turn")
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
    print("ok")


USAGE = """usage: deluge.py press <BUTTON> [ms|down|up]
       deluge.py pad <x 0-17> <y 0-7> [ms|down|up]
       deluge.py knob <SELECT|TEMPO|X|Y|MOD_ENCODER_0|MOD_ENCODER_1> <turn> [--press]
       deluge.py load <SONGS/.../NAME.XML>
       deluge.py screen [out.png]
       deluge.py --test"""

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]:
        test()
    elif a[:1] == ["press"] and len(a) in (2, 3):
        run(Deluge(), press_msg(a[1], a[2] if len(a) == 3 else None))
    elif a[:1] == ["pad"] and len(a) in (3, 4):
        run(Deluge(), pad_msg(int(a[1]), int(a[2]), a[3] if len(a) == 4 else None))
    elif a[:1] == ["knob"] and len(a) in (3, 4) and a[3:] in ([], ["--press"]):
        run(Deluge(), knob_msg(a[1], int(a[2]), len(a) == 4))
    elif a[:1] == ["load"] and len(a) == 2:
        load(Deluge(), a[1])
    elif a[:1] == ["screen"] and len(a) in (1, 2):
        screen(Deluge(), *a[1:])
    else:
        sys.exit(USAGE)
