import sys, time, rtmidi

o = rtmidi.MidiOut()
o.open_port(o.get_ports().index("Deluge Port 1"))
bpm, minutes = float(sys.argv[1]), float(sys.argv[2])
tick = 60 / bpm / 24
o.send_message([0xFA])
t, end = time.time(), time.time() + 60 * minutes
try:
    while time.time() < end:
        o.send_message([0xF8])
        t += tick
        time.sleep(max(0, t - time.time()))
finally:
    o.send_message([0xFC])
