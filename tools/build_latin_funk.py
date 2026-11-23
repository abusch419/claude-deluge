import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_dub_play import clip
from build_ether import rows_xml, add

S16, BAR = 384, 6144
ROOTS = [40, 40, 45, 45]
LINES = [
    {0: (0, 112, .5), 3: (0, 55, .3), 4: (12, 100, .4), 6: (10, 92, .4), 7: (0, 50, .3), 10: (7, 96, .5), 11: (0, 66, .3), 12: (12, 106, .4), 14: (10, 84, .4), 15: (9, 70, .3)},
    {0: (0, 112, .6), 2: (0, 58, .3), 3: (12, 98, .3), 6: (0, 90, .4), 8: (7, 80, .3), 9: (10, 96, .4), 11: (12, 104, .3), 13: (0, 60, .3), 14: (3, 88, .5)},
]
KNOBS = {"lpfResonance": 20, "lpfFrequency": 45, "portamento": 20}


def hexparam(cc):
    return "0x%08X" % ((int(cc / 127 * 2**32) - 2**31) & 0xFFFFFFFF)


def bass():
    rows = {}
    for bar in range(8):
        line = LINES[bar // 4]
        for s, (iv, v, g) in line.items():
            prob = 20 if v >= 80 else 12
            add(rows, ROOTS[bar % 4] + iv, bar * BAR + s * S16, max(S16 // 2, int(g * 2 * S16)), int(v * 0.55), prob)
    return rows


def build(src, out):
    x = open(src, encoding="utf-8").read()
    a, b, c = clip(x, "Moogv. Plucky Sync")
    assert "<noteRows>" not in c
    c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % (8 * BAR), c, count=1)
    c = c.replace('clipName=""', 'clipName="BASS"', 1)
    for k, v in KNOBS.items():
        c = re.sub(r'(\b%s=")0x[0-9A-F]+"' % k, r'\g<1>%s"' % hexparam(v), c, count=1)
    c = re.sub(r'isPlaying="0"', 'isPlaying="1"', c, count=1)
    c = c.replace("</columnControls>", "</columnControls>\n\t\t\t" + rows_xml(bass(), 8 * BAR), 1)
    x = x[:a] + c + x[b:]
    open(out, "w", encoding="utf-8").write(x)
    return x


if __name__ == "__main__":
    x = build(sys.argv[1], sys.argv[2])
    assert x.count("<noteRows>") == 1 and 'clipName="BASS"' in x
    import xml.etree.ElementTree as ET; ET.fromstring(x)
    print("ok")
