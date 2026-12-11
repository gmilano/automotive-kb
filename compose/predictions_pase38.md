---
industry: automotive
region: Global
updated: 2026-12-11
---

# Sealed predictions — pase 38 (`p1081`), the Euro 7 battery-durability / regulated-battery-health plane

> **Sealed BEFORE the first web search, the first `gh api` call, the first `curl` and the first licence
> read of this pass.** Derived from THIS plane and from the KB's own bounded-vocabulary probe — not
> inherited from any predecessor's prediction set. Scored honestly at the end of the pass, including
> "this prediction was badly written" where that is the truth.

**The plane.** Regulation (EU) 2024/1257 (Euro 7) carries a **battery durability** leg for M1/N1
with two checkpoints, and the quantity it regulates is **SOCE — State of Certified Energy** — not the
"state of health" the open-source world builds. The compliance artefact is a NUMBER produced by an
**on-board monitor**. The KB probe that selected this plane found `SOCE` = **0 occurrences** and
`on-board monitoring` = **0** in all 8 tracked files, while the unregulated-quantity census
(`battery state of health license:mit` -> 98 repos, top ten all 0-2 stars) is ALREADY PUBLISHED here.
So the claim under test is a DEFINITION GAP, not an absence of supply.

## P1 — the regulated quantity is absent from the open world, and the unregulated one is not
`"state of certified energy"` through `search/repositories` returns **total_count <= 3**, and the bare
acronym `SOCE` has a TRUE on-plane count of **0** once an invented same-shape control string is run
beside it (pase 37 `§180`: never publish a count from a query under six characters without one).
The `battery state of health` population stays in the **80-130** band, i.e. the asymmetry is between
two NAMES for a battery's health, not between presence and absence of battery software.

## P2 — the supply exists, is permissive, and is on the wrong side of the definition
At least **3** of {`pybamm-team/PyBaMM`, `microsoft/BatteryML`, `TRI-AMDD/beep`, `jepegit/cellpy`,
`foxBMS/foxbms-2`} are live (`git ls-remote --exit-code`) AND permissively licensed (MIT / BSD /
Apache-2.0), and **ZERO** of them contain `SOCE` or `state of certified energy`. Each zero is reported
only where a **positive control token for that same repository** returns non-zero (education `§184`,
pase 37 nomination (b)) — otherwise the repo is declared UNMEASURED, not empty.

## P3 — the two checkpoints are the same ray
Euro 7's battery-durability checkpoints (**5 years / 100 000 km** and **8 years / 160 000 km**) lie on
**exactly the same average-mileage ray of 20 000 km/year**, so the "whichever comes first" limb that
governs is decided by ONE crossover mileage for BOTH checkpoints simultaneously — below it time binds
at both, above it distance binds at both. There is no mileage band in which the two checkpoints
disagree about which limb governs.

## P4 — which checkpoint binds is decided by the fade exponent, and the breakpoint is computable
For a power-law fade `SOCE(t) = 100 - k * t^p` calibrated to meet the 5-year floor EXACTLY, the
8-year floor is the binding constraint **iff p > p\***, where `p* = ln(28/20) / ln(8/5)`, and
**p\* lies in the open interval (0.70, 0.73)**. Consequently at the textbook calendar-ageing exponent
**p = 0.5 the 5-year checkpoint binds** (the 8-year floor is cleared with margin), and at
**linear wear p = 1.0 the 8-year checkpoint binds** (the 5-year floor is cleared and the 8-year one
is failed). Verified by executing code, standard library only, from its committed path.

## P5 — the regional inversion: North America is not the lax region here
California's ACC II battery-durability floor at the **8-year** checkpoint for **MY2030+** is
**numerically STRICTER** than Euro 7's 8-year floor (expected 75% vs 72%), on a distance limb within
**1%** of the EU's (100 000 miles = 160 934 km vs 160 000 km). So on this plane the EU floor is the
weaker one at the long checkpoint. And **no LATAM jurisdiction has an enacted battery-durability
floor** — expected to be declared as a measured gap, not as silence.

---

# SCORED after the pass — honestly, including "this prediction was badly written"

**The sealed file above was written at `2026-12-11T02:36:31Z`**, `4 060 B`, sha256
`1d2257905cf63c0aa26708aa521211d1ed3a1356e641211824a90a46e01d2c6e`, **before the first web search, the
first `gh api` call, the first `curl` and the first licence read.** Nothing above this line was edited
after sealing.

**SCORE: THREE HOLD (one far above threshold, one exactly), ONE IS SPLIT, ONE FAILS AS WRITTEN.
It is NOT "four of five".**

### ✅ `P1` HOLDS on all three clauses, and the first one holds harder than predicted
Predicted `"state of certified energy"` ≤ 3; **measured 0**. Predicted the bare acronym's true on-plane
count is 0 once an invented control is run beside it; **measured 0**, and establishing it needed *more*
than the predicted instrument — nine domain conjunctions and 21 hits read by name (`§191`). Predicted
the SOH population stays in 80–130; **measured 112**.

### 🟡 `P2` IS SPLIT, AND THE FAILING HALF IS MY WORDING, NOT THE WORLD
The substance holds: all five named libraries are live, **four** of them are permissively licensed
(MIT ×2, Apache-2.0, BSD-style) — the predicted threshold was three — and **not one implements the
regulated quantity**. ❌ **But the clause as written says "ZERO of them contain `SOCE`", and
`foxBMS/foxbms-2` returns 4 `SOCE` hits.** They are all `SocEstimation` — state of **charge** — which I
established by byte-read, so the *quantity* is absent exactly as predicted. 📌 **The prediction
conflated a case-insensitive TOKEN with a QUANTITY, which is precisely the error the pass then went on
to document as `§189`. I wrote the prediction badly and I am not scoring it as a clean hold.** 🟢 The
prediction's own escape clause did work: it required a positive control per repository, and that
control reclassified `microsoft/BatteryML` and `NREL/BLAST-Lite` as **UNMEASURED**, dropping my
denominator from 6 to 4 (`§192`).

### ✅ `P3` HOLDS FAR ABOVE THRESHOLD
Predicted that Euro 7's two **car** checkpoints share one 20 000 km/y ray. **Measured: all eight
checkpoints of all four regimes — cars, vans, PHEV and the UN baseline — lie on the same ray**, so the
claim is true of four times as many checkpoints as it asserted (`§195`).

### ✅ `P4` HOLDS EXACTLY, AND MISSED SOMETHING BETTER
Predicted `p* = ln(28/20)/ln(8/5) ∈ (0.70, 0.73)`; **measured 0.7159**, closed form agreeing with
bisection to 1e-6. Predicted the 5-year checkpoint binds at `p = 0.5` and the 8-year at `p = 1.0`;
**both confirmed** (`§196`). ⚠️ **What I did NOT predict, and it is the more useful result: vans have
`p* = 0.5907`, only 0.09 above textbook calendar ageing, so at `p = 0.6` a van battery fails its 8-year
floor while the identical fade law in a car passes (`N322`). The numerically laxer class is the harder
one, and my prediction set had no inkling of it.**

### ❌ `P5` FAILS AS WRITTEN — the direction is right and every specific is wrong
Predicted California ACC II's **MY2030+** floor of **75 %** at 8 y/100 000 mi beats Euro 7's 72 %.
**Measured:** the 75 % figure is the **warranty** state-of-health step and it starts at **MY2031**, not
MY2030; the **MY2030+ durability** requirement is a different thing altogether — **80 % of certified
range at 10 years / 150 000 miles**. So I named the wrong year, the wrong instrument and the wrong
metric, and my "distance limb within 1 % of the EU's" is true of the warranty limb and false of the
durability limb (150 000 mi vs 160 000 km). 📌 **The direction of the inversion survives and is
stronger than I predicted — North America's binding numbers are well beyond the EU's — but the clause
I sealed is not the clause that is true, so it scores as a failure.** ⚠️ **And the decisive fact was
entirely outside my prediction: the ACC II waiver was disapproved under the Congressional Review Act in
2025 and the regime is in litigation, so the strictest numbers on the plane may be unenforceable
(`§197`). A prediction set that reasons only about thresholds cannot see that the threshold has no
force.** ✅ The LATAM clause holds: no enacted battery-durability duty, searched and recorded as a
measurement (`m_latam`, `G1081`-register).

### 🔵 Two in-pass hypotheses, both REFUTED, recorded because refutations are cheap and informative
Neither was sealed; both were mine and both were wrong.
1. **"This KB's published 'top ten all 0–2★' came from omitting `sort=stars`."** REFUTED — the
   best-match order gives 320/78/43/36/87/6/5/16/18/6. A second attempt ("it used the quoted phrase")
   also failed. **I published the correction without a cause rather than inventing one** (`§198`).
2. **"`SOCE`'s 6 hits in diyBMSv4 are a size-proportional base64 floor."** REFUTED — invented
   four-character strings return 0 at every repository size. The real mechanism is **replication of one
   fixed embedded blob by a generator** (`§190`), which is a better finding than the hypothesis.
