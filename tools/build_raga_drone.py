import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_dub_play import synth_rows, clip
from build_black_moth import tempo, BAR

BPM = 70
BARS = 16
SAMPLE = "SAMPLES/CLAUDE/BRENT_TANPURA_A.wav"
FRAMES = 60 * 44100


def build(src, out):
    x = open(src, encoding="utf-8").read()
    x = re.sub(r'yScrollSongView="-?\d+"', 'yScrollSongView="0"', x)
    t, f = tempo(BPM)
    x = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % t, x, count=1)
    x = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % f, x, count=1)
    old = re.search(r'<sound\n\t\t\tpresetName="170 Sitar".*?(<osc1\n.*?</osc1>)', x, re.S)
    osc = ('<osc1\n\t\t\t\ttype="sample"\n\t\t\t\tloopMode="0"\n\t\t\t\treversed="0"\n\t\t\t\ttimeStretchEnable="0"\n\t\t\t\ttimeStretchAmount="0">\n'
           '\t\t\t\t<sampleRanges>\n\t\t\t\t\t<sampleRange\n\t\t\t\t\t\trangeTopNote="127"\n\t\t\t\t\t\tfileName="%s"\n\t\t\t\t\t\ttranspose="0">\n'
           '\t\t\t\t\t\t<zone\n\t\t\t\t\t\t\tstartSamplePos="0"\n\t\t\t\t\t\t\tendSamplePos="%d" />\n\t\t\t\t\t</sampleRange>\n\t\t\t\t</sampleRanges>\n\t\t\t</osc1>') % (SAMPLE, FRAMES)
    x = x[:old.start(1)] + osc + x[old.end(1):]
    ln = BARS * BAR
    parts = {"170 Sitar": ("TANPURA", {60: [(0, ln - 96, 100)]})}
    for name, (label, rows) in parts.items():
        a, b, c = clip(x, name)
        c = re.sub(r"\n\t*<noteRows>.*?</noteRows>", "", c, flags=re.S)
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % ln, c, count=1)
        c = c.replace('clipName=""', 'clipName="%s"' % label, 1)
        assert c.count('release="0x20000000"') == 1
        c = c.replace('release="0x20000000"', 'release="0xC0000000"')
        c = c.replace("</columnControls>", "</columnControls>\n\t\t\t" + synth_rows(rows, ln), 1)
        x = x[:a] + c + x[b:]
    open(out, "w", encoding="utf-8").write(x)
    return x


if __name__ == "__main__":
    x = build(sys.argv[1], sys.argv[2])
    assert x.count(SAMPLE) == 1 and "TANPURA_LOW" not in x
    assert 'clipName="TANPURA"' in x and x.count("<noteRows>") == 1
    print("ok", tempo(BPM))
