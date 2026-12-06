"""Turn one kit row into an 8-bit Galaga-style meteor: square + noise, fast downward pitch fall, bitcrush.
usage: build_meteor_row.py in.XML out.XML <kit presetName> <row name>"""
import re, sys

def k(knob):  # Deluge 0-50 knob -> param hex
    v = round((knob - 25) / 25 * 2**31)
    return "0x%08X" % (max(-2**31, min(2**31 - 1, v)) & 0xFFFFFFFF)

def build(x, kit, row):
    ki = x.find('presetName="%s"' % kit)
    j = x.find('name="%s"' % row, ki); s = x.rfind("<sound", 0, j); e = x.find("</sound>", j)
    snd = x[s:e]
    snd = snd.replace('name="%s"' % row, 'name="METEOR"', 1)
    snd = re.sub(r'polyphonic="[^"]*"', 'polyphonic="poly"', snd, 1)
    snd = re.sub(r'maxVoices="\d+"', 'maxVoices="4"', snd, 1)
    snd = re.sub(r"<osc1\b.*?</osc1>", '<osc1 type="square" transpose="-5" cents="0" retrigPhase="0" />', snd, 1, flags=re.S)
    snd = re.sub(r"<osc2\b.*?</osc2>", '<osc2 type="square" transpose="0" cents="0" retrigPhase="-1" />', snd, 1, flags=re.S)
    x = x[:s] + snd + x[e:]
    di = re.findall(r"<sound\b", x[ki:x.find("</kit>", ki)])
    idx = len(re.findall(r"<sound\b", x[ki:s]))
    c = x.find('instrumentPresetName="%s"' % kit); ce = x.find("</instrumentClip>", c)
    m = re.search(r'<noteRow\b[^>]*drumIndex="%d">.*?</noteRow>' % idx, x[c:ce], re.S)
    r = m.group(0)
    P = {"oscAVolume": k(50), "oscBVolume": k(0), "oscAPulseWidth": k(25), "noiseVolume": k(30),
         "volume": k(30), "pan": k(25), "lpfFrequency": k(42), "lpfResonance": k(5), "delayFeedback": k(0),
         "reverbAmount": k(6), "bitCrush": k(36), "sampleRateReduction": k(22)}
    for p, v in P.items():
        r = re.sub(r'\b%s="0x[0-9A-F]+"' % p, '%s="%s"' % (p, v), r, 1)
    r = re.sub(r"<envelope1\b[^>]*/>", '<envelope1 attack="%s" decay="%s" sustain="%s" release="%s" />' % (k(0), k(28), k(0), k(18)), r, 1)
    r = re.sub(r"<envelope2\b[^>]*/>", '<envelope2 attack="%s" decay="%s" sustain="%s" release="%s" />' % (k(0), k(24), k(0), k(0)), r, 1)
    cables = ('<patchCable source="velocity" destination="volume" polarity="bipolar" amount="0x3FFFFFE8" />'
              '<patchCable source="envelope2" destination="pitch" polarity="bipolar" amount="%s" />'
              '<patchCable source="envelope2" destination="lpfFrequency" polarity="bipolar" amount="%s" />' % (k(45), k(35)))
    r = re.sub(r"<patchCables>.*?</patchCables>", "<patchCables>" + cables + "</patchCables>", r, 1, flags=re.S)
    return x[:c + m.start()] + r + x[c + m.end():]

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        assert k(0) == "0x80000000" and k(25) == "0x00000000" and k(50) == "0x7FFFFFFF"; print("ok"); sys.exit()
    src, out, kit, row = sys.argv[1:5]
    open(out, "w").write(build(open(src).read(), kit, row)); print("wrote", out)
