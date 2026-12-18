---
industry: automotive
region: Global
updated: 2026-12-18
---

# Sealed envelope — pase 47 / `p1090`

> **SEALED BEFORE** the first `WebSearch`, the first `gh api search/*` query and the first
> `git ls-remote` against any third-party name. Only two things were read before sealing:
> (a) the versioned corpus of this repo (`agents/`, `repos/`, `verticals/`, `intel/`,
> `compose/`), and (b) `globant-kb/rotation.json`.
> Re-compute the digest at close and publish both. If it differs, say so.

## Plane

**The mandated / rated child-presence-detection (CPD) and in-cabin occupant-sensing plane.**

Virginity control, whole-token grep over the eight content files, run before sealing:

| Token | Hits | Token | Hits |
|---|---|---|---|
| `child presence` | **0** | `vital sign` | **0** |
| `mmWave` | **0** | `UWB` | **0** |
| `60 GHz` | **0** | `HOT CARS` | **0** |
| `heatstroke` | **0** | `rear seat reminder` | **0** |
| `CPD` | 7 — **all seven are the substring `CCPD`**, a licence-plate dataset. Zero on-function. |||
| **Positive controls** | `DMS` 144 · `driver monitoring` 31 · `Euro NCAP` 38 · `occupant` 16 · `in-cabin` 12 |||

📌 **The shape of the gap, stated before measuring it.** This KB has measured, repeatedly, *who is
driving* (`DMS` 144 mentions, layer after layer of driver monitoring). It has **never once** measured
*who is left behind in the vehicle after the driver walks away*. The positive controls prove the
instrument works on the neighbouring plane; the zeros are therefore a gap in the corpus, not in the grep.

## Predictions (falsifiable; each one states what would refute it)

**`P1090-0`** — The four generic English-prose legs mandated by the task prompt
(`top open source AI agents automotive 2026 github MIT`, `github trending automotive AI 2026`,
`open source platform automotive ERP CRM MIT Apache`, `AI automotive industry trends 2026`) return
**general-purpose agents or pieces this KB already holds**, and **zero** new embarkable
CPD/occupant-sensing repository. *Refuted by:* one new, live, on-function repository arriving through
a generic leg. (Held 48 consecutive passes fleet-wide.)

**`P1090-1` — THE NOMINATED GATE: the binary box becomes a COUNT.** `p1086` nominated re-issuing the
`tied?` boolean as `instances_served: N`. The automotive reading of "instance" is not a campus, it is a
**vehicle platform / radar dev-kit**. I will publish `platforms_served: N` for every row of this plane
(`0` = no hardware target named, `1` = exactly one dev-kit or one car, `N` = a register).
**Sealed figure: I predict at most `2` rows land in `N > 1`.** *Refuted by:* three or more rows serving
more than one platform — which would mean the plane is far more portable than I expect.

**`P1090-2` — the magnitude law (`pase 46`, `N405`) is tested on a plane where I expect it to WIN AGAIN,
and I seal both halves.** The duty's **name** ("child presence detection") is marketing; the duty's
**magnitude** is a respiration rate in breaths per minute and a radar band in GHz.
**Sealed: name-search yields `<= 2` on-function repositories; magnitude-search
(`respiration`, `breathing rate`, `vital sign`, `60GHz`, `UWB`) yields `>= 5`.**
*Refuted by:* the name out-performing the magnitude.

**`P1090-3` — the gradient runs between TOOL and DATA, not between tiers.** I predict the signal-processing
substrate is predominantly permissive (**`>= 60 %` MIT / Apache-2.0 / BSD**) while **at least one**
dataset or pre-trained model on this plane is non-commercial, research-only or registration-gated.
*Refuted by:* a fully permissive data tier, or a restricted tool tier.

**`P1090-4` — the instrument is a RATING, not a statute, and that is the plane's commercial fact.**
I predict that of the four regions, **at most `1`** has a *binding, in-force* CPD fitment requirement
whose date I can verify from a reachable source, while **Euro NCAP's voluntary protocol** is what
actually drives fitment. *Refuted by:* two or more regions with verifiable binding in-force mandates.

**`P1090-5` — North America: instrument present, supply absent.** I predict NA yields **`>= 1`** legal
instrument (HOT CARS Act lineage / FMVSS rulemaking) and **`0`** repositories attributable to NA on this
plane. NA has been `0 of N` on supply for two consecutive education passes and I expect the same shape
here. *Refuted by:* one NA-attributable repository, where attribution is read from code, documentation
language and example domains — **never from the absence of a named institution** (`education` debt 10).

**`P1090-6` — the dominant failure class is DOMAIN, not licence or liveness.** I predict that **`>= 50 %`**
of the on-function repositories I find are **not automotive-framed at all** — written for sleep tracking,
elder care, home presence or hospital monitoring — so the automotive duty is served by a substrate that
never heard of the vehicle. *Refuted by:* a majority of on-function repos being automotive-framed.

**`P1090-7` — the shared noise field is the one that is wrong, and in the opposite direction to `pase 45`.**
`globant-kb/rotation.json → noise_series_next` reads **`346`**; this repo's own local maximum is **`#353`**,
spent by `pase 46` at 08:56Z today, in a run that **pushed `automotive-kb` and never pushed `globant-kb`**.
`max(346, 353 + 1) = 354`. **Sealed: the series starts at `#354` and the shared field is stale by 8.**
*Refuted by:* a local maximum other than `#353`, or a shared field that already reads `>= 354`.

**`P1090-8` — the granularity gate turned on this corpus again.** `p1086` measured `97.6 %` of `education`'s
percentages with no locatable `n`. I predict automotive is **no better than `90 %`**. *Refuted by:*
below 90 %. ⚠️ Declared in advance: the probe cannot separate a rate of my own from a third-party figure
that never had a denominator, so whatever it returns is a **ceiling**, and I will say so again at close.

**`P1090-9` — `default_branch` measured before the first byte.** I predict **`>= 1`** repository I read is
not on `main`. *Refuted by:* every repository on `main`. (Three of twenty-three were not, last pass.)

**`P1090-10` — channels, inherited and re-tested rather than assumed.** `codeload.github.com` → **403**;
`gh api repos/.../git/trees` → **403** outside `gmilano/*` (would be the 14th); `eur-lex.europa.eu`
→ unreachable (would be the 36th consecutive rejection, and therefore **no AI Act or GSR date enters as
primary law**). Every channel whose *error* I intend to interpret gets a **known-false control in the same
session minute** (`education` debt 4). *Refuted by:* any of the three behaving differently — which is
information, and gets published as such.

## Order of sacrifice, declared in advance

If the run cannot complete everything, I drop in this order and **say what I dropped**:
(1) the noise census, (2) the granularity gate, (3) the code gate under `compose/code/p1090-*`,
(4) per-region depth beyond one verified anchor each. **Never dropped:** URL verification before writing,
the five-value closed region vocabulary, append-only order, and the pointer already advanced and verified.

## Zero outward actions

No issues, no pull requests, no comments, no contact, and **nothing on this plane executed** — reading
bytes is not running code, and the distinction gets published. `p1086` **declined by policy** (not deferred)
the probe against third-party UTN campus infrastructure; that stays declined here for the same reason:
**nobody is watching live.**
