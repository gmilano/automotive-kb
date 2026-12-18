---
industry: automotive
region: Global
updated: 2026-12-18
---

# Sealed predictions — `pase 46` / `p1089`

**Sealed 2026-12-18, BEFORE the first `WebSearch`, the first `gh api search/*` call and the first
`git ls-remote` of this pass.** Discharges the standing debt (12) carried from `education` `p1086`.
Before sealing, only two things were read: **the locally versioned corpus** of this KB and
`globant-kb/rotation.json`.

Counters at seal time, **read from measurement, not from memory**: laws `§221`→, trends `N405`→,
recipes `P641`→, gaps `G1089-n`, layer `AS`, noise series **`#346`** (from the *shared* field
`rotation.json → noise_series_next`, cross-checked against this KB's local maximum `#325`;
`max(346, 326) = 346`, so the shared field wins this time — see `P1089-8`), pass ordinal
**thirty-sixth**.

## The plane

**UN R100 Rev.3 (electric power train safety / REESS) together with UN GTR No. 20 (Electric Vehicle
Safety), and their national bite: China's GB 38031-2025.** The regulated artefact is the
**Rechargeable Electrical Energy Storage System**, and the specific duties in view are the
**thermal-propagation warning to occupants** and **isolation-resistance monitoring**.

**Chosen on measured grounds, counted in the local corpus before anything else was done:**

| Token | Occurrences in the whole KB (8 files) |
|---|---|
| `R100` | **0** |
| `REESS` | **0** |
| `GTR 20` / `EVS GTR` | **0** / **0** |
| `thermal propagation` | **0** |
| `isolation resistance` | **0** |
| `R136` | **0** |
| `cell balancing` | **0** |
| — *but* `BMS` | 148 |
| — *but* `PyBaMM` | 41 |
| — *but* `SOH` / `state of health` | 39 / 24 |
| — *but* `beep` | 15 |
| — *but* `BatteryML` | 8 |

📌 **That table is the reason for the choice and it is the sharpest substrate/duty split this KB has
ever had at seal time.** The *substrate* is already published here — a battery-science corpus with
148 mentions of `BMS` and 41 of `PyBaMM` — and the *duty that governs it* has **never once been
named**. Every previous plane (`pase 41` ELKS, `42` MOIS/BSIS, `43` EDR, `44` DCAS, `45` ALKS) was a
**perception or control** duty. This is the first **electrochemical** one, and the first where the
regulated thing is not a behaviour but a **physical object that can catch fire**.

## Debt 4 — what class is NOT in my list?

Asked before sealing, because this question won `p1085`, `p1087` and `p1088`. My candidate list was:
BMS firmware, battery-ML / degradation models, simulation (PyBaMM-family), OEM conformance tooling.
**Four classes are missing, and two of them I would not have searched for:**

1. 🥇🥇 **The second-life / stationary-storage class.** A REESS that leaves a vehicle becomes a grid
   asset, and the artefact that decides *whether it may* is a **state-of-health certificate**. That
   corpus belongs to the fleet's **`energy` KB — the industry this very pass advances the pointer
   to** — and this KB has never searched a sibling KB's plane for an automotive duty.
2. 🥇 **The battery-passport / supply-chain class.** EU Regulation 2023/1542 attaches a *data*
   obligation to the same physical object that R100 attaches a *safety* obligation to. This KB has
   `battery passport` ×34 but has never joined the two duties on one object.
3. **The thermal / CFD class** — propagation is a heat-transfer problem, so the artefact that
   predicts it is an OpenFOAM-shaped artefact, not a Python-shaped one, and it shares no vocabulary
   with either corpus above.
4. **The charging-interface class** — the isolation fault most likely to be *detected* is detected by
   the charger, not the car (`15118` ×36, `OCPP` ×123 are both already here, both on the wrong side
   of the connector).

## The predictions

Following `§242`: **seal shapes and orders, not figures.** Exactly **one** figure is sealed and it is
labelled as the bet. Following `N396` / `require_referent()`: a zero predicted against an
unattested referent is always confirmed and therefore worthless, so `P1089-5` is a **conditional
with its attestation step stated, and it VOIDS rather than confirms** if the referent fails.

- **`P1089-1` (shape — the gate, and the one that matters commercially).** The seventeenth gate type
  was a property of the **supply** (a grant never made). I seal the eighteenth as a property of the
  **evidence**: **DESTRUCTIVE TEST**. On this plane conformity is demonstrated by *destroying the
  article* — forcing a cell into thermal runaway and observing the vehicle — so the compliance
  artefact is a **burned vehicle and a report**, and **no quantity of open source can produce it**.
  🔴 **Falsified** if the instrument admits simulation, analysis or similarity in lieu of the
  physical test, which would make the gate a *modelling* gate and put it squarely inside open
  source's reach.
- **`P1089-2` (shape — a deliberate reversal of two passes).** `pase 44` found the substrate
  permissive but mis-partied; `pase 45` found it **MPL-2.0 and partly ungranted**. Here I seal the
  **opposite licence shape**: the on-plane substrate is **academically licensed and permissive** —
  **≥3 of the top 5** on-plane repositories carry MIT / Apache-2.0 / BSD, because this corpus grew in
  universities and national labs rather than in test-tool vendors. 🔴 Falsified at ≤2 of 5.
- **`P1089-3` (order).** Star counts run **inversely** to proximity to the duty — the **seventh**
  consecutive plane. ⚠️ **I flag my own doubt before measuring:** the battery corpus has a
  well-starred artefact (`PyBaMM`) that is close to the *physics*. The prediction is about proximity
  to the **duty**, and I expect the inversion to survive precisely because physics ≠ duty. If the
  highest-starred artefact turns out to be the closest to the **duty**, this is refuted and six
  passes of ordering law need a boundary condition.
- **`P1089-4` (region — reversing the fleet's standing law for the second consecutive plane).**
  `pase 41`, `43` and `44` ruled **APAC drafts rather than adopts**; `pase 45` sealed the opposite
  and I seal it again, harder: on this plane **APAC does not merely adopt first, it adopts a
  STRICTER duty than the international instrument** — China's GB 38031-2025 requiring *no fire, no
  explosion* where UN R100 requires only a *warning*. If confirmed twice running, **the fleet's
  regional law is plane-dependent and must be rewritten as: APAC drafts on BEHAVIOURAL planes and
  mandates on PHYSICAL ones.** NA: predicted to regulate this object through **transport of
  dangerous goods and recall law**, not vehicle type approval. LATAM: **inherits**, and I expect the
  inheritance to be **UN R100 via Mercosur/Brazilian Contran adoption**, not a domestic instrument.
- **`P1089-5` (zero — conditional, attestation-gated).** **Step 1, attestation:** establish from at
  least two concordant sources that the thermal-propagation requirement carries a **numeric warning
  lead time** (the 5-minute figure is the candidate) in a numbered clause. **Step 2, only if step 1
  succeeds:** **no** open repository encodes that lead time as a machine-checkable assertion.
  🔴 **If step 1 fails, this prediction is VOID and is reported as void — not as confirmed.**
- **`P1089-6` (noise — mechanism, not rate).** Tokens armed for this plane: **`reess`**, **`soc`**,
  **`propagation`**, **`nail`**, **`bateria`** (es/pt), **`celula`** (pt: *cell*), **`gb38031`**.
  I seal the **mechanism** for two of them:
  **`soc` is predicted the WORST token this KB has ever censused** — worse than `odd` (which scored
  0/10 on three mechanisms) — because it has **three industrial namespaces that each outweigh the
  automotive one**: *System on Chip*, *Security Operations Centre*, and *Service Organisation
  Control*; and I name the **dominant** one as **silicon**, not security.
  **`reess` is predicted the cleanest** — a regulator-minted acronym with no English host word.
  ⚠️ `pase 45` sealed `dssad` as cleanest and it scored **0/10** as keyboard mash, so this is the
  *same shape of bet that failed last pass* and is sealed anyway, deliberately.
- **`P1089-7` (the one figure, declared as the bet).** **Fewer than 8** repositories will name
  `R100`, `GTR No. 20` or `REESS` in a way that survives a read of the matched code or document.
  🔴 Not imported from `pase 45`'s floor of 10 (`§242`); lowered because this instrument is older,
  duller and has no consumer-facing brand name.
- **`P1089-8` (method — discharging `education` `p1086`'s first debt on this KB's own data).**
  `education` ruled: *a binary box cannot express a quantity.* The column on this plane that is
  routinely a boolean is **"permissive?"**, and the quantity that actually decides embeddability is
  **how many cell chemistries the artefact's model covers**. I will re-emit it as a **count**
  (`chemistries_covered: N`) and I predict **before measuring** that **2** of the on-plane rows will
  show `N > 1`. If more than 2 do, the substrate is more general than this pass expects and the
  inverse-star law gets harder to hold.

## Negative control, declared before use

One invented token is censused alongside the seven real ones to prove the instrument can return a
true zero: **`zyrbath`**. Following `pase 42`'s correction — which found two of three "invented"
control tokens were real words — it was checked for meaning in English, Spanish and Portuguese
before being written here, and it is reported **with its measured count whatever that count is**.

A second control is declared for the *existence* channel, per debt (4) of `education` `p1086`:
**every channel whose errors this pass interprets is probed against a known-false referent in the
same session minute as its positive control.** The known-false repository name is
`gmilano/zyrbath-does-not-exist`.

## Sacrifice order, declared in advance (debt 15)

If context or time runs short, this pass drops work in **this order, and says which it dropped**:
(1) the CFD / thermal class of debt 4, (2) the second-life cross-KB search, (3) the noise census
beyond the two tokens whose mechanism is sealed above, (4) `compose/patterns.md` recipes beyond
three. **The eight-file update, the regional coverage of all four regions, and the append-only
discipline on the two trending files are never sacrificed.**
