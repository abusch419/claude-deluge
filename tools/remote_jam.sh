#!/bin/zsh
# Remote jam over Zoom: guest in Alex's headphones, no feedback loop.
cd "$(dirname "$0")/.."
pkill -f guard.py; pkill -f zoom_to_phones
python3 - <<'PY'
import sys; sys.argv=["x","noop"]
exec(open("phones.py").read().split("cmd = sys.argv[1]")[0])
nrpn(0x40,0x17,0x00,0x07)   # ST1 fader -inf: guest never on the main speakers
nrpn(0x40,0x55,0x01,0x04)   # ST1 send pre-fader
mute(0x40,False)
send("logic",0x00)          # start silent, raise after measuring
PY
nohup python3 tools/zoom_to_phones.py > /tmp/zoom_to_phones.log 2>&1 &
sleep 2
for v in 40 4C; do
  python3 phones.py set logic $v >/dev/null
  python3 -c "
import sounddevice as sd,numpy as np
i=[k for k,d in enumerate(sd.query_devices()) if d['name']=='QU-16 Audio'][0]
q=sd.rec(48000*2,48000,channels=24,device=i);sd.wait()
p=20*np.log10(abs(q[:,22]).max()+1e-9);print('guest send $v -> phones peak',round(p,1))
import sys; sys.exit(1 if p>-12 else 0)" || { python3 phones.py set logic 40; echo "too hot, held at 40"; break; }
done
pgrep -f zoom_to_phones >/dev/null && echo "bridge up"
