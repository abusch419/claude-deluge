# Mode Composer

Alex's arranging board. Run `python3 server.py` here, open http://localhost:8765. It never sends anything to the Deluge or mixer.

How to read this: `songs/current.json` is the live arrangement, autosaved on every edit: `{"nodes":[{"id","mode","x","y","note"}], "links":[{"from","to","transition","note"}]}`. `mode` is an id from `modes.json` (a mode can appear many times); `from`/`to` are node ids; a node can have several cables out (alternatives). `node selfcheck.mjs` checks the logic; `describe()` in `path.js` turns it into readable lines.

Modes = the SoundCloud archive. A mode shows in the composer only if its `modes.json` entry has a `soundcloud` URL (the private playlist "live synth engine generation" plus `docs/archive.md` are the source of truth; the track title on SoundCloud is the mode name). A new mode = a SoundCloud upload + a `modes.json` entry with its `soundcloud` URL. Modes without one stay in the file but are hidden, and cables to them are skipped. Chain modes with the "Chain →" button (click it, then the start tile, then the destination) or by dragging a tile's dot onto another; shift-click still works.
