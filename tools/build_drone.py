import json, re

ROOT = "/Users/alexandereversbusch/dev/deluge/claude-deluge/songs/"
SRC = ROOT + "CLAUDE 01.XML"
OUT = ROOT + "DRONE A.XML"
R = json.load(open(ROOT + "DRONE A.rules.json"))
text = open(SRC, encoding="utf-8").read()
MAG = int(re.search(r'inputTickMagnitude="(\d+)"', text).group(1))
L = 4 * 96 << MAG


def k(v):
    return "0x%08X" % ((0x7FFFFFFF if v >= 50 else v * 85899345 - 2 ** 31) & 0xFFFFFFFF)


def cable(src, dst, amount):
    return '\t\t\t\t\t<patchCable\n\t\t\t\t\t\tsource="%s"\n\t\t\t\t\t\tdestination="%s"\n\t\t\t\t\t\tamount="0x%08X" />\n' % (src, dst, amount & 0xFFFFFFFF)


def knob(ch, cc, param):
    return '\t\t\t\t<midiKnob channel="%d" ccNumber="%d"\n\t\t\t\t\trelative="0"\n\t\t\t\t\tcontrolsParam="%s" />\n' % (ch, cc, param)


B = R["brightness"]
E = R["echo_cc"]
CH = {n: c - 1 for n, c in R["channels"].items()}
TRACKS = [
    {
        "name": "DRONE PAD", "ch": CH["drone"], "poly": "poly", "osc1": "saw", "osc2": "square", "osc2_transpose": 12,
        "unison": '<unison num="4" detune="14" spread="40" />', "modfx": "chorus", "lfo1": (("sine", 0)), "delay_sync": 7,
        "params": {"oscAVolume": 50, "oscBVolume": round(B["richness_min"] * 50 / 127), "noiseVolume": 0, "volume": 40,
                   "lpfFrequency": round(B["cutoff_min"] * 50 / 127), "lpfResonance": 6, "reverbAmount": 18, "modFXDepth": 20},
        "env1": (34, 25, 50, 38), "env2": (0, 25, 50, 20),
        "cables": [],
        "knobs": [(B["cutoff_cc"], "lpfFrequency"), (B["richness_cc"], "oscBVolume")],
        "bend": 2,
    },
    {
        "name": "LASER TOMS", "ch": CH["toms"], "poly": "poly", "osc1": "sine", "osc2": "sine", "osc2_transpose": 0,
        "unison": '<unison num="1" detune="8" spread="0" />', "modfx": "none", "lfo1": ("sine", 0), "delay_sync": 7,
        "params": {"oscAVolume": 50, "oscBVolume": 0, "noiseVolume": 0, "volume": 42, "lpfFrequency": 50,
                   "lpfResonance": 0, "reverbAmount": 10, "delayFeedback": 8},
        "env1": (0, 18, 0, 14), "env2": (0, 12, 0, 0),
        "cables": [("velocity", "volume", 0x3FFFFFE8), ("envelope2", "pitch", 0x18000000)],
        "knobs": [(E["delay"], "delayFeedback"), (E["reverb"], "reverbAmount")],
    },
    {
        "name": "RIDE SIZZLE", "ch": CH["ride"], "poly": "poly", "osc1": "sine", "osc2": "sine", "osc2_transpose": 0,
        "unison": '<unison num="1" detune="8" spread="0" />', "modfx": "none", "lfo1": ("sine", 6), "delay_sync": 7,
        "params": {"oscAVolume": 0, "oscBVolume": 0, "noiseVolume": 50, "volume": 34, "lpfFrequency": 50,
                   "lpfResonance": 0, "hpfFrequency": 38, "hpfResonance": 8, "reverbAmount": 14},
        "env1": (0, 34, 0, 36), "env2": (0, 25, 50, 20),
        "cables": [("velocity", "volume", 0x3FFFFFE8), ("lfo1", "volume", 0x30000000)],
        "knobs": [],
    },
    {
        "name": "HAT NOISE", "ch": CH["hat"], "poly": "poly", "osc1": "sine", "osc2": "sine", "osc2_transpose": 0,
        "unison": '<unison num="1" detune="8" spread="0" />', "modfx": "none", "lfo1": ("sine", 0), "delay_sync": 8,
        "params": {"oscAVolume": 0, "oscBVolume": 0, "noiseVolume": 50, "volume": 38, "lpfFrequency": 32,
                   "lpfResonance": 4, "hpfFrequency": 22, "hpfResonance": 0, "reverbAmount": 0, "delayFeedback": 12},
        "env1": (0, 8, 0, 6), "env2": (0, 25, 50, 20),
        "cables": [("velocity", "volume", 0x3FFFFFE8)],
        "knobs": [(R["hat_delay_cc"]["cc"], "delayFeedback")],
    },
]


def sound_block(t, tpl):
    b = tpl
    b = b.replace('presetName="005 Sweet Mono Bass"', 'presetName="%s"' % t["name"])
    b = re.sub(r'inputMidiChannel="\d+"', 'inputMidiChannel="%d"' % t["ch"], b)
    b = b.replace('polyphonic="mono"', 'polyphonic="%s"' % t["poly"])
    b = b.replace('\n\t\t\ttranspose="-12"\n\t\t\tlpfMode', '\n\t\t\tlpfMode')
    b = b.replace('modFXType="none"', 'modFXType="%s"' % t["modfx"])
    b = re.sub(r'<osc1\n\t\t\t\ttype="saw"', '<osc1\n\t\t\t\ttype="%s"' % t["osc1"], b)
    b = re.sub(r'<osc2\n\t\t\t\ttype="square"\n\t\t\t\ttranspose="-12"',
               '<osc2\n\t\t\t\ttype="%s"\n\t\t\t\ttranspose="%d"' % (t["osc2"], t["osc2_transpose"]), b)
    assert 'transpose="-12"' not in b and 'transpose="%d"' % t["osc2_transpose"] in b
    b = re.sub(r'<lfo1 [^>]*/>', '<lfo1 type="%s" syncType="0" syncLevel="%d" />' % t["lfo1"], b)
    b = re.sub(r'<unison [^>]*/>', t["unison"], b)
    b = re.sub(r'(<delay\n\t\t\t\tpingPong="1"\n\t\t\t\tanalog=")1("\n\t\t\t\tsyncType="0"\n\t\t\t\tsyncLevel=")7(" />\n)',
               lambda m: m.group(1) + "0" + m.group(2) + str(t["delay_sync"]) + m.group(3), b)
    assert 'syncLevel="%d" />\n\t\t\t<compressor' % t["delay_sync"] in b
    if t["knobs"]:
        knobs = "\t\t\t<midiKnobs>\n" + "".join(knob(t["ch"], cc, p) for cc, p in t["knobs"]) + "\t\t\t</midiKnobs>\n"
        b = b.replace("\t\t\t<compressor\n", knobs + "\t\t\t<compressor\n", 1)
    return b


def clip_block(t, tpl):
    b = tpl.replace('instrumentPresetName="005 Sweet Mono Bass"', 'instrumentPresetName="%s"' % t["name"])
    b = re.sub(r'length="\d+"', 'length="%d"' % L, b, count=1)
    b = re.sub(r'isArmedForRecording="\d"', 'isArmedForRecording="0"', b, count=1)
    b = re.sub(r"\t\t\t<noteRows>\n.*?\t\t\t</noteRows>\n", "", b, flags=re.S)
    sp = re.search(r"\t\t\t<soundParams\n.*?\t\t\t</soundParams>\n", b, re.S).group(0)
    new = sp
    defaults = {"oscBVolume": 0, "noiseVolume": 0, "hpfFrequency": 0, "hpfResonance": 0, "delayFeedback": 0,
                "reverbAmount": 0, "modFXDepth": 0, "lfo1Rate": 25}
    for name, v in {**defaults, **t["params"]}.items():
        new, n = re.subn(r'(\n\t\t\t\t%s=")0x[0-9A-F]{8}(")' % name, lambda m: m.group(1) + k(v) + m.group(2), new)
        assert n == 1, name
    for i, (a, d, s, r) in ((1, t["env1"]), (2, t["env2"])):
        new = re.sub(r'(<envelope%d\n)\t\t\t\t\tattack="[^"]*"\n\t\t\t\t\tdecay="[^"]*"\n\t\t\t\t\tsustain="[^"]*"\n\t\t\t\t\trelease="[^"]*"' % i,
                     lambda m: m.group(1) + '\t\t\t\t\tattack="%s"\n\t\t\t\t\tdecay="%s"\n\t\t\t\t\tsustain="%s"\n\t\t\t\t\trelease="%s"' % (k(a), k(d), k(s), k(r)), new)
    cables = "\t\t\t\t<patchCables>\n" + "".join(cable(*c) for c in t["cables"]) + "\t\t\t\t</patchCables>\n" if t["cables"] else ""
    new = re.sub(r"\t\t\t\t<patchCables>\n.*?\t\t\t\t</patchCables>\n", lambda m: cables, new, flags=re.S)
    if t.get("bend"):
        new += "\t\t\t<bendRange>%d</bendRange>\n" % t["bend"]
    return b.replace(sp, new)


ins_start = text.index("\t<instruments>\n")
head = text[:ins_start]
t = 110250 / (R["bpm"] * 2 ** MAG)
frac = round((t - int(t)) * 2 ** 32)
if frac >= 2 ** 31:
    frac -= 2 ** 32
head = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % int(t), head)
head = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % frac, head)
head = re.sub(r'rootNote="\d+"', 'rootNote="%d"' % (R["key"]["root_midi"] % 12), head)
head = re.sub(r"<modeNotes>.*?</modeNotes>", "<modeNotes>\n" + "".join("\t\t<modeNote>%d</modeNote>\n" % n for n in R["key"]["mode_notes"]) + "\t</modeNotes>", head, flags=re.S)

snd_tpl = re.search(r"\t\t<sound\n\t\t\tpresetName=\"005 Sweet Mono Bass\".*?\n\t\t</sound>\n", text, re.S).group(0)
clip_tpl = re.search(r"\t\t<instrumentClip\n(?:(?!\t\t</instrumentClip>).)*?instrumentPresetName=\"005 Sweet Mono Bass\".*?\t\t</instrumentClip>\n", text, re.S).group(0)
middle = text[text.index("\t<sections>\n"):text.index("\t<sessionClips>\n")]
tail = text[text.index("\t</sessionClips>\n") + len("\t</sessionClips>\n"):]
out = (head + "\t<instruments>\n" + "".join(sound_block(t, snd_tpl) for t in TRACKS) + "\t</instruments>\n" + middle
       + "\t<sessionClips>\n" + "".join(clip_block(t, clip_tpl) for t in TRACKS) + "\t</sessionClips>\n" + tail)
assert "Sweet Mono" not in out
open(OUT, "w", encoding="utf-8", newline="").write(out)
print("wrote", OUT, "tpt", int(t), "frac", frac, "tracks", [(t["name"], t["ch"]) for t in TRACKS])
