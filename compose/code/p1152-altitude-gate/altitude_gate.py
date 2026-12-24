#!/usr/bin/env python3
"""p1152 altitude gate — pase 55.

Encodes the DUAL-ALTITUDE measurement mandated by education's `111-L3` nomination and
tests the `55-P4` claim: the productive legislative altitude is a property of the
(region x legal domain) PAIR, not of the region alone.

For each region the pass ran the regional leg TWICE: once at the altitude the standing
brief implies (the region as a bloc, or the nation), and once at the altitude at which
that region actually legislates vehicle safety. Both counts are recorded here so the
claim is falsifiable from code rather than from prose.

Run:  python3 -I altitude_gate.py
Test: python3 -I altitude_gate_test.py
"""

# region -> (altitude_label, instruments_found) for each of the two legs.
# "instruments" = named, dated regulatory instruments located on the pedestrian
# impact-protection plane this pass. Consumer-rating programmes count as instruments
# ONLY in the class field, never as binding standards.
MEASUREMENTS = {
    "North America": {
        "brief_altitude":   ("state", 0),
        "actual_altitude":  ("federal", 2),
        "instruments": [
            "FMVSS No. 228 (proposed, FR 2024-09-19, doc 2024-20653, docket NHTSA-2024-0057)",
            "NCAP crashworthiness pedestrian protection (final decision Nov 2024, MY2026)",
        ],
        "zero_is_informed_by": "49 U.S.C. 30103(b)(1) expressly preempts non-identical "
                               "state standards on the same aspect of performance",
        "binding_standard": False,
    },
    "EMEA": {
        "brief_altitude":   ("national", 1),
        "actual_altitude":  ("supranational", 2),
        "instruments": [
            "UN R127 04-series amendments, adopted into EU law by Regulation (EU) 2025/460",
            "GSR2 framework Regulation (EU) 2019/2144",
        ],
        "zero_is_informed_by": None,
        "binding_standard": True,
    },
    "APAC": {
        "brief_altitude":   ("regional bloc", 0),
        "actual_altitude":  ("national", 2),
        "instruments": [
            "GB 24550-2024 (China), issued 2024-05-28, status in force, M1/N1",
            "AIS-100 (India), pedestrian protection, phased",
        ],
        "zero_is_informed_by": "no APAC-wide vehicle-safety legislature exists; the bloc "
                               "has no altitude at which this plane could be regulated",
        "binding_standard": True,
    },
    "LATAM": {
        "brief_altitude":   ("regional bloc", 1),
        "actual_altitude":  ("national", 1),
        "instruments": [
            "CONTRAN Resolution No. 717/2017 (Brazil) - technical-studies schedule, NOT binding",
            "Latin NCAP 2026-2029 protocol, in force 2026-01-01 - voluntary, not a standard",
        ],
        "zero_is_informed_by": None,
        "binding_standard": False,
    },
}

CANONICAL_REGIONS = ("North America", "EMEA", "APAC", "LATAM", "Global")


def altitude_shift(region):
    """Instruments gained by asking at the region's ACTUAL legislative altitude."""
    m = MEASUREMENTS[region]
    return m["actual_altitude"][1] - m["brief_altitude"][1]


def regions_where_altitude_matters():
    return [r for r in MEASUREMENTS if altitude_shift(r) > 0]


def verdict_111_L3():
    """education's 111-L3 said: ask at the right altitude and a false zero becomes a finding.
    It is STRUCTURAL if the shift is positive in >=2 regions; a local peculiarity if only 1."""
    movers = regions_where_altitude_matters()
    if len(movers) >= 2:
        return "STRUCTURAL", movers
    if len(movers) == 1:
        return "LOCAL-PECULIARITY", movers
    return "NOT-REPRODUCED", movers


def negative_control_held():
    """The control education demanded: the 'correct' altitude must NOT manufacture an
    obligation where none exists. North America at state altitude must stay 0, and its
    zero must be EXPLAINED rather than merely empty."""
    na = MEASUREMENTS["North America"]
    return na["brief_altitude"][1] == 0 and na["zero_is_informed_by"] is not None


def instrument_class_split():
    """The finding this pass adds on top of altitude: WHICH CLASS of instrument binds."""
    binding = sorted(r for r, m in MEASUREMENTS.items() if m["binding_standard"])
    rating_only = sorted(r for r, m in MEASUREMENTS.items() if not m["binding_standard"])
    return {"binding_type_approval": binding, "voluntary_rating_only": rating_only}


if __name__ == "__main__":
    print("p1152 ALTITUDE GATE - pase 55\n" + "=" * 58)
    for r in CANONICAL_REGIONS:
        if r not in MEASUREMENTS:
            print(f"{r:<15} no plane-specific leg (frontmatter bucket only)")
            continue
        m = MEASUREMENTS[r]
        ba, bn = m["brief_altitude"]
        aa, an = m["actual_altitude"]
        print(f"{r:<15} brief[{ba}]={bn}  actual[{aa}]={an}  shift={altitude_shift(r):+d}")
        if m["zero_is_informed_by"]:
            print(f"{'':15}   zero explained by: {m['zero_is_informed_by']}")
    v, movers = verdict_111_L3()
    print("=" * 58)
    print(f"111-L3 verdict          : {v}  (moved in {len(movers)}: {', '.join(sorted(movers))})")
    print(f"negative control held   : {negative_control_held()}")
    print(f"instrument-class split  : {instrument_class_split()}")
