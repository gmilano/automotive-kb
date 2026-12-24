#!/usr/bin/env python3
"""Tests for the p1152 publication gate. Run: python3 -I publication_gate_test.py

`-I` removes the script's directory from sys.path, so it is reinserted from __file__.
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publication_gate as pg  # noqa: E402

fails = []


def check(name, cond):
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond:
        fails.append(name)


def build(body, region="Global"):
    d = tempfile.mkdtemp()
    for rel in pg.FILES:
        os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
        with open(os.path.join(d, rel), "w", encoding="utf-8") as fh:
            fh.write(f"---\nindustry: automotive\nregion: {region}\nupdated: 2026-12-24\n---\n\n")
            if rel == "agents/top.md":
                fh.write(body)
    return d


# 1. FIXTURE THE BRIEF NAMES BY EXAMPLE: a Spanish template row must be caught.
d = build("| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n")
probs, _, _ = pg.scan(d)
check("catches the literal `| Nombre | Repo | Licencia |` template row",
      any("TEMPLATE ROW" in m for _, _, m in probs))

# 2. An English template row must be caught too.
d = build("| Agent | Repo | License |\n| --- | --- | --- |\n| name | repo | license |\n")
probs, _, _ = pg.scan(d)
check("catches an English template row", any("TEMPLATE ROW" in m for _, _, m in probs))

# 3. CONTROL: a real row must NOT be flagged, even though its header uses those same words.
d = build("| Agent | Repo | Licence |\n| --- | --- | --- |\n"
          "| crashmetrics | [x](https://github.com/vsk1729/crashmetrics) | **MIT** |\n")
probs, urls, _ = pg.scan(d)
check("does NOT flag a real data row", not any("TEMPLATE ROW" in m for _, _, m in probs))
check("extracts the slug from a real row", "vsk1729/crashmetrics" in urls)

# 4. The HEADER row itself must never be reported - only body rows.
check("header row is not treated as data", not any(
    "TEMPLATE ROW" in m and l == 1 for _, l, m in probs))

# 5. Region vocabulary is enforced, including near-misses the brief calls out.
for bad in ("Latam", "Europe", "Brazil"):
    d = build("text\n", region=bad)
    probs, _, _ = pg.scan(d)
    check(f"rejects region {bad!r}", any("outside closed vocabulary" in m for _, _, m in probs))

# 6. And accepts every one of the canonical five.
for good in sorted(pg.CANON):
    d = build("text\n", region=good)
    probs, _, _ = pg.scan(d)
    check(f"accepts region {good!r}", not any("closed vocabulary" in m for _, _, m in probs))

print()
print("RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILURE(S): {fails}")
sys.exit(1 if fails else 0)
