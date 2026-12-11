---
industry: automotive
region: Global
updated: 2026-12-11
---

# Sealed predictions — pase 39 (`p1082`), the mandated minimum-sound / AVAS plane

> **Sealed BEFORE the first web search, the first `gh api` call, the first `curl` and the first licence
> read of this pass.** Derived from THIS plane and from this KB's own bounded-vocabulary probe, not
> inherited from any predecessor's prediction set. Scored honestly at the end of the pass, including
> "this prediction was badly written" where that is the truth.

**The plane.** An **Acoustic Vehicle Alerting System (AVAS)** is the sound an electric or hybrid
vehicle is *required by law* to emit at low speed so that pedestrians can hear it. The regulated
quantity is not "a sound": it is a **sound-pressure level in specified one-third-octave bands at
specified vehicle speeds**, and the compliance artefact is a measurement made by a method defined in a
**separately purchased standard**. The duty is mature — unlike every plane this KB has mapped in the
last five passes, the deadlines are in the *past* — which makes the supply question sharper, not
softer: if open source has not implemented it in five years, the barrier is structural.

**Virginity, measured in code before any search ran.** Across the 8 tracked KB files:
`one-third octave` **0**, `octave band` **0**, `sound pressure` **0**, `acoustics` **0**, `R51` **0**,
`540/2014` **0**, `FMVSS 141` **0**, `minimum sound` **0**, `quiet vehicle` **0**,
`acoustic vehicle alerting` **0**, `R138` **0**, `pedestrian warning` **0**, with two invented controls
(`zzqxacoustic`, `frotzwibble-ctl`) at **0**. ⚠️ **`AVAS` case-insensitive returns 11 and its
word-boundary count is 0** — the plane is virgin and the 11 are a substring artefact, which this pass
will name.

## P1 — the regulated quantity is absent from the open world, the substrate is not
Through `gh api -X GET search/repositories`: `"acoustic vehicle alerting"` returns
**total_count ≤ 3**, and the bare acronym `AVAS` has a **true on-plane count ≤ 2** once an invented
same-shape four-character control is run beside it (pase 37 `§180`: never publish a count from a query
under six characters without one; pase 38 `§189`: never equate a token with a quantity). Meanwhile the
generic acoustics substrate — the one-third-octave machinery the duty actually needs — returns
**≥ 20** repositories. The asymmetry is between two *uses* of the same DSP, not between presence and
absence of audio software. **EMIT : CONFORM, fifth consecutive plane.**

## P2 — the substrate is permissive, live, and silent about the duty
At least **4** of {`python-acoustics/python-acoustics`, `pyfar/pyfar`, `librosa/librosa`,
`LCAV/pyroomacoustics`, `bastibe/python-soundfile`, `spatialaudio/python-sounddevice`} are live
(`git ls-remote --exit-code`) **and** permissively licensed (MIT / BSD / ISC / Apache-2.0), and
**not one** of them contains the regulated vocabulary (`FMVSS 141`, `R138`, word-bounded `AVAS`). Each
zero is published **only** where a positive control token for that same repository returns non-zero;
otherwise the repository is declared **UNMEASURED**, not empty (education `§184`, automotive `§192`).

## P3 — the gate is a PAID STANDARD on the measurement method, and the free spec belongs to the
## jurisdiction this KB keeps calling the laxer one
The numeric band minima of **FMVSS 141** (49 CFR 571.141) are readable at **zero cost** from a US
government source, while **UN R138**'s text and the measurement standard **ISO 16254** are **not**
freely readable from this environment — ISO 16254 priced **above 100 CHF**. ⇒ **This is predicted to
be the first plane in 39 passes where the jurisdiction with the freely-auditable numbers is North
America and the priced one is EMEA**, inverting the sales line twelve passes of this KB have run on.
(Gate type: the **paid-standard** gate, already recorded at pase 36 as 1 385 SEK for the eCall
encoding — so this is predicted to be a *recurrence*, not a new gate type. Sixteen types stands.)

## P4 — the binding band is decided by A-weighting, not by the published minima
The regulated minima are specified **per one-third-octave band, unweighted**, while every pedestrian
audibility argument and every consumer-grade meter is **A-weighted** (IEC 61672-1). Prediction: when
the IEC 61672-1 A-weighting is applied to the published band set, **the band with the smallest
A-weighted margin is NOT the band carrying the lowest raw requirement**, and **the identity of the
binding band changes between the two regulated speeds**. ⇒ a synthesiser tuned to the raw table is
tuned against the wrong constraint. Verified by **executing code**, standard library only, from its
committed path, with the A-weighting cross-checked against the IEC 61672-1 closed form at the
1 kHz anchor (**A(1000) = 0.0 dB to within 0.01 dB**).

## P5 — the regional inversion: the largest EV fleet carries the weakest instrument
**China** has a minimum-sound instrument whose form is **voluntary / recommended** (`GB/T`, not `GB`)
even though it hosts the world's largest electric fleet, while the EU and the US duties are
**mandatory and already in force**. And **no LATAM jurisdiction has an enacted minimum-sound duty** —
to be declared as a *measured* gap with the searches named, not as silence.

---

# SCORED after the pass — honestly, including "this prediction was badly written"

**The sealed file above was written at `2026-12-11T14:37:02Z`**, `5 347 B`, sha256
`e39b478f10971c3dcc5a93356dbdff61549d8e8c67af5aaa1da9f79892b106af`, **before the first web search,
the first `gh api` call, the first `curl` and the first licence read.** Nothing above the rule was
edited after sealing.

**SCORE: ONE HOLDS, TWO ARE SPLIT, TWO FAIL AS WRITTEN. It is NOT "three of five".** The pass's
best result — `§211`, the band-retention limit — **was not predicted at all**: the sealed set
reasoned about *census counts* and *weighting*, and the finding that mattered came from reading two
clauses of one regulation against each other.

### ❌ `P1` FAILS ON TWO OF THREE CLAUSES — the direction is right and both numbers are wrong
Predicted `"acoustic vehicle alerting"` **≤ 3**; **measured 5**. Predicted the bare acronym's true
on-plane count **≤ 2** once an invented same-shape control was run beside it; the control floor came
out at **`zqvx` 7 · `xqva` 13 · `avqz` 9** and, reading the 21 `AVAS vehicle` hits by name, **the
true on-plane count is 7** — wrong by a factor of 3.5. ✅ **The third clause holds far above
threshold:** predicted the substrate ≥ 20, **measured `A-weighting` 173 and `psychoacoustic` 309**.
📌 **I predicted a desert and found a small village. The EMIT : CONFORM asymmetry is real — 5 name
the duty against 173 that implement its DSP — but I wrote the numerator as "≈0" and it is not, and
that is exactly the error this KB caught pase 37 making in the other direction.**

### ✅ `P2` HOLDS, AND ITS ESCAPE CLAUSE IS THE PART THAT EARNED ITS KEEP
Predicted **≥ 4** of six named libraries live and permissive; **measured 6 of 6** — `librosa` ISC,
`pyfar`/`pyroomacoustics`/`python-sounddevice` MIT, `python-acoustics`/`python-soundfile`
BSD-3-Clause, 14 877★ between them, all `rc=0` against two invented controls at `rc=128`. Predicted
not one contains the regulated vocabulary; **five measured at 0 for `FMVSS`, `AVAS` and `R138`**
🟢 **and the per-repository positive control the prediction insisted on reclassified
`python-acoustics/python-acoustics` as UNMEASURED (its control returned 0 — not indexable), so the
claim is established for 5 of 6 and NOT for 6 of 6.** 📌 **The denominator is stated rather than
rounded up, which is the whole point of writing the escape clause into the prediction.**

### ❌ `P3` FAILS AS WRITTEN — and it fails for a reason entirely outside its own frame
Predicted the FMVSS 141 minima **readable at zero cost from a US government source** while UN R138
and ISO 16254 are not, making this *"the first plane in 39 passes where the freely-auditable numbers
are North America's"*. **Measured: `www.ecfr.gov`, `www.law.cornell.edu` and `www.nhtsa.gov` all
return `ENOTFOUND` from this environment.** The US numbers reached this KB only through **a third
party's committed constants** (`§216`). And the one quantitative limb — *ISO 16254 priced above
100 CHF* — is **UNMEASURED** (`G1082-10`): `iso.org` served general purchasing pages only.
📌 **The prediction reasoned about PRICE and the binding constraint was REACHABILITY. "Free" and
"reachable" are different properties, and a prediction set that only models cost cannot see that
the free document is the one it cannot open.** 🔵 **Structurally the same failure as pase 38's `P5`,
which reasoned about thresholds and could not see that the threshold had been stripped of force.
Two consecutive passes, same shape: the sealed clause models the wrong dimension.**

### 🟡 `P4` IS SPLIT — the premise is inverted, the operation is inverted, and the first conclusion survives
❌ **Predicted the minima are specified "per one-third-octave band, unweighted" and that A-weighting
would have to be applied. They are A-weighted already**, so the correct operation is to **remove**
the weighting, not apply it. The prediction's physical premise is simply wrong.
✅ **Its first conclusion holds anyway, via the opposite arithmetic:** the band with the smallest
margin is **not** the band carrying the lowest raw requirement — **315 Hz is the hardest band
acoustically (45.6 dB SPL at stationary) while the published table makes 1250 Hz look hardest at
42 dB(A), a hidden 4.2 dB.**
❌ **Its second conclusion fails: the identity of the binding band does NOT change between the
regulated speeds** — 315 Hz is hardest acoustically at **all five** conditions. (What *does* change
is the *apparent* hardest band, 1250 Hz except 1000 Hz at 20 km/h — a weighting artefact a designer
would read as signal, which is a better observation than the one I sealed.)
✅ **The stated cross-check holds:** A-weighting anchored so `A(1000) = 0` **to within 1e-6**, with
`A(5000) = +0.55 dB` from the closed form against **+0.5 dB** in the published IEC 61672-1 nominal
table — **a 0.05 dB rounding difference in the published table, reported rather than reconciled
away.**

### 🟡 `P5` IS SPLIT, AND ITS HEADLINE CLAUSE IS UNRESOLVED RATHER THAN WRONG
❓ **Predicted China's instrument is voluntary in form (`GB/T`, not `GB`). NOT ESTABLISHED.**
Secondary sources describe **GB/T 37153** as the AVAS standard, "basically mirroring UN R138" with
all minima **2 dB higher**, and say it *"will become mandatory"*; `GB 42694` returned nothing on two
query shapes. 📌 **The `GB/T` prefix is itself evidence of recommended status, which is why I leaned
that way — but inferring a legal form from a filename prefix is the same move as inferring a licence
from a byte count, and this KB spent pase 38 proving that move invalid. Declared `G1082-5`, not
scored as a hold.**
✅ **The LATAM clause holds, and the measurement is better than the prediction.** No enacted
minimum-sound duty was found — searched in Portuguese and Spanish; the nearest live instrument,
CONTRAN Res. **1 021/2026**, is heavy-vehicle retrofit. 🥇 **But the prediction expected "a measured
gap" and the measurement produced a finding: Brazilian-market EVs carry AVAS anyway, because they
are EU/US/China homologations. The capability arrived without the duty — the inverse of this KB's
LATAM result on every other plane (`§217`).**
✅ The EU/US limb holds: both duties mandatory and in force for years.

### 🔵 Three in-pass hypotheses, all REFUTED, recorded because refutations are cheap and informative
None was sealed; all three were mine and all three were wrong.
1. **"A mandated pitch glide will break the four-band option."** **REFUTED** — the band grid is
   geometric, so a uniform glide moves every tone the same number of bands and non-adjacency and
   span are **invariant**: `400/800/1600/3150` → `500/1000/2000/4000`, still 4 non-adjacent across
   10 of 13. 🥇 **The refutation produced the better result: the *structure* is glide-proof and the
   *level* is not — `+2, 0, 0, −2 dB`, net zero (`§212`).**
2. **"The 11 case-insensitive `avas` hits in this KB will be a mix of real mentions and noise."**
   **REFUTED** — **all eleven are the substring inside `javascript`**, and the word-boundary count
   is **0** (`§203`).
3. **"`one-third octave` is the right census term."** **REFUTED** — it returns **1** where
   `third octave` returns **18**. A hyphen cost 94 % of the census (`§206`), and had I run only the
   first I would have published a substrate desert that does not exist.
