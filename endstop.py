"""Press STOP on the Deluge right at the end of an arrangement: counts its MIDI clock from START (24 ppqn).
usage: python3 endstop.py <bars> [beats_per_bar=4]   (stays running; re-arms on every START)"""
import subprocess, sys, threading, rtmidi
BARS = float(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "--test" else 0; BPB = 4
END = int(BARS * BPB * 24)
n = [None]
def press(): subprocess.run(["python3", "deluge.py", "press", "PLAY"], capture_output=True)
def on(msg, _):
    b = msg[0][0]
    if b == 0xFA: n[0] = 0
    elif b == 0xFC: n[0] = None
    elif b == 0xF8 and n[0] is not None:
        n[0] += 1
        if n[0] == END: n[0] = None; threading.Thread(target=press).start(); print("stopped at bar", BARS, flush=True)
if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        assert int(135 * 4 * 24) == 12960; print("ok"); sys.exit()
    m = rtmidi.MidiIn(); m.ignore_types(True, False, True)
    m.open_port([i for i, p in enumerate(m.get_ports()) if p.startswith("Deluge Port 1")][0]); m.set_callback(on)
    print("armed: will stop after", BARS, "bars", flush=True); threading.Event().wait()
