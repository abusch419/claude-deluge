import sounddevice as sd, numpy as np, queue
ids = {d['name']: i for i, d in enumerate(sd.query_devices())}
qu, mic, out = ids['QU-16 Audio'], ids['MacBook Pro Microphone'], ids['Background Music']
q = queue.Queue(maxsize=8)
def mic_cb(indata, frames, t, status):
    try: q.put_nowait(indata[:, 0].copy())
    except queue.Full: pass
def cb(indata, outdata, frames, t, status):
    try: v = q.get_nowait()
    except queue.Empty: v = np.zeros(frames, np.float32)
    v = v[:frames] if len(v) >= frames else np.pad(v, (0, frames - len(v)))
    oh = (indata[:, 2] + indata[:, 3]) * 0.5
    outdata[:, 0] = np.clip(v + oh + indata[:, 6], -1, 1)
    outdata[:, 1] = np.clip(v + oh + indata[:, 7], -1, 1)
with sd.InputStream(device=mic, samplerate=48000, channels=1, blocksize=1024, latency='high', callback=mic_cb), \
     sd.Stream(device=(qu, out), samplerate=48000, channels=(24, 2), blocksize=1024, latency='high', callback=cb):
    print("Mac mic + overheads + Deluge -> Background Music (Zoom mic)"); sd.sleep(10**9)
