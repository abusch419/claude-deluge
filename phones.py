import sys, time, rtmidi
o = rtmidi.MidiOut(); o.open_port([i for i, p in enumerate(o.get_ports()) if "QU-16" in p][0])
SRC = {"kick": 0x20, "snare": 0x21, "ohr": 0x22, "ohl": 0x23, "delugeL": 0x26, "delugeR": 0x27, "logic": 0x40}
LEVEL = {"kick": 0x62, "snare": 0x62, "ohr": 0x5A, "ohl": 0x5A, "delugeL": 0x52, "delugeR": 0x52, "logic": 0x62}
def nrpn(ch, pid, va, vx):
    for cc, b in ((0x63, ch), (0x62, pid), (0x06, va), (0x26, vx)): o.send_message([0xB0, cc, b]); time.sleep(0.002)
def mute(ch, on): o.send_message([0x90, ch, 0x7F if on else 0x3F]); o.send_message([0x90, ch, 0x00])
def send(name, va): nrpn(SRC[name], 0x20, va, 0x04)
def setup():
    for n, ch in SRC.items():
        mute(ch, False); nrpn(ch, 0x55, 0x01, 0x04); nrpn(ch, 0x50, 0x01, 0x04); send(n, LEVEL[n])
    nrpn(0x64, 0x17, 0x62, 0x07); mute(0x64, False)
    nrpn(0x60, 0x51, 0x00, 0x07); nrpn(0x30, 0x51, 0x00, 0x07); nrpn(0x64, 0x51, 0x01, 0x07)
cmd = sys.argv[1]
if cmd == "setup": setup()
elif cmd == "solo":
    keep = set(sys.argv[2:])
    for n in SRC: send(n, LEVEL[n] if n in keep else 0)
elif cmd == "all":
    for n in SRC: send(n, LEVEL[n])
elif cmd == "set": send(sys.argv[2], int(sys.argv[3], 16))
print(cmd, "done")
