"""Sand Groove: trancy psych groundwork in E dorian, 118 BPM, from the Logic Band Test song.
usage: build_sand.py template.XML out.XML"""
import re, shutil, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_ether import rows_xml, data
from build_black_moth import tempo
from swap_lead import swap

BPM, S, BAR = 118, 384, 6144
E1, G1, A1, B1, D1, D2 = 28, 31, 33, 35, 26, 38


def k(n):
    return "0x%08X" % (max(-2**31, min(2**31 - 1, round((n - 25) / 25 * 2**31))) & 0xFFFFFFFF)


def add(r, y, s16, l16, v, bar=0):
    r.setdefault(y, []).append((bar * BAR + s16 * S, l16 * S, v, 20))


def bass():
    r = {}
    groove = [(0, E1, 2, 78), (3, E1, 1, 52), (6, E1, 1, 60), (8, E1, 2, 74), (10, G1, 1, 55), (11, A1, 2, 64), (14, E1, 1, 50)]
    turn = [(0, E1, 2, 78), (3, E1, 1, 52), (6, E1, 1, 60), (8, G1, 2, 70), (10, A1, 2, 66), (12, B1, 2, 66), (14, D2, 2, 62)]
    for bar in range(8):
        for s, y, l, v in (turn if bar in (3, 7) else groove):
            add(r, y, s, l, v, bar)
    return r, 8


def clav():
    r = {}
    em7, a = (52, 55, 59, 62), (52, 57, 61)
    for bar in range(4):
        ch = a if bar == 3 else em7
        for s, v in ((2, 58), (6, 52), (7, 34), (10, 58), (14, 52), (15, 34)):
            for y in ch:
                add(r, y, s, 1, v, bar)
    return r, 4


def organ():
    r = {}
    for bar in (0, 2):
        for y in (40, 47, 50, 54):
            add(r, y, 0, 31, 44, bar)
    for y in (45, 52, 57):
        add(r, y, 0, 15, 40, 3)
    return r, 4


def harp():
    seq = [64, 59, 62, 57, 64, 66, 59, 62, 67, 59, 64, 62, 57]
    r = {}
    for i, y in enumerate(seq):
        add(r, y, i, 1, 52 if i % 4 == 0 else 38)
    return r, None


def kit():
    r = {}
    for bar in range(1):
        add(r, 0, 0, 2, 72); add(r, 0, 8, 2, 46)
        add(r, 4, 2, 1, 40); add(r, 4, 3, 1, 30)
    return r, 1


def put(x, name, rws, length, drums=False):
    m = re.search(r'<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(name), x, re.S)
    c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % length, m.group(0), 1)
    if drums:
        def row(rm):
            b = re.sub(r'\n\t*noteDataWithSplitProb="0x[0-9A-F]*"', "", rm.group(0))
            i = int(re.search(r'drumIndex="(\d+)"', b).group(1))
            return b.replace("<noteRow", '<noteRow\n\t\t\t\t\tnoteDataWithSplitProb="%s"' % data(rws[i], length), 1) if i in rws else b
        c = re.sub(r"<noteRow\b.*?</noteRow>", row, c, flags=re.S)
    else:
        c = re.sub(r"<noteRows>.*?</noteRows>", lambda _: rows_xml(rws, length), c, 1, flags=re.S)
    c = re.sub(r'\bvolume="0x[0-9A-F]+"', 'volume="%s"' % k(24 if drums else 26), c, 1)
    return x[:m.start()] + c + x[m.end():]


def build(src, out):
    shutil.copy(src, out)
    swap(out, "000 Rich Saw Bass", "214-SPACEHARP", reverb=k(14))
    x = open(out).read()
    x = re.sub(r'(\b(?!noteData)\w+)="0x([0-9A-F]{8})[0-9A-F]{16,}"', r'\1="0x\2"', x)
    t, f = tempo(BPM)
    x = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % t, x, 1)
    x = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % f, x, 1)
    x = re.sub(r'swingAmount="-?\d+"', 'swingAmount="0"', x, 1)
    x = x.replace("SAMPLES/DRUMS/Shaker/Linndrum Cabasa.wav", "SAMPLES/DRUMS/Shaker/808 Maraca.wav")
    x = re.sub(r'(\bdelay(?:Feedback|Rate)?Amount|delayFeedback)="0x[0-9A-F]{8}"', lambda m: m.group(1) + '="0x80000000"', x)
    for name, part in (("Logic Studio Bass", bass), ("Logic Clav", clav), ("Logic B3 Slow", organ), ("214-SPACEHARP", harp)):
        rws, bars = part()
        x = put(x, name, rws, bars * BAR if bars else 13 * S)
    rws, bars = kit()
    x = put(x, "000 TR-808", rws, bars * BAR, drums=True)
    open(out, "w").write(x)
    import xml.etree.ElementTree as E
    E.parse(out)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
    print("built", sys.argv[2])
