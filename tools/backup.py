import os, subprocess, sys, time
import download as dl
import upload

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "backups", "card")
ROOTS = ["SONGS", "KITS", "SYNTHS"]


def listdir(d, path):
    out, off = [], 0
    while True:
        r, _ = dl.raw(d, {"dir": {"path": path, "offset": off, "lines": 20}})
        items = r.get("list", [])
        out += items
        if len(items) < 20:
            return out
        off += len(items)


def walk(d, path):
    for e in listdir(d, path):
        p = f"{path}/{e['name']}"
        if e["attr"] & 0x10:
            yield from walk(d, p)
        elif p.upper().endswith(".XML"):
            yield p, e["size"]


def fetch(remote, local):
    for _ in range(4):
        try:
            dl.download(remote, local)
            return
        except Exception:
            time.sleep(1)
    raise SystemExit(f"backup failed: {remote}")


def main():
    d = upload.Deluge()
    files = [f for root in ROOTS for f in walk(d, "/" + root)]
    d.close()
    for remote, size in files:
        local = os.path.join(OUT, remote.lstrip("/"))
        if os.path.exists(local) and os.path.getsize(local) == size and "--all" not in sys.argv:
            continue
        os.makedirs(os.path.dirname(local), exist_ok=True)
        fetch(remote, local)
    subprocess.run(["git", "-C", REPO, "add", "backups/card"], check=True)
    if subprocess.run(["git", "-C", REPO, "diff", "--cached", "--quiet", "--", "backups/card"]).returncode:
        subprocess.run(["git", "-C", REPO, "commit", "-qm", f"Card backup {time.strftime('%Y-%m-%d %H:%M')}",
                        "--", "backups/card"], check=True)
        subprocess.run(["git", "-C", REPO, "push", "-q"], check=True)
    print(f"backed up {len(files)} files")


if __name__ == "__main__":
    main()
