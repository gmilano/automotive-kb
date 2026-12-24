#!/usr/bin/env python3
"""Tests for the p1152 altitude gate. Run: python3 -I altitude_gate_test.py

NOTE: `-I` strips the script's own directory from sys.path (education `p1149` learned this
the hard way), so it is reinserted from __file__ before importing the module under test.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import altitude_gate as g  # noqa: E402

fails = []


def check(name, cond):
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond:
        fails.append(name)


# 1. The shift must be positive in at least two regions for 111-L3 to be structural.
check("shift is positive in >=2 regions", len(g.regions_where_altitude_matters()) >= 2)

# 2. North America is the designed counter-case to education: state altitude yields ZERO.
check("North America state altitude == 0",
      g.MEASUREMENTS["North America"]["brief_altitude"] == ("state", 0))

# 3. The negative control: the zero must be EXPLAINED, not merely empty.
check("negative control holds (zero is informed)", g.negative_control_held())

# 4. A region whose two altitudes agree must contribute no shift (LATAM: 1 and 1).
check("LATAM contributes no shift", g.altitude_shift("LATAM") == 0)

# 5. The verdict function must say STRUCTURAL on this data.
check("111-L3 verdict is STRUCTURAL", g.verdict_111_L3()[0] == "STRUCTURAL")

# 6. Control: a fabricated single-mover dataset must degrade to LOCAL-PECULIARITY,
#    so the verdict is not hardcoded to the answer this pass wants.
saved = dict(g.MEASUREMENTS)
try:
    g.MEASUREMENTS = {
        "APAC": dict(saved["APAC"]),
        "EMEA": {**saved["EMEA"], "actual_altitude": ("supranational", 1)},
    }
    check("fabricated single-mover degrades to LOCAL-PECULIARITY",
          g.verdict_111_L3()[0] == "LOCAL-PECULIARITY")
finally:
    g.MEASUREMENTS = saved

# 7. The five canonical regions, exactly - closed vocabulary.
check("closed region vocabulary is the canonical five",
      g.CANONICAL_REGIONS == ("North America", "EMEA", "APAC", "LATAM", "Global"))

# 8. The Americas must be the rating-only pair on this plane.
check("instrument-class split puts both Americas in rating-only",
      g.instrument_class_split()["voluntary_rating_only"] == ["LATAM", "North America"])

print()
print("RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILURE(S): {fails}")
sys.exit(1 if fails else 0)
