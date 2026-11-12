import re, sys

SOFT = {"envelope1": {}}
EDITS = {
    "Moogv. 1Triamgle": {"volume": "0xE0000000", "lpfFrequency": "0x20000000", "reverbAmount": "0xC0000000",
                          "env1": {"attack": "0xF0000000", "release": "0xF0000000"}, "osc": "sine"},
    "Moogv. 1Saw": {"volume": "0xD8000000", "lpfFrequency": "0xD0000000", "reverbAmount": "0xC0000000",
                     "env1": {"attack": "0xF0000000", "release": "0xF0000000"}},
    "Moogv. 1Square": {"volume": "0xD8000000", "lpfFrequency": "0xD0000000", "reverbAmount": "0xC0000000",
                        "env1": {"attack": "0xF0000000", "release": "0xF0000000"}},
    "054 Ghostly Sines": {"noiseVolume": "0xB0000000", "hpfFrequency": "0xC0000000", "reverbAmount": "0xD0000000",
                           "env1": {"attack": "0x20000000", "sustain": "0x7FFFFFFF", "release": "0x30000000"}},
    "139 Detuned Saw Pad": {"volume": "0xF0000000", "waveFold": "0xC0000000", "delayFeedback": "0x30000000",
                             "delayRate": "0x00000000", "reverbAmount": "0xC0000000",
                             "env1": {"attack": "0x80000000", "decay": "0xD0000000", "sustain": "0x80000000", "release": "0xD0000000"}},
    "100 Noise Lead": {"oscAVolume": "0x80000000", "oscBVolume": "0x80000000", "noiseVolume": "0x7FFFFFFF",
                       "volume": "0xD0000000", "lpfFrequency": "0x7FFFFFFF", "hpfFrequency": "0x40000000",
                       "reverbAmount": "0xD0000000",
                       "env1": {"attack": "0x20000000", "sustain": "0x7FFFFFFF", "release": "0x30000000"}},
    "170 Sitar": {"reverbAmount": "0xE0000000", "lpfFrequency": "0x7FFFFFFF",
                  "env1": {"attack": "0xC0000000", "decay": "0x7FFFFFFF", "sustain": "0x7FFFFFFF", "release": "0x20000000"}},
}


def edit_clip(block, e):
    for k, v in e.items():
        if k == "env1":
            env = re.search(r"<envelope1\n.*?/>", block, re.S).group(0)
            new = env
            for ek, ev in v.items():
                new = re.sub(r'(\b%s=")[^"]*"' % ek, r'\g<1>%s"' % ev, new)
            block = block.replace(env, new)
        elif k != "osc":
            block, n = re.subn(r'(\n\t\t\t\t%s=")[^"]*"' % k, r'\g<1>%s"' % v, block)
            assert n == 1, k
    block = re.sub(r'\s*<patchCable\s+source="random"\s+destination="pitch"[^/]*/>', "", block)
    return block


TANPURA = """<osc1
				type="sample"
				loopMode="2"
				reversed="0"
				timeStretchEnable="0"
				timeStretchAmount="0">
				<sampleRanges>
					<sampleRange
						rangeTopNote="127"
						fileName="SAMPLES/CLAUDE/TANPURA_A.wav"
						transpose="15">
						<zone
							startSamplePos="0"
							endSamplePos="529200"
							startLoopPos="0"
							endLoopPos="529200" />
					</sampleRange>
				</sampleRanges>
			</osc1>"""


def tanpura(x):
    m = re.search(r'<sound\n\t\t\tpresetName="170 Sitar".*?(<osc1\n.*?</osc1>)', x, re.S)
    return x[:m.start(1)] + TANPURA + x[m.end(1):]


def build(src, out):
    x = open(src, encoding="utf-8").read()
    for name, e in EDITS.items():
        m = re.search(r'\t\t<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(name), x, re.S)
        assert m, name
        x = x[:m.start()] + edit_clip(m.group(0), e) + x[m.end():]
        if e.get("osc"):
            s = re.search(r'<sound\n\t\t\tpresetName="%s".*?<osc1\n\t\t\t\ttype="[^"]*"' % re.escape(name), x, re.S)
            x = x[:s.start()] + re.sub(r'type="[^"]*"$', 'type="%s"' % e["osc"], s.group(0)) + x[s.end():]
        if name.startswith("Moogv"):
            x = re.sub(r'(<sound\n\t\t\tpresetName="%s"(?:(?!</sound>).)*?lpfMode=")24dBDrive"' % re.escape(name), r'\g<1>24dB"', x, flags=re.S)
    x = tanpura(x)
    x = x.replace("Brent Drone Success", "Brent Drone 3")
    open(out, "w", encoding="utf-8").write(x)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
