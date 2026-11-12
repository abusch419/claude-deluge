import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import live

B = 6144
L = 32 * B
DRONE = [4, 7, 8, 9]
SINES, NOISE, SAWPAD, LASER, TANPURA = 6, 11, 10, 1, 12


def parts():
    p = {}
    def add(clip, y, pos, ln, vel, prob=None):
        if clip in DRONE:
            return
        vel = round(vel * 0.6)
        n = [pos, ln, vel] + ([prob, 0, 0] if prob else [])
        p.setdefault((clip, y), []).append(n)
    for k, clip in enumerate(DRONE):
        for y in (45, 52):
            add(clip, y, 8 * k * B, 8 * B - 96, 95)
    for bar in range(0, 8, 2):
        for y in (69, 73, 76, 80, 83):
            add(SINES, y, bar * B, 2 * B - 384, 75)
        add(NOISE, 69, bar * B, 2 * B - 384, 70)
    for bar in range(8, 16):
        for y in (57, 61, 64, 67):
            add(SAWPAD, y, bar * B, 700, 85)
            add(SAWPAD, y, bar * B + 2 * 1536, 500, 60, 10)
    for bar in range(16, 24):
        for i, y in enumerate((69, 72, 76, 78)):
            add(LASER, y, bar * B + i * 768 * 2, 600, 70, 15)
    for bar in range(24, 32, 2):
        add(TANPURA, 45, bar * B, 2 * B - 384, 90)
        add(TANPURA, 57, bar * B + 576, 2 * B - 960, 70)
        add(SINES, 73, bar * B, 2 * B - 384, 55)
    return p


def test():
    p = parts()
    for (clip, y), ns in p.items():
        ns.sort()
        for a, b in zip(ns, ns[1:]):
            assert a[0] + a[1] <= b[0], (clip, y)
        assert all(n[0] + n[1] <= L for n in ns)
    assert not any(k[0] in DRONE for k in p)
    print("ok")


def build():
    d = live.connect()
    for clip in DRONE + [SINES, NOISE, SAWPAD, LASER, TANPURA]:
        live.clear_clip(d, clip)
    for (clip, y), ns in sorted(parts().items()):
        live.row(d, clip, y, L, "none")
        live.write(d, clip, y, sorted(ns), False)
    live.save(d, "SONGS/CLAUDE/2026.11.11 Brent Drone Deluge.XML", True)


if __name__ == "__main__":
    test() if "--test" in sys.argv else build()
