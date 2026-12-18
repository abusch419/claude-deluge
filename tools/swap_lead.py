import re, sys
import os
CARD = os.path.expanduser(os.environ.get("CARD", "~/dev/deluge/card-backups/2026-11-09/")) + "SYNTHS/"


def swap(song, old, preset, ch=12, reverb="0xC0000000"):
    pre = open(CARD + preset + ".XML").read()
    body = pre[pre.index("<sound"):pre.rindex("</sound>")]
    ae = body.index(">")
    attrs = re.sub(r'\s*(firmwareVersion|earliestCompatibleFirmware)="[^"]*"', "", body[6:ae])
    ch_ = body[ae + 1:]
    dp = re.search(r"\t<defaultParams(.*?)</defaultParams>", ch_, re.S)
    ch_ = ch_[:dp.start()] + ch_[dp.end():]
    params = "<soundParams" + dp.group(1) + "</soundParams>"
    params = re.sub(r'reverbAmount="0x[0-9A-F]+"', 'reverbAmount="%s"' % reverb, params, count=1)
    params = re.sub(r'portamento="0x[0-9A-F]+"', 'portamento="0x80000000"', params, count=1)
    ind = lambda t, n: "\n".join(("\t" * n + l if l.strip() else l) for l in t.split("\n"))
    al = "".join("\n\t\t\t" + a for a in re.findall(r'\w+="[^"]*"', attrs))
    name = preset.split("/")[-1]
    snd = ('\t\t<sound\n\t\t\tpresetName="%s"\n\t\t\tpresetFolder="SYNTHS"\n\t\t\tdefaultVelocity="64"\n\t\t\tisArmedForRecording="0"\n'
           '\t\t\tactiveModFunction="0"\n\t\t\tcolour="0"\n\t\t\tinputMidiChannel="%d"' % (name, ch)) + al + ">" + ind(ch_.rstrip(), 1) + "\n\t\t</sound>"
    x = open(song).read()
    x, n = re.subn(r'\t\t<sound\n\t\t\tpresetName="%s".*?\n\t\t</sound>' % re.escape(old), lambda m: snd, x, count=1, flags=re.S)
    assert n == 1, old
    cm = re.search(r'<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(old), x, re.S)
    c = cm.group(0).replace('instrumentPresetName="%s"' % old, 'instrumentPresetName="%s"' % name)
    c = re.sub(r"<soundParams.*?</soundParams>", lambda m: ind(params, 2).lstrip("\t"), c, count=1, flags=re.S)
    x = x[:cm.start()] + c + x[cm.end():]
    open(song, "w").write(x)
    import xml.etree.ElementTree as E
    E.parse(song)
    print("swapped", old, "->", name)


if __name__ == "__main__":
    swap(sys.argv[1], sys.argv[2], sys.argv[3])
