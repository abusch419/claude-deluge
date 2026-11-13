export const TRANSITIONS = ["echo-wash", "drop-to-drone", "hard cut on bar 1"];

export function nextStep(song, current) {
  const outs = song.links.filter(l => l.from === current);
  return outs.length ? outs[0] : null;
}

export function walk(song, start, max = 50) {
  const steps = [start];
  let cur = start;
  for (let i = 0; i < max; i++) {
    const l = nextStep(song, cur);
    if (!l) break;
    cur = l.to;
    steps.push(l.transition, cur);
    if (cur === start) break;
  }
  return steps;
}
