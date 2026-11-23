import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_dub_play import clip
from build_ether import rows_xml, add

S16, BAR = 384, 6144
LOW, MID, HIGH = 52, 58, 62


def congas():
    r = {}
    for bar in range(2):
        o = bar * BAR
        for s, n, v, pr in ((4, HIGH, 92, 20), (7, MID, 60, 20), (12, HIGH, 96, 20), (14, LOW, 86, 20), (15, LOW, 70, 20),
                            (0, MID, 30, 14), (2, MID, 26, 12), (8, MID, 30, 14), (10, MID, 26, 12)):
            add(r, n, o + s * S16, S16, v, pr)
    add(r, HIGH, BAR + 11 * S16, S16, 55, 8)
    return r


def cabasa():
    r = {}
    for beat in range(4):
        add(r, 60, (beat * 4 + 2) * S16, S16, 26, 20)
        add(r, 60, (beat * 4 + 3) * S16, S16, 18, 20)
    return r


def woodblock():
    r = {}
    for beat in range(4):
        add(r, 55, beat * 4 * S16, S16, 34, 20)
        add(r, 55, (beat * 4 + 1) * S16, S16, 20, 20)
    return r


def clave():
    r = {}
    for s in (0, 6, 12, 20, 24):
        add(r, 60, s * S16, S16, 22, 20)
    return r


PARTS = {"LASER TOMS": ("WOODBLOCK", woodblock, BAR), "HAT NOISE": ("SHAKER", cabasa, BAR), "RIDE SIZZLE": ("CLAVE", clave, 2 * BAR)}


def build(src, out):
    x = open(src, encoding="utf-8").read()
    for name, (label, fn, ln) in PARTS.items():
        a, b, c = clip(x, name)
        c = re.sub(r"\s*<noteRows>.*?</noteRows>", "", c, flags=re.S)
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % ln, c, count=1)
        c = re.sub(r'clipName="[^"]*"', 'clipName="%s"' % label, c, count=1)
        c = c.replace('isPlaying="0"', 'isPlaying="1"', 1)
        c = c.replace("</columnControls>", "</columnControls>\n\t\t\t" + rows_xml(fn(), ln), 1)
        x = x[:a] + c + x[b:]
    j = x.find('presetName="LASER TOMS"'); k = x.find("</sound>", j)
    x = x[:j] + re.sub(r'fileName="[^"]*"', 'fileName="SAMPLES/DRUMS/Block/R100 Woodblock.wav"', x[j:k]) + x[k:]
    open(out, "w", encoding="utf-8").write(x)
    return x


if __name__ == "__main__":
    x = build(sys.argv[1], sys.argv[2])
    import xml.etree.ElementTree as ET; ET.fromstring(x)
    assert all('clipName="%s"' % l in x for l in ("SHAKER", "CLAVE", "BASS", "WOODBLOCK"))
    print("ok", x.count("<noteRows>"))
