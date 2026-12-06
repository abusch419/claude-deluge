"""10 original spy-thriller songs (white-key modes so the song's C-major scale lock holds), from Spy Theme 1 as template."""
import random, re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_ether import rows_xml
from build_black_moth import tempo

B, Q, E, S = 6144, 1536, 768, 384
L = 4 * B
ROOTS = {"A": 33, "D": 38, "E": 40}           # aeolian / dorian / phrygian on white keys
WHITE = [0, 2, 4, 5, 7, 9, 11]

def snap(p):                                   # nearest white key
    while p % 12 not in WHITE: p -= 1
    return p

def song(n):
    rnd = random.Random(n * 7919)
    root = ROOTS[rnd.choice(list(ROOTS))]
    bpm = rnd.choice([112, 120, 126, 132, 138, 144])
    bass, st, br = {}, {}, {}
    def add(d, p, pos, l, v): d.setdefault(snap(p), []).append((pos, l, v, 20))
    shape = rnd.choice([[0, 0, 3, 0, -2, 0, 7, 0], [0, 7, 0, 5, 0, 3, 0, -2], [0, 0, 1, 0, 0, 0, 1, 3], [0, 12, 0, 10, 0, 7, 5, 3]])
    for bar in range(4):
        shift = [0, 0, rnd.choice([0, 5, -2]), rnd.choice([0, 3, 7])][bar]
        for i, iv in enumerate(shape):
            add(bass, root + shift + iv, bar * B + i * E, int(E * 0.8), 80 if i % 2 == 0 else 62)
    prog = rnd.choice([[0, 0, -4, -5], [0, 3, -2, 0], [0, -2, -4, -5], [0, 5, 3, 1]])
    for bar, d in enumerate(prog):
        base = root + 12 + d
        for iv in (0, 3, 7, 14):
            add(st, base + iv, bar * B, B - 96, 56)
    stab_at = rnd.choice([3 * Q + E, 2 * Q + E, Q + E])
    for bar in range(4):
        for iv in (12, 15, 19):
            add(br, root + 12 + prog[bar] + iv, bar * B + stab_at, E - 96, 78)
    line = [rnd.choice([0, 1, 3, 5, 7, -2]) for _ in range(4)]
    for i, iv in enumerate(line):
        add(br, root + 24 + iv, 2 * B + i * Q, Q - 192, 74)
    for d in (bass, st, br):                   # drop overlaps from snapping
        for p in d:
            out, end = [], -1
            for nt in sorted(d[p]):
                if nt[0] >= end: out.append(nt); end = nt[0] + nt[1]
            d[p] = out
    return bpm, {"005 Sweet Mono Bass": bass, "130 Dark Strings": st, "051 FM Rich Brass": br}

def build(tpl, n):
    x = tpl
    bpm, parts = song(n)
    t, f = tempo(bpm)
    x = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % t, x, 1)
    x = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % f, x, 1)
    for name, rows in parts.items():
        m = re.search(r'<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(name), x, re.S)
        c = m.group(0)
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % L, c, 1)
        c = re.sub(r"<noteRows>.*?</noteRows>", lambda _: rows_xml(rows, L), c, 1, flags=re.S)
        x = x[:m.start()] + c + x[m.end():]
    return bpm, x

if __name__ == "__main__":
    tpl = open(sys.argv[1]).read()
    for n in range(1, 11):
        bpm, x = build(tpl, n)
        open("songs/2026.12.06 Spy Set %d.XML" % n, "w").write(x); print(n, bpm)
