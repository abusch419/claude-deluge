export const TRANSITIONS = ["echo-wash", "drop-to-drone", "hard cut on bar 1"];

export function problems(song, modeIds) {
  const ids = new Set(song.nodes.map(n => n.id));
  const out = [];
  for (const n of song.nodes) if (!modeIds.includes(n.mode)) out.push(`node ${n.id} uses unknown mode ${n.mode}`);
  for (const l of song.links) if (!ids.has(l.from) || !ids.has(l.to)) out.push(`cable ${l.from}->${l.to} points at a missing node`);
  return out;
}

export function describe(song, names) {
  const byId = Object.fromEntries(song.nodes.map(n => [n.id, n]));
  const label = n => names[n.mode] + (n.note ? ` (${n.note})` : "");
  return song.links.map(l => `${label(byId[l.from])} -> [${l.transition}${l.note ? ": " + l.note : ""}] -> ${label(byId[l.to])}`);
}

export function visible(song, modes) {
  const shown = new Set(modes.filter(m => m.soundcloud).map(m => m.id));
  const nodes = song.nodes.filter(n => shown.has(n.mode)), ids = new Set(nodes.map(n => n.id));
  return { nodes, links: song.links.filter(l => ids.has(l.from) && ids.has(l.to)) };
}
