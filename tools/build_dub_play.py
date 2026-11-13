import re, sys

S16, BAR, LEN = 384, 6144, 12288
CHORDS = [[57, 60, 64], [57, 62, 65]]
BASS = [{0: (33, 3), 6: (40, 2), 8: (33, 3), 12: (36, 1), 14: (38, 2)},
        {0: (38, 3), 6: (33, 2), 8: (38, 4)}]


def data(notes, limit=LEN):
    notes = sorted(notes)
    for (p, l, _), (p2, _, _) in zip(notes, notes[1:]):
        assert p + l <= p2, notes
    assert all(0 <= p and p + l <= limit for p, l, _ in notes)
    return "0x" + "".join("%08X%08X%02X4014000000" % n for n in notes)


def synth_rows(rows, limit=LEN):
    out = "<noteRows>\n"
    for y in sorted(rows):
        out += '\t\t\t\t<noteRow\n\t\t\t\t\ty="%d"\n\t\t\t\t\tnoteDataWithSplitProb="%s" />\n' % (y, data(rows[y], limit))
    return out + "\t\t\t</noteRows>"


def parts():
    bass, skank, organ = {}, {}, {}
    for bar in range(2):
        t = bar * BAR
        for s, (n, ln) in BASS[bar].items():
            bass.setdefault(n, []).append((t + s * S16, int(ln * S16 * 0.9), 100))
        for s in (4, 12):
            for n in CHORDS[bar]:
                skank.setdefault(n, []).append((t + s * S16, 230, 75))
        for s in (2, 6, 10, 14):
            for n in CHORDS[bar][1:]:
                organ.setdefault(n, []).append((t + s * S16, 270, 50))
    drums = {0: [], 5: [], 2: []}
    for bar in range(2):
        t = bar * BAR
        drums[0].append((t + 8 * S16, 192, 90))
        drums[5].append((t + 8 * S16, 192, 80))
        drums[2] += [(t + i * 2 * S16, 96, 40 if i % 2 else 55) for i in range(8)]
    return bass, skank, organ, drums


def clip(x, name):
    m = re.search(r'<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(name), x, re.S)
    return m.start(), m.end(), m.group(0)


def build(src, out):
    x = open(src, encoding="utf-8").read()
    x = re.sub(r'yScrollSongView="-?\d+"', 'yScrollSongView="0"', x)
    bass, skank, organ, drums = parts()
    for name, rows in (("Moogv. Plucky Sync", bass), ("190-CLAVICHORD2", skank), ("090 FM Organ", organ)):
        a, b, c = clip(x, name)
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % LEN, c, count=1)
        c = re.sub(r"<noteRows>.*?</noteRows>", lambda _: synth_rows(rows), c, count=1, flags=re.S)
        if name == "190-CLAVICHORD2":
            c = c.replace('delayFeedback="0xC0000000"', 'delayFeedback="0xAC000000"', 1)
            assert "0xAC000000" in c
        x = x[:a] + c + x[b:]
    a, b, c = clip(x, "000 TR-808")
    c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % LEN, c, count=1)

    def row(m):
        r = re.sub(r'\n\t*(noteDataWithSplitProb|noteDataWithLift|noteData|length)="[^"]*"', "", m.group(0))
        i = int(re.search(r'drumIndex="(\d+)"', r).group(1))
        if drums.get(i):
            r = r.replace("<noteRow", '<noteRow\n\t\t\t\t\tnoteDataWithSplitProb="%s"' % data(drums[i]), 1)
        return r

    c = re.sub(r"<noteRow\n.*?drumIndex=\"\d+\">", row, c, flags=re.S)
    x = x[:a] + c + x[b:]
    open(out, "w", encoding="utf-8").write(x)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
