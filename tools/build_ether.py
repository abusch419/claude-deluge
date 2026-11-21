import random, re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_dub_play import clip
from build_black_moth import tempo

S16, BEAT, BAR = 384, 1536, 6144
BPM = 72
KEYS = {
    "a": (9, [0, 2, 4, 5, 7, 9, 10], [[57, 61, 64, 71], [54, 57, 61, 64], [50, 57, 62, 66], [55, 59, 62, 66]],
          [45, 42, 38, 43], [69, 71, 73, 74, 76, 78, 79, 81]),
    "fs": (6, [0, 2, 3, 5, 7, 9, 10], [[54, 57, 61, 68], [59, 63, 66, 68], [52, 56, 59, 63], [49, 52, 56, 61]],
           [42, 47, 40, 49], [66, 68, 69, 71, 73, 75, 76, 78]),
}
ROOT, MODE, CHORDS, ROOTS, BELLS = KEYS["a"]


def data(notes, limit):
    notes = sorted(notes)
    for (p, l, *_), (p2, *_) in zip(notes, notes[1:]):
        assert p + l <= p2, notes
    assert all(0 <= n[0] and n[0] + n[1] <= limit for n in notes)
    return "0x" + "".join("%08X%08X%02X40%02X000000" % (p, l, v, pr) for p, l, v, pr in notes)


def rows_xml(rows, limit):
    out = "<noteRows>\n"
    for y in sorted(rows):
        out += '\t\t\t\t<noteRow\n\t\t\t\t\ty="%d"\n\t\t\t\t\tnoteDataWithSplitProb="%s" />\n' % (y, data(rows[y], limit))
    return out + "\t\t\t</noteRows>"


def add(rows, n, p, l, v, pr=20):
    rows.setdefault(n, []).append((p, l, v, pr))


def parts(rnd):
    pulse, pad, drone, bells, hat, ride, toms, pluck = {}, {}, {}, {}, {}, {}, {}, {}
    for bar in range(4):
        r = ROOTS[bar]
        for b in range(4):
            add(pulse, r, bar * BAR + b * BEAT, BEAT // 2, 100 if b == 0 else 80)
    for i, ch in enumerate(CHORDS):
        for n in ch:
            add(pad, n, i * 3 * BAR + BEAT, 3 * BAR - 2 * BEAT, 50)
    add(drone, ROOTS[0], 0, 13 * BAR - S16, 60)
    pos = 0
    while pos < 5 * BAR:
        add(bells, rnd.choice(BELLS), pos, 2 * S16, rnd.randint(35, 60), rnd.choice([6, 8, 10, 12]))
        pos += S16 * rnd.choice([3, 3, 5, 6])
    for s in range(7 * 4):
        sw = 96 if s % 2 else 0
        v = (62, 30, 44, 34)[s % 4]
        add(hat, 57, s * S16 + sw, S16 - sw, v, 20 if s % 4 == 0 else 15 if s % 2 == 0 else 8)
    for s in range(0, 11 * 4, 3):
        add(ride, 57, s * S16, 2 * S16, 40, 7)
    tom_notes = [n for n in (50, 52, 54, 55, 57, 59, 61) if (n - ROOT) % 12 in MODE]
    for s in (6, 7, 22, 30, 31, 38, 46, 47):
        add(toms, rnd.choice(tom_notes), s * S16, S16, rnd.randint(45, 70), rnd.choice([6, 9, 12]))
    for s in range(0, 9 * 4, 2):
        if rnd.random() < 0.5:
            add(pluck, rnd.choice(BELLS) - 12, s * S16, S16, rnd.randint(40, 65), rnd.choice([8, 10, 14]))
    return {"054 Ghostly Sines": ("PULSE", pulse, 4 * BAR),
            "119 Stars Of The Bin Pad": ("PAD", pad, 12 * BAR),
            "DRONE PAD": ("DRONE", drone, 13 * BAR),
            "056 FM Bell Modulation": ("BELLS", bells, 5 * BAR),
            "HAT NOISE": ("HAT", hat, 7 * BEAT),
            "RIDE SIZZLE": ("RIDE", ride, 11 * BEAT),
            "LASER TOMS": ("TOMS", toms, 13 * BEAT),
            "170 Sitar": ("PLUCK", pluck, 9 * BEAT)}


def build(src, out, seed=7):
    x = open(src, encoding="utf-8").read()
    x = re.sub(r'rootNote="\d+"', 'rootNote="%d"' % ROOT, x, count=1)
    x = re.sub(r"<modeNotes>.*?</modeNotes>", "<modeNotes>" + "".join("\n\t\t<modeNote>%d</modeNote>" % m for m in MODE) + "\n\t</modeNotes>", x, count=1, flags=re.S)
    x = re.sub(r'yScrollSongView="-?\d+"', 'yScrollSongView="0"', x)
    t, f = tempo(BPM)
    x = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % t, x, count=1)
    x = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % f, x, count=1)
    for name, (label, rows, ln) in parts(random.Random(seed)).items():
        a, b, c = clip(x, name)
        assert "<noteRows>" not in c
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % ln, c, count=1)
        c = c.replace('clipName=""', 'clipName="%s"' % label, 1)
        c = c.replace("</columnControls>", "</columnControls>\n\t\t\t" + rows_xml(rows, ln), 1)
        x = x[:a] + c + x[b:]
    for name in ("100 Noise Lead", "139 Detuned Saw Pad"):
        a, b, c = clip(x, name)
        x = x[:a] + c.replace('isPlaying="1"', 'isPlaying="0"', 1) + x[b:]
    open(out, "w", encoding="utf-8").write(x)
    return x


if __name__ == "__main__":
    if len(sys.argv) > 3:
        ROOT, MODE, CHORDS, ROOTS, BELLS = KEYS[sys.argv[3]]
    x = build(sys.argv[1], sys.argv[2])
    assert x.count("<noteRows>") == 8
    mode = {int(m) for m in re.findall(r"<modeNote>(\d+)</modeNote>", x)}
    root = int(re.search(r'rootNote="(\d+)"', x).group(1))
    ys = [int(y) for y in re.findall(r'<noteRow\n\t*y="(\d+)"', x)]
    assert all((y - root) % 12 in mode for y in ys), ys
    for label in ("PULSE", "PAD", "DRONE", "BELLS", "HAT", "RIDE", "TOMS", "PLUCK"):
        assert 'clipName="%s"' % label in x
    print("ok", tempo(BPM))
