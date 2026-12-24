#!/usr/bin/env python3
"""p1153 dependency-gate — pase 56 / automotive KB.

WHY THIS EXISTS
---------------
`pase 56` found that on the seat-belt-reminder plane the open supply declares a
PERMISSIVE grant (MIT) while standing on an AGPL-3.0 dependency (Ultralytics
YOLOv5/v8/v11). The declared grant is therefore on the WRONG ARTEFACT: it covers
the thin wrapper, not the model code that does the work.

No prior gate in this KB catches that. `p1088-grant-gate` adjudicates the LICENSE
file's operative text; it is correct and it is not enough, because a correct
reading of a correct LICENSE file still reports MIT for a repository whose
runtime is AGPL.

ADJUDICATION RULES (deliberately conservative)
----------------------------------------------
1. Liveness is `git ls-remote` ONLY. `curl -sI` is a CONSTANT FUNCTION through
   this proxy (education 111-L1, replicated in automotive p1153: byte-identical
   response for commaai/openpilot and an invented slug) and is never used.
2. The default branch is RESOLVED with `git ls-remote --symref HEAD`, never
   guessed. COVESA/vehicle_signal_specification is `master`; `main` 404s.
3. The grant is adjudicated from OPERATIVE TEXT, never from the token "MIT"
   (education 110-L1) and never from `grep -w MIT` (education 110-A2).
4. A missing LICENSE is `UNRESOLVED`, never "permissive by omission".
5. Dependency copyleft is reported SEPARATELY from the declared grant. The gate
   never overwrites one with the other; it emits BOTH and names the conflict.
"""
import json, re, subprocess, sys, urllib.request, pathlib

AGPL_DEPS = {
    "ultralytics": "AGPL-3.0",   # YOLOv5 (v7.0+), YOLOv8, YOLOv11, YOLO26
    "yolov5": "AGPL-3.0",
    "super-gradients": "Apache-2.0-with-YOLO-NAS-restriction",
}
DEP_FILES = ("requirements.txt", "pyproject.toml", "package.json", "environment.yml")

# ORDER IS LOAD-BEARING AND WAS WRONG ONCE.
#
# p1153 caught its own gate reporting ultralytics/ultralytics (34 523 B,
# sha256-12 0d96a4ff68ad, header "GNU AFFERO GENERAL PUBLIC LICENSE Version 3")
# as GPL-3.0, because the AGPL-3.0 text contains the BARE phrase
# "GNU General Public License" five times (preamble + the section 13 interop
# clause) in addition to "GNU Affero General Public License" ten times.
# AGPL-3.0's phrase set is a SUPERSET of GPL-3.0's, so any adjudicator that
# tests GPL before AGPL silently reports AGPL code as GPL -- i.e. it
# UNDERSTATES the obligation, which is the dangerous direction of error.
#
# Two defences, both required:
#   1. AGPL-3.0 is tested FIRST.
#   2. The GPL signatures carry an explicit exclusion on "affero".
GRANT_SIGNATURES = (
    # (spdx, required phrases -- ALL must be present, forbidden phrases)
    ("AGPL-3.0", ("gnu affero general public license",), ()),
    ("MIT", ("permission is hereby granted, free of charge",
             "without restriction"), ()),
    ("Apache-2.0", ("apache license", "terms and conditions for use, reproduction"), ()),
    ("MPL-2.0", ("mozilla public license", "this source code form is subject"), ()),
    ("GPL-3.0", ("gnu general public license", "version 3"), ("affero",)),
    ("GPL-2.0", ("gnu general public license", "version 2"), ("affero",)),
    ("BSD-3-Clause", ("redistributions of source code must retain",
                      "neither the name of"), ()),
    ("BSD-2-Clause", ("redistributions of source code must retain",), ()),
)


def sh(args, timeout=60):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout
    except Exception:
        return 255, ""


def live_and_branch(slug):
    """Liveness + default branch in ONE ls-remote. Returns (live, branch)."""
    rc, out = sh(["git", "ls-remote", "--symref",
                  f"https://github.com/{slug}", "HEAD"])
    if rc != 0:
        return False, None
    m = re.search(r"ref:\s+refs/heads/(\S+)\s+HEAD", out)
    return True, (m.group(1) if m else None)


def fetch(slug, branch, path):
    url = f"https://raw.githubusercontent.com/{slug}/{branch}/{path}"
    try:
        with urllib.request.urlopen(url, timeout=45) as r:
            if r.status != 200:
                return None
            return r.read()
    except Exception:
        return None


def adjudicate_grant(blob):
    """Grant from OPERATIVE TEXT. Never from the token 'MIT'."""
    if blob is None:
        return "UNRESOLVED", 0
    txt = blob.decode("utf-8", "replace").lower()
    if len(txt.strip()) < 80:
        return "UNRESOLVED", len(blob)
    for spdx, phrases, forbidden in GRANT_SIGNATURES:
        if all(p in txt for p in phrases) and not any(f in txt for f in forbidden):
            return spdx, len(blob)
    return "UNRESOLVED", len(blob)


def scan_dependencies(slug, branch):
    """Return {dep: spdx} for copyleft-bearing deps found in manifests."""
    found = {}
    for fname in DEP_FILES:
        blob = fetch(slug, branch, fname)
        if blob is None:
            continue
        txt = blob.decode("utf-8", "replace").lower()
        for dep, spdx in AGPL_DEPS.items():
            if re.search(r"(^|[\s\"'=<>,\[])" + re.escape(dep) + r"($|[\s\"'=<>,\]~^])", txt, re.M):
                found[dep] = spdx
    return found


def verdict(declared, deps):
    if not deps:
        return "CLEAN" if declared not in ("UNRESOLVED",) else "UNRESOLVED"
    permissive = declared in ("MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause")
    if permissive:
        return "GRANT_ON_WRONG_ARTEFACT"
    if declared == "UNRESOLVED":
        return "UNRESOLVED_WITH_COPYLEFT_DEP"
    return "CONSISTENT_COPYLEFT"


def probe(slug):
    live, branch = live_and_branch(slug)
    if not live:
        return {"slug": slug, "live": False, "verdict": "DEAD"}
    blob = None
    for name in ("LICENSE", "LICENSE.txt", "LICENSE.md", "COPYING", "LICENCE"):
        blob = fetch(slug, branch, name)
        if blob is not None:
            break
    declared, nbytes = adjudicate_grant(blob)
    deps = scan_dependencies(slug, branch)
    return {"slug": slug, "live": True, "branch": branch,
            "declared_grant": declared, "licence_bytes": nbytes,
            "copyleft_dependencies": deps, "verdict": verdict(declared, deps)}


if __name__ == "__main__":
    slugs = sys.argv[1:]
    if not slugs:
        p = pathlib.Path(__file__).with_name("slugs.txt")
        slugs = [l.strip() for l in p.read_text().splitlines()
                 if l.strip() and not l.startswith("#")]
    out = [probe(s) for s in slugs]
    print(json.dumps(out, indent=1))
