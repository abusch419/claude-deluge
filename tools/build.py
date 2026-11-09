import re, sys
SRC = "/Users/alexandereversbusch/dev/deluge/card-backups/2026-11-09/SONGS/April 8 Morning.XML"
OUT = "/Users/alexandereversbusch/dev/deluge/claude-deluge/songs/CLAUDE 01.XML"
BPM, MAG = 118, 6
Q = 24 << MAG
BAR = 4 * Q
BARS = 4
L = BARS * BAR
text = open(SRC, encoding="utf-8").read()

def blocks(tag, body):
    return [(m.start(), m.end()) for m in re.finditer(r"(?m)^\t\t<%s\n.*?\n\t\t</%s>\n" % (tag, tag), body, re.S)]

def name(block):
    return re.search(r'(?:instrumentPresetName|presetName)="([^"]*)"', block).group(1)

DROP = {"Lumiabreaks", "Waterbeats 1", "Moog Gms Glockenspiel"}
CHAN = {"005 Sweet Mono Bass": 0, "204-WAHBRASS": 1, "203-FUNNYCAT": 2}

def hexnotes(notes):
    notes = sorted(notes)
    for (p, l, _), (p2, _, _) in zip(notes, notes[1:]):
        assert p + l <= p2, notes
    return "0x" + "".join("%08X%08X%02X4014" % (p, l, v) for p, l, v in notes)

def b(x):
    return round(x * Q)

C, D, E, F, G, A, Bb = 0, 2, 4, 5, 7, 9, 10
PROG = [0, -2, 5, 7]
CHORDS = [[48 + E, 48 + G, 60 + C], [48 + F, 50, 48 + Bb], [48 + F, 48 + A, 60 + C], [48 + G, 48 + Bb, 62]]

parts = {"005 Sweet Mono Bass": {}, "204-WAHBRASS": {}, "203-FUNNYCAT": {}}
def add(inst, y, pos, length, vel):
    parts[inst].setdefault(y, []).append((b(pos), b(length), vel))

for bar, off in enumerate(PROG):
    r = 48 + off
    t = bar * 4
    for pos, y, ln, v in [(0, r, .6, 110), (.75, r + 12, .45, 90), (1.5, r, 1.0, 100), (2.75, r + 7, .4, 85), (3.25, r + 12, .25, 80), (3.5, r, .4, 95)]:
        add("005 Sweet Mono Bass", y, t + pos, ln, v)
    for pos, ln, v in [(0, .5, 100), (.75, .5, 80), (1.5, 1.75, 90)]:
        for y in CHORDS[bar]:
            add("204-WAHBRASS", y, t + pos, ln, v)

LEAD = [
    (0, 67, .4, 100), (.75, 67, .6, 90), (1.5, 70, .5, 95), (2, 65, 1.5, 100),
    (4, 67, .4, 100), (4.75, 67, .6, 90), (5.5, 70, .5, 95), (6, 62, 1.5, 100),
    (8, 67, .4, 100), (8.75, 67, .6, 90), (9.5, 70, .5, 95), (10, 65, 1.5, 100),
    (12, 67, .4, 100), (12.75, 67, .6, 90), (13.5, 70, .5, 95), (14.12, 72, .9, 105), (15.12, 70, .8, 95),
]
for pos, y, ln, v in LEAD:
    add("203-FUNNYCAT", y, pos, ln, v)

SCALE = {0, 2, 4, 5, 7, 9, 10}
for inst, rows in parts.items():
    for y, ns in rows.items():
        assert (y % 12) in SCALE, (inst, y)
        assert all(p + l <= L for p, l, _ in ns)

def note_rows(inst):
    rows = parts[inst]
    out = "".join('\t\t\t\t<noteRow\n\t\t\t\t\ty="%d"\n\t\t\t\t\tnoteDataWithLift="%s" />\n' % (y, hexnotes(rows[y])) for y in sorted(rows))
    return "\t\t\t<noteRows>\n" + out + "\t\t\t</noteRows>\n"

head_end = text.index("\t<instruments>\n")
head = text[:head_end]
t = 110250 / (BPM * 2 ** MAG)
frac = round((t - int(t)) * 2 ** 32)
if frac >= 2 ** 31:
    frac -= 2 ** 32
head = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % int(t), head)
head = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % frac, head)
head = re.sub(r'\tpreviewNumPads="\d+"\n\tpreview="[0-9A-F]*"\n', "", head)
head = re.sub(r"<modeNotes>.*?</modeNotes>", "<modeNotes>\n" + "".join("\t\t<modeNote>%d</modeNote>\n" % n for n in sorted(SCALE)) + "\t</modeNotes>", head, flags=re.S)

ins_start, ins_end = head_end, text.index("\t</instruments>\n") + len("\t</instruments>\n")
ins_body = text[ins_start:ins_end]
kept = []
for s, e in blocks("sound", ins_body) + blocks("kit", ins_body):
    blk = ins_body[s:e]
    n = name(blk)
    if n in DROP:
        continue
    if n in CHAN:
        blk = blk.replace('\t\t\tcolour="0"\n', '\t\t\tcolour="0"\n\t\t\tinputMidiChannel="%d"\n' % CHAN[n], 1)
        assert "inputMidiChannel" in blk
    kept.append((s, blk))
kept.sort()
instruments = "\t<instruments>\n" + "".join(k for _, k in kept) + "\t</instruments>\n"

sec_start = text.index("\t<sections>\n")
clips_start = text.index("\t<sessionClips>\n")
clips_end = text.index("\t</sessionClips>\n") + len("\t</sessionClips>\n")
middle = text[sec_start:clips_start]
clip_body = text[clips_start:clips_end]
clips = []
for s, e in blocks("instrumentClip", clip_body):
    blk = clip_body[s:e]
    n = name(blk)
    if n in DROP:
        continue
    blk = re.sub(r'length="\d+"', 'length="%d"' % L, blk, count=1)
    blk = re.sub(r'isPlaying="\d"', 'isPlaying="1"', blk, count=1)
    blk = re.sub(r'section="\d+"', 'section="0"', blk, count=1)
    if n in parts:
        blk = re.sub(r"\t\t\t<noteRows>\n.*?\t\t\t</noteRows>\n", lambda m: note_rows(n), blk, flags=re.S)
    else:
        blk = re.sub(r'\n\t\t\t\t\tnoteDataWithLift="0x[0-9A-F]*"', "", blk)
    clips.append(blk)
tail = text[clips_end:]
out = head + instruments + middle + "\t<sessionClips>\n" + "".join(clips) + "\t</sessionClips>\n" + tail
open(OUT, "w", encoding="utf-8", newline="").write(out)
print("wrote", OUT, "tpt", int(t), "frac", frac, "clips", [name(c) for c in clips])
import wave
SUB = "SAMPLES/Busch Samples Updated 2023.04.03/One Shots/Subotnik One Shots (Drums)/"
SWAP = {"TOCK(S~1.WAV": "klok (snare).wav", "KWOP!(~1.WAV": "kick weird (kick).wav", "SQUOON~1.WAV": "dink (snare).wav", "SNOOT!~1.WAV": "honk 1 (snare).wav"}
CARD = "/Users/alexandereversbusch/dev/deluge/card-backups/2026-11-09/"
for old, new in SWAP.items():
    frames = wave.open(CARD + SUB + new).getnframes()
    pat = r'(fileName="%s)%s(">\s*<zone\s*startSamplePos="0"\s*endSamplePos=")\d+(")' % (re.escape(SUB), re.escape(old))
    out, n = re.subn(pat, lambda m: m.group(1) + new + m.group(2) + str(frames) + m.group(3), out)
    assert n == 1, old
open(OUT, "w", encoding="utf-8", newline="").write(out)
print("swapped", SWAP)
