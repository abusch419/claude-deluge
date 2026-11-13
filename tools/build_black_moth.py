import re, sys
from build_dub_play import data, synth_rows, clip

S16, BAR = 384, 6144
BPM = 92
CHORDS = [[57, 61, 64], [57, 62, 66], [55, 59, 62], [57, 62, 66]]
ROOTS = [33, 38, 31, 38]
LEAD = [(0, 64, 6), (8, 66, 4), (12, 64, 4), (16, 61, 8), (32, 62, 6), (40, 64, 4), (44, 66, 4), (48, 64, 12)]
ARP = [57, 61, 64, 69, 64, 61]


def parts():
    chords, bass, lead, arp = {}, {}, {}, {}
    for i, ch in enumerate(CHORDS):
        for n in ch:
            chords.setdefault(n, []).append((i * 2 * BAR, 2 * BAR - S16, 55))
        t = i * BAR
        r = ROOTS[i]
        for s, ln, n in ((0, 6, r), (8, 3, r), (12, 3, r + 7)):
            bass.setdefault(n, []).append((t + s * S16, ln * S16, 85))
    for s, n, ln in LEAD:
        lead.setdefault(n, []).append((s * S16, ln * S16, 60))
    for i in range(0, 5 * 16, 3):
        if i % 16 in (0, 3, 6, 9, 12):
            arp.setdefault(ARP[(i // 3) % len(ARP)], []).append((i * S16, 2 * S16, 42))
    return {"119 Stars Of The Bin Pad": ("CHORDS", chords, 8 * BAR),
            "054 Ghostly Sines": ("BASS", bass, 4 * BAR),
            "139 Detuned Saw Pad": ("LEAD", lead, 6 * BAR),
            "056 FM Bell Modulation": ("ARP", arp, 5 * BAR)}


def tempo(bpm):
    period = 1722.66 / bpm
    frac = int((period % 1) * 2**32)
    return int(period), frac - 2**32 if frac >= 2**31 else frac


def build(src, out):
    x = open(src, encoding="utf-8").read()
    x = re.sub(r'yScrollSongView="-?\d+"', 'yScrollSongView="0"', x)
    t, f = tempo(BPM)
    x = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % t, x, count=1)
    x = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % f, x, count=1)
    for name, (label, rows, ln) in parts().items():
        a, b, c = clip(x, name)
        assert "<noteRows>" not in c
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % ln, c, count=1)
        if label == "LEAD":
            assert 'delayFeedback="0x30000000"' in c
            c = c.replace('delayFeedback="0x30000000"', 'delayFeedback="0xD2000000"', 1)
        c = c.replace('clipName=""', 'clipName="%s"' % label, 1)
        c = c.replace("</columnControls>", "</columnControls>\n\t\t\t" + synth_rows(rows, ln), 1)
        x = x[:a] + c + x[b:]
    open(out, "w", encoding="utf-8").write(x)
    return x


if __name__ == "__main__":
    assert tempo(100)[0] == 17 and tempo(70)[0] == 24
    x = build(sys.argv[1], sys.argv[2])
    assert x.count("<noteRows>") == 4 and 'yScrollSongView="0"' in x
    for label in ("CHORDS", "BASS", "LEAD", "ARP"):
        assert 'clipName="%s"' % label in x
    print("ok", tempo(BPM))
