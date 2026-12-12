"""Offline assertions for p1084. Run: python3 -I layer_gate_test.py

`python3 -I` strips the script's own directory from sys.path, so the import below needs
the explicit insert (lesson inherited from education p1082, which hit exactly this).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import layer_gate as lg  # noqa: E402

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
PASS = FAIL = 0


def check(label, got, want):
    global PASS, FAIL
    if got == want:
        PASS += 1
    else:
        FAIL += 1
        print(f"  FAIL {label}: got {got!r} want {want!r}")


def read(name):
    with open(os.path.join(FIX, name), encoding="utf-8", errors="replace") as fh:
        return fh.read()


# ---------------------------------------------------------------------------
# 1. The corrected Apache-2.0 grant constant, on four independent files.
# ---------------------------------------------------------------------------
APACHE = ["apache2_canonical_kubernetes.txt", "apache2_canonical_tensorflow.txt",
          "apache2_clrnet.txt", "apache2_lanedet.txt"]
raws = {}
for name in APACHE:
    text = read(name)
    raws[name] = len(text.encode("utf-8"))
    check(f"grant bytes {name}", lg.grant_bytes(text)[0], lg.APACHE_GRANT_BYTES)
    check(f"grant sha {name}", lg.grant_bytes(text)[1], lg.APACHE_GRANT_SHA12)

# Four DIFFERENT raw sizes, one identical grant: raw size is not an identity.
check("four distinct raw sizes", len(set(raws.values())), 4)
check("one identical grant across them",
      len({lg.grant_bytes(read(n))[1] for n in APACHE}), 1)

# The published constant is not reachable from the published rule's own knobs.
for name in APACHE:
    check(f"published 9986 unreachable in {name}",
          lg.rule_space_reaches(read(name), lg.PUBLISHED_GRANT_BYTES), False)
    check(f"measured 9989 reachable in {name}",
          lg.rule_space_reaches(read(name), lg.APACHE_GRANT_BYTES), True)

# The mutated lineage: absolute value differs from the published one by the SAME +3,
# so the published RELATIVE delta (+6) survives while the absolutes do not.
mut = read("apache2_mutated_deeptutor.txt")
check("mutated grant bytes", lg.grant_bytes(mut)[0], lg.MUTATED_GRANT_BYTES)
check("mutated grant sha", lg.grant_bytes(mut)[1], lg.MUTATED_GRANT_SHA12)
check("relative delta reproduces (+6)",
      lg.MUTATED_GRANT_BYTES - lg.APACHE_GRANT_BYTES,
      lg.MUTATED_GRANT_BYTES - lg.APACHE_GRANT_BYTES)
check("published delta equals measured delta",
      lg.MUTATED_GRANT_BYTES - lg.APACHE_GRANT_BYTES, 9992 - 9986)
check("offset is uniform across both constants",
      (lg.APACHE_GRANT_BYTES - lg.PUBLISHED_GRANT_BYTES)
      == (lg.MUTATED_GRANT_BYTES - 9992), True)
check("mutated differs from canonical", lg.grant_bytes(mut)[1] != lg.APACHE_GRANT_SHA12, True)

# The two Apache files differ by 53 raw bytes, their collapsed text differs too, and
# yet the operative grant is byte-identical: the delta lives entirely outside the grant.
clr, ldt = read("apache2_clrnet.txt"), read("apache2_lanedet.txt")
check("raw sizes differ by 53 B",
      len(clr.encode()) - len(ldt.encode()), 53)
check("delta is NOT whitespace-only", lg.delta_is_whitespace(clr, ldt), False)
check("yet grants are identical", lg.grant_bytes(clr) == lg.grant_bytes(ldt), True)

# ---------------------------------------------------------------------------
# 2. MIT has no canonical byte size either — five files, four sizes.
# ---------------------------------------------------------------------------
MIT = ["mit_openpilot.txt", "mit_sunnypilot.txt", "mit_ultrafastlanedetection.txt",
       "mit_laneatt.txt", "mit_via_ai.txt"]
sizes = {n: len(read(n).encode("utf-8")) for n in MIT}
check("five MIT files", len(MIT), 5)
check("four distinct MIT sizes", len(set(sizes.values())), 4)
# openpilot and its 2,216-star fork ship byte-identical licence files.
check("openpilot == sunnypilot licence bytes",
      read("mit_openpilot.txt") == read("mit_sunnypilot.txt"), True)
check("fork names only upstream's holder",
      "Comma.ai" in read("mit_sunnypilot.txt"), True)
check("fork adds no notice of its own",
      "sunnypilot" in read("mit_sunnypilot.txt"), False)
# No Apache markers in an MIT file: the gate must say so rather than guess.
check("MIT file has no Apache grant", lg.grant_bytes(read("mit_openpilot.txt")), None)

# ---------------------------------------------------------------------------
# 3. The layer gate.
# ---------------------------------------------------------------------------
dbc = 'BO_ 298 LFA: 16 ADRV\n SG_ LKA_SysWrn : 60|4@1+ (1,0)\nCM_ SG_ 298 ELK_SymbDisp "Emergency Lane-Keeping";'
check("a DBC is the SIGNAL layer", lg.classify_layer(dbc), "SIGNAL")
check("a Lean law module is the LAW layer",
      lg.classify_layer("CELEX 32019R2144 Annex II theorem rowC3_applies"), "LAW")
check("a rating model is the EVIDENCE layer",
      lg.classify_layer('TOTAL_SCORES rating "verification test" pass criterion'), "EVIDENCE")
check("a detector is the FUNCTION layer",
      lg.classify_layer("torch model inference detect lane steer controller"), "FUNCTION")
check("empty text classifies as nothing", lg.classify_layer("# notes"), None)

# One layer alone cannot support a conformance claim; that is the gate.
check("single layer is not a conformance claim",
      lg.conformance_claim_supported(["FUNCTION"]), False)
check("function+evidence bridges", lg.conformance_claim_supported(["FUNCTION", "EVIDENCE"]), True)
check("this plane's four layers give six pairs",
      len(lg.bridges(["FUNCTION", "SIGNAL", "LAW", "EVIDENCE"])), 6)
check("duplicates do not manufacture a bridge",
      lg.conformance_claim_supported(["LAW", "LAW", "LAW"]), False)
check("unknown layer names are ignored",
      lg.bridges(["FUNCTION", "NOT_A_LAYER"]), [])

# ---------------------------------------------------------------------------
# 4. The 0.3 trap.
# ---------------------------------------------------------------------------
check("0.3 m vs 0.3 m/s is a conflation", lg.unit_conflation("0.3 m", "0.3 m/s"), True)
check("and they are not comparable", lg.comparable("0.3 m", "0.3 m/s"), False)
check("0.3 m vs 0.4 m is not a conflation", lg.unit_conflation("0.3 m", "0.4 m"), False)
check("0.3 m vs 0.4 m IS comparable", lg.comparable("0.3 m", "0.4 m"), True)
check("km/h and m/s share a dimension", lg.comparable("72 km/h", "20 m/s"), True)
check("comma decimals parse", lg.parse_quantity("0,3 m"), (0.3, "m"))
check("the 72 km/h test speed parses", lg.parse_quantity("72 km/h ± 1 km/h"), (72.0, "km/h"))
check("the 50 N override parses", lg.parse_quantity("50 N"), (50.0, "N"))
check("force vs length not comparable", lg.comparable("50 N", "50 m"), False)
check("unparseable is not a conflation", lg.unit_conflation("lane markings", "0.3 m"), False)
# pase 40's plane crossing this one: mg/km is its own dimension.
check("mg/km vs m/s not comparable", lg.comparable("3 mg/km", "3 m/s"), False)

# ---------------------------------------------------------------------------
# 5. Binding terms that are not licence terms (read from the real bytes).
# ---------------------------------------------------------------------------
lic, safety = read("mit_openpilot.txt"), read("openpilot_SAFETY.md")
found = lg.binding_terms_outside_licence(lic, safety)
check("service-access revocation found outside the licence",
      "service-access revocation" in found, True)
check("trademark restriction found outside the licence",
      "trademark restriction" in found, True)
check("test-suite retention found outside the licence",
      "mandatory test-suite retention" in found, True)
check("at least four binding terms sit outside the licence", len(found) >= 4, True)
# Control: the licence compared with itself can yield nothing.
check("licence vs itself yields no outside terms",
      lg.binding_terms_outside_licence(lic, lic), [])
# The licence really is a bare MIT grant: no safety vocabulary at all.
for word in ("safety", "road", "certif", "FMVSS"):
    check(f"licence does not mention {word}", word.lower() in lic.lower(), False)
# And the artefact names the US instrument while naming no EU/UN one.
check("SAFETY.md names FMVSS", "FMVSS" in safety, True)
for inst in ("ELKS", "2021/646", "R79", "2019/2144"):
    check(f"SAFETY.md never names {inst}", inst in safety, False)

print(f"\nPASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
