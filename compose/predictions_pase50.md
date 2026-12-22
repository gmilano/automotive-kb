---
industry: automotive
region: Global
updated: 2026-12-22
---

# Sealed envelope — pase 50 / `p1147`

> **SEALED BEFORE** the first `WebSearch`, the first `gh api search/*` query and the first
> `git ls-remote` or `curl` against any third-party name. Only two things were read before sealing:
> (a) the versioned corpus of this repo (`agents/`, `repos/`, `verticals/`, `intel/`, `compose/`),
> and (b) `globant-kb/rotation.json` + `globant-kb/AGENTS.md`.
> Re-compute the digest at close and publish both. If it differs, say so.

## Fleet number, declared before use

Measured, not inherited: the maximum `pNNNN` in this repo is **`p1142`** (pase 49); `rotation.json`
records `education` closing on **`p1146`**. Next free is therefore **`p1147`**, taken here.
🔴 **Collision risk, declared in advance:** `education`'s `p1146` status text *nominates* `p1147` for
its own pase 109. A nomination is not a reservation and the counter is "next free at run time", so
`p1147` is taken by the industry the rotation pointer actually dispatched. If `education` later also
writes `p1147`, the fleet has a duplicate and the cause is an inherited number, not a measured one.

## Plane

**The mandated powered-two-wheeler (L-category) braking plane** — UN **R78** / Reg. (EU) **168/2013**
(EMEA) against **India's ABS extension to all two-wheelers** and **AIS** (APAC), **Brazil CONTRAN
Resolução 954/2022** (LATAM), and **the absence of any US federal motorcycle ABS fitment rule** (NA).

**Why this plane and not the one the corpus points at.** The near-virgin token census surfaced
`UN R161` / `UN R162` (anti-theft, immobiliser) at **1 hit each** — and that hit is
`intel/market.md:9294`, debt **`G1087-8`**, which records the plane as **deliberately not worked**
because *"a market map of open artefacts against the immobiliser duty reads, from the other side, as a
parts list for stealing cars"*, and which says in terms that it is recorded *"so a later pass does not
'discover' the hole and fill it."* 📌 **That is exactly what a 50th pass is at risk of doing.** The
exclusion is **held, not paid**, and holding it is reported as a result rather than as silence.

### Virginity control — whole-word grep over the eight content files, run before sealing

| Token | Hits | Token | Hits |
|---|---|---|---|
| `R78` | **0** | `CBS` | **0** |
| `anti-lock` | **0** | `combined braking` | **0** |
| `L3e-A2` | **0** | `powered two-wheeler` | **0** |
| `PTW` | **0** | `168/2013` | **0** |
| `954/2022` | **0** | `AIS-150` | **0** |
| `R122` | **0** | `GB 20073` | **0** |
| `scooter` | **0** | `moped` | **0** |
| `motorbike` | **0** | `twowheeler` | **0** |
| `Hero MotoCorp` | **0** | `Bajaj` | **0** |
| `Yamaha` | **0** | `TVS` | **1** |
| `ABS` | **2** — both the **EDR "if recorded" element** (`intel/market.md:2634`, `intel/trends.md:3854`), i.e. ABS *activity as a logged field*, never ABS as a **fitment duty** |||
| `motorcycle` | **2** | `bike` | **1** | `two-wheeler` | **4** |
| **Positive controls (M/N planes work)** | `R157` · `R160` · `R171` · `DSSAD` 72 · `2018/858` 36 · `Euro 7` 94 |||

📌 **The shape of the gap, stated before measuring it.** The corpus is not merely empty here — it has
**actively ejected this vehicle class five times**, each time with a note naming the reason:
`agents/top.md:165` and `:166` (*"two-wheeler, not an M/N vehicle"*), `agents/top.md:4398` and
`agents/trending.md:743` (*"L-category, outside M/N scope of every instrument here"*),
`repos/trending.md:85` (*"the correct function on the wrong vehicle class"* — logged as `pase 42`'s
**ego vehicle class** gate "arriving from below"), plus `repos/foundations.md:82` which parks them in a
layer named **AU-4 · two-wheeler helmets** and leaves them unworked, and `intel/market.md:4348` which
records that **Delegated Reg. (EU) 2025/1535 excludes L-category from the CRA** and does not follow it.
**So this is not a hole in the grep. It is a hole this KB dug with its own scoping rule, and it has
walked past the edge of it at least six times while writing down that it was doing so.**

## Predictions (falsifiable; each one states what would refute it)

**`P1147-0`** — The four generic English-prose legs mandated by the fleet prompt return **general-purpose
agents or pieces this KB already holds**, and **zero** new, live, on-function embarkable repository for
this plane. *Refuted by:* one new live on-function repository arriving through a generic leg.
(Held 50 consecutive passes fleet-wide; this would be the 51st.)

**`P1147-1`** — 🥇 **THE REGIONAL INVERSION.** Of the on-function L-category repositories this pass
attributes, **more than half will be attributable to APAC + LATAM** — against this KB's all-plane norm,
where North America and EMEA supply the code and APAC/LATAM come up thin. *Refuted by:* NA + EMEA
holding **≥ 50 %** of attributed rows.

**`P1147-2`** — **The duty count inverts too.** Binding in-force **fitment** duties on motorcycle
anti-lock braking: EMEA **≥ 1**, APAC **≥ 1**, LATAM **≥ 1**, **North America `0`**. *Refuted by:* any
in-force US federal FMVSS requiring ABS fitment on motorcycles. (This would be the **second** plane in
this KB where NA has no rule — `pase 47` (CPD) was the first, and there NA at least had a *statute*.)

**`P1147-3`** — **Zero** open-source repository implements the **regulated quantity**: a UN R78 Annex-3
braking-performance test, an ABS conformity artefact, or a 168/2013 type-approval document generator.
Predicted value **0**. *Refuted by:* one, live, with the test in it.

**`P1147-4`** — Token volumes, predicted **to value** before measuring: `UN R78` **< 10** repositories;
`motorcycle ABS` **10–200**, and **≥ 2 of its 6 head rows will be mechanical/CAD or hobby builds rather
than conformity software**. *Refuted by:* either range missing, or head rows coming back on-function.

**`P1147-5`** — **Star ceiling under 500.** The highest-starred on-function L-category repository found
will sit **below 500★**. *Refuted by:* one at ≥ 500★. (`pase 41` found 64,383★ on an M/N plane; the
prediction is that class, not subject, sets the ceiling.)

**`P1147-6`** — **At least 3** of the L-category artefacts this KB already ejected are **MIT**, i.e.
they were discarded for **vehicle class and not for licence**. *Refuted by:* fewer than 3 permissive.

**`P1147-7`** — **The platform tier is empty.** There is **no permissive two-wheeler-specific vertical
platform** — no "Odoo for motorcycle dealers", no open PTW fleet system. *Refuted by:* naming one that
is live and permissively licensed.

**`P1147-8`** — `G1087-8` is **reaffirmed and not paid**, and the reason still holds at close.
*Refuted by:* this pass concluding the exclusion is no longer warranted.

**`P1147-9`** — 🎯 **TO VALUE, on the world and not on the corpus.** India's extension of ABS to **all**
new two-wheelers carries an in-force date of **1 Jan 2026** (**± 3 months**), and Brazil's CONTRAN
954/2022 ABS phase-in reaches **100 % of new motorcycle production on a date in 2026 or earlier**.
*Refuted by:* either date being absent, postponed past 2026, or materially different.

**`P1147-10`** — 🔴 **ON MY OWN AUTHORITY, and deliberately pointed at `education`'s species #592.**
`education`'s pase 108 sealed that it could not move the pointer in `main`, then moved it, and recorded
the miss. This pass predicts the **opposite outcome from the same position**: this environment restricts
pushes to `claude/ecstatic-mccarthy-dxcexs`, and **at close the pointer in `origin/main` will still read
`9`**, because moving it needs a permission no live human is here to give. *Refuted by:* `origin/main`
reading `10` at close.

**`P1147-11`** — The **region attribution** of this plane's market intelligence will be **completable in
all four regions** (every region returns at least one primary-or-named-secondary instrument), which has
**not** been true on every plane. *Refuted by:* any region closing with zero instruments named.
