import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_dub_play import data, clip

S16, BAR = 384, 6144
DONOR = __file__.rsplit("/", 2)[0] + "/songs/2026.11.12 Dub Machine Play 6.XML"
VD = "SAMPLES/Dry Drums/VD_Late_%s.wav"
SWAP = {"808 Kick": "Kick", "808 Snare": "Snare", "808 Closed hihat": "HH", "808 Open hihat": "HH Open",
        "808 Cymbal": "Cym Medium", "808 Tom low": "Tom 3", "808 Tom medium": "Tom 2", "808 Tom high": "Tom 1"}
KNOBS = [(15, "oscAVolume"), (7, "lpfFrequency"), (8, "volumePostFX"), (13, "reverbAmount"), (14, "delayFeedback")]
KICK, SNARE, HAT, RIM, CYM, TOML, TOMM, TOMH = 0, 1, 2, 5, 8, 10, 11, 12


def part(bars):
    p = {}
    add = lambda i, t, v: p.setdefault(i, []).append((t, 96, v))
    for b in range(bars):
        t = b * BAR
        add(KICK, t, 90)
        add(KICK, t + 10 * S16, 60)
        add(RIM if b % 4 < 3 else SNARE, t + 8 * S16, 70)
        for i in range(0, 16, 2):
            add(HAT, t + i * S16, 45 if i % 4 else 60)
        if b % 8 == 7:
            for i, d in zip((12, 13, 14, 15), (TOMH, TOMM, TOMM, TOML)):
                add(d, t + i * S16, 75)
    add(CYM, 0, 70)
    return p


def add_kit(x, bars):
    d = open(DONOR, encoding="utf-8").read()
    i = d.find("<kit\n"); kit = d[i:d.find("</kit>", i) + 6]
    for old, new in SWAP.items():
        kit = kit.replace("SAMPLES/DRUMS/%s/%s.wav" % ({"808 Kick": "Kick", "808 Snare": "Snare", "808 Closed hihat": "HatC", "808 Open hihat": "HatO", "808 Cymbal": "Crash", "808 Tom low": "TomL", "808 Tom medium": "TomM", "808 Tom high": "TomH"}[old], old), VD % new)
    assert kit.count("VD_Late_") == 9, kit.count("VD_Late_")
    kit = re.sub(r'(fileName="SAMPLES/Dry Drums/VD_Late_(?!Rim)[^"]*">\s*<zone\s*startSamplePos="0"\s*endSamplePos=")\d+', r"\g<1>65536", kit)
    _, _, c = clip(d, "000 TR-808")
    c = c.replace('clipName="PERC"', 'clipName="DRUMS"', 1)
    assert c.count('volume="0x3504F334"') == 1
    c = c.replace('volume="0x3504F334"', 'volume="0x48000000"')
    c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % (bars * BAR), c, count=1)
    hits = {}

    def row(m):
        r = re.sub(r'\n\t*(noteDataWithSplitProb|noteDataWithLift|noteData|length)="[^"]*"', "", m.group(0))
        n = int(re.search(r'drumIndex="(\d+)"', r).group(1))
        if hits.get(n):
            r = r.replace("<noteRow", '<noteRow\n\t\t\t\t\tnoteDataWithSplitProb="%s"' % data(hits[n], bars * BAR), 1)
        return r
    c = re.sub(r"<noteRow\n.*?drumIndex=\"\d+\"", row, c, flags=re.S)
    kit = kit.replace('filterRoute="H2L">', 'filterRoute="H2L">\n\t\t\t<MIDIInput channel="10" note="36" />', 1)
    assert "<kit\n" not in x
    i = x.find('presetName="170 Sitar"'); j = x.find("</modKnobs>", i) + len("</modKnobs>")
    knobs = "".join('\n\t\t\t\t<midiKnob channel="8" ccNumber="%d"\n\t\t\t\t\trelative="0"\n\t\t\t\t\tcontrolsParam="%s" />' % kv for kv in KNOBS)
    x = x[:j] + "\n\t\t\t<midiKnobs>" + knobs + "\n\t\t\t</midiKnobs>" + x[j:]
    a, b, t = clip(x, "170 Sitar")
    assert t.count('lpfFrequency="0x7FFFFFFF"') == 1
    x = x[:a] + t.replace('lpfFrequency="0x7FFFFFFF"', 'lpfFrequency="0x20000000"') + x[b:]
    x = x.replace("\t</instruments>", "\t\t" + kit + "\n\t</instruments>", 1)
    x = x.replace("\t</sessionClips>", "\t\t" + c + "\n\t</sessionClips>", 1)
    return x


if __name__ == "__main__":
    x = add_kit(open(sys.argv[1], encoding="utf-8").read(), 16)
    assert x.count("<kit\n") == 1 and 'clipName="DRUMS"' in x and "808 Kick" not in x
    open(sys.argv[2], "w", encoding="utf-8").write(x)
    print("ok")
