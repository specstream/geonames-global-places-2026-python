#!/usr/bin/env python3
"""Zero dependency Python CLI to explore SpecStream's GeoNames Global Places 2026 CC BY 4.0 sample."""

import collections
import csv
import io
import sys
import urllib.request

CSV_URL = "https://huggingface.co/datasets/SpecStreamAI/geonames-global-places-2026/resolve/main/geonames-global-places-2026.csv"


def main() -> int:
    req = urllib.request.Request(CSV_URL, headers={"User-Agent": "specstream-explore/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode("utf-8", "replace")
    rows = list(csv.DictReader(io.StringIO(text)))
    print(f"Dataset: GeoNames Global Places 2026")
    print(f"Sample rows loaded: {len(rows):,} (from 13,484,630 live records at https://specstream.ai/data/place)")
    if rows:
        print("Columns:", ", ".join(rows[0].keys()))
        counts = collections.Counter((r.get("country_name") or "Unknown").strip() for r in rows)
        print("\nTop values for country_name:")
        for val, cnt in counts.most_common(10):
            print(f"  {val}: {cnt:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
