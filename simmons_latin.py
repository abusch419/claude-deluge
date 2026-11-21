import time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

CONGA, COWBELL, CABASA = 2, 3, 4
MAP = {36: (CONGA, 50), 35: (CONGA, 50), 38: (CONGA, 64), 40: (CONGA, 66), 43: (CONGA, 53), 45: (CONGA, 57), 47: (CONGA, 61), 48: (CONGA, 61),
       42: (CABASA, 60), 44: (CABASA, 60), 46: (CABASA, 64), 49: (COWBELL, 60), 51: (COWBELL, 62), 52: (COWBELL, 58), 55: (COWBELL, 60), 57: (COWBELL, 60), 59: (COWBELL, 62)}
out = rtmidi.MidiOut()
out.open_port(out.get_ports().index("Deluge Port 1"))


def cb(e, _):
    m = e[0]
    if len(m) == 3 and m[0] == 0x99 and m[2] and m[1] in MAP:
        ch, n = MAP[m[1]]
        out.send_message([0x90 + ch, n, m[2]])
        out.send_message([0x80 + ch, n, 0])


i = rtmidi.MidiIn()
i.open_port(i.get_ports().index("Simmons SD350"))
i.set_callback(cb)
print("simmons latin on", flush=True)
while True:
    time.sleep(1)
