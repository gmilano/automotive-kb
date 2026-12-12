---
industry: automotive
region: Global
updated: 2026-12-12
---

# Sealed predictions — pase 40 (`p1083`), the mandated brake-particle (brake PM) plane

> **Sealed BEFORE the first web search, the first `gh api` call, the first `curl` and the first licence
> read of this pass.** Derived from THIS plane and from this KB's own measured instrument behaviour, not
> inherited from any predecessor's set. Scored honestly at the end of the pass, including "this
> prediction was badly written" where that is the truth.

**Why `p1083` and not `p1082`.** `pase 39` of this KB published itself as `p1082`; the fleet's other
KB (`education`) published `p1081` one day *later*. The fleet counter is therefore not monotone across
repositories (a defect `pase 36` already recorded for the noise series). This pass takes
`p1083` — strictly greater than every `pNNNN` observed anywhere in the fleet — rather than reusing a
number that already names a different pass's artefacts.

**The plane.** Euro 7 (Regulation (EU) 2024/1257) is the first vehicle emissions law anywhere to set a
**numerical limit on particulate matter from BRAKES**, expressed in **mg PM₁₀ per km** over a
prescribed braking cycle, alongside its tyre-abrasion limits. The regulated quantity is therefore
*not* an exhaust concentration and *not* a vehicle behaviour: it is **the mass of dust a friction pair
sheds, per kilometre, measured on a dynamometer by a method defined in UNECE GTR No. 24**. This makes
it the first plane in this KB where the duty-bearer cannot instrument the quantity in the vehicle at
all — there is no bus signal for "grams of brake dust" — so the compliance artefact can only be a
**test-house report**. Note the asymmetry with `pase 31` (tyres): that plane's abrasion limb was
declared ABSENT; this one has a *date and a number*.

## The predictions

**`P1083-1` — Open supply of the regulated quantity is ZERO.**
No repository implements brake PM₁₀ mg/km per the GTR 24 / WLTP-Brake cycle. *This prediction can fail
against something already published:* `pase 39` broke this KB's five-pass "open supply = 0" streak with
a conforming MIT AVAS implementation. If brake PM has one too, "the streak" was never a law and
`pase 39` was the beginning of a trend rather than an exception.

**`P1083-2` — The gate is PRICE, and the priced object is the measurement method.**
The limit is free to read; the cycle, the sampling train and the PM₁₀ cut are in a purchased standard.
*Can fail against published material:* `pase 38` found a plane with **no gate of any kind**, where
supply was zero because of a DEFINITION. If brake PM is also gateless, the gate taxonomy
(16 types as of `pase 37`) is over-fitted to the EU's drafting habits.

**`P1083-3` — The `search/code` `OR` defect reproduces, 3 of 3, on automotive repositories.**
Appending ` OR <invented token>` to a query that returns >0 drives it to exactly 0.
*Can fail against published material:* `education`'s `P1081-3` measured 3/3 on education repos. A
non-reproduction here would localise the defect to a corpus rather than to the instrument.

**`P1083-4` — The MIT byte band 1,048–1,184 holds for a fourteenth consecutive industry.**
Every authentic unmodified MIT `LICENSE` read this pass falls inside it. Fails if one lands outside
without a semantic edit.

**`P1083-5` — The plane's short token collides, and the collision is majority non-automotive.**
At least one of the plane's own abbreviations returns a corpus in which **fewer than 1 in 3** of the
top hits is on-plane. (`pase 38` and `pase 39` each found 3 and 6 collision mechanisms for one
four-character acronym; this predicts the shape repeats, not the count.)

**`P1083-6` — No LATAM national instrument sets a brake-particle limit.**
Brazil's PROCONVE and Mexico's NOMs regulate exhaust; neither sets a brake PM number. The LATAM leg
is therefore an inherited-by-export duty, not a local one.

**`P1083-7` — `gh api repos/{owner}/{repo}` still 403s for unattached repositories** (19th
consecutive confirmation), and `search/repositories -f q='repo:owner/name'` substitutes for it.

**`P1083-8` — Zero primary-source hosts reachable.** Sixteenth consecutive pass in which no
`unece.org` / `eur-lex.europa.eu` / `federalregister.gov` fetch succeeds from this harness, so every
legal date in this pass remains secondary-sourced.

## Scoring

Scored in `intel/trends.md` under `pase 40`. A prediction that fails productively is worth more than
one that is hedged into unfalsifiability; at least two above are written so that **already-published
material of this fleet would refute them**.
