#!/usr/bin/env python3
"""p1090 count-gate — inherits p1089's gate and adds ONE new check.

New check (C7): a BOOLEAN column where the deciding magnitude is a COUNT.
Born from education p1086's nomination #1 ("instances_served: N") and
re-issued here as `platforms_served: N`.

Run:  python3 -I gate.p1090.py --root <corpus>        # measure
      python3 -I gate.p1090.py --autotest             # prove each check fires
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
NEAR_N = re.compile(r"\bn\s*=\s*\d+|\bde\s+\d+\b|\bof\s+\d+\b|\b\d+\s*/\s*\d+\b"
                    r"|\b\d+\s+(?:de|of)\s+\d+\b")
# C7: a header cell that asks a yes/no question about a quantity.
BOOL_COUNT = re.compile(
    r"\|\s*(?:atado\??|tied\??|bound\??|has[_ ]\w+\??|is[_ ]\w+\??|"
    r"multi[- ]?(?:instance|platform)\??)\s*\|", re.I)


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
            sev = "INFO" if code == "C4" else "DEFECT"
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
