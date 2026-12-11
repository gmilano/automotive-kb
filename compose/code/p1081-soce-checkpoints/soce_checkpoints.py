#!/usr/bin/env python3
"""
p1081 — Which Euro 7 / UN GTR 22 battery-durability checkpoint actually binds?

Standard library only. No network call. No credentials. Reads one pinned snapshot
next to this file, so the published numbers survive upstream drift.

Two questions, both answered by arithmetic that nobody appears to have performed:

(1) THE RAY. Each checkpoint is a pair (years, km) applied "whichever comes first".
    Dividing km by years turns each checkpoint into an average annual mileage. If the
    two checkpoints share that quotient they lie on ONE ray, and a single crossover
    mileage decides which limb governs at BOTH checkpoints at once.

(2) THE BINDING CHECKPOINT. Model fade as SOCE(t) = 100 - k*t**p and calibrate k so the
    FIRST checkpoint is met exactly. Then the second checkpoint is the binding constraint
    iff the fade it permits is exceeded, i.e. iff

        fade1 * (t2/t1)**p  >  fade2        where fade_i = 100 - min_pct_i

    which is monotone in p, so there is exactly one breakpoint

        p* = ln(fade2/fade1) / ln(t2/t1)

    Below p* the early checkpoint binds; above it the late one does. p* is reported in
    closed form AND re-derived by bisection, and the two must agree.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_regimes():
    with open(os.path.join(HERE, "snapshot_thresholds.json"), encoding="utf-8") as fh:
        return json.load(fh)["regimes"]


def ray(cp):
    """Average annual mileage implied by a (years, km) checkpoint."""
    return cp["km"] / cp["years"]


def breakpoint_closed_form(c1, c2):
    fade1 = 100.0 - c1["min_pct"]
    fade2 = 100.0 - c2["min_pct"]
    return math.log(fade2 / fade1) / math.log(c2["years"] / c1["years"])


def late_checkpoint_binds(c1, c2, p):
    """True iff a fade law calibrated to meet c1 exactly then fails c2."""
    fade1 = 100.0 - c1["min_pct"]
    fade2 = 100.0 - c2["min_pct"]
    return fade1 * (c2["years"] / c1["years"]) ** p > fade2


def breakpoint_by_bisection(c1, c2, lo=0.01, hi=5.0, iters=200):
    """Independent re-derivation: find p where the binding checkpoint switches."""
    if late_checkpoint_binds(c1, c2, lo) == late_checkpoint_binds(c1, c2, hi):
        raise AssertionError("no sign change in bracket")
    for _ in range(iters):
        mid = (lo + hi) / 2.0
        if late_checkpoint_binds(c1, c2, mid) == late_checkpoint_binds(c1, c2, lo):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def soce_at(c1, c2, p):
    """SOCE at the late checkpoint for a law meeting the early one exactly."""
    fade1 = 100.0 - c1["min_pct"]
    return 100.0 - fade1 * (c2["years"] / c1["years"]) ** p


def main():
    regimes = load_regimes()

    print("=" * 78)
    print("(1) THE RAY — is 'whichever comes first' one crossover or two?")
    print("=" * 78)
    for r in regimes:
        r1, r2 = ray(r["c1"]), ray(r["c2"])
        same = abs(r1 - r2) < 1e-9
        print("  %-14s c1 = %6.0f km/y   c2 = %6.0f km/y   same ray: %s"
              % (r["id"], r1, r2, "YES" if same else "NO"))
    rays = {ray(r["c1"]) for r in regimes} | {ray(r["c2"]) for r in regimes}
    assert len(rays) == 1, rays
    print("\n  ALL checkpoints of ALL four regimes lie on ONE ray: %.0f km/year." % rays.pop())
    print("  => below that annual mileage the TIME limb governs at both checkpoints;")
    print("     above it the DISTANCE limb governs at both. There is no mileage band")
    print("     in which the two checkpoints disagree about which limb applies.")

    print()
    print("=" * 78)
    print("(2) THE BINDING CHECKPOINT — one number decides it, and it is not a threshold")
    print("=" * 78)
    print("  %-14s %-9s %-9s %-9s %s" % ("regime", "fade1", "fade2", "p*", "p* by bisection"))
    stars = {}
    for r in regimes:
        c1, c2 = r["c1"], r["c2"]
        pc = breakpoint_closed_form(c1, c2)
        pb = breakpoint_by_bisection(c1, c2)
        assert abs(pc - pb) < 1e-6, (pc, pb)
        stars[r["id"]] = pc
        print("  %-14s %5.1f pp   %5.1f pp   %7.4f   %7.4f  (agree)"
              % (r["id"], 100 - c1["min_pct"], 100 - c2["min_pct"], pc, pb))

    print()
    print("  Allowed average fade rate, early span vs late span:")
    for r in regimes:
        c1, c2 = r["c1"], r["c2"]
        e = (100 - c1["min_pct"]) / c1["years"]
        l = (c1["min_pct"] - c2["min_pct"]) / (c2["years"] - c1["years"])
        print("    %-14s %.2f pp/y for years 0-%d, then %.2f pp/y for years %d-%d"
              % (r["id"], e, c1["years"], l, c1["years"], c2["years"]))

    print()
    print("=" * 78)
    print("(3) WHAT A COMPLIANT-AT-5-YEARS BATTERY DOES AT 8 YEARS")
    print("=" * 78)
    hdr = "  %-6s" % "p"
    for r in regimes:
        hdr += " | %-22s" % r["id"]
    print(hdr)
    for p in (0.3, 0.5, 0.6, 0.7159, 0.8628, 1.0, 1.2):
        row = "  %-6.4f" % p
        for r in regimes:
            v = soce_at(r["c1"], r["c2"], p)
            need = r["c2"]["min_pct"]
            row += " | %5.1f%% vs %4.1f%%  %-4s" % (v, need, "FAIL" if v < need - 1e-12 else "pass")
        print(row)

    print()
    print("=" * 78)
    print("(4) THE CONSEQUENCE OF THE EU's EXTRA TWO POINTS")
    print("=" * 78)
    un = stars["UN-GTR22-LDV"]
    eu = stars["EU-EURO7-M1"]
    print("  UN GTR 22 baseline (70%% at 8 y): p* = %.4f" % un)
    print("  Euro 7 cars        (72%% at 8 y): p* = %.4f" % eu)
    print("  The EU's 2 pp tightening moves p* DOWN by %.4f." % (un - eu))
    print("  For any battery whose fade exponent lies in (%.4f, %.4f) the binding" % (eu, un))
    print("  checkpoint CHANGES IDENTITY between the two regimes: under the UN baseline")
    print("  the 5-year checkpoint governs design, under Euro 7 the 8-year one does.")
    print("  So the 2 pp is not merely a higher floor; it RELOCATES the constraint that")
    print("  a cell-selection decision has to be optimised against.")
    print()
    print("  Textbook calendar ageing is p = 0.5, which sits BELOW every p* here, so for")
    print("  a sqrt-of-time battery the 5-year checkpoint binds under all four regimes.")
    print("  Cycle-dominated linear wear is p = 1.0, ABOVE every p*, so there the 8-year")
    print("  checkpoint binds under all four. The regime only changes the WIDTH of the")
    print("  band in between -- and the vans band is the narrowest (p* = %.4f)."
          % stars["EU-EURO7-N1"])


if __name__ == "__main__":
    main()
