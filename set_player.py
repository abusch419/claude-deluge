import subprocess, time
SONGS = ["01 0Riental Stroll", "02 It Flows", "03 Meditationmay7", "04 Meditationmay6",
         "05 Closer To Myself", "06 Porch", "07 Puddles", "Home With Drums",
         "Idgafaa W Drums", "My Boys New", "Valhala"]

def run(*a):
    r = subprocess.run(["python3", "deluge.py", *a], capture_output=True, text=True)
    return (r.stdout + r.stderr).strip().splitlines()[-1:]

import sys
for s in SONGS[int(sys.argv[1]) if len(sys.argv) > 1 else 0:]:
    print(s, "load:", run("load", f"SONGS/SET/{s}.XML"), flush=True)
    time.sleep(110)
