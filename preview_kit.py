import sys, time, threading, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))
sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/tools")
from add_preview_kit import part, S16, BAR
from upload import Deluge

ALEX = {0: 35, 1: 38, 5: 38, 12: 43, 11: 45, 10: 48}


def drums_on(d):
    off, clips = 0, []
    while True:
        r = d.call({"getSong": {"offset": off}})
        clips += r["clips"]; off += len(r["clips"])
        if off >= r["total"] or not r["clips"]:
            return any(c["type"] == "kit" and c.get("clip") == "DRUMS" and c["play"] for c in clips)


def main():
    hits = {}
    for row, notes in part(16).items():
        if row in ALEX:
            for t, _, v in notes:
                hits.setdefault(t // S16, []).append((ALEX[row], v))
    loop = 16 * BAR // S16
    ins = rtmidi.MidiIn(); ins.ignore_types(timing=False)
    ins.open_port(ins.get_ports().index("Deluge Port 1"))
    kit = rtmidi.MidiOut(); kit.open_virtual_port("Preview Kit")
    d, state = Deluge(), {"on": False}

    def poll():
        while True:
            try:
                state["on"] = drums_on(d)
            except Exception:
                pass
            time.sleep(0.5)
    threading.Thread(target=poll, daemon=True).start()
    ticks, running = 0, False
    print("preview kit: mirrors the Deluge DRUMS clip as Alex's kit MIDI while it is unmuted", flush=True)
    while True:
        m = ins.get_message()
        if not m:
            time.sleep(0.0005); continue
        s = m[0][0]
        if s == 0xFA: ticks, running = 0, True
        elif s == 0xFB: running = True
        elif s == 0xFC: running = False
        elif s == 0xF8 and running:
            if ticks % 6 == 0 and state["on"]:
                for n, v in hits.get((ticks // 6) % loop, []):
                    kit.send_message([0x99, n, v]); kit.send_message([0x89, n, 0])
            ticks += 1


if __name__ == "__main__":
    assert set(ALEX.values()) == {35, 38, 43, 45, 48} and ALEX[5] == 38
    main()
