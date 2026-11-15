import assert from "node:assert";
import { problems, describe, visible } from "./path.js";
const names = { "brent-drone": "Brent Drone", dub: "Dub" };
const song = {
  nodes: [{ id: "a", mode: "brent-drone", note: "8 bars" }, { id: "b", mode: "dub" }, { id: "c", mode: "brent-drone" }],
  links: [{ from: "a", to: "b", transition: "echo-wash", note: "build" }, { from: "a", to: "c", transition: "hard cut on bar 1" }, { from: "b", to: "c", transition: "drop-to-drone" }] };
assert.deepEqual(problems(song, Object.keys(names)), []);
assert.deepEqual(describe(song, names), [
  "Brent Drone (8 bars) -> [echo-wash: build] -> Dub",
  "Brent Drone (8 bars) -> [hard cut on bar 1] -> Brent Drone",
  "Dub -> [drop-to-drone] -> Brent Drone"]);
assert.equal(problems({ nodes: [{ id: "x", mode: "nope" }], links: [{ from: "x", to: "y" }] }, ["dub"]).length, 2);
const v = visible(song, [{ id: "brent-drone", soundcloud: "x" }, { id: "dub" }]);
assert.deepEqual(v.nodes.map(n => n.id), ["a", "c"]);
assert.deepEqual(v.links.map(l => l.to), ["c"]);
console.log("arrangement ok");
