import sys, xml.etree.ElementTree as ET
NAMES="C C# D D# E F F# G G# A A# B".split()
def notes(s, w):
    s=s[2:]; return [(int(s[i:i+8],16),int(s[i+8:i+16],16),int(s[i+16:i+18],16)) for i in range(0,len(s),w)]
for f in sys.argv[1:]:
    r=ET.parse(f).getroot(); m=int(r.get('inputTickMagnitude'))
    t=int(r.get('timePerTimerTick'))+ (int(r.get('timerTickFraction'))%2**32)/2**32
    q=24<<m
    print("=====",f, "fw",r.get('firmwareVersion'),"bpm %.2f"%(110250/(t*2**m)),"root",NAMES[int(r.get('rootNote'))%12],"modes",[e.text for e in r.find('modeNotes')], "swing",r.get('swingAmount'))
    for i in r.find('instruments'):
        print(" INST",i.tag,i.get('presetName') or i.get('name'), i.get('presetFolder') or '', 'mode=',i.get('mode'),'poly=',i.get('polyphonic'),'inCh=',i.get('inputMidiChannel'))
    for c in r.find('sessionClips'):
        nm=c.get('instrumentPresetName') or c.get('trackName')
        L=int(c.get('length'))
        print(" CLIP",c.tag,nm,"bars=%.2f"%(L/(4*q)),"section",c.get('section'),"playing",c.get('isPlaying'), c.get('filePath') or '')
        nr=c.find('noteRows')
        if nr is None: continue
        rows=[]
        for row in nr:
            d=row.get('noteDataWithLift') or row.get('noteDataWithSplitProb')
            if not d: continue
            w=22 if row.get('noteDataWithLift') else 28
            y=row.get('y'); di=row.get('drumIndex')
            for p,l,v in notes(d,w): rows.append((p, int(y) if y else None, di, l, v))
        rows.sort()
        out=[]
        for p,y,di,l,v in rows[:60]:
            lab=(NAMES[y%12]+str(y//12-1)) if y is not None else 'd'+di
            out.append("%s@%.2f/%.2f"%(lab,p/q,l/q))
        print("   ", len(rows),"notes:"," ".join(out))
