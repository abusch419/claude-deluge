import re, sys

LIMIT = 24


def feedback_cc(hexval):
    v = int(hexval, 16)
    v = v - (1 << 32) if v >= 1 << 31 else v
    return (v >> 25) + 64


def check(xml):
    bad = [feedback_cc(h) for h in re.findall(r'delayFeedback="(0x[0-9A-Fa-f]+)"', xml)]
    return [cc for cc in bad if cc > LIMIT]


if __name__ == "__main__":
    assert check('delayFeedback="0x30000000"') == [88] and check('delayFeedback="0xA8000000"') == []
    over = check(open(sys.argv[1]).read())
    print("FAIL echo feedback over %d: %s" % (LIMIT, over) if over else "ok: no echo feedback over %d" % LIMIT)
    sys.exit(1 if over else 0)
