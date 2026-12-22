# ai-funding-tracker
Curated AI + future-of-work funding opportunities for think tank research teams

## AI talent and jobs map

`talent-map.html` maps where AI talent is, where it is wanted, and how work is changing.

- The page shows key findings, a country map, US states, changes over time, country profiles and all the evidence, with CSV download.
- `talent_map.json` holds the data. Every figure has a source link, period, definition and limits.
- `verified: true` means the figure was found in the cited document. `false` means it came from a search extract or secondary report, so open the source before quoting it. The country map uses only verified figures.
- Sources define AI talent differently. Compare figures only within the same `metric`.
- After editing the data, run `python3 scripts/build_talent_map.py` to check it and rebuild the page.
