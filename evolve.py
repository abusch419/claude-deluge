import random, sys, time
import live

S, LOOP = 384, 64
SCALE = [55, 61, 66, 59, 64, 69, 74, 79]
LEAD, ZAP = int(sys.argv[2]) if len(sys.argv) > 2 else 4, 1


def phrase(motif):
    rows = {y: [] for y in SCALE}
    pos = 0
    for deg, dur in motif:
        if pos >= LOOP:
            break
        if deg is not None:
            rows[SCALE[deg]].append([pos * S, min(dur, LOOP - pos) * S, random.randint(35, 60)])
        pos += dur
    return rows


def mutate(motif):
    m = list(motif)
    i = random.randrange(len(m))
    deg, dur = m[i]
    r = random.random()
    if r < 0.4 and deg is not None:
        m[i] = (max(0, min(7, deg + random.choice([-3, -2, 2, 3]))), dur)
    elif r < 0.6:
        m[i] = (None if deg is not None else random.randrange(8), dur)
    elif r < 0.8:
        m[i] = (deg, random.choice([3, 5, 7, 11]))
    else:
        m.insert(i, (random.randrange(8), random.choice([1, 2, 3])))
    while sum(d for _, d in m) > LOOP * 1.5:
        m.pop()
    return m


def run(minutes):
    d = live.connect()
    motif = [(5, 7), (2, 5), (None, 3), (7, 5), (1, 7), (None, 11), (3, 5), (6, 3), (None, 13)]
    end = time.time() + 60 * minutes
    while time.time() < end:
        live.put_rows(d, LEAD, phrase(motif))
        motif = mutate(mutate(motif))
        time.sleep(60 / 100 * 4 * 4 * random.choice([1, 2]))


if __name__ == "__main__":
    run(float(sys.argv[1]) if len(sys.argv) > 1 else 60)
