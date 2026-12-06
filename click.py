"""Headphone-only click locked to the Deluge's MIDI clock (24 ppqn). Plays on QU-16 USB out 17-18 = ST1,
which is off the mains and only in Alex's Mix 5-6. Accent on the 1 (bar = 4 beats from the Deluge's START).
usage: python3 click.py [gain 0-1]   (Ctrl-C / pkill -f click.py to stop)"""
import sys, threading, numpy as np, rtmidi, sounddevice as sd
SR = 48000; GAIN = float(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "--test" else 0.05
def tick(f, n=1200):
    t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) * np.exp(-t * 90)).astype(np.float32)
HI = LO = SIX = tick(1500, 480)
pending, lock = [], threading.Lock()
def cb(out, frames, t, status):
    out[:] = 0
    with lock:
        keep = []
        for buf, pos in pending:
            n = min(frames, len(buf) - pos); out[:n, 16] += buf[pos:pos + n] * GAIN; out[:n, 17] += buf[pos:pos + n] * GAIN
            if pos + n < len(buf): keep.append((buf, pos + n))
        pending[:] = keep
count = [None]; synced = [False]
def on_midi(msg, _):
    b = msg[0][0]
    if b == 0xFA: count[0] = 0; synced[0] = True
    elif b == 0xFC: count[0] = None
    elif b == 0xF8 and count[0] is not None:
        if count[0] % 12 == 0:
            buf = SIX * 2.2 if count[0] % 48 == 24 else SIX      # accent on the 'and' (half-time feel: beat = 48 ticks)
            with lock: pending.append((buf, 0))
        count[0] += 1
if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        assert len(HI) == 480 and abs(HI).max() <= 1; print("ok"); sys.exit()
    qu = [i for i, d in enumerate(sd.query_devices()) if d["name"] == "QU-16 Audio"][0]
    mi = rtmidi.MidiIn(); mi.ignore_types(True, False, True)
    mi.open_port([i for i, p in enumerate(mi.get_ports()) if p.startswith("Deluge Port 1")][0]); mi.set_callback(on_midi)
    with sd.OutputStream(device=qu, samplerate=SR, channels=22, blocksize=128, latency="low", callback=cb):
        print("click on, waiting for the Deluge's next START (or already counting if it starts)"); threading.Event().wait()
