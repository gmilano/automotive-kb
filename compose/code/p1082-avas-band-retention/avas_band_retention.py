"""p1082 — the AVAS band-retention gate: UN R138 para 6.2.3 against para 6.2.8.

Two clauses of one regulation have never been checked against each other:

  para 6.2.8  the alert must clear a minimum level in specified ONE-THIRD-OCTAVE
              BANDS (FMVSS No. 141 does the same thing with its own tables);
  para 6.2.3  the alert's pitch must SHIFT with road speed, at a rate the
              secondary sources give as "more than 0.8 per cent per km/h".

A one-third-octave band is only 2**(1/3) wide. So a tone sitting at a band
centre walks out of that band after a finite amount of speed change, and this
file computes that amount, compares it with the mandated speed windows, and
reports what it costs the four-band option.

Standard library only. Run from this directory:

    python3 -I avas_band_retention.py
"""

from __future__ import annotations

import json
import math
import pathlib
import sys

SNAPSHOT = pathlib.Path(__file__).with_name("snapshot_tables.json")

# IEC 61260 base-2 one-third-octave geometry.
BAND_RATIO = 2.0 ** (1.0 / 3.0)       # 1.259921... full band width as a ratio
HALF_UP = 2.0 ** (1.0 / 6.0)          # 1.122462... centre -> upper edge
HALF_DOWN = 2.0 ** (-1.0 / 6.0)       # 0.890899... centre -> lower edge

PASS = 0
FAIL = 0
LINES: list[str] = []


def check(name: str, got, want, tol: float | None = None) -> None:
    global PASS, FAIL
    if tol is None:
        ok = got == want
    else:
        ok = abs(float(got) - float(want)) <= tol
    if ok:
        PASS += 1
        LINES.append(f"  PASS  {name}: {got}")
    else:
        FAIL += 1
        LINES.append(f"  FAIL  {name}: got {got!r}, want {want!r}" + (f" +/- {tol}" if tol else ""))


class UnitError(ValueError):
    """Raised when a rate is supplied in the wrong unit."""


class WindowError(ValueError):
    """Raised when a speed window is not a two-element ascending pair."""


class BandError(ValueError):
    """Raised when a frequency is not one of the thirteen regulated bands."""


# ---------------------------------------------------------------- A-weighting

def a_weighting_db(f: float, offset: float | None = None) -> float:
    """IEC 61672-1 A-weighting at frequency f, normalised so A(1000) == 0."""
    if f <= 0:
        raise ValueError("frequency must be positive")
    f2 = f * f
    num = (12194.0 ** 2) * (f2 ** 2)
    den = (f2 + 20.6 ** 2) * math.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) * (f2 + 12194.0 ** 2)
    raw = 20.0 * math.log10(num / den)
    if offset is None:
        offset = _A_OFFSET
    return raw + offset


def _compute_a_offset() -> float:
    f2 = 1000.0 ** 2
    num = (12194.0 ** 2) * (f2 ** 2)
    den = (f2 + 20.6 ** 2) * math.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) * (f2 + 12194.0 ** 2)
    return -20.0 * math.log10(num / den)


_A_OFFSET = _compute_a_offset()


# ------------------------------------------------------- band-retention maths

def exit_speed_interval_kmh(rate_pct_per_kmh: float) -> float:
    """Speed change over which a band-CENTRED tone stays inside its band.

    Closed form: (1+r)**dv = 2**(1/6)  =>  dv = ln(2**(1/6)) / ln(1+r).
    """
    if not 0.01 <= rate_pct_per_kmh < 100.0:
        raise UnitError(
            f"rate {rate_pct_per_kmh} is not a plausible percentage per km/h; "
            "pass 0.8 for 0.8 %/km/h, not 0.008 (which would silently return "
            f"{math.log(HALF_UP) / math.log1p(rate_pct_per_kmh / 100.0):.0f} km/h "
            "if it were allowed through)"
            if 0.0 < rate_pct_per_kmh < 0.01 else
            f"rate {rate_pct_per_kmh} is not a percentage per km/h; pass 0.8 for 0.8 %/km/h"
        )
    r = rate_pct_per_kmh / 100.0
    return math.log(HALF_UP) / math.log1p(r)


def exit_speed_interval_bisect(rate_pct_per_kmh: float) -> float:
    """Same quantity by bisection, as an independent check on the closed form."""
    r = rate_pct_per_kmh / 100.0
    lo, hi = 0.0, 1000.0
    for _ in range(300):
        mid = (lo + hi) / 2.0
        if (1.0 + r) ** mid < HALF_UP:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def critical_rate_pct_per_kmh(window_width_kmh: float) -> float:
    """The shift rate above which a tone necessarily leaves its band inside the window."""
    if window_width_kmh <= 0:
        raise WindowError("window width must be positive")
    return (HALF_UP ** (1.0 / window_width_kmh) - 1.0) * 100.0


def window_width(window: list) -> float:
    if not isinstance(window, (list, tuple)) or len(window) != 2 or window[1] <= window[0]:
        raise WindowError(f"{window!r} is not an ascending two-element speed window")
    return float(window[1] - window[0])


# ----------------------------------------------------------- four-band option

def nearest_band(bands: list[int], f: float) -> int:
    """The regulated band whose centre is geometrically closest to f."""
    return min(bands, key=lambda b: abs(math.log(f / b)))


def band_index(bands: list[int], f: int) -> int:
    if f not in bands:
        raise BandError(f"{f} Hz is not one of the {len(bands)} regulated bands")
    return bands.index(f)


def four_band_option_ok(bands: list[int], chosen: list[int]) -> tuple[bool, int, int]:
    idx = sorted(band_index(bands, f) for f in chosen)
    non_adjacent = all(b - a > 1 for a, b in zip(idx, idx[1:]))
    span = idx[-1] - idx[0] + 1
    return (len(idx) >= 4 and non_adjacent and span >= 9), len(idx), span


# ---------------------------------------------------------------------- main

def main() -> int:
    data = json.loads(SNAPSHOT.read_text())
    bands = data["bands_hz"]
    tables = data["tables_dba"]
    sec = data["r138_secondary"]
    impl = data["implementation_under_test"]

    LINES.append("=== 1. band geometry (IEC 61260 base-2) ===")
    check("13 regulated bands", len(bands), 13)
    ratios = [bands[i + 1] / bands[i] for i in range(len(bands) - 1)]
    worst = max(abs(r - BAND_RATIO) for r in ratios)
    widest = max(range(len(ratios)), key=lambda i: ratios[i])
    # The IEC PREFERRED centres are rounded, so the series is only APPROXIMATELY
    # geometric. This matters: a glide mapped onto preferred centres is not an
    # exact whole number of bands.
    check("preferred series departs from 2**(1/3) by at most 2.1%", round(worst, 4) <= 0.0201, True)
    check("the widest step is 1250->1600 Hz", (bands[widest], bands[widest + 1]), (1250, 1600))
    check("  ... and it is wider than a true third octave by, per cent",
          round((ratios[widest] / BAND_RATIO - 1) * 100, 3), 1.594, 1e-3)
    check("full band width ratio 2**(1/3)", round(BAND_RATIO, 6), 1.259921, 1e-6)
    check("centre->upper edge, per cent", round((HALF_UP - 1) * 100, 4), 12.2462, 1e-4)
    check("centre->lower edge, per cent", round((1 - HALF_DOWN) * 100, 4), 10.9101, 1e-4)

    LINES.append("")
    LINES.append("=== 2. A-weighting anchored at 1 kHz (IEC 61672-1) ===")
    check("A(1000 Hz) == 0 dB", round(a_weighting_db(1000.0), 6), 0.0, 1e-6)
    aw = {b: a_weighting_db(float(b)) for b in bands}
    check("A(315 Hz) ~ -6.6 dB", round(aw[315], 1), -6.6, 0.05)
    # The IEC 61672-1 TABLE of nominal values prints +0.5 dB at 5 kHz; the
    # closed form with the standard's own pole constants gives +0.55, i.e. the
    # published table is rounded. Both are reported rather than reconciled.
    check("A(5000 Hz) from the closed form, dB", round(aw[5000], 2), 0.55, 0.005)
    check("  ... vs the published nominal table value of +0.5 dB, difference",
          round(aw[5000] - 0.5, 2), 0.05, 0.005)
    spread = max(aw.values()) - min(aw.values())
    check("A-weighting spread across the 13 bands, dB", round(spread, 2), 7.90, 0.02)

    LINES.append("")
    LINES.append("=== 3. which band is really the hardest: dB(A) vs acoustic dB ===")
    for cond in ["stationary", "10 km/h", "20 km/h", "30 km/h", "reverse"]:
        dba = dict(zip(bands, tables[cond]))
        unw = {b: dba[b] - aw[b] for b in bands}
        hardest_dba = max(bands, key=lambda b: dba[b])
        hardest_unw = max(bands, key=lambda b: unw[b])
        LINES.append(
            f"  {cond:<11} hardest in dB(A) = {hardest_dba} Hz ({dba[hardest_dba]} dB(A));"
            f"  hardest acoustically = {hardest_unw} Hz ({unw[hardest_unw]:.1f} dB SPL)"
        )
        check(f"[{cond}] the two disagree", hardest_dba != hardest_unw, True)
    dba_s = dict(zip(bands, tables["stationary"]))
    unw_s = {b: dba_s[b] - aw[b] for b in bands}
    check("stationary: 1250 Hz looks hardest in dB(A)", max(bands, key=lambda b: dba_s[b]), 1250)
    check("stationary: 315 Hz is hardest acoustically", max(bands, key=lambda b: unw_s[b]), 315)
    check("the penalty 315 Hz hides, dB", round(unw_s[315] - unw_s[1250], 1), 4.2, 0.05)
    check("hardest acoustic band is 315 Hz at EVERY condition",
          {max(bands, key=lambda b: dict(zip(bands, tables[c]))[b] - aw[b]) for c in tables}, {315})

    LINES.append("")
    LINES.append("=== 4. the band-retention limit (para 6.2.3 against para 6.2.8) ===")
    rate = sec["shift_rate_pct_per_kmh"]
    dv_closed = exit_speed_interval_kmh(rate)
    dv_bisect = exit_speed_interval_bisect(rate)
    check("closed form agrees with bisection", round(abs(dv_closed - dv_bisect), 9) < 1e-6, True)
    check("speed change a band-centred tone survives, km/h", round(dv_closed, 4), 14.4983, 1e-4)
    win = sec["shift_speed_window_kmh"]
    width = window_width(win)
    check("R138 shift window width, km/h", width, 15.0)
    exit_at = win[0] + dv_closed
    check("road speed at which the tone leaves its band, km/h", round(exit_at, 4), 19.4983, 1e-4)
    check("it leaves INSIDE the mandated window", exit_at < win[1], True)
    check("margin before the window closes, km/h", round(win[1] - exit_at, 4), 0.5017, 1e-4)

    LINES.append("")
    LINES.append("=== 5. how much the conclusion depends on the secondary rate ===")
    for label, w in (("R138 5-20 km/h", 15.0), ("R138 0-20 km/h reading", 20.0), ("FMVSS 141 0-30 km/h", 30.0)):
        crit = critical_rate_pct_per_kmh(w)
        LINES.append(f"  {label:<24} exit occurs for any rate above {crit:.5f} %/km/h"
                     f"   (0.8 clears it by {0.8 - crit:+.5f} pp)")
    check("critical rate, 15 km/h window", round(critical_rate_pct_per_kmh(15.0), 5), 0.77314, 1e-5)
    check("critical rate, 20 km/h window", round(critical_rate_pct_per_kmh(20.0), 5), 0.57929, 1e-5)
    check("critical rate, 30 km/h window", round(critical_rate_pct_per_kmh(30.0), 5), 0.38582, 1e-5)
    check("the 15 km/h reading is the TIGHT one: 0.8 clears by under 0.03 pp",
          round(0.8 - critical_rate_pct_per_kmh(15.0), 4) < 0.03, True)
    check("conclusion survives BOTH readings of the window",
          all(0.8 > critical_rate_pct_per_kmh(w) for w in (15.0, 20.0)), True)

    LINES.append("")
    LINES.append("=== 6. what the glide costs the four-band option ===")
    chosen = impl["chosen_bands_hz"]
    ok, n, span = four_band_option_ok(bands, chosen)
    check("the implementation's chosen set satisfies the four-band option", ok, True)
    check("  ... with how many bands", n, 4)
    check("  ... spanning how many of 13", span, 10)
    factor = (1.0 + rate / 100.0) ** 30.0
    glided = [nearest_band(bands, f * factor) for f in chosen]
    LINES.append(f"  at the R138 rate over 30 km/h the set {chosen} lands on {glided}")
    ok2, n2, span2 = four_band_option_ok(bands, glided)
    check("the GLIDED set still satisfies the four-band option", ok2, True)
    check("  ... non-adjacency and span are invariant", (n2, span2), (4, 10))
    t30 = dict(zip(bands, tables["30 km/h"]))
    deltas = [t30[g] - t30[c] for c, g in zip(chosen, glided)]
    LINES.append(f"  level cost of landing there, per band: {deltas} dB")
    check("the glide redistributes +/-2 dB across the four bands", sorted(deltas), [-2, 0, 0, 2])
    check("and is level-NEUTRAL in aggregate", sum(deltas), 0)
    check("the implementation's own glide stays inside one band",
          impl["declared_glide_pct_total"] < (HALF_UP - 1) * 100, True)
    check("  ... using how much of the half-band, per cent",
          round(impl["declared_glide_pct_total"] / ((HALF_UP - 1) * 100) * 100, 1), 40.8, 0.05)

    LINES.append("")
    LINES.append("=== 7. the 3 dB step rule against the tables themselves ===")
    order = ["stationary", "10 km/h", "20 km/h", "30 km/h"]
    steps = []
    for a, b in zip(order, order[1:]):
        da, db_ = dict(zip(bands, tables[a])), dict(zip(bands, tables[b]))
        steps.append([db_[x] - da[x] for x in bands])
    check("every band gains at least the mandated 3 dB at every step",
          min(min(s) for s in steps) >= 3, True)
    check("the smallest per-band step the tables actually give, dB", min(min(s) for s in steps), 4)
    check("so the tables exceed the step rule by, dB", min(min(s) for s in steps) - 3, 1)

    LINES.append("")
    LINES.append("=== 8. NEGATIVE CONTROLS - each must fail with its own diagnosis ===")
    neg = 0
    for desc, fn, exc in (
        ("rate passed as a fraction, not a percentage", lambda: exit_speed_interval_kmh(0.008), UnitError),
        ("rate passed as 80 %/km/h-as-ratio", lambda: exit_speed_interval_kmh(100.0), UnitError),
        ("negative rate", lambda: exit_speed_interval_kmh(-0.8), UnitError),
        ("descending speed window", lambda: window_width([20, 5]), WindowError),
        ("one-element window", lambda: window_width([20]), WindowError),
        ("zero-width window", lambda: critical_rate_pct_per_kmh(0.0), WindowError),
        ("unregulated band 350 Hz", lambda: band_index(bands, 350), BandError),
        ("unregulated band 6300 Hz", lambda: band_index(bands, 6300), BandError),
        ("A-weighting at 0 Hz", lambda: a_weighting_db(0.0), ValueError),
    ):
        try:
            fn()
        except exc as e:
            neg += 1
            LINES.append(f"  PASS  {desc} -> {type(e).__name__}: {str(e)[:58]}")
        except Exception as e:  # noqa: BLE001
            LINES.append(f"  FAIL  {desc} -> wrong exception {type(e).__name__}")
        else:
            LINES.append(f"  FAIL  {desc} -> no exception raised")
    check("negative controls that failed correctly", neg, 9)

    # adjacency and span are separately necessary, so prove each one bites
    bad_adjacent = [400, 500, 1600, 3150]
    bad_span = [315, 500, 800, 1000]
    check("an ADJACENT four-band set is rejected", four_band_option_ok(bands, bad_adjacent)[0], False)
    check("a SHORT-SPAN four-band set is rejected", four_band_option_ok(bands, bad_span)[0], False)
    check("  ... and its span is under 9", four_band_option_ok(bands, bad_span)[2] < 9, True)

    print("\n".join(LINES))
    print()
    print(f"PASS={PASS}  FAIL={FAIL}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
