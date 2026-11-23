import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_dub_play import clip
from build_ether import rows_xml, add

BEAT, BAR = 1536, 6144
PAD = [[52, 55, 59, 62, 66], [57, 61, 64, 66, 69]]
LEAD = [(71, 0, 2), (69, 2, 1), (66, 3, 5), (64, 8, 4), (67, 12, 1), (66, 13, 1), (64, 14, 2)]


def build(src, out):
    x = open(src, encoding="utf-8").read()
    pad, lead = {}, {}
    for i, ch in enumerate(PAD):
        for n in ch:
            add(pad, n, i * 2 * BAR, 2 * BAR - 64, 45)
    for n, beat, ln in LEAD:
        add(lead, n, beat * BEAT, ln * BEAT - 64, 70)
    for name, rows in (("119 Stars Of The Bin Pad", pad), ("Mt Wahm!", lead)):
        a, b, c = clip(x, name)
        assert "<noteRows>" not in c
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % (4 * BAR), c, count=1)
        c = c.replace("</columnControls>", "</columnControls>\n\t\t\t" + rows_xml(rows, 4 * BAR), 1)
        c = re.sub(r'yScroll="-?\d+"', 'yScroll="%d"' % (min(rows) - 4), c, count=1)
        x = x[:a] + c + x[b:]
    a, b, c = clip(x, "215-FUNK")
    x = x[:a] + c.replace('isPlaying="1"', 'isPlaying="0"', 1) + x[b:]
    open(out, "w", encoding="utf-8").write(x)
    return x


if __name__ == "__main__":
    x = build(sys.argv[1], sys.argv[2])
    a, b, c = clip(x, "215-FUNK")
    assert 'isPlaying="0"' in c
    for n in ("119 Stars Of The Bin Pad", "Mt Wahm!"):
        assert "<noteRows>" in clip(x, n)[2]
    print("ok")
