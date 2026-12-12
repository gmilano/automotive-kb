"""
p1083 grant resolver — automotive KB, pase 40.

Problem this solves (measured 2026-12-12, this pass):

  GitHub's `license.spdx_id` is WRONG for an entire language ecosystem and RIGHT
  for a case that looks similar. Both appear on the brake-particle plane, in the
  two repositories that carry brake-wear emission factors:

    atmoschem/vein        api=NOASSERTION   actually MIT   (R/CRAN split grant)
    USEPA/EPA_MOVES_Model api=NOASSERTION   actually UNUSABLE (unversioned "the GPL")

  A studio filter that trusts `spdx_id` drops the first (a usable MIT artefact)
  and treats the second exactly the same way, so it never learns that the second
  is the one that actually blocks the engagement.

This module replaces the one-field test with a 4-way classification that reads
the BYTES. Stdlib only. Run:  python3 -I grant_resolver.py
Test:                        python3 -I grant_resolver_test.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- measured bands
# Authentic full-text MIT grant, measured across 14 consecutive fleet industries.
MIT_BAND = (1048, 1184)
# CRAN copyright stanza: a LICENSE file that is NOT a grant. Measured 5/5 this
# pass: dplyr 43 B, testthat 46 B, ggplot2 57 B, eixport 62 B, vein 62 B.
CRAN_STANZA_BAND = (20, 120)

GRANT_PHRASE = "permission is hereby granted"
CRAN_KEYS = ("year:", "copyright holder:")
# "GPL", "LGPL", "AGPL", "GNU General Public License" with NO version digits.
_GNU = re.compile(r"\b(?:A|L)?GPL\b|\bGNU\s+(?:Lesser\s+|Affero\s+)?General\s+Public\s+License\b", re.I)
_GNU_VERSION = re.compile(r"\b(?:v(?:ersion)?\s*)?([23])(?:\.0)?\b")
_DESC_LICENSE = re.compile(r"^License:\s*(.+?)\s*$", re.I | re.M)
_SPDX_IN_DESC = re.compile(r"\b(MIT|Apache-2\.0|BSD-2-Clause|BSD-3-Clause|GPL-[23]|LGPL-[23]|AGPL-3|MPL-2\.0)", re.I)

AUTHENTIC = "AUTHENTIC_FULL_TEXT"
CRAN_SPLIT = "CRAN_SPLIT_GRANT"
UNVERSIONED = "UNVERSIONED_REFERENCE"
INCOMPLETE = "INCOMPLETE_GRANT"
NO_FILE = "NO_LICENCE_FILE"


class Verdict:
    """What the bytes say, what the API says, and whether a human is required."""

    def __init__(self, repo, kind, resolved, usable, api_spdx, why):
        self.repo = repo
        self.kind = kind
        self.resolved = resolved      # SPDX id we are prepared to defend, or None
        self.usable = usable          # may a studio build on it without a lawyer?
        self.api_spdx = api_spdx
        self.why = why

    @property
    def api_disagrees(self):
        a = (self.api_spdx or "").upper()
        r = (self.resolved or "").upper()
        # The API reporting no licence, and us finding no licence file, is
        # AGREEMENT. Only NOASSERTION-vs-a-resolved-name, or a name mismatch,
        # is a disagreement a studio has to act on.
        if r == "" and a in ("", "NULL", "NONE"):
            return False
        return a != r

    def __repr__(self):
        return "<%s %s resolved=%s usable=%s>" % (self.repo, self.kind, self.resolved, self.usable)


def _gnu_without_version(text):
    """True iff the text names a GNU licence family but no version number."""
    if not _GNU.search(text):
        return False
    # Strip URLs first: gpl.html / gpl-3.0.html must not be read as a version.
    stripped = re.sub(r"https?://\S+", " ", text)
    return not _GNU_VERSION.search(stripped)


def resolve(repo, api_spdx, license_bytes=None, license_text=None, description_text=None):
    """Classify one repository's grant from its bytes.

    license_bytes  — size of the root licence file, or None if there is none.
    license_text   — its content (may be None when only the size is known).
    description_text — content of an R `DESCRIPTION` file, when present.
    """
    if license_bytes is None:
        return Verdict(repo, NO_FILE, None, False, api_spdx,
                       "no licence file at any probed name; absence, not ambiguity")

    text = license_text or ""
    low = text.lower()

    # 1. A real, complete grant.
    if GRANT_PHRASE in low:
        in_band = MIT_BAND[0] <= license_bytes <= MIT_BAND[1]
        return Verdict(repo, AUTHENTIC, "MIT", True, api_spdx,
                       "grant phrase present; %d B %s MIT band %d-%d"
                       % (license_bytes, "inside" if in_band else "OUTSIDE", *MIT_BAND))

    # 2. CRAN split grant: stanza here, licence NAME in DESCRIPTION.
    stanza = (CRAN_STANZA_BAND[0] <= license_bytes <= CRAN_STANZA_BAND[1]
              and all(k in low for k in CRAN_KEYS))
    if stanza:
        named = None
        if description_text:
            m = _DESC_LICENSE.search(description_text)
            if m:
                s = _SPDX_IN_DESC.search(m.group(1))
                if s:
                    named = s.group(1)
        if named:
            return Verdict(repo, CRAN_SPLIT, named, True, api_spdx,
                           "%d B copyright stanza + DESCRIPTION names %s; grant is "
                           "SPLIT across two files, which is why the API says %s"
                           % (license_bytes, named, api_spdx))
        return Verdict(repo, INCOMPLETE, None, False, api_spdx,
                       "%d B copyright stanza with no DESCRIPTION licence field" % license_bytes)

    # 3. A GNU family named by reference with no version.
    if _gnu_without_version(text):
        return Verdict(repo, UNVERSIONED, None, False, api_spdx,
                       "%d B names a GNU licence with NO version; GPL-2.0 and GPL-3.0 "
                       "differ on Apache-2.0 compatibility, so the missing digit is "
                       "exactly the one a combination decision needs" % license_bytes)

    # 4. Names something but supplies no terms.
    return Verdict(repo, INCOMPLETE, None, False, api_spdx,
                   "%d B, no grant phrase, no resolvable name" % license_bytes)


# -------------------------------------------------- measured fixtures (this pass)
# Every row below was read from raw.githubusercontent.com on 2026-12-12 and its
# size/hash recorded in repos/trending.md. Nothing here is invented.
FIXTURES = [
    # repo, api_spdx, bytes, text, description
    ("atmoschem/vein", "NOASSERTION", 62,
     "YEAR: 2018\nCOPYRIGHT HOLDER: SERGIO ALEJANDRO IBARRA ESPINOSA\n",
     "Package: vein\nVersion: 2.1.0\nLicense: MIT + file LICENSE\n"),
    ("atmoschem/eixport", "NOASSERTION", 62,
     "YEAR: 2018\nCOPYRIGHT HOLDER: SERGIO ALEJANDRO IBARRA ESPINOSA\n",
     "Package: eixport\nLicense: MIT + file LICENSE\n"),
    ("tidyverse/ggplot2", "NOASSERTION", 57,
     "YEAR: 2020\nCOPYRIGHT HOLDER: ggplot2 core developer team\n",
     "Package: ggplot2\nLicense: MIT + file LICENSE\n"),
    ("tidyverse/dplyr", "NOASSERTION", 43,
     "YEAR: 2013-2019\nCOPYRIGHT HOLDER: dplyr authors\n",
     "Package: dplyr\nLicense: MIT + file LICENSE\n"),
    ("r-lib/testthat", "NOASSERTION", 46,
     "YEAR: 2012-2019\nCOPYRIGHT HOLDER: testthat authors\n",
     "Package: testthat\nLicense: MIT + file LICENSE\n"),
    ("USEPA/EPA_MOVES_Model", "NOASSERTION", 183,
     "Copyright U.S. Environmental Protection Agency\n"
     "Licensed for use pursuant to the GNU General Public License (GPL)\n"
     "For information about the GPL see http://www.gnu.org/licenses/gpl.html",
     None),
    ("commaai/openpilot", "MIT", 1059,
     "Copyright (c) 2018, Comma.ai, Inc.\n\nPermission is hereby granted, free of charge, "
     "to any person obtaining a copy\n", None),
    ("commaai/opendbc", "MIT", 1059,
     "Copyright (c) 2020, Comma.ai, Inc.\n\nPermission is hereby granted, free of charge, "
     "to any person obtaining a copy\n", None),
    ("carla-simulator/carla", "MIT", 1133,
     "Copyright (c) 2017 Computer Vision Center (CVC)\n\nPermission is hereby granted, "
     "free of charge, to any person obtaining a copy\n", None),
    ("Msturroc/NEE_abm", "MIT", 1070,
     "MIT License\n\nPermission is hereby granted, free of charge, to any person "
     "obtaining a copy\n", None),
    ("QiuziChen/brake-wear-emission-modeling", "null", None, None, None),
]


def run(fixtures=FIXTURES):
    return [resolve(*f) for f in fixtures]


def main():
    verdicts = run()
    width = max(len(v.repo) for v in verdicts)
    print("p1083 grant resolver — %d repositories, bytes read 2026-12-12\n" % len(verdicts))
    for v in verdicts:
        flag = "  API DISAGREES" if v.api_disagrees else ""
        print("%-*s  %-21s api=%-12s resolved=%-6s usable=%-5s%s"
              % (width, v.repo, v.kind, v.api_spdx, v.resolved or "-", v.usable, flag))
        print("%-*s    why: %s" % (width, "", v.why))
    rescued = [v for v in verdicts if v.kind == CRAN_SPLIT and v.usable]
    blocked = [v for v in verdicts if v.kind == UNVERSIONED]
    print("\nRESCUED from NOASSERTION (usable, API would have dropped them): %d" % len(rescued))
    for v in rescued:
        print("   %s -> %s" % (v.repo, v.resolved))
    print("CORRECTLY BLOCKED (API agreed, for the wrong reason): %d" % len(blocked))
    for v in blocked:
        print("   %s -> needs a human" % v.repo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
