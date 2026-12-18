---
industry: automotive
region: Global
updated: 2026-12-18
---

# Sealed envelope — pase 48 / `p1091`

> **SEALED BEFORE** the first `WebSearch`, the first `gh api search/*` query and the first
> `git ls-remote` against any third-party name. Only two things were read before sealing:
> (a) the versioned corpus of this repo (`agents/`, `repos/`, `verticals/`, `intel/`, `compose/`),
> and (b) `globant-kb/rotation.json`.
> Re-compute the digest at close and publish both. If it differs, say so.

## Plane

**The mandated alcohol-interlock installation facilitation and advanced impaired-driving prevention
plane** — EU **(EU) 2019/2144** + Delegated Reg. **(EU) 2021/1243** (alcohol-interlock facilitation,
**EN 50436-7**) against US **IIJA § 24220** / NHTSA rulemaking / **DADSS**.

Virginity control, whole-word grep over the eight content files, run before sealing:

| Token | Hits | Token | Hits |
|---|---|---|---|
| `EN 50436` | **0** | `BAC` | **0** |
| `breathalyzer` / `breathalyser` | **0** | `DADSS` | **0** |
| `drunk` | **0** | `sobriety` | **0** |
| `blood alcohol` | **0** | `24220` | **0** |
| `HALT` | **0** | `ignition interlock` | **0** |
| `interlock` | **1** — the *name* of Delegated Reg. 2021/1243 inside a list of amending acts (`repos/foundations.md:480`). Never measured. |||
| `alcohol` | **5** — and **all five are the ROADSIDE or LICENCE side**: Brazil's Resolução CONTRAN 1.031/2026 (roadside human assessment) ×3, Directive (EU) 2025/2205 (probationary alcohol rules) ×1, the 2021/1243 list entry ×1. **Zero on in-vehicle fitment.** |||
| **Positive controls** | `ADDW` 42 · `DDAW` 31 · `drowsiness` 22 · `distraction` 21 · `DMS` 144 |||

📌 **The shape of the gap, stated before measuring it.** This KB has measured *whether the driver is
paying attention* (`ADDW` 42, `DDAW` 31) across several passes, and *what the police do at the roadside*
(`alcohol` 5/5). It has **never once** measured *whether the vehicle may be started at all*. The positive
controls prove the instrument works on the neighbouring plane, so the zeros are a gap in the corpus, not
in the grep.

## Predictions (falsifiable; each one states what would refute it)

**`P1091-0`** — The four generic English-prose legs mandated by the fleet prompt return **general-purpose
agents or pieces this KB already holds**, and **zero** new embarkable on-function repository for this
plane. *Refuted by:* one new, live, on-function repository arriving through a generic leg. (Held 49
consecutive passes fleet-wide; this would be the 50th.)

**`P1091-1` — THE NOMINATED GATE, inherited from `pase 47`'s own REFUTATION.** `P1090-1` was refuted
(sealed ≤2 rows with `platforms_served > 1`, measured 3) and the refutation named a replacement variable:
**the implementation language**, because the two rows that abstracted hardware were both Rust. This pass
re-issues the column as **`sensors_served: N` beside `language`** and tests the claim that language
predicts portability. **Sealed figure: `≥ 60 %` of on-function rows serve exactly ONE sensor
(`sensors_served = 1`), and no Python row serves more than one.** *Refuted by:* a majority of rows
serving more than one sensor, **or** any Python row abstracting the sensor — the second half is the
interesting one, because it kills the language claim rather than the count claim.

**`P1091-2` — THE DUTY IS A CONNECTOR, NOT A FUNCTION, and that is the plane's commercial fact.**
I predict the EMEA instrument is **binding and in force** yet requires only that the vehicle be
*prepared* for an aftermarket device — a standardised **installation interface** — and mandates **no
detection function and no device**. So a vehicle can be fully compliant while containing **zero** lines
of impairment-detection code. *Refuted by:* an EMEA fitment requirement for an actual detection device,
in force, whose date I can verify.

**`P1091-3` — the artefact that defines the duty is PAYWALLED, and that is why the open tier cannot be
conformant.** `pase 36` measured an encoding that cost **1,385 SEK** (eCall MSD) and found one usable
repository at zero stars. I predict the same shape: **EN 50436-7 is not readable from any source
reachable in this session**, so no open implementation can be shown to conform, only to resemble.
*Refuted by:* a free authoritative text of the standard's interface requirements.

**`P1091-4` — North America repeats `pase 47` EXACTLY, which upgrades it from anecdote to pattern.**
`pase 47` found NA with the HOT CARS Act (statute) and **no rule**. I predict NA yields **`≥ 1`**
statutory instrument on this plane (**IIJA § 24220**, with a statutory deadline already missed) and
**`0`** final rule, plus **`≤ 1`** NA-attributable repository. **Sealed as a pattern claim: this is the
third consecutive automotive plane where North America supplies governance and no code.**
*Refuted by:* a final FMVSS in force, or two or more NA-attributable repositories. Attribution is read
from code, documentation language and example domains — **never from an author's name**
(`education` debt 10, and `pase 47` refused two such attributions).

**`P1091-5` — the dominant failure class is that the supply is not on this plane at all, and in a new
way: it is not even the right INTOXICANT MEASUREMENT.** I predict `≥ 50 %` of raw hits for the obvious
tokens are **hobby electronics** (MQ-3 gas sensor + Arduino, coursework, bar-gadget projects) and that
the non-hobby remainder is **attention monitoring this KB already holds**, not intoxication. **Sealed:
`≤ 2` embarkable (live + permissive + on-function) repositories exist on the whole plane.**
*Refuted by:* three or more.

**`P1091-6` — the licence gradient, predicted permissive and expected to be the boring half.** I predict
`≥ 60 %` of the readable licence files on the tool tier are MIT / Apache-2.0 / BSD. *Refuted by:* a
copyleft or unlicensed majority. ⚠️ Declared in advance: with a population this small the percentage will
rest on a denominator under 10 and **is therefore not a rate** (`education` debt 7).

**`P1091-7` — the shared noise field is stale again, and by MORE than last pass.**
`globant-kb/rotation.json → noise_series_next` reads **`346`**; this repo's own local maximum is
**`#359`**, spent by `pase 47` earlier today. `max(346, 359 + 1) = 360`. **Sealed: the series starts at
`#360` and the shared field is stale by 14** — up from 8 last pass, because `pase 47` pushed
`automotive-kb` and the shared field was never advanced. *Refuted by:* a local maximum other than `#359`,
or a shared field already reading `≥ 360`.

**`P1091-8` — the granularity gate, re-run and predicted to be STABLE rather than good.** `pase 47`
measured **88.4 %** of this corpus's percentages with no locatable `n`. **Sealed: between `85 %` and
`92 %`.** *Refuted by:* outside that band. ⚠️ Declared in advance, for the third pass running: the probe
cannot separate a rate of my own from a third-party figure that never had a denominator, so whatever it
returns is a **ceiling**, and it will be labelled one at close.

**`P1091-9` — `default_branch` measured before the first byte.** I predict **`≥ 1`** repository I read is
not on `main`. *Refuted by:* every repository on `main`.

**`P1091-10` — channels, inherited and re-tested rather than assumed.** `codeload.github.com` → **403**;
`gh api repos/.../git/trees` → **403** outside `gmilano/*` (would be the 15th); `eur-lex.europa.eu` →
unreachable (would be the **37th** consecutive rejection, and therefore **no EU date enters as primary
law**). Every channel whose *error* I intend to interpret gets a **known-false control in the same
session minute** (`education` debt 4). I will **not** use `curl -sI` against `github.com` to decide
existence: this KB has refuted that fleet instruction twice with controls, because GitHub serves **200**
from a soft page for a non-existent repository. Liveness is `git ls-remote` **by exit code**.
*Refuted by:* any channel behaving differently — which is information and gets published as such.

**`P1091-11` — APAC and LATAM are predicted to be INFORMED GAPS on fitment, not on the problem.**
I predict **`0`** binding in-vehicle alcohol-interlock fitment mandate in either region, while both have
**enforcement-side** regimes (Japan's commercial-operator breath checks, Brazil's zero-tolerance line).
*Refuted by:* a dated in-force fitment mandate in either region. An unfound regime gets published as
"not established", never as "none".

## Order of sacrifice, declared in advance

If the run cannot complete everything, I drop in this order and **say what I dropped**:
(1) the noise census, (2) the granularity gate, (3) the code gate under `compose/code/p1091-*`,
(4) per-region depth beyond one verified anchor each. **Never dropped:** URL verification before writing,
the five-value closed region vocabulary, append-only order, and the pointer already advanced and verified.

## Zero outward actions

No issues, no pull requests, no comments, no contact, and **nothing on this plane executed** — reading
bytes is not running code, and the distinction gets published. The `p1085` probe against third-party
campus infrastructure stays **DECLINED BY POLICY**, not deferred: nobody is watching live.
