import time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

TOMS, RIDE, HAT, BELL = 2, 3, 4, 7
SIMMONS = {38: (TOMS, 61), 43: (TOMS, 54), 45: (TOMS, 57), 46: (HAT, 57), 49: (RIDE, 54), 51: (RIDE, 61)}
ROLAND = {60: 66, 61: 68, 62: 69, 63: 71, 64: 73, 65: 75, 66: 76, 67: 78, 68: 81}

out = rtmidi.MidiOut()
out.open_port(out.get_ports().index("Deluge Port 1"))


def hit(ch, n, v):
    out.send_message([0x90 + ch, n, v])
    out.send_message([0x80 + ch, n, 0])


def on_simmons(e, _):
    s, n, v = e[0][:3] if len(e[0]) == 3 else (0, 0, 0)
    if s == 0x99 and v and n in SIMMONS:
        hit(*SIMMONS[n], v)


def on_deluge(e, _):
    s, n, v = e[0][:3] if len(e[0]) == 3 else (0, 0, 0)
    if s == 0x99 and v and n in ROLAND:
        hit(BELL, ROLAND[n], v)


ins = []
for name, cb in (("Simmons SD350", on_simmons), ("Deluge Port 1", on_deluge)):
    i = rtmidi.MidiIn()
    i.open_port(i.get_ports().index(name))
    i.set_callback(cb)
    ins.append(i)
print("edrums on", flush=True)
while True:
    time.sleep(1)
