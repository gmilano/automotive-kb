#!/usr/bin/env python3
"""Tests for p1153 dependency-gate. Run: python3 -I dependency_gate_test.py

NOTE ON `python3 -I`: -I strips the script's own directory from sys.path
(education p1149 recorded this the hard way), so it is re-inserted from
__file__ before the import.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dependency_gate import adjudicate_grant, scan_dependencies, verdict  # noqa: E402

fails = []


def check(name, got, want):
    global fails
    if got != want:
        fails.append(f"{name}: got {got!r}, want {want!r}")
    print(("PASS  " if got == want else "FAIL  ") + name)


# 1. An MIT grant that NEVER CONTAINS THE TOKEN "MIT" must still adjudicate MIT.
#    (education 110-L1: never grep for the name of the licence.)
mit_without_token = b"""Copyright (c) 2026 Nobody

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
"""
assert b"MIT" not in mit_without_token, "fixture is invalid: it contains the token"
check("MIT grant with no 'MIT' token", adjudicate_grant(mit_without_token)[0], "MIT")

# 2. A short verse must be UNRESOLVED, never permissive by omission.
check("34-byte verse is UNRESOLVED", adjudicate_grant(b"Roses are red, violets are blue.")[0], "UNRESOLVED")

# 3. A missing LICENSE (None) is UNRESOLVED, never "no restrictions".
check("absent LICENSE is UNRESOLVED", adjudicate_grant(None)[0], "UNRESOLVED")

# 4. MPL-2.0 must not be mistaken for permissive (COVESA VSS is MPL-2.0,
#    refuting pase 56's own sealed prediction 56-P5b that it is Apache-2.0).
mpl = b"""Mozilla Public License Version 2.0
==================================
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. Definitions and conditions follow in full below.
"""
check("MPL-2.0 adjudicated", adjudicate_grant(mpl)[0], "MPL-2.0")

# 5. THE GATE'S REASON FOR EXISTING: permissive declared grant + AGPL dependency
#    must be GRANT_ON_WRONG_ARTEFACT, not "MIT".
check("MIT + ultralytics dep", verdict("MIT", {"ultralytics": "AGPL-3.0"}),
      "GRANT_ON_WRONG_ARTEFACT")

# 6. Copyleft declared + copyleft dep is CONSISTENT, not a finding.
check("GPL-3.0 + ultralytics dep", verdict("GPL-3.0", {"ultralytics": "AGPL-3.0"}),
      "CONSISTENT_COPYLEFT")

# 7. No dependency manifest at all must not manufacture a conflict.
check("MIT, no deps", verdict("MIT", {}), "CLEAN")

# 8. Substring must NOT match: 'ultralytics-stub-notreal' is a different package,
#    and 'myultralytics' must not trip the scanner either.
import dependency_gate as dg
fake = b"myultralytics==1.0\nultralyticsfork>=2\n"
hits = {}
for dep, spdx in dg.AGPL_DEPS.items():
    import re
    if re.search(r"(^|[\s\"'=<>,\[])" + re.escape(dep) + r"($|[\s\"'=<>,\]~^])",
                 fake.decode().lower(), re.M):
        hits[dep] = spdx
check("substring deps do NOT match", hits, {})

# 9. REGRESSION, and the reason the gate was wrong once: the REAL Ultralytics
#    LICENSE (34 523 B) must adjudicate AGPL-3.0, never GPL-3.0. AGPL-3.0's
#    phrase set is a SUPERSET of GPL-3.0's.
agpl = (pathlib.Path(__file__).resolve().parent / "fixtures" / "agpl3_ultralytics.txt").read_bytes()
assert len(agpl) == 34523, f"fixture changed: {len(agpl)} B"
assert agpl.lower().count(b"gnu general public license") >= 5, "fixture must contain the BARE GPL phrase"
check("real AGPL-3.0 text is not GPL-3.0", adjudicate_grant(agpl)[0], "AGPL-3.0")

# 10. A real GPL-3.0 document (no 'affero' anywhere) must still adjudicate GPL-3.0,
#     so defence #2 does not break the true positive.
gpl3 = b"""                    GNU GENERAL PUBLIC LICENSE
                       Version 3, 29 June 2007
 Copyright (C) 2007 Free Software Foundation, Inc.
 Everyone is permitted to copy and distribute verbatim copies of this
 license document, but changing it is not allowed.
"""
assert b"ffero" not in gpl3
check("true GPL-3.0 still adjudicates", adjudicate_grant(gpl3)[0], "GPL-3.0")

print()
if fails:
    print("FAILURES:")
    for f in fails:
        print("  - " + f)
    sys.exit(1)
print("ALL 10 ASSERTIONS PASS")
