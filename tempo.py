import math, sys, time, rtmidi
import signal; signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(SystemExit))

DRUM_CH = 9
TRIGGER_NOTES = {35, 38, 43, 45, 48}
WINDOW = 6.0
MIN_BPM, MAX_BPM = 70, 170
PREFERRED_BPM = 105
KICK = 35
PHASE_PULL = 0.3
SNARE = 38
TOMS = {43, 45, 48}
BUILD_MAX = 8
PROGRESSION = [0, -4, -2, 5]
FILTER_CC = 74
FILTER_BASE = 45
FILTER_DECAY = 0.03
SYNTH_CH = 0
E, G, A, B, D = 40, 43, 45, 47, 50
BASS = [E, None, E, E + 12, None, E, G, None, A, None, A, None, B, None, D, B]


def estimate(onsets):
    # ponytail: brute-force comb over candidate tempos, O(n^2 * candidates); fine for a few seconds of hits
    if len(onsets) < 4:
        return None
    best, best_score = None, -1
    bpm = MIN_BPM
    while bpm <= MAX_BPM:
        sub = 60 / bpm / 2
        score = 0.0
        for i, a in enumerate(onsets):
            for b in onsets[i + 1:]:
                beats = (b - a) / sub
                err = beats - round(beats)
                if round(beats) >= 1:
                    score += math.exp(-(err * err) / 0.01)
        score *= math.exp(-((math.log2(bpm / PREFERRED_BPM)) ** 2) / 0.5)
        if score > best_score:
            best, best_score = bpm, score
        bpm += 0.5
    return best


def demo():
    def beat(bpm, pattern, bars=3):
        q = 60 / bpm
        return [bar * 4 * q + p * q for bar in range(bars) for p in pattern]

    rock = [0, 1, 2, 2.5, 3]
    assert abs(estimate(beat(100, rock)) - 100) <= 1
    eighths = [x / 2 for x in range(8)]
    assert abs(estimate(beat(120, eighths)) - 120) <= 1
    fill = beat(90, [0, 1, 2, 3], 2) + [8 * 60 / 90 + x * 60 / 90 / 4 for x in range(16)]
    assert abs(estimate(fill) - 90) <= 1
    print("ok")


def run():
    ins, outs = rtmidi.MidiIn(), rtmidi.MidiOut()
    ins.open_port(ins.get_ports().index("Deluge Port 1"))
    outs.open_port(outs.get_ports().index("Deluge Port 1"))
    onsets, bpm, next_tick, running, tick, held, last_beat = [], None, None, False, 0, None, None
    first, start_at = None, None
    cutoff, sent_cutoff, loudest = FILTER_BASE, None, 20
    build, chord, chord_bar = 0, 0, None
    try:
        while True:
            now = time.perf_counter()
            hit = kick = False
            while (msg := ins.get_message()):
                d = msg[0]
                if len(d) == 3 and d[0] == 0x90 | DRUM_CH and d[2] > 0 and d[1] in TRIGGER_NOTES:
                    if not onsets or now - onsets[-1] > 0.03:
                        onsets.append(now)
                        hit = True
                    kick = kick or d[1] == KICK
                    if d[1] in TOMS and running:
                        build = min(build + 1, BUILD_MAX)
                    if d[1] == KICK and running and round(tick / 24) % 4 == 0 and round(tick / 24) // 4 != chord_bar:
                        chord_bar = round(tick / 24) // 4
                        chord = (chord + 1) % len(PROGRESSION)
                    if d[1] == KICK and build and running and round(tick / 24) % 4 == 0:
                        build = 0
                        print('drop', flush=True)
                    if d[1] == SNARE:
                        loudest = max(loudest, d[2])
                        cutoff = max(cutoff, FILTER_BASE + (127 - FILTER_BASE) * d[2] / loudest)
                    if first is None and d[1] == KICK and not running:
                        first = now
                    print(f"{now:.3f} hit {d[1]} vel {d[2]}", flush=True)
            onsets = [t for t in onsets if now - t < WINDOW]
            if onsets and now - onsets[-1] > 3:
                onsets = []
                outs.send_message([0xFC])
                outs.send_message([0xB0 | SYNTH_CH, 123, 0])
                running, bpm, tick, held, last_beat = False, None, 0, None, None
                build, chord, chord_bar = 0, 0, None
                first, start_at = None, None
                print("stopped", flush=True)
            est = estimate(onsets) if hit else None
            if est:
                bpm = est if bpm is None else bpm + (est - bpm) * 0.3
                if not running and len(onsets) >= 8 and first is not None:
                    bar = 4 * 60 / bpm
                    start_at = first + math.ceil((now - first) / bar) * bar
                elif running and kick and last_beat is not None:
                    q = 60 / bpm
                    err = now - last_beat
                    if err > q / 2:
                        err -= q
                    if abs(err) < q / 4:
                        next_tick += err * PHASE_PULL
                print(f"{bpm:6.1f} bpm", flush=True)
            if start_at is not None and now >= start_at:
                outs.send_message([0xFA])
                running, next_tick, start_at = True, start_at, None
                print(f"{now:.3f} START", flush=True)
            if running and now >= next_tick:
                outs.send_message([0xF8])
                if tick % 24 == 0:
                    last_beat = now
                    print(f"{now:.3f} beat {tick // 24 % 4 + 1}", flush=True)
                if tick % 6 == 0:
                    if held is not None:
                        outs.send_message([0x80 | SYNTH_CH, held, 0])
                    held = BASS[(tick // 6) % 16]
                    if held is not None:
                        held += (12 if build >= 4 else 0) + PROGRESSION[chord]
                        outs.send_message([0x90 | SYNTH_CH, held, 100])
                floor = FILTER_BASE + (127 - FILTER_BASE) * build / BUILD_MAX
                cutoff = max(cutoff, floor)
                cutoff += (floor - cutoff) * FILTER_DECAY
                if round(cutoff) != sent_cutoff:
                    sent_cutoff = round(cutoff)
                    outs.send_message([0xB0 | SYNTH_CH, FILTER_CC, sent_cutoff])
                tick += 1
                next_tick += 60 / bpm / 24
            time.sleep(0.0005)
    finally:
        outs.send_message([0xFC])
        outs.send_message([0xB0 | SYNTH_CH, 123, 0])


if __name__ == "__main__":
    demo() if "--test" in sys.argv else run()
