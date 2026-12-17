---
industry: automotive
region: Global
updated: 2026-12-17
---

# `p1087-channel-gate` — the channel is popularity-gated, and a zero needs a referent

**Pass:** automotive `pase 44` / `p1087`, 2026-12-17.
**Trends it encodes:** `N395` (the popularity gate) and `N396` (the referent guard).
**Repairs:** `p1086-instrument-gate`, which was **executed** this pass and broke in three places.
**Discharges:** `education` `p1085` debt 5 — *execute the committed instrument.*

## Why `p1086` needed repairing, measured by running it

`p1086` self-tested clean on **20 invariants** and then failed on real input:

| # | Defect | How it showed | Cost |
|---|---|---|---|
| 1 | **Duplicate emission** | A fixture naming both `UN R171` and `UNECE R171` expanded each to both forms and emitted **each query twice**. `p1086`'s own fixture hid it by listing only `UN`-prefixed forms | Doubles an API budget; double-counts "queries run" |
| 2 | **No brand class** | `mint()` called `openpilot` and `autoware` *regulator*-minted — the catch-all, not a prediction. Measured: `tesla` scored **8/10** head precision, best of ten tokens, and is neither regulator- nor engineer-minted | Spurious precision warnings ⇒ wasted calls |
| 3 | **No failure taxonomy** | `mint()` asks *who minted a token*; what decides a census is *how it fails*. `p1086` filed `autoload` as *regulator* and `production-grade` as *unknown* — **a token and its own noise in different buckets** | The census cannot be planned from its output |

## The law this file adds (`N395`)

`github.com/LUOaini1213/r171-dcas-highway-assist` is **MIT**, **2.06 MB**, encodes **55 clause-level
UN R171 requirements** and **775 OpenSCENARIO cases** — the only artefact on the plane that tests the
duty. It returns **`0`** for `repo:… R171`, **`0`** for `DCAS` and **`0`** for `esmini`. **GitHub has
not indexed it** (`0★`, created 2026-10-28). `search/code "UN R171"` returned **238** hits and missed
it; **WebSearch** found it.

> **On a new instrument the only duty-aware code is young and unstarred — exactly what the index
> omits. `p1086`'s law got the TOKEN right and held on the CHANNEL only because UN R160 is old.**

⇒ `plan()` now emits a **WebSearch** query beside **every** `search/code` query. On this plane that
is the difference between a populated plane and an empty one.

## The guard that matters most (`N396`)

This pass sealed, before searching: *"no repository encodes the DCAS category taxonomy
(A/B/C/D/E)"* — **and UN R171 has no such taxonomy.** Its "categories" are **vehicle** categories
**M, N** (plus **X, Y** in the 02 series); it defines a **"(DCAS) Feature"** with no lettered
classes.

> **A zero predicted against a referent that does not exist is ALWAYS confirmed.** It cannot be
> lost, and it publishes as a finding.

`require_referent(claim)` **refuses to plan the count** unless `attested_in` and `quote` are
supplied from the instrument's own text. 🔴 **This is retroactive: every "zero repositories
implement X" in this KB is only as strong as the attestation of `X`.**

## Running it

```
python3 -I channel_gate.py --self-test          # 19 invariants
python3 -I channel_gate.py --plane fixtures/un-r171.json
```

**Regression against `p1086`:** 20 tokens through `mint()` — **17 verdicts identical, 3 changed**
(`tesla`, `openpilot`, `autoware` → `brand`), which is exactly the intended correction.
⚠️ **Polarity is CONSERVATIVE:** the change *removes* a spurious precision warning, so it costs API
calls, never data quality. `p1086`'s own fixture (`UN R160`, `49 CFR Part 563`) still plans without
duplicates.

## What it does NOT do

No network I/O. It decides **which channel and which token**, and refuses unfalsifiable zeros. The
measurement is still yours to run — the point of a gate is to stop you measuring the wrong thing.
