import subprocess, sys, threading, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

MODES = {
    60: "2026.11.20 Ether",
    61: "2026.11.20 Ether 2",
    62: "2026.11.12 Brent Drone 4",
    63: "2026.11.13 Raga Drone 6",
    64: "2026.11.13 Psych Pop 2",
    65: "2026.11.14 Psych Dream",
    66: "2026.11.14 Latin Psych 1",
    67: "2026.11.14 Psych Fury",
    68: "2026.11.13 Psych Run 1",
}
busy = threading.Lock()
current = [None]
pending = [None]


def dl(*a):
    return subprocess.run([sys.executable, "deluge.py", *a], capture_output=True, text=True).stdout


def switch(note):
    pending[0] = note
    if not busy.acquire(blocking=False):
        return
    try:
        while pending[0] is not None:
            note, pending[0] = pending[0], None
            load(note)
    finally:
        busy.release()


def load(note):
    if current[0] == note:
        return
    name = MODES[note]
    print(time.strftime("%T"), "mode", note - 59, name, flush=True)
    if "view session" not in dl("state"):
        dl("press", "SESSION_VIEW")
    if "playing" in dl("state").splitlines()[2]:
        dl("press", "PLAY")
    r = dl("load", "SONGS/CLAUDE/%s.XML" % name)
    if "loaded" not in r:
        print("load failed", r.strip(), flush=True)
        return
    time.sleep(1.5)
    dl("press", "PLAY")
    current[0] = note


def on_msg(e, _):
    m = e[0]
    if len(m) == 3 and m[0] == 0x99 and m[2] and m[1] in MODES:
        threading.Thread(target=switch, args=(m[1],), daemon=True).start()


i = rtmidi.MidiIn()
i.open_port(i.get_ports().index("Deluge Port 1"))
i.set_callback(on_msg)
print("modes on", flush=True)
while True:
    time.sleep(1)
