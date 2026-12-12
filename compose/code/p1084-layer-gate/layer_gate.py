"""p1084 — the layer gate, the corrected Apache-2.0 grant constant, and the 0.3 trap.

Four gates, standard library only, no network. Built for pase 41 of the automotive KB.

WHY THIS EXISTS
---------------
1. `grant_bytes` recomputes the operative Apache-2.0 grant. The fleet has published
   `9,986 B / b3d6253ef414` as "the Apache-2.0 operative grant" since p1079 and has
   instructed every later pass to *execute the constant before citing it*. This pass
   executed it on four independent canonical files and measured `9,989 B /
   b5f751827d25`. `rule_space_reaches` proves the published value is not reachable from
   any on/off combination of the published rule's own degrees of freedom, so the
   discrepancy is not a documentation gap. The published RELATIVE delta (+6 B for the
   mutated lineage) does reproduce exactly, so the offset is uniform.
2. `classify_layer` implements this plane's finding: open supply is stratified into
   FUNCTION / SIGNAL / LAW / EVIDENCE layers that are each populated and never bridged.
3. `unit_conflation` refuses to compare a lateral EXCURSION limit (0.3 m, Reg. (EU)
   2021/646) with a lateral VELOCITY band (0.3 m/s, Euro NCAP 2026). Same numeral,
   different quantity; this plane is the second after pase 40 where the unit is the trap.
4. `binding_terms_outside_licence` answers "is the licence file the whole grant?" — on
   this plane the binding conditions are enforced by service-access revocation and sit
   in a docs file no licence filter reads.
"""
import hashlib
import re

APACHE_START = "TERMS AND CONDITIONS FOR USE"
APACHE_END = "END OF TERMS AND CONDITIONS"

# Measured this pass on four independent files (kubernetes, tensorflow, CLRNet, lanedet).
APACHE_GRANT_BYTES = 9989
APACHE_GRANT_SHA12 = "b5f751827d25"
# What the fleet published and every later pass was told to cite.
PUBLISHED_GRANT_BYTES = 9986
PUBLISHED_GRANT_SHA12 = "b3d6253ef414"
# The mutated lineage documented by the education KB (two inserted "the", one those->any).
MUTATED_GRANT_BYTES = 9995
MUTATED_GRANT_SHA12 = "030e4cffdaf6"


def _lines(text, collapse_crlf=True):
    if collapse_crlf:
        text = text.replace("\r\n", "\n")
    return text.split("\n")


def grant_segment(text, start_incl=True, end_incl=True, rstrip=True, drop_blank=True):
    """Extract the operative grant. Defaults are the rule as the fleet published it."""
    t = _lines(text)
    s = [i for i, l in enumerate(t) if APACHE_START in l]
    e = [i for i, l in enumerate(t) if APACHE_END in l]
    if not s or not e:
        return None
    a = s[0] if start_incl else s[0] + 1
    b = e[0] + 1 if end_incl else e[0]
    seg = t[a:b]
    if rstrip:
        seg = [l.rstrip() for l in seg]
    if drop_blank:
        seg = [l for l in seg if l.strip()]
    return "\n".join(seg)


def grant_bytes(text):
    """(length, sha256-12) of the operative grant, or None if no Apache markers."""
    seg = grant_segment(text)
    if seg is None:
        return None
    b = seg.encode("utf-8")
    return len(b), hashlib.sha256(b).hexdigest()[:12]


def rule_space_reaches(text, target_bytes):
    """Can ANY on/off combination of the published rule's knobs reach target_bytes?

    The published rule has four documented degrees of freedom plus CRLF handling and a
    trailing-newline choice. If a target is unreachable across all of them, the gap is
    in the constant and not in the prose that describes how to compute it.
    """
    for crlf in (True, False):
        for si in (True, False):
            for ei in (True, False):
                for rs in (True, False):
                    for db in (True, False):
                        for trail in ("", "\n"):
                            t = text if crlf else text.replace("\r\n", "\n")
                            seg = grant_segment(t, si, ei, rs, db)
                            if seg is None:
                                continue
                            if len((seg + trail).encode("utf-8")) == target_bytes:
                                return True
    return False


def collapsed_sha12(text):
    """Whitespace-invariant identity: survives re-indent, re-wrap and CRLF."""
    return hashlib.sha256(" ".join(text.split()).encode("utf-8")).hexdigest()[:12]


def delta_is_whitespace(a, b):
    """True when two texts differ only in whitespace (inherited from education p1082)."""
    return collapsed_sha12(a) == collapsed_sha12(b)


# ---------------------------------------------------------------- the layer gate

LAYERS = ("FUNCTION", "SIGNAL", "LAW", "EVIDENCE")

_SIGNAL_MARKERS = (r"\bBO_\b", r"\bSG_\b", r"\bCM_\b", r"\bVAL_\b", r"\.dbc\b")
_LAW_MARKERS = (r"\bCELEX\b", r"\b3?2?0?2\d{1,3}R\d{4}\b", r"\bELI\b",
                r"\bAnnex\s+I{1,3}\b", r"\btheorem\b", r"\bOfficial Journal\b")
_EVIDENCE_MARKERS = (r"\bscore\b", r"\brating\b", r"\bverification test\b",
                     r"\bpass criterion\b", r"\btest outcome\b")
_FUNCTION_MARKERS = (r"\bmodel\b", r"\binference\b", r"\btorch\b", r"\bdetect\w*\b",
                     r"\bcontroller?\b", r"\bsteer\w*\b")


def _hits(text, pats):
    return sum(1 for p in pats if re.search(p, text, re.I))


def classify_layer(text):
    """Which layer of this plane's stack does an artefact sit on?

    Returns the layer with the most marker hits, or None when nothing matches. SIGNAL is
    checked first because a DBC file also contains function words, and a DBC marker is
    structural (a record type) rather than vocabulary.
    """
    if _hits(text, _SIGNAL_MARKERS) >= 2:
        return "SIGNAL"
    scores = {
        "LAW": _hits(text, _LAW_MARKERS),
        "EVIDENCE": _hits(text, _EVIDENCE_MARKERS),
        "FUNCTION": _hits(text, _FUNCTION_MARKERS),
    }
    best = max(scores, key=lambda k: scores[k])
    return best if scores[best] else None


def bridges(layers):
    """A conformance claim needs two layers in ONE artefact. Count distinct pairs."""
    seen = sorted({l for l in layers if l in LAYERS})
    return [(a, b) for i, a in enumerate(seen) for b in seen[i + 1:]]


def conformance_claim_supported(layers):
    """The stratification gate: one layer alone can never support a conformance claim."""
    return len(bridges(layers)) > 0


# ------------------------------------------------------------- the 0.3 trap

_QTY = re.compile(r"(?P<num>\d+(?:[.,]\d+)?)\s*(?P<unit>m/s|m/s\^?2|km/h|m|N|mg/km)\b")

_DIMENSION = {"m": "length", "m/s": "velocity", "km/h": "velocity",
              "N": "force", "mg/km": "mass_per_distance", "m/s^2": "acceleration"}


def parse_quantity(s):
    m = _QTY.search(s)
    if not m:
        return None
    return float(m.group("num").replace(",", ".")), m.group("unit")


def unit_conflation(a, b):
    """True when two quantity strings share a NUMBER but not a DIMENSION.

    `unit_conflation("0.3 m", "0.3 m/s")` is the exact trap on this plane: Reg. (EU)
    2021/646 gates a lateral excursion of 0.3 m past the marking; Euro NCAP's published
    2026 model bands lateral velocity at 0.3 m/s. Equal numerals, unequal quantities.
    """
    pa, pb = parse_quantity(a), parse_quantity(b)
    if not pa or not pb:
        return False
    same_number = pa[0] == pb[0]
    same_dim = _DIMENSION.get(pa[1]) == _DIMENSION.get(pb[1])
    return same_number and not same_dim


def comparable(a, b):
    """Two quantities may be compared only when their dimensions agree."""
    pa, pb = parse_quantity(a), parse_quantity(b)
    if not pa or not pb:
        return False
    return _DIMENSION.get(pa[1]) == _DIMENSION.get(pb[1])


# ------------------------------------- binding terms that are not licence terms

_BINDING = (
    (r"banned from", "service-access revocation"),
    (r"cannot use the .{0,24}trademark", "trademark restriction"),
    (r"must preserve the full", "mandatory test-suite retention"),
    (r"no warranty of fitness", "warranty disclaimer"),
    (r"not an autonomous driving system", "capability disclaimer"),
)


def binding_terms_outside_licence(licence_text, other_text):
    """Conditions that bind a forker but are absent from the licence file.

    Returns the list of (pattern-name) found in `other_text` and NOT in `licence_text`.
    A non-empty result means the SPDX field cannot describe this artefact's real terms.
    """
    out = []
    for pat, name in _BINDING:
        in_other = re.search(pat, other_text, re.I) is not None
        in_lic = re.search(pat, licence_text, re.I) is not None
        if in_other and not in_lic:
            out.append(name)
    return out
