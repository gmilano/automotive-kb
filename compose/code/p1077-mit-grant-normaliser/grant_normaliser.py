#!/usr/bin/env python3
"""
p1077 — MIT grant normaliser, and the defect in the inherited prose rule.

Why this exists
---------------
`intel/trends.md` N138 (pase 23 / this KB) publishes the rule:

    "Strip the `Copyright (c) <year> <holder>` line and collapse all whitespace:
     7 of 7 converge on exactly 1,020 B / fe2a9817987f"

The CONSTANT is published; the FUNCTION is not. Prose admits several
implementations, and they disagree. On the OBFCM plane (pase 34) three MIT
LICENSE files whose grants are genuinely identical measure 1086 / 1075 / 1067 B
raw, and the four obvious readings of that sentence produce four different
"normalised" answers, none of them 1,020 B.

Worse, the most natural shell implementation -- `grep -v -i copyright` -- is
substantively WRONG: MIT's own operative clause

    "The above copyright notice and this permission notice shall be included
     in all copies or substantial portions of the Software."

contains the word "copyright", so that filter DELETES A BINDING CLAUSE. The
clause is what makes MIT attribution-preserving; a normaliser that drops it
cannot distinguish MIT from a no-attribution variant like 0BSD/WTFPL-style
grants. That is a licence-identity failure, not a cosmetic one.

This module therefore ships the normaliser AS CODE with a pinned constant and a
self-test, so the constant travels with the function that produced it.

Recipes
-------
  raw            : bytes on disk (never an invariant -- holder name varies)
  collapse_only  : collapse whitespace, keep copyright line
  grep_copyright : drop EVERY line containing "copyright" (the DEFECTIVE one)
  anchored       : drop only lines matching ^\\s*copyright\\b  (CORRECT)
  anchored_ws    : anchored + collapse whitespace   <-- the invariant

Usage
-----
  python3 -I grant_normaliser.py --self-test
  python3 -I grant_normaliser.py FILE [FILE ...]

stdlib only; no network. Run with -I so a planted module cannot be imported.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys

# --- the operative clause the defective recipe destroys -----------------------
ATTRIBUTION_CLAUSE = "above copyright notice and this permission notice"

# --- pinned constants, measured on this plane (pase 34, 2026-12-08) ----------
# Three MIT LICENSE files, three distinct raw sizes, one identical grant:
#   philipposk/obfcmQualityChecker  1086 B
#   Anush-aj/obfcm                  1075 B
#   camilofdlr/LDV_OBFCM            1067 B
PINNED = {
    "anchored_ws": (1032, "7c9b48b52dec"),
    "grep_copyright_ws": (882, "0639e2b4373c"),
}

_WS = re.compile(r"\s+")
_ANCHORED_COPYRIGHT = re.compile(r"^\s*copyright\b", re.IGNORECASE)


def _digest(text: str) -> tuple[int, str]:
    raw = text.encode("utf-8")
    return len(raw), hashlib.sha256(raw).hexdigest()[:12]


def recipe_raw(text: str) -> str:
    return text


def recipe_collapse_only(text: str) -> str:
    return _WS.sub(" ", text).strip()


def recipe_grep_copyright(text: str) -> str:
    """DEFECTIVE: drops every line containing 'copyright', clause included."""
    keep = [l for l in text.splitlines() if "copyright" not in l.lower()]
    return "\n".join(keep).strip()


def recipe_grep_copyright_ws(text: str) -> str:
    return _WS.sub(" ", recipe_grep_copyright(text)).strip()


def recipe_anchored(text: str) -> str:
    """CORRECT: drops only a line that BEGINS with 'Copyright'."""
    keep = [l for l in text.splitlines() if not _ANCHORED_COPYRIGHT.match(l)]
    return "\n".join(keep).strip()


def recipe_anchored_ws(text: str) -> str:
    return _WS.sub(" ", recipe_anchored(text)).strip()


RECIPES = {
    "raw": recipe_raw,
    "collapse_only": recipe_collapse_only,
    "grep_copyright": recipe_grep_copyright,
    "grep_copyright_ws": recipe_grep_copyright_ws,
    "anchored": recipe_anchored,
    "anchored_ws": recipe_anchored_ws,
}


def preserves_attribution(text: str, recipe: str) -> bool:
    """Does this recipe keep MIT's binding attribution clause?"""
    out = RECIPES[recipe](text)
    return ATTRIBUTION_CLAUSE in _WS.sub(" ", out).lower()


def report(paths: list[str]) -> int:
    texts = {}
    for p in paths:
        with open(p, "r", encoding="utf-8") as fh:
            texts[p] = fh.read()

    width = max(len(p) for p in texts) if texts else 10
    for name in RECIPES:
        results = {p: _digest(RECIPES[name](t)) for p, t in texts.items()}
        hashes = {h for _, h in results.values()}
        converged = len(hashes) == 1
        keeps = all(preserves_attribution(t, name) for t in texts.values())
        flag = "CONVERGES" if converged else f"{len(hashes)} classes"
        clause = "clause KEPT" if keeps else "CLAUSE DESTROYED"
        print(f"\n[{name}]  {flag}  |  {clause}")
        for p, (n, h) in results.items():
            print(f"    {p:<{width}}  {n:>6} B  {h}")
        if converged and name in PINNED:
            exp_n, exp_h = PINNED[name]
            got_n, got_h = next(iter(results.values()))
            ok = (exp_n, exp_h) == (got_n, got_h)
            print(f"    pinned {name}: {exp_n} B / {exp_h}  -> {'MATCH' if ok else 'DRIFT'}")
            if not ok:
                return 1
    return 0


def self_test() -> int:
    """Synthetic MIT files differing only in the copyright holder."""
    body = (
        "MIT License\n\n"
        "Copyright (c) {year} {holder}\n\n"
        "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
        'of this software and associated documentation files (the "Software"), to deal\n'
        "in the Software without restriction.\n\n"
        "The above copyright notice and this permission notice shall be included in all\n"
        "copies or substantial portions of the Software.\n"
    )
    variants = [
        body.format(year="2021", holder="A"),
        body.format(year="2026", holder="A Much Longer Holder Name Ltd"),
        body.format(year="2025", holder="Tercero"),
    ]

    checks = 0

    # 1. raw differs for all three
    raws = {_digest(v)[1] for v in variants}
    assert len(raws) == 3, "raw should differ per holder"
    checks += 1

    # 2. anchored_ws converges
    norm = {_digest(recipe_anchored_ws(v))[1] for v in variants}
    assert len(norm) == 1, f"anchored_ws must converge, got {norm}"
    checks += 1

    # 3. anchored_ws preserves the attribution clause
    for v in variants:
        assert preserves_attribution(v, "anchored_ws"), "anchored must keep clause"
        checks += 1

    # 4. the defective recipe destroys the clause
    for v in variants:
        assert not preserves_attribution(v, "grep_copyright"), (
            "grep_copyright should destroy the clause -- that is the defect"
        )
        checks += 1

    # 5. the defective recipe leaves an ORPHAN FRAGMENT, so it is WRAP-SENSITIVE.
    #    The clause spans two lines; dropping the line that contains the word
    #    "copyright" leaves "copies or substantial portions of the Software."
    #    behind. Re-wrap the same clause and a different amount survives, so two
    #    byte-identical GRANTS normalise to different values.
    wrapped_a = variants[0]
    wrapped_b = variants[0].replace(
        "The above copyright notice and this permission notice shall be included in all\n"
        "copies or substantial portions of the Software.\n",
        "The above copyright notice and this permission notice\n"
        "shall be included in all copies or substantial portions of the Software.\n",
    )
    assert wrapped_b != wrapped_a, "fixture must actually re-wrap"
    # the grant is the same text under whitespace collapse ...
    assert _WS.sub(" ", wrapped_a) == _WS.sub(" ", wrapped_b), (
        "re-wrap must preserve the collapsed grant"
    )
    # ... yet the defective recipe disagrees with itself
    assert _digest(recipe_grep_copyright_ws(wrapped_a))[1] != _digest(
        recipe_grep_copyright_ws(wrapped_b)
    )[1], "grep_copyright should be wrap-sensitive -- that is the defect"
    checks += 1
    # ... while the anchored recipe is wrap-invariant
    assert _digest(recipe_anchored_ws(wrapped_a))[1] == _digest(
        recipe_anchored_ws(wrapped_b)
    )[1], "anchored_ws must be wrap-invariant"
    checks += 1

    # 6. the defective recipe cannot separate MIT from a no-attribution variant
    #    once BOTH lines of the clause are gone on the same wrap.
    stripped = variants[0].replace(
        "The above copyright notice and this permission notice shall be included in all\n"
        "copies or substantial portions of the Software.\n",
        "copies or substantial portions of the Software.\n",
    )
    assert _digest(recipe_grep_copyright_ws(stripped))[1] == _digest(
        recipe_grep_copyright_ws(variants[0])
    )[1], "the defect should make these collide"
    checks += 1
    assert _digest(recipe_anchored_ws(stripped))[1] != _digest(
        recipe_anchored_ws(variants[0])
    )[1], "anchored must separate them"
    checks += 1

    # 7. holder-length is the only raw variable
    assert len(recipe_anchored(variants[1])) == len(recipe_anchored(variants[0])), (
        "anchored output must not depend on holder length"
    )
    checks += 1

    print(f"self-test OK — {checks} invariants")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("files", nargs="*", help="LICENSE files to compare")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.files:
        ap.error("give LICENSE files or --self-test")
    return report(args.files)


if __name__ == "__main__":
    sys.exit(main())
