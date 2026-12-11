---
industry: automotive
region: Global
updated: 2026-12-11
---

# `p1082` — the AVAS band-retention gate

Checks **UN R138 para 6.2.3** (the alert's pitch must shift with road speed) against
**UN R138 para 6.2.8 / FMVSS No. 141** (the alert must clear a minimum level in named
one-third-octave bands). The two clauses have never been checked against each other, and they
touch in the last half-km/h of R138's own speed window.

```bash
cd compose/code/p1082-avas-band-retention
python3 -I avas_band_retention.py      # PASS=48 FAIL=0
```

Standard library only. No network. Every regulatory constant lives in
`snapshot_tables.json`, never in the code, so a mutation test has one place to bite.

## What it establishes

| # | Result |
|---|---|
| 1 | A one-third-octave band runs from `2**(-1/6)` to `2**(1/6)` of its centre: **+12.2462 % up, −10.9101 % down**. |
| 2 | The IEC **preferred** centres are rounded, so the thirteen regulated bands are only *approximately* geometric — the **1250→1600 Hz** step is **1.594 %** wider than a true third octave. |
| 3 | At R138's **0.8 %/km/h**, a band-centred tone survives only **14.4983 km/h** of speed change — leaving its band at **19.4983 km/h**, **0.5017 km/h** before the 20 km/h window closes. |
| 4 | That conclusion needs a rate above **0.77314 %/km/h** (5–20 km/h reading) or **0.57929 %/km/h** (0–20 km/h reading). **0.8 clears the tight one by 0.0269 pp — a 3.5 % margin.** |
| 5 | The four-band option is **invariant** under a uniform glide (the band grid is geometric), but the **level** is not: gliding `400/800/1600/3150` by 30 km/h lands on `500/1000/2000/4000`, costing **+2, 0, 0, −2 dB** — redistributed, net zero. |
| 6 | Because the minima are **A-weighted** and A-weighting spans **7.91 dB** across the range, **315 Hz is the hardest band acoustically at every one of the five conditions**, while the published table makes 1250 Hz (or 1000 Hz at 20 km/h) look hardest. At stationary, 315 Hz hides **4.2 dB**. |
| 7 | The tables themselves exceed the 3 dB step rule: the smallest per-band step they actually give is **4 dB**. |

## Honesty notes

- The FMVSS 141 tables are a **third party's transcription** (`elecnix/ev-sound-synth`,
  `evsound/fmvss141.py`, 2 940 B, `sha256₁₂ 0a48ab66e8f1`), because `www.ecfr.gov`,
  `www.law.cornell.edu` and `www.nhtsa.gov` all fail DNS from this environment. It is
  corroborated at the **315 Hz column across all five conditions** against a grid quoted from
  NHTSA DOT HS 812 347, and at three structural features of the stationary row. **That is 5 of
  65 cells plus 3 features — not a primary reading.**
- The **0.8 %/km/h** rate and the **5–20 km/h** window are **secondary-sourced**; `unece.org`
  is DNS-dead here. Result 3 is therefore stated with the critical rate beside it, so a reader
  can see exactly how much it depends on the figure.
- `A(5000 Hz)` from the closed form is **+0.55 dB**; the published IEC 61672-1 nominal table
  prints **+0.5 dB**. The **0.05 dB** difference is rounding in the published table, and both
  numbers are reported rather than reconciled away.

## Mutation tests — because a test that never fails is not a test

| Mutation | Result |
|---|---|
| snapshot rate `0.8 → 0.77` (just under the 15 km/h critical rate) | **FAIL=4** |
| window `[5, 20] → [0, 20]` | **FAIL=3** |
| 315 Hz stationary `39 → 44 dB(A)` | **FAIL=6** |
| chosen set made adjacent, `400/500/1600/3150` | **FAIL=2** |
| *(attempted)* rate edited in the `.py` | **no-op, PASS=48** — the constant lives only in the snapshot, which is the intended design |

Restored byte-identically afterwards: `avas_band_retention.py` **14 815 B**
`sha256₁₂ 804a93bf2886`, `snapshot_tables.json` **2 293 B** `sha256₁₂ 82425d1b5223`, **48/0**.

Nine negative controls each fail with their own diagnosis: `UnitError` ×3 (including the
fraction-for-percentage slip that would otherwise have returned **1 445 km/h** confidently),
`WindowError` ×3, `BandError` ×2, `ValueError` ×1.
