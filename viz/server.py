import glob, http.server, json, os, re, sys, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "tools"))
import live
import deluge

SCREEN = {"px": None, "t": 0}
STATE = {"song": None, "clips": [], "file": None, "err": None, "t": 0}
LOCK = threading.Lock()

PARAMS = {"volume": "Volume", "pan": "Pan", "lpfFrequency": "LPF cutoff", "lpfResonance": "LPF res",
          "hpfFrequency": "HPF cutoff", "delayFeedback": "Delay amount", "delayRate": "Delay rate",
          "reverbAmount": "Reverb", "modFXDepth": "Mod FX depth", "modFXRate": "Mod FX rate",
          "modFXFeedback": "Mod FX feedback", "stutterRate": "Stutter", "bitCrush": "Bitcrush",
          "sampleRateReduction": "Decimation", "portamento": "Portamento"}


def knob(h):
    v = int(h, 16)
    v = v - (1 << 32) if v >= 1 << 31 else v
    return round(((v >> 25) + 64) * 50 / 128)


def block_params(blk):
    out = {}
    for attr, label in PARAMS.items():
        m = re.search(r'\b%s="(0x[0-9A-Fa-f]+)"' % attr, blk)
        if m:
            out[label] = knob(m.group(1))
    fx = re.search(r'modFXType="(\w+)"', blk)
    if fx and fx.group(1) != "none":
        out["Mod FX"] = fx.group(1)
    return out


def song_params(path):
    x = open(path).read()
    tracks = {}
    for m in re.finditer(r'<(sound|kit)\b[^>]*?presetName="([^"]+)"', x):
        blk = x[m.start():x.find("</%s>" % m.group(1), m.start())]
        p = {}
        fx = re.search(r'modFXType="(\w+)"', blk)
        if fx and fx.group(1) != "none":
            p["Mod FX"] = fx.group(1)
        if m.group(1) == "kit":
            p["Rows"] = len(re.findall(r"<sound\b", blk))
        tracks[m.group(2)] = p
    for m in re.finditer(r'<instrumentClip\b[^>]*?instrumentPresetName="([^"]+)"', x):
        clip = x[m.start():x.find("</instrumentClip>", m.start())]
        sp = re.search(r"<soundParams\b[^>]*", clip)
        if sp and m.group(1) in tracks and "Rows" not in tracks[m.group(1)]:
            tracks[m.group(1)].update(block_params(sp.group(0)))
    return tracks


def newest_song():
    files = glob.glob(os.path.join(REPO, "songs", "*.XML"))
    return max(files, key=os.path.getmtime) if files else None


def busy_connect():
    from upload import Deluge
    try:
        return Deluge(wait=False)
    except BlockingIOError:
        return None


def poll():
    while True:
        d = busy_connect()
        if not d:
            time.sleep(1)
            continue
        try:
            s = live.get_song(d)
            f = os.environ.get("VIZ_SONG") or newest_song()
            params = song_params(f) if f else {}
            clips = []
            for c in s["clips"]:
                try:
                    r = live.paged(lambda o: live.call(d, {"getNotes": {"clip": c["i"], "name": c["name"], "clipName": c.get("clip", ""), "offset": o}}), "rows")
                    rows = live.merge_rows(r["rows"])
                except SystemExit:
                    rows = {}
                clips.append({**c, "params": params.get(c["name"], {}), "notes": rows})
            with LOCK:
                STATE.update(song={k: s[k] for k in ("bpm", "root", "scale", "bar")}, clips=clips,
                             file=os.path.basename(f) if f else None, err=None, t=time.time())
        except Exception as e:
            with LOCK:
                STATE.update(err=str(e))
        finally:
            d.close()
        time.sleep(6)


def poll_screen():
    while True:
        d = busy_connect()
        if not d:
            time.sleep(1)
            continue
        try:
            while d.i.get_message():
                pass
            d.o.send_message(deluge.SCREEN_REQ)
            end = time.time() + 2
            while time.time() < end:
                m = d.i.get_message()
                px = m and deluge.screen_pixels(m[0])
                if px:
                    SCREEN.update(px=["".join(map(str, r)) for r in px], t=time.time())
                    break
                time.sleep(0.003)
        except Exception:
            pass
        finally:
            d.close()
        time.sleep(1.5)


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)

    def do_GET(self):
        if self.path in ("/state", "/screen"):
            with LOCK:
                body = json.dumps(STATE if self.path == "/state" else SCREEN).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            return self.wfile.write(body)
        super().do_GET()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    assert knob("0x00000000") == 25 and knob("0x80000000") == 0 and knob("0x7FFFFFFF") == 50
    threading.Thread(target=poll, daemon=True).start()
    threading.Thread(target=poll_screen, daemon=True).start()
    http.server.ThreadingHTTPServer(("127.0.0.1", 8766), H).serve_forever()
