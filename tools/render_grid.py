import mido, sys
LO, HI, STEP, VEL = 24, 84, 3, 100
ON, GAP = 8, 4
mid = mido.MidiFile(ticks_per_beat=480); t = mido.MidiTrack(); mid.tracks.append(t)
t.append(mido.MetaMessage("set_tempo", tempo=500000))
first = True
for n in range(LO, HI + 1, STEP):
    t.append(mido.Message("note_on", note=n, velocity=VEL, time=0 if first else GAP * 480)); first = False
    t.append(mido.Message("note_off", note=n, velocity=0, time=ON * 480))
t.append(mido.MetaMessage("end_of_track", time=GAP * 480))
mid.save(sys.argv[1])
print("notes", list(range(LO, HI + 1, STEP)), "each at", (ON + GAP) * 0.5, "s")
