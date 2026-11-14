import http.server, json, os, re, subprocess, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
SONGS = os.path.join(HERE, "songs")
REPO = os.path.dirname(HERE)
SCRIPTS = ["snare_throw.py", "raga_react.py", "preview_kit.py", "drone.py"]

def queue(mode_id):
    m = next(m for m in json.load(open(os.path.join(HERE, "modes.json"))) if m["id"] == mode_id)
    if not m["song"]:
        return {"error": "mode not built"}
    for s in SCRIPTS:
        subprocess.run(["pkill", "-f", s])
    if mode_id in ("dub", "raga-dub"):
        subprocess.run(["./dub.sh"], cwd=REPO)
    if mode_id == "raga-dub":
        subprocess.Popen(["python3", "raga_react.py", "brent"], cwd=REPO, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    path = m["song"] if m["song"].upper().endswith(".XML") else m["song"] + ".XML"
    r = subprocess.run(["python3", "deluge.py", "load", path], cwd=REPO, capture_output=True, text=True)
    return {"queued": m["name"], "deluge": r.stdout.strip() or r.stderr.strip()}

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=HERE, **k)
    def do_GET(self):
        if self.path == "/api/songs":
            return self.send_json(sorted(f[:-5] for f in os.listdir(SONGS) if f.endswith(".json") and f != "current.json"))
        super().do_GET()
    def do_POST(self):
        q = re.fullmatch(r"/api/queue/([\w-]{1,40})", self.path)
        if q:
            return self.send_json(queue(q[1]))
        m = re.fullmatch(r"/api/songs/([\w .-]{1,80})", urllib.parse.unquote(self.path))
        if m:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            with open(os.path.join(SONGS, m[1] + ".json"), "w") as f: json.dump(data, f, indent=1)
            return self.send_json({"saved": m[1]})
        self.send_error(404)
    def send_json(self, o):
        b = json.dumps(o).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(b)); self.end_headers(); self.wfile.write(b)

if __name__ == "__main__":
    print("composer on http://localhost:8765")
    http.server.ThreadingHTTPServer(("127.0.0.1", 8765), H).serve_forever()
