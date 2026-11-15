import fcntl, json, os, sys, time, rtmidi

LOCK = "/tmp/deluge-usb.lock"

PORT = "Deluge Port 1"
HDR = [0xF0, 0x00, 0x21, 0x7B, 0x01, 0x04]
CHUNK = 350


def pack(data):
    out = []
    for i in range(0, len(data), 7):
        chunk = data[i:i + 7]
        out.append(sum(1 << j for j, b in enumerate(chunk) if b & 0x80))
        out += [b & 0x7F for b in chunk]
    return out


class Deluge:
    def __init__(self, wait=True):
        self.lock = None
        if os.environ.get("DELUGE_LOCK_PID") != str(os.getpid()):
            self.lock = open(LOCK, "w")
            fcntl.flock(self.lock, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
            os.environ["DELUGE_LOCK_PID"] = str(os.getpid())
        self.o, self.i = rtmidi.MidiOut(), rtmidi.MidiIn()
        self.i.ignore_types(sysex=False)
        self.o.open_port(self.o.get_ports().index(PORT))
        self.i.open_port(self.i.get_ports().index(PORT))
        self.seq = 1
        self.seq = self.call({"session": {"tag": "upload"}})["midMin"]
        self.lo, self.hi = self.seq, self.seq + 6

    def close(self):
        self.i.close_port()
        self.o.close_port()
        if self.lock:
            self.lock.close()
            os.environ.pop("DELUGE_LOCK_PID", None)

    def call(self, cmd, data=None):
        seq = self.seq
        msg = HDR + [seq] + list(json.dumps(cmd, separators=(",", ":")).encode())
        if data is not None:
            msg += [0] + pack(data)
        self.o.send_message(msg + [0xF7])
        if hasattr(self, "lo"):
            self.seq = self.lo if self.seq >= self.hi else self.seq + 1
        end = time.time() + 5
        while time.time() < end:
            m = self.i.get_message()
            if m and m[0][:5] == [0xF0, 0, 0x21, 0x7B, 1] and m[0][5] in (4, 5) and m[0][6] == seq:
                try:
                    body = json.loads(bytes(m[0][7:-1]).split(b"\x00")[0])
                except ValueError:
                    continue
                key = "^" + next(iter(cmd))
                if "^queueFull" in body:
                    return body["^queueFull"]
                if key in body and not (key == "^loadSong" and "path" in body[key]):
                    return body[key]
            time.sleep(0.002)
        raise TimeoutError(cmd)


def upload(local, remote, overwrite=False):
    d = Deluge()
    if not overwrite:
        r = d.call({"open": {"path": remote, "write": 0}})
        if r["err"] == 0:
            d.call({"close": {"fid": r["fid"]}})
            sys.exit(f"{remote} already exists on the card; refusing to overwrite")
    data = open(local, "rb").read()
    r = d.call({"open": {"path": remote, "write": 1}})
    assert r["err"] == 0, r
    fid = r["fid"]
    for addr in range(0, len(data), CHUNK):
        part = data[addr:addr + CHUNK]
        for _ in range(8):
            try:
                w = d.call({"write": {"fid": fid, "addr": addr, "size": len(part)}}, part)
            except TimeoutError as e:
                w = {"err": str(e)}
                continue
            if w["err"] == 0 and w["size"] == len(part):
                break
        else:
            raise IOError(w)
    assert d.call({"close": {"fid": fid}})["err"] == 0
    r = d.call({"open": {"path": remote, "write": 0}})
    d.call({"close": {"fid": r["fid"]}})
    assert r["size"] == len(data), (r, len(data))
    import download
    download.download(remote, "/tmp/_verify")
    assert open("/tmp/_verify", "rb").read() == data, "card copy differs"
    print(f"uploaded {len(data)} bytes to {remote}")


if __name__ == "__main__":
    assert pack(bytes([0x80, 1, 0xFF])) == [0b101, 0, 1, 0x7F]
    upload(sys.argv[1], sys.argv[2], "--overwrite" in sys.argv)
