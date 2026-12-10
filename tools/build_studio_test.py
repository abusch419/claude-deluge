import re, sys

src, out = sys.argv[1], sys.argv[2]
CH = {"Moogv. Plucky Sync": 0, "090 FM Organ": 1, "190-CLAVICHORD2": 2}
x = open(src).read()

for name, ch in CH.items():
    x, n = re.subn(r'\t\t<sound\n\t\t\tpresetName="%s"\n.*?\n\t\t</sound>\n' % re.escape(name),
                   '\t\t<midiChannel\n\t\t\tchannel="%d"\n\t\t\tsuffix="-1"\n\t\t\tdefaultVelocity="64"\n'
                   '\t\t\tisArmedForRecording="0"\n\t\t\tactiveModFunction="0"\n\t\t\tcolour="0" />\n' % ch,
                   x, count=1, flags=re.S)
    assert n == 1, name
    clip = re.search(r'\t\t<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>\n' % re.escape(name), x, re.S)
    assert clip, name
    c = clip.group(0)
    c = re.sub(r'\t\t\tinstrumentPresetName="[^"]*"\n\t\t\tinstrumentPresetFolder="[^"]*"\n', '\t\t\tmidiChannel="%d"\n' % ch, c)
    c, k = re.subn(r'\t\t\t<soundParams\b.*?</soundParams>\n', '', c, flags=re.S)
    assert k == 1 and 'instrumentPresetName' not in c and '<soundParams' not in c, name
    x = x.replace(clip.group(0), c)

open(out, "w").write(x)
print("ok")
