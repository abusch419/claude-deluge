"""Put a MIDI file's parts into a Deluge song's existing tracks (one long clip each).
usage: build_from_midi.py in.mid template.XML out.XML bpm   (mapping in MAP below)"""
import re, sys, mido
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from build_ether import rows_xml
from build_black_moth import tempo

MAP = {"Mellotron Brass": [1], "Mellotron Strings": [4, 8], "Real El Bass": [5], "Telecaster Clean": [6]}
HATS = {42: 2, 44: 2, 46: 3}           # GM closed/pedal/open hat -> LD kit rows HATC/HATO

def notes(mid, track):
    k = 1536 / mid.ticks_per_beat; t = 0; on = {}; out = []
    for m in mid.tracks[track]:
        t += m.time
        if m.type == "note_on" and m.velocity: on[m.note] = (t, m.velocity)
        elif m.type in ("note_off", "note_on") and m.note in on:
            s, v = on.pop(m.note); n = m.note
            while track == 6 and n < 40: n += 12
            out.append((n, int(s * k), max(48, int((t - s) * k)), max(20, int(v * 0.62))))
    return out

def rows(ns):
    r = {}
    for p, s, l, v in sorted(ns, key=lambda n: (n[0], n[1])):
        lst = r.setdefault(p, [])
        if lst and lst[-1][0] + lst[-1][1] > s:
            if lst[-1][0] == s: continue
            lst[-1] = (lst[-1][0], s - lst[-1][0], lst[-1][2], 20)
        lst.append((s, l, v, 20))
    return r

def build(mid, x, bpm):
    total = int(mid.length * bpm / 60 * 1536); L = (total // 6144 + 1) * 6144
    t, f = tempo(bpm)
    x = re.sub(r'timePerTimerTick="\d+"', 'timePerTimerTick="%d"' % t, x, 1)
    x = re.sub(r'timerTickFraction="-?\d+"', 'timerTickFraction="%d"' % f, x, 1)
    x = re.sub(r"<modeNotes>.*?</modeNotes>", "<modeNotes>" + "".join("<modeNote>%d</modeNote>" % i for i in range(12)) + "</modeNotes>", x, 1, flags=re.S)
    parts = {name: rows(sum((notes(mid, i) for i in tr), [])) for name, tr in MAP.items()}
    hats = {}
    for p, s, l, v in notes(mid, 10):
        if p in HATS: hats.setdefault(HATS[p], []).append((s, min(l, 384), min(v, 30), 20))
    if False: parts["006 LD"] = {y: rows([(y, s, l, v) for s, l, v, _ in n])[y] for y, n in hats.items()}
    for name, rws in parts.items():
        m = re.search(r'<instrumentClip\n(?:(?!</instrumentClip>).)*?instrumentPresetName="%s".*?</instrumentClip>' % re.escape(name), x, re.S)
        c = re.sub(r'\n\t\t\tlength="\d+"', '\n\t\t\tlength="%d"' % L, m.group(0), 1)
        new = rows_xml(rws, L)
        if name == "006 LD": new = new.replace('\t\t\t\t\ty="', '\t\t\t\t\tdrumIndex="')
        c = re.sub(r"<noteRows>.*?</noteRows>", lambda _: new, c, 1, flags=re.S) if "<noteRows>" in c else c.replace("</columnControls>", "</columnControls>\n\t\t\t" + new, 1)
        x = x[:m.start()] + c + x[m.end():]
        def k(n): v = round((n - 25) / 25 * 2**31); return "0x%08X" % (max(-2**31, min(2**31 - 1, v)) & 0xFFFFFFFF)
        for prm, val in (("reverbAmount", 16), ("lpfFrequency", 38)):
            c2 = re.sub(r'\b%s="0x[0-9A-F]+"' % prm, '%s="%s"' % (prm, k(val)), c, 1)
            x = x.replace(c, c2, 1); c = c2
        print(name, sum(len(v) for v in rws.values()), "notes")
    return x, L // 6144

if __name__ == "__main__":
    mid = mido.MidiFile(sys.argv[1]); x, bars = build(mid, open(sys.argv[2]).read(), int(sys.argv[4]))
    open(sys.argv[3], "w").write(x); print(bars, "bars")
