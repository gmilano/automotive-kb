---
industry: automotive
region: Global
updated: 2026-12-17
---

# `p1088-grant-gate` — a badge is not a grant, and a duty is named in symbols

**Pass:** automotive `pase 45` / `p1088`, 2026-12-17.
**Trends it encodes:** `N404` (morphology), `N405`/`N406` (the grant), `N403` (attest every
prediction), `N412` (rarity, not mintage).
**Repairs:** `p1087-channel-gate`, which was **executed** this pass and broke in one place that
matters.
**Discharges:** `education` `p1085` debt 5 — *execute the committed instrument* — for the second
consecutive pass.

## Why `p1087` needed repairing, measured by running it

`p1087` self-tested clean on **19 invariants** and reproduced its own `UN R171` plan exactly. Then it
was pointed at this pass's plane:

| # | Defect | How it showed | Cost |
|---|---|---|---|
| 1 | 🔴🔴 **The negative control is indistinguishable from the subject** | `mint()` returned `regulator` for **`zorplak`** — a string invented for this pass and checked for meaning in English, Spanish and Portuguese — and `regulator` for **`dssad`**, a real UNECE acronym. Measured over six tokens: **`regulator` 6/6** | **A gate whose control sorts with its subject cannot validate its own census.** `p1087`'s README diagnosed the catch-all and fixed it by *adding* a `brand` class; the catch-all survived the fix |
| 2 | 🔴 **The `brand` class is refuted** | `p1087` added it because `tesla` scored **8/10**, best of ten. This pass: **`drivepilot`, equally brand-minted, scored 0/10** — Google **Drive** tools, a driving school, an inDrive assistant | Mintage predicts nothing. The real predictor is **string rarity**: `tesla` is rare, `drive` is overloaded |
| 3 | **No symbol forms** | `plan()` emitted only quoted phrases and function names. `repo:esmini/esmini "minimum risk"` → **0**, in a 958★ repository that contains `ControllerALKS_R157SM.cpp` | The plane reads as empty when it is not |

## The laws this file adds

**`N404` — morphology.** A regulator writes prose; a programmer writes symbols. `symbol_forms()`
turns `UN R157` into `R157`, `R157SM`, `ALKS_R157`, `ECE_R157`, `UNR157`, and `plan()` now emits
**three** forms per repository: the phrase, the AND-of-words, and the symbol fragment.
🔴 **Provenance declared: the AND-of-words form was not designed. A shell quoting bug dropped the
inner quotes in this pass's first census loop, and the bug found the controller that the correct
query could not.**

**`N405`/`N406` — the grant.** `classify_grant()` will not call a repository licensed on the strength
of a badge, an API field or the word *licence* appearing in a README. It requires all **8** paths
probed; a partial probe returns `unverified`, **never** `absent`. `ec-jrc/JRC-FSM` — the European
Commission JRC's own *"Regulation 157 Safety Models"* — returns `absent` on 8/8 HTTP 404, and its
README's discussion of **pandas** and **numpy** licences does not upgrade that verdict.

**`N403` — attest every prediction.** `attest_every()` scans a whole envelope for absence claims
lacking attestation. It is here because **this pass wrote `require_referent()` into `P1088-5` and
left `P1088-1`, three bullets above it, unattested — and `P1088-1` came back VOID.**

## Running it

```
python3 -I grant_gate.py --self-test                 # 29 invariants
python3 -I grant_gate.py --plane fixtures/un-r157.json
```

**Self-test caught a live bug in this file on its first run:** `rarity_risk()` implemented only the
*substring-host* relation (`odd` ⊂ `oddball`) and scored `drivepilot` **low**, the exact wrong
answer. The **constituent** relation (`drivepilot` ⊃ `drive`) was added and both now carry regression
tests. **An instrument that passes on its first run has usually not been pointed at anything.**

**Regression against `p1087`:** 6 tokens, **0 identical, 6 changed** — `p1087` answered `regulator`
for every one. Control separation: `p1087` scores `zorplak == dssad`; `p1088` separates them.
⚠️ **Polarity is CONSERVATIVE on the grant layer** (an unprobed path yields `unverified`, so the
gate under-claims a grant and costs *opportunity*, never risk) and **PERMISSIVE on the token layer**
(an attested, rare token is marked usable) — see the limitation below, which is the reason that
asymmetry is declared rather than smoothed over.

## 🔴 What it does NOT do — the limitation that this pass's own data exposes

**It cannot predict the keyboard-mash class (`N411`).** Run on this plane, `dssad` is scored
`attested / rarity=low / usable_as_count = True`. **It measured 0/10.** Every head row was mash
(`wccc33/dssad`, `123456789090990909/dssad`, one described `asdasd`) because `dssad` sits on the
QWERTY home row beside `asdasd`. `rarity_risk()` compares against a supplied corpus of **words**, and
**mash is not a word in any corpus**, so no list can contain it.

⇒ **The gate narrows which counts are worth reading. It cannot replace reading the head.** That is
not a gap to be closed next pass — it is the standing reason `education` `p1085`'s debt 6 exists, and
this pass is the strongest evidence for it the fleet has produced.

No network I/O. It classifies and plans; the measurement is still yours to run.
