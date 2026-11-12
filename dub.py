import sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))
import tempo

tempo.MIN_BPM, tempo.MAX_BPM, tempo.PREFERRED_BPM = 62, 82, 72

DRUM_CH, KICK, SNARE, TOMS = 9, 35, 38, {43, 45, 48}
TRIGGERS = {KICK, SNARE} | TOMS
BASS_CH, SKANK_CH, ORGAN_CH = 13, 12, 14
WINDOW, START_HITS, COMBO_S = 10.0, 4, 0.06
ECHO_CC, VERB_CC, ECHO_BASE, ECHO_THROW, VERB = 14, 13, 8, 24, 70
PHASE_PULL = 0.3
CHORDS = [[57, 60, 64], [57, 62, 65]]
BASS = [{0: (33, 3), 6: (40, 2), 8: (33, 3), 12: (36, 1), 14: (38, 2)},
        {0: (38, 3), 6: (33, 2), 8: (38, 4)}]
SKANK = {4, 12}
BUBBLE = {2, 6, 10, 14}


class Dub:
    def __init__(self):
        self.onsets, self.bpm, self.first = [], None, None
        self.running, self.step, self.next_step = False, 0, None
        self.held, self.throw, self.drop_bar = [], False, None
        self.last_beat, self.echo_cc, self.aligned = None, [], False
        self.last_hit, self.cue = {}, None

    def note(self, now, ch, n, vel, dur):
        self.held.append((now + dur, ch, n))
        return [[0x90 | ch, n, vel]]

    def silence(self):
        out = [[0x80 | ch, n, 0] for _, ch, n in self.held]
        self.held = []
        return out + [[0xB0 | SKANK_CH, ECHO_CC, ECHO_BASE]] + [[0xB0 | ch, 123, 0] for ch in (BASS_CH, SKANK_CH, ORGAN_CH)]

    def hit(self, now, note):
        if note not in TRIGGERS:
            return []
        if not self.onsets or now - self.onsets[-1] > 0.03:
            self.onsets.append(now)
        self.last_hit[note] = now
        if all(now - self.last_hit.get(n, -9) < COMBO_S for n in (KICK, SNARE, 43)):
            self.last_hit = {}
            if self.running:
                self.cue = "stop"
            elif self.bpm and len(self.onsets) >= START_HITS:
                self.cue = now
            return []
        if not self.running:
            return []
        if note == KICK and self.last_beat is not None and not self.aligned:
            self.aligned = True
            pos = round((now - self.next_step) / (60 / self.bpm / 4)) + self.step
            shift = (8 - round(pos / 4) * 4) % 16
            if shift:
                self.step += shift
                print(f"one-drop: moved bar by {shift} steps", flush=True)
        if note == KICK and self.last_beat is not None:
            q = 60 / self.bpm
            err = now - self.last_beat
            if err > q / 2:
                err -= q
            if abs(err) < q / 4:
                self.next_step += err * PHASE_PULL
        if note == SNARE:
            self.throw = True
        if note in TOMS:
            self.drop_bar = self.step // 16
        return []

    def tick(self, now):
        out = []
        for h in [h for h in self.held if h[0] <= now]:
            self.held.remove(h)
            out.append([0x80 | h[1], h[2], 0])
        self.onsets = [t for t in self.onsets if now - t < WINDOW]
        if self.bpm and self.onsets and now - self.onsets[-1] > 8 * 60 / self.bpm:
            out += self.silence()
            self.__init__()
            print("stopped", flush=True)
            return out
        est = tempo.estimate(self.onsets) if not self.running and len(self.onsets) >= 4 else None
        if est:
            self.bpm = est if self.bpm is None else self.bpm + (est - self.bpm) * 0.5
        while self.echo_cc and now >= self.echo_cc[0][0]:
            out.append([0xB0 | SKANK_CH, ECHO_CC, self.echo_cc.pop(0)[1]])
        if self.cue == "stop":
            out += self.silence()
            self.__init__()
            print("stopped by cue", flush=True)
            return out
        if not self.running and self.cue is not None:
            self.next_step, self.cue, self.aligned = self.cue, None, True
            self.running = True
            out += [[0xB0 | SKANK_CH, ECHO_CC, ECHO_BASE], [0xB0 | SKANK_CH, VERB_CC, VERB]]
            print(f"start {self.bpm:.1f} bpm", flush=True)
        if self.running and now >= self.next_step:
            if self.step % 4 == 0:
                self.last_beat = now
            out += self.play(now)
            self.step += 1
            self.next_step += 60 / self.bpm / 4
        return out

    def throw_echo(self, now, beats):
        q = 60 / self.bpm
        self.echo_cc = [(now + beats * q, 16), (now + (beats + 1) * q, ECHO_BASE)]
        return [[0xB0 | SKANK_CH, ECHO_CC, ECHO_THROW]]

    def play(self, now):
        s, bar = self.step % 16, self.step // 16
        chord, bass = CHORDS[bar % 2], BASS[bar % 2]
        six = 60 / self.bpm / 4
        move = (bar // 8) % 3 if bar % 8 == 7 else None
        out = []
        if self.drop_bar is not None and bar > self.drop_bar:
            self.drop_bar = None
        if s == 0 and bar % 8 == 0:
            print(f"bar {bar}", flush=True)
        if s in bass and self.drop_bar is None and move != 2:
            n, length = bass[s]
            out += self.note(now, BASS_CH, n, 100, length * six * 0.9)
        if s in SKANK and move not in (0, 2):
            if s == 12 and (move == 1 or bar % 2 == 1):
                out += self.throw_echo(now, 4)
            for n in chord:
                out += self.note(now, SKANK_CH, n, 75, six * 0.6)
        if s % 2 == 0 and self.throw:
            self.throw = False
            out += self.throw_echo(now, 4)
            for n in chord:
                out += self.note(now, SKANK_CH, n + 12, 70, six * 0.6)
        if s in BUBBLE and self.drop_bar is None and move is None:
            for n in chord[1:]:
                out += self.note(now, ORGAN_CH, n, 50, six * 0.7)
        return out

def demo():
    q = 60 / 70
    d, t, sent = Dub(), 0.0, []
    hits = [(i * q / 4, SNARE) for i in range(4)]
    hits += [(q + 4 * q * b + 2 * q, KICK) for b in range(2)] + [(q + 4 * q * b + 2 * q, SNARE) for b in range(2)]
    cue = q + 8 * q
    hits += [(cue, KICK), (cue + 0.01, SNARE), (cue + 0.02, 43)]
    hits += [(cue + 4 * q * b + 2 * q + (0.008 if b % 2 else -0.008), n) for b in range(12) for n in (KICK, SNARE)]
    stop = cue + 48 * q + q
    hits += [(stop, KICK), (stop + 0.01, SNARE), (stop + 0.02, 43)]
    hits.sort()
    kick_steps, started_bpm = [], None
    for now, n in hits:
        while t < now:
            sent += [(t, m) for m in d.tick(t)]
            t += 0.002
            if d.running and started_bpm is None:
                started_bpm = d.bpm
        d.hit(now, n)
        if d.running and n == KICK and cue + q < now < stop:
            kick_steps.append((round((now - d.next_step) / (q / 4)) + d.step) % 16)
    while t < stop + 1:
        sent += [(t, m) for m in d.tick(t)]
        t += 0.002
    first_note = min(t0 for t0, m in sent if m[0] >> 4 == 9)
    assert abs(first_note - cue) < 0.05, (first_note, cue)
    assert started_bpm and abs(started_bpm - 70) < 2 and d.bpm is None, started_bpm
    assert kick_steps and all(k == 8 for k in kick_steps), kick_steps
    ons = [(t0, m) for t0, m in sent if m[0] >> 4 == 9]
    assert any(m[0] & 15 == BASS_CH for _, m in ons) and any(m[0] & 15 == SKANK_CH and m[2] == 70 for _, m in ons)
    ccs = [m[2] for _, m in sent if m[0] == 0xB0 | SKANK_CH and m[1] == ECHO_CC]
    assert ECHO_THROW in ccs and ccs[-1] == ECHO_BASE, ccs
    assert not d.running and not d.held
    assert not [m for t0, m in sent if t0 > stop + 0.05 and m[0] >> 4 == 9]
    print("ok")


def run():
    ins, outs = rtmidi.MidiIn(), rtmidi.MidiOut()
    ins.open_port(ins.get_ports().index("Deluge Port 1"))
    outs.open_port(outs.get_ports().index("Deluge Port 1"))
    d = Dub()
    try:
        while True:
            now = time.perf_counter()
            while (msg := ins.get_message()):
                m = msg[0]
                if len(m) == 3 and m[0] == 0x90 | DRUM_CH and m[2] > 0:
                    d.hit(now, m[1])
            for m in d.tick(now):
                outs.send_message(m)
            time.sleep(0.0005)
    finally:
        for m in d.silence():
            outs.send_message(m)


if __name__ == "__main__":
    demo() if "--test" in sys.argv else run()
