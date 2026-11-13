import assert from "node:assert";
import { walk, nextStep } from "./path.js";
const song = { links: [
  { from: "brent-drone", to: "dub", transition: "drop-to-drone" },
  { from: "dub", to: "brent-drone", transition: "echo-wash" } ] };
assert.deepEqual(walk(song, "brent-drone"), ["brent-drone","drop-to-drone","dub","echo-wash","brent-drone"]);
assert.equal(nextStep(song, "latin"), null);
assert.deepEqual(walk({links: []}, "dub"), ["dub"]);
console.log("path ok");
