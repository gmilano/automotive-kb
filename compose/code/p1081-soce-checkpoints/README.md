# `p1081-soce-checkpoints` — which battery-durability checkpoint actually binds?

**Pass:** automotive `pase 38` (`p1081`), 2026-12-11. **Plane:** mandated battery-durability
monitoring (UN GTR No. 22 `SOCE`/`SOCR`, implemented in the EU by Regulation (EU) 2024/1257, Euro 7).

## What it does

Two questions that a cell-selection meeting asks and that no threshold table answers:

1. **Which limb of "whichever comes first" governs?** Each checkpoint is a `(years, km)` pair. Dividing
   gives an average annual mileage; if the checkpoints share that quotient they lie on **one ray**.
2. **Which checkpoint binds?** For a power-law fade `SOCE(t) = 100 − k·t^p` calibrated to meet the
   first checkpoint **exactly**, the later checkpoint binds iff `fade₁·(t₂/t₁)^p > fade₂`, which is
   monotone in `p`, so there is exactly one breakpoint `p* = ln(fade₂/fade₁)/ln(t₂/t₁)`.

## Results (reproduced from this directory)

- **All eight checkpoints of all four regimes lie on one ray: `20 000 km/year`.** Below that annual
  mileage the time limb governs at both checkpoints; above it, the distance limb does. There is no
  mileage band in which the two checkpoints disagree.
- **`p*` = `0.8627` (UN GTR 22 baseline), `0.7159` (Euro 7 M1), `0.5907` (Euro 7 N1), `0.7159`
  (reported PHEV figures).** Closed form and bisection agree to `1e-6` (asserted in code).
- **The EU's extra 2 pp at eight years moves `p*` down by `0.1468`**, so for any chemistry with a fade
  exponent in `(0.7159, 0.8627)` the binding checkpoint **changes identity** between the UN baseline
  and Euro 7.
- **Vans are the tightest class, not the loosest.** At `p = 0.6` an N1 battery meeting its 5-year floor
  exactly reaches **66.9 % against a 67 % requirement and fails**, while the same fade law in an M1 car
  reaches 73.5 % against 72 % and passes. Allowed fade decelerates 5.00 → 2.67 pp/y for vans (a 47 %
  drop) against 4.00 → 2.67 pp/y for cars (33 %).
- At textbook calendar ageing (`p = 0.5`) the **5-year** checkpoint binds under all four regimes; at
  linear wear (`p = 1.0`) the **8-year** one does. The regime sets the width of the band between.

## Run it

```
python3 -I soce_checkpoints.py
```

No network access, no credentials, **standard library only**. Thresholds come from
`snapshot_thresholds.json`, pinned so the published numbers survive upstream drift and editorial
change.

## Honesty notes

- ⚠️ **No primary normative text was read** (`G1081-1`): `eur-lex.europa.eu` is unreachable from the
  session on both available channels. **Every threshold in the snapshot is secondary**, and the
  snapshot says so in its own `_provenance` field.
- ⚠️ **The 72 %-vs-70 % conflict at eight years is carried as two regimes, not averaged** (`G1081-3`).
  If the EU figure is really 70 %, `p*` for EU cars becomes 0.8627 and the "extra 2 pp relocates the
  constraint" finding disappears. **The finding is only as good as that one number.**
- ⚠️ **The PHEV row is single-sourced** (`G1081-2`) and is present so the arithmetic has a fourth
  regime; do not quote its `p*` to a client.
- 🔵 **The power law is a modelling choice, not a regulatory one.** No regulation mentions a fade
  exponent; `p` is the parameter that makes the two checkpoints commensurable. Real cells deviate from
  a single power law (knees, calendar/cycle split), so `p*` is a decision boundary for a one-parameter
  screen — useful for choosing which checkpoint to optimise against, not a conformance prediction.
- 🔵 **Display rounding:** at `p = 0.7159` the M1 row prints `72.0% vs 72.0% FAIL` because the true
  value is `71.996 %`. The comparison is on the unrounded value; the printed one is rounded to one
  decimal.
