import os, sys, xml.etree.ElementTree as ET
f, ref, card = sys.argv[1:4]
r = ET.parse(f).getroot()
ins = {(i.get("presetName"), i.get("presetFolder")) for i in r.find("instruments")}
for c in r.find("sessionClips"):
    assert (c.get("instrumentPresetName"), c.get("instrumentPresetFolder")) in ins, c.attrib
    L = int(c.get("length"))
    prev_y = -1
    for row in c.iter("noteRow"):
        d = row.get("noteDataWithLift")
        assert row.get("noteDataWithSplitProb") is None
        if row.get("y"):
            assert int(row.get("y")) > prev_y; prev_y = int(row.get("y"))
            assert int(row.get("y")) % 12 in {int(m.text) for m in r.find("modeNotes")}
        if not d: continue
        h = d[2:]
        assert d.startswith("0x") and len(h) % 22 == 0 and h == h.upper()
        end = 0
        for i in range(0, len(h), 22):
            p, l, v, pr = int(h[i:i+8],16), int(h[i+8:i+16],16), int(h[i+16:i+18],16), int(h[i+20:i+22],16)
            assert p >= end and l >= 1 and 1 <= v <= 127 and pr == 20 and p + l <= L, (p, l, v)
            end = p + l
lower = {}
for root, dirs, files in os.walk(os.path.join(card, "SAMPLES")):
    for fn in files:
        lower[os.path.relpath(os.path.join(root, fn), card).lower()] = os.path.getsize(os.path.join(root, fn))
paths = [e.get("fileName") for e in r.iter() if e.get("fileName")]
missing = [p for p in paths if lower.get(p.lower(), 0) == 0]
print("samples referenced", len(paths), "missing/empty", missing)
def seq(e, depth=0):
    return [(depth, e.tag)] + [x for ch in e for x in seq(ch, depth + 1)]
a = [t for d, t in seq(r) if d <= 1]
bref = [t for d, t in seq(ET.parse(ref).getroot()) if d <= 1]
print("top-level order same as reference:", a == bref, a)
for i in r.find("instruments"):
    print(" ", i.tag, i.get("presetName"), "inputMidiChannel=", i.get("inputMidiChannel"))
print("fw", r.get("firmwareVersion"), r.get("earliestCompatibleFirmware"))
