#!/usr/bin/env python3
"""p1078-mit-grant-reconciler — reconcile N138's MIT constant with pase 34's refutation.

Added automotive pase 35 (twenty-fifth pass), 2026-12-08, on the mandated-AEB plane.

CONTEXT
-------
`intel/trends.md` N138 (pase 23) published the MIT grant constant
    1,020 B / fe2a9817987f
`compose/code/p1077-mit-grant-normaliser/` (pase 34) measured six recipes on three
MIT files and concluded: "None of the six is 1,020 B. N138's constant is not
reproducible from N138's own sentence."

THIS TOOL SHOWS BOTH WERE PARTLY RIGHT, AND NAMES THE MECHANISM.
On a seven-file corpus (seven unrelated owners, three continents) the INHERITED
`anchored_ws` recipe returns EXACTLY 1,020 B / fe2a9817987f -- but only for files
whose licence text carries NO title line. The classes separate like this:

    untitled           1,020 B  fe2a9817987f   <- N138's constant, reproduced
    titled             1,032 B  7c9b48b52dec   <- +12 B, exactly "MIT License\\n"
    wrapped notice     1,049 B  1353ed3fa3ae   <- +17 B of the HOLDER's name

So pase 34's three files were all in the `titled` class: its refutation was
SAMPLE-LOCAL, not a defect in N138. The inherited recipe has one real defect,
which the third class exposes: its copyright anchor is LINE-oriented, so a
copyright notice that WRAPS onto a second line leaks the holder's name into the
normalised grant.

Fixing both structural facts -- drop the optional title line, drop the WHOLE
notice block rather than one line -- converges all seven files on
1,020 B / fe2a9817987f.

This file EXTENDS the inherited module by importing it. It does not copy it.
Run offline:  python3 -I reconciler.py --self-test
On real files: python3 -I reconciler.py LICENSE_A LICENSE_B ...
"""
from __future__ import annotations

import hashlib
import importlib.util
import os
import re
import sys

# ---------------------------------------------------------------- inherited module

INHERITED_REL = os.path.join(
    os.pardir, "p1077-mit-grant-normaliser", "grant_normaliser.py"
)


def load_inherited():
    """Import pase 34's normaliser. Returns the module, or None if absent.

    We IMPORT rather than copy so that a correction to the inherited recipe
    propagates here instead of silently diverging.
    """
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), INHERITED_REL)
    path = os.path.normpath(path)
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location("grant_normaliser_p1077", path)
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- measurement

TITLE_RE = re.compile(r"\s*(the\s+)?mit\s+licen[cs]e(\s*\(mit\))?\s*\Z", re.I)
COPYRIGHT_RE = re.compile(r"\s*(copyright|\(c\)|©)", re.I)
# MIT's operative attribution clause. If a recipe deletes this, the recipe is wrong.
ATTRIBUTION_ANCHOR = "above copyright notice"


def digest(text: str) -> tuple[int, str]:
    raw = text.encode("utf-8")
    return len(raw), hashlib.sha256(raw).hexdigest()[:12]


def split_structure(text: str) -> tuple[bool, int, list[str]]:
    """Return (had_title, notice_line_count, remaining_lines).

    notice_line_count is how many physical lines the copyright notice occupies.
    A value > 1 is the WRAPPED case that defeats a line-oriented anchor.
    """
    lines = text.splitlines()
    i = 0
    had_title = False
    if i < len(lines) and TITLE_RE.fullmatch(lines[i] or ""):
        had_title = True
        i += 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    notice_lines = 0
    if i < len(lines) and COPYRIGHT_RE.match(lines[i]):
        while i < len(lines) and lines[i].strip():
            notice_lines += 1
            i += 1
    return had_title, notice_lines, lines[i:]


def reconciled_grant(text: str) -> str:
    """Title-aware, wrapped-notice-aware MIT grant normalisation.

    Two structural facts the inherited recipe does not encode:
      1. the "MIT License" title line is optional and is not part of the grant;
      2. the copyright notice is a BLOCK and may wrap onto further lines.
    """
    _, _, rest = split_structure(text)
    return re.sub(r"\s+", " ", "\n".join(rest)).strip()


def classify(text: str) -> str:
    had_title, notice_lines, _ = split_structure(text)
    if notice_lines > 1:
        return "wrapped-notice"
    return "titled" if had_title else "untitled"


def preserves_attribution(normalised: str) -> bool:
    return ATTRIBUTION_ANCHOR in normalised.lower()


def leaks_holder(normalised: str, holder_token: str) -> bool:
    return holder_token.lower() in normalised.lower()


# ---------------------------------------------------------------- fixtures (offline)

GRANT_BODY = """Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

FIXTURE_UNTITLED = "Copyright (c) 2018, Comma.ai, Inc.\n\n" + GRANT_BODY
FIXTURE_TITLED = "MIT License\n\nCopyright (c) 2026 LUO Wenjie\n\n" + GRANT_BODY
FIXTURE_WRAPPED = (
    "MIT License\n\n"
    "Copyright (c) 2024 Computer Vision Center (CVC) at the Universitat Autonoma de\n"
    "Barcelona (UAB).\n\n" + GRANT_BODY
)

# Constants measured this pass on the real corpus (see constants.tsv).
N138_CONSTANT = (1020, "fe2a9817987f")
TITLED_CLASS_P1077 = (1032, "7c9b48b52dec")
TITLE_LINE_DELTA = 12  # len("MIT License\n")


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    checks: list[tuple[str, bool]] = []

    def chk(name: str, cond: bool) -> None:
        checks.append((name, bool(cond)))

    # --- classification
    chk("untitled fixture classifies as untitled",
        classify(FIXTURE_UNTITLED) == "untitled")
    chk("titled fixture classifies as titled",
        classify(FIXTURE_TITLED) == "titled")
    chk("wrapped fixture classifies as wrapped-notice",
        classify(FIXTURE_WRAPPED) == "wrapped-notice")

    # --- structure decomposition
    chk("untitled fixture has a 1-line notice",
        split_structure(FIXTURE_UNTITLED)[1] == 1)
    chk("wrapped fixture has a 2-line notice",
        split_structure(FIXTURE_WRAPPED)[1] == 2)
    chk("titled fixture records had_title=True",
        split_structure(FIXTURE_TITLED)[0] is True)
    chk("untitled fixture records had_title=False",
        split_structure(FIXTURE_UNTITLED)[0] is False)

    # --- the reconciled recipe converges all three classes
    g_un = reconciled_grant(FIXTURE_UNTITLED)
    g_ti = reconciled_grant(FIXTURE_TITLED)
    g_wr = reconciled_grant(FIXTURE_WRAPPED)
    chk("reconciled: untitled == titled", digest(g_un) == digest(g_ti))
    chk("reconciled: untitled == wrapped", digest(g_un) == digest(g_wr))
    chk("reconciled: all three are one class",
        len({digest(g_un), digest(g_ti), digest(g_wr)}) == 1)

    # --- and it lands on N138's published constant
    chk(f"reconciled bytes == N138 {N138_CONSTANT[0]}",
        digest(g_un)[0] == N138_CONSTANT[0])
    chk(f"reconciled hash == N138 {N138_CONSTANT[1]}",
        digest(g_un)[1] == N138_CONSTANT[1])

    # --- the clause that must never be destroyed
    chk("reconciled keeps MIT attribution clause (untitled)",
        preserves_attribution(g_un))
    chk("reconciled keeps MIT attribution clause (titled)",
        preserves_attribution(g_ti))
    chk("reconciled keeps MIT attribution clause (wrapped)",
        preserves_attribution(g_wr))

    # --- the wrapped-notice leak, which is the inherited recipe's real defect
    chk("reconciled does NOT leak holder name (wrapped)",
        not leaks_holder(g_wr, "Barcelona"))
    chk("reconciled does NOT leak holder name (titled)",
        not leaks_holder(g_ti, "LUO Wenjie"))
    chk("reconciled does NOT leak holder name (untitled)",
        not leaks_holder(g_un, "Comma.ai"))

    # --- the 12-byte title delta, asserted as an exact identity
    chk("title line is exactly 12 bytes",
        len("MIT License\n".encode("utf-8")) == TITLE_LINE_DELTA)
    chk("titled-class constant is N138 + 12",
        TITLED_CLASS_P1077[0] - N138_CONSTANT[0] == TITLE_LINE_DELTA)

    # --- idempotence and whitespace insensitivity
    chk("reconciled is idempotent",
        digest(reconciled_grant(g_un + "\n")) == digest(g_un))
    chk("reconciled absorbs CRLF",
        digest(reconciled_grant(FIXTURE_TITLED.replace("\n", "\r\n")))
        == digest(g_ti))
    chk("reconciled absorbs a trailing blank line",
        digest(reconciled_grant(FIXTURE_UNTITLED + "\n\n\n")) == digest(g_un))
    chk("reconciled absorbs leading blank lines",
        digest(reconciled_grant("\n\n" + FIXTURE_UNTITLED)) == digest(g_un))

    # --- title spelling variants seen across the fleet
    chk("variant 'The MIT License (MIT)' is recognised as a title",
        classify("The MIT License (MIT)\n\nCopyright (c) 2020 X\n\n" + GRANT_BODY)
        == "titled")
    chk("variant 'MIT Licence' (British) is recognised as a title",
        classify("MIT Licence\n\nCopyright (c) 2020 X\n\n" + GRANT_BODY)
        == "titled")
    chk("variant title still converges on N138's constant",
        digest(reconciled_grant(
            "The MIT License (MIT)\n\nCopyright (c) 2020 X\n\n" + GRANT_BODY
        )) == digest(g_un))

    # --- guard: a notice separated by no blank line must not eat the grant
    chk("notice block stops at the blank line, grant survives",
        preserves_attribution(reconciled_grant(
            "MIT License\n\nCopyright (c) 2020 A\nAll rights reserved.\n\n"
            + GRANT_BODY
        )))

    # --- inherited module: present, and still green on its own terms
    inh = load_inherited()
    chk("inherited p1077 module imports (not copied)", inh is not None)
    if inh is not None:
        chk("inherited module exposes recipe_anchored_ws",
            hasattr(inh, "recipe_anchored_ws"))
        if hasattr(inh, "recipe_anchored_ws"):
            inh_un = inh.recipe_anchored_ws(FIXTURE_UNTITLED)
            inh_ti = inh.recipe_anchored_ws(FIXTURE_TITLED)
            inh_wr = inh.recipe_anchored_ws(FIXTURE_WRAPPED)
            chk("inherited anchored_ws REPRODUCES N138 on the untitled class",
                digest(inh_un) == N138_CONSTANT)
            chk("inherited anchored_ws differs by exactly 12 B on the titled class",
                digest(inh_ti)[0] - digest(inh_un)[0] == TITLE_LINE_DELTA)
            chk("inherited anchored_ws LEAKS the holder on a wrapped notice",
                leaks_holder(inh_wr, "Barcelona"))
            chk("reconciled fixes that leak",
                leaks_holder(inh_wr, "Barcelona")
                and not leaks_holder(g_wr, "Barcelona"))

    failed = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(f"  {'ok  ' if ok else 'FAIL'} {n}")
    if failed:
        print(f"\nself-test FAILED — {len(failed)} of {len(checks)}")
        return 1
    print(f"\nself-test OK — {len(checks)} invariants")
    return 0


# ---------------------------------------------------------------- report

def report(paths: list[str]) -> int:
    rows = []
    for p in paths:
        try:
            with open(p, encoding="utf-8") as fh:
                text = fh.read()
        except OSError as exc:
            print(f"  skip {p}: {exc}")
            continue
        g = reconciled_grant(text)
        n, h = digest(g)
        rows.append((p, classify(text), n, h, preserves_attribution(g)))

    if not rows:
        print("no readable files")
        return 1

    print(f"{'file':52s} {'class':16s} {'bytes':>7s}  hash          attribution")
    for p, cls, n, h, att in rows:
        print(f"{os.path.basename(p):52s} {cls:16s} {n:7d}  {h}  "
              f"{'kept' if att else 'DESTROYED'}")

    classes = {(n, h) for _, _, n, h, _ in rows}
    print(f"\n{len(rows)} file(s) -> {len(classes)} normalised class(es)")
    if len(classes) == 1:
        n, h = classes.pop()
        verdict = "== N138" if (n, h) == N138_CONSTANT else "!= N138"
        print(f"converged on {n} B / {h}  ({verdict} {N138_CONSTANT[0]} B / "
              f"{N138_CONSTANT[1]})")
    else:
        print("DID NOT CONVERGE — inspect the structural classes above")
    return 0


def main() -> int:
    args = [a for a in sys.argv[1:]]
    if not args or "--self-test" in args:
        return self_test()
    return report(args)


if __name__ == "__main__":
    raise SystemExit(main())
