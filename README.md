# SCS Rules Assistant

Offline rules assistant for Multi-Man Publishing's Standard Combat Series: series rules v18 plus 19 games' exclusive rules, errata, notes and scenarios. Pick a game and scenario, switch optional rules on, and read only what applies. Open `index.html` or host it on GitHub Pages.

Text is extracted automatically from the PDFs; the PDFs are the authority. Rebuild data with `python3 tools/build_data.py <text-dir> data/scs-data.json`, then re-inline it with the template in `tools/`.

The Tables tab has a **Clear all** button. Its code is the `clear.js` block at the end of `index.html`, shared with the other Rules Desks; only `CLEAR_CFG` differs.
