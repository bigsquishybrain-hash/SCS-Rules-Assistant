# SCS Rules Assistant

Offline rules assistant for Multi-Man Publishing's Standard Combat Series: series rules v18 plus 19 games' exclusive rules, errata, notes and scenarios. Pick a game and scenario, switch optional rules on, and read only what applies. Open `index.html` or host it on GitHub Pages.

Text is extracted automatically from the PDFs; the PDFs are the authority. To rebuild:

1. `python3 tools/build_data.py <text-dir> data/scs-data.json`, then `tools/curate.py`.
2. `python3 tools/fixups.py data/scs-data.json` repairs the extraction. It reads `sop.py` (every game's turn sequence), `series.py` (series rules) and `extras.py` (hand repairs, tables).
3. `python3 tools/build_site.py` puts the data into `tools/app_template.html` and writes `index.html`. Edit the template, never `index.html`.
4. Bump `VERSION` in `sw.js`.

Rules marked as a summary were condensed from MMP's posted rulebooks because the extraction missed them. Combat and barrage tables are typed in `tools/tables.py` and `tools/extras.py` from each rulebook's chart page, with errata applied. `python3 tools/build_charts.py <pdf-folder>` makes the pictures in `charts/`. Crusader and Gazala print their tables on the map, so they have none here.

The Tables tab has a **Clear all** button. Its code is the `clear.js` block at the end of the template, shared with the other Rules Desks; only `CLEAR_CFG` differs.

`tools/phase_rules.py` says which rules show under each turn phase, which optional rules get a switch, and the easy-to-forget reminders. The barrage and Kill Roll numbers per game are `RATING` in `tools/extras.py`.
