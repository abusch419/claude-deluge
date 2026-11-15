import re, sys

LIMIT = 24


def feedback_cc(hexval):
    v = int(hexval, 16)
    v = v - (1 << 32) if v >= 1 << 31 else v
    return (v >> 25) + 64


def check(xml):
    bad = [feedback_cc(h) for h in re.findall(r'delayFeedback="(0x[0-9A-Fa-f]+)"', xml)]
    return [cc for cc in bad if cc > LIMIT]


def hot_tracks(xml, limit=40):
    hot = []
    for m in re.finditer(r'<instrumentClip\b[^>]*?instrumentPresetName="([^"]+)"', xml):
        clip = xml[m.start():xml.find("</instrumentClip>", m.start())]
        sp = re.search(r'<soundParams\b[^>]*?\svolume="(0x[0-9A-Fa-f]+)"', clip)
        if sp and round(feedback_cc(sp.group(1)) * 50 / 128) > limit:
            hot.append(m.group(1))
    return hot


if __name__ == "__main__":
    assert check('delayFeedback="0x30000000"') == [88] and check('delayFeedback="0xA8000000"') == []
    xml = open(sys.argv[1]).read()
    over = check(xml)
    for name in hot_tracks(xml):
        print("WARN track volume over 40 of 50 (chords on it may clip):", name)
    print("FAIL echo feedback over %d: %s" % (LIMIT, over) if over else "ok: no echo feedback over %d" % LIMIT)
    sys.exit(1 if over else 0)
