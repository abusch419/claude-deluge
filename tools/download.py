import json, sys, time
import upload


def unpack(b):
    out = []
    for i in range(0, len(b), 8):
        hi, chunk = b[i], b[i + 1:i + 8]
        out += [c | (0x80 if hi >> j & 1 else 0) for j, c in enumerate(chunk)]
    return bytes(out)


def raw(d, cmd):
    seq = d.seq
    d.o.send_message(upload.HDR + [seq] + list(json.dumps(cmd, separators=(",", ":")).encode()) + [0xF7])
    d.seq = d.lo if d.seq >= d.hi else d.seq + 1
    end = time.time() + 5
    while time.time() < end:
        m = d.i.get_message()
        if m and m[0][:5] == [0xF0, 0, 0x21, 0x7B, 1] and m[0][5] in (4, 5) and m[0][6] == seq:
            body = bytes(m[0][7:-1])
            j, _, data = body.partition(b"\x00")
            r = json.loads(j)
            if "^" + next(iter(cmd)) in r:
                return r["^" + next(iter(cmd))], unpack(data)
        time.sleep(0.002)
    raise TimeoutError(cmd)


def download(remote, local):
    d = upload.Deluge()
    r, _ = raw(d, {"open": {"path": remote, "write": 0}})
    fid, size, out = r["fid"], r["size"], b""
    while len(out) < size:
        n = min(504, size - len(out))
        for _ in range(8):
            r, data = raw(d, {"read": {"fid": fid, "addr": len(out), "size": n}})
            if len(data) == n:
                break
        else:
            raise IOError(r)
        out += data
    raw(d, {"close": {"fid": fid}})
    open(local, "wb").write(out[:size])
    print(f"downloaded {size} bytes to {local}")


if __name__ == "__main__":
    download(sys.argv[1], sys.argv[2])
