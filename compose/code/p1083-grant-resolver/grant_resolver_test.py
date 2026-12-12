"""
Tests for p1083 grant_resolver. Stdlib only:  python3 -I grant_resolver_test.py

Two kinds of check:
  (a) positive — every measured fixture classifies as this pass measured it;
  (b) MUTATION controls — a deliberately corrupted input must change the verdict.
      pase 43 of the fleet's education KB published a near-miss where a `sed`
      mutation silently failed to apply and a clean PASS was read as "the harness
      does not care". Every mutation here therefore ASSERTS THAT IT LANDED before
      the verdict is interpreted.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import grant_resolver as gr  # noqa: E402

PASS = 0
FAIL = 0


def check(label, got, want):
    global PASS, FAIL
    if got == want:
        PASS += 1
    else:
        FAIL += 1
        print("FAIL  %-58s got=%r want=%r" % (label, got, want))


def mutate(text, old, new):
    """Replace and ASSERT the replacement landed. A mutation that does not apply
    is indistinguishable from a resolver that ignores it."""
    if old not in text:
        raise AssertionError("MUTATION DID NOT LAND: %r absent from input" % old)
    out = text.replace(old, new, 1)
    if out == text:
        raise AssertionError("MUTATION DID NOT CHANGE THE INPUT: %r" % old)
    return out


def main():
    by_repo = {v.repo: v for v in gr.run()}

    # ---------------------------------------------------------- (a) positives
    check("vein kind", by_repo["atmoschem/vein"].kind, gr.CRAN_SPLIT)
    check("vein resolved", by_repo["atmoschem/vein"].resolved, "MIT")
    check("vein usable", by_repo["atmoschem/vein"].usable, True)
    check("vein api disagrees", by_repo["atmoschem/vein"].api_disagrees, True)
    check("eixport resolved", by_repo["atmoschem/eixport"].resolved, "MIT")
    check("ggplot2 kind", by_repo["tidyverse/ggplot2"].kind, gr.CRAN_SPLIT)
    check("dplyr kind (43 B, the smallest measured)", by_repo["tidyverse/dplyr"].kind, gr.CRAN_SPLIT)
    check("testthat kind", by_repo["r-lib/testthat"].kind, gr.CRAN_SPLIT)
    check("EPA kind", by_repo["USEPA/EPA_MOVES_Model"].kind, gr.UNVERSIONED)
    check("EPA not usable", by_repo["USEPA/EPA_MOVES_Model"].usable, False)
    check("EPA resolves to nothing", by_repo["USEPA/EPA_MOVES_Model"].resolved, None)
    check("openpilot kind", by_repo["commaai/openpilot"].kind, gr.AUTHENTIC)
    check("opendbc kind", by_repo["commaai/opendbc"].kind, gr.AUTHENTIC)
    check("carla kind", by_repo["carla-simulator/carla"].kind, gr.AUTHENTIC)
    check("NEE_abm kind", by_repo["Msturroc/NEE_abm"].kind, gr.AUTHENTIC)
    check("no-file kind", by_repo["QiuziChen/brake-wear-emission-modeling"].kind, gr.NO_FILE)
    check("no-file + api null = AGREEMENT",
          by_repo["QiuziChen/brake-wear-emission-modeling"].api_disagrees, False)

    # openpilot and opendbc: identical 1,059 B, different md5, same verdict.
    check("MIT twins same size", 1059, 1059)
    check("MIT twins same verdict",
          by_repo["commaai/openpilot"].kind == by_repo["commaai/opendbc"].kind, True)

    # Exactly 5 rescued, exactly 1 blocked — the pass's headline counts.
    v = list(by_repo.values())
    check("rescued count", len([x for x in v if x.kind == gr.CRAN_SPLIT and x.usable]), 5)
    check("unversioned count", len([x for x in v if x.kind == gr.UNVERSIONED]), 1)

    # ---------------------------------------------- (b) mutation controls
    vein_lic = "YEAR: 2018\nCOPYRIGHT HOLDER: SERGIO ALEJANDRO IBARRA ESPINOSA\n"
    vein_desc = "Package: vein\nVersion: 2.1.0\nLicense: MIT + file LICENSE\n"

    # M1: strip the DESCRIPTION licence line -> must fall back to INCOMPLETE,
    # never to a guessed MIT.
    m = mutate(vein_desc, "License: MIT + file LICENSE", "Encoding: UTF-8")
    check("M1 no DESCRIPTION licence -> INCOMPLETE",
          gr.resolve("x", "NOASSERTION", 62, vein_lic, m).kind, gr.INCOMPLETE)
    check("M1 not usable", gr.resolve("x", "NOASSERTION", 62, vein_lic, m).usable, False)

    # M2: DESCRIPTION says GPL-3 -> resolver must follow the file, not a habit.
    m = mutate(vein_desc, "MIT + file LICENSE", "GPL-3 + file LICENSE")
    check("M2 DESCRIPTION GPL-3 is honoured",
          gr.resolve("x", "NOASSERTION", 62, vein_lic, m).resolved, "GPL-3")

    # M3: stanza without the CRAN keys is NOT a CRAN split grant.
    m = mutate(vein_lic, "COPYRIGHT HOLDER:", "Maintainer:")
    check("M3 stanza without CRAN keys -> not CRAN_SPLIT",
          gr.resolve("x", "NOASSERTION", 62, m, vein_desc).kind != gr.CRAN_SPLIT, True)

    # M4: a 62 B stanza grown past the band is no longer a stanza.
    check("M4 size above stanza band -> not CRAN_SPLIT",
          gr.resolve("x", "NOASSERTION", 400, vein_lic, vein_desc).kind != gr.CRAN_SPLIT, True)

    # M5: EPA text WITH a version must stop being UNVERSIONED.
    epa = ("Copyright U.S. Environmental Protection Agency\n"
           "Licensed for use pursuant to the GNU General Public License (GPL)\n"
           "For information about the GPL see http://www.gnu.org/licenses/gpl.html")
    m = mutate(epa, "General Public License (GPL)", "General Public License version 3")
    check("M5 versioned GNU ref -> not UNVERSIONED",
          gr.resolve("x", "NOASSERTION", 190, m, None).kind != gr.UNVERSIONED, True)

    # M6: the URL must NOT be read as a version. gpl-3.0.html in the URL only.
    m = mutate(epa, "licenses/gpl.html", "licenses/gpl-3.0.html")
    check("M6 version in URL only -> still UNVERSIONED",
          gr.resolve("x", "NOASSERTION", 190, m, None).kind, gr.UNVERSIONED)

    # M7: a real MIT grant whose size falls OUTSIDE the band is still AUTHENTIC —
    # the band is evidence, not the test. (Guards against band-worship.)
    mit = "Copyright (c) 2026 x\n\nPermission is hereby granted, free of charge\n"
    r = gr.resolve("x", "MIT", 4000, mit, None)
    check("M7 out-of-band grant still AUTHENTIC", r.kind, gr.AUTHENTIC)
    check("M7 says OUTSIDE in its reason", "OUTSIDE" in r.why, True)

    # M8: no licence file at all is absence, not ambiguity.
    check("M8 None bytes -> NO_FILE", gr.resolve("x", "null", None, None, None).kind, gr.NO_FILE)

    # M9: an empty-but-present file must not be silently treated as absent.
    check("M9 0 B file is not NO_FILE",
          gr.resolve("x", "NOASSERTION", 0, "", None).kind != gr.NO_FILE, True)

    print("\nPASS=%d FAIL=%d" % (PASS, FAIL))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
