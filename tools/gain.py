import sys, subprocess, time, numpy as np, rtmidi
CH, CHAN, TARGET = int(sys.argv[1], 16), int(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else -14
o = rtmidi.MidiOut(); o.open_port([i for i, p in enumerate(o.get_ports()) if "QU-16" in p][0])
def gain(va):
    for cc, b in ((0x63, CH), (0x62, 0x19), (0x06, va), (0x26, 0x07)): o.send_message([0xB0, cc, b])
def peak():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "avfoundation", "-i", ":5", "-t", "3", "-af", f"pan=mono|c0=c{CHAN}", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); return 20 * np.log10(np.abs(x).max() + 1e-9)
va = int(sys.argv[4], 16) if len(sys.argv) > 4 else 0x30
while True:
    gain(va); time.sleep(0.3); p = peak()
    db = -5 + va / 127 * 65
    print(f"gain {db:+.0f} dB -> peak {p:.1f} dB", flush=True)
    if p > TARGET + 3 and va > 4: va -= max(2, int((p - TARGET) / 0.51)); continue
    if p >= TARGET - 3 or va >= 0x74: break
    va = min(0x74, va + max(2, int(min(12, TARGET - p) / 0.51)))
print("final gain", f"{-5 + va / 127 * 65:+.0f} dB", f"(VA {va:#x})")
