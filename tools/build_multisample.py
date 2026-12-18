"""Make a Deluge synth preset from a folder of TAL multisamples named '...-<midi>--<note>.wav'.
usage: build_multisample.py <card folder under SAMPLES/...> <out.XML>   (template: Telecaster Clean.XML)"""
import os, re, sys, wave
CARD = os.path.expanduser(os.environ.get("CARD", "~/dev/deluge/card-backups/2026-11-09/"))

def build(folder, out, sustain=False):
    sh = 12 if any("TAL HS" in f for f in os.listdir(CARD + folder)) else 0   # TAL "HS" sets are numbered an octave above their real pitch (measured)
    t = open(CARD + "SYNTHS/Telecaster Clean.XML").read()
    files = sorted({int(m.group(1)): f for f in sorted(os.listdir(CARD + folder)) if not f.startswith("._") and (m := re.search(r"-(\d{3})--[a-h]#?-?\d\.wav$", f, re.I))}.items())
    _old = sorted((int(m.group(1)), f) for f in os.listdir(CARD + folder)
                   if not f.startswith("._") and (m := re.search(r"-(\d{3})--[a-h]#?-?\d\.wav$", f, re.I)))
    rs = []
    for i, (root, f) in enumerate(files):
        top = 127 if i == len(files) - 1 else (root + files[i + 1][0]) // 2
        n = wave.open(CARD + folder + "/" + f).getnframes()
        rs.append('\t\t\t<sampleRange\n\t\t\t\trangeTopNote="%d"\n\t\t\t\tfileName="%s/%s"\n\t\t\t\ttranspose="%d"\n\t\t\t\tcents="0">\n'
                  '\t\t\t\t<zone\n\t\t\t\t\tstartSamplePos="0"\n\t\t\t\t\tendSamplePos="%d" />\n\t\t\t</sampleRange>' % (min(127, top + sh), folder, f, 60 + sh - root, n))
    t = re.sub(r"<sampleRanges>.*?</sampleRanges>", "<sampleRanges>\n" + "\n".join(rs) + "\n\t\t</sampleRanges>", t, 1, flags=re.S)
    seen, keep = set(), []
    if sustain:
        t = re.sub(r"<envelope1>.*?</envelope1>", "<envelope1><attack>0x88000000</attack><decay>0x00000000</decay><sustain>0x7FFFFFFF</sustain><release>0xC0000000</release></envelope1>", t, 1, flags=re.S)
    open(out, "w").write(t); return len(rs)

if __name__ == "__main__":
    print(build(sys.argv[1], sys.argv[2], "--sustain" in sys.argv), "zones ->", sys.argv[2])
