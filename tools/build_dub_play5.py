import re
import sys

SRC = "songs/2026.11.12 Dub Machine Play 4.XML"
OUT = "songs/2026.11.12 Dub Machine Play 5.XML"
BAR, BEAT, LEN = 6144, 1536, 196608
SKANK_LEN = 36864
NOTE = 28
TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 34


def cc(v):
    return ((v - 64) << 25) & 0xFFFFFFFF


def auto(base, nodes):
    s = "0x%08X" % cc(base)
    for pos, v, interp in sorted(nodes):
        assert 0 <= pos < LEN
        s += "%08X%08X" % (cc(v), pos | (1 << 31 if interp else 0))
    return s


def ramp(start, top, hold, fall, back):
    return [(start, top, False), (start + hold, top, False), (start + hold + fall, back, True)]


def skank_echo():
    n = []
    for bar in range(32):
        b = bar * BAR
        if 24 <= bar < 28:
            n += [(b, 24, False)] if bar == 24 else []
            continue
        if bar == 28:
            n += [(b, 8, False)]
        if bar % 8 == 7:
            n += ramp(b + 3 * BEAT, TOP, BEAT, 4 * BEAT, 8)
        elif bar % 2 == 1:
            n += ramp(b + 3 * BEAT, TOP, BEAT // 2, 3 * BEAT, 8)
    out, last = [], -1
    for p, v, i in sorted(n):
        if p >= LEN or p <= last:
            continue
        out.append((p, v, i))
        last = p
    return out


def verb(echo):
    return [(p, 100 if v > 20 else 20, i) for p, v, i in echo]


DOTTED8 = 1152


def throws(echo):
    out, prev = [], None
    for p, v, i in echo:
        if v == TOP and not i and prev != TOP:
            out.append((p, 6 if (p // BAR) % 8 == 7 else 4))
        prev = v
    return out


def tile(data, thr):
    h = data[2:]
    notes = [h[i:i + NOTE] for i in range(0, len(h), NOTE)]
    out = {}
    for k in range(LEN // SKANK_LEN + 1):
        for e in notes:
            p = int(e[:8], 16) + k * SKANK_LEN
            if p < LEN:
                out[p] = e[8:]
    for t, reps in thr:
        if t not in out:
            continue
        e = out[t]
        for k in range(1, reps + 1):
            q = t + k * DOTTED8
            if q >= LEN or any(abs(q - o) < 300 for o in out):
                continue
            vel = max(8, int(int(e[8:10], 16) * 0.62 ** k))
            out[q] = e[:8] + "%02X" % vel + e[10:]
    return "0x" + "".join("%08X" % p + out[p] for p in sorted(out))


def clip_span(x, name):
    s = x.index("<sessionClips")
    a = x.rindex("<instrumentClip", 0, x.index('instrumentPresetName="%s"' % name, s))
    return a, x.index("</instrumentClip>", a)


def set_attr(c, attr, val):
    c2, n = re.subn(r'(\n\t*%s=")[^"]*(")' % attr, lambda m: m.group(1) + val + m.group(2), c, count=1)
    assert n == 1, attr
    return c2


def build():
    x = open(SRC, encoding="utf-8").read()
    echo = skank_echo()

    a, b = clip_span(x, "190-CLAVICHORD2")
    c = x[a:b]
    c = re.sub(r'(\n\t\t\tlength=")\d+(")', r"\g<1>%d\2" % LEN, c, count=1)
    c = re.sub(r'noteDataWithSplitProb="(0x[0-9A-F]+)"', lambda m: 'noteDataWithSplitProb="%s"' % tile(m.group(1), throws(echo)), c)
    c = set_attr(c, "delayFeedback", auto(8, echo))
    c = set_attr(c, "reverbAmount", auto(20, verb(echo)))
    x = x[:a] + c + x[b:]

    a, b = clip_span(x, "090 FM Organ")
    c = set_attr(x[a:b], "delayFeedback", auto(6, [(p, min(v, TOP - 4), i) for p, v, i in echo]))
    x = x[:a] + c + x[b:]

    a, b = clip_span(x, "Moogv. Plucky Sync")
    c = x[a:b]
    vol = re.search(r'\n\t*volume="(0x[0-9A-F]{8})', c).group(1)
    base = int(vol, 16)
    s = vol
    for bar in (7, 15, 23):
        s += "%08X%08X" % (0x80000000, bar * BAR + 2 * BEAT) + "%08X%08X" % (base, (bar + 1) * BAR)
    c = set_attr(c, "volume", s)
    x = x[:a] + c + x[b:]

    a, b = clip_span(x, "000 TR-808")
    c = x[a:b]
    k = c.index("<kitParams")
    kp_end = c.index("</kitParams>", k)
    kp = c[k:kp_end]
    kp = re.sub(r'(<delay\s+rate="[^"]*"\s+feedback=")[^"]*(")', lambda m: m.group(1) + auto(8, [(p + BEAT, v, i) for p, v, i in echo if p + BEAT < LEN]) + m.group(2), kp, count=1)
    kvol = re.search(r'\n\t*volume="(0x[0-9A-F]{8})', kp).group(1)
    kp = set_attr(kp, "volume", kvol + "%08X%08X" % (0x80000000, 24 * BAR) + "%08X%08X" % (int(kvol, 16), 28 * BAR))
    c = c[:k] + kp + c[kp_end:]
    x = x[:a] + c + x[b:]

    x = re.sub(r'(<songParams.*?<delay\s+rate="[^"]*"\s+feedback=")[^"]*(")', r"\g<1>0x80000000\2", x, count=1, flags=re.S)
    open(OUT, "w", encoding="utf-8").write(x)
    return echo


if __name__ == "__main__":
    e = build()
    assert all(v <= TOP for _, v, _ in e)
    tops = [p for p, v, _ in e if v >= TOP]
    print("skank echo nodes", len(e), "throw starts", len(tops) // 2, "->", OUT)
