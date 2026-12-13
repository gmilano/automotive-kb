"""p1085 — the SECOND wrap: `p1077`'s anchor fixes a wrapped CLAUSE and not a wrapped HOLDER.

This is an extension of this KB's own `p1077-mit-grant-normaliser`, not a new discovery, and
the framing matters because `p1077` already catalogued wrap-sensitivity:

    "Wrap-sensitivity. The clause spans two lines. Dropping the line that contains the word
     leaves the orphan `copies or substantial portions of the Software.` behind."
    -> fix: "drop only lines matching `^\\s*copyright\\b`"  (recipe `anchored_ws`)
    -> published anchor: 1,032 B / 7c9b48b52dec

Executed on this plane before being cited, as `pase 41` requires. TWO results:

1. 🟢 THE CONSTANT AND ITS BYTE SIZE REPRODUCE EXACTLY, 3/3, on three independent MIT files
   with three distinct raw sizes (1,060 / 1,068 / 1,071 B):  1,032 B / `7c9b48b52dec`.
   Unlike the Apache constant that `pase 41` found wrong by a uniform +3 B, this one holds.
   It also now reproduces ACROSS KBs: `education` `p1083` publishes the same hash from a
   different recipe, and both recipes agree whenever the holder occupies one line.

2. 🔴 `anchored_ws` FAILS when the HOLDER'S NAME wraps, which `p1077` did not test.
   `carla-simulator/carla` (14,806 stars, MIT) reads:

       Copyright (c) 2017 Computer Vision Center (CVC) at the Universitat Autonoma de
       Barcelona (UAB).

   The second line begins with a CITY, not with `copyright`, so the anchor cannot see it.
   Result: 1,049 B / `1353ed3fa3ae` — a residual of exactly 17 B, `"Barcelona (UAB). "` —
   and the grant text itself is word-for-word identical to the three that converge.

   ⇒ SAME DEFECT CLASS, SECOND INSTANCE: `p1077` fixed the wrapped CLAUSE; the wrapped
   HOLDER needs paragraph scope, because the notice is a PARAGRAPH and not a line.
   ⇒ FAILURE DIRECTION IS THE DANGEROUS ONE: a FALSE NEGATIVE. It reports a usable permissive
   licence as an unrecognised identity, so a studio discards a dependency it was entitled to
   use — here, a 14,806-star MIT one.

Measured 2026-12-13. `Apurva-0210/Autera` is included because its LICENSE is byte-identical to
CARLA's (1,133 B, `cmp` exit 0) INCLUDING CVC Barcelona's copyright line, so its MIT grant is
real while its named grantor is somebody else's. The licence FIELD (`MIT`) is true and silent
about that.
"""
import hashlib
import re

MIT_GRANT_SHA12 = "7c9b48b52dec"   # p1077 `anchored_ws`; also education p1083. Reproduced 3/3 here.
MIT_GRANT_BYTES = 1032             # p1077 publishes the size too; it reproduced exactly.
HOLDER_WRAP_RESIDUAL = 17          # len("Barcelona (UAB). ") on the CARLA/Autera file


def sha12(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]


def anchored_ws(text):
    """`p1077`'s PUBLISHED recipe, verbatim. Kept so the residual defect stays reproducible."""
    kept = [l for l in text.splitlines() if not re.match(r"(?i)^\s*copyright\b", l)]
    return re.sub(r"\s+", " ", "\n".join(kept)).strip()


def para_ws(text):
    """`p1085`'s extension: the copyright NOTICE is a paragraph, so strip to the blank line."""
    text = re.sub(r"(?is)copyright\b.*?(\n[ \t]*\n)", r"\1", text, count=1)
    return re.sub(r"\s+", " ", text).strip()


def grant_id(text, recipe="para_ws"):
    return sha12(para_ws(text) if recipe == "para_ws" else anchored_ws(text))


def holder_wraps(text):
    """True when the copyright NOTICE spans >1 line -> `anchored_ws` will leave an orphan."""
    m = re.search(r"(?is)copyright\b.*?(?:\n[ \t]*\n|\Z)", text)
    if not m:
        return False
    return len([l for l in m.group(0).strip().splitlines() if l.strip()]) > 1


def holder(text):
    """The GRANTOR as the bytes give it, joined across a wrap. The licence field never says this."""
    m = re.search(r"(?is)copyright\s*(?:\(c\))?\s*\d{4}(?:\s*-\s*\d{4})?,?\s*(.*?)(?:\n[ \t]*\n|\Z)", text)
    if not m:
        return None
    return re.sub(r"\s+", " ", m.group(1)).strip().rstrip(".")


def classify(text, field_spdx=None):
    """Byte-read family only. Never infer a family from the field; report when they disagree."""
    head = " ".join(text.split()[:40]).lower()
    if "apache license" in head and "version 2.0" in head:
        fam = "Apache-2.0"
        note = "full text" if len(text) > 8000 else "SHORT NOTICE (this is a NOASSERTION cause)"
    elif head.startswith("mit license") or "permission is hereby granted, free of charge" in head:
        fam = "MIT"
        note = "grant verbatim" if grant_id(text) == MIT_GRANT_SHA12 else "MIT-like, grant DIFFERS"
    elif "gnu general public license" in head:
        fam, note = "GPL", "copyleft - not build-on for a permissive deliverable"
    elif "bsd 3-clause" in head:
        fam, note = "BSD-3-Clause", "verbatim"
    else:
        fam, note = "UNRESOLVED", "byte-read matched no known family"
    if field_spdx and fam != "UNRESOLVED" and field_spdx not in (fam, "NOASSERTION"):
        note += f" | FIELD DISAGREES (field={field_spdx})"
    return fam, note
