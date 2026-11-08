import sys, time, rtmidi

BPM = float(sys.argv[1]) if len(sys.argv) > 1 else 110
BARS = int(sys.argv[2]) if len(sys.argv) > 2 else 8
CH = 0
STEP = 60 / BPM / 4

E, G, A, B, D = 40, 43, 45, 47, 50
PATTERN = [E, None, E, E + 12, None, E, G, None, A, None, A, None, B, None, D, B]

out = rtmidi.MidiOut()
out.open_port(out.get_ports().index('Deluge Port 1'))
try:
    start = time.perf_counter()
    for i in range(BARS * 16):
        note = PATTERN[i % 16]
        vel = 110 if i % 4 == 0 else 85
        if note is not None:
            out.send_message([0x90 | CH, note, vel])
        time.sleep(max(0, start + (i + 0.6) * STEP - time.perf_counter()))
        if note is not None:
            out.send_message([0x80 | CH, note, 0])
        time.sleep(max(0, start + (i + 1) * STEP - time.perf_counter()))
finally:
    out.send_message([0xB0 | CH, 123, 0])
