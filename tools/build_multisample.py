"""Make a Deluge synth preset from a folder of TAL multisamples named '...-<midi>--<note>.wav'.
usage: build_multisample.py <card folder under SAMPLES/...> <out.XML>   (template: Telecaster Clean.XML)"""
import os, re, sys, wave
CARD = os.path.expanduser("~/dev/deluge/card-backups/2026-11-09/")

def build(folder, out):
    t = open(CARD + "SYNTHS/Telecaster Clean.XML").read()
    files = sorted((int(m.group(1)), f) for f in os.listdir(CARD + folder)
                   if not f.startswith("._") and (m := re.search(r"-(\d{3})--[a-g]#?\d\.wav$", f, re.I)))
    rs = []
    for i, (root, f) in enumerate(files):
        top = 127 if i == len(files) - 1 else (root + files[i + 1][0]) // 2
        n = wave.open(CARD + folder + "/" + f).getnframes()
        rs.append('\t\t\t<sampleRange\n\t\t\t\trangeTopNote="%d"\n\t\t\t\tfileName="%s/%s"\n\t\t\t\ttranspose="%d"\n\t\t\t\tcents="0">\n'
                  '\t\t\t\t<zone\n\t\t\t\t\tstartSamplePos="0"\n\t\t\t\t\tendSamplePos="%d" />\n\t\t\t</sampleRange>' % (top, folder, f, 60 - root, n))
    t = re.sub(r"<sampleRanges>.*?</sampleRanges>", "<sampleRanges>\n" + "\n".join(rs) + "\n\t\t</sampleRanges>", t, 1, flags=re.S)
    open(out, "w").write(t); return len(rs)

if __name__ == "__main__":
    print(build(sys.argv[1], sys.argv[2]), "zones ->", sys.argv[2])
