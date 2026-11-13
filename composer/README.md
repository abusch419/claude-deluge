# Mode Composer

Alex's arranging board. Run `python3 server.py` here, open http://localhost:8765. It never sends anything to the Deluge or mixer.

How to read this: `songs/current.json` is the live arrangement, autosaved on every edit: `{"nodes":[{"id","mode","x","y","note"}], "links":[{"from","to","transition","note"}]}`. `mode` is an id from `modes.json` (a mode can appear many times); `from`/`to` are node ids; a node can have several cables out (alternatives). `node selfcheck.mjs` checks the logic; `describe()` in `path.js` turns it into readable lines.
