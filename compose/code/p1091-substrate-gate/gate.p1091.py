#!/usr/bin/env python3
"""p1091 substrate-gate — inherits p1090's gate UNCHANGED and adds ONE new check.

New check (C8, reported as INFO, never as a DEFECT): a LICENCE VERDICT published
WITHOUT PROVENANCE. This KB's oldest law is "read the blob, not the badge", and
pase 48 found the sharpest case yet for it: farzadnadiri/DriverStateNet carries a
1,402 B file whose MIT grant, conditions and warranty are all three canonical and
intact, and GitHub's own API labels the repository NOASSERTION. The badge and the
bytes disagree, and only the bytes were read.

C8 therefore measures how much of this corpus states a licence inside a table row
while carrying NEITHER a byte count NOR a 12-hex digest beside it. It is a
MEASUREMENT of the corpus's own notation, not a defect: 47 passes wrote rows under
banner conventions (the file heads declare the sweep date and mark carried-forward
rows with the U+23F8 and U+26AA markers), so a fired C8 means "this row's verdict
cannot be re-checked from the row alone", which is true and worth counting.

Run:  python3 -I gate.p1091.py --root <corpus>        # measure
      python3 -I gate.p1091.py --autotest             # prove each check fires
"""
import argparse, pathlib, re, sys

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]

REGIONS = {"North America", "EMEA", "APAC", "LATAM", "Global"}
# Template/placeholder rows that have been compiled into KB entities before.
# A row whose first cell is a column NAME. Legitimate as a table header (a
# separator row follows it); a DEFECT when it stands alone as data.
# NOTE: `|---|---|` is a table SEPARATOR, not a placeholder. The first version
# of this check matched it and reported 871 defects, 100 % of them the
# instrument's own. Fixed before the corpus was touched (education p1086 #9).
PLACEHOLDER = re.compile(
    r"^\|\s*(nombre|name|repo|licencia|license|descripcion|descripción|description"
    r"|tbd|todo|xxx|placeholder|\.\.\.)\s*\|", re.I)
SEPARATOR = re.compile(r"^\|[\s:|-]+\|?\s*$")
URL = re.compile(r"https?://github\.com/([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+)")
PCT = re.compile(r"(\d{1,3}(?:[.,]\d+)?)\s?%")
NEAR_N = re.compile(r"\bn\s*=\s*\d+|\bde\s+\d+\b|\bof\s+(?:those\s+|the\s+)?\d+\b"
                    r"|\b\d+\s*/\s*\d+\b|\b\d+\s+(?:de|of)\s+\d+\b")
#   "of those 10" / "of the 10" are denominators too; the first version of C4
#   missed them and reported pase 48's own "10 of those 10 are MIT -- 100 %"
#   as unprovenanced. Instrument fault, fixed before the corpus.
# C7: a header cell that asks a yes/no question about a quantity.
BOOL_COUNT = re.compile(
    r"\|\s*(?:atado\??|tied\??|bound\??|has[_ ]\w+\??|is[_ ]\w+\??|"
    r"multi[- ]?(?:instance|platform)\??)\s*\|", re.I)


# C8: a licence verdict inside a table row, with no byte count and no digest.
LICENCE_TOKEN = re.compile(
    r"\b(MIT|Apache-2\.0|BSD-[23]-Clause|GPL-[23]\.0|AGPL-3\.0|LGPL-3\.0|"
    r"EPL-2\.0|MPL-2\.0|NOASSERTION)\b")
BYTES_NEAR = re.compile(r"\d[\d .,\u202f]*\s?[Bb]\b")  # lowercase `b` is used too
#   (first run of C8 missed `372 b (short form)` and reported that row as
#    unprovenanced: an instrument fault, fixed before the corpus was touched)
DIGEST_NEAR = re.compile(r"`?\b[0-9a-f]{12}\b`?")
# A licence VERDICT names a repository. A table row that merely mentions a
# licence in prose ("DVSA publishing its national system as MIT") is not a
# verdict and owes no bytes -- the first version of C8 asked it for some.
SLUG = re.compile(r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+")
# Nor is a TIER SUMMARY a verdict: "2 x MIT, 1 x none" counts licences, it does
# not assert one, and the per-row verdicts live elsewhere with their bytes.
MULTIPLIER = re.compile(r"\d+\s*[\u00d7x]\s*\*{0,2}(?:MIT|Apache|BSD|GPL|AGPL|LGPL|EPL|MPL|none)",
                        re.I)


def checks(text, name):
    out = []
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        if PLACEHOLDER.match(line.strip()):
            nxt = lines[i].strip() if i < len(lines) else ""
            if not SEPARATOR.match(nxt):
                out.append((f"{name}:{i}", "C1",
                            "column-name row standing alone as data (no separator follows)"))
        if BOOL_COUNT.search(line):
            out.append((f"{name}:{i}", "C7", "boolean column for a magnitude that is a COUNT"))
        if line.lstrip().startswith("|") and LICENCE_TOKEN.search(line) \
                and not BYTES_NEAR.search(line) and not DIGEST_NEAR.search(line) \
                and SLUG.search(line) and not MULTIPLIER.search(line):
            out.append((f"{name}:{i}", "C8",
                        "licence verdict in a table row with no byte count and no digest"))
    # C2 frontmatter
    if not text.startswith("---\n"):
        out.append((name, "C2", "missing YAML frontmatter"))
    else:
        fm = text.split("---", 2)[1]
        m = re.search(r"^region:\s*(.+)$", fm, re.M)
        if not m:
            out.append((name, "C3", "no region field"))
        else:
            for part in re.split(r"\||,", m.group(1)):
                if part.strip() and part.strip() not in REGIONS:
                    out.append((name, "C3", f"region outside closed vocab: {part.strip()!r}"))
    # C4 bare percentages with no locatable n on the same line
    bare = naked = 0
    for i, line in enumerate(text.splitlines(), 1):
        if PCT.search(line):
            bare += 1
            if not NEAR_N.search(line):
                naked += 1
    if bare:
        out.append((name, "C4", f"percentages={bare} without locatable n={naked} "
                               f"({100.0*naked/bare:.1f}% — CEILING, see note)"))
    # C5 addresses. An address inside a code span is the corpus QUOTING a
    # template to warn about it, not publishing it as data: the first version
    # of this check flagged 3 such quotes, 100 % of them the instrument's own.
    for i, line in enumerate(text.splitlines(), 1):
        outside = re.sub(r"`[^`]*`", "", line)
        for owner, repo in URL.findall(outside):
            if owner.lower() in {"owner", "user", "org"} or repo.lower() in {"repo", "name"}:
                out.append((f"{name}:{i}", "C5", f"template address {owner}/{repo}"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root")
    ap.add_argument("--autotest", action="store_true")
    a = ap.parse_args()
    if a.autotest:
        return autotest()
    root = pathlib.Path(a.root)
    total = 0
    for f in FILES:
        p = root / f
        if not p.exists():
            print(f"MISSING {f}"); total += 1; continue
        t = p.read_text(encoding="utf-8")
        assert t.strip(), f"{f} is EMPTY — corpus root resolved wrong?"
        for where, code, msg in checks(t, f):
            sev = "INFO" if code in ("C4", "C8") else "DEFECT"
            if sev == "DEFECT":
                total += 1
            print(f"{sev} {code} {where}: {msg}")
    print(f"total_defectos = {total}")
    return 0 if total == 0 else 1


def autotest():
    cases = [
        ("| Nombre | Repo | Licencia |", "C1", True),
        ("| Nombre | Repo | Licencia |\n|---|---|---|", "C1", False),
        ("|---|---|---|", "C1", False),
        ("| OpenDriveVLA | github | MIT |", "C1", False),
        ("| repo | atado? | stars |", "C7", True),
        ("| repo | platforms_served | stars |", "C7", False),
        ("| repo | tied? | n |", "C7", True),
        ("| repo | multi-platform? | n |", "C7", True),
        ("| x | `a/b` **MIT** | 12 | ok |", "C8", True),
        ("| x | **MIT** 1,076 B | 12 | ok |", "C8", False),
        ("| x | **MPL-2.0**, 372 b (short form) | 12 | ok |", "C8", False),
        ("| tier | `a/b`, `c/d` | 2 | 2 \u00d7 MIT, 1 \u00d7 none |", "C8", False),
        ("| 4 | PTI / MOT | DVSA published its system as MIT |", "C8", False),
        ("| x | `a/b` | **Apache-2.0** | 12 |", "C8", True),
        ("| x | **MIT** `0e08257ea07c` | 12 | ok |", "C8", False),
        ("prose saying MIT with no table pipe at all", "C8", False),
        ("see https://github.com/owner/repo here", "C5", True),
        ("see https://github.com/Infineon/radar-bgt60 here", "C5", False),
    ]
    fired = silent = 0
    for line, code, expect in cases:
        body = "---\nindustry: automotive\nregion: Global\n---\n" + line + "\n"
        got = any(c == code for _, c, _ in checks(body, "t"))
        ok = got == expect
        (globals().__setitem__("_", None))
        if expect: fired += 1
        else: silent += 1
        print(f"{'OK  ' if ok else 'FAIL'} {code} expect={'FIRE' if expect else 'SILENT'} :: {line}")
        if not ok:
            return 1
    # region vocabulary
    for val, expect in [("LATAM", False), ("Latam", True), ("Brazil", True),
                        ("Europe", True), ("North America", False)]:
        body = f"---\nindustry: automotive\nregion: {val}\n---\n"
        got = any(c == "C3" for _, c, _ in checks(body, "t"))
        print(f"{'OK  ' if got == expect else 'FAIL'} C3 region={val!r} "
              f"expect={'FIRE' if expect else 'SILENT'}")
        if got != expect:
            return 1
        if expect: fired += 1
        else: silent += 1
    # empty-corpus assertion
    print(f"autotest: {fired + silent} controls, {fired} FIRE, {silent} SILENT")
    return 0


if __name__ == "__main__":
    sys.exit(main())
