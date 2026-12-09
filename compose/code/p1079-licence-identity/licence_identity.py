#!/usr/bin/env python3
"""p1079-licence-identity — identify a licence by its NORMATIVE text and its
DIFFERENTIAL clause, never by file size, never by the grant paragraph alone.

automotive pase 36 (twenty-sixth pass), 2026-12-09, on the mandated eCall plane.

    python3 -I licence_identity.py --self-test      # invariants, no network
    python3 -I licence_identity.py FILE [FILE ...]  # classify local files

Four defects this exists to stop, each measured on a real file this pass:

  1. SIZE IS NOT AN IDENTITY, even inside one family. Two authentic Apache-2.0
     files measured this pass are BOTH exactly 11357 B with DIFFERENT hashes.
     They differ in 4 bytes of bracket style ("[]" vs "{}") inside the
     non-normative APPENDIX. Strip the appendix and both are 10174 B /
     69849221bfb9. Identity lives in the normative text.

  2. THE MIT GRANT PARAGRAPH DOES NOT MAKE A FILE MIT. One file this pass opens
     with the canonical MIT grant and closes with the canonical MIT warranty,
     but its CONDITIONS sentence has been deleted and replaced with hand-written
     terms including a field-of-use restriction ("No evil use"). Any detector
     keyed on "Permission is hereby granted, free of charge" calls it MIT. The
     discriminator is the CONDITIONS sentence.

  3. FAMILY NAMES APPEAR IN SIBLING LICENCES; CASE VARIES. GPL-2.0 titles its
     s13 "Use with the GNU Affero General Public License", so grepping "Affero"
     finds GPL. And the canonical GPL header is CAPS ("GNU GENERAL PUBLIC
     LICENSE / Version 2, June 1991"), so a lowercase probe returns 0 on a real
     GPL-2.0 file. Match case-insensitively, on the DIFFERENTIAL clause.

  4. "NOASSERTION" IS NOT A LICENCE STATE. On one plane in one pass it covered
     PolyForm Noncommercial (commercially forbidden), a counterfeit MIT (not
     open source at all), GPL-2.0 behind a 1277-byte preamble (usable copyleft)
     and Business Source License 1.1 (source-available, with a clock). It is the
     absence of a MATCH. Read the file; it costs one curl.
     This tool does NOT claim to explain WHY the matcher failed: a 1900 B
     preamble was measured NOT to defeat it. It reports the deviations.
"""
import hashlib
import os
import sys

APACHE_APPENDIX_ANCHOR = "APPENDIX: How to apply the Apache License to your work."

# --- constants measured this pass (see constants.tsv) ------------------------
APACHE_NORMATIVE = (10174, "69849221bfb9")   # appendix stripped; appendix-INVARIANT
APACHE_WHOLE_SQUARE = (11357, "c71d239df917")  # "[]" appendix  (inherited constant)
APACHE_WHOLE_CURLY = (11357, "b40930bbcf80")   # "{}" appendix  (NEW this pass)
MIT_CONDITIONS = ("The above copyright notice and this permission notice",)
MIT_GRANT = "Permission is hereby granted, free of charge"

# Leading indentation is not a preamble. Only report text above this floor.
# MEASURED, and it refutes the tempting causal story: dec112/ng112-js carries a
# 1900 B bespoke preamble and GitHub STILL reports AGPL-3.0 for it, so a preamble
# alone does NOT defeat the matcher. kamailio/kamailio deviates in TWO ways at
# once -- 1283 B prepended AND ~3.6 kB missing, including the whole "How to Apply
# These Terms" appendix -- and it is reported NOASSERTION. Which factor is
# decisive is UNMEASURED; this tool reports both and asserts neither.
PREAMBLE_NOTE_FLOOR = 100
MIT_WARRANTY = 'THE SOFTWARE IS PROVIDED "AS IS"'

# Field-of-use / non-commercial markers. Presence of ANY makes a file unusable in
# a client deliverable regardless of what the rest of it looks like.
FIELD_OF_USE = (
    "no evil use",
    "shall be used for good, not evil",
    "non-commercial",
    "noncommercial",
    "for unethical purposes",
)

NON_OSS_TITLES = (
    ("polyform noncommercial", "PolyForm-Noncommercial-1.0.0", "FORBIDDEN"),
    ("polyform strict", "PolyForm-Strict", "FORBIDDEN"),
    ("business source license", "BUSL-1.1", "SOURCE-AVAILABLE"),
    ("server side public license", "SSPL", "SOURCE-AVAILABLE"),
    ("elastic license", "Elastic-2.0", "SOURCE-AVAILABLE"),
    ("commons clause", "Commons-Clause", "FORBIDDEN"),
)


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def strip_apache_appendix(text: str) -> str:
    """Return only the NORMATIVE part of an Apache-2.0 file.

    The appendix is instructions to the licensee on how to apply the licence.
    It carries no terms, and it is where the two canonical variants differ.
    """
    i = text.find(APACHE_APPENDIX_ANCHOR)
    if i == -1:
        return text
    # keep everything up to the start of the appendix's own line
    j = text.rfind("\n", 0, i)
    return text[: j + 1] if j != -1 else text[:i]


def preamble_bytes(text: str, header: str) -> int:
    """Bytes of bespoke text prepended before a canonical licence header.

    This is the mechanism behind NOASSERTION on large, perfectly-licensed repos:
    GitHub's matcher needs near-identity, and a preamble defeats it.
    """
    low = text.lower()
    i = low.find(header.lower())
    if i == -1:
        return -1
    return len(text[:i].encode("utf-8"))


def mit_verdict(text: str):
    """Classify an MIT-shaped file. Returns (family, usable, notes)."""
    has_grant = MIT_GRANT in text
    has_conditions = any(c in text for c in MIT_CONDITIONS)
    if not has_grant:
        return None
    if has_conditions:
        return ("MIT", "PERMISSIVE", [])
    # grant present, canonical conditions absent -> substituted terms
    notes = ["canonical MIT conditions sentence ABSENT: terms were SUBSTITUTED"]
    low = text.lower()
    hits = [m for m in FIELD_OF_USE if m in low]
    if hits:
        notes.append("field-of-use restriction present: " + ", ".join(hits))
        return ("MIT-LOOKALIKE", "FORBIDDEN", notes)
    return ("MIT-LOOKALIKE", "REVIEW", notes)


def gpl_family(text: str):
    """Distinguish GPL/AGPL/LGPL by DIFFERENTIAL clause, case-insensitively."""
    low = text.lower()
    if "gnu general public license" not in low and "gnu lesser general public" not in low:
        return None
    # AGPL's differential clause. GPL-2.0 and GPL-3.0 both NAME Affero, so the
    # name is useless; s13 "Remote Network Interaction" is the discriminator.
    if "remote network interaction" in low:
        return ("AGPL-3.0", "COPYLEFT-ON-SERVE", [])
    if "lesser general public" in low:
        return ("LGPL", "COPYLEFT-WEAK", [])
    if "version 3, 29 june 2007" in low:
        return ("GPL-3.0", "COPYLEFT-ON-DISTRIBUTE", [])
    if "version 2, june 1991" in low:
        return ("GPL-2.0", "COPYLEFT-ON-DISTRIBUTE", [])
    return ("GPL-UNVERSIONED", "REVIEW", ["GPL family but version line not found"])


def non_oss(text: str):
    low = text.lower()
    for marker, spdx, verdict in NON_OSS_TITLES:
        if marker in low:
            return (spdx, verdict, ["not an OSI-approved open source licence"])
    return None


def identify(text: str):
    """Return (family, usability, identity_bytes, identity_sha12, notes)."""
    notes = []

    flagged = non_oss(text)
    if flagged:
        fam, use, n = flagged
        notes += n
        body = text
        return fam, use, len(body.encode("utf-8")), sha12(body.encode("utf-8")), notes

    low = text.lower()
    if "apache license" in low:
        pre = preamble_bytes(text, "Apache License")
        if pre > PREAMBLE_NOTE_FLOOR:
            notes.append(f"{pre} B of bespoke text prepended before the canonical header")
        norm = strip_apache_appendix(text)
        nb = norm.encode("utf-8")
        if (len(nb), sha12(nb)) == APACHE_NORMATIVE:
            notes.append("normative text matches the appendix-INVARIANT constant")
        whole = text.encode("utf-8")
        if (len(whole), sha12(whole)) == APACHE_WHOLE_SQUARE:
            notes.append('whole-file variant: "[]" appendix')
        elif (len(whole), sha12(whole)) == APACHE_WHOLE_CURLY:
            notes.append('whole-file variant: "{}" appendix')
        return "Apache-2.0", "PERMISSIVE", len(nb), sha12(nb), notes

    g = gpl_family(text)
    if g:
        fam, use, n = g
        notes += n
        pre = preamble_bytes(text, "GNU GENERAL PUBLIC LICENSE")
        if pre > PREAMBLE_NOTE_FLOOR:
            notes.append(
                f"{pre} B of bespoke text prepended before the canonical header"
            )
        if "how to apply these terms" not in low:
            notes.append(
                'the "How to Apply These Terms" appendix is ABSENT from this copy'
            )
        b = text.encode("utf-8")
        return fam, use, len(b), sha12(b), notes

    m = mit_verdict(text)
    if m:
        fam, use, n = m
        notes += n
        b = text.encode("utf-8")
        return fam, use, len(b), sha12(b), notes

    b = text.encode("utf-8")
    return "UNIDENTIFIED", "REVIEW", len(b), sha12(b), ["no family marker matched"]


# ----------------------------------------------------------------- self-test --
COUNTERFEIT_MIT = (
    "Copyright (c) 2025 eCall\n\n"
    "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    "of this software and associated documentation files (the \"Software\"), to deal\n"
    "in the Software without restriction, including without limitation the rights\n"
    "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n"
    "copies of the Software, and to permit persons to whom the Software is\n"
    "furnished to do so, subject to the following conditions:\n\n"
    "1. You must give credit to eCall in any derivative works or publications.\n"
    "2. This software is provided \"as is\", without warranty of any kind.\n"
    "3. If you break it, you own the pieces.\n"
    "4. No evil use. If you use this software for unethical purposes, a thousand bugs\n"
    "   shall infest your codebase.\n"
    "5. Have fun and build something awesome!\n\n"
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND\n'
)

GENUINE_MIT = (
    "MIT License\n\nCopyright (c) 2026 Someone\n\n"
    "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    "of this software, to deal in the Software without restriction, subject to the\n"
    "following conditions:\n\n"
    "The above copyright notice and this permission notice shall be included in all\n"
    "copies or substantial portions of the Software.\n\n"
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND\n'
)

APACHE_SQUARE = (
    "                                 Apache License\n"
    "                           Version 2.0, January 2004\n"
    "   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\n"
    "   END OF TERMS AND CONDITIONS\n\n"
    "   APPENDIX: How to apply the Apache License to your work.\n"
    '      boilerplate notice, with the fields enclosed by brackets "[]"\n'
    "   Copyright [yyyy] [name of copyright owner]\n"
)
APACHE_CURLY = APACHE_SQUARE.replace('"[]"', '"{}"').replace(
    "[yyyy] [name of copyright owner]", "{yyyy} {name of copyright owner}"
)

# Preamble sized like the real one measured this pass (kamailio/kamailio: 1283 B),
# i.e. above PREAMBLE_NOTE_FLOOR, so the note fires as it does on the real file.
GPL2_WITH_PREAMBLE = (
    "-------------------------------------------------------------------------\n"
    "IMPORTANT NOTES\n\n"
    "1) The GPL applies to this copy of the software.\n\n"
    "2) The software allows programmers to plug-in external modules to the core\n"
    "   part. Note that GPL mandates all plug-ins developed for the software are\n"
    "   to be released under GPL license to be GPL-ed or use a GPL compatible\n"
    "   free software license.\n\n"
    "3) Note that the GPL below is copyrighted by the Free Software Foundation,\n"
    "   but the software is copyrighted by multiple individuals and companies.\n"
    "-------------------------------------------------------------------------\n\n"
    "                    GNU GENERAL PUBLIC LICENSE\n"
    "                       Version 2, June 1991\n"
    "  Use with the GNU Affero General Public License.\n"
)
AGPL3 = (
    "                    GNU AFFERO GENERAL PUBLIC LICENSE\n"
    "                       Version 3, 19 November 2007\n"
    "  GNU GENERAL PUBLIC LICENSE\n"
    "  13. Remote Network Interaction; Use with the GNU General Public License.\n"
)
GPL3 = (
    "                    GNU GENERAL PUBLIC LICENSE\n"
    "                       Version 3, 29 June 2007\n"
    "  13. Use with the GNU Affero General Public License.\n"
)
POLYFORM = "# PolyForm Noncommercial License 1.0.0\n\nnoncommercial purposes only\n"
BSL = (
    "License text copyright (c) 2024 MariaDB plc, All Rights Reserved.\n"
    '"Business Source License" is a trademark of MariaDB plc.\n'
)


def self_test() -> int:
    checks = []

    def ck(name, cond):
        checks.append((name, bool(cond)))

    # 1-4: the Apache appendix variants are the SAME licence
    sq = strip_apache_appendix(APACHE_SQUARE).encode("utf-8")
    cu = strip_apache_appendix(APACHE_CURLY).encode("utf-8")
    ck("apache: the two appendix variants have EQUAL whole-file length",
       len(APACHE_SQUARE.encode()) == len(APACHE_CURLY.encode()))
    ck("apache: whole-file bytes DIFFER between the variants",
       APACHE_SQUARE.encode() != APACHE_CURLY.encode())
    ck("apache: normative text is BYTE-IDENTICAL across the variants", sq == cu)
    ck("apache: normative hash is identical across the variants", sha12(sq) == sha12(cu))

    # 5-6: both classify as Apache-2.0, permissive
    for nm, txt in (("square", APACHE_SQUARE), ("curly", APACHE_CURLY)):
        fam, use, _, _, _ = identify(txt)
        ck(f"apache/{nm}: family is Apache-2.0", fam == "Apache-2.0")
        ck(f"apache/{nm}: usability is PERMISSIVE", use == "PERMISSIVE")

    # 7-11: the counterfeit MIT
    fam, use, _, _, notes = identify(COUNTERFEIT_MIT)
    ck("counterfeit: carries the canonical MIT GRANT", MIT_GRANT in COUNTERFEIT_MIT)
    ck("counterfeit: carries the canonical MIT WARRANTY", MIT_WARRANTY in COUNTERFEIT_MIT)
    ck("counterfeit: is NOT classified MIT", fam != "MIT")
    ck("counterfeit: classified MIT-LOOKALIKE", fam == "MIT-LOOKALIKE")
    ck("counterfeit: usability FORBIDDEN (field-of-use)", use == "FORBIDDEN")
    ck("counterfeit: note names the substitution",
       any("SUBSTITUTED" in n for n in notes))
    ck("counterfeit: note names the field-of-use clause",
       any("field-of-use" in n for n in notes))

    # 12-13: a genuine MIT still passes (no false positive)
    fam, use, _, _, _ = identify(GENUINE_MIT)
    ck("genuine MIT: classified MIT", fam == "MIT")
    ck("genuine MIT: usability PERMISSIVE", use == "PERMISSIVE")

    # 14-17: GPL family by DIFFERENTIAL clause, not by name
    ck("GPL-2.0 file NAMES Affero (so the name is useless)",
       "affero" in GPL2_WITH_PREAMBLE.lower())
    ck("GPL-3.0 file NAMES Affero too", "affero" in GPL3.lower())
    fam, use, _, _, notes = identify(GPL2_WITH_PREAMBLE)
    ck("GPL-2.0 identified despite naming Affero", fam == "GPL-2.0")
    ck("GPL-2.0 bespoke preamble reported in bytes",
       any("prepended" in n for n in notes))
    ck("preamble floor suppresses mere indentation",
       preamble_bytes("   Apache License\n", "Apache License") < PREAMBLE_NOTE_FLOOR)
    fam3, _, _, _, _ = identify(GPL3)
    ck("GPL-3.0 identified despite naming Affero", fam3 == "GPL-3.0")
    fama, usea, _, _, _ = identify(AGPL3)
    ck("AGPL-3.0 identified by Remote Network Interaction", fama == "AGPL-3.0")
    ck("AGPL-3.0 trigger is ON-SERVE", usea == "COPYLEFT-ON-SERVE")

    # 18-19: case-insensitivity (the defect that cost this pass a wrong reading)
    ck("lowercase probe for the GPL header FAILS on a real file",
       "version 2, june 1991" not in GPL2_WITH_PREAMBLE)
    ck("case-insensitive probe SUCCEEDS on the same file",
       "version 2, june 1991" in GPL2_WITH_PREAMBLE.lower())

    # 20-23: the non-OSS families the API hides under NOASSERTION
    fam, use, _, _, _ = identify(POLYFORM)
    ck("PolyForm identified", fam == "PolyForm-Noncommercial-1.0.0")
    ck("PolyForm is FORBIDDEN for a client deliverable", use == "FORBIDDEN")
    fam, use, _, _, _ = identify(BSL)
    ck("Business Source License identified", fam == "BUSL-1.1")
    ck("BUSL is SOURCE-AVAILABLE, not permissive", use == "SOURCE-AVAILABLE")

    # 24-26: the four NOASSERTION realities are four DIFFERENT verdicts
    verdicts = {identify(t)[1] for t in (POLYFORM, COUNTERFEIT_MIT, GPL2_WITH_PREAMBLE, BSL)}
    ck("the 4 NOASSERTION files yield >=3 DISTINCT usability verdicts",
       len(verdicts) >= 3)
    ck("two of the four are outright unusable",
       sum(1 for t in (POLYFORM, COUNTERFEIT_MIT) if identify(t)[1] == "FORBIDDEN") == 2)
    ck("one of the four is plain usable copyleft",
       identify(GPL2_WITH_PREAMBLE)[1] == "COPYLEFT-ON-DISTRIBUTE")

    # 27-28: size is not an identity
    ck("two DIFFERENT-content files can share a byte count",
       len(APACHE_SQUARE.encode()) == len(APACHE_CURLY.encode())
       and sha12(APACHE_SQUARE.encode()) != sha12(APACHE_CURLY.encode()))
    ck("the appendix-stripped identity resolves them as equal",
       sha12(sq) == sha12(cu))

    # 29-30: no crash on degenerate input
    for junk in ("", "   \n\n", "not a licence at all"):
        fam, use, _, _, _ = identify(junk)
        checks.append((f"degenerate input {junk!r} -> UNIDENTIFIED/REVIEW",
                       fam == "UNIDENTIFIED" and use == "REVIEW"))

    failed = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(f"  {'ok  ' if ok else 'FAIL'} {n}")
    if failed:
        print(f"\nself-test FAILED -- {len(failed)} of {len(checks)}")
        return 1
    print(f"\nself-test OK -- {len(checks)} invariants")
    return 0


def run(paths) -> int:
    rows = []
    for p in paths:
        try:
            with open(p, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError as exc:
            print(f"  skip {p}: {exc}")
            continue
        rows.append((p,) + identify(text))
    if not rows:
        print("no readable files")
        return 1
    print(f"{'file':44s} {'family':28s} {'usability':22s} {'id bytes':>9s}  id hash")
    for p, fam, use, nb, h, notes in rows:
        print(f"{os.path.basename(p)[:44]:44s} {fam:28s} {use:22s} {nb:9d}  {h}")
        for n in notes:
            print(f"      - {n}")
    bad = [r for r in rows if r[2] in ("FORBIDDEN", "REVIEW")]
    print(f"\n{len(rows)} file(s); {len(bad)} NOT usable in a client deliverable without legal review")
    return 0


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] == "--self-test":
        return self_test()
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
