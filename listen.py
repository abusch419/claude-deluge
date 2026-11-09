import sys, time, rtmidi

SECONDS = float(sys.argv[1]) if len(sys.argv) > 1 else 120
ins = []
for i, name in enumerate(rtmidi.MidiIn().get_ports()):
    m = rtmidi.MidiIn()
    m.open_port(i)
    m.ignore_types(timing=True, active_sense=True)
    ins.append((name, m))

end = time.time() + SECONDS
while time.time() < end:
    for name, m in ins:
        while (msg := m.get_message()):
            data, _ = msg
            kind = data[0] & 0xF0
            if kind == 0x90 and data[2] > 0:
                print(f"{time.time():.3f} {name} ch{(data[0] & 0x0F) + 1} note {data[1]} vel {data[2]}", flush=True)
            elif kind not in (0x80, 0x90):
                print(f"{time.time():.3f} {name} {[hex(b) for b in data]}", flush=True)
    time.sleep(0.001)
