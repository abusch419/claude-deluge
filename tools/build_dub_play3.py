import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
sys.path.insert(0, __file__.rsplit("/", 2)[0])
from build_dub_play import data, clip, S16, BAR
from build_dub_play2 import set_clip, chord
from dub_hands import BASE, SKANK, ORGAN, BASS, VOL, ECHO, VERB, LPF

EBASS = """<osc1
				type="sample"
				loopMode="0"
				reversed="0"
				timeStretchEnable="0"
				timeStretchAmount="0">
				<sampleRanges>
					<sampleRange
						rangeTopNote="30"
						fileName="SAMPLES/CLAUDE/EBASS_E.wav"
						transpose="32">
						<zone
							startSamplePos="0"
							endSamplePos="114660" />
					</sampleRange>
					<sampleRange
						rangeTopNote="35"
						fileName="SAMPLES/CLAUDE/EBASS_A.wav"
						transpose="27">
						<zone
							startSamplePos="0"
							endSamplePos="114660" />
					</sampleRange>
					<sampleRange
						rangeTopNote="127"
						fileName="SAMPLES/CLAUDE/EBASS_D.wav"
						transpose="22">
						<zone
							startSamplePos="0"
							endSamplePos="113553" />
					</sampleRange>
				</sampleRanges>
			</osc1>"""

PERC = {13: ("SAMPLES/DRUMS/ConL/Linndrum Conga low.wav", 20118),
        14: ("SAMPLES/DRUMS/ConM/Linndrum Conga medium.wav", 12123),
        15: ("SAMPLES/DRUMS/ConH/Linndrum Conga high.wav", 7723),
        4: ("SAMPLES/DRUMS/Shaker/Linndrum Cabasa.wav", 3481),
        5: ("SAMPLES/Dry Drums/VD_Late_Rim.wav", 65536)}
PERC_BARS = 32
NAMES = {BASS: "Moogv. Plucky Sync", SKANK: "190-CLAVICHORD2", ORGAN: "090 FM Organ"}
BELL_NAME = "056 FM Bell Modulation"
PARAM = {VOL: "volume", ECHO: "delayFeedback", VERB: "reverbAmount", LPF: "lpfFrequency"}


def hexcc(cc):
    return "0x%08X" % (((cc - 64) << 25) & 0xFFFFFFFF)


def perc_part():
    rows = {i: [] for i in PERC}
    add = lambda i, t, ln, v: rows[i].append((t, ln, min(127, int(v * 1.7))))
    for b in range(PERC_BARS):
        t, busy = b * BAR, b >= 16
        add(13, t + 3 * S16, 300, 62)
        add(13, t + 11 * S16, 300, 58)
        add(15, t + 6 * S16, 200, 48)
        add(15, t + 14 * S16, 200, 42)
        if b % 2:
            add(14, t + 15 * S16, 200, 50)
        if b % 2 == 0:
            add(4, t + 10 * S16, 150, 45)
        if busy:
            add(15, t + 2 * S16, 150, 38)
            add(15, t + 9 * S16, 150, 40)
            add(14, t + 7 * S16, 200, 46)
            add(13, t + 13 * S16, 200, 44)
            for st in (2, 6, 10, 14):
                if (b % 2 == 0 and st == 10):
                    continue
                add(4, t + st * S16, 150, 30 if st in (2, 10) else 38)
            if b % 8 == 7:
                add(14, t + 12 * S16, 150, 50)
                add(15, t + 15 * S16, 150, 58)
        if b % 8 in (3, 7):
            add(5, t + 8 * S16, 300, 70)
    return rows


def bass_part():
    stalag = [{0: (33, 3), 6: (40, 2), 8: (33, 3), 12: (36, 1), 14: (38, 2)}, {0: (38, 3), 6: (33, 2), 8: (38, 4)}]
    rock = [{0: (33, 2), 3: (33, 1), 6: (36, 2), 10: (40, 3), 14: (38, 1)}, {0: (38, 2), 3: (38, 1), 6: (41, 2), 10: (45, 2), 13: (43, 2)}]
    turn = {0: (38, 3), 8: (40, 2), 11: (43, 2), 14: (44, 2)}
    rest = {0: (33, 4)}
    bars = []
    for sec in (stalag, rock):
        bars += [sec[0], sec[1]] * 3 + [sec[0], turn]
        bars += [sec[0], sec[1], sec[0], rest, sec[0], sec[1], sec[0], turn]
    rows = {}
    for b, pat in enumerate(bars):
        for st, (n, ln) in pat.items():
            rows.setdefault(n, []).append((b * BAR + st * S16, int(ln * S16 * 0.9), 100))
    return rows, 32 * BAR


def organ_part():
    rows = {}
    for b in range(24):
        if b % 8 == 7:
            continue
        for st in (2, 6, 10, 14):
            for n in chord(b)[1:]:
                rows.setdefault(n, []).append((b * BAR + st * S16, 270, 50))
    return rows, 32 * BAR


def set_params(c, ch):
    for (k, n), v in BASE.items():
        if k == ch and n in PARAM:
            c, hits = re.subn(r'(<soundParams.*?\b%s=")0x[0-9A-F]+"' % PARAM[n], r'\g<1>%s"' % hexcc(v), c, count=1, flags=re.S)
            assert hits, (ch, n)
    return c


def build(src, out):
    x = open(src, encoding="utf-8").read()
    x = re.sub(r'yScrollSongView="-?\d+"', 'yScrollSongView="0"', x)
    tele = re.search(r"<osc1\n.*?</osc1>", open(sys.argv[3], encoding="utf-8").read(), re.S).group(0)
    tele = "\n".join("\t\t" + l if i else l for i, l in enumerate(tele.split("\n")))

    def swap(x, preset, osc, extra=()):
        m = re.search(r'<sound\n\t\t\tpresetName="%s".*?(<osc1\n(?:[^<]*?/>|.*?</osc1>))' % re.escape(preset), x, re.S)
        s = x[:m.start(1)] + osc + x[m.end(1):]
        for a, b in extra:
            s = s.replace(a, b, 1)
        return s

    x = swap(x, NAMES[BASS], EBASS)
    m = re.search(r'<sound\n\t\t\tpresetName="Moogv. Plucky Sync".*?\n\t\t</sound>', x, re.S)
    snd = m.group(0).replace('lpfMode="24dBDrive"', 'lpfMode="24dB"')
    snd = re.sub(r'(<midiKnobs>\n)', r'\1\t\t\t\t<midiKnob channel="13" ccNumber="13"\n\t\t\t\t\trelative="0"\n\t\t\t\t\tcontrolsParam="reverbAmount" />\n', snd, count=1)
    x = x[:m.start()] + snd + x[m.end():]
    x = swap(x, NAMES[SKANK], tele)
    x = re.sub(r'\t\t<sound\n\t\t\tpresetName="%s".*?\n\t\t</sound>\n' % BELL_NAME, "", x, count=1, flags=re.S)
    x = re.sub(r'\t\t<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?\n\t\t</instrumentClip>\n' % BELL_NAME, "", x, count=1, flags=re.S)
    assert BELL_NAME not in x
    x = set_clip(x, NAMES[BASS], *bass_part())
    x = set_clip(x, NAMES[ORGAN], *organ_part())
    for ch, name in NAMES.items():
        a, b, c = clip(x, name)
        x = x[:a] + set_params(c, ch) + x[b:]

    k = re.search(r"<kit\n.*?</kit>", x, re.S)
    kit = k.group(0)
    sounds = list(re.finditer(r"\t\t\t\t<sound\n.*?\n\t\t\t\t</sound>", kit, re.S))
    for i, (path, frames) in PERC.items():
        s = sounds[i].group(0)
        s2 = re.sub(r'(<osc1\n.*?fileName=")[^"]*(">\s*<zone\s*startSamplePos="0"\s*endSamplePos=")\d+', r'\g<1>%s\g<2>%d' % (path, frames), s, count=1, flags=re.S)
        assert s2 != s, i
        kit = kit.replace(s, s2, 1)
    kit = kit.replace('\t\t\t<MIDIInput channel="10" note="36" />\n', "", 1)
    assert "MIDIInput" not in kit[:2000]
    x = x[:k.start()] + kit + x[k.end():]

    a, b, c = clip(x, "000 TR-808")
    length = PERC_BARS * BAR
    c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % length, c, count=1)
    c = c.replace('clipName=""', 'clipName="PERC"', 1)
    assert 'clipName="PERC"' in c
    rows = perc_part()

    def row(m):
        r = re.sub(r'\n\t*(noteDataWithSplitProb|noteDataWithLift|noteData|length)="[^"]*"', "", m.group(0))
        i = int(re.search(r'drumIndex="(\d+)"', r).group(1))
        if rows.get(i):
            r = r.replace("<noteRow", '<noteRow\n\t\t\t\t\tnoteDataWithSplitProb="%s"' % data(rows[i], length), 1)
        return r

    c = re.sub(r'<noteRow\n.*?drumIndex="\d+">', row, c, flags=re.S)
    for i in (13, 14, 15):
        d = re.search(r'drumIndex="%d">\s*<soundParams.*?delayFeedback="(0x[0-9A-F]+)"' % i, c, re.S)
        c = c[:d.start(1)] + hexcc(14) + c[d.end(1):]
    rim = re.search(r'drumIndex="5">\s*<soundParams.*?reverbAmount="(0x[0-9A-F]+)"', c, re.S)
    c = c[:rim.start(1)] + "0x7FFFFFFF" + c[rim.end(1):]
    head = c[:c.index("<noteRows>")]
    kp = re.search(r'reverbAmount="(0x[0-9A-F]+)"', head)
    if kp:
        c = c[:kp.start(1)] + hexcc(70) + c[kp.end(1):]
    x = x[:a] + c + x[b:]
    x = re.sub(r'(<reverb\n\t\troomSize=")\d+', r'\g<1>2040109465', x, count=1)
    assert x.count("EBASS_") == 3 and x.count("Clean Tele") > 30 and x.count("Linndrum Conga") == 3
    open(out, "w", encoding="utf-8").write(x)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
