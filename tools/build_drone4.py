import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_drone3 import EDITS, edit_clip, TANPURA

KEEP = ["139 Detuned Saw Pad", "100 Noise Lead", "170 Sitar"]


def build(src, out):
    x = open(src, encoding="utf-8").read()
    for name in KEEP:
        e = dict(EDITS[name])
        if name == "170 Sitar":
            e["volume"] = "0x50000000"
        m = re.search(r'\t\t<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(name), x, re.S)
        x = x[:m.start()] + edit_clip(m.group(0), e) + x[m.end():]
    osc = TANPURA.replace("TANPURA_A.wav", "TANPURA_LOW.wav").replace('"529200"', '"882000"', 1).replace('endLoopPos="529200"', 'endLoopPos="868770"').replace('startLoopPos="0"', 'startLoopPos="13230"')
    m = re.search(r'<sound\n\t\t\tpresetName="170 Sitar".*?(<osc1\n.*?</osc1>)', x, re.S)
    x = x[:m.start(1)] + osc + x[m.end(1):]
    assert x.count("TANPURA_LOW") == 1
    open(out, "w", encoding="utf-8").write(x)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
