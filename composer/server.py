import http.server, json, os, re, subprocess, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
SONGS = os.path.join(HERE, "songs")
REPO = os.path.dirname(HERE)
conductor = None

def conduct(action):
    global conductor
    if conductor and conductor.poll() is None:
        if action == "stop":
            conductor.terminate()
            return {"status": "stopped the conductor (Deluge left as is)"}
        return {"status": "already playing"}
    if action == "stop":
        return {"status": "nothing playing"}
    conductor = subprocess.Popen(["python3", "conduct.py"], cwd=REPO, stdout=open("/tmp/conduct.log", "w"), stderr=subprocess.STDOUT)
    return {"status": "playing arrangement (log: /tmp/conduct.log)"}

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=HERE, **k)
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
    def do_GET(self):
        if self.path == "/api/songs":
            return self.send_json(sorted(f[:-5] for f in os.listdir(SONGS) if f.endswith(".json") and f != "current.json"))
        super().do_GET()
    def do_POST(self):
        if self.path in ("/api/play", "/api/stop"):
            return self.send_json(conduct(self.path[5:]))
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
