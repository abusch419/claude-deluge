import sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))
sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/tools")
from add_preview_kit import part, S16, BAR

ALEX = {0: 35, 1: 38, 5: 38, 12: 43, 11: 45, 10: 48}
SOUND_CH = 10


def main():
    hits = {}
    for row, notes in part(16).items():
        for t, _, v in notes:
            hits.setdefault(t // S16, []).append((row, v))
    loop = 16 * BAR // S16
    ins, deluge = rtmidi.MidiIn(), rtmidi.MidiOut()
    ins.ignore_types(timing=False)
    ins.open_port(ins.get_ports().index("Deluge Port 1"))
    deluge.open_port(deluge.get_ports().index("Deluge Port 1"))
    kit = rtmidi.MidiOut(); kit.open_virtual_port("Preview Kit")
    ticks, running = 0, False
    print("preview kit ready: follows the Deluge, PLAY starts it", flush=True)
    try:
        while True:
            m = ins.get_message()
            if not m:
                time.sleep(0.0005); continue
            s = m[0][0]
            if s == 0xFA: ticks, running = 0, True
            elif s == 0xFB: running = True
            elif s == 0xFC: running = False
            elif s == 0xF8 and running:
                if ticks % 6 == 0:
                    for row, v in hits.get((ticks // 6) % loop, []):
                        deluge.send_message([0x90 | SOUND_CH, 36 + row, v]); deluge.send_message([0x80 | SOUND_CH, 36 + row, 0])
                        if row in ALEX:
                            kit.send_message([0x99, ALEX[row], v]); kit.send_message([0x89, ALEX[row], 0])
                ticks += 1
    finally:
        del kit


if __name__ == "__main__":
    assert set(ALEX.values()) == {35, 38, 43, 45, 48} and ALEX[5] == 38
    main()
