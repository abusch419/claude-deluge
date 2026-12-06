import sounddevice as sd, numpy as np
ids={d['name']:i for i,d in enumerate(sd.query_devices())}
bh,qu=ids['BlackHole 2ch'],ids['QU-16 Audio']
def cb(indata,outdata,frames,t,status):
    outdata[:]=0; outdata[:,16:18]=indata
with sd.Stream(device=(bh,qu),samplerate=48000,channels=(2,22),callback=cb,latency='high',blocksize=1024):
    print("Zoom -> QU-16 USB 17-18 (ST1). Ctrl-C to stop."); sd.sleep(10**9)
