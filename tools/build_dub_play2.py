import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_dub_play import data, synth_rows, clip, S16, BAR

AM, DM = [57, 60, 64], [57, 62, 65]
BELL = "056 FM Bell Modulation"


def chord(bar):
    return AM if bar % 2 == 0 else DM


def bass_part():
    a = {0: (33, 3), 6: (40, 2), 8: (33, 3), 12: (36, 1), 14: (38, 2)}
    d = {0: (38, 3), 6: (33, 2), 8: (38, 4)}
    a_pop = {0: (33, 3), 6: (45, 1), 8: (33, 3), 12: (36, 1), 14: (38, 2)}
    turn = {0: (38, 3), 8: (40, 2), 11: (43, 2), 14: (44, 2)}
    rest = {0: (38, 4)}
    bars = [a, d, a, d, a_pop, d, a, turn, a, d, a, rest, a_pop, d, a, turn]
    rows = {}
    for b, pat in enumerate(bars):
        for s, (n, ln) in pat.items():
            rows.setdefault(n, []).append((b * BAR + s * S16, int(ln * S16 * 0.9), 100))
    return rows, 16 * BAR


def skank_part():
    rows = {}
    for b in range(6):
        steps = (4, 12) if b < 5 else (4,)
        for s in steps:
            for n in chord(b):
                rows.setdefault(n, []).append((b * BAR + s * S16, 200, 100 if b < 5 else 110))
    return rows, 6 * BAR


def organ_part():
    rows = {}
    for b in range(6):
        for s in (2, 6, 10, 14):
            for n in chord(b)[1:]:
                rows.setdefault(n, []).append((b * BAR + s * S16, 270, 50))
    return rows, 10 * BAR


def bell_part():
    line = [(1, 8, 69, 6), (3, 12, 67, 4), (4, 0, 64, 10), (8, 4, 72, 4), (8, 10, 69, 6), (10, 8, 67, 4), (11, 0, 64, 12)]
    rows = {}
    for b, s, n, ln in line:
        rows.setdefault(n, []).append((b * BAR + s * S16, ln * S16, 60))
    return rows, 14 * BAR


def knobs(ch, pairs, indent="\t\t\t"):
    return indent + "<midiKnobs>\n" + "".join(
        '%s\t<midiKnob channel="%d" ccNumber="%d"\n%s\t\trelative="0"\n%s\t\tcontrolsParam="%s" />\n' % (indent, ch, cc, indent, indent, p)
        for cc, p in pairs) + indent + "</midiKnobs>\n"


def add_knobs(x, preset, ch, pairs):
    m = re.search(r'<sound\n\t\t\tpresetName="%s".*?</modKnobs>\n' % re.escape(preset), x, re.S)
    assert "<midiKnobs>" not in m.group(0)
    return x[:m.end()] + knobs(ch, pairs) + x[m.end():]


def set_clip(x, name, rows, length, _=None):
    a, b, c = clip(x, name)
    c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % length, c, count=1)
    if "<noteRows>" not in c:
        c = c.replace("\n\t\t</instrumentClip>", "\n\t\t\t<noteRows>\n\t\t\t</noteRows>\n\t\t</instrumentClip>", 1)
    c = re.sub(r"<noteRows>.*?</noteRows>", lambda _: synth_rows(rows, length), c, count=1, flags=re.S)
    assert c.count("noteDataWithSplitProb") == len(rows), name
    return x[:a] + c + x[b:]


def build(src, bell_src, out):
    x = open(src, encoding="utf-8").read()
    x = re.sub(r'yScrollSongView="-?\d+"', 'yScrollSongView="0"', x)
    y = open(bell_src, encoding="utf-8").read()
    snd = re.search(r'\t\t<sound\n\t\t\tpresetName="%s".*?\n\t\t</sound>\n' % re.escape(BELL), y, re.S).group(0)
    clp = re.search(r'\t\t<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?\n\t\t</instrumentClip>\n' % re.escape(BELL), y, re.S).group(0)
    assert 'inputMidiChannel="7"' in snd and 'inputMidiChannel="7"' not in x
    x = x.replace("\t</instruments>", snd + "\t</instruments>", 1)
    x = x.replace("\t</sessionClips>", clp + "\t</sessionClips>", 1)
    for name, (rows, length) in (("Moogv. Plucky Sync", bass_part()), ("190-CLAVICHORD2", skank_part()),
                                 ("090 FM Organ", organ_part()), (BELL, bell_part())):
        x = set_clip(x, name, rows, length, name)
    a, b, c = clip(x, "000 TR-808")
    c = re.sub(r'\n\t*noteDataWithSplitProb="[^"]*"', "", c)
    x = x[:a] + c + x[b:]
    for name, vol in (("Moogv. Plucky Sync", "0x50000000"), ("090 FM Organ", "0xD8000000")):
        a2, b2, c2 = clip(x, name)
        c3 = re.sub(r'(<soundParams.*?\bvolume=")0x[0-9A-F]+"', r'\g<1>%s"' % vol, c2, count=1, flags=re.S)
        assert c3 != c2, name
        x = x[:a2] + c3 + x[b2:]
    x = add_knobs(x, "090 FM Organ", 14, [(8, "volumePostFX"), (14, "delayFeedback"), (13, "reverbAmount")])
    x = add_knobs(x, BELL, 7, [(14, "delayFeedback"), (13, "reverbAmount")])
    m = re.search(r'(<sound\n\t\t\tpresetName="Moogv. Plucky Sync".*?<midiKnobs>\n)', x, re.S)
    x = x[:m.end()] + "".join('\t\t\t\t<midiKnob channel="13" ccNumber="%d"\n\t\t\t\t\trelative="0"\n\t\t\t\t\tcontrolsParam="%s" />\n' % k for k in ((8, "volumePostFX"), (7, "lpfFrequency"))) + x[m.end():]
    m = re.search(r'(<sound\n\t\t\tpresetName="190-CLAVICHORD2".*?<midiKnobs>\n)', x, re.S)
    x = x[:m.end()] + '\t\t\t\t<midiKnob channel="12" ccNumber="8"\n\t\t\t\t\trelative="0"\n\t\t\t\t\tcontrolsParam="volumePostFX" />\n' + x[m.end():]
    open(out, "w", encoding="utf-8").write(x)


if __name__ == "__main__":
    build(*sys.argv[1:4])
