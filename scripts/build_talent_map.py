#!/usr/bin/env python3
"""Check talent_map.json and embed it in talent-map.html. Run after editing the data."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ("id", "area", "geo_level", "geo", "metric", "metric_label", "unit", "period", "source_name", "source_url")


def main():
    rows = json.loads((ROOT / "talent_map.json").read_text(encoding="utf-8"))
    errors, seen = [], set()
    for r in rows:
        missing = [k for k in REQUIRED if not r.get(k)]
        if missing:
            errors.append(f"{r.get('id')}: missing {', '.join(missing)}")
        if r.get("id") in seen:
            errors.append(f"{r['id']}: duplicate id")
        seen.add(r.get("id"))
        if not isinstance(r.get("verified"), bool):
            errors.append(f"{r.get('id')}: verified must be true or false")
        if r.get("value") is None and not r.get("value_text"):
            errors.append(f"{r.get('id')}: needs value or value_text")
        if not str(r.get("source_url")).startswith("http"):
            errors.append(f"{r.get('id')}: source_url is not a web link")
    if errors:
        raise SystemExit("\n".join(errors))

    # The page does not use these fields, and empty ones only add weight.
    slim = [{k: v for k, v in r.items() if k not in ("id", "source_type") and v not in (None, "")} for r in rows]
    data = json.dumps(slim, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = ROOT / "talent-map.html"
    html = page.read_text(encoding="utf-8")
    html, n = re.subn(r"(var DATA=/\*DATA\*/).*?(/\*END\*/;)", lambda m: m[1] + data + m[2], html, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("DATA marker not found in talent-map.html")
    page.write_text(html, encoding="utf-8")
    print(f"{len(rows)} figures embedded, {sum(r['verified'] for r in rows)} checked")


if __name__ == "__main__":
    main()
