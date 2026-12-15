#!/usr/bin/env python3
"""p1086-instrument-gate — decide WHICH CHANNEL and WHICH TOKEN to search on a
mandated plane, before spending a single API call on the wrong one.

Encodes two laws measured in automotive `pase 43` / `p1086` (2026-12-15):

  N379  On a mandated plane, search the INSTRUMENT DESIGNATION with search/code,
        not the FUNCTION NAME with search/repositories.
        Measured: `crash data retrieval` -> 10 repos, 0 on-plane.
                  `"UN R160"`            -> 112 code hits, 5 on-plane repos,
                                            3 containing real EDR source files.

  N380  REGULATOR-MINTED tokens collide; ENGINEER-MINTED tokens are clean.
        A regulator mints short, abstract, English words so they survive
        translation into 27 languages -- exactly the words every other industry
        reaches for.  An engineer mints a word bound to a CONNECTOR, a BUS or a
        PROTOCOL, and nobody else wants it.

This file does NO network I/O.  It classifies tokens and emits the query plan.
Run the measurement yourself; the point of the gate is to stop you measuring the
wrong thing.

    python3 -I instrument_gate.py --self-test
    python3 -I instrument_gate.py --plane fixtures/un-r160.json
"""
import json, re, sys, argparse

# A designation is <letters/digits> bound to an issuing body.  These are the
# shapes that actually occur in automotive compliance text.
DESIGNATION = re.compile(r"""(?ix)
      \b(?:UN\s?)?R\s?\d{2,3}\b            # UN R160, R169, UNR155
    | \b\d{2}\s?CFR\s?(?:Part\s?)?\d+\b    # 49 CFR 563 / 49 CFR Part 563
    | \bFMVSS\s?\d+\b                      # FMVSS 563
    | \bGB\s?\d{4,5}(?:[-.]\d{4})?\b       # GB 39732-2020
    | \b(?:EU|EC)\)?\s?\d{4}/\d{2,4}\b     # (EU) 2019/2144
    | \bISO\s?\d{3,5}(?:-\d+)?\b           # ISO 26262-6
    | \bE/ECE/TRANS/\S+\b
""")

# Why a token collides.  Order matters: first hit wins.
CONNECTOR_HINTS = ("obd", "can", "lin", "doip", "j1939", "uds", "dbc", "kwp",
                   "flexray", "ethernet", "telematics", "ecu", "pid")

def mint(tok: str) -> str:
    """REGULATOR-minted (short, abstract, English) vs ENGINEER-minted (bound to
    a connector/bus/protocol).  Returns 'engineer', 'regulator' or 'unknown'."""
    t = tok.strip().lower()
    if not t:
        return "unknown"
    if any(h in t for h in CONNECTOR_HINTS):
        return "engineer"
    # One or two short abstract English words with no numerals and no bus name.
    words = re.split(r"[\s_\-]+", t)
    if len(words) <= 2 and all(w.isalpha() for w in words) and len(t) <= 12:
        return "regulator"
    return "unknown"

def plan(plane: dict) -> list:
    """Emit an ordered query plan for a plane spec."""
    out = []
    for d in plane.get("instruments", []):
        # Both spellings, always -- `"UN R160"`=112 vs `"UNECE R160"`=4 (28x).
        for form in sorted({d, d.replace("UN ", "UNECE "), d.replace("UNECE ", "UN ")}):
            out.append({"channel": "search/code", "q": f'"{form}"',
                        "why": "N379: instrument designation is unique to duty-aware code",
                        "priority": 1})
    for f in plane.get("functions", []):
        out.append({"channel": "search/repositories", "q": f,
                    "why": f"N380: function name is {mint(f)}-minted; expect collisions",
                    "priority": 3 if mint(f) == "regulator" else 2})
    for t in plane.get("tokens", []):
        m = mint(t)
        out.append({"channel": "search/repositories", "q": f"{t} in:name",
                    "why": f"N380: {m}-minted -- "
                           + ("VERIFY HEAD PRECISION BEFORE USING THE COUNT"
                              if m == "regulator" else "count is probably usable"),
                    "priority": 4 if m == "regulator" else 2})
    return sorted(out, key=lambda r: r["priority"])

def is_designation(s: str) -> bool:
    return bool(DESIGNATION.search(s))

# ---------------------------------------------------------------- self-test
def _self_test() -> int:
    inv = 0
    def eq(got, want, label):
        nonlocal inv
        inv += 1
        if got != want:
            print(f"FAIL {label}: got {got!r} want {want!r}")
            raise SystemExit(1)

    # 1-7: designation recogniser, on strings measured this pass
    for s in ["UN R160", "UN R169", "49 CFR 563", "49 CFR Part 563",
              "FMVSS 563", "(EU) 2019/2144", "GB 39732-2020"]:
        eq(is_designation(s), True, f"designation {s!r}")
    # 8-10: NOT designations -- these are the words that burned this pass
    for s in ["crash data retrieval", "event data recorder", "freeze frame"]:
        eq(is_designation(s), False, f"not-designation {s!r}")
    # 11-16: the mint classifier against pase 43's measured verdicts
    for tok, want in [("edr", "regulator"), ("cdr", "regulator"),
                      ("blackbox", "regulator"), ("freezeframe", "regulator"),
                      ("obdii", "engineer"), ("canbus", "engineer")]:
        eq(mint(tok), want, f"mint {tok!r}")
    # 17: telematics is engineer-minted even though it is one abstract word,
    #     because it names the bus-side discipline (measured CLEAN at 1,416).
    eq(mint("telematics"), "engineer", "mint 'telematics'")
    # 18: the plan puts search/code on the instrument FIRST
    pl = plan({"instruments": ["UN R160"], "functions": ["crash data retrieval"],
               "tokens": ["edr", "obdii"]})
    eq(pl[0]["channel"], "search/code", "plan head is search/code")
    # 19: both spellings of the instrument are emitted (112 vs 4, 28x)
    qs = [r["q"] for r in pl if r["channel"] == "search/code"]
    eq(sorted(qs), ['"UN R160"', '"UNECE R160"'], "both instrument spellings")
    # 20: a regulator-minted token is ranked BELOW an engineer-minted one
    pe = [r for r in pl if r["q"].startswith("edr")][0]["priority"]
    po = [r for r in pl if r["q"].startswith("obdii")][0]["priority"]
    eq(pe > po, True, "regulator token deprioritised")
    print(f"self-test OK -- {inv} invariants")
    return 0

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--plane")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    if not a.plane:
        ap.print_help()
        return 2
    with open(a.plane, encoding="utf-8") as fh:
        spec = json.load(fh)
    print(f"# plane: {spec.get('name','(unnamed)')}")
    for r in plan(spec):
        print(f"[{r['priority']}] {r['channel']:22s} {r['q']:34s} {r['why']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
