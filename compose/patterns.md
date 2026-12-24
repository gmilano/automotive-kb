---
industry: automotive
region: Global
updated: 2026-12-24
---

# 🧩 Composition patterns — Automotive

> Concrete recipes: named repos, named wiring, stated assumptions. Every repo referenced here is verified
> in `repos/foundations.md` or `agents/top.md` (URL probed live 2026-10-26).
> **New on 2026-11-21: P17 (dealer retail agent layer on a permissive ERP), P18 (cockpit agent graded
> against China's C1–C5 scale) and P19 (shelf audit as a repeatable service) — see the end of this file.**
> Every repo named in P17–P19 had its URL probed with `git ls-remote` and its licence **byte-read** from
> `raw.githubusercontent.com` on 2026-11-21.
>
> *Earlier —* **2026-11-19: P14 (assurance artefact factory), P15 (vehicle-agent evaluation harness) and
> P16 (on-device cockpit agent).**
> **Added 2026-10-26: P7 (S-CORE safety-core engagement) and P8 (USMCA rules-of-origin traceability).**
> P3 and P6 were revised — P3 gains the S-CORE core and the published blueprint, P6 gains a licence
> correction and a small-model option.

## P681 🆕 — The **designation-first query ladder**: ask the instrument's number before the part's name *(new, pase 54 — fleet-wide, and it inverts the assignment's own query order)*

**The defect it fixes.** The assignment's generic legs query a plane by **industry + year + "AI agents"**.
On this plane that ordering is exactly backwards. Measured, one axis, eight tokens (`§639`):
`FMVSS 108` → **0** rows; `UN R149` → **2** rows, **one of which is the plane's only conforming
implementation**; `adaptive driving beam` → **19** rows, **6 of 6 on-function**; `headlamp` → **516**,
**0 of 6**; `ADB` → **44,547**, **0 of 6**.

**The ladder, in order. Stop climbing when a rung yields; never stop at a zero.**
1. **Every instrument designation, from every region** — `FMVSS 108`, `UN R149`, `UN R123`, `GSO ECE 38`,
   `SANS 20037`, `Resolução CONTRAN 970`. Highest precision, often zero, **and a zero here is cheap and
   true but means only that this designation is unused as a NAME.**
2. **The function spelled out in full** — `adaptive driving beam`. This was the best
   precision/recall trade on the plane: 19 rows, 6 of 6 on-function.
3. **The interchange FORMAT, not the quantity** — `IES LM-63`, `EULUMDAT`, `.ldt`. This is where the
   whole permissive substrate was (Layer BA, 10 bases). **A format name is owned by one community; a
   quantity name is shared by every science that measures it** (`photometry` → astronomy, `#411`).
4. **The part's plain name** — `headlamp`. Expect ecosystem capture (`§640`).
5. **The abbreviation** — `ADB`. Expect record-scale collision; budget nothing for it.

**Wiring.** `gh api -X GET search/repositories -f q='<rung>' -f per_page=6`, reading `total_count` and
the head six; attribute on-function/off-function **by hand**, from the description. Dedupe rung 4 by
dependency family before counting (`§640`). **Cost: eight queries, ~2 minutes.**
📌 **Carry the zeros into the KB as findings.** `FMVSS 108` = 0 is a publishable fact about the
namespace, and the next pass should not re-spend a query discovering it.

## P682 🆕 — The **one-beam-two-arguments** conformance pack for ADB *(new, pase 54 — North America first, and the split is INSIDE the US)*

**Who buys it.** An OEM or Tier-1 lighting department shipping an ADB headlamp into the US and a
UN-contracting-party market on the same hardware.

**The problem, stated in numbers** (`N489`). FMVSS 108 defines an ADB headlamp **by reference to
SAE J3069**, and then departs from it: J3069's glare limits at 60 m are **0.7 lux oncoming / 8.9 lux
preceding** while NHTSA had proposed **0.6 / 4.0**; J3069 allows an exceedance within **125 % of
measured lower-beam illuminance** and **NHTSA declined that allowance**; **J3069 sets no minima in the
dimmed zone** and NHTSA's adopted requirement covers **only the reduced-intensity area**. NHTSA states
the **ECE requirements are "not sufficiently objective" to be incorporated into an FMVSS**.

**The deliverable.** A clause-by-clause matrix — rows = test condition, columns = **J3069 / FMVSS 108 as
adopted / UN R149** — with each cell carrying the limit, its units, and the **source paragraph**; plus a
short opinion on which cells a single beam can satisfy simultaneously and which force a market-specific
calibration. 🔴 **Scope boundary, declared:** `G1151-1` — **UN R149's numeric ceilings were not obtained
by this pass**, so the third column must be filled from the purchased regulation text before the matrix
is sold. **Quote the UN column as work, not as held knowledge.**

**What it is NOT.** Not a type-approval certificate and not a test report. **The lab issues those;
this document tells the client which labs they need and what will differ.**

## P683 🆕 — The **test-point verdict harness**: wire Layer BA to a regulatory table *(new, pase 54 — the shortest real build this KB has specified)*

**The gap it closes** (`N491`). Ten open bases parse, convert, rescale and render photometric
distributions. **None holds a regulatory test-point grid.** The distance between the substrate and the
duty is **a table of angles and ceilings plus a comparison** — days, not a research project.

**Concrete wiring, named repos:**
- **Ingest** — [`richard-viney/iesna`](https://github.com/richard-viney/iesna) (MIT, TypeScript) to parse
  and **sample** an LM-63 distribution at arbitrary angles, or
  [`sammorrell/lidrs`](https://github.com/sammorrell/lidrs) (MIT, Rust) when EULUMDAT `.ldt` must be read
  in the same pipeline.
- **Normalise / rescale** — [`lfaynshteyn/ies_rescale`](https://github.com/lfaynshteyn/ies_rescale) (MIT,
  C++) for intensity scaling. ⚠️ **39 months stale; vendor it and pin it.**
- **Emit** — [`jvbelenky/photompy`](https://github.com/jvbelenky/photompy) (MIT, Python) is the only base
  that **writes** IES back out, for round-tripping a modified beam.
- **The table you must author yourself** — a declarative grid: `{angle_h, angle_v, min_cd, max_cd,
  instrument, paragraph}`, one file per instrument (FMVSS 108 Table XVIII/XIX, UN R149, and per `P681`
  the GSO and SANS references).
- **Verdict + display** — compare sampled cd against the grid; render pass/fail per point with
  [`Taman-Skira/photometric-viewer`](https://github.com/Taman-Skira/photometric-viewer) (MIT), or read
  [`swiftugandan/cutline`](https://github.com/swiftugandan/cutline) (Apache-2.0) for how one author
  already colours "every test point, line and zone" and exports a candela table.
- ⛔ **Do NOT link [`holg/eulumdat-rs`](https://github.com/holg/eulumdat-rs)** (29★, the most adopted) —
  **AGPL-3.0**, network copyleft, and this is a client deliverable.
- ⛔ **Do NOT depend on [`didv097/LDT-IES`](https://github.com/didv097/LDT-IES)** — it is the LDT⇄IES
  bridge you want, 10★, **and it has no licence file on ten probed paths.** Reimplement the bridge from
  `lidrs` instead.

**Stated assumptions.** Measurement comes from the client's goniophotometer as an IES/EULUMDAT export —
**this harness grades a distribution, it does not acquire one** (`N493`: there is no open goniophotometer
control software, and the acquisition tier is Radiant/STS proprietary). ⛔ **`cutline` was not executed by
this pass; its UN R149 claim is unverified.** **Boundary, unchanged: the harness computes and reports;
the accountable human or accredited lab issues.**

## P684 🆕 — The **grant-phrase licence gate with declared carrier morphemes** *(new, pase 54 — a correction to this KB's own instrument, second industry to force it)*

**Why the name matcher is unfixable by patching.** `grep -c 'MIT'` counts substrings and inflates;
`grep -cw 'MIT'` respects word boundaries and **denies real grants**. Measured on ten files this pass
(`§642`, `§643`): **AGPL-3.0 and GPL-2.0 files each score `MIT`=4 / `-w`=0** (carriers: **`LIMITED` ×2 +
`PERMITTED` ×2**), genuine MIT files score **2 / 1**, and **`photompy` grants MIT with `-w` = 0** because
its file never titles itself. 🔴 **So the matcher's two settings fail in OPPOSITE directions and the
inflation is LARGEST on copyleft — exactly where a false "MIT" is most expensive.**

**The gate, in order:**
1. `git ls-remote` — existence. **Channel A is the only oracle of liveness.**
2. Fetch the licence **bytes** from `raw.githubusercontent.com`, trying `LICENSE`, `LICENSE.md`,
   `LICENSE.txt`, `COPYING`, `LICENCE` × `main`/`master`. **No file on ten paths ⇒ NOT LICENSED, full
   stop** — 8 of 12 agent-tier artefacts failed here this pass.
3. **Decide on the GRANT, never the name:** `Permission is hereby granted` ⇒ MIT/BSD family;
   `Apache License` + `Version 2.0` ⇒ Apache-2.0; `GNU (GENERAL|AFFERO|LESSER)` ⇒ copyleft, stop.
4. **Record all three counts and the `sha256`** so a later pass can re-audit without re-fetching.
5. Corroborate with `search/repositories` `spdx_id` — **it agreed with the byte-read on every file this
   pass, photompy included.** ⚠️ **Corroboration only: channel B never condemns** (`education` `110-L2`).

📌 **Carrier list, to be extended rather than rediscovered: `LIMITED`, `PERMITTED`.** Both sit in
ALL-CAPS disclaimer text; Apache-2.0's equivalent clause is in title case, which is why it does not
collide under a case-sensitive `grep`.

## P676 🆕 — The vocabulary-register sweep: query a plane in FOUR professions' words before declaring it empty *(new, pase 53 — fleet-wide, and it is a correction to this KB's own forty-two-pass method)*

**The defect it fixes.** `§628` measured eight queries in the register of law, type approval and
consumer rating — **all returned 0** — and two in the register of crash biomechanics, which returned
**five repositories between them**. Every "the open tier is empty" claim this KB has published was
produced by queries in the first register.

**The recipe.** For any regulated quantity, issue the sweep in **four registers** before publishing a
count, and publish the count **per register**:

| Register | Who speaks it | Example on this plane |
| --- | --- | --- |
| **Instrument** | regulators, homologation | `UN R129`, `FMVSS 213`, `GB 27887` → **0, 0, 0** |
| **Approval** | type-approval engineers, test houses | `child restraint approval type`, `anthropomorphic test device` → **0, 0** |
| **Rating** | NCAP, consumer bodies | `Euro NCAP child occupant protection` → **0** |
| **Physics** | the engineers who write the code | `head injury criterion HIC`, `crash dummy injury criteria` → **4, 1** |

**Wiring.** `gh api -X GET search/repositories -f q='<term>' -f sort=stars -f per_page=6`, one call per
term, 2 s apart; keep `total_count` **and** the six head rows for each. **Publish the matrix, not the
minimum.** A plane is "empty" only when **all four registers** return 0 — and if they disagree, the
disagreement is the finding.
🔴 **Cost: ten API calls. This KB has been paying one call and publishing the answer as if it were ten.**

## P677 🆕 — The grant-phrase-only licence gate, because the name matcher is ANTI-CORRELATED with permission *(new, pase 53 — fleet-wide, and it retires the name matcher outright rather than patching it)*

**Why patching failed.** `pase 52`'s `§620` made the matcher two-sided; `education`'s `110-A3`
prescribed `grep -w`, and `§625` measures `grep -cw 'MIT'` = **0** on three non-MIT files *and* on
`crewAIInc/crewAI`, which does grant MIT. **`§625` then puts a sign on the error:** `grep -c 'MIT'` is
**4** for GPL-3.0, **2** for BSD-4-Clause, **2** for MIT. ⇒ **more copyleft scores more MIT.**

**The gate, in full:**

```bash
# 1. bytes, never metadata, and write to disk ONLY on 200 (see §631)
for p in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING LICENSE-MIT; do
  for br in main master; do
    code=$(curl -s -o /tmp/lic.$$ -w '%{http_code}' \
      "https://raw.githubusercontent.com/$SLUG/$br/$p")
    [ "$code" = 200 ] && { FOUND="$br:$p"; break 2; }
  done
done
[ -z "$FOUND" ] && { echo "$SLUG UNGRANTED"; exit 0; }
# 2. adjudicate on the GRANT, plus the TITLE LINE for family
grant=$(grep -c 'Permission is hereby granted' /tmp/lic.$$)
title=$(head -1 /tmp/lic.$$ | tr -d '\r')
# 3. BSD family: the advertising clause disqualifies BSD-4-Clause
adv=$(grep -ci 'All advertising materials' /tmp/lic.$$)
echo "$SLUG grant=$grant title=[$title] advertising_clause=$adv sha256=$(sha256sum /tmp/lic.$$|cut -c1-12)"
```

**Decision table — and `advertising_clause` is the column this KB did not have:**

| `grant` | `title` | `adv` | Verdict |
| --- | --- | --- | --- |
| ≥ 1 | `MIT License` | 0 | ✅ **permissive, buildable** |
| 0 | `BSD 4-Clause…` | **1** | 🔴 **"BSD" but GPL-incompatible — NOT buildable alongside `vanetza`/`artery`/`veins`** |
| 0 | `Apache License` | 0 | ✅ permissive (different grant wording — match `"Grant of Copyright License"`) |
| 0 | `GNU GENERAL PUBLIC…` | 0 | 🔴 copyleft |
| — | file absent on 6 paths × 2 branches | — | 🔴 **ungranted — refuse, do not infer** |

🥇 **Never compute `grep -c '<licence name>'`. It is not a weak signal, it is an inverted one.**

## P678 🆕 — The FMVSS 213a retrospective evidence pack *(new, pase 53 — North America, and the deadline is already 18 days behind you)*

**The fact that sets the shape.** FMVSS No. 213a's compliance date was **2026-12-05**, fixed by the
final rule at *Federal Register* **2026-09-09** (docket **NHTSA-2025-0046**, RIN **2127-AM62**,
effective 2026-10-09), which moved it from 2025-06-30 to align with FMVSS No. 213b — after NHTSA had
**paused enforcement** for units produced on or after 2025-06-30 pending that rule.
🔴 **So this is not a readiness engagement. A restraint built before 2026-12-05 was never required to
comply, and one built after must already comply.** The product is **evidence that separates the two
populations** and re-indexes the test matrix the same rule changed.

**Wiring.**
1. **Date-of-manufacture ledger** keyed to the 2026-12-05 boundary — the single field that decides
   whether a unit is in scope. Build on the client's MES; there is no open base (`P1150-6`).
2. **Test-matrix re-index**, driven by two changes in the same rule: the **CRABI-12MO dummy is removed
   from forward-facing tests**, and **school-bus restraints are exempt from side impact subject to
   labelling requirements**. Every historical sled run tagged with dummy + configuration; runs using
   CRABI-12MO forward-facing are flagged **superseded, not invalid**.
3. **Injury-criterion recomputation** on [`vsk1729/crashmetrics`](https://github.com/vsk1729/crashmetrics)
   (**MIT**, grant phrase verified in bytes) for HIC/Nij/BrIC. ⚠️ **Stated assumption, not a claim:**
   it is built for NCAP **vehicle** crash on adult/Hybrid-III-class dummies. **The Q-series dummy
   channels and the R129 Annex 7 sled geometry are yours to add.** Price that as build.
4. **Labelling conformance** for the school-bus exemption — a text/asset check, cheap, and the thing an
   auditor asks for first.

**Stop line.** Do not represent recomputed criteria as a compliance determination. FMVSS is
**self-certification**: the manufacturer certifies, not the tool.

## P679 🆕 — The R44 inventory exposure brief with a NAMED TRIGGER *(new, pase 53 — EMEA, and the honest product is a trigger, not a migration)*

**Why a migration programme would be mis-sold.** No new R44 type approvals since **2021-09-01**; no EU
sales after **2024-09-01**; 🔴 **existing seats remain legal to use for their service life and NO
use-ban date exists.** A manufacturer safety centre records that an end date for R44 **booster** use
*"is being discussed by regulators, but is yet to be finalized."* UNECE's own FAQ states R129 **does not
replace** R44 — correct when written, and widely quoted as if current.

**The artefact: a two-page brief plus a watcher.**
- **Exposure table** — for a fleet, rental, taxi or childcare operator: units by approval mark
  (`R44/04` vs `R129`), purchase date, expiry/service-life date. The approval mark is on the orange
  label; **that label is the primary key**, not the SKU.
- **A named trigger, not a date:** watch UNECE **WP.29/GRSP** documents for a R44 *use* end-date and the
  EU type-approval notices. **The brief says explicitly: there is no date today.**
- **What NOT to promise:** that R44 seats become illegal. They do not, on current instruments.

🔵 **Sales line: "your exposure is inventory and resale value, not legality — here is the trigger that
would change that, and here is who watches it."**

## P680 🆕 — The *cadeirinha* enforcement-analytics engagement, and the buyer is NOT a manufacturer *(new, pase 53 — LATAM, and naming the right buyer IS the product)*

**The structural fact.** On three regions this plane binds a seat manufacturer. In Brazil it binds
**the driver**: **CTB Art. 64** plus **Res. CONTRAN 819/2021** (children under 10 **and** under 1.45 m),
enforced as *infração gravíssima* under **Art. 168**. ⚠️ **Res. 277/2008 is REVOKED** — 819/2021
replaced it and also revoked 639/2016. **Citing 277 in a proposal dates the proposal by five years**
(and this pass's own sealed envelope cited it — see `N479`).
🔴 **There is no corporate obligor, so there is no compliance product.** Exemptions matter and are
commonly got wrong: taxis and ride-hailing **during a trip**, school transport, buses, and vehicles
over 3.5 t are outside the obligation.

**What to build instead, and for whom:**
- **Buyer: a DETRAN / municipal transit authority, or a motor insurer.** Not an OEM.
- **Artefact: enforcement and exposure analytics** — Art. 168 autuação series joined to child-casualty
  data by municipality, with the four exemption classes modelled explicitly so enforcement effort is
  not spent on out-of-scope vehicles.
- **Base layer:** none specific exists (`#404` returns eleven repositories and not one is a car seat).
  Stand it on the permissive general bases this KB already holds and add the Art. 64/819 rule model.
- **Rule model as the reusable asset:** age **and** height **and** vehicle class **and** trip type, as
  data not code — the same shape as `P665`'s region-priced engagement.

**Stop line.** Do not sell this as "cadeirinha compliance software". The person who must comply is a
parent, and software sold to a parent is a consumer product with a different economics entirely.

## P671 🆕 — The grant-phrase adjudicator, two-sided *(new, pase 52 — fleet-wide, and it is a correction to `P861`/`P666` rather than a new idea)*

**Problem.** `education`'s `P861` fixed licence adjudication by requiring `grep -w` on the licence NAME.
**That is still not enough, and this pass has the counterexample in bytes:** a GPL-3.0 file scores
`grep -c 'MIT'` = **4** (inside `PERMITTED` ×2 and `LIMITED` ×2) **and** `grep -ci 'NonCommercial'` = **1**
(GPL-3.0 §6, "noncommercially"). **A name-based screen calls one file MIT and non-commercial at once.**

**Recipe.** Never adjudicate on a name. Adjudicate on the **grant phrase**, and run **both** polarities:

```bash
# $f is the licence file, byte-read from raw.githubusercontent.com (never the API field alone)
mit=$(grep -c  'Permission is hereby granted' "$f")      # MIT / BSD / ISC family
apa=$(grep -ci 'TERMS AND CONDITIONS FOR USE, REPRODUCTION' "$f")
gpl=$(grep -ci 'GNU GENERAL PUBLIC LICENSE' "$f")
ncm=$(grep -ci 'NonCommercial'  "$f")
adv=$(grep -ci 'noncommercially' "$f")                   # GPL-3.0 §6 decoy — subtract it
name_sub=$(grep -c  'MIT' "$f"); name_w=$(grep -cw 'MIT' "$f")
# PUBLISH all of it. If name_sub > 0 and name_w = 0 you have just caught a substring,
# and the enclosing word is the evidence:
grep -oE '[A-Za-z]*MIT[A-Za-z]*' "$f" | sort | uniq -c
# Non-commercial is only real when it is NOT the GPL adverb:
[ "$ncm" -gt 0 ] && [ "$((ncm-adv))" -le 0 ] && echo "NC decoy: GPL-3.0 section 6, not a restriction"
```

**Wiring.** Runs in the pre-commit gate (`compose/code/p1149-scalar-gate/auditoria.sh`), on every slug the
pass intends to table. **Fail closed:** a row whose grant phrase was not read does not get a licence column,
it gets `⛔ unread`. **Measured this pass: 13 slugs, 11 licence files byte-read, 2 ungranted at 13 probed
paths, 0 rows adjudicated by name.** ⚠️ **`P666` told this KB to fix the PATH LIST and `P861` told it to use
`-w`; both were necessary and neither was sufficient. This is the third correction to the same instrument
and it should be the last, because it stops asking what the licence is CALLED.**

## P672 🆕 — The FMVSS 111 backing-event gate, on a real head unit *(new, pase 52 — North America, and it is the only region on this plane where a studio starts from working code)*

**Who buys it.** An OEM or Tier-1 shipping a head unit into the US with a reversing camera, ≤ 10,000 lb GVWR.
**The duty is a scalar:** rear image on screen **within 2.0 s** of selecting reverse (FMVSS No. 111, final
rule 79 FR 19177; full compliance 1 May 2018).

**Start from.** [`kinnuworks/backing-event`](https://github.com/kinnuworks/backing-event) — **Apache-2.0**
(`LICENSE` 11,358 B, `c95bae1d1ce0`, grant phrase line 191), 0★, pushed 2026-12-15. It already boots a
QNX 8.0 image, selects reverse as the test does, blocks a late build and **names the start-up line**.

**What the engagement actually is — and it is written on the tin.** Its README states the numbers come from
**QEMU software emulation** and that there are **no real users**. **So the work is target replacement, not
invention:**

1. Swap the QEMU target for the client's real SoC + QNX BSP; keep the harness and the reporting.
2. Re-run the 200-boot budget on hardware; publish median / p99 / worst **and** the Wilson interval, exactly
   as the upstream does. **Do not drop the interval when n is small** — upstream publishes 43.9–100% at n=3
   and that honesty is the thing a regulator-facing document needs.
3. Keep the **priority** and **start-order** experiments: upstream showed the same 8 s job passes at
   priority 5 and fails at priority 40 (23 ms → 4.73 s), and that the stock start order misses 2.0 s in
   **10 of 10**. These are the two findings that make the gate name a cause instead of a symptom.
4. Wire it to CI so the gate blocks the merge, and keep the named-line output in the build log.

**Boundary, and say it in the SOW.** This is a **boot-timeline gate**, not a type approval: no photometry, no
field-of-view geometry, no durability. **It discharges none of FMVSS 111 by itself — it is the harness the
real bench goes inside.** Price it as integration plus evidence.

## P673 🆕 — The R46 field-of-view equivalence pack *(new, pase 52 — EMEA, and there is NO on-function base: price it as BUILD)*

**Who buys it.** A bus, coach or truck operator or a mirror/camera supplier replacing Class II/IV mirrors
with a camera monitor system in Europe — Transport for London's own CMS specification is the public worked
example, requiring R46-compliant CMS for Class II and IV with minimum magnification **0.26 offside / 0.13
nearside**.

**The duty is an EQUIVALENCE, which is why there is nothing to fork.** R46 asks that the CMS field of vision
be **at least equivalent** to the mirror class it replaces. `ECE R46 mirror` → **0 repositories**;
`ISO 16505` → **0 repositories**. **Measured, 2026-12-23.**

**Assemble from (all byte-read, all live on two channels):**

- [`eowjd0512/fisheye-calib-adapter`](https://github.com/eowjd0512/fisheye-calib-adapter) — **MIT**
  (1,081 B, `476a1cd3caec`, `Copyright (c) 2024 Sangjun Lee, STRADVISION`), **186★**. **The camera-model
  layer**, and the best provenance on the plane: a real ADAS supplier's name on the grant.
- [`Kazuhito00/OpenCV-CameraCalibration-Example`](https://github.com/Kazuhito00/OpenCV-CameraCalibration-Example)
  — **Apache-2.0** (11,357 B, `c71d239df917`), 62★ — fisheye intrinsics reference.
- ⛔ **Do NOT take `dyfcalid/CameraCalibration`** (895★) into a paid engagement: **GPL-3.0**, byte-read
  (35,156 B, `b989a5e64fd7`). It is the layer's star leader and the one row that cannot ship. **It is also
  the file that scores `MIT` four times by substring — see `P671`.**

**Deliverable.** A **field-of-view equivalence pack**: the camera model, the driver ocular-point geometry,
the test targets, the magnification figures, and the written argument that the CMS view contains the
replaced mirror's view. ⚠️ **Quote ISO 16505's purchase as a line item — it is priced in CHF and this pass
could not obtain the figure (`G1149-4`); `iso.org` answers `connect_rejected 403`.**

## P674 🆕 — The GB 15084-2022 Class I–VI conformance matrix *(new, pase 52 — APAC, and the honest answer names a test house, not a repository)*

**Who buys it.** Anyone type-approving an indirect-vision device in China. **GB 15084-2022** — *"Motor
vehicles — Device for indirect vision — Requirement of performance and installation"* — replaced
GB 15084-2013 and has been **in force since 2023-07-01** for M, N and certain L categories, defining a CMS as
a camera-monitor combination and testing **Classes I–VI** on resolution, contrast, distortion and sharpness.

**Open supply: `GB 15084` → `TOTAL=0`.** Chinese-language shapes also zero (`环视 泊车 摄像头` 0,
`车载 环视 标定` 0); `电子外后视镜` returns 10 results of which **0 of 5 head rows** are on-function.

**Recipe, and it is deliberately not a software product.** Build the **conformance matrix** — one row per
class (I–VI) × one column per image metric — and fill it from a Chinese test house's bench, using
`fisheye-calib-adapter` (MIT) for the camera model and `MultiCamera2BEV` (Apache-2.0, 11,357 B,
`c71d239df917`) as a readable projection baseline. **The deliverable is the matrix plus the bench
protocol.** 📌 **`G1085-5` is PAID here: GB 15084 is an indirect-vision DEVICE standard and the
vendor-sourced claim that it mandates blind-spot detection is DROPPED.** ⛔ **Gitee was not censused (6th
consecutive pass): the zero above is a GitHub zero, not a world zero, and must be quoted that way.**

## P675 🆕 — The CONTRAN 759 route decision *(new, pase 52 — LATAM, and recommending the CHEAPER option IS the product)*

**Who buys it.** An OEM or importer selling into Brazil before **1 January 2027**, when
**CONTRAN Resolução 759/2018** requires a rear **detection or monitoring** system on all covered new cars
(already mandatory for **new projects since January 2025**; off-road, special and military-use exempt).

**The thing nobody tells them.** 🔴 **The duty is technology-neutral — a rear sensor with an audible alert
discharges it. No camera is required.** So the first question is not "which camera" but **"camera or
sensor?"**, and for most price-sensitive segments the answer is the sensor.

**Recipe.**

1. **Classify the fleet** against 759/2018's scope: covered models, models continuing in production, and the
   exempt categories. ⚠️ Secondary sources only (Terra, AutoMais, LegisWeb) — **the official text is
   unreadable from here (`G1149-2`); confirm against the Diário Oficial before any purchase decision.**
2. **Price both routes per unit** — ultrasonic sensor + chime, versus camera + display + the software to
   drive it. Carry the camera route's *extra* obligations, since a camera in Brazil buys nothing extra under
   759 that a sensor does not.
3. **Recommend, in writing, and name what the choice forecloses:** a sensor satisfies Brazil and gives the
   client **nothing** reusable for FMVSS 111 or R46; a camera costs more and **does** carry over. **That
   carry-over is the only honest argument for the camera, and it is a portfolio argument, not a compliance
   one.**
4. **Do not call any of it conformity.** The duty is stated as a function; the evidence is a declaration
   against a resolution this session could not read.

📌 **The sellable artefact is a two-page decision memo, not a vision stack**, and a studio that leads with
camera conformance here loses to a beeper. 🥇 **This is the second LATAM pattern in this KB where refusing
to sell the technical option is the value** (compare `P65`, `P1148-5`), **and the first where the cheaper
option fully discharges the duty.**

**Boundary, unchanged across `P671`–`P675` and consistent with pase 19 and every pass since:**
**the agent computes, assembles and recommends; the accountable human issues.**

## P666 🆕 — The licence-path glob and the disagreement rule *(new, pase 51 — fleet-wide, and it is a correction to this KB's own instrument)*

**The defect.** `pase 49` fixed the licence **adjudicator** (read the **title line**, because a licence
body names its neighbours) and left the **path enumeration** at six conventional names. Measured this
pass over 14 repositories: **3 disagreements with `gh api search/repositories` (21.4 %), and all 3 were
REAL grants** — `Beldugan/car2026-constanta-rde` MIT at **`LICENSE-CODE.txt`**, `cedricp/ddt4all`
GPL-3.0 at **`license.txt`** (lowercase *with* an extension), `uholeschak/ediabaslib` GPL-3.0 at
**`license.md`**. All three errors ran toward **discarding a usable asset**, the same direction as every
licence error in this KB since `§592.1`. 🥇 **The third was found by this gate, after a hand-chosen
16-path probe had been written up as unresolved — which is the argument for the glob in one event.**

**The recipe, and it is twenty lines of shell.**

1. Probe a **wide, case-varied, extension-varied** set: `LICENSE*`, `licence*`, `LICENCE*`, `COPYING*`,
   `LICENSE-CODE.txt`, `LICENSE-MIT`, `MIT-LICENSE`, `gpl-3.0.txt`, each against the **real default
   branch** from `git ls-remote --symref` (never an assumed `main`).
2. Adjudicate the first hit by its **title line** (`P656`).
3. **Compare with the API record and treat a mismatch as a signal to probe further, not as a contest.**
   API names a grant + no file ⇒ keep probing, then declare `unresolved` if still nothing.
   File found + API says `NONE` ⇒ trust the file.
4. If the README names a **second** grant for a different artefact class (data vs code), record a
   `P657` two-grant row rather than one licence.

**Wired in:** `compose/code/p1148-path-gate/auditoria.sh`, gate 8. It ran before this pass's commit and
printed its disagreements, which are declared in `§608` and `G1148-6`. 🔧 **Every industry in the fleet
that byte-reads licences should adopt gate 8; the defect is in the method, not in automotive.**

## P667 🆕 — The instrument-OBJECT check *(new, pase 51 — six lines on top of `P663`, and it is the sellable form of `N455`)*

`P663` (pase 50) asks whether the document a client cites **contains** the duty. **This pass found the
next question: what KIND OF THING does the duty regulate?** On one plane, under one popular name
("on-board diagnostics"), four regions regulate four different objects:

| Object | Instrument | What an engagement must deliver |
| --- | --- | --- |
| A **flag** | 13 CCR 1968.2 (NA, 1996 MY) | Malfunction detection + telltale; **no emission figure at all** |
| A **number** | Impl. Reg. (EU) 2025/1707 (EMEA, 29 Nov 2026) | Quantified exceedance at **≥ 2.5 ×** the limit, warning at **1,400 km**, inducement past **2,400 km** |
| A **stream** | GB 17691-2018 Annex Q + HJ 1239 (APAC, 2018) | TCP endpoint, **≤ 10 s** data stream, **≥ 1/24 h** OBD, four-tier platform |
| A **forward reference** | CONAMA 492/2018 → *OBD Br3*, unissued (LATAM) | **Nothing yet** — conformity to CONAMA 418/2009 (OBD Br2) until it is written |

**Deliverable:** a two-page opinion per market stating the object, the instrument, the date, and what the
client's existing compliance does and does not discharge. 🔧 **Price it as an assessment. It is the
cheapest artefact in this KB and it is the one that stops a mis-sold conformity programme.**

## P668 🆕 — The HJ 1239 conformance bench *(new, pase 51 — APAC, and the ONLY region on this plane where a studio starts from open code)*

**Stack, all URL-probed and licence byte-read this pass:**
`darkinno-tech/hj1239-go-sdk` (**MIT**, both protocol sides of HJ 1239.3-2021) as the codec ·
`xiaowu-iot/wusim` (**Apache-2.0**, pushed 2026-12-17) as the device simulator and throwaway platform
(`wusim-core platform --port 7808`) · `xiaowu-iot/iot-protocols` (**Apache-2.0**) for `JT/T 808` and
`JT/T 1078` when the same terminal carries them · `gaochundong/gbprotocol` (**MIT**, 67★) as the
**standards map only** — 🔴 **its README disclaims practical significance, so it documents, it does not
implement** (`§609`).

**Wiring.** `hj1239-go-sdk` encodes a terminal-side packet → `wusim`'s built-in platform receives it →
assert field-by-field against **HJ 1239.3-2021 §4** → flip to platform-side (**§5**) and replay toward
the client's enterprise platform. **The gap to build is the enterprise platform itself**: ingest,
retention, the 10-second cadence, the 24-hour OBD cadence, and the national-platform forwarding contract.
⚠️ **`wusim` marks `HJ 1239` at `v0.3` and the library it delegates to carries `HJ 212`, not `HJ 1239` —
so the simulator is a bench, not yet a conformance tool. Say that in the SOW.**
🔵 **Licence posture: MIT + Apache-2.0 throughout. This is quotable as build-on-open-source.**

## P669 🆕 — The Euro 7 OBM counter twin *(new, pase 51 — EMEA, and there is NO base layer: price it as BUILD)*

**The duty.** Impl. Reg. (EU) **2025/1707**, in force for new M1/N1 types since **29 Nov 2026**. The
regulated object is **accumulated STATE**, not a measurement: `Error` status at **≥ 2.5 ×** the limit, a
persistent warning at **1,400 km** of the warning-distance counter, **inducement** on the next trip past
**2,400 km**. ⚠️ All three figures are **secondary** in this KB (`G1148-2`) — confirm against the Official
Journal before contracting.

**Why there is nothing to start from.** Zero repositories implement it; the single repository that names
Euro 7 is unlicensed and 0★; the regulator's own simulator (`JRCSTU/CO2MPAS-TA`, **EUPL-1.1**) is
reciprocal, unpushed since 2023 and **lost two stars** in the month the regulation applied.

**What to build:** a **counter twin** — a service that mirrors the vehicle's OBM counters off-board from
whatever the ECU exposes, reconstructs warning and inducement state, and produces the evidence pack a
type-approval or a fleet audit asks for. Calibrate it against a real dataset:
`Beldugan/car2026-constanta-rde` (**MIT** code, **CC BY 4.0** data, 1 Hz RDE traces, Willans chain,
SUMO/HBEFA4 scenarios) is the only permissive model-grade asset on the layer. 🔴 **Keep the EUPL tools
behind a process boundary; keep the 28 %/75 % sensor-tolerance figure in the risk section, because the
trigger is 2.5 × and the instrument's own spread reaches 0.75 ×.**

## P670 🆕 — The OBD Br3 watching brief *(new, pase 51 — LATAM, and refusing to call it conformity IS the product)*

**CONAMA 492/2018** requires IBAMA to publish **OBD Br3** and provides that, until it exists, **L7/L8
vehicles meet OBD Br2 (CONAMA 418/2009)**. So the newest Brazilian emission phase is monitored to a
seventeen-year-old specification **by the text of the instrument itself** (`N460`). ⚠️ **L8's start date
conflicts across three sources** (1 Jan 2024 · Jan 2025 in stages to 2031 · a 2019/2031 phase-in);
agreed figures are **2 × the laboratory limit in 2025–2026** and **1.5 × from 2027**.

**Deliverable, in two parts.** (1) An **OBD Br2 fallback inventory**: what the client's current fleet
already satisfies under CONAMA 418/2009, built on the permissive diagnostics layer. (2) A **watching
brief** on the IBAMA publication, with the delta analysis pre-agreed so the client can act the week it
appears. 🔴 **Explicitly NOT a conformity claim — the conformity target does not exist.** 🔧 **A vendor
selling "OBD Br3 readiness" in 2026 is selling readiness for an unwritten document, and saying so is
worth more to the client than the roadmap. `PROCONVE` as a search token is unusable (`#386`): it is a
prefix of `PROCONVErt` and returns video decoders.**

## P661 🆕 — The VSS L-category overlay *(new, pase 50 — the cheapest platform gap this KB has mapped, and it is specification work)*

**The gap.** Every vehicle-signal asset this KB has banked over 39 passes — COVESA **VSS**, uProtocol,
the SOAFEE/Autoware stack — is specified against **M and N** categories. There is **no two-wheeler
branch**. Meanwhile the duty exists in EMEA (168/2013 Annex VIII) and APAC (Thailand Jan 2026, India
> 125 cc) and needs a tiny, well-defined signal set.

**The recipe.**
1. Fork **`COVESA/vehicle_signal_specification`** (**Apache-2.0** — re-adjudicated by title line at
   `pase 49` after a first-hit ladder misread it as copyleft; see `P656`).
2. Add a `Vehicle.Powertrain`-sibling branch for L-category with the signals the duty actually consumes:
   wheel-speed **pair**, `ABS.IsActive`, `ABS.IsFault`, `CBS.LinkageState`, `LeanAngle`, and the
   `L3e-A1 | A2 | A3 | AxE | AxT` **sub-class** as a typed enum — because the sub-class is what decides
   whether ABS or CBS discharges the duty.
3. Feed it from **`blalor/ktm-can`** (CAN decode) — 🔴 **ungranted, so VENDOR IT AS REFERENCE ONLY and
   re-implement the decode**; or from `Gnzlt/ESP32-S3-Touch-OBD2` (**MIT**, 1,073 B `b1cc656bc33c`) where
   the bike answers OBD2.
4. Surface through **`vehicle-platform/vehicle-mcp`** (**MIT**) — the KB already records it as
   *"originally aimed at motorcycle projects"*, which makes it the one banked agent asset that was built
   for this class and then shelved by our own M/N scoping.

**Why it sells.** It is the only deliverable on this plane that **both** the EMEA and APAC duties consume
unchanged, it is blocked by no licence, and it is a specification rather than a product.
🔴 **What it is NOT: it is not a compliance artefact.** Annex VIII binds the manufacturer at type
approval; a signal overlay is instrumentation. **Say so in the proposal.**

## P662 🆕 — The title-line licence gate, extended to catch UNEXECUTED grants *(new, pase 50 — six lines on top of `P656`)*

`pase 49`'s `P656` adjudicates a licence by its file's **title line**, which fixed four errors running
permissive→copyleft. **`N446` shows the gate must also run the other way.** Add one test:

```sh
# after fetching LICENSE from raw.githubusercontent.com:
head -c 400 LICENSE | grep -qE '\{\{[^}]+\}\}|<YEAR>|<OWNER>|\[yyyy\]|\[name of copyright owner\]' \
  && echo "UNEXECUTED-TEMPLATE: grant names no grantor — treat as NO GRANT, not as MIT"
```

**Why.** `Akshayykadam/RideConnect-iOS` carries the complete MIT body and GitHub reports `MIT`, but its
title line is `Copyright (c) {{ year }} {{ organization }}`. A ladder grepping for `MIT` anywhere returns
MIT. **The placeholder set above also covers the stock Apache-2.0 appendix (`[yyyy]`,
`[name of copyright owner]`) and the BSD `<YEAR>`/`<OWNER>` forms**, so the same six lines catch the
whole family. 🔧 **Run it on intake, before the row is written — a template licence becomes wrong data
the moment it is compiled into an entity.**

## P663 🆕 — The instrument-subject check: does the document the client cites actually contain the duty? *(new, pase 50 — the sellable form of `N445`)*

**One page, delivered before any engineering.** For a named compliance claim, resolve three questions in
order and publish the answer with the instrument number attached:

| Question | On this plane, the answer |
| --- | --- |
| 1. Which instrument sets the **performance** of the function? | UN **R78** / UN **GTR No. 3** / **FMVSS 122** |
| 2. Which instrument requires the function to be **fitted**? | Reg. (EU) **168/2013 Annex VIII** · BR **CONTRAN 915/2022** · TH (new models Jan 2026) · **IN: draft only — `G.S.R. 1043(E)` now points at 1 Apr 2028** |
| 3. Are 1 and 2 **the same instrument**? | 🔴 **No, in all four regions.** In NA, instrument 2 **does not exist** |

📌 **The deliverable is the table, and its value is entirely in row 3.** A supplier certified to UN R78
has satisfied the document everyone cites and may have fitted no ABS at all. 🔧 **Price it as a 1–2 week
regulatory-readiness opinion, not a build — and note that it generalises: run the same three rows against
R155/R156, R157 or Euro 7 before accepting any client's "we comply with X".**

## P664 🆕 — The adoptability-inverted shortlist *(new, pase 50 — and it is a SORT ORDER, not a tool)*

On Layer AW, **the four repositories with no licence file hold 327 of 488 stars (67.0 %) and 419 of 455
forks (92.1 %)**, and the top two rows by stars (`EBiCS/EBiCS_Firmware` ★232/401f,
`blalor/ktm-can` ★78/11f) are **both ungranted**. The permissive population tops out at **★57**.

**The pattern: on a hobbyist layer, sorting by stars sorts by legal unusability.** So invert the
shortlist — filter on the grant **first**, rank second:

```sh
gh api -X GET search/repositories -f q="<token>" -f sort=stars -f per_page=30 \
  --jq '.items[] | [.full_name, (.license.spdx_id // "NONE")] | @tsv' \
| while IFS=$'\t' read -r repo spdx; do
    br=$(git ls-remote --symref "https://github.com/$repo" HEAD | awk '/^ref:/{sub("refs/heads/","",$2);print $2}')
    for p in LICENSE LICENSE.md LICENSE.txt COPYING; do
      curl -sf "https://raw.githubusercontent.com/$repo/$br/$p" -o /tmp/l && \
        echo "$repo  $(head -c 60 /tmp/l | head -1)" && break
    done
  done
```

🔴 **Note what this does NOT do: it does not ask `github.com` whether the repo exists.** `curl -sI`
against `github.com` returned **403 for 11 real names and for an invented control** in this session —
it cannot tell a live repository from a fabricated one. **Liveness is `git ls-remote`; the grant is
`raw.githubusercontent.com`; the metadata field is a hint and nothing more.**

## P665 🆕 — The L-category engagement, priced by region *(new, pase 50 — four regions, four different sales motions, and one of them is "do not build")*

| Region | What binds | The engagement |
| --- | --- | --- |
| **EMEA** | 168/2013 Annex VIII, in force; **L3e-A1 carved out and the Commission said Apr 2026 a revision is unlikely** | 🔧 **Type-approval documentation + the `P661` overlay.** 🔴 **Do NOT sell a CBS→ABS upgrade story: its regulatory tailwind has been explicitly declared stable** |
| **APAC** | 🟢 **TH: new models from Jan 2026** (ABS > 125 cc, ABS-or-CBS below). **IN: > 125 cc today; all-L2 now drafted for 1 Apr 2028** | 🔧 **Two deliverables, not one: a Thai conformity package that is live NOW, and an Indian readiness opinion with a 2028 horizon. Quote them separately — the Jan-2026 Indian date is not in force** |
| **LATAM** | **CONTRAN 915/2022**, in force since 1 Apr 2022, **ABS and/or CBS** | 🔧 **The "and/or" is the whole engagement: CBS discharges the duty, so the question is a product decision, not a compliance one.** Strongest documentation-attributed open supply on the plane is here (`revscope`, Colombia) |
| **North America** | 🔴 **Nothing.** FMVSS 122 regulates ABS only *if fitted*; IIHS petitioned and NHTSA *"has not yet determined what action we might take"* | 🔧 **Sell the instrument-subject opinion (`P663`) and nothing else. There is no duty to build against, and a vendor who implies there is, is wrong** |

## P656 🆕 — The licence TITLE-LINE adjudicator *(new, pase 49 — fleet-wide, and it is thirty lines of shell)*

**Problem it solves.** `49-L1`: a body-grep for a licence name reads MPL-2.0 §1.12's "Secondary License"
clause or GPL-3.0 §13's Affero reference and reports the **neighbour** as the **grant**. Measured cost on
this shelf: **4 wrong rows out of 16, all biased toward discarding a usable asset.**

**Wire it together.**
1. **Liveness** — `git ls-remote "https://github.com/$R" HEAD`; `rc 0` + SHA = resolvable, `rc 128` = dead.
   ⚠️ Resolvable ≠ maintained (`49-L4`): take `pushed_at` from `search/repositories`.
2. **Fetch the grant** — try **both** branches × **six** paths, **including lowercase**:
   `main|master` × `LICENSE|LICENSE.md|LICENSE.txt|license.txt|COPYING|COPYING.txt`.
   *Skipping `license.txt` is what made `frappe/erpnext` look unlicensed.*
3. **Adjudicate on the TITLE, not the body** —
   `grep -m1 -iE '^[[:space:]]*(GNU )?(AFFERO |LESSER )?(GENERAL PUBLIC LICENSE|Apache License|MIT License|Mozilla Public License|Eclipse Public License)'`
4. **Report every family the body NAMES**, as a separate column. A row whose title is MPL-2.0 and whose
   body names AGPL is **correct and explainable**; a row with two *titles* is a genuine dual grant.
5. **Control row, every run** — probe one invented repo. If it comes back anything but dead, the
   instrument is blind and the whole census is void (`§590`).

**Reusable as-is:** `scratchpad/probe3.sh` in this pass. **Do not** substitute
`gh api repos/{owner}/{repo}` — it returns an identical 403 for real and invented repositories.

## P657 🆕 — The two-grant dataset row *(new, pase 49 — fleet-wide, and it is a COLUMN, not a lookup)*

**Problem.** `49-L3`: `nuscenes-devkit` and `waymo-open-dataset` are **Apache-2.0 code wrapping
non-permissive data**. One licence column makes every such row wrong.

**Recipe.** Split the column: **`code_licence`** (title-read from the repo) and **`data_terms`** (read
from the dataset's own terms page, which is *not* in the repo). Gate on `data_terms` for anything that
touches a client deliverable; gate on `code_licence` only for the tooling. **Concretely:** fork
`nuscenes-devkit` (Apache-2.0) freely, ship the tooling, and **re-license nothing** — then source the
actual frames from a commercially-cleared dataset or from **CARLA (MIT)** synthetic capture. **The devkit
is the reusable asset; the data almost never is.**

## P658 🆕 — The agentic dealer-commerce spike *(new, pase 49 — North America first, and the base layer does NOT exist)*

**Problem.** `N442`: there is **no open DMS at any licence**, and the only MIT business base is a CRM.
A dealer engagement therefore has nothing to configure.

**Wire it together.**
1. **Contract layer** — [`auto-agent-protocol`](https://github.com/auto-agent-protocol/auto-agent-protocol)
   (**Apache-2.0**, `d7c8e62`): take its **dealer discovery, inventory, evidence, pricing and consented
   inquiry** shapes as the integration schema. ⚠️ ★115, pushed 2026-12-14 — **implement the spec, do not
   deploy the repo.**
2. **Record layer** — [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) (**MIT**, `d8f5615`):
   the only permissive base; customer and deal records live here.
3. **Back office** — [`odoo/odoo`](https://github.com/odoo/odoo) (**LGPL-3.0**, `cb390c0`) for parts,
   inventory and repair orders. 🟢 **LGPL is library-level: your modules stay proprietary** — the fact
   this KB's old body-grep hid by calling Odoo "AGPL".
4. **Agent layer** — MCP tools over 1–3, with **consent** modelled as a first-class object because the
   protocol already names it.

**Why it holds:** every grant is **MIT or LGPL or Apache-2.0** and each was title-read this pass.
**What to quote:** build, not configure (`N442`).

## P659 🆕 — The EMEA 2028 AI-Act readiness engagement on an MPL-2.0 substrate *(new, pase 49 — EMEA, and the deadline is the product)*

**Problem.** `N443`: there is **no 2026 cliff edge**. The EU AI Act's **high-risk obligations for AI in
vehicles bite in 2028**, and CLEPA is arguing against duplicating type-approval. Selling "comply now" is
selling a date that does not exist; selling **2028 readiness** is selling the real one.

**Wire it together.**
1. **Signal model** — [`COVESA/vehicle_signal_specification`](https://github.com/COVESA/vehicle_signal_specification)
   (**MPL-2.0**, `8967129`) + [`vss-tools`](https://github.com/COVESA/vss-tools) (**MPL-2.0**) to generate
   the signal contract the documentation will have to reference.
2. **In-vehicle plumbing** — [`kuksa-databroker`](https://github.com/eclipse-kuksa/kuksa-databroker) +
   [`kuksa-can-provider`](https://github.com/eclipse-kuksa/kuksa-can-provider) (**Apache-2.0**), fed from
   [`commaai/opendbc`](https://github.com/commaai/opendbc) (**MIT**) message definitions.
3. **Scenario evidence** — [`esmini`](https://github.com/esmini/esmini) (**MPL-2.0**, ASAM OpenSCENARIO) +
   [`carla`](https://github.com/carla-simulator/carla) (**MIT**) to produce the scenario runs the
   high-risk documentation will cite.
4. **Reciprocity discipline** — MPL-2.0 is **per-file**: keep edits to VSS/esmini files in a **separate,
   publishable directory** from client code, and the obligation never touches the deliverable.

🟢 **The whole chain is MIT + Apache-2.0 + MPL-2.0 — permissive or per-file, never viral.** 🔴 **Three of
these rows were sitting in this KB labelled AGPL until this pass** (`§592.1`).

## P660 🆕 — The "is this row even automotive?" gate *(new, pase 49 — fleet-wide, and it costs one API field)*

**Problem.** `49-L5`: head-row precision **collapses on marketing vocabulary**. `ADAS open source`
returned the **Cardano wallet** at ★1 243; `software defined vehicle` returned a repo named **`-L-`**;
`automotive AI agent` returned a **generic on-device agent framework** at ★967. Three of this pass's
seven head rows would have entered a table as "top automotive AI repos".

**Recipe — run before any row is written.**
1. **Pull the `description` field**, not just the name: `--jq '.items[] | .full_name + " :: " + .description'`.
2. **Reject on the description**, not the token. If the description names no vehicle, no ECU, no CAN, no
   driving task and no dealer process, **it is not an automotive row** however it ranked.
3. **Prefer artefact tokens over category tokens.** `vehicle signal specification` → **28 hits, 1/1
   precision**. `ADAS open source` → **108 hits, 0/1**. **Specification and protocol names discriminate;
   industry nouns do not.**
4. **Descend the head.** `automotive AI agent` row 1 was noise and **rows 2–3 were real**
   (`ThinkOffApp/CarWatch`, `auto-agent-protocol`). **Reading only the head row loses the real finds.**
5. **Publish the rejects with their reason** — the refused table in `agents/top.md` this pass is the
   template. A reject with a stated cause is reusable; a silently dropped row gets re-found next pass.


## P651 🆕 — The EN 50436-7 type-approval documentation package *(new, pase 48 — EMEA, and it is the entire European duty)*

**Who buys it:** Homologation / type-approval, at an OEM or a body builder placing M or N vehicles on the
EU market. **Not** Product, **not** the AI practice. **Duration:** 2–4 weeks. **Why it exists:** Delegated
Reg. (EU) 2021/1243 compels a wiring provision plus a document, and nothing else — `§585`, `N425`.

**Step 0, and it decides the whole engagement — ask which EDITION the approval was granted against.**
EN 50436-7:**2016** is the edition the regulation names and it is **withdrawn from 1 Aug 2024**; the
current edition is EN 50436-7:**2024**, whose scope *"does not cover the installation of the alcohol
interlock during the production of the vehicle"* (`N426`). Get this wrong and the deliverable is
unusable.

**Wire it together:**
1. **Buy the standard.** €12–16 from a national body (EVS, Slovak office) or 433 SEK (SIS) for the older
   national editions; the 2024 edition's price was not published in any reachable source (`N427`).
   ⚠️ Nobody on this engagement may work from the text second-hand.
2. **Pick the Annex C option** — **3a, 3b or 3c** — the regulation requires *at least one*. The choice is
   an electrical-architecture decision, not a documentation one; make it with the harness team.
3. **Generate the installation document per vehicle variant.** There is **no open generator**: `EN 50436`
   returns exactly **one** GitHub repository and it is a student robot car doing drowsiness detection.
   This is a template-and-data job, not a build.
4. **Discharge the publication duty.** The facilitation information must be accessible under **Annex X of
   Reg. (EU) 2018/858** — i.e. through the client's existing RMI portal, which this KB measured in
   `pase 37`. Reuse that integration; do not build a second portal.

**What NOT to sell with it:** driver monitoring, impairment AI, or any detection function. The duty asks
for none of them, and offering them invites a scope argument the client will lose with their own
homologation department.

## P652 🆕 — The fleet alcohol-check compliance record *(new, pase 48 — APAC first, and it is the plane's only ordinary software product)*

**Who buys it:** a commercial fleet operator in **Japan**, where the obligation binds the **employer**, not
the vehicle — operator breath checks since **2011** (green plates), extended **2022** to certain
white-plate business fleets (`N428`, `§586`). A University of Tsukuba study found the checks had limited
effect *"without proper implementation"*, which is the gap this pattern fills. **Duration:** 6–10 weeks.

**Base:** [`traccar/traccar`](https://github.com/traccar/traccar) — **Apache-2.0, 11,358 B `cfc7749b96f6`**
(`master`), **8,357★**, Java, pushed **2026-12-17**. Permissive, so Globant may host it for the client.
🔴 **Do not use [`fleetbase/fleetbase`](https://github.com/fleetbase/fleetbase)** for a hosted offering:
**AGPL-3.0, 34,353 B `cf968c541adc`**, which reaches network use.

**Wire it together:**
1. **Treat the tester reading as a device message.** The JVCKenwood trial that began **1 Dec 2026** with
   Daiichi Koutsu Sangyo pipes a **CAX-AD300** tester through an app on the drivers' **existing work
   tablets**; model that as a Traccar position/event with an attribute, not as a new subsystem.
2. **Bind reading → driver → shift → vehicle.** The compliance artefact is the *linkage*, not the number.
   This is where "proper implementation" fails in practice.
3. **Emit the operator's evidence pack** on the regulator's cadence, with the tester's own calibration
   validity attached to every reading. Borrow the calibration-validity model from `P653`.
4. **Agent layer, and keep it small:** a retrieval agent over the evidence pack that answers *"show me
   every unchecked shift start last month"*. Compose it, do not build a platform.

**Do not** promise interlock integration: the Japanese instrument is a **trial**, not a rule, and
`sensors_served = 1` on every board-backed row this KB has read (`N431`).

## P653 🆕 — The enforcement evidence chain *(new, pase 48 — LATAM, and it is the only item on this plane with a date already past)*

**Who buys it:** a Brazilian enforcement agency (PRF or a state DETRAN). **Why now:** CONTRAN Res.
**1.031/2026** has been in force since **18 Aug 2026** — the obligation is not forecast, it is late
(`§586`, LATAM block). **Duration:** 8–12 weeks. ⚠️ All regulatory facts secondary (`G1091-1`).

**Wire it together:**
1. **Model the etilômetro as a metrologically-bounded instrument**, not a sensor: every reading carries
   its calibration certificate, validity window and verification history, and a reading outside its
   window is **inadmissible**, not merely flagged.
2. **Implement the roadside pre-test as a distinct legal event** from the evidential test. Res. 1.031/2026
   permits applying the procedure to a driver showing **no apparent signs**, so the pre-test has its own
   record, consent state and chain of custody.
3. **Encode the two-sign criterion as a structured observation**, not free text. The resolution requires
   **at least two** signs that together prove impaired psychomotor capacity; a form that cannot count to
   two produces notices that fail in court.
4. **Generate the art. 165 CTB notice** from the record, and keep the drogômetro path separate and
   optional — the PRF is reported as **not** running those devices continuously across its fleet.
5. **Reuse `P652`'s plumbing.** Same calibration model, same linkage model, different buyer. Quote it as
   one asset sold twice (the `P34`/`P35` move from the third pass).

## P654 🆕 — The mid-drive intervention safety argument *(new, pase 48 — North America, and it is the question NHTSA itself calls unsolved)*

**Who buys it:** an OEM safety or homologation function in the US. **Why it exists:** IIJA **§ 24220** is a
statute with **no rule**, its deadline missed on **15 Nov 2024**, and NHTSA's **Feb 2026 Report to
Congress** says no commercially available system detects alcohol impairment passively and accurately
enough (`N429`). **There is nothing to build against — so sell the argument, not the system.**
**Duration:** 3–5 weeks, deliverable is a document.

**The actual technical question:** what is the vehicle *permitted to do* when it concludes mid-drive that
the driver is impaired at 90 km/h? Exactly one open repository takes a position:
[`Candycran/passive-alcohol-drivetrain-control`](https://github.com/Candycran/passive-alcohol-drivetrain-control)
— two signals in the breathing zone (alcohol vapour **+ CO₂ exhaled-breath confirmation**), no deliberate
test, *"progressively reduces drivetrain command until vehicle speed reaches zero"*, then an **EEPROM
lockout**, with the electrical system kept powered throughout. 🔴 **It has NO LICENCE FILE** (five
filenames probed on `main`) and is **simulation only** (Arduino Uno + MATLAB/Simulink).
🔧 **Read it as a design reference; ship nothing from it.** The second reference is
[`danielmarchis/AlcoLock`](https://github.com/danielmarchis/AlcoLock) (**MIT 1,076 B `0e08257ea07c`**),
whose **two-minute pull-over countdown** is the same question answered differently — **and that one you
may ship.**

**Deliverable:** a comparison of intervention policies (immediate inhibit · graduated derate · countdown ·
alert-only) against the ANPRM's own false-positive discussion, with the failure mode of each stated. This
is what an OEM needs on the shelf if an NPRM lands in 2027.

## P655 🆕 — The licence-scope-appendix gate *(new, pase 48 — fleet-wide, and it is twenty lines of code)*

**Why it exists:** `farzadnadiri/DriverStateNet` carries a **1,402 B** file whose MIT grant, conditions and
warranty are **all three canonical**, followed by an appendix naming what the licence **does not cover** —
and **GitHub's API labels the repository `NOASSERTION`** (`N432`). Every KB in this fleet that reads
`license.spdx_id` would have discarded a cleanly-granted, permissively-licensed repository; every KB that
reads only the first 1,086 bytes would have missed the carve-out.

**The gate, in order:**
1. **Byte-read the licence file** and record **length + digest** on the row. Never the badge.
2. **Do not reject a file for being long.** This KB's MIT band (**1,024–1,086 B**) detects a *sub-1 kB
   pointer*; three of ten MIT files read in `pase 48` exceeded the upper bound and **all three were
   canonical**, because the copyright line is variable-length.
3. **Split the file at the first horizontal rule** (`---`) or the first heading after the warranty
   paragraph. Everything above is the grant; **everything below is scope**.
4. **Parse the scope half for carve-out nouns** — `dataset`, `data`, `weights`, `model`, `pipeline`,
   `vendored`, `submodule`, `trademark`. A hit means **the repository has a second licence surface** and
   the row must carry a separate data verdict.
5. **Then read `data/README.md`, `DATA.md` or `datasets/`** — in `DriverStateNet` that file is where the
   real constraint lives: TRI's pipeline *"vendored … with no LICENSE file, so its terms for
   redistribution aren't established"*.
6. **Report two verdicts per row, never one:** `code_licence` and `data_terms`. On this plane the first was
   MIT in 10 of 10 readable cases and the second was **ungranted in every case where it existed** (`N433`).

**Cost:** about twenty lines around an existing licence reader. **Value:** it is the only gate in this KB
that would have caught both of this plane's real restrictions, and neither of them is a licence.

## 🧒 New on 2026-12-18 (thirty-seventh pass, pase 47 / `p1090`) — **`P646`–`P650`**, the rated child-presence-detection plane (**the first set of recipes in this KB whose step 0 is "ask which RATING the client is chasing", because the plane has no deadline at all — three regions run a voluntary score and the fourth has a statute with no rule**)

> Every repository named below was resolved with `git ls-remote` **by exit code, no pipe**, and every
> licence **byte-read** from `raw.githubusercontent.com` on 2026-12-18, with `default_branch` taken from
> `search/repositories` (`§577`). Known-false control in the same session minute: `rc=128`.

## P646 🆕 — The COVESA child-presence signal overlay *(new, pase 47 — EMEA first, and it is the plane's whole opening)*

**The gap, measured:** six signals that an OEM-grade CPD HMI demonstrably needs are **not in VSS**.
`org:COVESA ChildPresenceDetection` = **0 code hits**; `spec/Cabin/ChildPresenceDetection.vspec` = **404**.

**Wiring:**

| Step | Component | Licence (byte-read) | What it does here |
|---|---|---|---|
| 1 | [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) (`master`) | spec | Author `spec/Cabin/ChildPresenceDetection.vspec` with the six signals observed in the field: `SystemStatus`, `IsCPDSystemActive`, `NotificationTime`, `DelayNotification`, `IsDeveloperOptionActive`, `UWBBreathing` |
| 2 | [COVESA/vss-tools](https://github.com/COVESA/vss-tools) (`master`) | **MPL-2.0** (16,725 B) | Compile the overlay; MPL-2.0 is file-level copyleft, so the **overlay itself stays yours** |
| 3 | [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **Apache-2.0** (11,357 B) | Serve the compiled tree in-vehicle; proves the overlay works end-to-end |
| 4 | [mobility-lab-vsb/sdv-ivi-cpd-app](https://github.com/mobility-lab-vsb/sdv-ivi-cpd-app) | 🔴 **GPL-3.0** (35,149 B) | **READ ONLY — never fork.** Use it as the conformance *witness* that the six signals are sufficient for a real HMI |
| 5 | COVESA contribution process | — | Submit upstream; the client becomes the named reference implementer |

🔧 **The GPL boundary is the point of the recipe.** Step 4 is where a team would instinctively start, and
starting there puts GPL-3.0 on the HMI. **Observing a GPL program's signal interface is not deriving from
it; copying its code is.** Keep the inspection and discard the source.

⚠️ **Assumptions stated:** COVESA may adopt a different shape, in which case the overlay must be migrated;
there is no revenue in the quarter the work lands; the client must accept being named upstream. **Sell it
as a door and price the conformance work behind it separately.**

## P647 🆕 — The regional sensing adapter *(new, pase 47 — all four regions, and it is the BOM decision)*

**Why it exists:** `N416`. Euro NCAP accepts **only direct sensing**; C-NCAP 2024 **rewards indirect**;
Latin NCAP's method is **not established**; NA has no method. The same feature needs different hardware
per market.

**Wiring:**

1. **Feature logic, once, hardware-blind.** Copy the discipline from
   [Bare-Metal-Mafia](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Bare-Metal-Mafia)
   (**Apache-2.0**, 11,357 B): inside the decision loop, **forbid CAN, GPIO, serial, UDS, DoIP, ECU DIDs,
   SOME/IP and device paths**; permit only uProtocol pub/sub on VSS topics and uProtocol RPC to an
   actuation adapter. *Its own README states the test: if swapping a sensor forces a change to
   `guardian.rs`, the design is wrong.*
2. **EMEA adapter — direct sensing, 60 GHz.**
   [Infineon/micropython-radar-bgt60](https://github.com/Infineon/micropython-radar-bgt60) or
   [Infineon/arduino-xensiv-radar-sensor-bgt60tr13](https://github.com/Infineon/arduino-xensiv-radar-sensor-bgt60tr13)
   (**MIT**, 1,080 B, byte-identical licences) for BGT60TR13C; or
   [thedevleon/bgt60trxx-rs](https://github.com/thedevleon/bgt60trxx-rs) (**MIT**, 1,061 B) when the
   target is Rust and `no_std` — `platforms_served` **6/2**, the only row that spans a sensor family.
   🔴 **Do not use [Infineon/radar-bgt60](https://github.com/Infineon/radar-bgt60) (BGT60LTR11AIP): it is
   presence/motion only and cannot produce the respiration evidence Euro NCAP's direct-sensing definition
   requires.**
3. **APAC adapter — indirect sensing permitted.** Fuse restraint, seat and door signals through the same
   VSS topics. **No radar BOM cost**, and it still scores under C-NCAP 2024 ⚠️ relayed.
4. **Vital-sign extraction, shared.** [KylinC/mmVital-Signs](https://github.com/KylinC/mmVital-Signs)
   (**Apache-2.0**, ★245) for the TI path, [zainamir-98/bioradar](https://github.com/zainamir-98/bioradar)
   (**MIT**) for the Acconeer path. ⚠️ `mmVital-Signs` has **no push since 2023-05-11** — treat as a
   reference algorithm to port, not a maintained dependency.
5. **Validation data.** [Rc-W024/VS_DATASET](https://github.com/Rc-W024/VS_DATASET) (**MIT**, 120 GHz) and
   [phish-tech/mmWave-Heartbeat-Dataset-Preprocessing-Toolbox-](https://github.com/phish-tech/mmWave-Heartbeat-Dataset-Preprocessing-Toolbox-)
   (**MIT**, raw 77 GHz + MATLAB). 🔴 **Both are bench/room captures of adults — see `P649`.**

## P648 🆕 — The rating-points gap assessment *(new, pase 47 — the qualifying conversation, 2 weeks)*

**Why it exists:** `N415`. There is **no deadline on this plane**, so a compliance pitch has nothing to
push against. The sellable artefact is a **scorecard**.

**Steps:**

1. Ask **which rating, which region, which model year** — `P646`–`P650` all branch on this answer and the
   engagement is unscopeable without it.
2. Score the client's current cabin sensing against each applicable regime **separately**: Euro NCAP
   (5 points in Occupant Presence, direct sensing compulsory for credit), C-NCAP 2024 (max 2 points,
   indirect accepted), Latin NCAP 2026 (bonus). ⚠️ All three relayed, not byte-read (`G1090-1`).
3. **Price the delta in points, not in features.** Output one table: points available / points currently
   earned / cheapest path to each remaining point / which regions that path serves.
4. 🔴 **Flag the two things the assessment CANNOT answer**, in writing: Latin NCAP's detection method is
   **not established** (`G1090-5`), and the client's own protocol copies must be read — **nobody in this
   session could reach `cdn.euroncap.com`, `c-ncap.org.cn` or `latinncap.com`.**

**Deliverable:** a points table and a declared-unknowns list. **The declared-unknowns list is what makes
it honest, and it is also step zero of the next engagement.**

## P649 🆕 — The in-cabin child dataset work package *(new, pase 47 — global, and it is the plane's hardest deliverable)*

**Why it exists:** `N423`. Four permissive vital-sign datasets exist and **none is usable**: all four are
bench or room captures of adults. A respiration model trained on an adult in a chair does not validate a
six-year-old under a blanket in a rear footwell.

**Wiring:**

1. **Start from the permissive data to build the pipeline, not the model.**
   `phish-tech/mmWave-Heartbeat-Dataset-Preprocessing-Toolbox-` (**MIT**) gives raw `.bin` + preprocessing;
   `Rc-W024/VS_DATASET` (**MIT**) gives a second band. Use them to stand up ingestion and metrics.
2. **Scope the cabin capture as its own package**: seat positions, child restraint systems, movable seats,
   footwells, occlusion by blankets, and age banding **to six years inclusive** (Euro NCAP's stated scope
   ⚠️ relayed).
3. 🔴 **Declare the ethical and legal gate as step zero, in the proposal, not in delivery.** This dataset
   is **children, in cars, with biometric respiration signals**. It needs consent, ethics review, a GDPR
   lawful basis in EMEA, retention limits and a published non-redistribution position. **A KB cannot
   resolve this and this pass does not pretend to**: the recipe's first deliverable is a **data protection
   impact assessment**, and if the client will not fund one, the honest answer is that the package cannot
   proceed.
4. **Synthetic as a partial substitute, flagged as partial.** Vendor material surfaced on the EMEA leg
   promotes synthetic in-cabin data for exactly this reason ⚠️ vendor-published, unverified. **It reduces
   the capture, it does not remove the validation requirement.**

## P650 🆕 — The licence-negation gate *(new, pase 47 — fleet-wide, and it is 30 lines of code)*

**Why it exists:** `§575`. [luizfasiqueira/byd-car-sdk](https://github.com/luizfasiqueira/byd-car-sdk)
ships a **1,180-byte** licence file that keeps **MIT's verb list verbatim** — *use, copy, modify, merge,
publish, distribute, sublicense, and/or sell* — and begins **`All Rights Reserved`**, explicitly granting
nothing. GitHub labels it `NOASSERTION`; a phrase-matching detector reads it as MIT; and its length sits
beside this KB's MIT band (1,024–1,086 B).

**The gate, as a rule any pipeline can implement:**

1. **Anchor on the TITLE LINE, never the body.** First non-blank line `All Rights Reserved` / `Proprietary`
   / `Confidential` → **reject**, whatever the rest says.
2. **Scan for negation before matching grants:** `no license`, `not licensed`, `no rights are granted`,
   `except with the prior written permission` → **reject**.
3. **Treat the length band as necessary, not sufficient.** A negated MIT sits next to the MIT band, so
   length can only ever *exclude*.
4. **`NOASSERTION` is a prompt to read the bytes, never a value to publish.**
5. **Apply in all twelve KBs.** This is the **sixth** failure mode of this detector: after the short
   Apache-by-reference file, the BSD-3 with no `BSD` string, the GPL-3.0 whose §13 names the AGPL, the
   split-by-directory MIT/GPL repo, and the Elastic-License-default file that *named* Apache-2.0 —
   **a file that quotes MIT's vocabulary to deny MIT's grant.**

**Shipped:** `compose/code/p1090-count-gate/gate.p1090.py` implements the sibling check (`C7`, a boolean
column standing in for a count) with **15 controls, 8 FIRE / 7 SILENT**, including three variants of the
new check and a control proving it stays silent on the correct `platforms_served` form.

## 🔋 New on 2026-12-18 (thirty-sixth pass, pase 46 / `p1089`) — **`P641`–`P645`**, the mandated REESS thermal-propagation plane (**the first set of recipes in this KB whose step 0 is "ask which BORDER the pack crosses", because the gate on this plane is the FORM OF THE EVIDENCE and it is set by the jurisdiction, not by the duty**)

**Step 0 for every recipe below, and it is not optional.** Before any modelling work, establish which
market the pack is type-approved into, because the deliverable changes completely:
🇺🇸 **document** · 🌍 **model or test** · 🇨🇳 **burned pack** · 🇮🇳 **test + warning light**. Quoting the
wrong one is not a scoping error, it is a different engagement (`§221`).

### `P641` — The FMVSS 305a thermal-propagation evidence pack (the one a studio can actually deliver)

**Duty:** FMVSS No. 305a (89 FR 104318, effective 2025-02-18) — documentation made available to NHTSA
on request, covering external charging, active driving and parking.
**Wire-up, all permissive, all byte-read this pass:**
1. **Pack model** — [`pybamm-team/PyBaMM`](https://github.com/pybamm-team/PyBaMM) (BSD-3-Clause,
   branch `main`) for cell electrochemistry; [`pybamm-team/liionpack`](https://github.com/pybamm-team/liionpack)
   (MIT, **branch `develop`**) to lift it to pack level, which is the regulated unit.
2. **Propagation argument** — `bms/propagation.py` from
   [`crakashp2905-hub/battery-management-system-digital-twin`](https://github.com/crakashp2905-hub/battery-management-system-digital-twin)
   (**MIT**, 1 071 B byte-read): `trigger(cell_index)` → cascade with barriers, and
   `propagation_arrested_below()` as the written pass criterion.
3. **Warning-path evidence** — [`foxBMS/foxbms-2`](https://github.com/foxBMS/foxbms-2)
   (**BSD-3-Clause**, **branch `master`**) for the BMS that must raise the advance warning.
4. **Cell-test spine** — [`jepegit/cellpy`](https://github.com/jepegit/cellpy) (MIT, **`master`**) to
   normalise tester output; [`TRI-AMDD/beep`](https://github.com/TRI-AMDD/beep) (Apache-2.0) for
   cycling data.
5. **Three modes, three sections** — charging, driving, parking, each with its own fault tree. The
   rule names all three; a package that covers only driving is incomplete on its face.
⛔ **Do NOT reach for [`BatterySafety/BatterySafety`](https://github.com/BatterySafety/BatterySafety)**
— the best propagation physics on the plane, **no licence file at any of six names**, live
(`rc=0`). It cannot enter a paid deliverable.

### `P642` — The GTR 20 Phase 2 risk-management dossier (the only non-destructive path the UN accepts)

**Duty:** GTR 20 Ph. 2 Amd. 1 (GRSP/2026/3) offers a physical test with five initiation options **or
a risk-management approach**. Build the second.
**Recipe:** take `P641` steps 1–2, then (a) enumerate initiation mechanisms as hazards rather than
tests; (b) carry the **R100 five-minute window as an explicit, cited acceptance threshold** — the
`horizons_s=(30.0, 300.0, 1800.0)` default is already that number, so cite it rather than re-deriving
it; (c) record the barrier design that `propagation_arrested_below()` arrests on; (d) version the
dossier against the pack build, because the duty continues after type approval. ⚠️ **Attestation
labelled: the instrument text was not read first-hand (`§228`), so every clause reference in the
dossier must be re-verified against UNECE once the domain is reachable.**

### `P643` — One warning implementation, four jurisdictions (the cheapest reuse on the plane)

**All four instruments demand an occupant warning; only the timing and the modality differ.** Build
it **once** in `foxbms-2` and parameterise:
| Market | Trigger | Modality | Open question |
|---|---|---|---|
| 🌍 UN R100 Rev.3 | single-cell runaway or REESS-identified propagation | advance warning indication, then 5 min clear | — |
| 🇨🇳 GB 38031-2025 | runaway triggered | alarm | 🔴 **sources conflict: "within 5 minutes" vs "mandatory, timing unstated"** |
| 🇮🇳 AIS-156 Amd. 3/4 | runaway | **audio-visual** | — |
| 🇺🇸 FMVSS 305a | thermal event | warning, **documented** | — |
📌 **If the Chinese 5-minute figure survives, one timing serves three markets. Resolve that conflict
first — it is a single question with a large design consequence** (`G1089-3`).

### `P644` — Join the safety duty to the data duty on the same pack (nobody has)

**Duty A:** R100 / GTR 20 thermal propagation. **Duty B:** EU Reg. 2023/1542 Art. 14 — BMS holds
up-to-date **state of health** (since 2024-08-18) — and Art. 77 — **battery passport from
2027-02-18** carrying per-battery SOH, called *state of certified energy* for EVs.
**Recipe:** the same pack model that supports the safety dossier already computes degradation state;
emit **one** SOH series and fork it: into the safety argument (a degraded cell has a lower effective
runaway onset — the digital twin penalises onset by up to 30 °C for imbalance and 20 °C for
over-pressure) and into the passport record. **`SOCE` appears 95 times in this KB from `pase 38`'s
Euro-7 work; this is the recipe that connects it to safety.** 🔴 **Conflict published: sources
disagree on whether the SOH field must physically sit in the BMS.**

### `P645` — Search a regulated plane by its MAGNITUDE before its name (`N405`)

**Generalised from this pass's only successful query.** For any mandated plane:
1. Extract every **number** the instrument fixes (seconds, °C, %, cycles, dB).
2. Query `search/code` for the **identifier a programmer would write** around that number
   (`thermal_runaway_probability`, `horizons_s`, `propagation_arrested`) — AND-of-words, never a
   phrase (`pase 45`).
3. Pair every query with **WebSearch**, because `search/code` is popularity-gated (`pase 44`) and
   returns **422 asserting non-existence** for repositories that exist (`§223`).
4. **Measure `default_branch` before the first byte** — 4 of 6 bases on this plane are `master` or
   `develop` — then byte-read the licence from `raw.githubusercontent.com`, never the badge.
5. Pair the licence probe with an **independent existence probe**, `git ls-remote`, **and read its
   exit code in a statement with no pipe** (`§224`), because `NONE-OF-6` and "does not exist" are
   indistinguishable otherwise.

## 🛣️ New on 2026-12-17 (thirty-fifth pass, pase 45 / `p1088`) — **`P636`–`P640`**, the mandated ALKS plane (**the first set of recipes in this KB whose step 0 is "prove the code you are about to reuse was ever granted to anybody", because the gate on this plane is a MISSING LICENCE on the regulator's own reference implementation**)

## P636 🆕 — The grant-provenance ledger *(new, pase 45 — EMEA first, and it is the plane's whole opening)*

**The problem, measured on this plane:** `esmini/esmini` (MPL-2.0, 958★) states in the header of
`ControllerALKS_R157SM.cpp` that code *"has been reused"* from `ec-jrc/JRC-FSM`, which **has no
licence** (8 paths probed, 8× HTTP 404). **The reuse is declared in a C++ comment and nowhere in any
licence metadata.** No SBOM tool reads comments.

**Wiring, concretely:**
1. **Inventory** every file in the evidence bundle. Source:
   [`esmini/esmini`](https://github.com/esmini/esmini) `master`,
   [`openMSL/sl-3-1-osc-alks-scenarios`](https://github.com/openMSL/sl-3-1-osc-alks-scenarios)
   `master`, [`ika-rwth-aachen/alks-scenarios`](https://github.com/ika-rwth-aachen/alks-scenarios)
   `main`.
2. **Byte-read the grant, never the badge.** `curl -fsS https://raw.githubusercontent.com/<repo>/<default_branch>/LICENSE`
   over the probe set `LICENSE{,.md,.txt} COPYING{,.txt} LICENCE licence.txt NOTICE`.
   **Record the HTTP code for each path**, because *all-404* is the finding (`N405`), and
   normalise whitespace before comparing to a canonical text — a 324-byte title header is enough to
   make GitHub say `NOASSERTION` on a perfectly good MPL-2.0 (`N407`).
3. **Harvest declared reuse from source comments.**
   `grep -rniE 'inspired by|reused|adapted from|based on|derived from' --include=*.{c,cpp,h,hpp,py}`
   over each base, and resolve every URL it names back to step 2. **This is the step that finds the
   JRC edge**, and it is three lines of shell.
4. **Emit** one row per file: `path, origin_repo, declared_reuse_of, grant_state ∈ {granted,
   absent, unverified}, probe_evidence`.
5. **Gate the bundle on `grant_state == absent`** — not a warning, a stop.

**Assumption stated:** `gh api repos/{owner}/{repo}` is denied for third parties in this environment,
so the default branch comes from `search/repositories` and nothing is read before it is known
(`brifsttar/OpenDRIVE`'s default branch is **`5.7`** — a hardcoded `main` would 404 and look like an
absent licence).

## P637 🆕 — The symbol-fragment duty sweep *(new, pase 45 — Global)*

**Why:** a phrase search for the regulator's words returns **0** inside a repository that implements
the duty (`N404`). **Recipe:** for instrument `X`, derive the symbol forms — `R157` → `R157`,
`R157SM`, `ALKS_R157`, `ECE_ALKS` — and run **three** query forms per repository:
`repo:<r> "<phrase>"` · `repo:<r> <word> <word>` (AND-of-words) · `repo:<r> <SymbolFragment>`.
**Always list `items`; never publish `total_count` alone.** Wire it over
[`esmini/esmini`](https://github.com/esmini/esmini) as the positive control (the AND form must return
`ControllerALKS_R157SM.cpp`) and an invented token as the negative control. **Cost:** 3 calls per
repository; it found the only executable implementation on this plane.

## P638 🆕 — The ODD boundary service *(new, pase 45 — EMEA / North America)*

R157 is ODD-bound: divided carriageway, no pedestrians or cyclists, a speed ceiling. **The artefact
that decides whether the ODD holds is geospatial, and it shares no vocabulary with the regulation.**
Wire [`fzi-forschungszentrum-informatik/Lanelet2`](https://github.com/fzi-forschungszentrum-informatik/Lanelet2)
(**BSD-3-Clause**, 986★ — the layer's only unencumbered base) as the lane-topology oracle behind a
service answering *"is segment S inside the ALKS ODD?"*, with
[`brifsttar/OpenDRIVE`](https://github.com/brifsttar/OpenDRIVE) (MPL-2.0, branch `5.7`) for networks
already authored in OpenDRIVE. **Deliberately NOT esmini here:** BSD-3-Clause keeps the ODD service
free of file-level disclosure, which matters because the ODD service is the part a client embeds.

## P639 🆕 — The Annex 3 regression runner *(new, pase 45 — EMEA)*

[`esmini/esmini`](https://github.com/esmini/esmini) (MPL-2.0) already carries the ALKS controller
in-tree; [`openMSL/sl-3-1-osc-alks-scenarios`](https://github.com/openMSL/sl-3-1-osc-alks-scenarios)
(MPL-2.0, BMW AG) and [`ika-rwth-aachen/alks-scenarios`](https://github.com/ika-rwth-aachen/alks-scenarios)
(**MIT**) supply the Annex 3 cut-in / cut-out / deceleration corpus; gate the scenario XML with
[`RA-Consulting-GmbH/openscenario.api.test`](https://github.com/RA-Consulting-GmbH/openscenario.api.test)
(**Apache-2.0**). ⚖️ **Licence note that decides the build:** run esmini **unmodified** and the MPL
obliges nothing; patch `ControllerALKS_R157SM.cpp` and **that file** must be published. **Keep client
tuning in scenario parameters and in a wrapper, never in the controller file.**

## P640 🆕 — The jurisdiction-split L3 evidence pack *(new, pase 45 — APAC vs EMEA, and it exists because `P1088-6` was refuted)*

**Do not sell one global L3 package.** EMEA type approvals run **through R157** (KBA → Mercedes
DRIVE PILOT, 2021-12-09, the first). Japan approved L3 **earlier and under a domestic instrument**,
so an APAC file **has a type approval and no R157 credential** (`N410`). **Recipe:** keep the
evidence corpus common (Annex 3 scenarios, ODD service, grant ledger) and make the *attestation
layer* per-jurisdiction — one mapping table from corpus artefact → clause citation per instrument.
🔴 **Step 0: re-verify both instruments against primary text before quoting.** Every date in this
pass is **secondary** (`G1088-1`), and the 2026 global ADS regulation's entry into force is
**actively conflicting** between sources (`N409`).

## 🛞 New on 2026-12-17 (thirty-fourth pass, pase 44 / `p1087`) — **`P631`–`P635`**, the mandated driver-control-assistance plane (**the first set of recipes in this KB whose step 0 is "establish WHO you are and WHEN you are speaking", because the gate on this plane is the PARTY and the MOMENT rather than any property of the code**)

## P631 🆕 — The clause-to-run traceability spine *(new, pase 44 — EMEA first, and it is the plane's whole opening)*

**Who buys it:** a Tier-1 or OEM that already ships lane centring in Europe and has been asked by a
technical service what its R171 evidence looks like.

**Wire it:**
1. **Start from `github.com/LUOaini1213/r171-dcas-highway-assist` (MIT, `main`, 2.06 MB).** Take its
   `requirements.csv` **schema**, not its numbers: `req_id, source, clause, requirement, kind,
   verification, n_rows, na_reason`. 🥇 **The `na_reason` column is the asset** — it is the place a
   manufacturer records *why* a clause is not verified, which is the first thing a technical service
   asks and the last thing a test report usually contains.
2. **Execute in `github.com/esmini/esmini` (MPL-2.0, `master`).** ⚠️ **Weak copyleft: changes to
   esmini's own files must be published. Your scenarios and harness stay yours.**
3. **Describe the ODD in `github.com/fzi-forschungszentrum-informatik/Lanelet2` (BSD-3-Clause).**
   R171's "system boundaries" need a machine-readable road, and this is it.
4. **Name signals with `github.com/COVESA/vehicle_signal_specification` (MPL-2.0)** so the evidence
   survives a change of ECU supplier.
5. 🔴 **Step 0, before any of the above: write down that you are the MANUFACTURER and that the
   artefact is for the MOMENT OF TYPE APPROVAL.** If either is untrue, you are building `P633`.

**What you must not sell:** conformance. The reference repo's own author writes 「不声称任何功能符合
UN R171」 and marks results model-only. Sell the **spine**; the approval is the technical service's act.

## P632 🆕 — The `na_reason` register, sold on its own *(new, pase 44 — Global)*

**The insight:** across 55 requirements, **5** are declared not-verified **with a stated reason**
(e.g. R171 §5.1.5 — "vehicle-configuration requirement, not modelled in simulation; AEB's regulatory
scenarios are covered in the sibling R152 project"). 📌 **A conformance argument is judged on its
declared exclusions far more than on its passes.** Build the register as a first-class product:
every clause either has a run or has a reason, and the reason cites the instrument that covers it
elsewhere. 🟢 **Cheapest recipe on this plane and the one a technical service reads first.**

## P633 🆕 — The aftermarket honesty layer *(new, pase 44 — North America first, because R171 does not reach there)*

**Who buys it:** a fleet, insurer or retrofitter deploying `commaai/openpilot` (65,167★, MIT) on
300+ car models.

**Wire it:** `openpilot` + `github.com/commaai/opendbc` (MIT) + `github.com/commaai/panda` (MIT),
with a declaration layer on top that states, per vehicle, **(a)** that the system is aftermarket,
**(b)** that no type approval covers it, **(c)** what the driver remains responsible for.
🔴 **Do not sell R171 conformance here and do not imply it.** The US has **no DCAS mandate**; R171
binds a party a retrofitter is not. 🟢 **The product is risk disclosure and fleet telemetry, and it
is a real product — it is just not a compliance product.**

## P634 🆕 — The driver-engagement timing harness *(new, pase 44 — APAC, where the instrument is applied rather than drafted)*

**Why APAC:** the EU, **Japan and Korea** apply UN R171 from **2024-09-22** (secondary, UN treaty
depositary). ⚠️ **Unlike `pase 41` and `pase 43`, APAC here APPLIES rather than drafts — the
standing prediction that "APAC drafts its own" is REFUTED on this plane** (see `intel/market.md`).

**Wire it:** reuse the DMS detector from `github.com/LUOaini1213/dms-distraction-warning-tests`
(MIT, `main` — ADDW/DDAW/Euro NCAP/ASEAN NCAP/NHTSA clauses mapped to requirements), drive it from
`esmini`, and assert the four engagement deadlines as a timing test rather than a feature test.
📌 **The reference run reports EOR `3.28 s`, escalation `+2.0 s`, DCA `+4.0 s`, risk-mitigation stop
`+8.0 s` against limits of `5 / 3 / 5 / 10 s`** — i.e. **the escalation step is the tight one**, and
a studio should instrument that step first. ⚠️ **Model-only numbers from one MIT repository.**

## P635 🆕 — The LATAM recipe: sell the ADAS evidence the region's own rules will ask for *(new, pase 44 — LATAM, and it is deliberately NOT an R171 product)*

**Why not R171:** no Latin American state applies UN R171. What exists is **Brazil** (MOVER
industrial policy; sectoral regulators taking the lead on AI) and **Chile/Colombia** (Colombia
regulates circulation of automated systems up to SAE level 3; Chile's AV bill would classify AVs as
**high-risk AI systems** with risk-management, transparency, cybersecurity and human-supervision
duties; Chile's new personal-data law bites on profiling and biometrics). ⚠️ **Law-firm sourced.**

**Wire it:** the `P631` spine, re-pointed — clauses come from the **Chilean high-risk-AI draft and
Chile's data law** instead of R171, and the **DMS component becomes the regulated surface** because
driver monitoring is biometric processing. 🥇 **The reusable asset is the spine; only the clause
source changes.** 🟢 **That is the argument for building `P631` as a schema rather than a
checklist — one spine, four regulatory fronts.**

## 📼 New on 2026-12-15 (thirty-third pass, pase 43 / `p1086`) — **`P626`–`P630`**, the mandated crash-event recording plane (**the first set of recipes in this KB that is explicitly built AROUND a trade secret rather than attempting to replace it — every recipe's step 0 is "declare what you will NOT decode"**)

## P626 🆕 — The custody vault: sell tamper-evidence, not interpretation *(new, pase 43 — EMEA first, and it is the plane's whole opening)*

**The problem.** UN R160 / UN R169 compel a tamper-evident pre/post-crash freeze frame. A court or
insurer's first question is not *what did the record say* but **can anyone show it was not
altered**. 🔴 **The decode is a trade secret and stays bought** (`N377`).

**Wire it:**
1. **Step 0, non-negotiable — write the disclaimer into the SOW.** *"We do not decode OEM restraint
   module records."* A studio that implies otherwise is promising a trade secret and the client's
   own forensic expert will know within a sentence.
2. **The vault primitive** — `github.com/himanshu748/brakebox-qnx` (**MIT**, byte-verified
   `anchored_ws` **1,032 B / `7c9b48b52dec`**). Take the *pattern*, not the repo: a `SCHED_FIFO`
   priority-60 100 Hz ring, a 500-sample pre-event window and 50-sample tail, **CRC32 + SHA-256
   hash-chaining**, records written `0444` and `devctl()` tamper attempts refused with `EROFS`.
   ⚠️ **It is a hackathon entry (`N381`) — created 2026-12-13. Read it, do not depend on it.**
3. **Power-loss proof** — `github.com/Tradoooo/ambre` (**Apache-2.0**) contributes the discipline
   worth copying: **exhaustively explore every power-cut state** rather than running a handful of
   lucky reboots. This is the argument that survives cross-examination.
4. **Transport** — `github.com/AVL-DiTEST-DiagDev/libdoip` (**Apache-2.0**) for DoIP;
   `github.com/openxc/uds-c` (**BSD-3-Clause**) for UDS/OBD-II. ⚠️ Both are cold (2023-12-31 and
   2021-08-16) — vendored, pinned, and treated as protocol references.
5. **Where the event lands** — `github.com/traccar/traccar` (**Apache-2.0**, 8,312★).

**Assumption stated:** the client owns the vehicles or has the operator's consent. An EDR read
without it is a data-protection question, not an engineering one.

## P627 🆕 — Triage: decide which twelve modules to send to a licensed analyst *(new, pase 43 — North America first, because there is no mandate there and this is a cost argument)*

**The problem.** A CDR-licensed analyst seat and a per-module read cost real money. A fleet of
10,000 vehicles cannot send all of them. **The sellable question is which ones.**

**Wire it:**
1. **Telemetry base** — `github.com/traccar/traccar` (**Apache-2.0**) + `traccar-web`, already in
   this KB. 200+ device protocols means the fleet probably already streams into it.
2. **Bus decode for the live signals** — `github.com/commaai/opendbc` (**MIT**) for production
   vehicle CAN definitions, `github.com/DanielMartensson/Open-SAE-J1939` (**MIT**, byte-verified)
   for the **heavy-vehicle** bus that UN R169 actually governs.
3. **The scorer** — lift `web/scorer.js` from `brakebox-qnx` (**MIT**): a zero-dependency
   **unsupervised Welford cruise-envelope** model plus **brake-pressure vs. deceleration
   plausibility** and **AEB near-miss detection**. 🟢 It needs no labels, which matters because
   nobody has labelled crash data.
4. **Rank and stop.** Output is a worklist, not a verdict.

📌 **This is the one recipe on the plane that the open stack can deliver end-to-end today, because
triage never needs the OEM record — only the live bus.**

## P628 🆕 — The report assembled around a bought number *(new, pase 43 — Global)*

**The problem.** The deliverable is a reconstruction report. Exactly one field in it — the decoded
freeze frame — must be purchased.

**Wire it:**
1. **Physics** — `github.com/joe-cormier/pycrash` (**GPL-3.0**, 19★, pushed 2026-11-24): vehicle
   motion and impact simulation from first principles. 🔴 **GPL-3.0 — keep it in a separate process
   behind a file or socket boundary and say so in the architecture note**, or the client's licence
   review will stop the engagement.
2. **Imagery** — `github.com/syedmuhammadalimahdi12/manzar-ai` (🔴 **no licence** — read for
   approach only, do not vendor) and `github.com/MiChaelinzo/CrashScope-AI` (**CC0-1.0**, usable).
3. **The bought field** — a CDR read from a licensed analyst, cited as an exhibit with its operator
   and date. **Treat it as a third-party instrument reading, which is what it is.**
4. **Custody wrapper** — `P626`'s vault, so the report's inputs are hash-chained.

**Assumption stated:** the decoded values arrive as a PDF from someone else's seat. **Composing the
report around a bought decode is a deliverable; replacing the decode is not.**

## P629 🆕 — The DSSAD sibling, which is the same duty one instrument over *(new, pase 43 — EMEA)*

**The problem.** Automated driving carries its own recording duty — **DSSAD**, the Data Storage
System for Automated Driving, attached to the ALKS regime rather than to R160. **A client asking
about "the black box" often means this one.**

**Wire it:**
1. **Reference implementation** — `github.com/Mohamed-ahmed-shokry/nearfield360`
   (**Apache-2.0**, pushed 2026-12-09): `src/nearfield360/dssad/recorder.py`, `dssad/models.py`,
   `cli/dssad.py`. **The only open DSSAD recorder this pass found.**
2. **Vocabulary check first** — 🔴 `dssad in:name` returns **64 repos whose head is a keyboard
   mash** (`N380`). **Do not size this market by token count.**
3. **Consortium route** — `github.com/COVESA/commercial-vehicles` (**Apache-2.0**) is one of only
   **four** repos on earth containing `"UNECE R160"`; COVESA has OEM members and is the realistic
   path to a shared decode vocabulary.
4. **Separate the two duties in the proposal.** R160/R169 is *crash*; DSSAD is *who was driving*.
   Conflating them in a single scope is how this engagement goes wrong.

## P630 🆕 — The LATAM recipe, and it serves the court expert rather than the manufacturer *(new, pase 43 — LATAM, and it is built on what the region ACTUALLY publishes)*

**The problem.** LATAM has **no EDR mandate** (`N377` scope, and see `intel/market.md`). But Brazil
has a real institution the duty-driven regions do not: **`perícia` — court-appointed traffic
accident experts.** The region's own open supply is aimed at exactly that reader.

**Wire it:**
1. **The region's own artefacts, both verified live 2026-12-15** —
   `github.com/rogerio-sva/calculadora-pericia-transito` (a web speed calculator for traffic-accident
   *perícia*) and `github.com/Querubim7/CAIXA-PTRETA` (*"Sistema de telemetria veicular em tempo
   real"*). 🔴 **Both 0★ and BOTH CARRY NO LICENCE. Contact the authors before touching either —
   an absent licence is the one defect that can be fixed with an email** (`education` `p1084`).
2. **Physics** — `pycrash` (**GPL-3.0**), process-isolated as in `P628`.
3. **The actual product** — a *laudo* assembly tool: the expert's calculation, the scene imagery,
   the telematics trace, hash-chained per `P626`, formatted for a Brazilian court.
4. 🔴 **Do not sell UN R160 conformance here. There is no instrument to conform to** — and `pase 42`
   recorded Brazil **pricing a near-field duty and declining it**, degrading sensors to an adhesive
   sticker at committee stage. **The buyer is the expert and the insurer, not the OEM.**

📌 **Across all five recipes, step 0 is the same and it is a commercial instruction, not a technical
one: NAME THE THING YOU WILL NOT DECODE, IN THE FIRST PARAGRAPH, BEFORE THE CLIENT ASKS.**

## 🚛 New on 2026-12-13 (thirty-second pass, pase 42) — **P620–P625**, the mandated heavy-vehicle VRU-detection plane (**the first set of recipes in this KB whose binding constraint is a DATA LICENCE rather than any property of the code — and whose first step is always to declare the EGO VEHICLE CLASS**)

## P620 🆕 — The zone-conformance checker, staged in CARLA because the geometry is yours and the licence is MIT *(new, pase 42 — EMEA first, and it is the plane's whole opening)*

**The problem.** A truck or bus supplier must show a UN R159 (MOIS) or UN R158 type-approval pack.
**No open or commercial artefact produces it** (`G1085-4`), and the only recordings of the
regulated vehicle class are `CC BY-NC-SA 4.0` — **research yes, deliverable no**.

**Wire it:**
1. **Scope** — `github.com/legalize-dev/legalize-eu` (text **CC BY 4.0**, metadata **CC0 1.0**,
   byte-verified this pass) for the GSR2 / **Reg. (EU) 2019/2144** applicability chain, plus
   `github.com/AutoZYX-Labs/ad-standards-tracker` (**Apache-2.0**) which already names MOIS.
   Output: does this vehicle class and date bind, and **does the R159 discretionary exemption
   apply** (*"installation incompatible with on-road use"*, at the Type Approval Authority's
   discretion — model it, do not assume it away).
2. **Geometry** — `github.com/carla-simulator/carla` (**MIT**, 14,806★, pushed 2026-12-12). Build
   the cab geometry and the near-field zone as a scenario. **This is the step that makes the
   recipe sellable: synthetic data you generate is yours, and CARLA's licence is MIT.**
3. **Detector** — any permissive car-ego detector *retrained on your own cab geometry*:
   `hasanirtiza/Pedestron` (**Apache-2.0**, 702★) for the general case,
   `necator9/detection_method` (**Apache-2.0**) when the target is low-power,
   `mnkyalo/ADAS-Thermal-Nighttime-Perception-VRU-Segmentation` (**MIT**) for the night leg.
   🔴 **Do NOT ship weights trained on MAN TruckScenes: `NC` propagates through the model.**
4. **Read real truck data for VALIDATION only** — `github.com/TUMFTM/truckscenes-devkit`
   (**Apache-2.0**, © MAN Truck & Bus SE). The tool is free; keep its use on the research side of
   the line and say so in the proposal.
5. **Event sink** — `github.com/traccar/traccar` (**Apache-2.0**, 8,312★, 200+ protocols) so a
   detection becomes a fleet record the operator already knows how to read.

**Assumption stated:** the pass criterion is secondary-sourced (`G1085-2`); `eur-lex` and `unece`
are unreachable from this session. **Write the brief as a question list for the Type Approval
Authority, not as a specification.**

## P621 🆕 — "Declare the ego class" — a one-line gate to put in front of every automotive census *(new, pase 42 — Global)*

**The problem.** This KB has tabled the perception corpus for thirty-one passes without once
asking which vehicle it is mounted on. The cost, measured: **3,483 repos / 1,322★ on the class the
duty does not bind, against 16 repos / 2★ on the class it does.**

**Wire it:** `compose/code/p1085-class-gate/class_gate.py`.
1. `ego_class(name, description, stars, licence_family, exercise_ceiling)` →
   `EXERCISE` / `SIMULATED` / `PRODUCT-TRUCK` / `PRODUCT-CAR` / `UNPLACED`.
2. **`exercise_ceiling` must be MEASURED on the plane and DECLARED in the output.** Here it is
   **2★** — the observed ceiling of the real-truck tier — *not a constant of nature*.
3. `class_ratio()` returns a **string**, never a float, when the denominator is zero: `3,483:0`
   prints as *"ABSENCE, not a ratio — do not order against it"*, because `inf` has twice been read
   downstream as a measurement.

📌 **Use it before quoting any star count in a proposal. A star count without an ego class is not
a measurement.**

## P622 🆕 — The LATAM cost-down detector, sold against a sticker *(new, pase 42 — LATAM, and unusually concrete)*

**The situation, measured.** Brazil's **PL 1388/2025** would mandate blind-spot alert technology on
trucks and buses; in **April 2026** the Chamber's Finance & Taxation Committee approved a
`substitutivo` replacing the sensors with an **informational sticker** (`adesivo de ponto cego`).
**CONTRAN Resolução 912/2022** (mirrors, extended to heavy vehicles October 2025) is what actually
binds today. **Open artefact supply in the region on this plane: ZERO, measured across 5 query
shapes in Spanish and Portuguese.**

**Wire it — the constraint is unit cost, not accuracy:**
1. **Camera-only**, no radar, no lidar: `necator9/detection_method` (**Apache-2.0**, built for
   low-power devices) or `YonghaoHe/LFFD…` (**MIT**, edge-sized) as the detector.
2. **Cab geometry in CARLA** (**MIT**) for a Marcopolo bus or an N3 tractor — because there is no
   LATAM recording to train on and synthetic data you own has no licence problem.
3. **`traccar/traccar`** (**Apache-2.0**) as the backbone: Brazilian fleets already run GPS
   tracking, so the detection rides existing infrastructure instead of new hardware.
4. **Sell against the sticker, not against the EU.** The buyer's committee has already declined a
   sensor on cost grounds; the pitch is a bill-of-materials, not a conformance pack.

⚠️ **All Brazilian legislative detail is from trade portals, not the Diário Oficial — resolve at
the primary register before quoting dates to a client (`pase 43` nomination).**

## P623 🆕 — The NC-propagation check, because `CC BY-NC-SA` travels through a model *(new, pase 42 — Global)*

**The problem.** The only data of the regulated vehicle class is `CC BY-NC-SA 4.0`. A studio that
trains on it and ships the weights has shipped a non-commercial deliverable, and **nothing in a
dependency scanner will say so** — the devkit is Apache-2.0 and the training code is MIT.

**Wire it:** add three gates to the engagement checklist, in this order:
1. **Data licence, byte-read from a primary source.** For MAN TruckScenes that is
   `awslabs/open-data-registry/datasets/man-truckscenes.yaml` (2,804 B) — *not* a vendor page.
2. **Derivative audit.** Of the three open projects building on TruckScenes, **one is GPL-3.0 and
   two carry no licence at all**. Check the derivative you are about to reuse, not just the base.
3. **Weights provenance.** Record, per model artefact, which datasets contributed. 🔴 **If any is
   `NC`, the weights are `NC` and the deliverable is research.**

📌 **Then ask the price.** `pase 36` priced the eCall gate at **1,385 SEK** and that number has
carried proposals since. **Nobody has asked MAN what a commercial licence costs.**
⚠️ **That ask is an OUTWARD action and needs the person's approval before anyone makes it.**

## P624 🆕 — The validated negative control, as a reusable two-call procedure *(new, pase 42 — Global, and it came from this pass's own mistake)*

**The problem.** The fleet seals "unpronounceable invented strings" as negative controls. This pass
sealed `vru xochimilco cabover`; **`xochimilco` has 33,088 code hits (a borough of Mexico City) and
`cabover` has 28,160 (a truck cab configuration, and half of "Cabo Verde")**.

**Wire it:** `compose/code/p1085-class-gate/token_floor.py`.
1. **Before sealing:** measure each token **alone**. `validate_control(token, attested_count)`
   **raises** if the count is non-zero or the token is shorter than 8 characters.
2. **After measuring:** `control_verdict(total, hit_repos)` → `CLEAN` /
   **`CORPUS-ARTEFACT`** (every hit sits in an enumeration corpus — a domain dump, a wordlist, a
   dictionary) / `CHANNEL-SUSPECT`.
3. **Keep the repository control too:** an invented `owner/name` must fail `git ls-remote` with
   `rc != 0`. Four consecutive passes, holding.

📌 **And the human lesson: the token that leaked was drawn from the plane I was measuring.
Never build a control out of the subject's own vocabulary.**

## P625 🆕 — The wrapped-holder licence gate, one regex, false-negative-first *(new, pase 42 — Global)*

**The problem.** `p1077`'s published MIT normaliser anchors on `^\s*copyright\b`. When the
**holder's name wraps**, the continuation line starts with a city and survives: CARLA's
`…Universitat Autonoma de` / `Barcelona (UAB).` leaves **exactly 17 B** behind and a 14,806★ MIT
dependency hashes as an unknown identity. **The failure direction is a false negative — you discard
code you were entitled to use.**

**Wire it:** `compose/code/p1085-class-gate/grant_norm.py`.
1. `para_ws()` strips the copyright **paragraph** (to the first blank line), not the line →
   `7c9b48b52dec`, **5 of 5** including both wrapped files.
2. `holder_wraps()` flags the shape so you know *why* a file disagreed.
3. `holder()` reads the **grantor** from the bytes, joined across the wrap. 🔴 **Run it on every
   base you table:** it is how `Apurva-0210/Autera` was found shipping CARLA's LICENSE verbatim —
   `cmp` exit 0, 1,133 B — **with CVC Barcelona's copyright intact and `spdx_id = MIT` entirely
   true.**
4. **Do not mix anchors:** MIT `1,032 B / 7c9b48b52dec` (`p1077`) · Apache `9,989 B /
   b5f751827d25` (`pase 41`-corrected) · MIT `1,020 B / fe2a9817987f` (`N138`, superseded).
   **Comparing hashes without comparing normalisations is a guaranteed false negative.**

Executable, offline, stdlib only: `python3 -I test_p1085.py` → **`PASS=35 FAIL=0`**.

## 🛣️ New on 2026-12-12 (thirty-first pass, pase 41) — **P614–P619**, the mandated emergency-lane-keeping plane (**the first set of recipes in this KB that are all BRIDGES: every layer this plane needs already exists under a permissive licence, and the product is the connection between two of them**)

## P614 🆕 — The layer bridge: scope from Lean, shape from Euro NCAP, verdict against 2021/646 *(new, pase 41 — EMEA first, and it is the plane's whole opportunity in one recipe)*

**The problem.** A supplier must show an ELKS type-approval pack. Four open layers exist
and none of them produces it.

**Wire it:**
1. **Scope** — `ValentinStrach/eu-law-lean` (Apache-2.0). Take `EuLawLean/Transport/VehicleGeneralSafety.lean`
   and evaluate Annex II **row C3** for the vehicle: M1 ≤ 3,500 kg / N1 ≤ 2,500 kg, note-B
   dates above 2,500 kg. Output: *does this duty bind, from when*. ⚠️ Its LDWS-instead
   derogation is a flag **without dates** — the repo says so itself; do not infer dates.
2. **Shape** — `Euro-NCAP/euroncap_rating_2026` (Apache-2.0). Copy the *structure* of
   `SCORE_FROM_VERIFICATION_TEST_OUTCOME` and the test matrix: a cell per
   (speed × lateral condition), a verdict per cell. **Copy no constants** (step 4).
3. **Criteria** — the layer you build: warning **and** correction no later than **0.3 m**
   past the marking, test speed **72 km/h ± 1 km/h**, override **≤ 50 N**, constant visual
   failure warning, ≥3 interventions in a rolling 180 s for the unintended-departure case.
4. **Gate** — `compose/code/p1084-layer-gate/`: run `unit_conflation()` on every constant
   that crosses from step 2 to step 3. `0.3 m/s` (NCAP, velocity) vs `0.3 m` (law,
   excursion) is refused by construction.
5. **Evidence** — emit the pack with each criterion's source cited to its instrument.

**Sell it as:** the conformance layer, not the detector. **The detector is free and
64,383★; the verdict is what nobody has.**

## P615 🆕 — Port the voluntary test's SHAPE to the mandatory one, and refuse its CONSTANTS *(new, pase 41 — EMEA, and the refusal is the deliverable)*

Euro NCAP publishes the only open worked example of "test outcome → verdict" in this
domain. Its shape is reusable; its numbers are from a different scheme **and a different
dimension**. **The recipe is a port with a dimensional firewall:** every constant crossing
the boundary is parsed to (number, unit), mapped to a dimension, and rejected unless the
dimension matches the target clause. `parse_quantity()` + `comparable()` do this in 11
assertions. 📌 **Deliverable to a client: a table of every constant in the ported model,
its dimension, its instrument, and whether it survived the firewall.** On this plane
`0.3` appears on both sides and survives on neither.

## P616 🆕 — The instrument-silence audit *(new, pase 41 — base, global, and it is 20 minutes of work)*

For any open artefact a client proposes to ship, census the artefact **against the
instruments that bind it**, repository-scoped. On `commaai/openpilot`, measured:

| query | hits |
|---|---|
| `FMVSS` | 1 |
| `ELKS` · `"2021/646"` · `"R79"` · `"2019/2144"` | **0 · 0 · 0 · 0** |

⇒ **The artefact is oriented to the one jurisdiction that does not require its function,
and silent on the four instruments that do.** **This is not a defect in openpilot** — it is
a US project doing US things. **It is a defect in a plan to ship it in the EU**, and the
audit surfaces it before procurement rather than after. **Run it per artefact, per
jurisdiction, as the first gate of any ADAS engagement.**

## P617 🆕 — The terms-outside-the-licence gate *(new, pase 41 — base, global; EXECUTABLE, `PASS=68 FAIL=0`)*

`spdx_id` = `MIT` is true for openpilot and insufficient. Read the licence **and** the
policy docs, and diff the binding language:

```
binding_terms_outside_licence(LICENSE, docs/SAFETY.md)
  -> ['service-access revocation', 'trademark restriction',
      'mandatory test-suite retention', 'warranty disclaimer', 'capability disclaimer']
```

Measured on the real bytes: the `LICENSE` is **1,059 B of bare MIT** with **zero**
occurrences of `safety`, `road`, `certif` or `FMVSS`, while `docs/SAFETY.md` carries *"your
fork cannot use the openpilot trademark"*, *"your fork must preserve the full safety test
suite and all tests must pass"* and *"Failure to comply with these standards will get you
and your users banned from comma.ai servers."* ⇒ **Enforcement is by service-access
revocation and trademark, not copyright, so no licence filter in the industry can see it.**
**Deliverable: a terms memo per artefact, naming the enforcing mechanism and the body of
law it sits in.**

## P618 🆕 — The APAC adoption brief, and it must be written before 2027-01-01 *(new, pase 41 — APAC first, and it inverts this KB's standing APAC line)*

**`GB 47955-2026`** — China's **first mandatory national standard for L2 combined driving
assistance** — was released **2026-06-27** and takes effect **2027-01-01** for **M and N**
categories, with a **`basic single-lane assisted driving`** class. **`GB 44721-2026`**
(L3/L4) follows **2027-07-01**; **`GB 44495`** (cybersecurity) has been mandatory for new
type approvals since **January 2026**.

**The brief:** a per-market matrix of which lane-keeping clause binds in China vs the EU,
where the two diverge, and what a single codebase must carry to satisfy both. ⚠️ **Do not
assume they are the same duty in two dialects — this pass obtained neither standard's
clause text (`G1084-4`), and the EU's own sources already conflict on whether dashed
markings must be detected (`G1084-3`).** 📌 **Write the brief as a question list for a
Chinese test house, not as an answer.**

## P619 🆕 — Credit the LATAM perception layer, and price it as supply *(new, pase 41 — LATAM first, second consecutive pass of the same inversion)*

`lucastabelini/LaneATT` — MIT, 700★, CVPR 2021 — is authored at **UFES, Brazil**, read
from its own `README.md`, which credits six authors at `inf.ufes.br` and
`lcad.inf.ufes.br`. ⚠️ **Read it from the bytes. This KB does not infer region from a
username, and `G1084-12` records that the regional provenance of the other bases was NOT
established.**

**The recipe:** for a LATAM engagement on this plane, lead with **what the region already
supplies** — a state-of-the-art lane detector under a permissive licence, in the exact
domain — and position the studio as the integrator that connects it to the EMEA duty for
an exporting OEM. 📌 **`pase 40` found LATAM supplying the brake-particle plane's only
usable artefact. This pass finds it supplying the perception layer of the lane-keeping
plane. Two planes, two inversions ⇒ the "LATAM inherits the duty" line is now the WEAKER
half of the LATAM story on evidence, not on sentiment.** 🔴 **Two is a pattern and not a
law; the third plane decides it.**

## 🫧 New on 2026-12-12 (thirtieth pass, pase 40) — **P608–P613**, the mandated brake-particle plane (**the first plane whose recipes start from a supply that EXISTS and measures the wrong thing — so five of the six are about separating what looks usable from what is**)

> **Every repo named below was probed live this pass** (`git ls-remote` — **31 of 31 LIVE**, invented
> control **DEAD**) **and every licence claim was byte-read** from `raw.githubusercontent.com` with the
> HTTP code compared to `200`. 🔴 **`curl -sI` on `github.com` returns 403 for everything and was not
> used as evidence (`N351a`).**

## P608 🆕 — Resolve the grant from the bytes, not from `license.spdx_id` *(nueva, pase 40 — base, global, and it is EXECUTABLE: `compose/code/p1083-grant-resolver/`, PASS=32 FAIL=0)*

**The problem, measured.** On this plane, two repositories read `NOASSERTION` and the string covers
**opposite truths**: `atmoschem/vein` is genuinely **MIT** (CRAN split grant), and
`USEPA/EPA_MOVES_Model` is genuinely **unusable** ("the GPL", no version). A filter on one API field
drops the first and mishandles the second.

**Wiring.**
1. `gh api -X GET search/repositories -f q='repo:<owner>/<name>'` → take `license.spdx_id`. **Never
   `gh api repos/{owner}/{repo}` — 403 for unattached repos, 19 consecutive confirmations.**
2. Probe the root licence file over **9 names × the repo's real default branch**:
   `LICENSE`, `LICENSE.md`, `LICENSE.txt`, **`License.txt`**, `license.txt`, `COPYING`, `LICENCE`,
   `mit.LICENSE`, `DESCRIPTION`. 🔴 **`raw.githubusercontent.com` is CASE-SENSITIVE — EPA's file is
   `License.txt` and a 16-probe sweep missed it entirely (`N351b`).** Use
   `curl -sS -f -w '%{http_code}'` and compare to `200`; **never infer existence from `wc -c`.**
3. Feed `(repo, spdx_id, bytes, text, description_text)` to
   [`grant_resolver.resolve()`](code/p1083-grant-resolver/grant_resolver.py). It returns one of
   `AUTHENTIC_FULL_TEXT` / `CRAN_SPLIT_GRANT` / `UNVERSIONED_REFERENCE` / `INCOMPLETE_GRANT` /
   `NO_LICENCE_FILE`, a resolved SPDX id, a `usable` boolean **and a reason string**.
4. Gate the pipeline on `kind`, not on `usable` alone: **`UNVERSIONED_REFERENCE` must ESCALATE to a
   human, never silently filter** — that is the row that blocks the engagement.

**Run it:** `python3 -I grant_resolver.py` (11 repositories, verdict + reason each) ·
`python3 -I grant_resolver_test.py` → **PASS=32 FAIL=0**, including **9 mutation controls**.
🥇 **Two guards worth copying into every KB:** `mutate()` **asserts the mutation landed** before the
verdict is read (a mutation that does not apply is indistinguishable from a resolver that ignores it —
the fleet's `education` KB nearly published that exact false conclusion), and **`M7` proves the MIT
byte band is evidence, not the test**: an out-of-band real grant is still `AUTHENTIC` and the reason
string says `OUTSIDE`.

**Deliverable:** an SPDX-resolved dependency inventory with a **reasons column**, and a short escalation
list. **Sell it on the number: 13,149★ of MIT code on this one sample that the client's current filter
is throwing away, and one 183-byte file that their filter is treating as merely "unknown".**

## P609 🆕 — The four-question conformance gate: UNIT? SCOPE? VERB? **CYCLE?** *(nueva, pase 40 — base, global; imported from another industry's KB and corrected by this plane)*

**Provenance, stated.** The fleet's `education` KB (`pase 43`, recipe `P631`) built a three-question
gate — **UNIT? SCOPE? VERB?** — after finding a platform with a module literally named
`dataRetention.php` whose field was the wrong unit, the wrong scope and the opposite verb. **This is
the first recipe in this KB imported from another industry's, and this plane breaks it.**

**Apply it to the five brake-PM repositories and four fall at UNIT:** MOVES4 gives **g/vehicle-mile**,
the ABM gives **ambient µg/m³**, the LES gives **a dispersion field**, the collector gives
**collected mass**. 🔴 **But the gate would PASS a repository that emitted mg/km, for a vehicle, by
measuring — and that repository could still be worthless, because Euro 7 binds the number to a
**named braking cycle**.** ⇒ **Fourth question: CYCLE — under what prescribed condition was the number
produced?** On this plane the answer must be the **WLTP-Brake cycle per UN R179** (or **GTR 24** for
reports written before **Del. Reg. (EU) 2026/1214**, 9 June 2026).

**Wiring.** Four questions, in order, each answered with a file-and-line citation from the candidate
repo. **Any unanswered question is a FAIL, not a "probably".** Ship the four answers as the first page
of the technical annex — it is the page that distinguishes a studio from a vendor.

## P610 🆕 — The blank-ladder procurement brief *(nueva, pase 40 — EMEA first, and the whole value is that the regulator has not finished writing)*

**The fact.** Euro 7 brake PM₁₀ is **3 mg/km** (BEV M1) and **7 mg/km** (ICE/HEV/FCEV M1) **to
2029-12-31**, then **3 mg/km for every powertrain from 2035-01-01**, with **2030–2034 reported blank
pending Commission review** (`N345`, and `G1083-3` — "blank" is itself secondary).

**Why a client pays for this.** A chassis or friction-material programme starting now for a **2031**
launch **has no number to design to**, and the combustion trajectory is a **57% cut** with no published
step. The wrong response is to wait. The right one is a **designed-to range with a documented
rationale**, because that is what survives a review that lands mid-programme.

**Wiring.** 1. Fix the two known anchors (7 → 3 mg/km) and the two dates. 2. Build the friction-pair
cost curve between them from the client's own dyno history. 3. Identify the **decision points that
become irreversible before the Commission publishes** — material qualification, supplier tooling,
homologation slots — and date them. 4. Deliver a one-page **"what we must choose before the law
tells us"** brief plus the sensitivity table. **This is the plane's cheapest high-value deliverable
and it requires no open source at all.**

## P611 🆕 — The dual-method brake-PM evidence trail *(nueva, pase 40 — EMEA, and it exists because the method changed mid-year)*

**The fact.** Euro 7 originally referenced **UN GTR No. 24**; **Del. Reg. (EU) 2026/1214 of 9 June
2026** substitutes **UN R179** for M1/N1. 🔴 **A test report from H1 2026 and one from today cite
different instruments for the same duty**, and UN R179's own entry-into-force date has **four
conflicting values, one of which is the literal placeholder `XX September 2026 (TBC)`** (`N346`).

**Wiring.** On a platform the client already runs — **[traccar/traccar](https://github.com/traccar/traccar)**
(Apache-2.0, 8,305★) for the vehicle-side register, or the Fleet app of
**[odoo/odoo](https://github.com/odoo/odoo)** for the supplier-side one (🔴 **resolve Odoo's
`NOASSERTION` badge with `P608` before quoting it**) — model **one row per (brake variant × vehicle
configuration × test event)** carrying: method instrument (**GTR 24 | R179**), instrument version,
test date, cycle, measured mg/km, **which of the four limits applies**, and the report artefact hash.
📌 **Do NOT promise in-vehicle monitoring. There is no brake-particulate signal in
[COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) and that
is correct — the quantity is not observable on a bus (`N341`).**

**Deliverable:** the evidence trail plus a **method-transition note** stating, per report, which
instrument governed it. **When the R179 date finally resolves, the client re-labels rows instead of
re-testing vehicles.**

## P612 🆕 — Make the LATAM artefact visible *(nueva, pase 40 — LATAM first, and it inverts this KB's standing LATAM argument)*

**The fact.** [atmoschem/vein](https://github.com/atmoschem/vein) (51★, R+Fortran+OpenMP vehicular
emission inventories) and [atmoschem/eixport](https://github.com/atmoschem/eixport) (29★) are
**genuinely MIT**, carry `COPYRIGHT HOLDER: SERGIO ALEJANDRO IBARRA ESPINOSA` in their 62-byte
stanzas, and **read `NOASSERTION` to every licence tool in the industry** (`N342`, `N344`).

**Wiring.** 1. Run `P608` to produce a written, byte-cited licence determination. 2. Contribute the
machine-readable declaration upstream — an SPDX identifier the ecosystem's scanners read — so the
`NOASSERTION` disappears **at the source** rather than in one client's spreadsheet. 3. Stand up a
maintained build and a support posture around it. 4. Use it where it is **right** — the city-scale and
fleet-scale emission question — and **never** for the type-approval question (`P609` fails it at
SCOPE).

🥇 **The pitch, and it is not a compliance pitch:** the regional team already maintains production
code in exactly this domain, under a permissive licence, and gets no credit for it because of a
62-byte file. **Fix the 62 bytes, then wrap the EMEA conformance question around a LATAM-authored
core.**

## P613 🆕 — The unversioned-grant escalation *(nueva, pase 40 — North America first, and it is a one-page deliverable with a named artefact)*

**The fact.** [USEPA/EPA_MOVES_Model](https://github.com/USEPA/EPA_MOVES_Model) (109★) — the
authoritative North American source of brake-wear emission factors — is licensed by a **183-byte,
two-line file** naming **"the GNU General Public License (GPL)" with no version** (`N343`).
🔴 **GPL-2.0 is incompatible with Apache-2.0; GPL-3.0 is compatible.** The omitted character decides
whether the model may enter a commercial stack, and **the repository cannot answer it.**

**Wiring.** 1. `P608` classifies the row `UNVERSIONED_REFERENCE` and **escalates instead of
filtering**. 2. Write the determination request to the owner — for a US federal repository that is a
public, citable channel, which makes the answer reusable by every later client. 3. In parallel, scope
the fallback: a **clean-room reimplementation of the brake-wear factor module** against the published
method, which is **free to read** (UN R179 / GTR 24 are published by UNECE at no charge — ✅ this is
why the pass's sealed prediction of a *price* gate failed). 4. Deliver both as a decision memo:
**"ask, or rebuild, and here is what each costs."**

📌 **Generalise it: any grant that names a licence FAMILY without a version is an escalation, not a
classification. `AGPL`, `LGPL`, `GPL`, `CC` and `BSD` all have mutually incompatible members.**

## 🔊 New on 2026-12-11 (twenty-ninth pass, pase 39) — **P602–P607**, the mandated minimum-sound (AVAS) plane (**the first plane where the regulated quantity has a conforming open implementation — so for once the recipes start from something that works rather than from an absence**)

> **Every repo named below was probed live this pass** (`git ls-remote --exit-code --symref`,
> 15/15 `rc=0`, two invented controls `rc=128`) and **every licence was byte-read** from
> `raw.githubusercontent.com` with its size and `sha256₁₂` recorded in `agents/top.md` and
> `repos/foundations.md`. ⚠️ **Six of the nine on-plane artefacts carry NO licence file at any of
> six candidate names, so the recipes below use only the three that do.**

## P602 🆕 — The two-approval AVAS evidence pack *(nueva, pase 39 — EMEA **and** North America together, because the whole value is that they disagree)*

**The problem the client actually has.** One vehicle, one alert sound, **two type approvals**. The
US measures **thirteen one-third-octave bands** against **FMVSS No. 141**'s five tables; the EU
requires, on top of band levels, that the pitch **shift with road speed** (UN R138 **para 6.2.3**,
*more than 0.8 % per km/h*). **These two pull in opposite directions** and the only conforming open
implementation in the world resolves the conflict by ignoring one of them (`§211`, `N330`).

**Wiring.**
1. **Generator + reference tables** —
   [`elecnix/ev-sound-synth`](https://github.com/elecnix/ev-sound-synth) (**MIT**, `1 075 B`,
   `e16acc951fb7`). Take `evsound/fmvss141.py` as the table of record (**2 940 B**,
   `0a48ab66e8f1`) and `evsound/verify.py` as the pass/fail shape. It already encodes the four-band
   option, the ≥9-of-13 span rule and the 3 dB step.
2. **Analysis** — [`pyfar/pyfar`](https://github.com/pyfar/pyfar) (**MIT**, `1 068 B`) for the
   fractional-octave filter bank; it is the live successor to the three-years-stale
   `python-acoustics`.
3. **Measurement geometry** —
   [`LCAV/pyroomacoustics`](https://github.com/LCAV/pyroomacoustics) (**MIT**, `1 131 B`, 2 027★)
   to model R138's **2 m** and **7.5 m** microphone positions.
4. **I/O** — [`bastibe/python-soundfile`](https://github.com/bastibe/python-soundfile)
   (**BSD-3-Clause**, `1 512 B`) for WAV at a declared bit depth.
5. **The gate** — `compose/code/p1082-avas-band-retention/` (this pass, 48/0) answers the one
   question the client cannot answer: **at what road speed does our glide carry a tone out of the
   band we certified it in?**

**The deliverable is two documents and one harness**, not a sound: a US band-table conformance
report, an EU shift-rate conformance report, and **a written statement of which clause the shipped
tuning favours**. ⚠️ **Assumption that must be stated to the client: the EU band minima were never
read (`G1082-4`) — only the US tables were, and only as a third party's transcription
(`G1082-2`).**

## P603 🆕 — The band-retention gate as a CI check *(nueva, pase 39 — base, global, and it is 48 assertions of pure standard library)*

**What it is.** `python3 -I avas_band_retention.py` from
`compose/code/p1082-avas-band-retention/`. **PASS=48, FAIL=0.** No network, no dependencies, every
regulatory constant in `snapshot_tables.json` (**2 293 B**, `82425d1b5223`) and none in the code,
so a mutation has exactly one place to bite.

**What it decides, for any candidate tuning:**

| Input | Output |
|---|---|
| a shift rate in %/km/h | the speed change a band-centred tone survives — **14.4983 km/h** at 0.8 %/km/h |
| a mandated speed window | whether the tone leaves its band **inside** the window, and by what margin — **0.5017 km/h** for R138's 5–20 |
| a window width | **the critical rate** above which the exit is unavoidable — 0.77314 / 0.57929 / 0.38582 %/km/h for 15 / 20 / 30 km/h |
| a chosen four-band set | non-adjacency, span ≥ 9 of 13, and **the per-band dB cost of gliding into the next set** (`+2, 0, 0, −2`, net zero) |

🟢 **Mutation-tested, because a test that never fails is not a test**: rate `0.8 → 0.77` → **FAIL=4**;
window `[5,20] → [0,20]` → **FAIL=3**; 315 Hz stationary `39 → 44` → **FAIL=6**; the chosen set made
adjacent → **FAIL=2**; restored byte-identically → **48/0**. **Nine negative controls each fail with
their own diagnosis**, including the fraction-for-percentage slip that would otherwise have returned
**1 445 km/h** with a straight face.

**Where it goes in an engagement:** the supplier's tuning changes, the harness runs, and the
question *"does this still pass the band we certified?"* is answered in milliseconds instead of a
bench booking.

## P604 🆕 — Pick the four bands by acoustic cost, not by how the table looks *(nueva, pase 39 — global, and it is the cheapest engineering win on the plane)*

**The trap.** FMVSS 141's minima are **A-weighted**. A designer reading the table picks the bands
with the lowest printed numbers and the apparent hard band is **1250 Hz** (1000 Hz at 20 km/h).
**Remove the weighting and 315 Hz is the hardest band at all five conditions**, hiding **4.2 dB**
at stationary (`§213`, `N333`).

**Wiring.** `pyfar` for the filter bank; the A-weighting closed form from
`avas_band_retention.py` (anchored so `A(1000) = 0` to within `1e-6`; `A(315) = −6.60 dB`,
`A(5000) = +0.55 dB` against **+0.5** in the published IEC 61672-1 nominal table — a 0.05 dB
rounding difference, **both reported**); then rank the thirteen bands by `minimum_dBA − A(f)` and
choose four non-adjacent ones spanning ≥ 9.

**Why it is billable.** The amplifier, the transducer and the thermal budget are all sized in
**watts**, not in dB(A). **Choosing the four bands on the A-weighted table over-specifies the
low-frequency driver by up to 4.2 dB** — and the 315 Hz band is the expensive one to reproduce in a
small automotive speaker, which is exactly where that error lands.

## P605 🆕 — The `NONE-OF-6` licence gate, and why it needs TWO instruments *(nueva, pase 39 — base, global, and it generalises off this plane)*

**The finding it comes from.** Six of nine on-plane artefacts have **no licence file at any of**
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING`, `LICENSE.rst` — and they include the
two a proposal would most want: the **FMVSS-141 compliance analyser**
([`csteinmetz1/ev-sound-analysis`](https://github.com/csteinmetz1/ev-sound-analysis)) and the only
**automotive-grade** unit
([`AKNIN2001/FIAMM-AVAS---GEN2-S32K144-Project`](https://github.com/AKNIN2001/FIAMM-AVAS---GEN2-S32K144-Project))
(`§219`).

**The gate, and the trap inside it.**
1. `raw.githubusercontent.com` over the six names → `NONE-OF-6` or a byte-read file.
2. ⚠️ **`NONE-OF-6` alone is not a finding** — an invented repository returns `NONE-OF-6` too. **It
   must be paired with an independent `git ls-remote --exit-code`**: `rc=0` + `NONE-OF-6` = *alive
   and unlicensed*; `rc=128` + `NONE-OF-6` = *not there*. (Pase 38's `§199`, now load-bearing.)
3. Then **read the bytes, never the API label**. This pass: `NOASSERTION` on a correct MIT grant
   with a scope note (`§208`), and **`MIT` on a file whose copyright holder is still
   `[The pyfar developers]`** (`§209`). **Neither size, nor hash, nor the API verdict substitutes
   for reading the tramo.**
4. Use the byte-band `1 032–1 094 B` **only** as an *appended-text* detector — it flagged the file
   with the material carve-out and cleared the one with unfilled placeholders (`§210`).

## P606 🆕 — The "compliance without duty" evidence pack *(nueva, pase 39 — LATAM first, and it inverts this KB's standing LATAM argument)*

**The situation, measured.** No Brazilian minimum-sound instrument was found; CONTRAN Res.
**1 021/2026** (**2026-05-28**) governs heavy diesel→electric **retrofit** and reaches noise only
by reference to environmental limits. **Yet Brazilian-market EVs carry AVAS** — because they are
the same designs homologated for the EU, the US and China (`§217`, `N340`).

**Why that is a sale rather than a shrug.** On every other plane this KB has mapped, LATAM shows
**absent duty and absent capability**. Here the **capability arrived without the duty**, exported by
homologation. So the client already ships a compliant alert into a market that does not ask for
one — and **has no document saying so**.

**Wiring.** `P602`'s harness, run **in reverse**: instead of proving conformance to a local rule,
produce the **portability statement** — which jurisdiction's tables the shipped tuning clears, which
clause it favours, and what would change if CONTRAN adopts UN R138 by reference (which a trade
source says it has been trending toward, **unverified, `G1082-11`-adjacent**). ⚠️ **Deliberately
scoped as a *readiness* pack, not a compliance claim: there is no Brazilian duty to comply with
today, and saying otherwise would be inventing a deadline.**

## P607 🆕 — The AVAS-actuator misuse audit *(nueva, pase 39 — APAC first, and the compliance risk is a third-party app rather than the OEM's design)*

**What surfaced.** [`zzj198998/VehicleHailer-Android`](https://github.com/zzj198998/VehicleHailer-Android)
(11 561 KB, pushed 2026-05-15, **no licence file**) drives the **mandated AVAS loudspeaker** to
broadcast arbitrary voice outside the vehicle (无心车机喊话). **Every instrument on this plane
regulates what the AVAS must emit; none regulates what else may be emitted through the same
transducer** (`§220`).

**The audit.** For a connected vehicle whose AVAS amplifier is reachable from the infotainment
domain: enumerate what can address that transducer, and test whether third-party audio can (a)
**mask** the mandated alert, (b) **replace** it, or (c) make it **confusable** — the R138 clause
that would bite. Build it on `pyfar` (band analysis of what actually leaves the speaker) +
`python-sounddevice` (**MIT**, `1 063 B`) for capture, with `P603`'s gate as the pass criterion.

⚠️ **Scope honestly.** I did **not** read this app's code to establish *how* it reaches the
speaker, and **no source found addresses the confusability clause** for third-party audio. **This
recipe is a named risk with a named test, not a demonstrated vulnerability** — and it is the first
plane in this KB where the compliance exposure sits in an app store rather than in a type-approval
file.

## 🔋 New on 2026-12-11 (twenty-eighth pass, pase 38) — **P596–P601**, the mandated battery-durability (SOCE / SOCR) plane (**a plane with no gate: the barrier is a definition, so the margin decays faster than on any plane this KB has mapped**)

**Read before using any of these.** The duty is **UN GTR No. 22** (two on-board monitors, **SOCE** and
**SOCR**) as implemented in the EU by **Regulation (EU) 2024/1257 (Euro 7)**: **80 % SOCE to
5 y/100 000 km and 72 % to 8 y/160 000 km** for M1, **75 %/67 %** for N1, applying to **new types from
2026-11-29**. ⚠️ **No primary normative text was read this pass** — `eur-lex.europa.eu` is unreachable
on both available channels (`G1081-1`) — **so put the threshold table in the SOW as a client-confirmed
input, not as a Globant assertion.** 🔵 **And draw this boundary in the first meeting: we are not
selling a battery model. We are selling the mapping from the number the client's BMS already computes
to the number a type-approval authority accepts, plus the evidence that the mapping holds within a
stated tolerance.**

## P596 🆕 — The SOCE monitor as an extension of a BMS the client already runs *(nueva, pase 38 — EMEA first, and it is deliberately NOT a greenfield build)*

**When.** The client has an electrified M1/N1 programme facing Euro 7 type approval, and a BMS.

**Wiring, named concretely.** Start from **[foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2)**
(**BSD-3-Clause** software, 525★, 22 874 KB, pushed 2026-10-08) — or
**[LibreSolar/bms-firmware](https://github.com/LibreSolar/bms-firmware)** (**Apache-2.0**, 280★, pushed
2026-12-08) where the target is Zephyr and a bq769x2/ISL94202 front-end. foxBMS already carries **two**
state-estimation tables, `se_tableSocEstimation` and `se_tableSohEstimation`, in
`src/app/application/algorithm/state_estimation/` — **so the monitor is a THIRD table beside two that
exist, not new architecture** (`§199`). Feed its calibration from
**[pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM)** (BSD-style) for the physics and
**[TRI-AMDD/beep](https://github.com/TRI-AMDD/beep)** (Apache-2.0) + **[jepegit/cellpy](https://github.com/jepegit/cellpy)**
(MIT) for the cycling-test ingestion that a durability family needs.

**What makes it billable.** `"state of certified energy"` returns **0 repositories worldwide** and
`SOCE SOCR` returns **0** (`§188`): there is no reference implementation to be compared against, and
the client's own engineers will have searched for `SOH` and concluded the opposite (`N318`).
⛔ **Do NOT start from [diyBMSv4](https://github.com/stuartpittaway/diyBMSv4)** however high it ranks —
**Creative Commons Attribution-NonCommercial** (`§194`) — **or from [vesc_bms_fw](https://github.com/vedderb/vesc_bms_fw)**
unless copyleft is a deliberate architectural choice (GPL-3.0, and ECU firmware is exactly what it
reaches).

## P597 🆕 — The short-token audit: three collision mechanisms, and the fleet's own control catches only one *(nueva, pase 38 — base, global, and it supersedes the habit it came from)*

**Why.** pase 37 `§180` established the invented-same-shape control for queries under six characters.
This pass measured **three** mechanisms for one four-character acronym and the control sees only the
second:

1. **Domain-internal prefix.** `SOCE` in battery code is always `SocEstimation` — state of **charge**
   estimation — because the index is **case-insensitive** (`§189`).
2. **Word-prefix in unrelated domains.** `SOCEval`, `SOCEntity`, `SoCET`, `socelec`, `LaserWebSocekt`
   — this is what the invented-string floor was built for, and `SOCE` 1 015 vs `KOCE` 333 still clears
   it (`§191`).
3. **Generator replication.** One accidental substring inside a shared embedded asset, copied by a
   generator into N files, reports as **N** (`§190`). **Invented controls return 0 here, so the floor
   certifies the false non-zero as signal.**

**The gate, in order, and it is three cheap steps:**
```
1. QUERY THE WORDS, NEVER THE ACRONYM.      "state of certified energy", not SOCE
2. READ THE PATHS BEFORE THE COUNT.          all hits under one generated path pattern => count is 1
3. TWO POSITIVE CONTROLS PER REPOSITORY.     one name-derived, one domain-derived
                                             both 0 => UNMEASURED, never "empty"
```
🟢 **Step 3 removed a third of my sample this pass** (`microsoft/BatteryML` and `NREL/BLAST-Lite`: both
live, both unindexable, denominator 6 → 4 — `§192`). 🟢 **Step 2 is new and no earlier pass has it.**

## P598 🆕 — The binding-checkpoint calculator, shipped and re-run *(nueva, pase 38 — global, and it is the cheapest technical deliverable on the plane)*

**Ship `compose/code/p1081-soce-checkpoints/`** — standard library only, **no network call, no
credentials**, one **pinned threshold snapshot**, re-run from its committed path. It answers two
questions a cell-selection meeting actually asks:

- **Which limb governs?** All eight checkpoints of all four regimes lie on **one ray of 20 000 km/y**,
  so one crossover mileage decides it for both checkpoints at once (`§195`).
- **Which checkpoint binds?** `p* = ln(fade₂/fade₁)/ln(t₂/t₁)` — **0.7159** for Euro 7 cars, **0.5907**
  for vans, **0.8627** for the UN baseline (`§196`). Feed the client's own measured fade exponent and
  the answer is immediate; at `p = 0.5` the 5-year checkpoint binds, at `p = 1.0` the 8-year one does.

**How to sell it.** Not as a tool — as **the first slide**: *"your 8-year number and your 5-year number
are not two requirements, and which one your programme is actually optimising against depends on a
number nobody has written down. Here it is for your chemistry."* 🔵 **It also prices the van programme
correctly, which a threshold table read naively gets backwards (`N322`).**

## P599 🆕 — The `NOASSERTION` triage gate, now with six causes and one new false-positive class *(nueva, pase 38 — base, global; extends P592)*

**P592 shipped five causes. Add the sixth and re-run the gate over this KB's `NOASSERTION` rows:**

| # | Cause | Example found | What the file actually is |
|---|---|---|---|
| 6 | **Licence *index*** | `foxBMS/foxbms-2`, 525★, `1 185 B`, `0a8714c7c7eb` | **no licence text at all** — SPDX ids + pointers to `BSD-3-Clause.txt` (software) and `CC-BY-4.0.txt` (hardware/docs) |

**And the class that matters commercially more than the cause:** `NOASSERTION` concealed a
**Creative Commons Attribution-NonCommercial** licence on the plane's most-starred artefact
(`diyBMSv4`, 1 148★ — `§194`). 📌 **The gate must therefore be: `NOASSERTION` ⇒ read the file ⇒ and
classify into {permissive, copyleft, **non-commercial / not-open-source**, index, declaration}. The
fourth bucket is the one that kills an engagement, and the API never shows it.** 🔵 **Every cause found
so far is a file MORE structured than a pasted blob — rigour is what breaks the classifier.**

## P600 🆕 — One artefact, four regional arguments, and two of them are arguments NOT to sell conformance *(nueva, pase 38 — global, and it is a sales-qualification pattern)*

| Region | Instrument | What to sell |
|---|---|---|
| **EMEA** | Euro 7 / Reg (EU) 2024/1257, new types **2026-11-29** | **Conformance.** The only regime in force, and the deadline has passed for new types |
| **North America** | ACC II — stricter numbers (80 % of certified range at 10 y/150 000 mi for MY2030+) **and a monitor accuracy tolerance (8 pp → 5 pp)**; waiver disapproved under the CRA in 2025, litigation pending | ⛔ **Not conformance — READINESS.** Build the instrument, do not promise the legal outcome (`N323`, `N324`) |
| **APAC** | China GB 38031-2025 is **safety**, not durability; Japan/Korea/India transposition **unsearchable** | ⛔ **Do not sell GTR 22 conformance here.** Sell safety-standard work where it exists and say plainly that the durability duty was not established (`N327`) |
| **LATAM** | **No enacted duty.** Rota 2030 has no BEV battery-health requirement; INMETRO Portaria 301/2021 is battery *safety* | **Bill the determination** (see `P595`), then the capability — not the compliance |

📌 **The same SOCE monitor serves all four. Only one of the four is a compliance sale, and saying so in
the first meeting is what distinguishes this from a vendor pitch.**

## P601 🆕 — The monitor-accuracy evidence harness *(nueva, pase 38 — North America + global, and it is the clause that is actually hard)*

**The insight.** Every regime states a **threshold**; only North America states a **tolerance on the
estimate**, and the UN draft states a **family acceptance rule**. Those two are the engineering work:

```
ACC II (drafted, enforceability contested):
    MY2026-2028  <=30% of the test sample may report SOH more than 8 pp above measured UBE
    MY2029+      the same bound tightens to 5 pp
UN GTR 22 (EVE-97-09e, DRAFT wording):
    a battery durability family FAILS if <90% of monitor values meet the criteria
```

**The harness.** Ingest cycling data with `beep`/`cellpy`; compute the reference quantity from measured
usable energy; compute the monitor's reported value from the BMS under test; emit the **sample
distribution of (reported − measured)** and the **family pass/fail at the 90 % rule**. 🟢 **Zero open
implementations exist (`§200`)**, the procedures are published, and the output is exactly the evidence
pack a type-approval authority asks for. ⚠️ **Both quoted rules are from secondary sources or draft
documents — carry the citation, never present the numbers as settled (`G1081-1`, `G1081-6`).**

## 🔧 New on 2026-12-10 (twenty-seventh pass, pase 37) — **P589–P595**, the mandated-RMI-access plane (the gated asset is the repairer's LEGAL IDENTITY, so half of this plane cannot be built at all)

**Read before using any of these.** The duty is **Regulation (EU) 2018/858, Annex X**; the
security-related subset runs through the **SERMI** scheme. **Draw the boundary in the first meeting
and put it in the SOW:** a national **Conformity Assessment Body** accredits the independent
operator and authorises its *named technicians*; a **Trust Centre** issues the certificates and
tokens. ⇒ 🔴 **No software a studio writes can obtain, forge, pool or resell that credential. Every
recipe below is on the operator's side of the gate, or it is a tool the accredited operator runs
itself.** **Promise the workflow around the credential; never promise the credential.**

⚠️ **Licence reality on this plane, and it is the inverse of the usual advice.** The most-starred
pass-thru artefacts are **GPL-3.0** (`OpenVehicleDiag` 1,047★, `OpenJ2534` 447★, `ecutools` 371★,
`LibreTuner` 125★); the permissive members are the small tail (`NikolaKozina/j2534` BSD-3-Clause
**61 KB**, `keenanlaws/Python-J2534-Interface` MIT **177 KB**, `bad-antics/blackflag-ecu` MIT
**74 KB**). **Say the trigger verb out loud: GPL-3.0 fires on DISTRIBUTION, so a hosted diagnostic
service is clean and a tool shipped to a workshop is not — and on this plane the client's product is
usually the shipped tool.** **LGPL-3.0 (Odoo) fires on LINKING; AGPL-3.0 (Fleetbase, Open5GS) fires
on SERVING.**

## P589 🆕 — The accreditation-readiness pack for an independent operator *(nueva, pase 37 — EMEA, and the honest first deliverable is not software)*

**The situation.** A workshop chain wants security-related RMI access. **It cannot have it until a
CAB approves it**, and the UK implementation adds **criminal-record checks on technicians** at
onboarding.

**Wire it.** (1) An intake model of the SERMI applicant record — company identity, premises,
insurance, the technician roster, and per-technician authorisation state with expiry. Hold it in
**[Odoo](https://github.com/odoo/odoo) (LGPL-3.0, byte-read — the API says `NOASSERTION`)** as custom
models, reached **out of process over XML-RPC/REST so the LINKING trigger never fires**.
(2) A document-completeness gate that refuses to submit an incomplete pack. (3) A renewal calendar
keyed to each technician's authorisation expiry — **the operational failure mode is a lapsed
technician, not a lapsed company**. (4) An audit log of every security-related lookup, because the
scheme's value to the OEM is traceability.

**Deliverable one is a two-page memo naming the client's national CAB and the current cost line**
(third-party pricing seen 2026-11: SERMA ≈ **€249/yr** per business plus **€49/yr** per technician;
Certival ≈ **€379 + €479 + €279** — **vendor figures, not regulated tariffs, `G1080-3`**).
🔴 **Do not quote a go-live date for a country without checking the scheme's own registry: the
country list moved twice in 2026 and this KB could not reach the primary source (`G1080-1`).**

## P590 🆕 — The pass-thru diagnostic service, built on the copyleft tier *on purpose* *(nueva, pase 37 — global, and the licence choice is the architecture)*

**The situation.** The client wants a diagnostic capability. The good open artefacts are GPL-3.0.

**Wire it.** Deploy **[rnd-ash/OpenVehicleDiag](https://github.com/rnd-ash/OpenVehicleDiag)
(GPL-3.0, 1,047★, 2,799 KB)** and/or
**[jakka351/OpenJ2534](https://github.com/jakka351/OpenJ2534) (GPL-3.0, 447★, 3,327 KB)** **as a
hosted service the workshop reaches over the network**, with the J2534 adapter driven by a thin
on-premises agent built from **[keenanlaws/Python-J2534-Interface](https://github.com/keenanlaws/Python-J2534-Interface)
(MIT, 177 KB)** or **[NikolaKozina/j2534](https://github.com/NikolaKozina/j2534) (BSD-3-Clause,
61 KB)**. ⇒ 🟢 **The copyleft code never leaves the studio's servers, so DISTRIBUTION never happens;
the permissive code is the only thing installed on client hardware.** 🔴 **Invert this — ship the
GPL-3.0 artefact to the workshop — and the client owes source to every workshop it ships to.**

## P591 🆕 — The AIS-140 telematics build that starts from the platform, not from the standard *(nueva, pase 37 — APAC / India)*

**The situation.** An Indian fleet or OEM needs AIS-140 telematics. The instinct is to search the
standard's number. **Do not: that census returns 12 zero-star repositories, two of them empty.**

**Wire it.** Start from **[traccar/traccar](https://github.com/traccar/traccar) (Apache-2.0, 8,292★,
28,808 KB, pushed 2026-12-08)**, which already decodes the protocol as
`src/main/java/org/traccar/protocol/ItsProtocolDecoder.java` (**11,928 B**, HTTP 200). Bench it
against **[cB-Sigma/trackers-sim](https://github.com/cB-Sigma/trackers-sim) (Apache-2.0, 142 KB)** as
a device simulator, and keep
**[Divyansh71421/AIS140-Telematics-Backend](https://github.com/Divyansh71421/AIS140-Telematics-Backend)
(Apache-2.0, 310 KB)** as a reference for the element set. **Both are 0★ — they are references, not
dependencies.**

🔴 **Line item one is a conformance audit, not a feature.** `G1080-8` is open: this pass proved the
decoder *exists* and that its tests carry real `AIS140` device payloads; **it did not prove the full
mandated element set is covered.** **That audit is the billable finding, and it is cheap because
Traccar's protocol tests are already in the repository.**

## P592 🆕 — The `NOASSERTION` triage gate, now with five known causes *(nueva, pase 37 — base, global, and it belongs in CI)*

**The situation.** `NOASSERTION` is not "unlicensed". Across this KB it has now covered **nine**
distinct realities. **Triage before the lawyer, not after.**

**Wire it** as a CI step over the dependency manifest: for every dependency whose API `spdx_id` is
`NOASSERTION`, fetch `LICENSE`/`COPYING`/`LICENSE.txt` with `curl -s -o FILE -w '%{http_code}'`,
then classify by **counting markers, never by cutting on a `find()`**:

| Cause | Signature in the bytes | Real licence | Seen in |
|---|---|---|---|
| Debian DEP-5 manifest | line 1 `Format: …copyright-format/1.0/`, `License: X` field | as declared (**MPL-1.1**) | `freeswitch` (pase 37) |
| Prose declaration + bundled text | `"published under the … LICENSE, Version 3"` then the text | **LGPL-3.0** | `odoo` (pase 37) |
| Permissive + attributive clauses | canonical body, extra provenance paragraphs, `you may not` = 0 | **Apache-2.0** | `OpenOLAT` (education) |
| Two licences in one file | both families' markers > 0 | the stricter one | `openeducat` (education) |
| File absent | all candidate names 404, with a control | **unknown — do not assume** | `openSIS` (education) |

🟢 **Assertions that make this safe:** `assert j > i` after **every** `find()` (a silent `-1`
returns a plausible-looking slice and a confident wrong verdict); `grep -cw 'MIT License'` rather
than `grep -c 'MIT'` (**`MIT` is a substring of `PERMITTED` and `LIMITED`, so the bare form returns
≥4 on every GPL file ever written — `§184`**); and treat **HTTP 422 as "vocabulary unknown", never
as `0`** (`§186`).

## P593 🆕 — The three-control census, promoted from a habit to a gate *(nueva, pase 37 — base, global, and it is the cheapest item in this file)*

**The situation.** This fleet publishes counts as arguments. **Pase 37 caught a count of 205 whose
true value is 0, and education's `p1078` caught three zeros whose true values were positive.**
Neither failure had a symptom: healthy instrument, passing positive control, real population behind
it.

**Wire it** as a function every census must call, refusing to emit a number that has not passed all
three:

1. **A positive control that PASSES** in the same session (`topic:automotive` → 3,755).
2. **A negative control with the SAME SHAPE as the query** — invented, same length, same
   punctuation, same diacritics. For an acronym this is the whole finding: `ZERMI` **31**, `QERMI`
   **11**, `XERMI` **9**, `VERMI` **1,711**, `KERMI` **1,092**, `JERMI` **154** against `SERMI`
   **205**.
3. **The suspicious clause IN ISOLATION** — drop each qualifier in turn to learn which one carries
   the zero (education `§175`: `topic:lms` → 1, `+license:apache-2.0` → 0 ⇒ *the field*, not the
   topic).

🔴 **Plus the two rules pase 37 adds.** **(a) Any query under six characters needs rule 2 before it
may be published at all.** **(b) Before a count becomes a claim about a population, READ THE TOP TEN
BY STARS BY NAME** — that single step would have caught both `SERMI` (205 → 0) and `"AIS 140"`
(72 → 12), in about ninety seconds each.

## P594 🆕 — The census that asks for the protocol, not the regulation *(nueva, pase 37 — base, global, and it corrects thirty-six passes of this KB at once)*

**The situation.** `pase 36` searched `"AIS 140"` and concluded the best available base was among the
72 results. **The best base was `traccar/traccar`, which names the standard only in a test file.**

**Wire it** as a two-axis census, run both ways and reconciled:

- **Axis A — the instrument:** the number, the quoted number, the unhyphenated form
  (`AIS-140` 79 / `"AIS 140"` 72 / `AIS140` 15). **Returns hobbyists and compliance scratch work.**
- **Axis B — the protocol / the engineering noun:** the wire format, the decoder class, the
  transport (`J2534` 239, `topic:obd2` 881, `topic:uds` 342, `DoIP automotive` 67). **Returns the
  platforms.**
- **The join:** for each platform on axis B, probe the instrument *inside* it with `search/code` and
  **attribute by the PATHS the response returns, never with `path:`** — `path:` anchors to the start
  of the repository root, so an intermediate component never matches (education `§177`).

🟢 **The output is the sentence a proposal needs:** "the mandated protocol is already implemented in
an Apache-2.0 platform with 8,292 stars, and the open repositories that carry the regulation's name
are twelve hobby projects at zero stars, two of them empty."

## P595 🆕 — LATAM: bill the determination of whether a duty exists *(nueva, pase 37 — LATAM, and the deliverable is a legal reading)*

**The situation.** **Brazil has no enacted vehicle right-to-repair law.** `PL 5.092/2026` was
introduced in the **Senate on 2026-08-17** (Sen. Leila Barros, PDT/DF) and would preserve the factory
warranty when an owner uses an independent repairer with specification-compliant parts; a second
bill, **`PL 927/2026`**, reportedly obliges manufacturers and importers to publish technical repair
information — **but that number is unconfirmed and may be a typographical error in the single outlet
that carried it (`G1080-6`)**. **Mexico: no vehicle-specific instrument located.**

**Wire it.** (1) Resolve both bill numbers against the Senado and Câmara registries **by number**,
and record which chamber, which committee and which date. (2) State plainly whether a duty exists
**today** (it does not) and what the obligation would be **if enacted**. (3) Only then scope
software. 🟢 **The first deliverable is a two-page memo, and it is honestly billable: the aftermarket
alliance has been asking for this law for years and no vendor can currently tell a client what it
requires.** 🔴 **Refusing to build until the instrument is identified is the feature, not a delay —
the same shape as `P580` (Brazil / AEB) and `P588` (eCall).**

**Boundary, unchanged across P589–P595 and consistent with pase 19 and education's pass 19:**
**the agent computes, assembles and recommends; the accredited human is the one the scheme trusts.**

## 🆘 New on 2026-12-09 (twenty-sixth pass, pase 36) — **P582–P588**, the mandated-eCall plane (the compliance artefact is a FILE and its encoding is PAYWALLED, so every recipe here starts by buying a standard — and the open supply is all on the side of the duty your client is probably not on)

**Read before using any of these.** The duty (Regulation (EU) **2015/758**, **UN R144**) binds the
**vehicle manufacturer** and its artefact is the **Minimum Set of Data**, defined by **EN
15722:2020**, which is **paywalled** (**1,385 SEK** PDF at SIS; BSI/ANSI previews are front matter
only). **No recipe below can be executed without purchasing EN 15722 and, for the packet-switched
path, EN 17184 / EN 17240.** That purchase is **line item one**, and it is also the engagement's
durable edge, because the open-source world structurally has not read those documents —
`"EN 15722"` → **1** repository, `"EN 16454"` / `"EN 17184"` / `"EN 17240"` → **0 each**.

⚠️ **Licence reality on this plane, and it is unusually hostile.** The three most-starred on-plane
artefacts (**123★** between them) carry **no licence file at all**. Of the repositories that do
carry files, one is **PolyForm Noncommercial** and one is a **counterfeit MIT** with a **"No evil
use"** field-of-use clause. **The only usable on-plane permissive artefact is
`rizwan3659/ecall-router` (MIT, 1,068 B / `9abdd54d67d6`), at zero stars.** Everything else usable
is **receiving-side** infrastructure under **GPL-2.0 / AGPL-3.0 / LGPL-2.1**. **Say the trigger verb
out loud in the proposal: GPL-2.0 (Kamailio) triggers on DISTRIBUTION so a hosted fork is legal;
AGPL-3.0 (Open5GS, ng112-js) triggers on SERVING so it is not.**

## P582 🆕 — The MSD conformance bench, built from the paid standard down *(nueva, pase 36 — base, global)*

**The deliverable:** a reproducible bench that generates, transmits, receives and validates an MSD,
so a manufacturer can demonstrate conformance without hand-building a test rig per campaign.

**Wire it:**
1. **Buy `EN 15722:2020`** (and `EN 16072`, `EN 16454`). Transcribe the MSD field list and its ASN.1
   **PER** encoding into a **machine-readable schema you own** — this artefact is the engagement's
   core IP precisely because it cannot be lifted from GitHub.
2. **Stand up the transport** with [`herlesupreeth/docker_open5gs`](https://github.com/herlesupreeth/docker_open5gs)
   (**598★**, API BSD-2-Clause) — open5gs + **IMS** + eNB/gNB/NR-UE in Docker. This is the cheapest
   standing packet-switched eCall bench in existence and the **only** one measured.
3. **Terminate the call** on [`kamailio/kamailio`](https://github.com/kamailio/kamailio) (**3,019★**,
   **GPL-2.0** read from file, pushed the day of this pass). **GPL-2.0 triggers on distribution**, so
   a hosted bench may carry private routing logic.
4. **Carry location** with [`dec112/pidf-lo-javascript`](https://github.com/dec112/pidf-lo-javascript)
   (**MIT**, 1,075 B / `5be5aa380eef`) — **PIDF-LO / GEOPRIV** is the format the call actually
   carries, and this is a genuinely permissive library you may vendor into client code.
5. **Validate** against your schema from step 1, and **fail the build** on any field the standard
   marks mandatory. ⚠️ **Do not seed the validator from `weltond/eCall-MSD-Decoder` or
   `jonesir/ecallmsdperencoder`** — they are the only open MSD implementations and **neither has a
   licence file**. They are legitimate *reading* for an engineer; they are not inputs to a deliverable.

**Boundary:** the bench demonstrates **conformance to your transcription of the standard**. It is
not type approval, and no simulator output is admissible as approval evidence in any region.

## P583 🆕 — The `NOASSERTION` triage gate, and it belongs in CI on every engagement *(nueva, pase 36 — base, global, and it is the cheapest item in this file)*

**Why:** on this one plane, in this one pass, `NOASSERTION` covered **four incompatible commercial
positions** — PolyForm Noncommercial (**forbidden**), a counterfeit MIT (**not open source**),
BUSL-1.1 (**source-available, on a clock**) and plain GPL-2.0 (**ordinary, usable**). A dependency
audit that trusts the field is wrong in both directions.

**Wire it:** run [`compose/code/p1079-licence-identity/`](../code/p1079-licence-identity/) over every
licence file in the dependency tree:

```
python3 -I licence_identity.py $(find vendor -iname 'LICEN[CS]E*' -o -iname COPYING)
```

It classifies by the **normative text** and the **differential clause**, not by size or name:
- **Apache-2.0** → strips the non-normative appendix and reports the **appendix-invariant** identity
  **10,174 B / `69849221bfb9`**. **Necessary**, because two authentic Apache files measured this pass
  are **both exactly 11,357 B with different hashes**.
- **MIT** → requires the **conditions sentence**, not the grant. Grant present + conditions absent ⇒
  `MIT-LOOKALIKE`, and with a field-of-use marker ⇒ `FORBIDDEN`.
- **GPL/AGPL/LGPL** → case-insensitive, on `Remote Network Interaction`. **Never `grep Affero`:
  GPL-2.0 titles its own §13 "Use with the GNU Affero General Public License".**
- **PolyForm / BUSL / SSPL / Elastic / Commons Clause** → flagged as **not OSI-approved**.

**39 invariants, exit 0, stdlib only, no network.** Validated on **13 real licence files / 7
families** this pass. **Gate the build on `FORBIDDEN`; route `REVIEW` to counsel.**

## P584 🆕 — EMEA: the packet-switched eCall remediation, and the date has already passed *(nueva, pase 36 — EMEA)*

**The situation:** **Delegated Regulation (EU) 2024/1180** requires eCall over **packet-switched**
(4G/5G) networks for **new M1/N1 types from 2026-01-01** and **all new vehicles from 2027-01-01**.
**2026-01-01 is in the past.** ⚠️ **Sources conflict** — one trade release puts existing production
types at **2030**, vendor pages give **2026-08-01 / 2027-08-01** — so **the first deliverable is a
dated position paper, not code** (see `intel/market.md`).

**Wire it:**
1. **Settle the date** for the client's exact vehicle categories and approval status. This is a
   reading task on `2024/1180` and `2025/1871`, and ⚠️ **no pass of this KB has read either text** —
   price it as legal-engineering hours, not as research.
2. **Inventory** which of the client's live platforms still assume a **circuit-switched** bearer,
   including the **in-band modem** path (3GPP TS 26.267). 📌 **`"in-band modem"` returns ZERO
   repositories, so nothing here can be bought off the shelf.**
3. **Build the IMS path** on `docker_open5gs` + Kamailio (P582) and route with
   [`rizwan3659/ecall-router`](https://github.com/rizwan3659/ecall-router) (**MIT**) as a
   *reference* for LRF/RDF vs cell-based PSAP routing — it is 0★ and must be read before use, but
   it is the only permissively-licensed artefact on this plane.
4. **Keep the circuit-switched path alive.** PSAPs must keep accepting circuit-switched calls while
   **at least one** circuit-switched network remains in operation in that member state ⇒ **the
   deliverable is dual-bearer, not a migration.** 🔵 **This is the single most common scoping error
   available on this plane: "migrate to NG eCall" is the wrong brief.**

## P585 🆕 — North America: there is no duty, so sell the lapse instead *(nueva, pase 36 — North America, and it is deliberately NOT a compliance engagement)*

**The situation:** **no federal eCall or AACN mandate was located.** Automatic crash notification in
the US is commonly **bundled into paid connected-vehicle subscriptions that expire**, which the
**American College of Surgeons** has publicly criticised — noting the EU has required eCall
**without a paid subscription** since 2018, and that US PSAP-side data transmission is
**"underdeveloped"**. A January 2026 *Journal of the ACS* paper calls for nationwide adoption plus a
standard way to share crash data between automakers, responders and federal agencies. A CES
whitepaper calls adoption **stalled** and a federal mandate **plausible** via Congressional
directive or **NCAP** inclusion.

**Wire it — and note that none of this waits on a regulator:**
1. **The lapse audit.** For a fleet or OEM client: which vehicles have crash notification, which
   have an **expired** trial, and what fraction of the fleet is silent. This is a data exercise on
   the client's own telematics estate and needs **no standard purchase**.
2. **The hand-off schema.** Build the automaker→responder crash-data schema the ACS paper says does
   not exist, using **PIDF-LO** ([`dec112/pidf-lo-javascript`](https://github.com/dec112/pidf-lo-javascript),
   **MIT**) for location so it is interoperable with the EMEA stack rather than parallel to it.
3. **Price it as a product, not compliance.** ⚠️ **Do not represent any of this as satisfying a US
   requirement — there is none.** 🔵 **And position for NCAP: if the mandate arrives via NCAP
   scoring, the client who already has the schema wins the rating, and the audit in step 1 is the
   evidence base for it.**

## P586 🆕 — APAC / China: the GB 45672-2025 readiness position, built while the status is still conflicted *(nueva, pase 36 — APAC)*

**The situation:** **GB 45672-2025**, *On-board accident emergency call system*, is reported
mandatory from **2027-07-01** for all new **M1/N1**. ⚠️ **Its status is CONFLICTED** — MIIT
circulated mandatory automotive standard drafts for comment in **June 2026** while another source
describes it as released. **`紧急呼叫` returns 20 repositories; `GB 45672` was not censused by number
this pass** (`G1079-13`).

**Wire it:**
1. **Settle the instrument.** Confirm the number, status and date against MIIT directly. ⚠️ **This
   pass could not: the egress allowlist blocks every primary source** (see `intel/trends.md` N303).
   **Until then every date in the client deck carries an "attributed" footnote.**
2. **Build to the EU schema, then diff.** The MSD field set is the mature one; build P582's schema
   first and treat GB 45672 as a **delta**, not a parallel build. 🔵 **This is the same move pase 34
   recommended for OBFCM and pase 35 for the AEB envelopes, and it has the same justification: one
   schema, N regional profiles, because a client selling into two regions otherwise pays twice.**
3. **Assume the schemas disagree.** Pase 35's rule stands — where two regions specify the same
   element set independently, **one of them is guaranteed to differ**, so the conformance matrix is
   a deliverable in its own right.
4. ⚠️ **Do not quote the "30 % in 2024 to over 90 % by 2027" penetration figure.** It comes from a
   single promotional source and is declared **not citable** (`G1079-12`).

## P587 🆕 — APAC / India: AIS-140 is the largest on-plane population on this plane, and the gate is the fitness certificate *(nueva, pase 36 — APAC)*

**The situation:** **AIS-140** mandates a **VLTD** (vehicle location tracking device) plus a **panic
button** on covered commercial vehicles, and compliance is enforced **through the fitness
certificate and transport permit** rather than by direct inspection. 🟢 **`"AIS-140"` returns **72
repositories** — the largest population of any instrument name on this plane, and roughly 14× the
whole in-vehicle eCall tier.** ⚠️ **Scope and dates conflict across vendor sources** (all commercial
vehicles vs public-service vehicles only; a **2026-03-31** date from a vendor blog), and a reported
Supreme Court direction said **under 1 %** of transport vehicles had a working device.

**Wire it:**
1. **Enumerate the 72.** ⚠️ **This pass did not** (`G1079-13`). This is the **cheapest high-value
   task on the whole plane** — a population that size very likely already contains a customisable
   base, and nothing else on this plane does.
2. **Join it to the fitness gate.** This KB already has the VAHAN fitness-gate pre-check
   (**P60**, pase 29). 🔵 **AIS-140 plugs straight into it: the panic-button/VLTD check becomes
   another pre-condition on the same gate, so this is an EXTENSION of an existing recipe, not a new
   build.**
3. **Sell the 1 %.** If the non-compliance rate is anywhere near what that report says, the
   addressable work is **retrofit and verification at fleet scale**, not type approval. ⚠️ **Verify
   the figure before putting it in a deck — it rests on one report whose date the source states
   inconsistently** (`G1079-11`).

## P588 🆕 — LATAM: establish whether a duty exists at all, and bill the finding *(nueva, pase 36 — LATAM, and the honest first deliverable is a two-page memo)*

**The situation:** **no eCall mandate was located for Brazil or Mexico.** Market reports call both
"long-term opportunities" contingent on public-safety infrastructure, cellular coverage and
regulatory prioritisation — which is a market assessment, not a legal requirement. ⚠️ **And there is
a live unknown that could overturn this: a Portuguese-language item dated 2026-06-17 about an SOS
function possibly ceasing to work in ~6.4 million cars was returned as a HEADLINE ONLY and not
read** (`G1079-9`).

**Wire it:**
1. **Read that item first.** It is one document and it is the difference between "no duty" and "a
   live 6.4-million-vehicle service failure". 📌 **The cheapest item in this entire pass.**
2. **Search CONTRAN / SENATRAN and the Mexican NOM corpus by instrument**, not by the English word
   "eCall". 🔵 **Pase 35 nominated identifying the Brazilian CONTRAN resolution by number for the
   AEB plane and it is STILL open; the same reading session should settle both, which makes this
   nomination cheaper than it looks.**
3. **If there is no duty, say so and stop.** The deliverable is a **dated two-page position** that a
   client can act on: no mandate, these are the adjacent duties that do bind, here is what the
   2027 EU/China dates imply for anything they export. ⚠️ **Do not manufacture a compliance
   programme for a duty that does not exist** — this KB has recorded a LATAM-only section as a
   defect before, and inventing a mandate would be the worse version of it.

## 🧭 Cross-cutting lesson, pase 36 — **ask whether the encoding is FREE TO READ, not whether it is published**

Pase 34 proposed that open supply follows a **published** encoding. Pase 35 falsified it where the
artefact is a **physical event**. This plane falsifies it the other way: the artefact **is** a file,
the encoding **is** formally specified, and open supply is **one unlicensed encoder last touched in
2017** — because the specification costs **1,385 SEK**.

⇒ ***!!! Two gates, and open supply needs BOTH open: (a) is the compliance artefact a FILE?
(b) is its encoding FREE TO READ? Pase 35 fails (a). Pase 34 fails (b) — free parameter list, paid
SAE byte layout, one MIT repo at 1★. Pase 36 fails (b) — paid CEN standard, one unlicensed encoder.
Ask both questions BEFORE estimating, because they predict the opposite engagements: where (a)
fails you are selling physical-test evidence, and where (b) fails you are selling a document nobody
else has read. !!!***

**Boundary, unchanged across P582–P588 and consistent with every pass since pase 19:**
**the agent computes, assembles and recommends; the accountable human issues.**

## ⚠️ Anti-patterns added 2026-12-09 (pase 36)

- 🔴 **Do not filter this plane by "permissive licence, most stars".** It returns a set that is
  **100 % off-plane**: an Erlang library, a **RISC-V** teaching core (`ecall` is the RISC-V
  system-call instruction), a radio-astronomy package, an Allen Institute brain-science package and
  an epidemics app. **Licence quality and topical relevance are anti-correlated here.**
- 🔴 **Do not treat an API `spdx_id` of `NOASSERTION` as "unknown but probably fine", or as
  "unusable".** It was both on this plane in this pass. **Read the file.**
- 🔴 **Do not identify a licence by file size.** Two authentic Apache-2.0 files here are **both
  11,357 B** with different hashes, differing in **4 non-normative bytes**.
- 🔴 **Do not identify MIT by the grant paragraph.** A counterfeit on this plane carries the exact
  canonical grant and the exact canonical warranty with a **"No evil use"** clause substituted in
  between. **The conditions sentence is the discriminator.**
- 🔴 **Do not assume a repository's default branch is `main`.** Three repositories here are
  `master`, and the assumption produces a **clean, convincing, invalid** licence-absence result
  because every probe 404s for the wrong reason. **Resolve it with `git ls-remote --symref`, and
  always probe a positive control that must return 200.**
- 🔴 **Do not grep a short acronym unqualified.** `PSAP` → 461, `PSAP emergency` → **4** (115×
  noise; `PSAP` is also an enzyme). And over this KB's own corpus `grep -i ecall` → **323** against
  a word-bounded **3**, every false hit from "**reCall**".

## 📌 Method notes added 2026-12-09 (pase 36)

- **Pair every zero with a control that carries the same bytes — and make the control a
  HIGH-FREQUENCY term.** Education's `p1077` nominated the first half; this pass learned the second
  half the hard way. All four non-ASCII positive controls passed (`Привет` 1,537, `日本語` 8,045,
  `中文` 88,448, `Straßenverkehr` 6) and all four negative controls returned 0 — **but my intended
  German control `Fahrzeugüberwachung` returned 0**. It shared the byte class perfectly and proved
  nothing, because the word is simply rare. **A control that can itself be zero is not a control.**
- **Enumerate a whole namespace before appending to it.** `repos/foundations.md` already contained
  **`Layer AD`** (pase 28) plus **four pre-existing duplicate letters** (Q, R, AB, AC), because the
  sections are not in letter order and passes grep the tail. **This section's own `## P` namespace
  contains duplicate P40–P43** for the same reason. **I appended as `Layer AD` and had to correct it
  to `AJ`.**
- **A fleet-wide counter cannot be maintained from inside one KB.** The noise series has **collided
  at #37** — automotive pase 35 and education `p1077` both claimed it, each correctly observing #36
  as the maximum **in its own repository**. **The counter belongs in `rotation.json`, which every
  pass reads and writes.**
- **Name the hash function next to every constant.** The inherited `raw_sha12` is **sha256[:12]**;
  an **md5** comparison against it manufactures a false "different file", and nearly did here.

## 🛑 New on 2026-12-08 (twenty-fifth pass, pase 35) — **P575–P581**, the mandated-AEB plane (the compliance artefact is a physical event, so every recipe here builds EVIDENCE around a track test rather than a reader for a file)

**Read before using any of these.** The duty binds the **vehicle manufacturer** and is verified by
**physical test**. Nothing below claims to establish conformity; a simulator run is **not** admissible
evidence in any of the four regions. What the recipes build is the **evidence, scoping and pre-screening**
layer that makes a physical campaign cheaper and defensible. The licence of the two most useful components
(`esmini`, `scenariogeneration`) is **MPL-2.0 — file-level reciprocal**: modifications to **their** files
must be published, a client's separate files need not be. **Say this in the proposal.**

## P575 🆕 — The regulation-to-scenario compiler, with the clause carried as data *(nueva, pase 35 — base, global)*

**What it is.** A scenario set generated from the regulation's own parameter grid, where every generated
case **carries the clause it came from**.

**Wire it.**
1. `pyoscx/scenariogeneration` (**MPL-2.0**, 393★) — generate OpenSCENARIO/OpenDRIVE **programmatically**
   rather than by hand. One clause → one parameter sweep.
2. `esmini/esmini` (**MPL-2.0**, 958★) — play them, headless, in CI.
3. Copy the **requirements-as-data** idea from `LUOaini1213/r152-aeb-scenario-tests` (**MIT**, 0★): it keeps
   requirement constants in `aebtest/regulations.py` **with the clause cited next to each number**. Read its
   approach, **not** its numbers.
4. Emit, per case: clause reference, parameter vector, pass/fail, and the **software build identity** of the
   system under test.

**Why it earns its place.** The deliverable is not "we simulated AEB." It is **a matrix that says which
regulation clauses are currently covered by evidence and which are not** — which is the artefact both an
EMEA technical service and a North American self-certifier actually need. 📌 **The clause reference is the
product; the simulation is the means.**

## P576 🆕 — The false-activation pre-screen, built from the CAN frame up *(nueva, pase 35 — global, and it is the recipe the regulator's own notice points at)*

**Why now.** NHTSA's **2026-11-27** NPRM gives **false activation** as a stated ground for proposing to
delay FMVSS 127 by two years. **False activation is therefore not a quality concern, it is a regulatory
one** — and it is reachable from a **single corrupted CAN frame**.

**Wire it.**
1. `commaai/opendbc` (**MIT**, 3,631★) — the DBC/signal layer; decode and **re-encode** the bus.
2. A fault-injection harness on top: dropped frames, bursts, added latency, **single-bit flips**, bus-off.
3. **AUTOSAR E2E (Profile 1-like: CRC-8 `0x1D` + 4-bit counter)** on the safety-relevant signals, with
   per-message timeout monitoring and a declared degradation path.
4. Score the phantom-activation rate with and without E2E, at several added latencies.

**The measurement that motivates it** (⚠️ **model-internal, from a 0★ repo whose author disclaims all
conformity claims — method only, never cited as vehicle behaviour**): **313 false/early brakings from
single-bit corruption without E2E, 0 with it**; a **1-frame phantom target at TTC 1.8 s** producing
**6 m/s² of false braking and 10.8 km/h of speed loss**; a **100 ms full-bus burst near brake onset**
putting 30 of 330 parameter combinations over the limit, closed by changing one fault-recovery constant
from 1.0 s to 0.2 s. 📌 **A single integrity constant moved the outcome more than the brake tuning did.
Measure integrity before re-tuning the controller.**

## P577 🆕 — EMEA: the R152 type-approval dossier builder *(nueva, pase 35 — EMEA)*

**The regional fact.** EMEA's duty is **in force, not coming**: UN **R152 02-series** under Reg (EU)
2019/2144 — new types **2022-07-06**, all new registrations **2024-07-07**; the **pedestrian/cyclist** phase
reached all new registrations on **2026-07-07**, *five months before this pass*. **A third party signs.**

**Wire it.** P575's clause-indexed matrix → a dossier that a **technical service** can witness: test plan
per R152 clause, instrumentation traceability, witnessed-run records, variant/version family coverage, and a
**delta report** for each software version. Use `esmini` runs **only** as pre-screening evidence that the
physical campaign is likely to pass, and **label them as such inside the dossier**.

**The commercial point.** The approval is **recurring**, not one-off: every new type and every family
extension reopens it. 📌 **In EMEA the buyer has a deadline that has already passed, which means the buyer
is in remediation, not planning — price accordingly.**

## P578 🆕 — North America: the self-certification evidence file for a duty whose date is now a RANGE *(nueva, pase 35 — North America)*

**The regional fact.** **No third party signs.** The manufacturer **self-certifies** against FMVSS 127, and
the compliance date is currently **2029-09-01 with a live proposal to move it to 2031-09-01** (small-volume,
final-stage and alterers **2032-09-01**); comments close **2027-01-26**.

**Wire it.**
1. A **scope memo** first: FMVSS 127 applies **under 10,000 lb GVWR**, so the fleet must be partitioned
   before anything is built.
2. An **evidence file** designed for an audience years away — a defect investigation or a plaintiff's expert:
   test configuration, **software build identity**, calibration lineage, and the reason each test was or was
   not re-run.
3. A **two-date plan**: the same evidence pipeline, scheduled against 2029 and 2031, so a final rule in
   either direction does not invalidate the programme.

📌 **Because nobody external validates a self-certification, the file's quality is invisible until the worst
possible moment. That is the whole value proposition, and it is a liability argument, not a compliance one.**
⚠️ **Do not tell a client the date has moved. It has not — only a proposal has been published.**

## P579 🆕 — APAC / China: the GB 39901-2025 envelope conformance matrix *(nueva, pase 35 — APAC)*

**The regional fact.** **GB 39901-2025**, published **2025-12-31**, effective **2028-01-01**, is reported as
**China's first mandatory standard in the driver-assistance field**: AEB becomes standard equipment on
light-duty vehicles, with activation required across **10–80 km/h**, and the scope **includes N1** light
commercial vehicles (pickups, mini-trucks ≤ 3.5 t). It revises the recommended **GB/T 39901-2021**.

**Wire it.** Run P575's generator across **all four regional envelopes at once** — China **10–80**, Brazil
**10–60**, FMVSS 127's higher band with **night pedestrian** cases, R152's staged vehicle/pedestrian/cyclist
set — and produce a **single matrix with one column per region**. 📌 **A calibration that satisfies one
envelope will fail another, and the matrix tells the client WHICH tuning decisions are regional and which
are global. That is the one artefact that cannot be bought and cannot be guessed.**
⚠️ **`GB 47955-2026` (combined driving assistance, reported effective 2027-01-01) was NOT verified to cover
AEB — do not fold it into this matrix without reading it.**

## P580 🆕 — LATAM / Brazil: establish the instrument before building anything *(nueva, pase 35 — LATAM, and the first deliverable is a legal reading, not code)*

**The regional fact, and its defect.** Brazil's AEB duty is reported in **two stages — new vehicle projects
from 2026-01-01, all new vehicles manufactured or imported in 2029** — at a reported **10–60 km/h**. That
makes **Brazil's live stage earlier than China's and North America's.** 🔴 **But this pass could not identify
the CONTRAN resolution by NUMBER, and the sources conflict**: one describes the text as a *minuta* still
under consultation at `gov.br/participamaisbrasil`, others treat it as settled. A reported **2031 third
phase** rests on a single outlet.

**Wire it — in this order.**
1. **Identify the resolution by number and confirm its publication in the *Diário Oficial da União*.**
   Nothing else starts until this is done; it is hours of work.
2. Only then: the envelope column for Brazil in P579's matrix, and the **new-project** boundary — which is a
   *project-date* test, not a model-year test, and therefore needs a project register, not a fleet list.
3. **Zero Brazilian artefacts exist on this plane.** The region with the earliest live stage publishes
   nothing — so this is **construction, not adaptation**, and there is nothing to fork.

📌 **This KB has now recorded LATAM AHEAD of EMEA on academic credentials (education-p1076) and ahead of
APAC and North America on AEB. The "LATAM lags" assumption has been falsified twice in two days. Stop
pricing it as a follower engagement.**

## P581 🆕 — The regression-scope warden for a mandated physical test *(nueva, pase 35 — global, and it is an unoccupied category)*

**The question.** *"Which mandated braking tests must be re-run after this software change?"* With OTA
updates routine and the duty verified on a track, **every release reopens it** — and a wrong answer is
either a six-figure re-test or an undefended compliance claim.

**Wire it.**
1. Change-impact input: the diff, the build identity, and which ECUs/signals it touches.
2. A **coverage graph** linking regulation clause → scenario case → signal/component (built from P575).
3. A rule layer that classifies each change as **no re-test / pre-screen only / physical re-test**, and
   **records the justification** — because the justification is the artefact that survives an audit.
4. Keep P576's integrity harness in the loop: a change that touches bus timing is a **false-activation**
   risk even when it does not touch the controller.

🔴 **Why it is unoccupied.** Exactly one repository on the plane asks this question — `PDGamerSG/warrant`
(0★, pushed 2026-11-30) — and it has **no licence**, so it cannot be adopted or extended.
📌 **A dated duty in four regions, a question every OEM must answer at every release, and no open artefact
that can legally be used. This is the clearest build-versus-adopt call on the plane.**

## 🧭 Cross-cutting lesson (pase 35) — **before asking who may receive the data, ask whether there IS any data**

This KB has twice explained supply with a gate: pase 31 blamed **permission** (a 372× gap), pase 34 blamed
**format** (*"is the ENCODING published?"*). **Mandated AEB holds both variables open and supply is still
three repositories at 0–1★**, because the duty's output is **a stopped car**. 📌 **§174 — the first question
is whether the compliance artefact is a FILE. If it is a physical event, expect no open tier, and sell the
evidence pipeline wrapped around the test.** 🔵 **The corollary is the commercially useful half: on
file-duties the client's alternative is forking an open reader, so the work is integration. On
physical-event duties there is nothing to fork, so the work is construction — and it prices differently.**

## 🛢️ New on 2026-12-08 (twenty-fourth pass, pase 34) — **P568–P574**, the OBFCM plane (the duty is conjunctive, open source covers one conjunct of four, and the gate is the SCHEMA not the data)

## P568 🆕 — The conjunctive OBFCM station: **read + inform + forward + delete**, because the regulation is all four *(nueva, pase 34 — base, global)*

**Problem.** Member States collect OBFCM counters **at periodic roadworthiness tests since 2023-05-20**
(Implementing Reg **(EU) 2021/392**). Norway's implementation shows the full obligation: readout at PTI from
**2025-01-01**, **EVs excluded**, the workshop **must inform the owner of the right to opt out**, and the
**workshop**, its **diagnostic-equipment supplier**, the **data transfer agent** and the **road
administration** may each store the data **only until it has been passed on**. **Every open artefact on the
plane implements only the read.**

**Wiring.**
1. **Read** — `Anush-aj/obfcm` (**MIT**, `dependencies = []`, Service 09 / InfoType `0x17`). Use it as a
   library, not a fork: it is stdlib-only, so it adds **nothing** to the licence surface. **Do not reach for
   `brendan-w/python-OBD` (GPL-2.0) or `fr3ts0n/AndrOBD` (GPL-3.0)** — they would contaminate a proprietary
   deliverable and **neither knows the acronym** (`OBFCM` → 0 in both).
2. **Validate** — `philipposk/obfcmQualityChecker` (**MIT**) for record quality, plus a hard guard on the
   **all-bits-set "not available" sentinel**: `FieldSpec.decode()` must return null, never a number.
   **Decoding the sentinel silently corrupts every downstream average** — this is the defect to write a test
   against before anything else.
3. **Inform & record refusal** — the conjunct with **zero** open artefacts. A consent record per readout:
   who was told, when, in what language, and the outcome (**accept / refuse**). **A refusal must be a
   first-class, forwardable outcome, not a missing row** — an empty record is indistinguishable from a
   workshop that never asked.
4. **Forward** — to the national authority. The only precedent is
   `crautenberg/VID-115747-OBFCM-Standardwerte-…-an-FSD-bertragen` (German FSD leg): **unlicensed and last
   pushed 2020-07-30.** Read it for the shape of the transfer, **do not depend on it**.
5. **Delete** — a retention clock **per actor**, not per record: four actors, four clocks, each expiring on
   *"passed on,"* not on a calendar. **Proof of deletion is part of the deliverable.**

**Stop line.** The agent **never** mediates the counter value itself. Reading the register is deterministic
byte decoding; **putting a model between the OBD connector and a legal record is a defect, not a feature.**
The agent's judgement belongs to steps 2, 3 and 5.

**Licence posture.** MIT throughout (three byte-read MIT grants on the plane, grant-identical). **Verify with
`compose/code/p1077-mit-grant-normaliser/` before the dependency reaches a client deliverable.**

## P569 🆕 — Close the plane's only blocking unknown for the price of one OBD session *(nueva, pase 34 — global, and it is the cheapest item in this file)*

**Problem.** `Anush-aj/obfcm`'s own status table marks protocol, ISO-TP reassembly (**8/8 tests**), decoding,
plausibility (**70/70 tests**) and the layout solver **done**, record shape/scales/sentinel **known**, and
*"confirmation on a European vehicle"* **❌ — "one capture away."** Its layout was solved from a **2020 Ford
E-350**. ⚠️ **So the only reader for an EU duty is unconfirmed on the EU vehicle population.**

**Wiring.** A **€10 ELM327** clone, one EU-registered post-2021 vehicle, and the repo's own
`tools/obd_probe.py` to produce a **paired capture** — raw hex **and** the decoded values from the same car
(VCDS or an equivalent marque tool). Feed both into the repo's solver; the layout drops into
`obfcm/layouts.py`. **Slovakia already does this at scale with the same hardware**, so feasibility is not in
question — **only the capture is missing.**

**Why it is worth a studio's afternoon.** It converts the plane's single artefact from *unconfirmed* to
*confirmed*, and the contributor is **the** named reference for an EU-wide duty. **Cost: one afternoon and a
tenner. There is no cheaper position in this KB.**

**Stop line.** Publish the capture and the layout; **do not** publish the paid standard's tables, and do not
reconstruct them from a licensed copy. **The whole point is that the layout was solved from examples.**

## P570 🆕 — The provenance layer on a platform that already has the schema *(nueva, pase 34 — EMEA)*

**Problem.** `traccar/traccar` (**Apache-2.0, 8,284★, pushed 2026-12-08**) already carries the duty's two
quantities as first-class attributes — **`KEY_ODOMETER` 137**, **`KEY_FUEL_USED` 29** — and **`OBFCM` → 0**.
And **`periodic technical inspection station software` → 0 repositories**: the place the EU chose to collect
the data has **no open platform at all**.

**Wiring.** Traccar as the base (Apache-2.0 — the only permissive platform on the plane), extended with the
three fields it lacks, which are the entire product: **(a) source** — was this value read from the OBFCM
register over Service 09, or inferred from a telematics stream? **(b) consent** — which consent record
authorises it? **(c) retention** — which actor holds it and when does its clock expire? Workshop back office
on **Odoo** (fleet module confirmed: `fleet_vehicle_odometer` → **126** hits) ⚠️ **but the API reports
`NOASSERTION`, so read Odoo's licence before it reaches a deliverable**; **`frappe/erpnext` is GPL-3.0** and
belongs **behind a process boundary**, per this KB's standing rule.

**Why it sells.** The buyer is a **PTI network or a data-transfer agent**, who today runs this on proprietary
diagnostic equipment and a spreadsheet. **The data model is free and the compliance model does not exist.**

**Stop line.** The agent computes, assembles and recommends; **the accountable human — the inspector —
issues.** Unchanged across P62–P65, pase 19 and education's pass 19.

## P571 🆕 — The heavy-duty OBFCM readiness position: **a dated duty with zero artefacts** *(nueva, pase 34 — EMEA, and the lead time is months)*

**Problem.** A **draft** implementing regulation (**`Ares(2026)3995778`**, opened for comment **2026-04-20**)
would require OBFCM on most newly registered **heavy-duty** vehicles from **2027-07-01** and roadworthiness
collection from **2028-01-01**, on a **1 July–30 June** reporting year. **Commission Regulation (EU)
2026/361** (19 Feb 2026) already requires **OBFCM accuracy to be verified during on-road testing**.
**Artefact count for the HDV leg: zero.**

**Wiring.** Take P568's four conjuncts and re-anchor them on HDV transport: UDS over CAN via
**`pylessard/python-udsoncan`** (**MIT, 752★**) rather than ELM327, with **`hardbyte/python-can`**
⚠️ **(LGPL-3.0 — linkable, but the terms must reach the SOW)** and **`linux-can/can-utils`**
🔴 **(2,985★ and the API asserts NO licence — read the tree before depending on it)**. The reference capture
already includes **a MAN truck**, so the record shape is not starting from zero.

⚠️ **Adoption of the draft is NOT confirmed.** Quote this as a **readiness** engagement against a
**provisional** date — never as a compliance deadline. **Write the provisionality into the proposal**; that is
the honest version and it is also the one that survives the date moving.

**Why now.** A dated duty with no artefacts and a sub-year lead time is the rarest position this KB
measures. **The light-duty equivalent was taken by one person with 1★.**

## P572 🆕 — North America: the scope memo of a duty that does not exist, then the telematics build *(nueva, pase 34 — North America)*

**Problem.** There is **no onboard fuel-consumption reporting duty in the United States.** EPA's published
*"real-world"* figures are a **5-cycle laboratory adjustment** (2-cycle plus three tests for higher speeds,
A/C and cold); NHTSA CAFE compliance runs on **2-cycle** values. **The US "real-world" number is a laboratory
number.** A client who read about OBFCM will ask for "the same thing here," and **the same thing does not
exist.**

**Wiring.** Two artefacts, in this order. **(1) The scope memo**, billable on its own: there is no statutory
in-vehicle counter, therefore no free read channel, therefore no statutory consent basis — so the product is
**telematics-based and contractual**, with different coverage, a different consent basis and **different
evidentiary weight** than an EU OBFCM record. **(2) The build:** `traccar/traccar` (Apache-2.0) for
acquisition, `camilofdlr/LDV_OBFCM` (**MIT**, pushed 2026-11-13) as the published starting point for
**explaining the gap by powertrain** from observable technical and operational variables.

**Why the memo comes first.** It is the deliverable that prevents a fixed-price build against an imagined
regulation. **Pase 32's P560 made the same move on the ISA plane; this is the second instance, so treat
"the scope memo of a duty that does not exist" as a repeatable North American pattern rather than a one-off.**

⚠️ **Do not cite a February 2026 repeal of US vehicle GHG regulation in a client document** — this pass found
it in a **single secondary source** and did not confirm it in the Federal Register.

## P573 🆕 — LATAM / Brazil: **flex-fuel attribution, which is a PHYSICS gap and not a format gap** *(nueva, pase 34 — LATAM)*

**Problem.** Brazil's **PBEV** (Inmetro) is mandatory for sale under **Rota 2030** — **794 models from 39
brands** in the 2026 table, measured in **MJ/km** (2022 target **1.62 MJ/km**, 11 % over 2017), reported
**urban and highway** and **separately per fuel** for flex-fuel models. It is a **laboratory** programme:
**no onboard duty exists anywhere in the region.**

🥇 **And here is the structural point no European artefact addresses.** An OBFCM-style counter accumulates
**litres**. In a flex-fuel fleet those litres are **a mixture of ethanol and petrol in a ratio the driver
chose at the pump and never recorded.** Total litres and total kilometres are **not sufficient** to compute
energy or CO₂ for a flex vehicle — you need the **fuel-type attribution**, and **the counter does not carry
it.** ⇒ **The European format, even once decoded, under-determines the Brazilian question.**

**Wiring.** Counter acquisition from P568's step 1 (`Anush-aj/obfcm`, MIT). Then the part that must be
**built, because there is nothing to fork**: a fuel-attribution estimator combining fill events, price
series, regional ethanol availability and the vehicle's own closed-loop fuel-trim behaviour, bounded by the
**MJ/km** metric PBEV already uses so the output speaks the regulator's unit. `camilofdlr/LDV_OBFCM` (MIT)
supplies the powertrain-determinants method.

📌 **The LATAM engagement on this plane is not compliance — there is no duty to comply with. It is
CONSTRUCTION, and the thing to construct is the attribution step that the EU never had to solve.**
**Structurally identical to education-p1076's Brazilian finding: the duty's shape is genuinely different, so
there is nothing to fork.** ⚠️ **The 2026 PBEV update date is in conflict — 2 March 2026 vs June 2026 — and
is recorded unresolved.**

## P574 🆕 — APAC / China: the real-world evidence harness for a target that is still laboratory-based *(nueva, pase 34 — APAC)*

**Problem.** China brought **three mandatory national standards** into force on **2026-01-01**: per-vehicle
passenger-car limits ~**18 %** tighter (a ~1.5 t automatic capped at **7.74 L/100 km**), a **2030 CAFC target
of 3.3 L/100 km**, the **first-ever** corporate average for **light commercial vehicles** (2030: **5.7
L/100 km** for gasoline trucks), and a **mandatory BEV energy cap of 15.1 kWh/100 km** for ~2 t cars
(~11 % tighter, reported as a world first, and **EV/PHEV energy now counts in the corporate calculation**).
**Compliance remains type-approval based**, and the measured real-world gap is **~15 %**.

**Wiring.** The deliverable is **not** a compliance system — the duty is discharged at type approval. It is
an **internal evidence harness** for the manufacturer who must hit a **corporate average** and currently
cannot see its own in-use fleet: acquisition via `traccar/traccar` (Apache-2.0), gap attribution via
`camilofdlr/LDV_OBFCM` (MIT), and a per-model **reconciliation** between the certified value and the in-use
distribution, reported in the regulator's own units.

**Why it is worth building before it is required.** The EU is **mid-stream in exactly this transition** — a
Commission report on using OBFCM data to **adjust each manufacturer's average specific CO₂ from 2030** was
due **December 2026** (🔴 **not found published as of this pass**), and ICCT argues the correction could start
as early as **2027**. **A manufacturer whose corporate average is already graded on a laboratory number and
who can measure its own in-use gap is the one that is not surprised when the basis moves.** 🔵 **This is a
forecast about a regulatory direction, explicitly labelled as such — not a measured Chinese duty.**

🔴 **India and Japan were NOT measured on this plane. Declared as a gap, because silence reads exactly like
coverage.**

## 🧠 New on 2026-12-08 (twenty-third pass, pase 33) — **P562–P567**, the driver-state monitoring plane (one duty, two legal outputs, and a licence that lives on the weights). **`P563` is the gate the other five depend on: on this plane the repo licence is not the deliverable's licence.**

## P562 🆕 — The fully permissive, on-device driver-state pipeline *(nueva, pase 33 — base, global)*

**Problem.** A DDAW/ADDW is biometric inference. It must run in the cabin without retaining or transmitting
images, and the client needs to ship it commercially. The plane's two largest bases (`insightface` 30.392★,
`OpenFace` 7.807★) are **both unusable for weights**, and the default detector reflex (`Ultralytics` 64.088★) is
**AGPL-3.0**. So the pipeline has to be assembled from the permissive subset deliberately.

**Wiring.**
1. **Perception, on-device:** `google-ai-edge/mediapipe` (**Apache-2.0**, 12.331 B · `8707eef05339`) — Face Mesh +
   iris landmarks + blendshapes. This is the only base in Layer AI that is **Apache-2.0 on the code *and* ships its
   own task bundles**, rather than pointing at a non-commercial checkpoint.
2. **Geometry → state:** eyes-off-road angle from `yinguobing/head-pose-estimation` (**MIT** · `4bec7eec4a58`)
   and/or gaze from `antoinelame/GazeTracking` (**MIT** · `c2dc89b8c04b`); where a published gaze-angle model is
   needed, `Ahmednull/L2CS-Net` (**MIT** · `fee4412d8f04`) — **and run `P563` on its checkpoint before shipping.**
3. **Classical fallback, no weights at all:** `davisking/dlib` (**BSL-1.0** · `8d8291caf1ce`) 68-landmark
   eye-aspect-ratio. Unfashionable, **licence-clean end to end**, and sufficient for the drowsiness half.
4. **Warning delivery:** `commaai/opendbc` (**MIT** · `6543c4a66b46`) for the CAN frames that put the visual +
   acoustic/haptic warning where the regulation requires it — the cluster, not a phone.
5. **Event sink:** `traccar/traccar` (**Apache-2.0** · `cfc7749b96f6`) with a driver-state event type. **The only
   permissive landing zone in `verticals/solutions.md`**; every richer fleet platform there is AGPL or GPL.

**Why this and not the obvious stack.** Substituting `insightface` for step 1 buys better face recognition and
**forfeits commercial use of the weights**; substituting `ultralytics` buys faster detection and **makes the
hosted service AGPL**. **Assumption stated:** MediaPipe's bundled model terms must be re-read per release — this
pass verified the repository licence, not every task bundle.

## P563 🆕 — The weights-provenance gate, which this plane makes mandatory *(nueva, pase 33 — base, global)*

**Problem.** Every licence screen this KB has run for thirty-two passes reads `license.spdx_id` or a `LICENSE`
file. **On an inference plane that is the wrong field**, and it fails in both directions at once:
`Inferensys/ai-driver-safety` is **discarded** as `NOASSERTION` though its Apache grant is complete, while
`insightface`/`py-feat` **pass** as MIT though the weights are non-commercial research only.

**The gate — four questions per artefact, in order, each with a measurement.**
1. **Is there a licence file at all?** Probe **≥20 filename variants × {`HEAD`,`master`,`main`}**, case-sensitive,
   **with a known-licensed control in the same run** (`N257`). `insightface`: 60 probes, 0 hits.
2. **If the API label and the file disagree, measure the difference.** Normalise whitespace, diff against the
   canonical text, and **count operative sections**. `Inferensys`: 9/9 sections present, delta 2.353 bytes, all
   appendix/indent ⇒ **the label is wrong, the grant is good** (`N256`).
3. **What licenses the WEIGHTS, separately from the code?** Read README §License and any `LICENSES/` directory.
   `insightface`: code MIT, **data and all models trained on it non-commercial**; `py-feat`: MIT code, ArcFace
   `w600k_r50.onnx` **inherits** that restriction, WebFace600K/WebFace260M non-commercial research only.
4. **What licenses the DATA behind the weights?** If the answer is a research dataset, **the checkpoint is not
   shippable** regardless of the repo licence, and the deliverable needs a substituted or self-trained model.

**Output.** A per-artefact row: `(repo, file-or-absent, bytes, sha256-12, operative-sections, code-grant,
weights-grant, data-grant, verdict)`. **Verdict `SHIPPABLE` requires all four to be permissive — not the first.**

## P564 🆕 — The DMS core whose escalation policy is configuration, because the EU warns and China intervenes *(nueva, pase 33 — APAC)*

**Problem.** The EU's ADDW duty ends in a **warning**. China's **`GB 47955-2026`** (effective **2027-01-01**)
makes driver-state monitoring standard equipment and ties it to a **tiered escalation into system intervention**;
**`GB 44721-2026`** (L3/L4, effective 2027-07-01) requires driver-readiness monitoring. **Same sensing, different
actuator.** A codebase that hard-codes "raise warning" cannot be homologated in China; one that hard-codes
"intervene" is wrong for the EU.

**Wiring.** Take `P562` steps 1–3 unchanged as the **state estimator**, then put a **declarative escalation
table** between estimator and actuator: `(state, confidence, duration, speed_band) → action`, where `action` is
drawn from `{none, visual, visual+acoustic, visual+haptic, escalate, intervene}` and **the table is a data file
per market**, not code. The EU table terminates at `visual+acoustic|haptic`; the China table continues into
`escalate → intervene` and binds to the ADAS state machine (`autowarefoundation/autoware`, **Apache-2.0** ·
`c71d239df917`). **Deliverable:** two signed configuration files and **one** homologation-grade estimator, plus a
conformance report showing the estimator's outputs are identical under both tables.

**Stated assumptions, because the sources are secondary.** The GB numbers, effective dates and the
escalation-to-intervention characterisation come from **aggregator reporting, not the official text** — all
Chinese and UNECE primary domains were **unreachable this pass** (HTTP 000). **Confirm against SAMR/MIIT before
committing a homologation plan.**

## P565 🆕 — The evidence-generation harness for a standard the regulator has not written yet *(nueva, pase 33 — North America)*

**Problem.** North America imposes **no** driver-monitoring FMVSS. What exists is **demand for evidence**: NHTSA's
**2026-06-10** notice of a new information collection to assess **contextual** driver monitoring (comments closed
2026-08-10), its voluntary study of driver interaction with **SAE L2** systems, the still-unpromulgated
impaired-driving-prevention FMVSS, and the **NTSB's** post-Mach-E-BlueCruise recommendation that NHTSA require DMS
on all L2-capable vehicles (docket **NHTSA-2025-0056**). An OEM or fleet here cannot buy compliance; **it can buy
readiness.**

**Wiring.** Run the `P562` estimator in **log-only** mode on a fleet, with `traccar/traccar` (**Apache-2.0**) as
the event store, and emit the artefacts the open dockets are asking for: distribution of driver-state events per
1.000 km, **false-positive rate measured against video review**, time-to-attention after a warning, and
driver-acceptance survey linkage. Use `commaai/openpilot` (**MIT** · `716ce815a046`) as the **reference L2
implementation** to characterise against, since it is the only open artefact actually running a driver monitor in
production vehicles. **Deliverable:** a dataset and methodology note that doubles as a **docket comment** and as
the client's head start when the FMVSS lands. **The false-positive number is the asset** — see `P566`.

## P566 🆕 — The nuisance-rate reduction programme, priced against the counter-market *(nueva, pase 33 — EMEA)*

**Problem.** ADDW has been mandatory on every new EU vehicle since **2026-07-07**, and the open artefact on this
plane with stars, an MIT licence, tagged releases, download counters and a push **hours before this pass** is
`jasoisjaso/byd-nag-killer` — an app for the **BYD Sealion 7's own head unit** that keeps driver monitoring
*"switched off at every start"*. **Drivers of an EU-homologated car are installing software to suppress a
mandatory safety warning.** That is a measured statement about nuisance, not about safety appetite.

**Wiring.** This is an evaluation-and-tuning engagement, not a greenfield build.
1. **Instrument the existing production DMS** for warnings per hour, and label each with video review:
   true positive, nuisance (driver was attentive), or context error (checking a mirror, a passenger, a junction).
2. **Build the context discriminator**, which is where the open tier has nothing: the duty is about attention to
   *the driving task*, so mirror checks, instrument glances and junction scanning must not count. `py-feat`
   (**MIT** · `4d093ef08d07`) for expression/AU features and `L2CS-Net` for gaze angle, **both passed through
   `P563`**, feeding a context model over speed, steering and map class.
3. **Re-tune against the regulated thresholds** rather than a research metric, and report the nuisance rate as the
   primary KPI with detection sensitivity held fixed.
4. **Close the loop:** a monthly nuisance-rate report is the artefact that justifies the programme's budget.
**Why it sells:** every suppression install is a quantified defect in the OEM's warning strategy, and **the OEM
cannot see it from inside the vehicle.**

## P567 🆕 — The LATAM fleet-risk driver-state programme, where no local standard exists to anchor it *(nueva, pase 33 — LATAM)*

**Problem.** This pass searched CONTRAN resolutions, Latin NCAP and `fadiga`/`sonolência` terms and found **no
in-vehicle driver-state-monitoring duty in the region**. The nearest instrument, **Resolução CONTRAN 1.031/2026**
(in force **2026-08-18**, revoking 432/2013), governs **roadside human assessment** of alcohol and drugs and lists
fatigue among the conditions — **it binds the officer, not the vehicle**; fatigue is otherwise handled as
hours-of-service (Res. 525/2015, Portaria MTE 945/2017). **So there is nothing to certify against, and the buyer
is therefore not a homologation department: it is the operator and the insurer.**

**Wiring.** Deliberately *not* a type-approval build.
1. **Retrofit, not homologation:** `P562` steps 1–3 on commodity in-cab hardware; no type approval is engaged
   because no local duty exists, which **removes** the most expensive part of the EU engagement.
2. **Anchor the KPI to hours-of-service, which IS regulated:** join driver-state events to journey records so the
   output is an **hours-of-service and fatigue-risk** report (Res. 525/2015 / Portaria 945/2017 vocabulary), not a
   DDAW conformance claim.
3. **Event store and fleet model:** `traccar/traccar` (**Apache-2.0**) for telemetry; `frappe/hrms`
   (**GPL-3.0**, lowercase `license.txt` · `f333043685c8`) *only* if the client accepts copyleft on the HR side —
   otherwise keep rostering in the client's existing system and integrate.
4. **Sell the insurance outcome:** premium or claims-frequency improvement, evidenced by the event series.
**Stated gap:** **Chile, Argentina and Mexico were NOT measured this pass** — only Brazil's instruments were
read, and those via secondary sources because `gov.br` was unreachable (HTTP 000). **Treat the regional claim as
Brazil-anchored and verify per country before quoting.**

## 🚦 New on 2026-12-08 (twenty-second pass, pase 32) — **P556–P561**, the intelligent speed assistance plane (one duty, five regional shapes, and an input nobody publishes). **`P556` was EXECUTED: 14 cases, 0 failures, exit 0, against the real dataset.**

## P556 🆕 — The three-valued speed-limit resolver, EXECUTED against the rule base's own data *(nueva, pase 32 — base, global)*

**Problem.** A type-approved ISA must answer *"what is the limit here?"* continuously. Two-valued answers
lie: a system that returns a number when it does not know one is worse than a system that says it does not
know, because the number is acted on. `autowarefoundation/vision_pilot` currently answers with a **config
constant** (issue #395); `osm-legal-default-speeds` can answer correctly but is a **library**, not a decision
procedure, and it does not model *"no answer"* as a first-class result.

**Wiring, concretely.**

1. **Data.** `westnordost/osm-legal-default-speeds` (**BSD-3-Clause**, 31★), file
   `demo/distribution/legal_default_speeds.json` — **265.124 B**, `sha256 52942db4f1bd…`, **242
   jurisdictions** (158 country + 84 subdivision), **188 road types**, `meta.revisionId 2951812`,
   `meta.timestamp 2026-02-04T12:09:41+00:00`. **The data is `CC BY-SA 2.0`, not BSD — pin the revision and
   carry the attribution** (`P561`).
2. **Explicit value.** If OSM carries an explicit `maxspeed` for the segment → **`BINDS`**, value as tagged,
   **including its unit** (`25 mph` ≠ `25`).
3. **Legal default.** Else, look up `(jurisdiction, road_type)` in the rule base → **`INFERRED`**, and record
   the wiki revision as the provenance of that number.
4. **Refusal.** Else → **`NOT_VERIFIABLE`**, with a reason string. Four distinct reasons occur in the real
   data: *jurisdiction absent*; *jurisdiction devolved to subdivisions* (Belgium); *jurisdiction present but
   declares no default* (the `US` entry is literally `[{"tags": {}}]`); *no default for this road type*.
5. **Invariant.** `NOT_VERIFIABLE` must never carry a number. Assert it, do not assume it.

**Executed, with the results.** 14 cases, **0 failures, exit 0**, and the invariant held across **245**
jurisdiction lookups. Cases included: explicit tag beats default (`DE` + tag → `BINDS 30`); `DE` urban →
`INFERRED 50`; **`BE` → `NOT_VERIFIABLE` naming its three regions**; `BE-BRU` → `INFERRED 30` vs `BE-VLG` →
`INFERRED 50`; **`US` → `NOT_VERIFIABLE` ("no federal default")**; `US-CA` → `INFERRED 25 mph`; `US-HI` →
`NOT_VERIFIABLE`; unknown jurisdiction → `NOT_VERIFIABLE`; unknown road type → `NOT_VERIFIABLE`.

🥇 **TWO CASES FAILED ON THE FIRST RUN AND THAT IS WHERE `P559` CAME FROM.** I had asserted Japan and Brazil
would carry an `urban` default. **Both failed.** Japan carries **two rows only**; Brazil's are **Portuguese
and country-prefixed**. ⇒ **Converges with travel-45's Receta 142 and its Patrón 59: a compliance engine
needs THREE truth values. Fifth independent confirmation in the fleet — and here the third value is not a
nicety, it is the only honest answer in Belgium and in the United States.**

⚠️ **Declared limit, in the same words travel-45 used:** the tests prove the implementation respects **the
rule I gave it**; they do **not** prove the rule is the one in force. The rule base is a secondary source and
its own source is a wiki. **And `osm-legal-default-speeds`' own inference engine was NOT run and NOT compared
against this resolver** (`1076-G9`) — that comparison is the first item for pase 33.

## P557 🆕 — The multi-state speed-compliance programme for the party that actually carries the liability *(nueva, pase 32 — North America)*

**Problem.** There is no US ISA duty — **SB 961 was vetoed on 2024-09-28** — so there is no compliance buyer.
But the **51 subdivision rule sets** in the rule base (50 states + DC, `US` itself deliberately empty) are
real, and somebody carries the cost of speeding: the **fleet operator and the insurer**.

**Wiring.** `P556` as the resolver, keyed on `US-XX` and never on `US`. Serve geometry with
**`Project-OSRM/osrm-backend`** (**BSD-2-Clause**, 1.297 B · `df207517bc08` at `LICENSE.TXT`, 8.276★) — the
most permissive large base in the category. Hold the 51 rule sets **as data**, never as code branches, since
`US-CA` alone carries five distinct named classes (`California: alley` 15 mph, `school zone` /
`residential district` / `business district` / `urban` 25 mph). **Parse and keep the unit: the rule base
stores `25 mph` as a string, and an engine that casts to int and drops the suffix is wrong by a factor of
1,609.** Output an evidence record per event: position, resolved status, source, revision.

**Why it sells without a mandate.** The deliverable is an **underwriting-grade** record, not a compliance
certificate. ⚠️ **Do not pitch it as ISA compliance** — see `P560`, because the client may already believe
the Californian duty exists.

## P558 🆕 — The Belgium resolver, because a country-code lookup returns nothing in the Commission's own country *(nueva, pase 32 — EMEA)*

**Problem, measured.** `BE` has **no country-level entry** in the rule base. Belgium is the **only one of the
EU-27** without one, because speed limits are devolved to Brussels, Flanders and Wallonia — which
**disagree**: urban **30 / 50 / 50**, next class **70 / 70 / 90**. Any ISA keyed on ISO-3166-1 alpha-2
resolves to **nothing** for Belgium.

**Wiring.** (1) Resolve the vehicle's position to a **subdivision** (ISO-3166-2) before the limit lookup, not
after. (2) Where the subdivision is ambiguous — near a regional boundary, or where the position's accuracy
spans two regions — return **`NOT_VERIFIABLE`**, never the stricter or the looser value. **Choosing the
stricter value is a design decision that a court may read as an admission that you knew you did not know.**
(3) Carry `(country, subdivision)` as the lookup key for **all 84** subdivision entries, which is the same
code path that makes the 51 US entries work (`P557`).

🟢 **Why this is a strong EMEA opener.** It is a defect you can demonstrate in one command against a public
file, in the client's own jurisdiction, in a system that has been **compulsory since 2024-07-07**. **It
establishes that you read the data rather than the datasheet.**

## P559 🆕 — The road-type reconciliation layer, and Brazil is the case that proves it *(nueva, pase 32 — LATAM)*

**Problem, and it is the inverse of the usual one.** The road-type vocabulary is **not closed**: `urban`
exists in only **197 of 242** entries. **Brazil's rows are Portuguese and country-prefixed** —
`Brasil: Via urbana local` (**30 km/h**), `Via urbana coletora`, `Via urbana arterial`,
`Via urbana de trânsito rápido`, plus `Rodovia rural de pista simples`, `de pista dupla`, `Estrada rural`.
**That is four urban classes against Germany's one, in the vocabulary of the CTB itself** — and an
English-keyed consumer returns **nothing**, silently.

**Wiring.** (1) A mapping table from each jurisdiction's **own** road-type names to your internal classes,
generated by enumerating the rule base per jurisdiction rather than assuming the English tokens. (2) For
Brazil, seed it from the **CTB's `via urbana` taxonomy**, which the data already mirrors. (3) **Fail loudly**
when a jurisdiction has no row matching the requested class — the silent empty result is the actual bug.
(4) **Procurement mode:** because the Brazilian obligation is a **bid requirement** (`N250`) — the FNDE
*Caminho da Escola* specification's **limiter set to 70 km/h** — emit a **tender-compliance pack**
(specification line → evidence → device certificate), not a compliance dashboard. **The counterparty is a
procurement office, and `CTB art. 136 IV` mandates the tacógrafo, which records rather than limits.**

🥇 **The upside, stated plainly for a sales conversation:** once the lookup speaks Portuguese, **a Brazilian
ISA can be more precise than a German one.** That is a rare LATAM engagement with a technical advantage
instead of a maturity discount.

## P560 🆕 — The scope memo of duties that do not exist *(nueva, pase 32 — North America)*

**Problem.** A **January-2026** legal guide still describes ISA as a California requirement before correcting
itself; a legislative tracker still labels **SB 961** *"vetoed, governor's veto pending consideration"*. **A
client brief can arrive asserting a duty that was vetoed on 2024-09-28.**

**Wiring.** A one-page, cited memo stating: no FMVSS ISA standard; SB 961 vetoed **2024-09-28** (Assembly
**47-17**, Senate **26-9**), would have bound **MY2030** at **>10 mph** over the limit with exemptions for
emergency vehicles, motorcycles and vehicles lacking GPS or a front camera; **and** that the rule base's `US`
entry is **explicitly empty**, which is the data model agreeing. Then the positive scope: 51 subdivision rule
sets, fleet/insurer buyer, `P557`.

🥇 **This KB has now measured the same shape on three North American planes — recall, odometer and ISA: the
recurring first deliverable in NA is a NEGATIVE finding, and it is billable precisely because the
alternative is engineering against a vetoed bill.** **Pair it with `P549`'s licence audit: both are
"establish what is actually true" artefacts, and both are cheap.**

## P561 🆕 — The data-licence register, because on this plane the licence is not on the code *(nueva, pase 32 — global, and it supersedes nothing: it extends `P549`)*

**Problem.** `P549` audits **code** licences. On a Gate 15 plane the code licences are clean —
**BSD-3-Clause, BSD-2-Clause, MIT, ISC, Apache-2.0, all byte-read this pass** — and **every one of them sits
over `CC BY-SA 2.0` or `ODbL` data that GitHub's licence field does not report.**

**Wiring: one page per artefact, with these fields.**

| Field | Why, with the specimen that proves it |
|---|---|
| Repo + pinned commit | Baseline |
| **Licence path** | `osm-legal-default-speeds` → `master/LICENSE.txt`; **`osrm-backend` → `LICENSE.TXT`, UPPERCASE extension, and `raw.githubusercontent.com` is case-sensitive** |
| Bytes + `sha256` | For reproduction only — **never for identification** (`N251`) |
| **Grant clause, read** | Three −2 B deficits in this KB with three different causes, all grants intact |
| **Is the licence file a POINTER?** | `valhalla/valhalla`'s `LICENSE.md` is **44 B**: *"For license information see [here](COPYING)"*. **That is why GitHub says `NOASSERTION` on a 6.522★ project whose grant is MIT** |
| **DATA licence, read from README + dataset metadata** | `speedTrapNG-maps`: *"code is MIT… databases are also ODbL"*. `glanceboard-limits`, `OSM_RoadSpeedLimits`: **no licence file, ODbL in prose** |
| **Dataset provenance** | `meta.revisionId 2951812`, `meta.timestamp 2026-02-04`, `meta.license CC BY-SA 2.0` |
| Channel used | `git ls-remote` for liveness (**16/16 alive, 3/3 fabricated controls dead**); `raw.githubusercontent.com` 200 for text. **`curl -sI` is unusable here — fourth industry confirming** |

**The APAC variant, because the artefact is different.** Where the duty is a sealed limiter (India **CMVR
Rule 118 / AIS-018** at **80 km/h**, **60** for school buses, tankers and hazardous goods, certified by
**ARAI/ICAT**; Japan **90 km/h ≥8 t since 2003**; China **GB 7258-2017** at annual inspection), **there is no
map licence to audit at all.** The register becomes a **calibration-and-certificate chain**:
`(category, cargo) → permitted maximum`, device certificate, calibration date, inspection record. ⚠️ **All
three regimes are vendor-guide sourced and `AIS-018` vs BIS `IS 14382` is unresolved** (`1076-G5`).

## 🛞 New on 2026-12-07 (twenty-first pass, pase 31) — **P550–P555**, the tyre plane (eight regulated moments, four duty-bearers, one object). **Every recipe below is shaped by `N229` (Gate 14, the broadcast gate: the open tier forms only where the duty's output is radiated in the clear — so scope the moments that produce documents and declarations, and treat the broadcast tier as a SIGNAL SOURCE you must re-implement rather than adopt) and by `N231` (the 538★ at the top of the plane carry no licence at all: nothing in the TPMS tier may be shipped). The first recipe is the one the plane actually lacks: nobody on Earth holds the eight-moment × four-region matrix, and every other recipe here is a column of it.**

## P550 🆕 — The eight-moment tyre duty matrix, which is the artefact the whole plane is missing *(nueva, pase 31 — base, global)*

**The gap, measured not assumed.** `tyre digital product passport` → **0 repositories**. `UNECE R117` → **0**.
`SRTT standard reference test tyre` → **0**. No repository, vendor or authority publishes a machine-readable
statement of **which of the tyre's eight regulated moments binds which party on which date in which region**.
Every engagement on this plane currently begins by rebuilding that table in a slide deck.

**Build it as data, not prose.** One row per `(moment, region, instrument, duty-bearer, date, state)`:

| Field | Type | Example value |
|---|---|---|
| `moment` | enum(8) | `type_approval` · `abrasion` · `label` · `pressure` · `tread_depth` · `retreading` · `end_of_life` · `dpp` |
| `region` | enum(5) | `North America` · `EMEA` · `APAC` · `LATAM` · `Global` |
| `duty_bearer` | enum(4) | `manufacturer` · `supplier_or_dealer` · `driver_or_operator` · `producer_importer` |
| `instrument` | string | `Reg (EU) 2024/1257` · `FMVSS 138` · `IS 15633` · `CONAMA Res. 416/2009` |
| `binds_from` | date \| `unmeasured` | `2028-06-30` (C1 abrasion) · `2026-08-05` (IS 15633) · `2026-11-29` (Euro 7 first tranche) |
| `threshold` | union | `{index\|mm\|percent\|tonnage\|none\|unmeasured}` — **never a bare number** |
| `artefact_form` | enum | `document` · `lab_result` · `declaration` · `physical_measurement` · **`broadcast`** |
| `evidence_channel` | enum | `primary_register` · `secondary_source` · `vendor_claim` · `unreachable` |

🥇 **`artefact_form` is the field that earns its place, and it is Gate 14 made operational:** sort the matrix
by it and the engagement plans itself — `broadcast` rows need a receiver you must write yourself (`P551`),
`document` and `declaration` rows are ordinary integration work (`P553`, `P554`), and `lab_result` rows
(`type_approval`, `abrasion`) **cannot be built at all** and must be scoped as evidence chains (`P552`).
🔴 **`evidence_channel` is mandatory because of `1075-G5`: `unece.org` and `eur-lex.europa.eu` are both
unreachable from this environment, so every EMEA date in the seed data is `secondary_source`. Ship the
provenance with the date or the matrix becomes a liability.**

**Seed it from this pass** — the per-region table in `intel/market.md` is 5 regions × ~8 moments and is the
only published version of this matrix that exists. **Assume ~40 rows, of which this pass can populate
roughly half with a dated instrument and the rest with `unmeasured`.**

**Wiring.** Matrix as a versioned YAML/JSON file under review → a thin validator (closed vocabularies on
`moment`, `region`, `artefact_form`, `threshold` kind) → published as the single source the other five
recipes read. **No agent in the loop; this is reference data, and an LLM-generated regulatory date is the one
thing this plane cannot tolerate.**

## P551 🆕 — The TPMS receiver that is legal to ship, because the 538★ that already exist are not *(nueva, pase 31 — North America)*

**The problem is a licence problem, not a signal problem.** The decoding is solved three times over and
**none of it may be shipped**: `jboone/tpms` **372★, 73 forks, archived, NO LICENCE** (absence proved, 14
filenames × both cases); `andi38/TPMS` **147★, live, NO LICENCE**; `dominicgs/pyTPMS` **19★, NO LICENCE**. The
only licensed decoder is `jboone/gr-tpms` — **GPL-2.0, 18,026 B / `39db8f9acf03`** — which is **copyleft and
carries a GNU Radio dependency**.

**Recipe, and the licence boundary is the design.**
1. **Reference, do not link.** Read `jboone/gr-tpms` (**GPL-2.0**) and `andi38/TPMS` as *protocol
   documentation*. ⚠️ **`andi38/TPMS` has no licence, so it grants nothing — treat its README as a
   description of a radio protocol, which is a fact, not an expression.** Re-implement the frame decode
   clean-room against the published modulation parameters.
2. **Start from what IS permissive.** `ra6070/BLE-TPMS` (**MIT**, 1,063 B / `ca4e93238901`, 132★, ESP32) and
   `upiir/arduino_tpms_tire_pressure` (**MIT**, 1,061 B / `85904faa2a34`, 140★) are MIT and embedded-ready.
   **These two are the only shippable starting points on the plane's largest tier.**
3. **Model the duty, which the open tier does not.** `FMVSS 138`'s obligation is a **warning at 25 % below the
   placard pressure** — so the product needs a `placard_pressure` per vehicle and a **per-axle** evaluation,
   neither of which any of the six repos has. `Raunak5/tpms-simulink-stateflow` (**MIT**, 1,067 B /
   `ccb969e073d9`) is **the only artefact on the plane that names FMVSS 138** — use it as the state-machine
   spec.
4. 🔴 **Put the privacy control in before the feature.** TPMS frames carry a **persistent unique sensor ID in
   the clear**, which makes any receiver a vehicle-tracking device. **Hash sensor IDs at ingest with a
   per-tenant salt, retain raw frames for minutes not months, and write the retention rule down** — this KB's
   `R169` and odometer planes already established that a privacy gate is the product, not a nicety.
5. **Join it to tread depth, because that is where the US money is (`N235`, `N236`).** TPMS is federal and
   already in silicon — **there is nothing to sell.** Tread depth is **state law with no federal floor**
   (California 1/32 in), so hold the 50 thresholds as rows of `P550` and evaluate per vehicle per state.

**Sell to the FLEET, not the regulator** — there is no federal counterparty for tread depth, by design.

## P552 🆕 — The Euro 7 abrasion evidence chain, for a measurement that cannot be built in software *(nueva, pase 31 — EMEA, and the window closes 2028-06-30)*

**State the constraint first, because it kills the obvious proposal.** The abrasion limit is an **index against
the Standard Reference Test Tyre (1.00 for normal and snow tyres, para 6.1.1)**, established by an **on-road
convoy test**. **It cannot be computed, simulated or inferred for compliance purposes.** ⇒ **Never propose to
"measure abrasion". Propose the evidence chain around the measurement.** ⚠️ **And do not quote the
"0.22 → 0.12 g/km/tonne" trade-press figure — uncorroborated (`1075-G2`).**

**What is actually buildable, and the dates that make it urgent.** WP.29 adopted the C1 limits at **session
199, 22–26 June 2026** (doc **WP.29/2026/138**); EU transposition is pending; **C1 binds new tyres sold from
2028-06-30**, **C2 2030-04**, **C3 2032-04**; **Euro 7 itself applied 2026-11-29 with the tyre leg excluded**.
**That is a ~19-month build window with a hard close.**

1. **Test-campaign provenance store.** One record per convoy campaign: SRTT batch identity, candidate tyre
   identity, route, conditions, operator, resulting **index**, and the chain of custody to the approval file.
   **`threshold` is an index — type it as such and never coerce it to a mass per km.**
2. **Re-derive against the one institutional model, do not embed it.**
   `rivm-syso/tyre-friction-abrasion-emission` (**EUPL-1.2, 13,829 B / `2684098cbd75`**, RIVM) is the only
   institutional artefact on the plane. ⚠️ **EUPL-1.2 is copyleft with a compatibility list** — use it to
   validate your own implementation's behaviour and cite it; **do not link it into a client's closed stack.**
   `sweetfamine/TireWay` (**GPL-3.0**, 35,149 B / `3972dc9744f6`) is the second and is also copyleft.
3. **Portfolio exposure view.** Which SKUs in a manufacturer's or importer's range have **no index on file**,
   bucketed by C1/C2/C3 and therefore by **2028-06-30 / 2030-04 / 2032-04**. **This is the deliverable a
   commercial sponsor signs: it converts a regulation into a dated list of products at risk.**
4. **Sidewall capture to tie physical stock to the record.**
   `rd3n-ai/machine-vision-tire-id-conveyor` (**MIT**, 1,069 B / `f40d2aa8cb2d`, pushed **2026-11-11**) reads
   brand/size/**DOT** off a moving wheel; `esolnguyen/tire-sidewall-text-extraction` and
   `aminKMT/Tire_Size_Recognition_MLLMs` (**both unlicensed** — reference only) show the MLLM route and its
   error modes. **Use the MIT one; read the other two.**

## P553 🆕 — The tyre-label QR/EPREL migration, and it is deliberately NOT a dealer tool *(nueva, pase 31 — EMEA)*

🔴 **The trap, first.** `COM(2026) 565` of **2026-06-24** (Omnibus XII, **2026/0169(COD)**) **proposes to
REMOVE tyre-labelling obligations from VEHICLE DEALERS** (`N234`). **A dealer-facing label compliance product
is therefore aimed at a duty the Commission has proposed to delete.** Tyres Europe is separately on record
opposing extension of obligations to **tyre fitters**. ⇒ **Build for the SUPPLIER and the EPREL channel.**

**What changes, and why the existing code is nearly right.** The proposal **replaces Annex III**, makes the
**QR code compulsory**, **drops the supplier's duty to upload a label image to EPREL** (the database generates
labels itself), and passes the **QR + EPREL registration number** down the supply chain. Three permissive
generators already exist and all three render the **superseded** label:

| Repo | Licence (byte-read) | Stars | What it needs |
|---|---|---|---|
| [OdinsHat/tyre-label-generator](https://github.com/OdinsHat/tyre-label-generator) | **BSD-3-Clause** — 1,513 B / `bfe2fa047ce3` | 7★ | new Annex III geometry + QR |
| [IliaIdakiev/eu-tyre-label-generator](https://github.com/IliaIdakiev/eu-tyre-label-generator) | **MIT** — 1,061 B / `3881c4d9cdf1` | 6★ | same |
| [ViktorStiskala/tyre-energy-label](https://github.com/ViktorStiskala/tyre-energy-label) | **MIT** — 1,073 B / `8442d2a29efc` | 3★ | same |

**Recipe.** Fork the **BSD-3-Clause** one (most permissive, highest star, cleanest separation) → re-point
rendering at the revised Annex III → add the **EPREL registration number + QR** as first-class fields → emit
the supply-chain payload the proposal requires → **flag every SKU whose EPREL record is missing or stale.**
⚠️ **`binds_from` is `unmeasured`: the proposal is NOT adopted.** Ship the renderer behind a feature flag
keyed on adoption, and keep the old Annex renderable — **this is the shortest-half-life deliverable on the
plane, and it is also the cheapest.**

## P554 🆕 — Brazil's end-of-life tyre reverse-logistics declaration warden *(nueva, pase 31 — LATAM)*

**Why LATAM inverts the plane.** In every other region the strong moment is early (approval, label, pressure).
**In Brazil the strong moment is the LAST one, and it works physically while having almost no software:**
**CONAMA Res. 416/2009** (confirmed still in force by a 2026 paper) obliges **manufacturers and importers** to
collect end-of-life tyres and route them to **licensed** destinations; **Lei 12.305/2010 (PNRS)** spreads
shared responsibility across makers, importers, distributors and retailers; **IBAMA publishes annual tyre
reports**; recovery is claimed **>95 % sustained since 2009**. **And `end of life tyre recycling` returns 2
repositories, ceiling 5★, unlicensed, last pushed 2017-09-06** (`N241`).

**The deliverable is a reconciliation, not a portal.**
1. **Units placed on the market** (production + imports, by tyre class) **versus tonnage recovered**, on the
   declaration period IBAMA uses. **The obligation is proportional — so the product is the ratio and its
   evidence.**
2. **Licensed-destination registry with validity dates.** A destination that lapses mid-period invalidates the
   tonnage routed to it. **Model destination licences as intervals, not booleans** — the same shape this KB
   used for the `.DDD` evidence ledger and the cronotacógrafo warden.
3. **Chain-of-custody records** from collection point → transporter → licensed destination, with the weight at
   each hop and the discrepancy flagged rather than silently reconciled.
4. **Refuse to invent the schema.** 🔴 **IBAMA's declaration format was NOT read this pass** (`1075-G9`) —
   build the internal model, and keep the export layer swappable until the real form is in hand.
5. 🔵 **Positioning line that is true and unusual:** in LATAM the buyer is not racing a deadline and is not
   failing the duty — **they are passing it at >95 % and cannot prove it cheaply.** **Sell defensible
   evidence of a duty already being met**, which is a different pitch from every other region on this plane.

## P555 🆕 — The APAC dual-certification evidence matrix (IS ⟷ GB ⟷ UN R117) *(nueva, pase 31 — APAC)*

**The gate here is a CERTIFICATE, and one of its dates has already passed.** India: the **Pneumatic Tyres and
Tubes for Automotive Vehicles (Quality Control) Order, 2009** makes BIS certification and the **ISI mark**
compulsory; a **BIS circular of 2026-03-30 required licensees to implement IS 15633 by 2026-08-05**, after
which **no licence is granted without it**; passenger car **IS 15633**, truck/bus **IS 15636**, tubes
**IS 13098**; foreign plants use **FMCS** and must appoint an **Authorised Indian Representative**; 2026
amendments allow licences up to **5 years** with annual fees. China: **GB 9743-2024 / GB 9744-2024** in force
**2025-05-01**, CQC implementation rules **CQC-C1201-2024**, **CNCA-C12-01:2024** from **2025-01-01**,
existing CCC certificates unaffected. ⚠️ **One vendor reports rolling resistance and wet grip becoming
mandatory within CCC from May 2026 — single-sourced, no SAMR/CNCA confirmation** (`1075-G3`).

**Recipe — a conformance matrix, because a manufacturer selling into both satisfies two regimes whose test
bases differ.**
1. One row per **(SKU, regime, standard edition, certificate, expiry, test report)** across **IS / GB / UN
   R117**, with the **test basis** named per row — the regimes are not mutually recognising, and a single
   report rarely satisfies both.
2. **Model standard EDITIONS, not standard names.** `GB 9743-2024` ≠ `GB 9743-2016`; `IS 15633` has editions
   whose implementation the BIS circular dated. **An edition field is what makes the matrix survive a year.**
3. **Represent the unmeasured requirement explicitly.** Add `rolling_resistance_required` and
   `wet_grip_required` as **tri-state** (`yes` / `no` / **`unmeasured`**) and populate China's as
   **`unmeasured`** with the vendor source attached. **Build the structure; do not harden the claim** —
   exactly as pase 30 did with the GB 1589—2026 numeric limits.
4. **Land it as a migration, not a compliance tool.** India's date has passed and China's editions are
   current, so the near-term value is **gap closure across an existing portfolio**, with UN R117 as the
   third column for EMEA-bound SKUs. 🔴 **Japan and Korea are NOT in the matrix because they were not
   measured** (`1075-G4`) — leave the columns declared and empty rather than absent.

## 🏋️ New on 2026-12-07 (twentieth pass, pase 30) — **P545–P549**, the heavy-vehicle mass & dimension compliance plane. **Every recipe below is shaped by `N216` (Gate 13, the instrument gate: never scope the measurement, because it needs a legally calibrated sensor that cannot be forked — scope the planning and buy the sensor) and by `N217` (the base engine is correct and its DEFAULTS are the United States statute). The first recipe is the cheapest high-value deliverable this KB has identified on any plane: the engine already models the duty, and only five numbers are wrong.**

## P545 🆕 — The regional mass-&-dimension defaults overlay for Valhalla, because the engine is right and the numbers are American *(nueva, pase 30 — base, global)*

**The base, and do not fork it:** [`valhalla/valhalla`](https://github.com/valhalla/valhalla) — **MIT**, licence
resolved via a **44 B** `LICENSE.md` pointer to `COPYING` (**1,135 B / `8bdb14aebb00`**), **6,520★**, pushed
2026-12-04. It is the only routing engine with **`axle_load` as a first-class truck-costing parameter**
(`src/sif/truckcost.cc`), alongside `weight`, `height`, `width`, `length`, `hazmat`.

**The defect to fix (`N217`), read from the source this pass:**

```
kDefaultTruckWeight   = 21.77f;  // 48,000 lbs
kDefaultTruckAxleLoad =  9.07f;  // 20,000 lbs  == 23 U.S.C. 127 single-axle max
kDefaultTruckHeight   =  4.11f;  // 13'6"
kDefaultTruckWidth    =  2.6f;   // 102.36 in
kDefaultTruckLength   = 21.64f;  // 71 ft
kTruckAxleLoadRange   = {0, 9.07, 40.0}
```

**The wiring, and it is a configuration artefact, not a code change:**

1. Build a **jurisdiction → limits table** as versioned data (YAML/JSON), keyed `(jurisdiction, instrument,
   edition, in_force_from)`. **The edition and the date are not optional** — `GB 1589` means different limits
   before and after 2027-07-01 (`N220`), so a table storing the bare standard number will serve the wrong
   limit for a year.
2. Seed it with what this pass verified: **US** 20,000 lb single / 34,000 lb tandem / 80,000 lb gross **or the
   Federal Bridge Formula, whichever is lower** (23 U.S.C. § 127, 23 CFR 658, guidance FHWA-HOP-19-028);
   **EMEA** 40 t GVW / 44 t intermodal per Directive 96/53/EC, with the drive axle as a **two-valued
   configurable (11.5 t | 12.5 t)** because the revision is still deadlocked (`N222`); **China** GB 1589, with
   GB 1589—2026 scheduled 2027-07-01 / 2028-01-01; **Brazil** PBT/PBTC with `(limit, channel) → tolerance`
   (`N221`); **India** the MoRTH advisory table, GVW capped at the sum of permissible axle weights (`N223`).
3. Inject per request as Valhalla `costing_options.truck` — **no fork, no patch, no rebuild**.
4. Put the overlay **once** in [`routingpy/routingpy`](https://github.com/routingpy/routingpy) (**Apache-2.0**,
   11,357 B / `c71d239df917`) so GraphHopper (**Apache-2.0**, 11,359 B / `600cc67cc4cb`) gets it too.
5. Stand it up with [`nilsnolde/docker-valhalla`](https://github.com/nilsnolde/docker-valhalla) (MIT) and demo
   it in [`valhalla/web-app`](https://github.com/valhalla/web-app) (MIT), which already has the constraint
   fields wired.

⚠️ **Do not pick `Project-OSRM/osrm-backend` for this** despite its 8,275★ and BSD-2-Clause: **no native truck
profile with mass/dimension constraints.** It is the star ceiling and the wrong tool.

**Deliverable:** a jurisdiction limits table + a thin overlay + a conformance test per region. **Effort: days.
Value: every subsequent recipe on this plane depends on it.**

## P546 🆕 — The pre-departure load screen, which is the only part of the duty that does not need a calibrated instrument *(nueva, pase 30 — global)*

**Gate 13 states the scope boundary (`N216`):** you cannot prove an overload without a legally calibrated
weighbridge or WIM sensor. **So do not build the measurement. Build the screen that runs before the truck
moves**, where the inputs are declared rather than measured and no instrument is implicated.

**The wiring:**

1. **Load geometry → per-axle distribution.** [`hansehe/ContainerLoading`](https://github.com/hansehe/ContainerLoading)
   — **MIT, 1,073 B / `34cb4111e5f4`**. Placement determines per-axle mass, **which is the quantity the law
   actually limits** (and the quantity Brazil gives a *separate*, larger tolerance to). ⛔ **Do not use
   `mahdims/3D-bin-packing` (70★)** — it is the category's star ceiling and has **no licence** (21 probes).
2. **Axle group check.** Implement the **Federal Bridge Formula** over consecutive axle groups including the
   **outer-bridge group spanning the whole vehicle** — a truck can pass both single and tandem limits and still
   fail the formula (`N226`). 🥇 **There is no open-source implementation to adopt: `bridge formula axle`
   returns exactly one repository on GitHub** (`andylua-beep/kales-heavyhaul-tipper-compliance`, **MIT**,
   1,097 B / `588cadd9db14`, 0★, three weeks old). **Read it, then write your own with tests.**
3. **Limits** from `P545`'s table.
4. **Route feasibility** via Valhalla with the screened mass, so the screen and the route agree.
5. **Agent layer** patterned on [`x3allamerican/skills`](https://github.com/x3allamerican/skills) —
   **Apache-2.0, 11,357 B / `c71d239df917`**, the one genuine compliance artefact in a 577-repo sweep (`N227`).
   Extend its skill format; do not invent another.

**Output:** PASS / PASS-WITH-PERMIT / TRANSHIP, with the governing instrument cited per decision.
**The third verdict is not decoration** — Brazil requires excess above tolerance to be **transbordado** before
the vehicle moves (`N221`), and China's campaigns target **source-company loading** directly (`N220`).

## P547 🆕 — Brazil's two-channel tolerance engine, because the same offence has two different tolerances and the instrument decides which *(nueva, pase 30 — LATAM)*

**The finding this is built on (`N221`):** CONTRAN Res. **882** grants, at the **weighbridge**, **5 %** over
PBT/PBTC and **12.5 %** per axle — but **zero tolerance** when the offence is established **from the fiscal
document**. Base: **Lei 7.408/1985** as amended by **Lei 14.229/2021**.

🥇 **The modelling consequence, and it is the whole recipe:** a compliance engine with one `tolerance` field is
**wrong for Brazil**. The field is **`(limit_type, channel) → tolerance`** with
`channel ∈ {weighbridge, fiscal_document}` and `limit_type ∈ {PBT, PBTC, per_axle}`. The tolerance exists for
the **instrument's measurement error**, not for the carrier — which is why the invoice channel gets none.

**The wiring:** `P546`'s screen, plus a **channel-aware** evaluator; join the declared cargo mass on the nota
fiscal against the screened mass **before dispatch**, because that is the channel with no slack; emit a
transbordo instruction when the weighbridge channel would be exceeded.

**Scope honestly, and say this to the client:** a **MPF** technical note reports **no national weighing system
since 2014** and asks CONTRAN to regulate **weighing in motion**; a **DNIT/UFRGS** deck dated **March 2026**
covers PBT and per-axle tolerance and **HS-WIM**. ⚠️ **Neither was read in full this pass (`1074-G3`), and the
HS-WIM regulatory position is therefore UNMEASURED.** ⇒ **Sell the dispatch-side engine, which is certain;
do not promise WIM integration against a regime that may not exist yet.**

## P548 🆕 — The 超限/超载 two-boolean model for China, delivered before GB 1589—2026 lands *(nueva, pase 30 — APAC)*

**The defect this prevents (`N224`):** English collapses **超限** (exceeding the **national standard or posted
sign** — what the infrastructure bears) and **超载** (exceeding the **rated load on the vehicle's registration
certificate** — what the vehicle is approved to carry) into one word, "overload". Chongqing's rule, in force
**2025-09-01**, defines them separately. **A vehicle can be one and not the other**; different bases, different
enforcers, different remedies. This KB has the precedent: `N104` recorded that a merged `IVI` acronym would
*"corrupt both planes."*

**The wiring:**

1. **Two booleans, never one:** `exceeds_infrastructure_limit` (GB 1589 edition + posted/bridge limits) and
   `exceeds_rated_capacity` (registration certificate). Evaluate and report independently.
2. **Make the edition a first-class key.** **GB 1589—2026** was issued in 2026 and applies **2027-07-01** to
   newly type-approved models and **2028-01-01** to already-approved models. ⇒ **The model must hold both
   editions simultaneously and select by `(approval_date, evaluation_date)`.** A single-edition table will be
   wrong for roughly a year. 🥇 **This is a sellable window: the engagement that lands before 2027-07-01 is a
   migration, which is worth more than a compliance tool.**
3. **Source-side duty.** Dazhou's campaign (to **2027-07-31**) names **source-company illegal loading** and
   **illegal modification to raise capacity** — so the screen belongs at the **loading dock**, not the gate.
4. **Severity banding** from real enforcement: a Shanghai case at **101.15 t / 226.29 % over**, with **>100 t
   classified a major accident hazard** and penalties against the undertaking **and its named officers**.

⚠️ **Hard limit on this recipe: the numeric limits in GB 1589—2026 were NOT read** — the standard's full text
was not reachable from this session (`1074-G2`). **Build the structure, label the numbers `unmeasured`, and
make reading the standard the engagement's first line item.**

## P549 🆕 — The licence audit as the first billable artefact, because on this plane the two most-starred systems are the two you must not use *(nueva, pase 30 — guardrail, global)*

**Why this is a guardrail and not hygiene:** on this plane the **211★** TMS is **PolyForm Noncommercial 1.0.0**
and the **198★** one is **BUSL-1.1**, while the plane's WIM ceiling is **"all rights reserved."** GitHub serves
all three as **`NOASSERTION`** — the same label it gives the 6,520★ **MIT** engine (`N218`). **A filter that
reads `NOASSERTION` as "unknown, probably fine" ships a non-commercial licence into a client engagement.**

**The procedure, and every step was executed in this pass:**

1. **Never trust the metadata field.** `NOASSERTION` resolved to **four** destinations here, three not open source.
2. **Byte-read the file and publish `bytes + SHA-256`.** Probe `main`/`master`/`develop` × `LICENSE`,
   `LICENSE.txt`, **`LICENSE.TXT`**, `LICENSE.md`, `COPYING`, `license.txt`, `LICENCE`. 🔴 **`1074-R2`: casing
   varies on the stem AND the extension independently** — OSRM's file is **`LICENSE.TXT`** (uppercase
   extension), which neither a standard-case nor a lowercase probe list catches, and education p1073's Frappe
   case was a lowercase **stem**. **Probe both.**
3. **Follow pointers, and do not gate on size.** Valhalla's `LICENSE.md` is **44 B** and *points*. 🔴
   **Education's `1073-R3` 100-byte floor is withdrawn (`N228`): a 44 B file resolved a 6,520★ repository.**
4. **For BUSL, read the parameter block and then `git log`.** Change Date and Change License are per-**version**
   (`N219`): Trenova's elapsed `2026-11-16` frees what was published before it, **not the 2026-12-03 push.**
   **Pin a commit, record its date, archive the licence text as it stood.**
5. **Never conclude from byte count.** `1,097 B` appears here with SHA `588cadd9db14` and in education p1073
   with `3c056b34a476` — **same size, different licence file.**
6. 🔴🔴 **Do not use `curl -sI github.com` as the existence check** — it returns **403 for a real repo and 403
   for a fabricated name** in this environment. Use `search/repositories` metadata **plus** a 200 from
   `raw.githubusercontent.com` on a real path, and **keep a deliberately fabricated repository in the test set
   as a negative control.**

**Deliverable:** a one-page licence register per candidate base — repo, pinned commit, licence file path, bytes,
SHA-256, verdict, and the verification channel used. **It is cheap, it is defensible, and on this plane it is
the difference between a shippable engagement and a legal incident.**

## 🪪 New on 2026-12-07 (nineteenth pass, pase 29) — **P540–P544**, the road transport operator licensing plane. **Every recipe below is shaped by `N206` (a licence can convert by date, so the licence is measured at the commit, not at the project) and by `N203` (the supply is named after the enforcing agency, not the duty). The first recipe is unusual for this KB: the knowledge layer is already written, Apache-2.0 and 100 files deep — the work is EXTENSION and EVIDENCE, not construction.**

## P540 🆕 — The operator-licence compliance agent, extended from the only permissive skill set on the plane (North America first, and the hard part is already done) *(nueva, pase 29 — base)*

**The base, and do not rebuild it:** [`x3allamerican/skills`](https://github.com/x3allamerican/skills) — **Apache-2.0, 11,357 B / `c71d239df917` (canonical, byte-and-hash verified)**, `v1.0.0`, **100 `SKILL.md` files in 12 tiers**, 803 KB. It already contains the duty: **`operating-authority-and-registration`** (read in full, 5,507 B: USDOT via the Unified Registration System; **MC / MX / FF** at **$300**; private carriers MC-exempt; **BOC-3** process agent per state; **MCS-90** on every hazmat policy; **BMC-91/91X** at **$750K** general freight and up to **$5M** hazmat), plus `dot-audit-readiness`, `new-entrant-safety-audit-prep`, `csa-bsi-scoring`, `dataq-disputes`, `fmcsa-portal-navigation`, `dot-investigation-types`.

**Wiring:**
1. **Fork and keep the Apache-2.0 NOTICE.** Drop `skills/` into the agent's skill directory (`.claude/skills/`, `~/.cursor/skills/`), or `npx skills add x3fleetsafety/skills` — ⚠️ **that owner 422s in the search API but is live by `git ls-remote`, and its `LICENSE` hash is identical: it is the same repository behind a rename redirect (`N204`).**
2. **Register access:** [`arthurtyukayev/python-safer`](https://github.com/arthurtyukayev/python-safer) (**MIT, 1,063 B**) as the SAFER client. ⚠️ **Last pushed 2025-01-04 — pin it, write your own contract test against the live page, and expect to maintain the scrape (`N212`).**
3. **Evidence spine:** every answer the agent gives is written to an append-only record carrying `{usdot, mc, question, skill_file, skill_sha256, answer, retrieved_at, source_url}`. **The `skill_sha256` is not decoration — it is what lets you prove in an audit which version of the guidance you acted on.**
4. **Boundary (the rule P19 set and this plane does not relax):** the agent **computes, assembles and recommends**; **FMCSA grants authority**. Never render an agent output as a determination.

**Why it is worth doing:** the knowledge layer that would normally cost the engagement its first six weeks already exists under a licence Globant can build on, and it has **five stars** — so no client has seen it.

## P541 🆕 — The ERRU risk-rating engine, built from a formula the regulator published and nobody implemented (EMEA, and it is the highest-value gap on the plane) *(nueva, pase 29 — regional)*

**The gap, measured:** `ERRU road transport undertakings` **0** · `ERRU register` **0** · `OLBS operator licence` **0** · `carrier safety measurement system` **0**; **6 of 6 invented negative controls dead**. **No open client, schema, mock or fixture exists for the register that decides whether a European haulier may trade.**

**The asset nobody used:** **Commission Implementing Regulation (EU) 2022/695** lays down *the common formula for calculating the risk rating of a transport undertaking* **in its Annex**; **Commission Implementing Decision (EU) 2026/907 (27 Apr 2026, OJ 29 Apr 2026)** sets the standard reporting form for checks triggered by that rating, under **Art. 17(1) of Reg (EC) 561/2006** and **Art. 9 of Directive 2006/22/EC**; **Commission Reg (EU) 2016/403** classifies the serious infringements that lead to loss of **good repute**; **Reg (EC) 1071/2009** (as amended by **Reg (EU) 2020/1055**) sets the four conditions — establishment, good repute, financial standing, professional competence.

**Wiring:**
1. **Read the Annex of 2022/695 FIRST and transcribe the formula with its article number beside each term.** ⛔ **BLOCKING PREREQUISITE: this pass could NOT read it — `eur-lex.europa.eu` returned HTTP 000 (`1069-G7`). Do not start this recipe from the KB; start it from the Official Journal.**
2. **Domain model, ~5 fields per infringement:** `{undertaking_id, infringement_class (per 2016/403), gravity, date, check_type}` + derived `risk_band`. Lift the surrounding entity shapes from [`dvsa/vol-app`](https://github.com/dvsa/vol-app) (**MIT, 1,090 B / `d45268efc3e9`**, ~215 MB PHP, pushed 2026-12-06) — **the only public example on Earth of what an operator-licensing system actually holds.** Read it as a model; do not deploy it.
3. **Output the 2026/907 standard form**, not a dashboard. The form is the deliverable because the form is what the enforcement authority must record.
4. **Guardrail:** the engine produces a **band and an evidence pack**; the Member State's competent authority rules on good repute and withdrawal.

**Target scope expansion to lead with (`N211`):** **since 1 July 2026, Reg 561/2006 reaches international and cabotage goods carriage above 2.5 t** — a population of van operators with no compliance function, already in scope. ⚠️ Secondary-sourced.

## P542 🆕 — The ANTT/RNTRC integration, because Brazil is the one jurisdiction on this plane with an actual interface (LATAM) *(nueva, pase 29 — regional)*

**Why LATAM leads here and nowhere else (`N213`):** ANTT **publishes webservices**, so someone wrapped them. The EU has a register with no client; the US has a lookup with rotting scrapers; Brazil has an API.

**Wiring:**
1. **Start from** [`stoix-dev/antt-webservices-postman`](https://github.com/stoix-dev/antt-webservices-postman) — **MIT, 1,079 B / `908e8a10ab15`**, © 2026 Facilisys LTDA (Stoix), pushed **2026-09-13**. It is a runnable Postman collection for **CIOT (`pefServices`)**, **RNTRC** and ANTT open data. **Generate the client from the collection; do not hand-write the HTTP layer.**
2. **Geospatial layer, optional:** [`duduluiss/geologistica-qgis`](https://github.com/duduluiss/geologistica-qgis) (pushed 2026-11-30) spatialises official Brazilian transport/cargo/fleet data. ⚠️ **Copyleft AND ambiguous: header says GPL v3, grant says "version 2 or later", and the 750 B file is a notice stub, not the licence body (`N214`). Keep it in a separate process behind an interface, or get a lawyer's read first.**
3. ⛔ **Do NOT vendor** [`AurocaAmaFarofa/Automacao-Antt`](https://github.com/AurocaAmaFarofa/Automacao-Antt) — on-plane, pushed 2026-10-26, and **no licence, proved by 18 probes**. Read it for the endpoint shapes; write your own.
4. **Cross-border value:** pair with the `mexico-cross-border-operations` skill from P540's base for USMCA lanes.

## P543 🆕 — The TMS build on Trenova, with the licence measured at the commit (global, and the recipe exists because the answer changed three weeks ago) *(nueva, pase 29)*

**The base:** [`emoss08/Trenova`](https://github.com/emoss08/Trenova) — **199★**, pushed 2026-12-03, AI-driven asset-based TMS. **GitHub says `NOASSERTION`. It is Business Source License 1.1 — 4,454 B / `145bf5f13a94` — with `Change Date` 2026-11-16 and Change License GPL v2-or-later. The date fired 21 days before this pass, so `main` as read on 2026-12-07 is GPL-2.0-or-later (`N206`).**

**Wiring, and step 1 is not optional:**
1. **On the day you commit: `curl` the `LICENSE` at your exact pinned SHA, record bytes + sha256 + the `Change Date` line in the engagement file.** The licence says the Change Date *"may vary for each version"*, and `LICENSE` did **not** resolve at `v0.9.9`, `v0.9.6`, `v0.5.0` or `v0.1.0` (`N207`). **"Trenova is GPL now" is not a property of the project.**
2. **Decide the deliverable shape from that measurement, not from the star count.** GPL-2.0-or-later ⇒ fine for an **internally operated platform**; **not** for proprietary software shipped to a client. If the client needs proprietary, use Trenova as the reference implementation and build on Apache **OFBiz** instead. ⚠️ **OFBiz, Odoo, Fleetbase and ERPNext licences were NOT byte-read this pass — gap carried.**
3. **Compose the compliance layer from P540** on top, keeping the Apache-2.0 skills in a separate module so the copyleft boundary is a process boundary.

## P544 🆕 — The guardrail recipe: the licence-drift monitor that prevents the incident this plane is built to cause *(nueva, pase 29 — guardrail, "la receta que evita el incidente")*

**The incident this prevents, and it is not hypothetical — it is this pass:** a KB, a proposal or an architecture document asserts "repo X is open source / is not open source", and **the statement silently becomes false** because (a) a **BSL `Change Date` fired** with no commit (`N206`), (b) a **per-version Change Date differs** from `main` (`N207`), (c) **GitHub's classifier says `NOASSERTION`** over a real and restrictive licence (fleet corrections 15 and 16 landed this pass), (d) the **header version contradicts the grant version** (`N214`), or (e) **two repository names are one artefact** and the tier is double-counted (`N204`).

**Wiring — a scheduled job, ~60 lines, no dependencies:**
1. **Inventory:** every third-party repo in the engagement, pinned to a commit SHA.
2. **Per repo, per run:** `curl -sL -o f https://raw.githubusercontent.com/{repo}/{sha}/LICENSE` over the probe matrix this KB uses — **branches `main`/`master`/`develop` × names `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`, `license`, `apache-2.0.LICENSE`, `LICENSE-MIT`** (pase 28 and `technology`-29 each added a name and a branch to this matrix). Record **`stat -c%s`** bytes — **never `$(...)`, which eats the trailing newline and shifts every count by one (`technology`-29's law, confirmed again this pass on Trenova: 4,454 vs 4,453)** — plus **sha256**.
3. **Assert five things, and fail the build on any of them:**
   - the **sha256 changed** since the last run;
   - the file contains **`Change Date`** and that date is **≤ today** (⚠️ or is within 90 days — warn before it fires, not after);
   - the **header licence version ≠ the version in the grant sentence**;
   - the file is **< 2,000 B while naming GPL/AGPL/EPL/MPL** (a notice stub, not the body — the repository is not shipping the terms);
   - **two inventory entries share a licence sha256 and a byte count** (likely one artefact under two names — reconcile before counting either).
4. **Also record the absence positively:** when all probes 404, write **"NO LICENCE — absence proved by N probes"** with the matrix size, exactly as this pass did for three repositories. **An unproved absence and a proved absence are different facts.**
5. **Output:** a dated line per repo in the engagement file. **The artefact is the history, not the current state** — it is what lets you say which licence you relied on in which month.

**Why this is the guardrail of the pass:** every other recipe here depends on a licence statement, and this plane proved that a licence statement can go stale **while the repository sits untouched**. ⇒ **Measure licences on a schedule, not at the start of a project.**

## 🎓 New on 2026-12-06 (eighteenth pass, pase 28) — **P535–P539**, the driver training, testing and instructor-accreditation plane. **Every recipe below is shaped by `N186` (ask what the duty's actor is CALLED before concluding there is no supply) and by `N190` (on a plane whose payload is the state's own examination content, the repository's licence covers the code and says nothing about the data). The first recipe is unusual for this KB in that the hard part is already built and MIT: the work is conformance, not construction.**

## P535 🆕 — The test-result conformance harness, generated from the state's own published schema rather than designed (EMEA-first, and it is the plane's largest buildable asset)
**The duty:** a recorded driving-test result must be complete, category-correct and defensible, because it is the evidential basis of an administrative act (`N198`).
**What already exists, so do not build it:** `@dvsa/mes-test-schema` **3.56.0** — **28 statutory test categories**, one JSON Schema plus TypeScript types each, **113 files**, **8,467 B** of shared core definitions, category `B` at **53,862 B / 59 definitions** (`N195`). MIT by npm metadata.
**Wire it together:**
1. `npm pack @dvsa/mes-test-schema@3.56.0`, **vendor the tarball and record its SHA-256.** 🔴 **Mandatory, not hygiene: the declared source repository `dvsa/mes-api-definitions` is not public (`N196`), so the tarball is the only artefact and its history is not inspectable.** Pin the exact version — there are **144** of them.
2. Generate a validator per category from `categories/<CAT>/index.json` (ajv, or `python-jsonschema` with the `index.d.ts` as the typing contract). Drive the suite from the **28 category directories** so a new category is a data change, never a code change.
3. Build the client's own record into `categories/schema-core-definitions.json`'s vocabulary — `applicationReference`, `candidate`, `examiner.staffNumber`, `testCentre`, `testSlotAttributes`, `activityCode` — and treat any field you cannot map as a **finding**, not as an extension.
4. Assert the three examiner identities separately (`examinerBooked`, `examinerConducted`, `examinerKeyed`) plus `rekey`/`rekeyReason`/`rekeyDate` and `delegatedTest`. **A record that collapses them into one "examiner" cannot answer a challenge** (`N198`).
5. Run `dvsa/des-mobile-app` (MIT, 2,700 files, cloned and read) as the **reference consumer**: when a mapping is ambiguous, the app's handling of the field is the authority, not your reading of the schema.
**What you must tell the client:** the schema is MIT and the application is MIT; **the question content is neither** (`N190`), and the booking interface does not exist (`N194`). This recipe covers the result, not the journey to it.
**Sale:** a conformance report per category and a pinned, hashed schema dependency — the two artefacts an auditor asks for and that no commercial driving-school platform ships.

## P536 🆕 — The question-bank provenance ledger, copied line for line from the only repository that got it right (EMEA and LATAM, and it is the recipe that makes the others legal)
**The duty:** if a deliverable presents official examination questions, somebody must be able to say which authority published each question, when, from which file, and under what claim of right.
**The model to copy:** `slaviboy/bulgarian-driving-exam-database`'s **`DATA_NOTICE.md`** (`N191`), read first-hand. Its structure is the deliverable: *where the content comes from* (agency's legal name, the official URL), *the legal basis* (Наредба № 38/2004, чл. 38, ал. 1), *per-record provenance* (original agency question ID + source-file URL + **SHA-256**), *the required attribution string*, and **an explicit "licence status — read before reusing"** section that states the authority attaches no licence, that no open-data release exists on the national portal **with the date it was checked**, and that the copyright exemption for state acts (ЗАПСП чл. 4, т. 1) **has not been confirmed for the question array by the agency or a court**.
**Wire it together:**
1. One row per question: `authority`, `authority_question_id`, `source_url`, `source_sha256`, `retrieved_at`, `category`, `has_image`, `has_video`.
2. **Fail the build when `source_sha256` is missing.** Provenance that is optional is provenance that is absent.
3. Hold the **images and videos separately and more strictly than the text** — that is precisely the part the Bulgarian notice flags as unresolved.
4. Add a per-jurisdiction `rights_status` field with three values only: *explicitly licensed* / *statutory exemption claimed, untested* / *all rights reserved*. Today: Bulgaria → exemption claimed-untested; Taiwan → **third party asserted CC BY 4.0 over agency material** (`N190`), i.e. do not rely on it; Greece, Germany, Brazil (MG) → silent; Brazil (BNQ via `simulado-cnh`) → **no licence at all, absence proven**.
5. Feed the ledger, not the questions, into any model-facing pipeline: a retrieval layer that cites `authority_question_id` is defensible; a fine-tune on scraped questions is not.
**Sale:** this is billable work that a client cannot do from the repositories alone, it is the gate on every other recipe, and it costs days rather than months.

## P537 🆕 — The accredited-provider continued-listing gate (North America, and the whole open tier is zero)
**The duty:** in the United States a new CDL driver must have been trained by a provider listed on the **FMCSA Training Provider Registry**, and the provider must satisfy **49 CFR 380.719** to stay listed — reporting changes of name, address or status within **30 days**, retaining state licensure documentation and permitting an FMCSA audit.
**Measured supply: `ELDT entry level driver training` → 0 repositories. `training provider registry FMCSA` → 0. `driving instructor accreditation registry` → 0. `CDL training school` → 6, all at 0★, all unlicensed, five of them pushed in 2026 with descriptions like *"using AI front desk"*.** ⇒ **Nothing to compose. This is a build.**
**Wire it together:**
1. A registry-state monitor per provider location: poll `tpr.fmcsa.dot.gov`, diff the listing, and alarm on `removed` or `under review`. 🔴 **The removal wave is the reason this exists** — and the figures in circulation are inconsistent (`1066-G3`), which is itself the argument for the client holding its own time series rather than trusting a number.
2. A **30-day clock** per reportable change, seeded from the client's own HR and facilities systems, with the clock starting at the change and not at its discovery.
3. An audit-readiness dossier per location: instructor credentials, state licensure, curriculum coverage, and the certification records for every driver certified — the three things the 2026 investigations reportedly turned on (falsified records and improper certifications).
4. A **pre-hire gate** for the carrier side: before an offer, assert that the candidate's training provider was listed **on the date of training**, not on the date of the check. **The date-of-training assertion is the whole product**, and it requires the time series from step 1.
**What you must tell the client:** FMCSA's rulemaking **RIN 2126-AD00** is to strengthen initial and continued listing standards, so the rule surface will move; build the clock and the dossier, and keep the thresholds in configuration.

## P538 🆕 — The test-capacity forecaster, which is the ONLY lawful product left on the UK access problem (EMEA, and the recipe is mostly a refusal)
**The situation:** the demand is eight years old and unambiguous — a **61★** unlicensed scraper leads this entire plane (`N193`) — and in 2026 Great Britain **banned the thing it does**: two date changes from **2026-03-31**, third-party booking and management banned from **2026-05-12**, against resale reaching **£500** on a **£62** fee (`N194`, all secondary, `1066-G2`).
**The refusal, stated first because it is the deliverable:** 🔴 **do not build, buy, fork or operate a booking or cancellation-finding integration for Great Britain.** `test centre booking API government` → **0** repositories: there is no sanctioned interface, which means every implementation is scraping a service whose operator has just prohibited third-party booking on a candidate's behalf. **Tell the client this in the first meeting, and note that the measured supply — 61★, 40★, 23★, 16★, mostly unlicensed — is evidence of the demand and not a starting point for the build.**
**What to build instead:**
1. **A waiting-time forecaster per test centre** from published series — the NAO's December 2025 investigation quantified the stock (≈**400,000** backlog bookings, a further **360,000** tests still to enter the system at September 2025, relief not expected before **November 2027**) against a record **2.13 million** tests delivered in the year to August 2026 and ~**20-week** average waits.
2. **An instructor-side capacity planner**: given forecast waits per centre, when should a pupil be put forward, and what does the ban on third-party booking mean for the instructor's own workflow? The constraint is now a *compliance* input to scheduling.
3. **A readiness model, not a slot model**: `dvsa/mes-test-schema`'s fault vocabulary (`drivingFaults`, `seriousFaults`, `dangerousFaults`, `manoeuvres`, `controlledStop`, `independentDriving`) gives a **published, category-correct** structure for predicting readiness from lesson records — and it is MIT (`P535`). **Moving a pupil's attempt one week later with evidence beats moving it two weeks earlier by bot.**
**Sale:** the same economic pain, addressed on the side of the market the regulator has left open — and `N194` generalises it: wherever scarcity sits at the obligee's front door, sell forecasting and readiness, never access.

## P539 🆕 — The post-1.020/25 unbundling kit for Brazil (LATAM, and the state removed the product this plane's whole private tier was built to sell)
**The change:** **Resolução CONTRAN 1.020/25**, approved **2025-12-01**, removes the obligation to attend an autoescola for a first licence. **Both DETRAN exams remain mandatory.** Preparation may come from autonomous instructors, remote or asynchronous teaching or public traffic schools; the ministry publishes the theory content free; and the official estimate is up to **80%** off a cost reaching about **R$5,000**. ⚠️ Vigência and whether the 20-hour practical minimum was cut or removed are **in conflict between sources and not averaged here** (`1066-G4`).
**Why the existing supply does not survive it:** `autoescola` → **724** repositories, **4★ ceiling**, almost all unlicensed student exercises (`N200`), and every one of them models *enrolment, class scheduling and hour-counting* — **the obligations the resolution has just removed.** The CRM was the product; the mandate was the moat.
**Wire it together:**
1. **Content delivery with evidence, not hour-counting**: the candidate must arrive at the DETRAN exam prepared, and the deliverable is a per-candidate progress record tied to published content, not an attendance register.
2. **Build on the measured LATAM artefact, not on the swarm**: `txsoft-opensource/simulador-detran-mg` (**MIT**, 1,077 B `35ff96a69d25`, pushed **2026-11-23**, 5 live branches including `questoes/segundo-lote`, timed runs, commented corrections, progress history) is the only maintained open base in the region. 🔴 **Use its code and apply `P536` to its content** — and do not touch `Roundeprigous/simulado-cnh`, which carries the federal Banco Nacional de Questões with **no licence at all, absence proven over 10/10 filename variants**.
3. **An autonomous-instructor marketplace spine**: credential checks, lesson records and payments for instructors who are no longer inside a school. **This is the demand the resolution creates and there is no open artefact for it in any region.**
4. **A state-facing exam-integrity layer**: with schools no longer gatekeeping, identity at the exam becomes the control point. DVSA's schema already names the field — `identification`, `trueLikeness` (`N197`) — and the concept transfers even though the system does not.
**What you must tell the client:** the regulatory direction here is the opposite of the UK's and of India's (`N199`). A platform designed for Brazil in 2026 must assume **no mandatory school, mandatory exams and a free public theory course**, and anything built on compulsory attendance is building on a repealed obligation.

## ☣️ New on 2026-12-06 (seventeenth pass, pase 27) — **P530–P534**, the dangerous-goods / hazardous-materials road-transport plane. **Every recipe below is shaped by `N170`, Gate 10: ask what the duty's output IS before asking whether it is buildable. A document exchanged between private parties has an institutional open base (EMEA, 626 files of Apache-2.0); a permission the state grants has none and never will (China); an inspection event has the inspector's checklist and nothing else (Brazil). And `N177` governs all five: the dangerous goods list itself is not available under any open licence, so every one of these recipes has the same first line item.**

Every repo named below had its existence and **real default branch** settled with `git ls-remote --heads` on **2026-12-06** (21 live, 1 negative control dead), its licence **byte-read** over 10 filename variants with `sha256` against two canonical positive controls, and four of them were **cloned and read**.

## P530 🆕 — The eFTI subset-conformance harness, generated from the regulator's own schema rather than hand-maintained (EMEA, and it is the plane's largest buildable asset)

**Why this exists.** **Regulation (EU) 2020/1056 applies in full on 2027-07-09**, when competent authorities in every Member State must accept regulatory freight information presented electronically through a certified eFTI platform — and **Article 2 brings dangerous-goods information under ADR, RID and ADN (Directive 2008/68/EC) within scope**, consistent with ADR Chapter 5.4. The EU has already published the gate: `EFTI4EU/reference-implementation`, **Apache-2.0, 626 files, 40 live branches, pushed 2026-11-26**. 🔴 **So the work is not the gate. The work is that "one regulation" is 184 national subsets, and the subsets live inside a 1.3 MB XSD annotation (`N176`).**

**Wiring.**

| Step | Use | Note |
|---|---|---|
| 1. Gate and transport | [EFTI4EU/reference-implementation](https://github.com/EFTI4EU/reference-implementation) (**Apache-2.0**, 11,357 B `c71d239df917`) | Gate core, registry of identifiers, eDelivery AP connector, WS plugin. ⚠️ **Replace the authentication layer — the README says its OpenID model is "very limited" — and do not deploy as-is, which it also says** |
| 2. Subset matrix | Parse `schema/xsd/consignment-common.xsd` (**1,303,764 B**) for `<subset id= status=>` | **22,573 tags, 184 identifiers, 26 member-state prefixes.** 🔴 **Treat `status` as a STRING, never an enum: 28 distinct values, positional compounds to 16 segments, and three single-instance anomalies (`c` lowercase once under `EL05`, `MS` once under `AT01`, `M/1` three times under `DE01`). A closed enum fails on 3 fields in 22,573 — too rare to catch in test, certain in production** |
| 3. Test corpus | [EFTI4EU/efti-data-tools](https://github.com/EFTI4EU/efti-data-tools) (**Apache-2.0**) | Filters subsets and generates conformant random XML. **One run per subset gives you 184 free test corpora** |
| 4. Discovery | [Rig14/eDelivery-SMP-SML](https://github.com/Rig14/eDelivery-SMP-SML) (**MIT**, 1,069 B `73f64abd4ac4`) | SMP/SML dynamic discovery worked example in the eFTI context |
| 5. The DG fields specifically | 5 elements, **99 of 557 field definitions (17.8%)** | `dangerousGoods`, `dangerousGoodsIndicator`, `dangerousGoodsLogisticsPackage`, `loadedDangerousGoods`, `transportDangerousGoods` — plus `reportable quantity` and the **exemption-calculation** terms (`eFTI1751`, `eFTI1752`) that decide whether ADR applies at all |
| 6. The data | 🔴 **Nothing open exists** | See **P532**. The schema says *which* field holds the UN number; it does not tell you the UN numbers |

**Assumptions stated.** **No EUR-Lex, UNECE or Commission text was byte-read from this environment** — the 2027-07-09 date and the ADR Chapter 5.4 scope come from named-source search results including a UNECE working paper reference. ⚠️ **EUR-Lex also carries a separate "by 21 August 2027" Member State *reporting* obligation; do not confuse it with the application date.** **Confirm both against the Official Journal before contracting.**

## P531 🆕 — The box-14 normaliser, which is the one job on this plane that genuinely needs a language model (Global, and the standard is already written)

**Why this exists.** `NCB-Hazcheck/opendgd` states the problem better than this KB can: *"The IMDG Multimodal Dangerous Goods Form is standardised. The data behind it is not. Every shipper, forwarder, carrier and terminal holds the same declaration in a different shape, and box 14, the safety-critical goods description, is free text composed differently by every system. That means re-keying, transcription errors, and declarations that can't be checked automatically."* 🔴 **Free text in a safety-critical field, re-keyed between four parties, is a language problem with a legal consequence — and unlike most of this plane, it is not blocked by the missing data table, because the target shape is published.**

**Wiring.**

1. **Target shape:** `spec/opendgd.schema.json` — **29,700 B, 24 `$defs`** covering `dangerousGoodsItem`, `packaging`, `weights`, `flashpoint`, `temperatureControl`, `emergencySchedule`, `radioactive`, `fumigation`, `permit`, `cargoTransportUnit`, `qualifiers`. **Required at the root: `openDgdVersion`, `documentType`, `regulation`, `consignment`.** Licence: **CC BY 4.0** for the spec — free to adopt, attribution to *"OpenDGD by NCB Hazcheck"*.
2. **Worked examples as your first eval set:** the repo ships three — **UN1090 acetone, UN3480 lithium battery, UN2915 radioactive**. **Three classes with three completely different mandatory field sets is a better starting eval than a hundred synthetic rows.**
3. **Extraction:** the model's job is *free text → schema-valid JSON*, and the contract is **schema validation, not model confidence**. Reject, never coerce.
4. **Rendering back to the legal artefact:** `tools/render-dgd/` (**Apache-2.0**) — a CLI plus `server.mjs`, `src/render.mjs`, a `watermark.mjs` and a DOCX template (`spec/form/opendgd-dgd-template.docx`). **You do not have to draw the form.**
5. 🔴 **The gate that makes it sellable:** every field the model fills must carry provenance — source span, and `extracted` versus `defaulted` versus `human-entered`. **A declaration is a legal statement by the shipper; an unattributed model output cannot be one.**

⚠️ **Scope honestly:** OpenDGD is **IMDG** (sea), multimodal in intent. **It is not ADR road, and it does not claim to be.** For a road-only client it is the best available canonical shape and a deliberate adaptation, not a drop-in.

## P532 🆕 — Acquire the dangerous goods list, as a line item, before anything else is scoped (Global, and it is the plane's moat)

**Why this exists.** `N177`: **six independent GitHub queries at `total_count` 0** for the UN dangerous goods list / ADR Table A / 49 CFR 172.101 Hazardous Materials Table. **There is no openly-licensed copy of the table that every system on this plane needs.** And the three near-misses each fail differently, which is what makes this a procurement question rather than a search question:

| Route | What it is | Why it is blocked |
|---|---|---|
| [datasets/IMO-IMDG-Codes](https://github.com/datasets/IMO-IMDG-Codes) | 12★, *"Official IMDG Codes… as described by the IMO"* | 🔴 **No licence file (proven, `main`, 10/10 variants 404), over a copyrighted IMO publication. Two defects, not one** |
| [kociembadamian/dangerous-goods-rest-api](https://github.com/kociembadamian/dangerous-goods-rest-api) | *"programmatic access to the full dangerous-goods database"* | 🔴 **No licence file (proven)** |
| [ClarenceCheang/dangerous-goods-api](https://github.com/ClarenceCheang/dangerous-goods-api) | **MIT**, 8 MCP tools, 157 UN numbers | 🔴 **Cloned: 6 files. The table is on `fortitude21.com`, outside the grant, with no key and therefore no contract (`N183`)** |

**The recipe, and it is commercial rather than technical.**

1. **Price the licensed source first.** The authoritative texts are published works: UNECE sells ADR, the IMO sells the IMDG Code, and the US table is in the CFR. **Only the US route is public-domain-adjacent and it covers one jurisdiction.**
2. **Scope to the client's actual UN numbers.** A chemical distributor ships tens of entries, not thousands. **`ClarenceCheang/dangerous-goods-api`'s own 157-liquid and 92-points coverage is the existence proof that a useful subset is small.**
3. **Use the free artefacts as a VALIDATOR, never as the source.** Call the MCP server to check your table; do not let it be your table.
4. 🔴 **Put the licence question in the statement of work in writing.** On this plane the most useful repositories are unlicensed, not permissive — **8 of 21 probed (38%) have no licence file at all, proven over 10 filename variants on the branch `ls-remote` actually returned.**
5. **Then the derived assets become cheap:** segregation matrices, tunnel-code routing, placard rendering and 1.1.3.6 exemption arithmetic are all small logic over the table. **The table is the moat; the logic is a fortnight.**

## P533 🆕 — Invert Brazil's inspection checklist into the carrier's pre-trip gate (LATAM, and the specification is free because the enforcer published it)

**Why this exists.** `N180`: `produtos perigosos` returns **the richest on-plane yield of any regional query (~10 of 14)** and **every one is the inspector's side** — `checkpp` (*"Fiscalização de Produtos Perigosos — Checklist Automatizado"*), `fiscalizacap-prf-pp`, two `Fiscaliza-o-PP` apps, a `simulado`, a UN-data repo. **All 0★, all unlicensed.** 🟢 **And the reason is a gift: ANTT publishes an official Manual de Procedimentos de Fiscalização do Transporte Rodoviário de Produtos Perigosos (4th edition, 2021) under Resolução ANTT 6.056/2024 amending 5.998/2022, with DNIT operating STRPP. The exact list of things a vehicle will be measured against is a public document.**

**Wiring.**

1. **Derive the checklist from the official manual, not from the GitHub apps.** The apps are unlicensed and uneven; **the manual is the normative source and it is free.** Use the repos only to see which items practitioners find hard.
2. **Invert the direction.** The enforcer asks *"is this vehicle compliant?"* at the roadside. The carrier needs *"will this vehicle pass?"* **before** dispatch. **Same item list, opposite moment, and the second one is worth money.**
3. **Make it an exception queue, not a dashboard.** The deliverable is the list of loads that will fail, with the manual's clause cited per item.
4. **Wire the register lookups** through [mcp-dir/antt_produtos_perigosos-mcp](https://github.com/mcp-dir/antt_produtos_perigosos-mcp) (**MIT**, 1,081 B `6998025002ea`) if the client accepts a metered dependency — ⚠️ **it is "pay per query with prepaid credit", so it is an operating cost per dispatch, and it must be modelled as one.**
5. **Reach past Brazil deliberately.** [edwardfariasromero/entrenadores-hazmat](https://github.com/edwardfariasromero/entrenadores-hazmat) (Haz-Mat Uruguay / DNB, pushed **2026-12-04**, **no licence**) is the only other LATAM artefact found. **The region is not Brazil, but the open-source evidence almost is.**

⚠️ **State the moving parts in writing.** ANTT's **audiência pública 005/2026** is revising the regulation; a Senate *projeto de decreto legislativo* to partially suspend Resolução 5.998/2022 was **returned for redistribution on 2026-04-14**; blog enforcement figures (**62 vehicles seized, 97 infraction notices**) have **no period and no official source**; and **no Planalto, ANTT or DOU text was byte-read from this environment.** 🔴 **Do not quote the clause numbers of a regulation under active revision without pulling the current DOU text.**

## P534 🆕 — The "what does the law produce?" triage, run in week one, before a region is even chosen (Global, and it is Gate 10 as a billable deliverable)

**Why this exists.** `N170`. Six jurisdictions, one duty, and the open-source supply is predicted not by wealth, not by regulatory maturity and not by state generosity, but by **what the duty's output is addressed to**. `N179` is the proof that the usual proxy fails: **on this plane EMEA is a year AHEAD of the United States on the identical sodium-ion/state-of-charge change — ADR 2027 final and in force 2027-01-01 versus HM-215R still an NPRM — while pase 26 found the same EMEA three years PAST a deadline with 17 member states in infringement.** ==> **"Regulatory maturity by region" is not a property of a region. Scoping on it is how an engagement picks the wrong continent.**

**The triage, four questions, one page per jurisdiction.**

1. **What does the law actually produce?** A **document** exchanged between private parties · a **rulebook** a human obeys · a **permission** the state grants · a **telematics stream** · an **inspection event**. 🔴 **This is the question, and the other three only refine it.**
2. **Who are the counterparties, and do they need to interoperate with each other?** If two private parties must agree on a wire format, an open base will exist or can be created. **If the only counterparty is the state, it will not** (China: richest machine-mediated DG duty on Earth, two repositories, 0★, one admitted mock-up).
3. **What is already published, and by whom?** ⚠️ **Check the enforcer as well as the obligee.** Brazil's open tier is entirely enforcement-side because the *fiscalização manual* is the only published spec (`N180`). **An official enforcement manual is a free requirements document and most engagements never look for one.**
4. **Can you lawfully use what you find?** 🔴 **On this plane, 38% of probed repositories have no licence at all, and the two most useful — the full ADR goods database and the DATEX II roadside interface — are both among them.** Probe branches with `ls-remote` **before** licence files, enumerate **all** filename variants, and **read the file even when the API says `NOASSERTION`** — on this plane that label marked the single best-licensed artefact (`N175`).

**Deliverable.** A per-jurisdiction page with an explicit **`interoperate` / `comply-only` / `state-monopoly` / `enforcement-mirror`** verdict, and a recommendation that follows mechanically: **build the gateway where parties interoperate; build the pre-trip gate where there is an enforcement mirror; sell advisory and refuse to quote software where the state is the sole counterparty.** ==> **On this plane the most valuable sentence a studio can deliver in week one is "the law here produces a permission, not a document, so there is nothing to integrate and here is what to do instead."**

## 🛡️ New on 2026-12-05 (sixteenth pass, pase 26) — **P525–P529**, the compulsory motor-insurance verification plane. **Every recipe below is shaped by `N157`, Gate 9: the first deliverable is never "a verification service" — it is the answer to "may a party acting on data that is not its own address this channel by machine, and under what instrument?" Of eight jurisdictions measured, exactly one says yes.**

## P525 🆕 — The IICMVA-conformant carrier verification service (North America, and it is the largest statutory-mandate-to-zero-supply gap in this KB)

**Why this exists.** Several US states oblige **every insurer** writing motor business to *"develop, host and support a web service"* that answers a DMV's policy-number + VIN query in real time. West Virginia requires it of all insurers **except those specifically granted an exemption** (W.Va. Code §17D-2A-6A, page dated 2026-09-24); Mississippi's MSVIVS imposes the same against the **IICMVA Model User Guide for Implementing Online Insurance Verification**. **`IICMVA` on GitHub: `total_count` 0.** The mandate falls on hundreds of carriers *individually*, and not one of them has published a conforming implementation.

🔴 **Read the architecture before quoting:** in this model **the state holds no insurance register at all.** An engagement that proposes to build or integrate "the US insurance database" has misread the statute (`N159`).

**Wiring.**

| Step | Use | Note |
|---|---|---|
| 1. Policy source of truth | [kishorjakkula/LatticePolicy](https://github.com/kishorjakkula/LatticePolicy) (**Apache-2.0**, 13★) | Multi-tenant policy admin — the carrier side already models policy, vehicle and term |
| 2. Conformance target | **IICMVA Model User Guide**, as republished by state DMVs (Alabama Dept of Revenue, Nevada DMV copies) | ⚠️ **Pin the version in the contract.** Observed version strings across official copies: **V4**, **Issue 5**, **V7.0**, plus an unconfirmed claim of **v1.2 (Jan 2026)**. **The standard's own version is not consistently identifiable from the published documents** |
| 3. The answer contract | Policy number + VIN in, **confirmed / not-confirmed / unknown** out | 🔴 **Never a boolean.** Under the *reporting* model, "any vehicle registration not tied to an insurance record is considered uninsured" — an inference, not a fact |
| 4. Non-functionals | Per-carrier web service, DMV-only caller, auditable request log | The caller is statutorily restricted; build the allowlist as a first-class feature, not a config file |

**Assumptions stated.** The state list and the "19 states real-time as of mid-2026" figure come from a non-authoritative blog and are **not verified**; `iicmva.com` was not reachable from this environment. **Confirm the obliged-carrier list and the current model version with the client's state regulator before the first sprint.**

## P526 🆕 — The NIID verification gateway, because Nigeria's channel is a USSD short code (EMEA, and the cheapest high-impact build on the plane)

**Why this exists.** Nigerian third-party cover is compulsory, a **2025 reform act ties valid cover to a national database**, and police, the **FRSC** and vehicle inspection officers verify a certificate against the **Nigerian Insurance Industry Database** at the roadside through **`AskNIID`, USSD `*565*11#`**. The insurance commissioner is reported as saying **fewer than a quarter of vehicles carry valid cover**. GitHub supply: **0**.

🟢 **The opportunity is the exact shape of `N157`:** a USSD code is maximally reachable by a human with any handset and no internet, and almost unreachable by software. **A fleet operator with 400 vehicles cannot check 400 of them by dialling.**

**Wiring.** 1) A USSD-session gateway (the client's telco aggregator — this is a commercial integration, not an open one). 2) A batch reconciler keyed on plate, holding **last-checked timestamp** and **response verbatim**. 3) `LatticePolicy` or the client's own book as the expected-state side. 4) Exception queue, not a dashboard: the deliverable is the list of vehicles whose cover could not be confirmed.

⚠️ **All Nigerian figures here are commercial or press sources; NAICOM was not read.** State that to the client in writing. ⚠️ **A USSD gateway sends third-party vehicle and policy identifiers across a telco; treat the session log as personal data from day one.**

## P527 🆕 — The two-credential Japanese validity model, because Tokyo offsets the two dates on purpose (APAC, and it is a correctness recipe, not a growth one)

**Why this exists.** A vehicle with no **自賠責** cover **cannot apply for 車検** — the duties are chained at issuance. **But the expiry dates are deliberately not aligned: 自賠責 validity is commonly set to expire about one month AFTER the 車検 expiry.** 🔴 **Any system that uses inspection validity as a proxy for insurance validity is wrong by construction for roughly 30 days per vehicle per year, and wrong in the direction that reports an uninsured vehicle as covered.**

**Wiring.** Model **two independent dated credentials with a dependency at issuance only**: `shaken_valid_to` and `jibaiseki_valid_to`, neither derived from the other, plus an explicit `source` field per date (sticker read, certificate, dealer record). Reconcile against MLIT's own loop — it writes to keepers whose renewal is unconfirmed **roughly six months past expiry**, so a six-month-stale record is not yet an enforcement event and must not be escalated as one.

⚠️ **No 2026 reform of the 自賠責 regime was found.** Penalty-point figures conflict between vendor blogs and are **not** used here. **GitHub supply for `自賠責`: 6 results, 0 on-plane** — the top hit by stars is a 26,944★ Chinese book list (`N165`).

## P528 🆕 — The LATAM register gateway built on a CC0 specification you did not have to write (LATAM, and it is the fastest start anywhere on this plane)

**Why this exists.** [placapi/placapi-openapi](https://github.com/placapi/placapi-openapi) publishes, under **CC0-1.0**, an **OpenAPI 3.1.0 document with 85 paths and 85 operations** covering **RUNT, SIMIT, SOAT, revisión tecnomecánica, vehicle tax, FASECOLDA valuation, pico y placa for 30 cities, driving licences, RUES, SISBEN and RUAF**. **That is the richest machine-readable description of a LATAM vehicle register in existence, it is free to copy, and it spans at least four planes this KB already tracks.**

**Wiring.**

| Step | Use | Note |
|---|---|---|
| 1. Contract | `openapi.json` from `placapi-openapi` (**CC0**) | Generate your own client and server stubs; the schema is the deliverable, not the vendor |
| 2. Reference client | [placapi/placapi-node](https://github.com/placapi/placapi-node) (**MIT**, 1,064 B `505110881c19`) | Permissive, small, current |
| 3. Certificate rendering, **if and only if** the client needs the document | [jeyson-pereira/Kfshe.Soat.Certificados](https://github.com/jeyson-pereira/Kfshe.Soat.Certificados) (**MIT**) | 🔴 **Cloned: its repositories are backed by `DataMockHelper.cs` / `DatosColombiaHelper.cs`. Replace the mock layer before anything else, and know that in Colombia the agent checks RUNT, not your PDF** |
| 4. Owner-side expiry | [SAM0-0/AUTO-TRACK](https://github.com/SAM0-0/AUTO-TRACK) (**MIT**) | For the fleet-operator wallet view |
| 5. The 24-hour hole | An explicit `pending_registration` state | 🔴 **A newly bought SOAT takes about a day to appear in RUNT. For that window a legally insured vehicle is unverifiable, and the agent checks RUNT. Model it, or you will report lawful drivers as uninsured** |

🔴 **Two things to put in the statement of work, not the appendix.** (a) `LICENSE.es` scopes the CC0 dedication to **`openapi.json` and `postman.json` only** — the grant does not cover the rest of the repository, and no licence detector will tell you that (`N163`). (b) One Colombian consumer guide states that **any portal charging for RUNT verification "operates outside the law"**, and PlacApi is metered. **Get a local legal opinion on the charging question before putting a paid aggregator in a client's compliance path.** Flagged, **not** asserted.

## P529 🆕 — The "may we call it?" pre-engagement audit, run before any code is scoped (Global, and refusing to quote is the feature)

**Why this exists.** `N157` is the whole plane: of eight jurisdictions measured in five regions, **exactly one — the Netherlands — permits a third party to address the channel by machine, and it holds eight of the plane's nine non-scraper clients worldwide.** The other seven produce **zero** regardless of how good their registers are. **China has the richest channel on Earth here and zero supply.** ==> **Scoping a verification build before answering this question is how an engagement discovers in month three that there is nothing to integrate with.**

**The audit, five questions, one page per jurisdiction.**

1. **Who holds the record** — the state, a bureau, or **the carriers individually** (the US answer, and the one that surprises people)?
2. **What is the channel** — API, open dataset, CAPTCHA'd portal, government app, USSD code, or **a sticker on the windscreen**?
3. **May a third party call it, under which instrument**, and is the caller list statutorily closed?
4. **What does it return** — a boolean, a verdict, a premium calculation, or a document?
5. **What is the consequence of "no cover"**, and who executes it? 🔴 **India is the warning: VAHAN, the IIB and ANPR all exist, 56% of vehicles are uninsured, and the Supreme Court has floated denying fuel at the pump. Where a state with working data channels reaches for a physical chokepoint, detection was never the binding constraint** (`N162`).

**Deliverable.** A per-jurisdiction matrix with an explicit **`buildable` / `gateway-only` / `no-channel`** verdict, and a written refusal to quote a verification product for any jurisdiction in the third class. ==> **On this plane the most valuable thing a studio can sell in the first week is the sentence "in this country there is nothing to call, and here is what to do instead."**

## 🔁 New on 2026-12-05 (fifteenth pass, pase 25) — **P520–P524**, the odometer / mileage-integrity plane. **Every recipe below is shaped by `N144`, the channel gate: the deliverable is never "a mileage database", it is the ENDPOINT and the reconciliation across endpoints, because the plane's twenty-year natural experiment shows a register without an endpoint produces nothing.**

Every repo named below had its URL probed with `git ls-remote` on **2026-12-05** and its licence
**byte-read** from `raw.githubusercontent.com/<slug>/HEAD/<file>` the same day, against the canonical
positive control `apache/.github` 11,357 B `c71d239df917`. **Stars are stated because on this plane they
are the warning**: the whole on-plane tier is 0★, so **every recipe here is a build, not an adoption.**

## P520 🆕 — The national mileage register reference implementation, aimed at the 2 December mandate (EMEA, and the clearest supply gap this KB has recorded)

**Why now, with a date.** `N145`: the **2 December 2026** provisional agreement on **2025/0097(COD)**
requires member states to **record odometer readings from periodic tests in national databases or vehicle
registers**, extending to readings **between** tests via authorised workshops and connected-vehicle data.
Formal adoption is pending and then transposition follows — so **up to 27 jurisdictions need this artefact
and none of them can buy it open-source today**: twelve on-plane repos, **0★ each** (`N148`).

**The wiring, and the honest part is that the core is greenfield.**
- **Reading ingest from the test lane** — adapt [`Garcy99/OpenOBD`](https://github.com/Garcy99/OpenOBD)
  (**MIT**, 1,077 B `c3bbc4dc6b63`, 0★). It is the only artefact that already models
  **odometer-and-VIN consistency across modules**, which is the detection primitive: a cross-module
  disagreement is the signature of tampering, not a low number.
- **Workshop/connected-vehicle leg** — [`mickeyl/LTSupportAutomotive`](https://github.com/mickeyl/LTSupportAutomotive)
  (**MIT**, 1,070 B `cfe2fa5e02b3`, **257★** — the strongest permissive anchor reachable from this plane):
  OBD2 *and* VIN decoding in one library, so the reading and the identity come from one dependency.
- **Channel, which is the actual deliverable** — copy the shape that demonstrably creates an ecosystem.
  Model the read API on **RDW's CC0 open data** (dataset `jqs4-4kvw` is the odometer-judgement code table)
  and the gated per-vehicle series on **DVSA's** pattern. Client-side proof that the shape works:
  [`j3lte/rdw-data`](https://github.com/j3lte/rdw-data) (**MIT** 1,096 B `3ee97c3395dd`),
  [`tigattack/dvsa-mot-history-api-py`](https://github.com/tigattack/dvsa-mot-history-api-py)
  (**MIT** 1,066 B `d6f926704263`).
- **Publish the verdict AND the series.** 🔴 **The Netherlands publishes the *tellerstandoordeel* — the
  judgement — as CC0 while the readings behind it are not open.** A register that ships only the verdict
  cannot be audited and cannot support a dispute. **Ship both, with the verdict derivable from the series.**

**Assumptions, stated:** the directive text is **not** byte-read (`unece.org`/`eur-lex` unreachable from
this environment — see the channel-gap note in `intel/trends.md`); the between-tests leg rests on
**single-outlet** reporting; and **formal adoption has not happened**, so scope will move.
**Why a client pays:** the mandate is dated and the supply is nil. **Sell the channel specification first
— `N144` says the endpoint, not the database, is what creates everything downstream.**

## P521 🆕 — The cross-border mileage reconciler (EMEA → Global, and it is the leg that no national register can ever close)

**The measurement that defines it (`N146`), replicated by two independent instruments.** Belgium:
**0.12%** tampering domestically vs **0.50%** on imports (**4.2×**), with imports **12.7%** of
transactions. Germany: **0.9%** local vs **4.6%** imported (**5.1×**). **Belgium runs the best register on
Earth and its residual fraud is concentrated exactly where its register stops — at the border.** And the
criminal form, November 2026: **174 trucks**, **48,674,800 km** erased, cleared into New Zealand on
**forged Japanese export certificates**.

**The wiring.** A reconciliation service, not a register: ingest the **origin-country** series where a
channel exists (DVSA MOT history via `tigattack/dvsa-mot-history-api-py`; RDW via `j3lte/rdw-data` or
[`friedt/kenteken-check-NL-RDW`](https://github.com/friedt/kenteken-check-NL-RDW), **MIT** 1,082 B
`b0f5fd8d17f2`, 7★ and the freshest client on the plane) → normalise to one VIN-keyed series with
`mickeyl/LTSupportAutomotive` for VIN decoding → run monotonicity and plausibility checks adapted from
[`tkachakech/fuel-fraud-forensics`](https://github.com/tkachakech/fuel-fraud-forensics) (**MIT**, 1,067 B
`388de577e17a`, 0★ — the only permissive forensic tool on the plane) → **flag the import, not the car**.

**The commercial hook, and it is the EU's own new rule.** `N145`'s package has the registration state
**accept a test certificate issued in another member state for six months**. **That is a cross-border
document-acceptance rule arriving on the same instrument as the odometer-recording duty — so the
reconciler is in scope of the same transposition project** (joins `P42`).
**Assumption:** only two member states currently expose a usable channel, so for the other 25 this is a
**document-and-workshop** reconciler, not an API one, until their registers exist.

## P522 🆕 — The mileage-integrity service for a market whose federal register has no client (North America)

**The gap, measured.** `nmvtis` → **9 repositories, 0 at ≥10★**, and the only implementation that reports
to it is [`Ptcd/junkyard-management-standalone`](https://github.com/Ptcd/junkyard-management-standalone)
(**no licence file**, 14 names probed) — **a junkyard system, not a mileage product**. The duty is old and
strong (**Truth in Mileage Act**; disclosure content and exemptions in **49 CFR Part 580**) and the
reported scale is large (**NHTSA's long-standing estimate of ~450,000 vehicles/year**; consumer losses
cited above **US$1bn**; **Wisconsin detections rose 1,736 → 5,961 between 2023 and 2024** with
**US$36.8M** estimated buyer losses). **Canada, independently: CARFAX Canada reported 20,642 vehicles with
suspected rollbacks** from reports ordered in 2025, released **May 2026**, and **OMVIC attributes ~1,500
cases to unlicensed "curbsiders"**.

**The wiring.** There is no open channel to call, so the reading must be taken from the vehicle:
`mickeyl/LTSupportAutomotive` (VIN + OBD2) + [`navyansh1/CAR-OBD-Dashboard-AI`](https://github.com/navyansh1/CAR-OBD-Dashboard-AI)
(**MIT**, 1,073 B `d09c59e60f35`, **29★** — the best-starred permissive reader on the plane) for the live
read → `Garcy99/OpenOBD` for **cross-module consistency** → the disclosure artefact itself as the output.
⚠️ **Do not fork [`go4vik/CAR-OBD-Dashboard-AI`](https://github.com/go4vik/CAR-OBD-Dashboard-AI): licence
sha and description are identical to `navyansh1`'s and it is a clone pushed 7 days later** (`N148`).

**The boundary, and it is the pricing argument.** 🔴 **Part 580 exempts older model years from written
disclosure** (one source states model years 2010 and older; ⚠️ **not confirmed against the eCFR, which is
unreachable from this environment — verify before quoting**). **The exempt tail is exactly the high-fraud
population, so a product scoped to the statutory duty misses the cases. Scope to the transaction, not to
the disclosure form.** **Boundary unchanged across P520–P524: the agent computes, assembles and
recommends; the accountable human signs the disclosure.**

## P523 🆕 — The export-certificate verification gate (APAC, and the one place on this plane with a proven criminal loss to price against)

**Why here.** The **New Zealand** conviction (`N146`) is this plane's only quantified criminal outcome:
**174 trucks**, **48,674,800 km**, **NZ$5.6M** profit, **2y5m** imprisonment, **NZ$315,000** company
penalty — and the fraud **passed compliance on forged Japanese export certificates**. 🟢 **The upstream
truth exists**: Japan's used-vehicle trade runs an industry-wide **Odometer Management System
(走行管理システム)** that dealers use to settle disputed mileage.

**The wiring.** A document-integrity gate ahead of compliance entry: OCR + field extraction on the export
certificate → cross-check the declared figure against (a) the in-vehicle read
(`mickeyl/LTSupportAutomotive` + `navyansh1/CAR-OBD-Dashboard-AI`), (b) **cross-module consistency**
(`Garcy99/OpenOBD`), (c) auction/history evidence where obtainable → **a refusal-to-certify verdict with
the evidence attached**, which is what a border authority can act on.

**Honest gaps that set the price.** ⚠️ **The integration route into the Japanese Odometer Management System
was NOT investigated** and it decides whether leg (c) is an API or a PDF pile — **the single highest-value
unknown in this recipe.** **China returned nothing** on this plane despite a targeted bilingual query
(`N156` region note) — **do not scope a China leg from this pass.** **India has no statutory hook at all**
(`N156`), so an India build is a private-marketplace product, not a compliance one.

## P524 🆕 — Capture the reading at the inspection that already happens (LATAM, and it is the cheapest entry on the plane)

**Why LATAM is not a greenfield despite zero supply.** Measured open supply is **zero by three queries in
two languages** (`quilometragem` 163/**0**, `odometro` 89/**0**, `kilometraje adulterado` **0**/**0**) —
**but the capture event already exists and is already compulsory.** **Chile:** the **revisión técnica
(PRT)** records mileage at every inspection — a dated, periodic, state-mandated reading, i.e. precisely
Car-Pass's input, already being collected. **Brazil:** **Detran-SP restored public display of inspection
history in May 2026**, and tampering is prosecuted as **estelionato, art. 171 Código Penal (1–5 years)**
with civil recovery as **vício oculto** under the CDC. **Argentina:** two 2026 judgments under the
**Ley de Defensa del Consumidor** awarded **AR$2,000,000** and **AR$6,000,000** for adulterated mileage.
**Mexico:** **no centralised odometer register exists**; the hook is fraud under the Código Penal Federal
plus the LFPC duty to describe used goods truthfully.

**The wiring, and it is deliberately the smallest build in this set.** At the PRT/vistoria lane: read with
`navyansh1/CAR-OBD-Dashboard-AI`, decode identity with `mickeyl/LTSupportAutomotive`, store a VIN-keyed
append-only series, and expose **one endpoint** — `N144` says the endpoint is the whole product. Then the
series, not an expert report, becomes the evidence in the consumer claims that LATAM courts are **already
deciding** (hence the awards above). **Reference the outcome, not the technology: Belgium cut fraud ~40-fold
with an ordinary database plus a statutory obligation** (`N149`), and **do not propose a ledger** (`N147`).

**Conflicts recorded, not resolved.** 🔴 **Chile's sources directly contradict each other** — one says
odometer tampering is fraud and falsification, another says **no law protects the used-car buyer**, a third
points to SERNAC under the consumer statute. **Do not state Chile's legal position; state that the reading
exists at the PRT, which is verifiable and is what the product needs.** ⚠️ The widely repeated Brazilian
claim that **"7 in 10" used cars have adulterated mileage** is a third-party citation with **no
retrievable methodology — carried as a flag, never quoted to a client.**

## 🔁 New on 2026-12-04 (fourteenth pass, pase 24) — **P516–P519**, the safety-recall / defect-notification plane

Every repo named below had its URL resolved with `git ls-remote --symref HEAD` and its licence
**byte-read** from `raw.githubusercontent.com` on 2026-12-04. **Do not build the detection layer** — it
exists nine times over and is free (see **N131–N132**). All four recipes build on the completion side.

## P516 🆕 — The recall-completion tracker: build the half nobody has built (Global, and this is the default recipe for the plane)

**The insight this recipe sells.** Nine permissive MCP servers already answer *"does this VIN have an open
recall?"* and have **under 10★ between them**, because `api.nhtsa.gov` answers it for free. Nobody has
built *"which of my vehicles are still unfixed, and what is it going to take to close them?"* — and that
is where the regulator, the OEM and the fleet all feel pain (**N131**).

**Wiring.**
1. **Fleet/vehicle spine — [traccar/traccar](https://github.com/traccar/traccar)** (Apache-2.0 canonical,
   11,358 B / `cfc7749b96f6`, norm `59d8f0ba87ad`, ★8,271, branch **`master`**, pushed 2026-12-04). It
   already holds vehicle, keeper and event history across **200+ device protocols**. Do not model vehicles
   yourself. UI leg: [traccar/traccar-web](https://github.com/traccar/traccar-web) (Apache-2.0, ★1,209).
2. **VIN normalisation — [cardog-ai/corgi](https://github.com/cardog-ai/corgi)** (ISC, 743 B /
   `039f667487a3`, ★333, `master`) for its **bundled offline database**: no rate limit, no outbound call,
   so a 50,000-vehicle fleet decodes in one pass. Python shops substitute
   [idlesign/vininfo](https://github.com/idlesign/vininfo) (BSD-3, ★154).
3. **Recall lookup — pick exactly one and pin the commit.** Default
   [theluckystrike/nhtsa-vehicle-recalls-vin-mcp](https://github.com/theluckystrike/nhtsa-vehicle-recalls-vin-mcp)
   (MIT, 1,071 B / `e98e0516b5f7`, `main`). **Do not default to the ★3 leader
   `cyanheads/nhtsa-vehicle-safety-mcp-server` without legal review — its Apache-2.0 body is reworded
   (N137).** Need CPSC/FDA too: [arhancanli/recall-check-mcp](https://github.com/arhancanli/recall-check-mcp)
   (MIT, matches on UPC *or* VIN).
4. **The part you write — the completion ledger.** One row per (VIN × campaign): `detected_at`,
   `owner_notified_at`, `appointment_at`, `parts_reserved`, `repaired_at`, `evidence_ref`. Work-order shape
   to copy from [jmnda-dev/fleetms](https://github.com/jmnda-dev/fleetms) (MIT, 1,069 B / `2947ada30c1c`);
   parts/warranty/accounting from [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework)
   (Apache-2.0, branch **`trunk`**, ★1,176).
5. **Agent role.** The agent chases: it drafts owner contact attempts, proposes slots against workshop
   capacity, escalates the vehicles that have failed *n* contacts, and explains each campaign in the
   keeper's language. **Keep the agent off the eligibility decision** — that is a lookup, and a
   deterministic one.

**Assumptions, stated.** Traccar gives telemetry, not a service-booking engine — step 4 is real
engineering, roughly the bulk of the build. The keeper's contact details are the client's data and
usually the worst-quality field in their estate; **scope a data-quality workstream or the agent chases
dead addresses.** US coverage is good via vPIC; outside the US, see P517–P519.

## P517 🆕 — The Brazilian licensing-block pre-check: the one place on this plane with guaranteed demand (LATAM)

**Why Brazil and not elsewhere.** Brazil is the only market measured in this KB where an open recall has an
automatic, non-negotiable commercial consequence: **it blocks vehicle licensing** via the digital CRLV-e,
with a reported **R$293.47** fine. For a fleet, a rental company or a dealer group, an unfixed recall is
therefore not a safety abstraction — it is **a vehicle that cannot legally be licensed**. And the open
supply for it is **zero**: `recall chassi veiculo in:name,description` returns **TOTAL=0** (**N132**).

**Wiring.**
1. **Spine and ledger as in P516** (Traccar + the completion ledger), which is licence-clean for a hosted
   Brazilian deliverable: Apache-2.0, ISC, MIT throughout.
2. **Lookup by *chassi*, not by VIN-decode-then-match.** Senacon/Senatran expose a free check by **plate or
   chassis** (*Carteira Digital de Trânsito* app and the Senatran portal). **There is no open client for
   it, and writing that client is the billable core.** Treat it as an integration against a government
   portal with no SLA: queue, back off, cache, and persist every response as evidence.
3. **Join to the licensing calendar.** The output that sells is not "this car has a recall" but **"these
   412 vehicles cannot be licensed in the window opening in March, and here is the workshop plan"**. The
   licensing deadline is what converts the finding into a budget.
4. **Agent role.** Spanish/Portuguese-language owner outreach, workshop scheduling against the licensing
   window, and a *prefeitura*/fleet-manager-facing explanation of why the vehicle is blocked.

**Assumptions, stated.** The R$293.47 figure, the 3.8M-unfixed figure and the sub-50% completion rate are
**reported, not primary-verified** (**N143**) — quote them as reported, with Senacon/Senatran named, and
confirm against the *Diário Oficial* before putting them in a proposal. No Mexican (PROFECO) or Argentine
equivalent was located this pass; **do not assume the pattern ports across LATAM** — it is a Brazil recipe.

## P518 🆕 — The EMEA member-state optionality navigator: build for 27 answers, because the mandate did not land (EMEA)

**What changed under this recipe's feet, two days before it was written.** The **2 December 2026**
provisional Parliament/Council agreement on the roadworthiness revision makes the recall-repair check
something inspectors **may** do — **the inspection-to-recall link is explicitly voluntary for member
states**, and the annual test for older cars was dropped. Earlier drafts would have failed a vehicle with
an unresolved recall outright (**N141**). So the EMEA deliverable is **not** one compliance product; it is
a configurable capability plus a per-country adoption tracker.

**Wiring.**
1. **Register ingestion — [thartmannsgruber-ai/eu-product-safety-engine](https://github.com/thartmannsgruber-ai/eu-product-safety-engine)**
   (MIT, 1,079 B / `063f71c301fc`, ★0, `main`): **EU Safety Gate / RAPEX / GPSR** screening. Be honest with
   the client that this is **a ★0 repo and the entire purpose-built permissive EMEA supply on this plane** —
   adopt it as a starting point you will own, not as a maintained dependency.
2. **A member-state policy table as a first-class entity**, not a config flag: per country, does the PTI
   check recall completion, is it advisory or blocking, which register is authoritative, and from what
   date. **This table is the product.** It is also the thing a client cannot build from a vendor datasheet.
3. **VIN/identity leg** — `corgi` (ISC) or `vininfo` (BSD-3) as in P516. **Do not expect a per-VIN EU
   recall API**: Safety Gate is a product-safety *alert* feed, not a vehicle-level entitlement service.
   Where a national register exists, it is a separate integration per country.
4. **Agent role.** Watch the register feeds, map an alert to affected vehicles in the client's estate, and
   maintain the member-state table by monitoring transposition — a genuine recurring-revenue task, because
   27 voluntary decisions arrive at 27 different times.

**Assumptions, stated.** The provisional agreement is **not adopted law**; whether any automatic-fail rule
survives is unestablished (**N141, N143**). Build the blocking-vs-advisory distinction as data from day
one, and **do not promise a client that an EU-wide mandate is coming** — this KB predicted exactly that
four days earlier and was wrong inside 48 hours.

## P519 🆕 — The Level-4 software-developer recall dossier: get ahead of Japan's January 2027 amendment (APAC, and the only recipe here where Globant is the duty-holder)

**Why this one matters disproportionately.** On **30 November 2026**, Japan's **MLIT** announced it intends
to extend recall obligations to **developers of Level 4 automated-driving software** — not only automakers
and parts makers — with amendments to the **Road Transport Vehicle Act** to be submitted in the **January
2027** ordinary Diet session, and **OTA updates and retrofitted systems singled out for attention**. Japan
is also set to adopt **UN R185** (L3/L4) effective January 2027.

**Every other recipe in this KB positions Globant as the supplier to a duty-holder. This one makes a
software integrator the duty-holder itself.** If a studio writes or integrates AD software for a Japanese
programme, a recall duty may attach to *its* artefact. That changes the engagement's risk posture, and it
should be raised with the client before the January session, not after.

**Wiring.**
1. **Register leg — [pipeworx-io/mcp-jp-mlit-recalls](https://github.com/pipeworx-io/mcp-jp-mlit-recalls)**
   (MIT, 1,070 B / `42501667035e`, ★0, `main`): MLIT recall **and improvement-measure** notifications over
   MCP. **The only non-US national recall register with an MCP server anywhere (N135)** — and note that
   Japan's *improvement measure* (改善対策) is a distinct, softer instrument from a recall; **model both or
   the dossier is wrong.**
2. **Build-provenance spine.** To answer "which vehicles ran the defective build?" you need
   version → VIN → OTA-delivery-status, keyed to software identity, not to a part number. Reuse this KB's
   software-update plane material (pase 16, UN R155/R156) rather than restarting it.
3. **The dossier itself — the deliverable.** Per release: build identity, ODD, change rationale, test
   evidence, affected-VIN set, OTA rollout and rollback state, and a defect-determination record with its
   date. Assemble with the assurance-artefact factory of **P14**; this is that pattern pointed at a new
   duty-holder.
4. **Agent role.** Continuously reconcile fielded build versions against the release register, flag
   divergence, and draft the notification pack — including the fleet-level near-miss evidence MLIT's study
   group has been weighing.

**Assumptions, stated.** This is a **proposal, not law**: the amendments had not been submitted at the date
of this pass, and the accident/near-miss reporting element is reported as still under consideration. All of
it is **secondary-sourced** (**N143**) — MLIT's own study-group documents were **not** readable from this
session. Sell it as **horizon-scanning and readiness**, never as a compliance obligation that already
exists. Korea and China were not searched in-language this pass; **China's SAMR route is different in kind**
— after the **2026-08-21** campaign (~4.3M vehicles, nine companies, mostly Tesla as reported), regulators
ordered automakers to file **proactive recall plans from their own self-audits**, which is an
audit-and-disclose duty rather than a notification duty, and needs its own recipe.

## 🪪 New on 2026-12-04 (thirteenth pass, pase 23) — **P512–P515**, the digital driving licence / mDL plane

Every repo named below was resolved with `git ls-remote` at publish time and its licence read as bytes.
**This is the first plane in this KB where no pattern needs a licence-remediation step — the permissive stack
is complete. Instead, three of the four begin with a trust-anchor step, because that is where this plane
actually blocks.**

## P512 🆕 — The relying-party mDL verifier, built permissive and gated on the trust list (North America, and the trust step is the critical path)

**Why this one first:** it is the plane's most requested build and the one most often mis-scoped. The code is
a solved problem; the trust fabric is a procurement item with a lead time and an external owner.

**Wire it:**

1. **Verifier core — `openwallet-foundation/multipaz`** (303★, **Apache-2.0**, 11,358 B `cfc7749b96f6`,
   pushed 2026-12-03). Use `multipaz` for ISO 18013-5 device retrieval and `multipaz-doctypes` for the mDL
   claim set. It is the only permissive component that covers proximity **and** online presentation.
2. **Add the online path up front, not later** — 18013-7 has **two** protocols (OpenID4VP and the W3C
   Digital Credentials API). `multipaz` implements both; building only proximity guarantees a second project.
3. **⛔ STOP — resolve trust anchors before writing verification logic.** A conformant reader without
   **AAMVA DTS** integration **may fail to validate real credentials** (AAMVA LE mDL Toolkit, April 2026).
   `VICAL mdoc` and `IACA certificates mDL` return **0 repos**; the only artefacts are
   [Mobile-Driver-License/ISO-18013-IACA-Certs](https://github.com/Mobile-Driver-License/ISO-18013-IACA-Certs)
   (Apache-2.0, **archived** 2025-03-19) and [lukasjhan/vical](https://github.com/lukasjhan/vical)
   (**no licence**, 2025-11-26) — **reference only; neither is a supply route.**
4. **Scope by state, from the start.** AAMVA listed **21 states + Puerto Rico** (mid-Jan 2026) and a later
   source **22 + PR** (18 Nov 2026) — ⚠️ **the sources disagree and the basis is TSA checkpoint acceptance,
   not issuance**; Texas, Florida and most of the Northeast are absent. **A nationwide US verifier is not a
   coherent requirement in 2026; a 22-jurisdiction one is.**
5. **Price certification by item.** AAMVA Guidelines v1.6 Appendix B: app/wallet/**PKI** against 18013-5 needs
   **independent expert certification**; **app functionality is self-certified**. Two different cost lines.
6. **Browser path caveat:** the W3C DC API is a **Working Draft** with multiple 2026 snapshots; gate it behind
   `typeof DigitalCredential !== "undefined"` and keep the proximity path as the fallback.

**Deliverable:** a verifier whose conformance claims are per-item and whose trust-anchor dependency is a
named, dated procurement risk. **Do not quote a fixed price for step 3.**

## P513 🆕 — The member-state wallet sprint against the 24 December 2026 deadline (EMEA, 20 days out at the date of this pass)

**Why it is urgent and unusually honest:** Regulation (EU) **2024/1183** requires every Member State to offer
at least one EU Digital Identity Wallet by **24 December 2026**. Reporting in late 2026 indicates **~24 of 27
have not yet made one available**; Germany has announced **2 January 2027** — *after* the deadline — the
Netherlands has signalled it will miss, and Malta expects partial functionality. **The sellable work is
remediation and late delivery, not greenfield.**

**Wire it:**

1. **Start from the library layer, never the app layer.** `eu-digital-identity-wallet/eudi-lib-android-wallet-core`
   (66★, **Apache-2.0**, 2026-12-03) and `eudi-lib-ios-iso18013-data-model` (14★, Apache-2.0) are permissive.
   The reference **apps** (`eudi-app-android-wallet-ui`, 245★) are **EUPL-1.2** — read them, do not fork them
   into a proprietary deliverable.
2. **Relying-party side:** `eudi-lib-android-verifier-core` (5★, Apache-2.0) — note **2026-07-30**, the
   stalest EU component, so expect to carry patches.
3. **Pick the national precedent that matches the client's licence tolerance:**
   **Italy** — `italia/eudi-wallet-it-python` (31★, Apache-2.0) plus PagoPA's **MIT** libraries
   (`pagopa/iso18013-android`, `pagopa/iso18013-ios`, `pagopa/io-react-native-iso18013`) — **the most
   permissive state-published code in the plane**. **Germany** — `de-eudi-wallet-backend` (33★, Apache-2.0)
   is the forkable half; `de-eudi-wallet-android` is EUPL-1.2. **Austria** — `a-sit-plus/vck` (79★,
   Apache-2.0) and `mobile-driving-licence-credential` (Apache-2.0) for the mDL claim set specifically.
4. **⚠️ Do not fork `privacybydesign/irmamobile`** (121★) into a proprietary product: **GPL-3.0**, and its
   LICENSE subtracts `assets/non-free` and every Yivi logo variant *above* the licence body.
5. **Cite the ARF correctly.** `eudi-doc-architecture-and-reference-framework` (782★) is **CC-BY-4.0** — you
   may reuse the text with attribution; it grants **no patent licence** and says nothing about code.

**Deliverable:** a member-state wallet built on the Apache-2.0 library layer, with the EUPL app layer cited as
reference, delivered against a statutory date that most of the region has already missed.

## P514 🆕 — The fleet / car-sharing driver-entitlement check, and the one place this plane pays for itself commercially (Global)

**Why this one is the business case:** every other pattern serves a government. This one serves the client who
must verify, at scale, that a person may drive a particular vehicle — rental, car-sharing, last-mile fleets,
insurance onboarding — and whose current process is a photograph of a plastic card.

**Wire it:**

1. **Reader:** `multipaz` (Apache-2.0) for proximity at the vehicle or counter; `stelauconseil/mdoc-web-verifier`
   (8★, Apache-2.0, 2026-11-13) for a browser-side check during remote onboarding.
2. **Use selective disclosure as the actual product.** An mDL can answer "is this person entitled to drive
   category B, and are they over 21?" **without disclosing the address or the licence number.** This is a
   data-minimisation win that is directly citable to a DPO — and it is the one mDL capability a photographed
   card can never match.
3. **Bind the person to the credential.** `multipaz-facenet` provides **on-device face matching and active
   liveness** (MediaPipe BlazeFace + MobileFaceNet) — the step that turns "a valid credential was presented"
   into "this presenter holds it". Keep it on-device and record only the boolean.
4. **Cross-border reality check, stated to the client before contract.** Interoperability holds only where
   both sides implement the standard. **Brazil's CNH Digital is not evidenced as ISO 18013-5 conformant and
   publishes no code; India's DigiLocker/mParivahan records are recognised at par with originals under MoRTH
   guidance but are likewise not evidenced as 18013-5 conformant.** A global fleet therefore needs **two
   paths — mdoc where it exists, document/QR verification everywhere else** — and the second path is the one
   that covers the larger population today.
5. **Fallback is permanent, not transitional.** With ~22 US jurisdictions and ~3 of 27 EU states live, the
   non-mDL path will carry the majority of checks through 2027. **Build it as a first-class path.**

**Deliverable:** an entitlement check with a privacy story (selective disclosure), a binding story (on-device
liveness) and an honest coverage map — plus the fallback that actually handles most of the volume.

## P515 🆕 — The issuing-authority mdoc pipeline, and the measured warning that comes with it (EMEA / Global)

**Why it needs its own pattern:** issuance is where a state's licence register meets a signed credential, and
the only authority-published code in this plane is **one repo at ★1 that stopped moving in April**.

**Wire it:**

1. **Read, do not depend on, [dvla/mdoc-builder](https://github.com/dvla/mdoc-builder)** — the **UK DVLA's
   own** mdoc builder, **MIT** (1,060 B `c36db01404df`), Java, ★1, **last push 2026-04-16 (~7½ months)**. It
   is the only issuing-authority artefact found, and it is the second time this KB has seen a **UK** agency
   publish its implementation (the 8th pass found DVSA's inspection system MIT). **Honest limit: both are the
   same government, so this is one publication policy, not two independent data points.**
2. **Build issuance on `multipaz`** (`multipaz-doctypes` for mDL/EU PID types, sample data and sample
   requests), which is maintained, and keep `mdoc-builder` as a conformance reference.
3. **Plan for two schema levels at once.** Implement from the **free ISOWG10 working draft** (ISO 18013-5
   Second Edition), but **budget the priced TS 18013-6:2025 test methods** to prove conformance — free to
   build, paid to certify (N124).
4. **Expect the normative upstream to be unanswerable.** ISOWG10 has **issues disabled by ISO policy**;
   questions go through ISO processes, not GitHub. **Put schema-interpretation risk on the schedule, not on a
   maintainer's response time.**
5. **Emit SD-JWT VC alongside mdoc.** `multipaz` supports both, and the EU/OpenID profiles
   (`openid/OpenID4VC-HAIP`, 59★, **unlicensed** — reference only) assume SD-JWT in places. Dual-format
   issuance costs little at build time and a great deal retrofitted.

**Deliverable:** an issuance pipeline on maintained permissive code, with the authority's own MIT artefact as
the conformance oracle, and schema-interpretation risk named as a schedule item rather than a technical one.

## 🛣️ New on 2026-12-03 (twelfth pass, pase 22) — **P508–P511**, the road-use-charging / toll-declaration plane

Every repo named below was resolved with `git ls-remote` at publish time and its licence read as bytes. **Three of
the four patterns begin with a licence remediation step, because in this plane the best artefact is usually the
unusable one.**

## P508 🆕 — The gantry-SLA conformance monitor (LATAM / Brazil, and the regulator wrote the acceptance test for you)

**Why this one first:** Resolução ANTT nº 6.079/2026 sets **numeric, final, monitorable** thresholds, and one of
them is a metric the open substrate already emits. No other region in this plane gives you an acceptance test.

**Wire it:**

1. **Plate reading — pick by licence, not by stars.** `liuruoze/EasyPR` (6,433★, **Apache-2.0**, 11,325 B full
   grant, pushed 2026-11-12) or `szad670401/HyperLPR` (6,297★, **Apache-2.0**). **Do *not* start from
   `openalpr/openalpr`** (11,495★) — it is **AGPL-3.0** (34,520 B, `57c8ff33c9c0`) and a hosted toll back office
   built on it must be released.
2. **Retrain for Brazilian plates.** Both readers are **Chinese-plate-trained**; `detectRecog/CCPD` (**MIT**,
   2,677★) is a Chinese-plate dataset and is the wrong training set here. **Budget the retraining explicitly — it
   is the billable work, and the 95% floor is the acceptance criterion.**
3. **Axle and class detection** — `oipithesecond/vehicle-classifier-and-toll-generator` (**MIT**, 1,061 B
   `38ebef613e77`, commit 2026-08-20). Ships **RT-DETR-Large and YOLOv10s `best.pt`** for axle detection. Axle
   count is the fee discriminator; this is the only permissive model aimed at it.
4. **Emit the four regulated metrics**, each as a time series with the ANNT threshold as an alarm line:
   | Metric | Threshold | Source |
   |---|---|---|
   | Monthly availability | **≥ 98%** | Gantry heartbeat |
   | Automatic plate-read rate | **≥ 95%** | Step 1–2 confidence, over total passages |
   | Transaction reliability | **≥ 99%** | Charge pipeline |
   | Payment window | **30 days** per passage | Billing clock |
   | Improper-charge refund | **Double, within 7 days** | Dispute trigger |
5. **The dispute path is the differentiator.** A confirmed improper charge costs the concessionaire **2× within 7
   days**, so a false-positive read has a *priced* consequence. Wire the reader's confidence score directly to a
   human-review queue and size the queue against that price — **the 2× rule is what makes precision, not recall,
   the commercial objective.**
6. **Fraud channel check:** ANTT states neither it nor concessionaires send charges by **WhatsApp, email, SMS or
   internet advertising**. Any such charge is definitionally fraudulent — a clean binary classifier, not a notice.

**Deliverable:** a conformance dashboard whose pass/fail lines are quoted from a published resolution. **Price it
against a regulatory obligation, not against a vendor licence.**

## P509 🆕 — The CO2-class tariff engine: joining the charging plane to the conformity plane (EMEA)

**The insight this pattern exists to sell:** a Eurovignette rate is **CO2 class × axles × weight**, and **the CO2
class is not observable at the road side — it is an attribute of the type-approval record.** This KB mapped that
record independently in pass 11. **First registration establishes the CO2 class; road charging prices it.** No
tolling vendor reaches back across that join.

**Wire it:**

1. **Position pipeline:** `traccar/traccar` — **8,263★, Apache-2.0** (`LICENSE.txt`, 11,358 B, `cfc7749b96f6`),
   pushed **2026-12-03**, Java, any major SQL DB, 200+ device protocols. Gives you positions, geofences and
   zone-entry events; **gives you no tariff, no CO2 class and no declaration format.** Everything below is the gap.
2. **Charged-network model:** which links are tolled, at what rate, in which member state. Build it; there is no
   open EU equivalent of `geohacker/toll-plazas-india`.
3. **Tariff table** keyed on **(CO2 class 1–5) × (axle count) × (weight category) × (member state)**. Class 1 is
   most polluting, Class 5 zero-emission. Germany reported at up to **€0.348/km** for 5-axle Euro VI Class 1
   (indicative, single secondary source). The Dutch rate keys on **CO2 class *and* Euro class** — so the table is
   per-state, not pan-EU.
4. **CO2-class resolver — the join.** Source the class from the type-approval / CoC record, using this KB's
   pass-11 layer (`agents/top.md`, the conformity-certificate plane). **This is the step that is defensible IP:**
   it requires the type-approval artefact *and* the tariff spec, and no open project holds both.
5. **Declaration formatter — and read the licence warning.** The output artefact is an **ISO/TS 17575-1** toll
   declaration. The only open model of it is CEN's **unlicensed** TTCN-3 (`PT0140PT0141/Charging`, 7 files, commit
   2017-11-23, `@author PT28/PT0141`, 301 references to `17575-1`). **Use it to understand the structure; do not
   vendor it.** Buy the standard — which is **Gate 5, the paid standard**, and the cheapest of the five gates to
   pass.
6. **DSRC leg, if road-side equipment is in scope:** read `rmwesley/rse_dsrc_app` as **documentation of EN 15509**
   (×18 references, plus ISO 14906, UPER serialization, key derivation, 102 files, commit 2026-09-15). **Do not
   depend on it:** no licence, and `axxes_asn_compiles`, `custom_its_decoders` and `obu_dsrc_security` **all 404
   on PyPI**.

**Deliverable:** a per-member-state tariff-and-declaration engine whose CO2 input is traced to the type-approval
record. **The moat is the join, and it is two of this KB's planes held at once.**

## P510 🆕 — The FASTag Annual Pass entitlement adjudicator (APAC / India, four testable conditions)

**Why it is buildable today:** the entitlement is **₹3,075 for FY 2026-27 (from 2026-04-01), valid 1 year or 200
crossings**, on **~1,150 NHAI NH/NE plazas only**, **non-commercial vehicles only**, misuse **cancels** the pass.
That is four conditions over a transaction stream and nothing more.

**Wire it:**

1. **Plaza-set membership test — remediate the licence first.** `geohacker/toll-plazas-india` (**51★, 496 files**,
   monthly NHAI snapshots from `data/01-01-2021/`, CI-maintained, commit **2026-12-01**) and
   `ForceGT/india-toll-plazas` (**27★**, 120 files) hold the plaza set. **Neither has a licence file.** Either ask
   the maintainers for a grant, or rebuild from the NHAI source. **Do not ship either as-is.** This is the cheapest
   unblocking move in the whole plane: both are bot-maintained and current, and only the legal step is missing.
2. **Four predicates**, evaluated per passage:
   | Predicate | Test |
   |---|---|
   | Trip counter | crossings ≤ **200** |
   | Date window | within **1 year** of activation |
   | Plaza scope | plaza ∈ **NHAI NH/NE set** (state highways and private toll roads excluded) |
   | Vehicle class | **non-commercial**; a commercial-vehicle passage **voids the pass** |
3. **Breach semantics matter commercially:** exceeding 200 trips or the year **reverts to pay-per-trip and requires
   manual reapplication**, while a commercial-vehicle passage **cancels outright**. Two different outcomes — model
   them separately, and surface "trips remaining" to the holder, because the reversion is silent.
4. **Plate/axle layer, if enforcement is in scope:** `EasyPR` or `HyperLPR` (**Apache-2.0**) plus
   `oipithesecond/vehicle-classifier-and-toll-generator` (**MIT**) for the commercial/non-commercial axle test.
   **In India the Chinese-plate training is still a mismatch — retrain.**
5. **Do not quote the launch date from the blogs.** The government release says **2025-08-15**; `fastag.org` says
   "August 15, 2026" and is **wrong**. The pass is **not mandatory**.

**Deliverable:** an entitlement ledger that tells a holder their remaining trips and tells the operator which
passages fell outside scope. **The regulator already defined every threshold; nobody has implemented them openly.**

## P511 🆕 — The interoperability settlement mapper (North America, where the gap is plumbing and there is no gate)

**Why this is the NA pattern:** **MAP-21 (2012) required nationwide interoperability by 2016** (FHWA rule at
**23 CFR Part 950**) and **it is still unmet in late 2026**. Interoperability is reached by **bilateral
inter-agency agreements** — e.g. the **Texas Mobility Authority board item of 2026-04-29** approving a CUSIOP ↔
**E-ZPass Interagency Group** agreement for nationwide exchange and settlement. **There is no published national
format, which is exactly why there are zero repositories.**

**Wire it:**

1. **Accept that there is nothing to fork.** The open supply for NA tolling interoperability is **empty** —
   measured, not assumed. `road user charging` returns NICEHASH's terms of service; `congestion pricing` returns
   ERCOT and Ethereum gas. Start from the agreements, not from GitHub.
2. **Build the canonical transaction model** — the union of what each agency's agreement requires exchanged and
   settled: passage, transponder/plate identity, class, timestamp, plaza, amount, and the violation/dispute record.
3. **Write one adapter per agency pair**, since each agreement is bilateral. **The adapter set is the asset** — it
   is what every new agreement needs and what no vendor has generalised.
4. **Reconciliation and exception handling** is the revenue surface: disputed passages, class mismatches between
   agencies, and plate-vs-transponder identity conflicts.
5. **Vision layer, only where plate-based settlement is in scope:** `EasyPR` / `HyperLPR` (**Apache-2.0**) over
   `openalpr` (**AGPL-3.0 — excluded for hosted use**), retrained on North American plates.

**Deliverable:** an inter-agency settlement and reconciliation service.

**The commercial read, and it is the whole reason to take NA seriously despite a 2.5% CAGR:** this is the **only
tier in this plane with no gate at all** — no accreditation, no approved-device list, no contingent-fee incumbent,
and **no paid standard**, because there is no standard. Pure absent plumbing behind a ten-year-overdue federal
mandate. **The US market is worth US$1,159.9m in 2026 growing at 2.5% — the growth is not the opportunity; the
unmet mandate is.**

## 🧩 New on 2026-12-02 (eleventh pass) — **P504–P507**, the conformity-certificate / first-registration plane

> ID method per p988: taken from the **real maximum** P-id in this file (**503**), which has known
> duplicate definitions (P13×3, P40×3, P9/P19/P20/P41/P42/P43×2) that were **not** renumbered blindly.
> New IDs: **P504–P507**. Every repo named below was URL-probed with `git ls-remote` **at publication
> time** (0 dead of 22) and the licence-critical ones were **byte-read** from `raw.githubusercontent.com`.

### P504 — eCoC reconciliation gate at first registration (EMEA, the flagship of this plane)

**The duty.** From **5 July 2026**, EU manufacturers make the certificate of conformity available as
**structured electronic data** (IVI XML), electronically sealed; Member States expose it **by VIN** and
exchange it; the manufacturer retains a copy for **10 years**. The transitional tolerance for paper and
print-outs ended **29 Nov 2026**.

**The gap.** Nothing in open source reconciles a certificate against a vehicle and a register. The five
constituent steps each have a brick; the assembly does not exist.

**The wiring, step by step, with the licence of each leg stated:**

1. **Ingest + schema conformance** — [`sissaschool/xmlschema`](https://github.com/sissaschool/xmlschema)
   **MIT** (475★) validates the IVI 2.0 document against the published XSD and returns **which field
   failed**, not a boolean. Wrap it with
   [`MichaelHallik/robotframework-xmlvalidator`](https://github.com/MichaelHallik/robotframework-xmlvalidator)
   **Apache-2.0** so conformance is a **test suite** and each failure is a named assertion.
2. **Seal verification** — [`esig/dss`](https://github.com/esig/dss) **LGPL-2.1**, the Commission's own
   reference implementation. ⚠️ **Use it unmodified, as a library** — that is the LGPL safe harbour the
   [`juraj-jumic/eidas-validator`](https://github.com/juraj-jumic/eidas-validator) **MIT** README names
   explicitly. **Patch DSS and you must publish your changes.** Take `eidas-validator` as the plain-language
   reporting layer and [`gmb-lib/go-validation-answer`](https://github.com/gmb-lib/go-validation-answer)
   **MIT** to normalise reports from authorities that answer in different dialects.
3. **Trust decision** — [`Avenged/TSLSpain.QualifiedTrustList`](https://github.com/Avenged/TSLSpain.QualifiedTrustList)
   **MIT** parses the Trusted Service List, answering *"is this seal from an authority I am obliged to
   accept?"* — which is a **legal** question the signature maths does not answer.
4. **Vehicle identity match** — [`cardog-ai/corgi`](https://github.com/cardog-ai/corgi) **ISC** (332★) or
   [`sunrise-php/vin`](https://github.com/sunrise-php/vin) **MIT** for ISO-3779 decode. Pick the PHP one
   if step 5 is in PHP and keep the stack to one runtime.
5. **Human-readable rendering** — [`dealerweb/ecoc`](https://github.com/dealerweb/ecoc) **MIT**, the only
   eCoC reader in existence. ⚠️ **Render HTML or the FPDI booklet, not the dompdf PDF**, or the deliverable
   inherits **LGPL-3.0-or-later** (`repos/foundations.md`, Layer W).

**The field that must not have a default.** The output is a **reconciliation record**, not a certificate:
`{VIN, IVI version, schema-validation verdict + failing fields, seal status, trust-list decision, trusted
-list snapshot date, authority queried, timestamp, operator}`. **`accepted_by_authority` is a field a
human fills.** `dealerweb/ecoc` states the frontier for you — *"not meant to be presented to registration
authorities"* — and that sentence belongs in the statement of work verbatim.

**Scope error this pattern exists to prevent:** selling "automated eCoC compliance." You are automating
**validation and comprehension**; the **acceptance** is the authority's act. Sell the gate, not the stamp.

### P505 — The disintermediation play: replace the CoC resale industry (EMEA, commercial)

**The observation, from `verticals/solutions.md` Tier 2.** An entire services layer (`eurococ.eu`,
`coceurope.eu`, `321coc.eu`, `homologa.eu`, `e-coc.eu`) exists to obtain and resell paper CoCs to
importers and private buyers. The 2018/858 regime makes the certificate **retrievable by VIN from the
authority, free of charge** — Germany's KBA portal already does exactly that.

**The wiring.** P504's legs 1–5 behind a **bulk** workflow: a VIN list in, per-vehicle
{retrieved · validated · sealed-verified · rendered} out, with per-VIN exceptions queued for a human. The
margin is not in the retrieval — it is in **exception handling at volume**, because a fleet importer with
400 vehicles gets 400 XML files and perhaps 15 problems, and the 15 are the product.

**Honest costing.** The retrieval endpoints are **per-Member-State and undocumented publicly** — the KBA
portal was **HTTP 000** from this session and was never read. **Phase 1 of any such engagement is an
endpoint-availability survey across target Member States, not a build.** Anyone who prices the build
first will discover that 27 authorities expose 27 different front doors, several with no machine
interface at all.

### P506 — The 48-hour transmission monitor and the quota that bites on **1 Jan 2027** (APAC / China)

**The duty, which is a *deadline*, not a document.** Per the MIIT/MPS joint notice applied from
**2026-06-15**: a manufacturer must transmit the conformity certificate's electronic information **within
48 hours** of issuing it with the vehicle, and the data must match the certificate, the physical vehicle's
parameters **and** the MIIT product Announcement. At registration the police verify online — **match and
the vehicle is plated; mismatch and it is refused.** Sanctions escalate from ordered rectification to
**suspension of the enterprise's transmission privilege** — which stops its vehicles being registrable at
all — up to revocation of production licence.

**The part that makes this urgent and that nobody has built for:** per the MIIT Equipment Industry
Development Center notice of **2026-09-29**, a late upload (>48 h) requires an **online late-upload
application with written explanation**, completed within 3 days of approval — and **from 1 January 2027,
amendments to certificate information fall under an annual quota, provisionally 0.5% of the prior year's
upload volume.**

**Why that single number changes the system design.** A 0.5% amendment quota converts data quality from an
operational nuisance into a **rationed, exhaustible resource**. A plant shipping 400.000 vehicles a year
gets roughly **2.000 corrections for the whole year**. The agent's job is therefore **not** to file
corrections efficiently — it is to **prevent the need for one**: validate the certificate payload against
the Announcement parameters **before** transmission, inside the 48-hour window, and rank by amendment-risk
so scarce quota is spent on the unavoidable cases.

**The wiring.** Reuse P504 legs 1 and 4 (schema/field validation + VIN decode) against the Announcement
parameter set as the reference; add a **quota ledger** as a first-class object — consumed, remaining, run
rate, projected exhaustion date — because the client's real question in Q3 2027 will be *"can we afford to
fix this one?"*

⚠️ **No open-source artefact exists for any part of this.** `合格证` and `出厂合格证` return only false
positives (`intel/trends.md` N108). This is **build, not compose** — and the honest proposal says so.
⚠️ **All of the above is secondary-sourced**: `miit-eidc.org.cn` was **HTTP 000** from this session. The
0.5% figure and the 1 Jan 2027 date must be re-verified against the MIIT text before they go in a
contract.

### P507 — Transplant the Ecuadorian invoice architecture onto the conformity certificate (LATAM)

**The find.** [`OsirisRoman/sri-ecuador-go`](https://github.com/OsirisRoman/sri-ecuador-go) **Apache-2.0**
(12★, pushed 2026-11-16) is a Go SDK for Ecuador's SRI electronic invoicing: **typed XML, XSD validation,
XAdES-BES digital signature.** That is the eCoC architecture exactly — typed structured document,
schema-validated, electronically sealed — implemented in LATAM, permissively, for a **tax invoice**.

**Why this matters more than it looks.** LATAM has no eCoC duty. It has **Brazil's CAT** (Portaria
SENATRAN 990/2022, filed through SISCAT, up to **60 days** to issue) and **Mexico's REPUVE** constancia
with its 8-character NCI — both **paper-and-portal** instruments. But LATAM *does* have, in e-invoicing,
**a decade of production experience with exactly this document pattern** and permissive code to show it.
This KB already recorded the adjacent case at **N103**: *Chile has already shipped an electronic
certificate that substitutes for a physical inspection.*

**The wiring.** Take `sri-ecuador-go`'s document pipeline as the **reference implementation of the
pattern**, not as a dependency: typed struct → XSD validation → XAdES signature → authority submission →
authorisation record. Point it at the CAT/RENAVAM payload instead of the invoice payload. Legs 2 and 3 of
P504 (DSS + trusted lists) substitute for the Ecuadorian certificate authority.

**The honest sequencing, and it inverts the obvious order.** **Phase 1 is the legal mapping, not the
code**: does the CAT have a structured electronic representation at all, and does SENATRAN accept a sealed
submission? **Phase 2 is the pipeline.** Build phase 2 first and you will have an elegant signer with
nothing that will accept its output. **Do not sell "Brazil's eCoC" — there is no such instrument.** Sell
the pattern, and say plainly that the regulatory precondition is unestablished and was **not verifiable
from this session** (`gov.br` HTTP 000).

## Base shape

```
[Open vertical base or in-vehicle data layer]
            ↓  (domain exposed as typed tools / MCP, named in VSS where vehicle-shaped)
[Agent orchestration + RAG over service/regulatory corpus]
            ↓  (confidence scoring)
[HUMAN GATE — mandatory for anything that actuates a vehicle or commits money]
            ↓
[Conversational UI / API + immutable evidence trail]
```

The human gate and the evidence trail are not optional extras: the gate is what makes the EU AI Act's
"human oversight" requirement demonstrable, and the trail is what makes post-market monitoring auditable.
Build both in from day one — retrofitting them is the expensive path.

---

## P1 — Scenario regression factory (closed-loop AV validation)

**Region fit:** North America primarily (test-mile volume + per-state reporting), EMEA secondarily.
**Problem:** fleets generate millions of log miles; failures are rediscovered manually and never become
regression tests.

**Wiring:**
1. **Mine failures** — [OpenDriveLab/WorldEngine](https://github.com/OpenDriveLab/WorldEngine)
   (Apache-2.0, 528★): open-loop rollouts of the current policy over real logs surface failure-prone
   scenarios automatically. This step replaces a manual triage team.
2. **Reconstruct** — WorldEngine's 3D Gaussian Splatting stage rebuilds each failure scene as a
   simulatable asset.
3. **Formalise as scenarios** — export to ASAM OpenSCENARIO; execute with
   [esmini/esmini](https://github.com/esmini/esmini) (MPL-2.0) for lightweight CI runs and
   [carla-simulator/scenario_runner](https://github.com/carla-simulator/scenario_runner) (MIT) on
   [carla-simulator/carla](https://github.com/carla-simulator/carla) (MIT, 14.5k★) for full sensor
   simulation.
4. **Evaluate policies closed-loop** — [NVlabs/alpasim](https://github.com/NVlabs/alpasim) (Apache-2.0,
   1.3k★) with [NVlabs/alpagym](https://github.com/NVlabs/alpagym) (Apache-2.0, 163★) for RL refinement.
5. **Gate the merge** — every mined scenario becomes a permanent regression case; policy changes must not
   regress the suite.

🆕 **Sharpened sales angle:** **NHTSA is now explicitly assessing AI training and validation strategies
within ADS**, and a **national AV performance standard is in development** (3-year, $5M SAE ITC
partnership). This pipeline stops being an engineering nicety and becomes the artefact a regulator asks
for. Lead with that, not with the tooling.

**Estimate:** 8–10 weeks to a working pipeline on a client's own logs; the long pole is log ingestion and
sensor-config matching, not the models.
**Licence note:** fully permissive end to end. Safe for a proprietary client deliverable.

---

## P2 — Warranty & aftersales claim agent

**Region fit:** North America (43% dealer AI adoption), EMEA.
**Problem:** warranty claims are validated by hand against repair orders and OEM rules; error rates and
cycle times are both high, and fraud detection is retrospective.

**Wiring:**
1. **No open base exists** — confirmed again this pass. There is **no open-source DMS**, and the
   open-source *repair-shop* managers are tiny, GPL or archived (see `verticals/solutions.md`). Integrate
   against the client's **CDK / Reynolds & Reynolds / Tekion / DealerSocket** at VIN level. Budget the API
   access negotiation explicitly as its own line item.
2. **Orchestrate** with a general-purpose framework — **LangGraph** (MIT) is the right shape: a state
   machine, not a free-running loop, because each claim step must be replayable for audit.
3. **RAG corpus**: service manuals, OEM warranty policy, TSBs, labour-time guides. Keep the retrieval index
   **versioned** — a claim decision must be reproducible against the policy text *as it stood that day*.
4. **Tools, not prose**: `check_eligibility(vin, component, date)`, `fetch_repair_order(ro_id)`,
   `validate_against_oem_rules(claim)`, `flag_anomaly(claim)`. Deterministic where the rule is
   deterministic; the model routes and explains, it does not adjudicate.
5. **Human gate** — the "Technician-in-the-Loop" pattern: low-confidence or high-value claims route to a
   warranty administrator with the model's cited evidence. **Never auto-submit.**
6. **Fraud layer**: anomaly detection over claim patterns per dealer/technician/component as a separate
   batch model, not inside the per-claim agent.

**Reference architecture to read (do not reuse):**
[Hemanth-N-code/Connected-Car-AI-Support-Agent](https://github.com/Hemanth-N-code/Connected-Car-AI-Support-Agent)
implements almost exactly this shape — LangGraph routing over CRM + telematics + subscription data, ChromaDB
RAG over service manuals, confidence scoring, technician sign-off before OTA actions. **It carries no
licence** (README badge: "Academic Evaluation") and its data sources are mock JSON. Read the design; write
your own code.

**Estimate:** 6–8 weeks per DMS integration; the second dealer group is ~2 weeks once one connector exists.

---

## P3 — Sovereign SDV stack + AI Act evidence pipeline *(revised)*

**Region fit:** EMEA. Highest-margin pattern in this KB.
**Problem:** an OEM must satisfy EU AI Act governance duties (technical file, post-market monitoring,
serious-incident pipeline, human oversight, data quality) *and* UNECE R156 software-update traceability,
across suppliers, without shipping vehicle data to a third-party cloud.

**Wiring:**
1. **Signal vocabulary** — [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification)
   (MPL-2.0, 451★), with [COVESA/vss-tools](https://github.com/COVESA/vss-tools) for generation. Every
   signal carries its VSS name; that is what makes supplier data comparable and the technical file coherent.
2. **In-vehicle data layer** — [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker)
   (Apache-2.0, 82★, Rust, gRPC, 0.6.1, Quarkslab-audited); prototype against it with
   [eclipse-kuksa/kuksa-python-sdk](https://github.com/eclipse-kuksa/kuksa-python-sdk).
3. 🆕 **Platform core** — [eclipse-score/score](https://github.com/eclipse-score/score) (Apache-2.0, 111★,
   `v0.7.3` 07 Oct 2026). Use it where the client needs an **ASIL-B-targeted** core rather than a bare data
   broker. Pair with [eclipse-score/inc_feo](https://github.com/eclipse-score/inc_feo) for deterministic
   fixed execution order, and lift `eclipse-score/process_description` into the client's own safety
   argument instead of writing one from scratch.
4. **On-vehicle orchestration** — [eclipse-ankaios/ankaios](https://github.com/eclipse-ankaios/ankaios)
   (Apache-2.0, 125★) for workloads on automotive HPCs where Kubernetes does not fit.
5. 🆕 **Start from the published topology, not a diagram** —
   [eclipse-sdv-blueprints/fleet-management](https://github.com/eclipse-sdv-blueprints/fleet-management)
   (Apache-2.0, 27★) already wires Kuksa CSV Provider → Databroker → FMS Forwarder → **Eclipse uProtocol**
   → FMS Consumer → InfluxDB → Grafana, with an **rFMS API** server. Stand it up in week 1 as the
   reference, then replace the CSV provider with the client's real signal source. This removes ~2 weeks of
   architecture debate from the front of the project.
6. **Evidence pipeline** (the billable part): every model version, dataset version, VSS signal schema,
   update campaign and incident writes to an append-only store that renders the AI Act technical file and
   the R156 update log **as a generated artefact, not a hand-written document**. Map controls to
   ISO/PAS 8800 alongside ISO 26262 and ISO 21448/SOTIF — it complements them, it does not replace them,
   and the AI Act does not displace ISO/SAE 21434, UN R155 or UN R156 either.
7. Self-hosted throughout, which answers data-residency objections directly.

🆕 **Procurement answer to have ready:** if asked "who supports this?", the Eclipse SDV ↔ VDA memorandum
covers **32 companies**, **Hyundai Mobis** joined in May 2026, and founding member **Qorix** sells a
commercial distribution built on S-CORE. "Unsupported open source" is not a valid objection here.

**Estimate:** 10–14 weeks for the data layer + evidence pipeline on one vehicle programme; add 3–4 weeks if
the S-CORE core is in scope rather than Kuksa alone.
**⚠️ Scope caveat:** confirm the applicable AI Act date before contracting. General application is
2 Aug 2026, safety-component AI appears to start Aug 2027, and one source cites 2 Dec 2027 for standalone
Annex III systems — unverified against the Official Journal. 🆕 Also confirm whether the programme must
answer **UN GTR No. 26 / UN Regulation No. 185** (ADS, adopted 24 Jun 2026) — verify the numbering against
UNECE directly. See `intel/market.md` → EMEA.

---

## P4 — Multi-jurisdiction policy layer *(revised)*

**Region fit:** APAC.
**Problem:** one vehicle programme sells into China, Japan, South Korea and India and faces four different
AI/AV regimes — and 🆕 **two of them became binding in 2026**: **Korea's AI Basic Act took effect
22 Jan 2026**, and **China issued mandatory standards for combined driving assistance and automated
driving** (reported Jul 2026, with a mandatory L3/L4 standard reported for 1 Jul 2027 — unverified).
Japan requires **remote monitoring for all Level 4**. India's **AIS 140** telematics mandate and
**BNCAP 2.0** ADAS expectations apply. Vietnam's Digital Technology Industry Law lands from 2026.

**Wiring:**
1. **Policy as configuration, not code.** One rule set per market, versioned, each rule naming the
   instrument it derives from. Resist encoding jurisdiction rules as `if` statements in feature code.
2. 🆕 **Model the global baseline separately from the national deltas.** With **UN GTR No. 26** adopted by
   Canada, China, the EU, Japan, the UK and the US, the honest structure is one baseline rule set plus a
   per-market delta — not four independent rule sets. This is a real reduction in maintenance surface, and
   it is new as of June 2026.
3. **Evaluate at runtime** in a LangGraph (MIT) policy node between the driving/feature policy and
   actuation: given market + vehicle state + feature request, return allow / degrade / deny **plus the
   citation**.
4. **Feature degradation, not feature flags** — the same binary ships everywhere and degrades per market
   (e.g. L3 hand-off permitted in Japan, denied elsewhere). 🆕 Note that OEM autonomy ladders are diverging
   even as regulation centralises — **XPeng has said it will "skip L3"** — so do not assume the rule schema
   can key on SAE level alone.
5. **Telematics compliance** — for India's AIS 140, build on
   [traccar/traccar](https://github.com/traccar/traccar) (Apache-2.0, 7.9k★, 200+ device protocols) rather
   than licensing a proprietary stack.
6. **Evidence trail** shared with P3 — the same append-only store serves both regimes.

🆕 **Second buyer in this region:** Korea's AI Basic Act imposes **governance duties on high-impact AI in
sensitive sectors**, and its decree and ministry guidelines are **interpretive rather than binding** — so
the conformity *interpretation* is billable work, exactly as it is in EMEA.

**Estimate:** 12–14 weeks for four markets; each additional market ~2 weeks once the rule schema exists.

---

## P5 — LGPD-compliant fleet telematics (and pilot industrialisation)

**Region fit:** LATAM — Brazil and Mexico specifically.
**Problem:** LATAM automotive AI is at pilot stage with limited, uneven adoption. 🆕 **This pass verified
that neither Brazil nor Mexico has an AI law in force** (Brazil's PL 2338/2023 is stalled in the Câmara,
last movement 2 Sep 2026; Mexico has 85 initiatives since Apr 2023 with 67 pending). **So the compliance
hook is data protection, not AI regulation:** **LGPD** applies as soon as video, audio, driver identity,
vehicle or location data can identify a person, and **Anatel** certification is required before selling
AI-enabled vehicle devices such as dashcams.

**Wiring:**
1. **Base** — [traccar/traccar](https://github.com/traccar/traccar) (Apache-2.0), **self-hosted
   in-country**. Its multi-tenant user/permission model already supports several client accounts on one
   server.
2. **LGPD layer as a first-class feature, not a policy PDF**: per-subject data inventory, retention
   windows, deletion and access-request endpoints, driver-identity pseudonymisation at ingest. Keep raw
   video out of the primary store; reference it.
3. **Edge inference** for dashcam/driver-monitoring so video need not leave the vehicle — which also eases
   the Anatel-certified-device constraint.
4. **Agent layer**: route optimisation, predictive maintenance from OBD/CAN signals via
   [commaai/opendbc](https://github.com/commaai/opendbc) (MIT, 3.5k★) +
   [cantools/cantools](https://github.com/cantools/cantools) (MIT), driver-coaching summaries.
5. **For Mexico's manufacturing base**, the P3 evidence-pipeline machinery applies to production-line AI —
   the region's strongest near-term fit, not retail AV.

**Estimate:** 6–8 weeks to a self-hosted LGPD-defensible deployment.
**⚠️ Pitch correction:** do **not** sell "AI Act-style compliance" here. There is no AI law to comply with
in Brazil or Mexico yet, and a client can check that in an afternoon. Sell LGPD/Anatel, and sell P8.

---

## P6 — Teacher→student distillation from an open VLA *(revised; see **P9** before choosing the teacher)*

> 🆕 **2026-10-31 — read P9 first.** This pattern assumes a chosen teacher model. As of this pass there are
> **three Apache-2.0 suppliers** and the NVIDIA line is **third** on the only published open comparison.
> Choose the teacher with the P9 bench on the client's own logs rather than inheriting it.


**Region fit:** Global.
**Problem:** NVIDIA publishes Alpamayo Apache-2.0 but positions it as a **teacher model, not in-car
software**, and Alpamayo 1 Nano alone needs a GPU with ≥24 GB VRAM. The gap between "free weights" and
"runs on the target ECU" is the engagement.

**Wiring:**
1. **Start from the current practical head** — [NVlabs/alpamayo1.5](https://github.com/NVlabs/alpamayo1.5)
   (Apache-2.0 code, 370★). **Not** [NVlabs/alpamayo](https://github.com/NVlabs/alpamayo), which now
   carries an explicit limited-maintenance banner. 🆕 Reach for
   [NVlabs/alpamayo2](https://github.com/NVlabs/alpamayo2) (Apache-2.0, 287★, **34B** = 32B VLM + 2B
   diffusion expert) only as the teacher — it is too large to be the student.
2. 🆕 **Consider a small open alternative for the student or for feasibility work** —
   [DriveVLA/OpenDriveVLA](https://github.com/DriveVLA/OpenDriveVLA) (Apache-2.0, 824★, AAAI 2026) ships a
   **0.5B checkpoint on Hugging Face**. Two orders of magnitude smaller than Alpamayo 2, which makes
   on-target experiments and client demos possible without a GPU budget.
3. **Use the published recipes** — [NVlabs/alpamayo-recipes](https://github.com/NVlabs/alpamayo-recipes)
   (Apache-2.0, 217★). Verified recipe set: **Alpamayo 1 SFT** and **1.5 SFT** (HF Trainer + DeepSpeed),
   **1.x RL post-training** (Cosmos-RL + GRPO), and **1.5 quantization** via the Model Optimizer Toolkit
   covering **FP8 and NVFP4+FP8 mixed precision**. The quantization recipe is the one that matters for
   target hardware.
4. **Fine-tune on client fleet data**; keep the reasoning traces — they are the Chain-of-Causation output
   and double as the explainability artefact the AI Act's transparency duty wants.
5. **Validate closed-loop** on AlpaSim + AlpaGym, and feed failures into **P1** so distillation regressions
   are caught automatically.
6. **Distil to a deployable student** sized for the target SoC; keep the teacher off-board for continued
   post-training.

🔴 🆕 **Licence correction — this one can sink a deliverable.** The Alpamayo 1.5 repository is Apache-2.0,
**but its README states the model weights are under `OpenMDW-1.1`.** Code licence ≠ weight licence. Read
OpenMDW-1.1 before distributing fine-tuned derivatives, and never infer a checkpoint's terms from the
repository badge. The previous version of this pattern recorded Apache-2.0 for both.

**⚠️ Data licence trap (unchanged):** do **not** train on
[OpenDriveLab/DriveLM](https://github.com/OpenDriveLab/DriveLM) language data for a commercial deliverable
— code is Apache-2.0, language data is **CC BY-NC-SA 4.0 (non-commercial)**. The same split applies to most
AV datasets: check the code licence and the dataset licence separately, every time.

**Estimate:** 10–12 weeks to a validated quantized student on representative hardware.

---

## P7 🆕 — ASIL-B safety-core engagement on Eclipse S-CORE

**Region fit:** EMEA primarily (VDA-backed, German OEM bloc), APAC secondarily (Hyundai Mobis joined the
SDV Working Group in May 2026).
**Problem:** an OEM or Tier-1 has an SDV roadmap and a functional-safety obligation, and is choosing between
building a proprietary middleware core, buying one, or adopting the open one. The open one now exists, has
a release cadence, and has a commercial distribution behind it — but almost no consultancy knows it.

**Wiring:**
1. **Pin a release and read the process first.** [eclipse-score/score](https://github.com/eclipse-score/score)
   (Apache-2.0, 111★) ships roughly monthly — `v0.5.5` (26 Apr) through `v0.7.3` (07 Oct 2026). Pin a tag;
   do not track `main` in a programme with a safety argument.
2. **Lift the published process.** `eclipse-score/process_description` publishes the project's development
   process as a repository. Map the client's existing ISO 26262 process onto it and **record the deltas** —
   that gap analysis is the first deliverable and it is the one that de-risks everything after it.
3. **Language and toolchain decision.** `0.6.0` brought full **C++ and Rust** support including the
   **Ferrocene** safety-critical Rust toolchain. For a greenfield component, Rust-plus-Ferrocene is now a
   defensible choice in a safety context — that was not true 18 months ago. Make the call explicitly and
   write down why.
4. **Determinism** — [eclipse-score/inc_feo](https://github.com/eclipse-score/inc_feo) (Apache-2.0, 7★)
   provides the fixed execution order framework. It is an *incubation* repository at 7 stars: treat it as
   a design input and a contribution target, **not** as a dependency you would ship against unexamined.
5. **Contribute the client's component back through `eclipse-score/module_template`.** This is a
   positioning play as much as an engineering one: a client whose module is upstream is a client whose
   platform risk is shared with 32 VDA companies.
6. **Integration testing** — `eclipse-score/itf` is the project's own test framework; wire the client's
   evidence pipeline (P3 step 6) to its output so test evidence lands in the technical file automatically.

**⚠️ Three caveats to state in writing, before anyone signs:**
- **ASIL-B is a design target, not a certification.** Say this explicitly. A client who hears
  "ASIL-B certified" from us and discovers otherwise has a legitimate grievance.
- **The 1.0 date is contested:** the Eclipse project page lists v1.0.0 at **2026-12-14**, the newsroom says
  a full release is planned for 2026 targeting programmes reaching market by 2030, and an ETAS presentation
  says a complete solution is on track for **2028**. Plan against the pinned release you tested, not a
  roadmap date.
- **Secondary-source dates conflict with the repository.** Trade press puts 0.6.0 in Feb 2026 and 0.7.0 in
  May 2026; the GitHub releases page says 26 Jun and 24 Aug. **Use the releases page.**

**Estimate:** 4–6 weeks for the process gap analysis and a pinned-release build on client hardware; 12–16
weeks to a first upstreamed module with test evidence flowing into the P3 pipeline.
**Licence note:** Apache-2.0 throughout, with the Eclipse caveat that some sources/binaries may carry
different terms — verify per module before shipping.

---

## P8 🆕 — USMCA rules-of-origin traceability (LATAM / North America)

**Region fit:** LATAM (Mexico) and North America — this is the one LATAM offering with a dated deadline
behind it rather than a projection.
**Problem:** Mexico **removed the 10% auto-parts import tariff for five years effective 14 October 2026**
(limited to terminal automakers under authorised fiscal-warehouse status), and the **2026 USMCA review** is
expected to **raise regional value-content thresholds for autos**. Nearshoring that still depends on
Chinese sub-components may lose duty-free access. Proving regional content then becomes a
component-level evidence problem across suppliers — which is the same machine as an AI Act technical file,
pointed at trade compliance.

**Wiring:**
1. **Reuse the P3 evidence pipeline wholesale.** Append-only store, versioned schema, generated artefact.
   The only thing that changes is what the artefact renders: a rules-of-origin certification instead of a
   technical file.
2. **Component-level provenance per VIN.** Model part → supplier → origin → value, versioned, with the
   USMCA rule applied at query time rather than baked into the record. Thresholds are expected to move;
   a record that has a threshold baked in is a record you re-ingest after the review.
3. **ERP base, permissive** — [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework)
   (Apache-2.0, 1.1k★) carries supply-chain and manufacturing resource planning and is the most permissive
   full ERP base in this KB. Avoid Odoo here (**LGPL-3.0**) if the deliverable is a hosted proprietary
   product.
4. **Agent layer where it earns its place**: classify and reconcile supplier declarations against bills of
   materials, flag components whose origin evidence is missing or stale, draft the certification narrative
   with citations back to the underlying records.
5. **Human gate, non-negotiable.** A rules-of-origin certification is a legal attestation. The model
   assembles evidence and drafts; a customs-compliance specialist signs. Same architecture as P2's
   technician gate, higher stakes.
6. **Plant-floor extension.** The same store serves production-line AI evidence for Mexican manufacturing
   (P5 step 5) — one pipeline, two buyers inside the same client.

**⚠️ Evidence caveat:** the tariff decree (14 Oct 2026), the FDI figures (~$41B over the first three
quarters of 2025, +15% YoY; record $40.87B for 2025) and the expectation of higher RVC thresholds come from
trade and business press, **not from the USMCA review text**. The review's actual outcome is not knowable
from this pass's sources. Scope phase 1 as traceability infrastructure that is useful at any threshold —
**do not scope deliverables against a specific future RVC number.**

**Estimate:** 8–10 weeks for provenance modelling + evidence pipeline on one vehicle line; the second line
is ~2 weeks once the supplier-declaration connectors exist.

## P9 🆕 — Model-agnostic E2E policy bench (pick a driving model instead of inheriting one)

**Region fit:** Global; strongest in **North America** (validation buyers) and **APAC** (three of the four
candidate models are APAC-origin or APAC-benchmarked).
**Problem:** a client is about to standardise on one open driving model — almost always Alpamayo, because
it is the one with marketing behind it. As of 2026-10-31 that is a measurably questionable default:
**Qwen-Drive-1.0** and **AutoE2E** both sit ahead of **Alpamayo 1.5** on AutoE2E's published eight-model
comparison, and the comparison is **not like-for-like**. Nobody — including this KB — can tell the client
which model is best *for their data*. The deliverable is the apparatus that answers that, on their logs.

**Wiring:**
1. **Interface first, models second.** Define one adapter contract — `(surround frames, ego history,
   optional map raster, route) → (trajectory | acceleration + curvature)`. Every candidate implements it.
   This is the whole point of the pattern: the client ends up owning a bench, not a model choice.
2. **Load four candidates, all Apache-2.0 code:**
   - [autowarefoundation/auto_e2e](https://github.com/autowarefoundation/auto_e2e) — 79.9M params,
     camera-first, no HD map required, **~76 FPS on an RTX 5080**. The on-target realist.
   - [QwenLM/Qwen-Drive-1.0](https://github.com/QwenLM/Qwen-Drive-1.0) — 4B, BEV perception head +
     flow-matching planner. Tops the published table.
   - [NVlabs/alpamayo1.5](https://github.com/NVlabs/alpamayo1.5) — 10B, the recipe-supported incumbent.
   - [DriveVLA/OpenDriveVLA](https://github.com/DriveVLA/OpenDriveVLA) — 0.5B, the floor case for
     cost-per-inference and teaching.
3. **Reproduce the published numbers before trusting your own.** AutoE2E ships the evaluation scripts:
   PRs **#220** and **#229** added Qwen Drive 1.0 and Alpamayo 1.5 evaluation, and issue **#210**
   coordinates the community benchmark. Reproduce the KITScenes-Multimodal ADE/FDE figures first — if the
   bench cannot reproduce a published row, the bench is wrong, not the paper.
4. **Then re-score on the client's logs, open-loop, and normalise the inputs.** This is where the published
   table's weakness becomes your value: AutoE2E receives an HD map and the route while others do not.
   **Hold inputs constant across candidates** and the ranking may invert. Say so in the report.
5. **Close the loop for the shortlist only.** Promote the top two into
   [NVlabs/alpasim](https://github.com/NVlabs/alpasim) + [NVlabs/alpagym](https://github.com/NVlabs/alpagym),
   or CARLA + [scenario_runner](https://github.com/carla-simulator/scenario_runner), and score on the
   client's own failure scenarios mined per **P1**. Open-loop ADE/FDE is a screening metric, not a
   driving-quality metric.
6. **Report cost-per-inference alongside accuracy.** 79.9M vs 4B vs 10B is a silicon-budget decision as much
   as an accuracy one, and it is the number the client's hardware team will actually act on.

**🔴 Licence gate before any deliverable ships.** All four repositories are Apache-2.0 **for code**.
**Weights are a separate grant and could not be verified this pass** — `huggingface.co` does not resolve
from the research session, Alpamayo 1.5's weights are **OpenMDW-1.1** while its code is Apache-2.0, and a
secondary source makes the same claim about AutoE2E. **Read every model card before distributing a
fine-tuned derivative.** Put this step in the statement of work as a named task, not an assumption.

**Estimate:** 3–4 weeks for the adapter contract plus two models reproducing published numbers; +2 weeks per
additional model; +3–4 weeks to re-score on client logs with normalised inputs. The bench is reusable across
engagements, which is what makes it worth building once properly.

## P10 🆕 — Aftersales diagnostic copilot on a published contract (MCP all the way down)

**Region fit:** **North America** first (43% dealer AI adoption, a further 47% planning to; NHTSA vPIC VIN
API is free and US-scoped), then **EMEA**; the reference implementation is EMEA-origin.
**Problem:** a dealer group or independent-workshop chain wants AI help with diagnosis and customer
communication. The instinct is to build a bespoke stack. As of this pass, **both ends are already
specified** — the vehicle end by the MCP diagnostics cluster, the business end by Auto Agent Protocol — so
the budget should go to the domain and the gate, not to re-inventing two interfaces.

**Wiring, bottom to top:**
1. **Vehicle access layer — pick by access depth, and mind the licence:**
   - Consumer / fast demo: [shoka-jp/obd2-mcp](https://github.com/shoka-jp/obd2-mcp) (**MIT**, 2★) — DTCs,
     live data, freeze frame, VIN over ELM327, and it **bundles a mock vehicle so it runs with no
     hardware**. This is how you demo in a workshop before anyone buys a dongle.
   - Professional depth: J2534 PassThru (UDS, KWP2000, DTC lookup, PID decoding).
     ⚠️ **[cyrusdavirusss/j2534-mcp-server](https://github.com/cyrusdavirusss/j2534-mcp-server) is the
     reference design and is NOT usable** — its README says "MIT" but the repository has **no LICENSE file**
     (404 on `LICENSE`, `LICENSE.md`, `LICENSE.txt` across `main` and `master`). **Read it, do not vendor
     it.** Either ask the maintainer to add the file, or implement the J2534 tool surface yourself against
     the SAE spec.
2. **Agent orchestration — copy the one that exists.**
   [castlebbs/Vehicle-Diagnostic-Assistant](https://github.com/castlebbs/Vehicle-Diagnostic-Assistant)
   (**MIT**, 8★) is the most complete open design: LangGraph with `InMemorySaver` checkpointing and UUID
   sessions, MCP over streamable HTTP / JSON-RPC 2.0, a **sandboxed** OBD-II formula evaluator, VIN decode
   against the **NHTSA vPIC** API, repair-tutorial retrieval. Its hardware path (W600-B800 MCU → UART
   38400 → ELM327 → CAN) is a working answer to "what dongle".
3. **Ground the reasoning in the client's own documents, not the open web.** RAG over *their* service
   manuals, TSBs and historical repair orders. This is the differentiator — the open projects all stop at
   generic knowledge, and two of them run on **simulated data catalogues**.
4. **Speak VSS upward.** Name every vehicle signal with
   [COVESA VSS](https://github.com/COVESA/vehicle_signal_specification) (MPL-2.0) so the model's vocabulary
   matches the industry's and the same tools serve a connected-vehicle programme later.
5. **Business end — implement Auto Agent Protocol, do not invent a schema.**
   [auto-agent-protocol/auto-agent-protocol](https://github.com/auto-agent-protocol/auto-agent-protocol)
   (**Apache-2.0** spec/schemas/code, docs **CC BY 4.0**, 110★, v3.1): publish the dealer's **Agent Card**,
   **Poppy document** and **`llms.txt`**, serve the MCP tool catalogue and A2A OpenAPI from versioned
   `/v3.0/` paths, and use its **consented-inquiry** flow for lead capture. 🔴 **Do not tell the client the
   industry has standardised on this** — the spec is verified, its deployment is not. The accurate pitch is
   "an open contract exists and we implement both sides".
6. **Service-order back office, licence-led:** [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework)
   (Apache-2.0) or [krayin/laravel-crm](https://github.com/krayin/laravel-crm) (MIT) if the deliverable is a
   hosted proprietary product. **Avoid** Odoo (LGPL-3.0), Dolibarr (**GPL-3.0**) and
   `navariltd/Fleet-Management-System` (**GPL-3.0**) for that case.
7. **Human gate on everything that actuates, commits money, or tells a customer their car is safe.**
   A diagnosis is advice; a technician signs it. Notably **two independent projects found this pass arrived
   at the same gate on their own**, which is the strongest available evidence that it is the correct
   architecture rather than this KB's preference.

**Why this pattern is cheap to start and hard to copy:** steps 1–2 and 5 are free and specified, step 3 is
the client's proprietary corpus, and step 7 is the thing that makes it deployable. The moat is 3 and 7.

**Estimate:** 2 weeks for a mock-vehicle demo (step 1 + step 2 off the shelf, no hardware); 6–8 weeks for a
grounded pilot on one workshop's manuals with the technician gate; +3–4 weeks to expose the AAP surface.


---

## P11 🆕 — Productionise an open L2 ADAS stack with a homologation evidence pipeline

**Region fit:** **EMEA** first — this region's budget line is compliance, and a stack with a certification
roadmap is the first credible answer to *"we cannot certify community code."* Then **APAC** (the upstream
is there) and **North America** (FMVSS No. 127 makes AEB federal).
**Problem:** a Tier-1 or a vehicle integrator wants L2 ADAS features — AEB, ACC, LKAS, LDW, ISA — without
licensing a black-box stack per unit, and must be able to show a homologation story.

**The stack, all named and all verified 2026-11-13:**

1. **Base — [autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot)**
   (Apache-2.0, 927★, 196 forks, 4,282 commits). You get ACC, FCW, AEB, LKAS, LDW, ISA and single-lane
   hands-free highway Autopilot, **mapless**, from **one front monocular camera (52–55° HFOV, 1–2 MP)** on
   **ONNX Runtime**, GPU **or CPU**. Docker images, optional ROS 2 interface, **CARLA 0.9.16** closed loop.
2. **Swap the three models for the client's sensor and ODD.** The architecture is explicitly three models —
   **AutoSpeed** (closest in-path object), **AutoSteer** (ego-path waypoints), **AutoDrive** (E2E distance +
   in-path presence + curvature). These are the retraining targets; the feature logic above them stays.
3. **Perception inputs from the same org, so vocabulary matches:**
   [`scene_3d`](https://github.com/autowarefoundation/scene_3d) (Apache-2.0) for monocular depth — deploy
   **Scene3DLite**, the DepthAnythingV2-distilled variant, not the full model — and
   [`ego_lanes`](https://github.com/autowarefoundation/ego_lanes) (Apache-2.0) as the **lane-segmentation
   baseline to beat** (its maintainers call it *"legacy"*; treat it as the floor).
4. **Latency — [`agnocast`](https://github.com/autowarefoundation/agnocast)** (Apache-2.0, 212★, 1,258
   commits). **True zero-copy IPC that keeps the rclcpp API**, including unsized message types, via a
   kernel module plus heaphook, on ROS 2 Humble/Jazzy. This is the piece that makes a multi-process
   perception graph meet a cycle budget without rewriting it.
5. **Safety element — [`autoware-safety-island`](https://github.com/autowarefoundation/autoware-safety-island)**
   (**Apache-2.0**, read from `license.rst` after GitHub mislabelled it "Other"; 608 commits) on ARM SoCs,
   sitting beside **Eclipse S-CORE** (Apache-2.0, ASIL-B **target**, ~monthly releases, dual C++/Rust with
   Ferrocene) and **[`eclipse-score/itf`](https://github.com/eclipse-score/itf)** as the integration-test
   framework the evidence comes out of.
6. **Hardware reality check — [`openadkit-rcar-x5h`](https://github.com/autowarefoundation/openadkit-rcar-x5h)**
   (Apache-2.0 per org listing). Renesas R-Car X5H board support; this is what makes "runs on automotive
   silicon" checkable rather than asserted.
7. **Evidence pipeline:** every CARLA scenario run emits a signed artefact — scenario ID, model hashes,
   metrics, pass/fail — into the same store P3 uses for AI Act evidence. **The deliverable is the evidence
   as much as the code.**

**Why it holds together:** one licence family (Apache-2.0 end to end, no copyleft anywhere in the chain),
one org's vocabulary, one ROS 2 runtime, and a published safety element rather than a hand-drawn one.

🔴 **Say these three things out loud before the client does.** (a) *"Safety certifiable"* is **the
project's own aspiration** — there is no certification, and nothing published shows progress against
ISO 26262 or ISO 8800. (b) The sensor set today is **one narrow-FOV camera** — no radar, no surround view,
until the roadmap lands. (c) **No benchmark is published** for `vision_pilot`; the only multi-model open
comparison in this field is AutoE2E's ADE/FDE table from Oct 2026, which was never like-for-like and now
covers a minority of models. **This is an L2 base, never an L3 shortcut.**

**Estimate:** 3–4 weeks to a CARLA-based demo on the client's ODD with the stock models; **10–14 weeks**
to retrained AutoSpeed/AutoSteer/AutoDrive on the client's sensor set with the evidence pipeline wired;
**+8–12 weeks** for the safety-island integration and an S-CORE-conforming module. Homologation itself is
the client's programme, not this engagement.

---

## P12 🆕 — Freight diagnostics copilot on J1939, with a technician gate

**Region fit:** **North America** — freight is where the region's autonomy capital is visibly moving
(**Kodiak AI** demonstrations in **Indiana and Ohio**; **California DMV's 28 April 2026 AV rules now cover
heavy-duty vehicles**). Secondarily **EMEA**, where the rFMS blueprint and the agent are both EMEA-origin.
**Problem:** a carrier or fleet operator wants faster fault triage across a mixed truck fleet, where the
bus is **SAE J1939**, not the passenger-car OBD-II that every demo assumes.

**The stack:**

1. **Diagnostics agent — [farzadnadiri/Peykan](https://github.com/farzadnadiri/Peykan)** (**MIT, 26★**).
   The only project in this KB covering **J1939** alongside CAN, OBD-II and UDS, and it ships a
   **simulator, a Docker setup and a live dashboard** — so the pilot runs before a truck is instrumented.
   🔴 **Addressing note: every search result points at `farzadnadiri/mcp-can`, which is a rename of this
   repo.** Pin the new name and the commit; do not hard-code the old URL.
2. **Harden the tool surface with the better design — [ayhammouda/obd-mcp-server](https://github.com/ayhammouda/obd-mcp-server)**
   (**dual Apache-2.0 + MIT**, 1★, 19 commits). Do not depend on it at 1 star — **copy its three design
   decisions**: read-only by construction, a **deterministic simulator as the default backend**, and
   **seven typed MCP tools** instead of a free-form command passthrough. That is the shape that survives a
   safety review.
3. **Fleet telemetry — [traccar/traccar](https://github.com/traccar/traccar)** (Apache-2.0, 7.9k★, 200+
   device protocols, multi-tenant) for the aftermarket path, **or** the
   **[Eclipse SDV fleet-management blueprint](https://github.com/eclipse-sdv-blueprints/fleet-management)**
   (Apache-2.0) when the client is an OEM/truck maker with its own SDV stack — Kuksa CSV Provider → Kuksa
   Databroker → FMS Forwarder → uProtocol → FMS Consumer → InfluxDB → Grafana, with an **rFMS API** server.
4. **Signal vocabulary — [COVESA VSS](https://github.com/COVESA/vehicle_signal_specification)** (MPL-2.0)
   for everything signal-shaped, so the model's vocabulary is the industry's.
5. **Back office — [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp)** (**MIT**, 12.2k★,
   Laravel + FilamentPHP) for work orders, parts and inventory. **MIT matters here**: this is the first full
   ERP in this KB that can ship inside a proprietary client deliverable with no copyleft and no carve-out —
   unlike Odoo (LGPL-3.0), Dolibarr (GPL-3.0) or `open-mercato` (MIT core, commercial `packages/enterprise`).
6. **The gate.** The agent proposes a fault hypothesis, the parts list and the labour estimate; **a
   technician signs off before any work order is committed or any actuation occurs.** Every credible
   automotive agent reviewed across five passes of this KB has independently arrived at this gate.
7. **Watch, do not build on yet — [`autoware.trucks`](https://github.com/autowarefoundation/autoware.trucks)**
   (Apache-2.0, 9 commits). A charter for L2+ → L4 highway trucking. Track it; the autonomy layer is not
   there, while the diagnostics layer above is shippable today.

**Estimate:** 2–3 weeks to a simulator-only demo (Peykan's simulator + the typed tool surface, no
hardware); **8–10 weeks** for a grounded pilot on one depot with the technician gate and Traccar
integration; **+4 weeks** to wire the AureusERP work-order path.

---

## P13 🆕 — Licence and provenance diligence as a delivered artefact

**Region fit:** **Global**, with the sharpest commercial edge in **EMEA** (AI Act technical documentation
duties make provenance an obligation, not hygiene) and **LATAM** (LGPD plus Brazilian ANPD instruments).
**Problem:** a client has assembled open-source AI components and cannot evidence what they are permitted
to ship. This pattern exists because of a measured rate, not a hunch: **of 19 repositories probed on
2026-11-13, six carried a licence defect — and of four ERP/CRM licence claims, exactly one held as stated.**

**The pipeline, built from this KB's own method:**

1. **Enumerate** every repository, model checkpoint and dataset in the client's dependency closure —
   including transitive ones, since `python-can` (**LGPL-3.0**) is a transitive dependency of half the
   diagnostics stack.
2. **Fetch the licence file, never the badge.** Probe `LICENSE`, `LICENSE.md`, `LICENSE.txt` **and
   `license.rst`** on **every** default branch, raw. Both failure directions are real and both are
   expensive:
   - **False positive:** `autoware_latent_drive` — no field, no README statement, all four filenames
     **404**, published **inside the Autoware Foundation's own org**. `petrpatek/obd2-mcp-server` and
     `j2534-mcp-server` — README says MIT, no file.
   - **False negative:** `autoware-safety-island` reads **"Other"** only because its file is
     `license.rst`; it is **verbatim Apache-2.0**, 608 commits, and a label-trusting pipeline **silently
     discards** it.
3. **Separate code from weights from data from docs.** Four distinct grants, routinely different:
   Alpamayo 1.5 (**Apache-2.0 code, OpenMDW-1.1 weights**), DriveLM (**Apache-2.0 code, CC BY-NC-SA 4.0
   language data** — non-commercial), Auto Agent Protocol (**Apache-2.0 spec/code, CC BY 4.0 docs**).
4. **Flag directory-level carve-outs.** `open-mercato` is MIT with `packages/enterprise` under a separate
   **commercial** licence. The repo badge is MIT; the tree is not.
5. **Check liveness, not just licence — and keep "service" separate from "project".** A healthy star
   count is not a maintained project: `NVlabs/alpamayo` carries a *"no longer under active development"*
   banner, and `ChanMeng666/Automotive-Repair-Management-System` was **archived 2026-07-08**.
   🔄 **Corrected 2026-11-21 — Huly is no longer the example here, because it was the wrong one.** This
   step previously read that Huly (`hcengineering/platform`, 28.1k★) *"is frozen and no longer actively
   maintained."* The notice actually says the **hosted Huly service** is being discontinued for lack of
   hosting funding, and directs users to **self-hosting**; the repository was **pushed 2026-11-09**, is
   **`archived: false`**, and its last commits are real fixes. **The inverse error is as expensive as the
   one this step warns about:** reading a SaaS wind-down as an abandoned codebase discarded a viable
   28k★ EPL-2.0 base. **Diligence test: `pushed_at` + `archived` + *who* the notice is about** — the
   service, or the code. See `verticals/solutions.md` → 2026-11-21.
6. **Re-verify claimed URLs — renames rot silently.** `farzadnadiri/mcp-can` → **`Peykan`**;
   `openedx/edx-platform` → `openedx/openedx-platform` (recorded by this pipeline in the education KB).
7. **Deduplicate near-identical forks before they become separate entities.** `awesome-vla-for-ad` exists
   as **at least five** forks (`776styjsu`, `tongnie`, `ruiguoz`, `mengmengliu1998`, `worldbench`);
   `worldbench` is the apparent upstream. Five rows for one artefact is a data defect.
8. **Deliver** a signed SBOM-plus-grant matrix: component → licence → *evidence channel and date* →
   permitted use → obligations on distribution. The **evidence channel** column is what makes it auditable
   rather than asserted — this KB records, for instance, that `curl` and `api.github.com` return **HTTP
   403** here and that `huggingface.co` does not resolve, so **no model-weight licence has been verified
   in four passes.** A gap that is named is defensible; a gap that is silent is a liability.

**Why a client buys it:** it is cheap, it is verifiable, it blocks a category of expensive late surprise,
and it is the natural door-opener into P3's AI Act evidence pipeline and P11's homologation evidence.

**Estimate:** 2–3 weeks for a one-off audit of a 50–150 component closure; **5–7 weeks** to deliver it as a
re-runnable CI gate that fails a build on a new unlicensed or copyleft dependency.

---
*Thirteen patterns, 2026-11-13. Effort estimates are planning figures for a studio team, not quotes.
**P11, P12 and P13 are new this pass** (2026-10-31 added P9 and P10; 2026-10-26 added P7 and P8). Every
repository named above was verified live on its stated date — for this pass, from the rendered repository
page or a raw licence file, since `curl` and `api.github.com` both return HTTP 403 in this session. Where a
licence is flagged ⚠️ or 🔴, the flag is the finding.*

---

## P14 🆕 — The assurance artefact factory (ISO 26262 / 21434 / 21448 / ASPICE as agent output, with a named owner)

**Added 2026-11-19.** This is the highest-leverage new pattern in this file, because the same build sells
into all four regions for four different reasons (see `intel/trends.md` → **N9**).

**Who buys it:** an OEM or Tier-1 that must produce a safety case — in North America because AV
rulemaking is heading toward a required safety case for SAE L3–L5 and NHTSA enforcement is live
(**EA26002**, ~3.2M vehicles); in EMEA because the AI Act delta on top of **UNECE R151** type-approval
documentation has to be written; in APAC because the China-co-led **ADS GTR** plus stricter domestic OTA
rules demand release evidence; in LATAM because a Bajío supplier shipping into the US needs
export-readiness it cannot currently demonstrate.

**Components**
| Role | Repo / asset | Licence |
|---|---|---|
| Artefact generators | [`jherrodthomas/automotive-skills-suite`](https://github.com/jherrodthomas/automotive-skills-suite) — 76 builder+reviewer pairs → `.xlsx` across ISO 26262 (HARA, FSC/TSC, FMEDA, safety case), ISO/SAE 21434 (TARA, incident response), ISO 21448 SOTIF, AIAG-VDA (APQP/DFMEA/PFMEA/control plans/PPAP), Automotive SPICE | **MIT**, 2,907★ |
| Repository *shape* to copy | [`jherrodthomas/LionDriver`](https://github.com/jherrodthomas/LionDriver) — living safety case (claims / evidence / **defeaters**), 89 V-cycle work products, field-monitoring process | **MIT**, 65★ |
| Traceability engine | [`Lieubk/automotive-safety-security-assurance-kit`](https://github.com/Lieubk/automotive-safety-security-assurance-kit) — ASPICE 3.1/4.0 + 26262 + 21434 trace engine | **MIT** |
| Systems-engineering spine | [`de4sdv/DE4SDV`](https://github.com/de4sdv/DE4SDV) — **SysML v2**, product-line engineering, digital continuity | **Apache-2.0** |
| Requirements intake | [`BUAksakal/reqlens`](https://github.com/BUAksakal/reqlens) — LangGraph supervisor + LlamaIndex RAG over PDF specs, flags conflicts and vague wording, engineer in the loop | **MIT** |
| Communication-matrix bridge | [`ebroecker/canmatrix`](https://github.com/ebroecker/canmatrix) — **`.arxml` ⇄ `.dbc` ⇄ `.kcd`** | **BSD-2-Clause** |

**Wiring**
1. **Ingest** the client's requirement set with `reqlens`; its conflict/vagueness report is the first
   deliverable and it lands in week one — it is also the cheapest possible proof of value.
2. **Model** the system in `DE4SDV` (SysML v2). Requirements allocate to architecture here, so
   traceability is structural rather than a spreadsheet column.
3. **Generate** each artefact with the matching builder skill from `automotive-skills-suite`; run the
   **paired reviewer skill** on every output. Reviewers do not mutate source artefacts — gaps become
   recommended actions, which is the property that makes the output auditable.
4. **Trace** with the assurance-kit's trace engine: requirement → architecture element → work product →
   test → evidence. Break the build when a link is missing.
5. **Pull real bus facts** through `canmatrix` so communication-matrix and diagnostics artefacts cite the
   client's actual ARXML rather than a restated summary.
6. **Structure the repository like LionDriver**: claims, evidence items, and — the part that matters —
   **open defeaters, counted and published**.
7. **Assign a named responsible engineer to every generated artefact** before it leaves the studio.

**🔴 The two non-negotiables, and the pattern fails without them**
- **No generated artefact ships as generated.** The skills-suite repository page carries **no
  "not certified" disclaimer** while advertising coverage of six standards and the word "compliance".
  The studio must supply the disclaimer, the review step and the named owner the upstream project does
  not. Write this into the SoW, not into a readme.
- **Publish the defeater count.** LionDriver's credibility comes from stating **36 claims, 50 evidence
  items, 0 accepted, 42 open defeaters** — not from claiming completeness. A client-facing safety case
  with no open defeaters is either finished (it is not) or dishonest.

**Also note:** the skills suite installs via *"Save skill"* in **Cowork or Claude Desktop**; the page
names **no Claude Code or non-Claude runtime**. If the client's agent platform is something else, budget
repackaging as explicit scope.

**Estimate:** **4–5 weeks** for one artefact family (e.g. ISO 26262 HARA → FSC → TSC with traceability)
on a defined item. **12–16 weeks** for a full V-cycle work-product set with a CI traceability gate.
**Add 3–4 weeks** if the client's agent runtime is not a Claude surface.

---

## P15 🆕 — Vehicle-agent evaluation harness (buy the harness, not the model)

**Added 2026-11-19.** Clients keep asking which model should drive. The sellable answer is a harness that
makes the question answerable repeatedly — and `drivingbench_harness_code` has published the reference
design, including the safety envelope.

**Components**
| Role | Repo | Licence |
|---|---|---|
| Harness + MCP contract | [`aditya-ramabadran/drivingbench_harness_code`](https://github.com/aditya-ramabadran/drivingbench_harness_code) — `drivingbench_sandbox` exposing `observe()` / `set_motion()` / `stop_now()`; chat models, API models and HTTP-served VLA policies all drive the same course | **MIT**, 63★ |
| Vehicle platform | [`commaai/openpilot`](https://github.com/commaai/openpilot) (comma four; DrivingBench pins upstream `59fcd340`) | **MIT** |
| Off-car compute | [`zoompilot/jetlink`](https://github.com/zoompilot/jetlink) — openpilot's large driving model on **Jetson Orin Nano / macOS / iOS / Android / CUDA laptops** | **MIT** |
| Simulation first | [`NVlabs/alpasim`](https://github.com/NVlabs/alpasim) (Apache-2.0, 1,304★), [`carla-simulator/carla`](https://github.com/carla-simulator/carla) (MIT, 14,655★), [`Farama-Foundation/HighwayEnv`](https://github.com/Farama-Foundation/HighwayEnv) (MIT, 3,342★) | permissive |
| Candidate policies | `xiaomi-research/recogdrive` (Apache-2.0, ICLR 2026), `TabGuigui/WorldDrive`, `chenshi3/DriveWAM` (Apache-2.0, NeurIPS 2026), `ASGuard-UCI/safedrive-vla` (Apache-2.0, CoRL 2026), `autowarefoundation/vision_pilot` (Apache-2.0) | **Apache-2.0** |
| Candidate shortlist source | [`Thinklab-SJTU/Awesome-LLM4AD`](https://github.com/Thinklab-SJTU/Awesome-LLM4AD) (Apache-2.0, 1,906★) | Apache-2.0 |

**Wiring**
1. **Three architectural rules first, copied verbatim from DrivingBench, because they are the deliverable
   a safety reviewer will actually read:**
   - the agent's free-text `reason` is **logged for the operator and never sent to the controller** —
     prompt text cannot reach an actuator;
   - `observe()` returns **image age**, so staleness is an input rather than an assumption;
   - **four independent stoppers**: operator-set speed ceiling (default **3 m/s**), **hard cutoff at
     6 m/s**, command expiry, and cancellation on brake / gas / steering override / disengagement.
2. **Run the simulator leg first** — DrivingBench's course is a Gaussian splat over the real control
   stack, and it runs with placeholder frames if no splat exists. `HighwayEnv` is cheaper still for
   planning-policy triage. Nothing reaches a vehicle until it clears simulation.
3. **Serve every candidate behind one interface**: chat models over MCP, API models through the runner
   loop, trained VLAs over HTTP returning timed curvature + speed plans. One interface is what makes the
   comparison honest.
4. **Record everything**: every tool call, telemetry sample, settings change and **every image the model
   saw**, replayable. This is the evidence artefact that connects to **P14**.
5. **Closed course, human supervising, parking-lot speed.** DrivingBench calls itself *"research software
   for closed courses"*. Treat that as a contractual constraint, not advice.
6. **Report a decision, not a score.** ⚠️ DrivingBench publishes **no leaderboard and no results**, and
   `drivingbench.com` has not been read by this KB. The deliverable is *"policy X behaved this way on
   your course under your limits, with traces"* — never a benchmark number.

**🔴 Hard constraints:** closed course only; a trained safety driver present; the client's insurer and
legal team consulted **before** week one; and every result scoped to the exact vehicle configuration
tested — DrivingBench itself names specific platforms (comma four on a pinned build, recent Toyota TSS2,
Tesla Model 3 HW3) rather than "a car".

**Estimate:** **3–4 weeks** simulator-only, 4–6 candidate policies, with traces and a written decision.
**8–10 weeks** including a closed-course leg on one vehicle. Add the client's own legal/insurance
timeline, which is usually the critical path.

---

## P16 🆕 — On-device cockpit agent (no cloud fallback, confirmation-gated)

**Added 2026-11-19.** The OEM direction of travel is explicit: Mercedes-Benz × **Liquid AI** (announced
23 Apr 2026, multi-year) runs **Liquid Foundation Models on-device** on **MB.OS** for 3rd/4th-generation
MBUX in North America — speech recognition, language understanding and reasoning **local, no cloud
dependence** — targeting *"initial production deployment as early as H2 2026"*. CES 2026 analyses
describe the same move toward **domain-specific automotive language models trained on navigation data,
vehicle controls and safety rules** rather than general LLMs. The open supply side moved the same way in
the same window.

**Components**
| Role | Repo | Licence |
|---|---|---|
| Agent framework | [`yancent-dao/cockpit-agent-sim`](https://github.com/yancent-dao/cockpit-agent-sim) — **zero-backend**, **tiered permissions**, **confirmation flow**, card orchestration, **fast/slow dual layer**, real third-party integrations; *"add a capability = add data, not code"* | **MIT**, 98★ |
| On-device perception precedent | [`Sherin-SEF-AI/Lyne-ADAS`](https://github.com/Sherin-SEF-AI/Lyne-ADAS) — 100% on-device Android ADAS that **self-tunes from budget phones to flagships** | **MIT** |
| Model portability | [`zoompilot/jetlink`](https://github.com/zoompilot/jetlink) (Jetson Orin Nano / mobile / laptop) and [`YassineYousfi/openpilot.distill`](https://github.com/YassineYousfi/openpilot.distill) (distil on your own drives) | **MIT** |
| Vehicle signal access | [`eclipse-kuksa/kuksa-databroker`](https://github.com/eclipse-kuksa/kuksa-databroker) + [`COVESA/vehicle_signal_specification`](https://github.com/COVESA/vehicle_signal_specification) | Apache-2.0 / MPL |
| In-vehicle transport | [`nanomq/nanomq`](https://github.com/nanomq/nanomq) (MIT, 2,666★), [`eclipse-iceoryx/iceoryx`](https://github.com/eclipse-iceoryx/iceoryx) (Apache-2.0, 2,212★) | permissive |
| Target image | [`eclipse-leda/leda-distro`](https://github.com/eclipse-leda/leda-distro) — Yocto build for SDV.EDGE | Apache-2.0 |
| Determinism / observability | [`xronos-inc/xronos`](https://github.com/xronos-inc/xronos) | BSD-3-Clause |

**Wiring**
1. **Adopt `cockpit-agent-sim`'s fast/slow split as the architecture, not as an optimisation.** The fast
   layer answers deterministically from VSS signals and cards; the slow layer is the model. The fast
   layer must remain correct when the slow layer is unavailable, because **there is no cloud fallback by
   design**.
2. **Read signals through `kuksa-databroker` against the COVESA VSS vocabulary** — never from raw CAN in
   the HMI path. The bus work stays in the diagnostics layer (see **P10**, **P12**).
3. **Keep the tiered-permission model and the confirmation flow.** Any action that changes vehicle state
   requires explicit driver confirmation on the card. This is **T8** (human gate) applied to the cockpit
   and it is also what the APAC OTA/marketing-terminology rules reward.
4. **Size the model to the worst device in the fleet, then self-tune up** — the `Lyne-ADAS` discipline.
   Use `openpilot.distill` as the precedent for distilling against the client's own captured data rather
   than shipping a generic model.
5. **Boot on target via `leda-distro`**; transport over `nanomq` for general telemetry and `iceoryx`
   where the latency budget is hard.
6. **Instrument with `xronos`** so timing non-determinism is diagnosable rather than mysterious — in a
   cockpit agent, the defect is almost always latency variance, not accuracy.
7. **Evidence:** every confirmed action and every refused action logged with its signal snapshot. Feeds
   **P14** directly; in EMEA that log *is* the AI Act risk-management evidence for the feature.

**Regional notes**
- **North America:** the Mercedes programme makes "on-device, no cloud" a procurement expectation rather
  than a differentiator. Lead with the fallback design and the latency budget.
- **EMEA:** on-device materially simplifies the data-protection story, and the confirmation log is
  reusable as AI Act risk-management evidence (see **P3**).
- **APAC:** `cockpit-agent-sim` is CN-origin and MIT, which fits the market it came from; China's
  **marketing-terminology restrictions** mean the HMI copy itself is a compliance surface — review
  strings, not just behaviour.
- **LATAM:** connectivity gaps make on-device the *practical* choice, not merely the private one. This
  is the one pattern where the LATAM constraint and the global trend point the same way.

**Estimate:** **6–8 weeks** for a bench prototype on a dev board with 3–5 capabilities and the full
confirmation flow. **14–18 weeks** to run on target hardware through `leda-distro` with VSS signal
access and an evidence log.

---
*Sixteen patterns, 2026-11-19. Effort estimates are planning figures for a studio team, not quotes.
**P14, P15 and P16 are new this pass** (2026-11-13 added P11–P13; 2026-10-31 added P9 and P10;
2026-10-26 added P7 and P8). Every repository named in P14–P16 was verified on 2026-11-19 through
`gh api -X GET search/repositories` — the GitHub REST API, so licence SPDX IDs, stars, forks and push
dates are first-hand API fields; 39 of 39 repos re-queried by exact `repo:owner/name` resolved. `curl` to
`github.com` and `api.github.com` returns **HTTP 403** in this session (host policy), and
`huggingface.co` does not resolve, so **no model-weight licence has been verified first-hand in five
passes.** Where a licence is flagged ⚠️ or 🔴, the flag is the finding.*

---

## P17 🆕 — Dealer retail agent layer on a permissive ERP (the DMS gap, worked around instead of waited out)

**Region: North America** (the agent layer's vocabulary is US dealer retail). **Problem:** there is no
open-source DMS — seventh consecutive confirmation in `verticals/solutions.md` — and the gap is
structural, so waiting is not a plan. Meanwhile **43% of US dealers are reported already deploying AI
and 47% planning to**. The addressable estate is dealer **operations**, not the DMS itself.

**Parts, all licence-verified by byte-read this pass:**

| Role | Repo | Licence |
|---|---|---|
| Dealer-ops agent skills | [arielcoro/dealer-ai-skills](https://github.com/arielcoro/dealer-ai-skills) | **MIT**, 3★, pushed 2026-10-21 |
| Service-advisor assistant (VIN decode + labour times) | [rogue-media-lab/waypoint](https://github.com/rogue-media-lab/waypoint) | **MIT**, 1★, pushed 2026-11-13 |
| CRM base | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** |
| ERP base (if accounting/inventory needed) | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** |
| Diagnostics tool surface | [shoka-jp/obd2-mcp](https://github.com/shoka-jp/obd2-mcp) (**bundles a mock vehicle**) | **MIT** |
| Outward-facing contract | [auto-agent-protocol/auto-agent-protocol](https://github.com/auto-agent-protocol/auto-agent-protocol) | **Apache-2.0** |

**Wiring.**
1. **Krayin (MIT) is the system of record for the pilot, not the DMS.** Do not attempt DMS replacement —
   integrate read-only against whatever DMS the dealer runs (CDK/Reynolds/Dealertrack are proprietary;
   treat them as external systems behind an adapter).
2. **Install `dealer-ai-skills` as the agent skill set** over that record: SEO/AEO/GEO, BDC follow-up,
   F&I, fixed ops, equity mining. It runs on Claude Code / Codex / Cursor / Gemini CLI, so **no runtime
   lock-in** — this is the part that would otherwise be rebuilt from scratch per engagement.
3. **`waypoint` supplies the service lane**: VIN decode → labour-time lookup → advisor draft.
4. **Expose diagnostics through `obd2-mcp`'s MCP tools.** The bundled mock vehicle means **the demo runs
   before any hardware or dealer data exists** — this is what makes the pattern sellable pre-contract.
5. **Any dealer-facing discovery/inventory/pricing surface implements Auto Agent Protocol**, not a
   bespoke schema (the standing rule in `agents/top.md`).
6. **Human gate on anything that quotes a price or commits money.** Non-negotiable, and it is also the
   answer to the consumer-protection exposure that is the real regulatory surface in US dealer retail.

**Why this beats waiting for an open DMS:** every part above is MIT/Apache-2.0 and verified live, and the
value sits in the **workflow skills**, which are portable across whatever DMS the dealer already pays for.
⚠️ **Stated assumption:** `dealer-ai-skills` is 3★ and single-author — treat it as a **well-shaped
starting point to fork**, not a dependency to pin. Its MIT grant is what makes forking safe.

## P18 🆕 — Cockpit agent graded against China's C1–C5 scale (APAC)

**Region: APAC.** **Why now:** **GB/Z 177.7—2026** (released 30 Apr 2026, CATARC-drafted) grades
intelligent-cockpit AI **C1–C5** — reported as the first such scale anywhere. That converts "our cockpit
is smart" into a **measurable, evidenced target**, which is a far better engagement shape than a feature
argument. Two **mandatory** standards (vehicle cybersecurity, software updates) already apply to newly
approved models from **1 Jul 2026**, and **GB 47955—2026** (combined driving assistance) lands
**1 Jan 2027**.

**Parts:**

| Role | Repo | Licence |
|---|---|---|
| Deterministic intent routing + slot extraction, on-device | [neura-edit/omni-intent](https://github.com/neura-edit/omni-intent) | **MIT**, pushed 2026-10-03 |
| Cloud-edge cockpit multi-agent orchestration | [SuperdeMan/cockpit-agent](https://github.com/SuperdeMan/cockpit-agent) | **Apache-2.0**, 30★, pushed 2026-10-19 |
| Vehicle signal contract | [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) + [COVESA/vss-tools](https://github.com/COVESA/vss-tools) | **MPL-2.0** (both byte-read) |
| In-vehicle data broker | [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **Apache-2.0** |
| Warning-omission test generation | [keklikci/deeptest-talking-manual-26](https://github.com/keklikci/deeptest-talking-manual-26) | **MIT** |

**Wiring.**
1. **`omni-intent` owns the hot path, and this is the whole design decision.** It does deterministic
   multi-intent routing with **no auto-regressive generation**, which is the only shape that survives a
   cockpit latency budget. An LLM that must emit tokens before the car responds cannot hit C-grade
   responsiveness targets.
2. **`cockpit-agent` (Apache-2.0) supplies the cloud-edge split**: fast on-device intent, cloud LLM for
   planning, cross-domain orchestration. Use it as the architecture reference for the slow path.
3. **All vehicle signals go through VSS (MPL-2.0) into `kuksa-databroker`.** MPL-2.0 is file-level
   copyleft only, so proprietary cockpit modules stay proprietary — **byte-confirmed this pass**, which
   matters because an automated licence read misreports VSS as AGPL-3.0 (see `intel/trends.md` N11).
4. **Grade the result.** Build the C1–C5 evidence package as a deliverable: latency traces from the
   deterministic path, capability coverage per level, and **`deeptest-talking-manual-26` run against any
   manual/owner-info assistant to hunt omitted safety warnings** — which is exactly the kind of negative
   evidence a grading submission needs and nobody generates by hand.
5. **Design for Qualcomm NPU targets** (~**71.4%** of China's cockpit domain-controller chip market in
   H1 2026) **but keep the intent engine portable** — `omni-intent` is Kotlin and on-device, so this is
   feasible rather than aspirational.
6. **OTA and cybersecurity evidence are mandatory, not optional**, from 1 Jul 2026. Budget the update
   pipeline and its evidence package as first-class scope.

⚠️ **Stated assumptions:** `omni-intent` is 1★ and `cockpit-agent` is 30★ — both are **reference designs
to fork**, not vendors. **GB/Z 177.7—2026 is a guidance document (`GB/Z`), not a mandatory standard
(`GB`)** — the grading is a market and procurement lever, while the 1 Jul 2026 cybersecurity/OTA
standards are the hard requirement. Do not conflate the two in a client conversation.

## P19 🆕 — Shelf audit as a repeatable service (the diligence pattern, now cheap)

**Region: Global.** `P13` already sells licence and provenance diligence as a delivered artefact. This
pass makes the **mechanics** cheap enough to run continuously, and that changes it from an engagement
deliverable into a standing service.

**The four channels (verified working 2026-11-21 — see `intel/trends.md` N10):**

```bash
# 1. Liveness AND the default branch, in one call, no API quota, parallelisable
git ls-remote --symref https://github.com/<owner>/<repo> HEAD   # "ref: refs/heads/X" = live, X is the
                                                                # default branch; credential prompt = gone
#    Use --symref, not --heads: channel 2 needs the branch name, and GUESSING it main-then-master is a
#    silent false-negative generator. Measured 2026-11-21: anomalib=main,
#    awslabs/sagemaker-defect-detection=mainline, hcengineering/platform=develop.

# 2. The grant, byte for byte (github.com is 403; THIS host is 200)
curl -sS https://raw.githubusercontent.com/<owner>/<repo>/<default-branch>/LICENSE
#    Try LICENSE, LICENSE.txt, LICENSE.md, LICENCE, COPYING, *and* license.rst before concluding "none".

# 3. Stars / forks / pushed_at / archived / SPDX
gh api -X GET search/repositories -f q='repo:<owner>/<repo>'
#    NOT `gh api repos/<o>/<r>` — per-repo REST is scoped and returns 403
```

**Wiring.**
1. **Sweep liveness first, discover second.** A full 174-URL sweep took minutes. An audited shelf of
   verified repos is worth more to an engagement than three new unverified rows.
2. **Byte-read the LICENSE; never trust `license.spdx_id`.** It returns `NOASSERTION` for a plainly-MIT
   30,954★ repo (`PythonRobotics`), for a dual GPL-3.0-OR-Commercial grant it cannot express
   (`autoas/as`), and for an Apache-2.0-with-named-carve-out (`waymo-open-dataset`).
   🆕 **And the reason, measured 2026-11-21: GitHub's classifier is near-exact-match, so *appending
   honest information* to verbatim licence text defeats it.** `PythonRobotics` inserts a contributors
   URL; `MayankGangwal-code/ev-battery-soc-estimation` appends a dataset attribution. **`NOASSERTION`
   therefore tracks conscientious authorship, not risk** — careless repos carry no licence file at all
   and measure `NONE`. **Read every `NOASSERTION` as a likely pointer to a dataset grant (step 6).**
3. **Classify on the licence's title line, never by substring.** MPL/GPL/LGPL/EPL texts all name *other*
   licences in their bodies (`intel/trends.md` N11). Size-check too: `openremote/openremote`'s
   172,870-byte LICENSE bundles a dependency listing around a one-paragraph **AGPL-3.0** grant.
4. **Check `pushed_at` *and* `archived` *and* the README banner, and keep them separate.** A
   discontinued **hosted service** is not a dead **project** — the Huly correction in
   `verticals/solutions.md` moved a repo from *rejected* back to *viable* on exactly this distinction.
5. **Flag, never overwrite, a curated cell.** Automation disagreed with this base's published licences
   8 times and was wrong 8 times. Two repos state their grant only in a README or source header, so a
   LICENSE-only probe would downgrade them and call it a refresh. **Emit diffs for human adjudication.**
6. 🆕 **Enumerate the DATASETS, not only the repos.** Added 2026-11-21: a permissive code grant says
   **nothing** about the corpus the model was fitted to, and **this sweep cannot see that axis at all**.
   `anomalib` is Apache-2.0 while **MVTec AD, its benchmark, is CC BY-NC-SA 4.0 — non-commercial**
   (`intel/trends.md` **N17**). Shipping weights trained on it, or quoting its benchmark in a proposal,
   is commercial use of NC data. **For every AI repo, record `{code grant, training-data grant,
   benchmark-data grant}` as three separate cells.**
7. **Deliverable:** per-repo row of `{url, live?, default branch, grant (byte-read), SPDX (for contrast),
   dataset grants, stars, pushed_at, archived, carve-outs}` plus a **refused list** with reasons. The refusals are the part
   clients cannot get elsewhere — e.g. `mikko-lab/kopilotti-sales-demo` is on the `automotive-ai` topic
   page and reads like a finding, but its LICENSE is **"All Rights Reserved"**; and `xtuple/xtuple`
   is **404** while still appearing in current ERP roundups.

**Why it sells:** this industry's licence-defect rate is high in **both** directions (`intel/trends.md`
N5/N11) — false-permissive claims that create exposure, and false-restrictive labels that discard usable
bases. Both are expensive, and **both are found by the same half-hour sweep.**

---

## P20 🆕 — The AI Act type-approval boundary inventory (EMEA, and it is sellable while the dates are still disputed)

**Region: EMEA.** This KB has argued the AI Act **date** across four passes (2 Aug 2026 / 2 Aug 2028 /
2027) and never resolved it. **P20 exists because the date was the wrong question.** The mechanism
resolves to an enumerated article list, and that converts an unanswerable timing question into a
**triage** a studio can actually deliver — see `intel/trends.md` **N13** and `intel/market.md` → `### EMEA`.

**The legal spine (verify against the OJ before client use — `eur-lex.europa.eu` is unreachable here):**
an AI system that is a **safety component of a type-approved vehicle** is a product under **AI Act
Annex I, Section B** (which lists **Reg. (EU) 2018/858** and **Reg. (EU) 2019/2144**). For those systems
**Art. 2(2) applies only Art. 6(1), Arts. 102–109 and Art. 112 directly, with no separate AI Act
conformity assessment**; requirements arrive via **Art. 109 → Reg. 2019/2144 → delegated/implementing
acts under the amended Reg. 2018/858**. **Systems outside those regimes take the full AI Act on the
general timeline.**

**The deliverable is the boundary, not a deadline memo:**

| Column | Path | Typical systems |
|---|---|---|
| **A — inside type approval** | Art. 2(2) narrow path; no separate conformity assessment | ADAS, ADS, event-data recorders, GSR driver monitoring |
| **B — outside type approval** | Full AI Act obligations, general timeline | Cockpit/voice assistants, dealer & CRM AI, manufacturing quality AI, HR and marketing AI |

**How to wire it, using only repos this KB has licence-verified:**

1. **Enumerate the client's automotive AI systems.** Seed the taxonomy from
   [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification)
   (**MPL-2.0**, 455★) for in-vehicle signal scope, and from the client's own type-approval dossier for
   what is already a declared safety component.
2. **Place each system in column A or B, and record the reason.** This is the billable judgement. The
   output is a table with a per-system rationale, not a RAG status.
3. **For column A, build the evidence trace.** Use the assurance-as-code layer —
   [lieubk/automotive-safety-security-assurance-kit](https://github.com/lieubk/automotive-safety-security-assurance-kit)
   (**MIT**) and the `automotive-skills-suite` builder/reviewer pairs (**MIT**, 2,907★) in
   `repos/foundations.md` **Layer D** — to generate the ISO 26262 / 21434 / 21448 artefacts that the
   delegated-act route will ask for, and map **UNECE R157 transition-demand design → the human-oversight
   requirement** (the mapping already recorded under `### EMEA`).
4. **For column B, run the ordinary high-risk workflow.** No automotive relief applies; these are
   general-purpose AI systems that happen to belong to a carmaker.
5. **Ship the boundary table as the artefact**, with every placement cited to Art. 2(2), Annex I §B, or
   the absence of both.

**Why it sells, and why now:** ⚠️ **the date conflict is a feature of this engagement, not an obstacle to
it.** Each column's deadline follows from which column a system is in, so **the work can be scoped,
priced and delivered while the Digital Omnibus timing is still contested** — and the EC's own
**Apply AI Strategy** consultation is explicitly collecting *"barriers to AI adoption and practical
challenges in implementing the AI Act"*, which is this deliverable described by the regulator.
**Proving a system sits in column A reduces the client's obligations**, which is the rare compliance
engagement that subtracts work — and it is argued from statutory text rather than from a forecast.

---

## P21 🆕 — Colombia-first ADS deployment, Brazil-first AV governance (LATAM, and it reverses the usual order)

**Region: LATAM.** Five passes of this KB treated LATAM as a regulatory blank and defaulted every
conversation to Brazil. **One measured fact reverses that for one of the two work types** — see
`intel/trends.md` **N15**.

**The asymmetry:** **Colombia already regulates the circulation of automated driving systems up to SAE
Level 3** (CMS, *Automotive Outlook 2026*) but has **no AI bill and is not debating one federally**.
**Brazil has the inverse**: no operating ADS rule, but **Bill 2,338/2023** would classify AVs as
**high-risk AI systems** with **risk-management, transparency, cybersecurity and human-supervision**
duties.

**So run two different plays, and do not mix them up:**

**Play A — deployment/homologation, in Colombia.** Something is already permitted, so the engagement is
to operate inside it: an L3-bounded ODD definition, the evidence pack for it, and the vehicle-side stack.
Wire [commaai/openpilot](https://github.com/commaai/openpilot) (**MIT**, 64,192★) or
[autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot) (**Apache-2.0**) as
the L2/L3 base per **P11**, with `esmini` (**MPL-2.0**, 954★) +
[carla-simulator/scenario_runner](https://github.com/carla-simulator/scenario_runner) (**MIT**, 687★)
driving the scenario regression factory of **P1** to produce ODD-bounded evidence.

**Play B — governance, in Brazil.** Bill 2,338 **names its own four work packages**, so build to them
directly: risk management, transparency, cybersecurity, human supervision. Use the **P14** assurance
artefact factory (`automotive-skills-suite`, **MIT**) to emit the four as versioned artefacts with named
owners, and keep **LGPD** as the binding constraint today (per **P5**) rather than the un-passed AI bill.

**Sequencing advice that follows from the asymmetry:** **a client wanting to *drive* something in LATAM
should be pointed at Colombia; a client wanting to *govern* AVs across LATAM should be anchored in
Brazil.** Pitching Brazilian deployment or Colombian AI governance is pitching into the half of each
regime that does not exist.

⚠️ **Two hard caveats before this is used commercially.** **(1) CMS names no Colombian decree or
resolution**, the analysis dates to ~March 2026, and no primary Colombian source resolved from this
environment — **confirm the instrument at the Ministerio de Transporte / Diario Oficial first.**
**(2) Baker McKenzie: no Latin American country has a fully mature, harmonised AI regime**, so neither
play should be sold as compliance with a settled framework. Supply-side reality is unchanged:
**zero LATAM-origin automotive repos across six consecutive passes** (`intel/market.md` → `### LATAM`),
so the engineering is imported and the **regulatory and integration work is the local value** — which
matches the buyer's own stated problem (**KPMG**: the obstacle is integrating data across fragmented
systems and supply-chain players).

---

## P22 🆕 — VDA-5-qualified plant-floor inspection (every region; the ROI argument is rework-vs-scrap)

**Regions: Global**, with a different unblocker per region (`intel/market.md` → Opportunities by region).
**This is the first pattern in this file that is not about vehicles.** It is about the plant that builds
them, which is where the non-AV automotive money is and the only automotive layer with world-scale
installed capacity in **every** region including LATAM.

**Why it is now buildable:** `repos/foundations.md` **Layer G** — a live, permissive anchor exists.

### The stack

| Layer | Repo / artefact | Licence | Role |
|---|---|---|---|
| Detection core | [`open-edge-platform/anomalib`](https://github.com/open-edge-platform/anomalib) | **Apache-2.0** (byte-read, 11,357 b) | 20+ algorithms (PatchCore, PaDiM, EfficientAD). **Choose the algorithm on the client's own images, not on a paper's table** |
| Edge runtime | OpenVINO export path, built into `anomalib` | Apache-2.0 | On-line inference on plant hardware; no cloud round-trip on the line |
| Signal plumbing | [`nanomq/nanomq`](https://github.com/nanomq/nanomq) (**MIT**, 2,666★) | MIT | MQTT broker between line cameras/PLCs and the detector — already in this KB's Layer A |
| Prior art only | [`sundyCoder/DEye`](https://github.com/sundyCoder/DEye), [`awslabs/sagemaker-defect-detection`](https://github.com/awslabs/sagemaker-defect-detection) | Apache-2.0 | **Dormant (2023 / 2022). Cite, do not build on** |
| Assurance output | [`jherrodthomas/automotive-skills-suite`](https://github.com/jherrodthomas/automotive-skills-suite) (**MIT**, 2,907★) | MIT | Already covers **AIAG-VDA**; the generator for the qualification pack in step 3 |

### Wiring

1. **Train on the client's line, never on the benchmark.** 🔴 **`anomalib` is Apache-2.0; MVTec AD is
   CC BY-NC-SA 4.0 — non-commercial** (`intel/trends.md` **N17**). Use MVTec AD **only** to shortlist an
   algorithm internally. **Shipping MVTec-trained weights, or quoting an MVTec score in the proposal, is
   commercial use of a non-commercial dataset** — and the proposal is where it actually happens, because
   the benchmark table is the first thing anyone copies.
2. **Anomaly detection first, classification later.** The plant has thousands of good parts and almost no
   labelled defects. Unsupervised/one-class is the only architecture that fits the data the client
   actually has, which is why this layer is built the way it is. **Defect *classification* is a phase-2
   upsell after enough true positives have accumulated.**
3. 🟢 **Make VDA QMC Volume 5 Part 3 qualification the deliverable, not accuracy.** Audi's AI spot-weld
   inspection **qualified as an inspection tool under VDA 5 Part 3** (optical sensors / image
   processing) — `intel/market.md` → EMEA. **Audit acceptance, not F1, is what lets the system actually
   gate parts.** Deliver a measurement-capability pack: repeatability/reproducibility on the optical
   system, decision thresholds, drift monitoring, and the human-adjudication path. **This is the step a
   generic CV vendor cannot do and it is the reason the engagement is worth automotive rates.**
4. **Price it on rework-versus-scrap.** The lever a plant controller already tracks is whether a
   defective part **can be reworked instead of scrapped** (`intel/market.md` → LATAM). **Quote
   cash-per-part recovered, not detection accuracy** — accuracy is a number the client cannot bank.
5. **Keep the inspector in the loop and say so.** Plants face a **shortage of certified NDT inspectors
   and experienced quality technicians**; the framing that lands is **extending scarce certified
   talent**. Route uncertain parts to human review rather than auto-passing them — which is also what
   step 3's audit pack requires. **Never pitch this as replacing operators**; in Mexico specifically the
   automation argument has already shifted from labour savings to **process stability**.
6. **Regional entry point — same stack, different first conversation:**
   - **NA:** industrialise a pilot that already exists (42% already use AI in quality, ~half still
     self-report "awareness-stage" digitalisation). Frame as **tariff-era margin defence**.
   - **EMEA:** lead with step 3. The qualification *is* the product.
   - **APAC:** robot density is already world-leading; sell **inspection judgement** on top of arms that
     are installed.
   - **ASEAN:** time it to the **subsidy withdrawal** (Indonesia's EEAI ends **31 Dec 2026**) — that is
     when cost-per-unit work gets funded.
   - **LATAM:** a **retrofit pilot on an installed Bajío line**; **89% of Mexico's H1-2026 FDI is
     reinvestment into existing plants**, so the budget owner is the plant, not a site-selection team.

**Why it sells:** it needs **no autonomy claim, no homologation, and no vehicle** — so it closes in
quarters rather than years, and it is the only pattern in this file that is **equally deliverable in all
five regions**. The entire regional difference sits in the evidence-and-economics wrapper, not the model
— the **second** independent instance of the *"one artefact factory, N regional buyers"* shape this KB
first recorded as **N9**, which is what makes that shape structural rather than coincidental.

🔴 **Honest limits.** No measured AI-adoption rate exists for any LATAM country in this KB (investment
flows and labour-market facts only). The VW "99.7% accuracy" figure is vendor-adjacent. Market size for
this sub-segment disagrees **4×** ($829M vs $3.26B for 2026) — **quote the VDA gate and the scrap
economics, never the market size.**

---

## P23 🆕 — The fully-permissive UDS diagnostics bench (every region; the licence story is clean end to end)

**Why this pattern is new:** this KB has carried diagnostics patterns before (**P10** on a published MCP
contract, **P12** for J1939 freight), but both had to route around the fact that the *protocol toolchain*
underneath was unverified. The fourth pass found it, byte-read it, and **it is permissive nearly
throughout** (`repos/foundations.md` → **Layer H**). This is the pattern where *nothing in the stack
needs a legal conversation* — which is itself the sellable property.

**The stack, with grants attached:**

| Role | Component | Grant (byte-read 2026-11-21) |
|---|---|---|
| UDS protocol, bench side | [pylessard/python-udsoncan](https://github.com/pylessard/python-udsoncan) | **MIT**, 1,074 b |
| Protocol constants, edge side | [oxibus/automotive_diag](https://github.com/oxibus/automotive_diag) (UDS, KWP2000, OBD-II, DoIP) | **MIT**, 1,139 b |
| ECU bench / HIL / DoIP+LIN | [ecubus/EcuBus-Pro](https://github.com/ecubus/EcuBus-Pro) | ⚠️ **Apache-2.0 in `package.json` only — no `LICENSE` file** |
| Bus triage UI | [Chanchaldhiman/CANviz](https://github.com/Chanchaldhiman/CANviz) | **MIT**, 1,076 b |
| Log ingest | [COVESA/dlt-viewer](https://github.com/COVESA/dlt-viewer) | **MPL-2.0** (file-level copyleft) |
| Technician app surface | [surendranb/CarDash](https://github.com/surendranb/CarDash) (Android) / [kkonteh97/SwiftOBD2](https://github.com/kkonteh97/SwiftOBD2) (iOS) | **MIT** / **MIT** |

**Wiring.** `automotive_diag` supplies the ISO-14229/14230/9141/13400 enums to a Rust edge collector on
the vehicle; `python-udsoncan` drives the same services from the bench, so **one protocol vocabulary
spans edge and bench**. `EcuBus-Pro` replaces a CANoe seat for DoIP/LIN/HIL scripting (TypeScript, not
CAPL). Session logs land as DLT and are read with `dlt-viewer`. The **agent sits above
`python-udsoncan`, never on the bus**: it proposes a service call, a deterministic allow-list executes
it, and `CarDash`/`SwiftOBD2` is the technician surface. Reuse **P10**'s MCP contract for the interface
and **P12**'s technician confirmation gate unchanged — an LLM must never emit a raw UDS write.

**Two things to put in the SOW, both discovered this pass:**
1. 🔴 **`EcuBus-Pro`'s grant is a `package.json` field with no licence text in the tree.** Probed five
   filenames on two branches: all 404. **Open a PR or an issue asking for a `LICENSE` file as task
   zero** — it is a ten-minute ask that converts the most valuable tool in the stack from
   "evaluation-only" to "deliverable-safe", and the answer is also a maintainer-responsiveness signal.
2. 🔴 **Licence-check the dev dependencies, not just the shipped artefact.** `Automotive-AI` is MIT and
   its README sends you to `Ircama/ELM327-emulator`, which is **CC-BY-NC** — non-commercial, so the
   documented no-car test path is unusable in a paid engagement. **Substitute
   [the-can-opener/simple-elm](https://github.com/the-can-opener/simple-elm) (MIT) or real ELM327
   hardware**, and add a dev-dependency licence scan to the gate in **P13**.

**Sell it as:** a diagnostics capability with a **complete, byte-read provenance table** (the P13
artefact) delivered alongside the code. The table is the differentiator — most competitors cannot
produce one, and this KB can now generate it from Layer H in an afternoon.

---

## P24 🆕 — Privacy-first consumer vehicle agent: local ledger, LLM on demand (LGPD / GDPR)

**The pattern exists as working MIT code, which is the whole point.**
[surendranb/CarDash](https://github.com/surendranb/CarDash) (**MIT**, 1,079 b byte-read, 61★, pushed
2026-08-03) implements it: an Android/Kotlin + Jetpack Compose OBD-II dashboard holding a **persistent
local vehicle-health ledger in Room/SQLite**, with **Google Gemini invoked only on demand** as an
assistant. Its README states the posture plainly — *"No Account Required"*, *"No Data Collection"*,
*"No Analytics"*, *"No Advertisements"*, *"100% Local Storage … Your vehicle data belongs to you alone."*

**Distinct from P5**, which is LGPD-compliant *fleet* telematics (an operator processing driver data for
its own purposes). This is the **consumer-owned-vehicle** case, where the data subject is the buyer.

**Why the architecture is the compliance argument.** Under **LGPD** and **GDPR**, most of the consent,
retention, cross-border-transfer and DSAR surface is created by *the telemetry leaving the device*.
Keep the ledger local and that surface largely does not arise; only the on-demand inference call does,
and it carries a single trip's context rather than a history. 🟢 **The reviewable claim becomes "by
default, nothing leaves the vehicle" — demonstrable in code, not asserted in a DPIA.**

**Wiring for a client build.** Fork the `CarDash` shape, not the app: (1) local Room/SQLite ledger as
system of record; (2) **on-device inference first** via
[OpenSparX/MasterAgent](https://github.com/OpenSparX/MasterAgent) (Apache-2.0, *"zero cloud
dependency"*, sub-100 ms on Qualcomm NPU) so the common path never leaves the device at all;
(3) cloud LLM as an **explicit, per-invocation, user-initiated escalation** — never a background sync;
(4) [kkonteh97/SwiftOBD2](https://github.com/kkonteh97/SwiftOBD2) (MIT) for the iOS half;
(5) the technician/service escalation path reuses **P23**'s allow-list — a consumer app must never
write to the bus.

**Where it sells.** **North America:** Deloitte's 2026 consumer study finds buyers wanting advanced
features while **privacy concerns loom large** and resisting paying extra — this answers the objection
that kills the upsell. **LATAM:** it removes most of the LGPD consent surface before legal review opens.
**EMEA:** it is the cleanest GDPR data-minimisation story available for a connected feature.
🟢 **And because it is MIT, the client can be shown the pattern as running code in the first workshop.**

---

## P25 🆕 — ARXML as data: programmatic AUTOSAR configuration with a review gate

**The gap this closes.** **P14** industrialises the *assurance* artefacts (ISO 26262 / 21434 / 21448 /
ASPICE) out of
[jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite)
(**MIT**, 76 builder + 76 reviewer skill pairs — the README now headlines **152 installable skills**).
But the suite's **ARXML / DBC / LDF / K-Matrix** skills emit `.xlsx` deliverables, and ARXML is the
format an AUTOSAR toolchain actually consumes. **Nothing in this KB previously connected the two.**
[cogu/autosar](https://github.com/cogu/autosar) (**MIT**, 1,088 b byte-read, 503★, pushed 2026-10-16)
is the missing link: Python modules that **read and write AUTOSAR XML**.

**Wiring.**
1. The suite's communication-matrix skill produces the K-Matrix / signal mapping as reviewed `.xlsx` —
   the human-auditable source of truth, with its paired **reviewer skill** as the confirmation step.
2. `cogu/autosar` **generates ARXML from that sheet**, deterministically. The sheet is the input; the
   ARXML is a build output, not a hand-edited artefact.
3. **The gate that makes this sellable:** `cogu/autosar` also *parses* ARXML, so the pipeline runs in
   reverse to **diff generated ARXML against what the OEM's toolchain actually returns.** A signal that
   drifted in integration shows up as a diff, not as a bus fault three months later.
4. Model-level traceability upstream via [de4sdv/DE4SDV](https://github.com/de4sdv/DE4SDV)
   (Apache-2.0, **SysML v2**, Layer D), so a requirement reaches a signal definition by a traced path.
5. Runtime side: [COVESA/vsomeip](https://github.com/COVESA/vsomeip) (**MPL-2.0**) for SOME/IP service
   deployment and `dlt-viewer` for the logs. ⚠️ **MPL-2.0 is file-level copyleft — modified `vsomeip`
   files stay MPL; linking proprietary code alongside is fine. Respect the file boundary in the build.**

**The deliverable is the diff, not the ARXML.** Any Tier-1 can hand-produce ARXML. **What they cannot
cheaply produce is continuous evidence that the deployed configuration still matches the reviewed
communication matrix** — that is the billable artefact, it recurs every integration cycle, and it is
built entirely from MIT + Apache + MPL parts.

⚠️ **Scope honestly:** `cogu/autosar` is an ARXML *library*, not an AUTOSAR authoring tool. It will not
replace DaVinci or EB tresos. **Position it as the automation and verification layer beside the
client's existing toolchain** — which is also why it is adoptable without displacing a vendor.

---

# 🆕 Added 2026-11-24

> Five patterns. **P26** is the one to read first: it is the pattern the 2026-11-24 supply findings most
> directly enable, and it changes an ISO 26262 engagement from assertion to pipeline.

## P26 🆕 — Compliance as CI output: MISRA/AUTOSAR evidence that regenerates on every commit

**The problem.** A client's ISO 26262 coding-standard compliance is today an **assertion** — a report
produced periodically by a paid static analyser, stale the moment it is written, and re-bought every
audit cycle. **P14** generates the *documents* via agent skills but never checks the *code*.

**What's new that makes this buildable:** a permissive MISRA/AUTOSAR checker maintained by GitHub.

**The stack, all byte-read permissive:**

| Role | Component | Grant |
|---|---|---|
| **Standard checking** | [github/codeql-coding-standards](https://github.com/github/codeql-coding-standards) — MISRA C/C++ **and AUTOSAR C++14** as CodeQL queries, 235★ | **MIT** |
| **MISRA C second opinion** | [WinterLabsHQ/maisha](https://github.com/WinterLabsHQ/maisha) — MISRA C / CERT C / BARR-C, 8★ ⚠️ young | **MIT** |
| **Requirement↔code↔test traceability** | [useblocks/sphinx-needs](https://github.com/useblocks/sphinx-needs) — 329★ | **MIT** |
| **Doxygen-native alternative** | [QuantumLeaps/spexygen](https://github.com/QuantumLeaps/spexygen) — 43★ | **MIT** |
| **Document generation** | `jherrodthomas/automotive-skills-suite` (76 builder/reviewer pairs) — **P14** | MIT |

**How to wire it:**

1. **Run CodeQL's coding-standards pack in the client's CI** against the ECU codebase. Output: a
   per-rule, per-file deviation set — machine-readable, regenerated per commit.
2. **Model requirements as `sphinx-needs` objects** in the repo. Each requirement gets an ID; each
   links to the code symbols implementing it and the tests covering it.
3. **Join the two.** A deviation now resolves to *which requirement it endangers*, which is the
   question an assessor actually asks — not "how many MISRA violations" but "which safety requirement
   is unevidenced."
4. **Hand the join to the P14 skill pair** to draft the deviation justification and the safety-case
   fragment. **A named human engineer signs each one** — the P14 rule is unchanged and non-negotiable.
5. **Publish the traceability matrix as a build artefact.** It regenerates; it does not get re-bought.

🔴 **The boundary you must state in the SOW, because it is where this pattern can mislead a client:**
**CodeQL is not a qualified tool under ISO 26262-8.** A qualified analyser's output is admissible to an
assessor on the strength of its qualification; CodeQL's output is **engineering evidence that still
needs a tool-qualification argument**, or confirmation by a qualified tool at the gate. **Sell this as
continuous evidence generation that collapses the cost of the qualified run — never as a replacement for
it.** Promising otherwise is the one way this pattern fails an audit (**N21**).

**Regions:** every region. **Strongest in EMEA**, where it feeds the **P20** duty map directly (an
automated MISRA/AUTOSAR evidence stream is exactly the "already discharged by existing evidence"
argument CLEPA makes), and in **APAC**, where GB 44721-2026's dated effect makes a regenerating
evidence pipeline worth more than a one-off report.

## P27 🆕 — Plant-floor asset-ops agent, bought as a harness

**The problem.** Plant-floor AI pilots stall because nobody can say whether the agent is *good*. **P22**
builds VDA-5-qualified inspection; it does not evaluate an agent that *acts* on inspection output.

**The stack:**

| Role | Component | Grant |
|---|---|---|
| **Agent harness + benchmark** | [IBM/AssetOpsBench](https://github.com/IBM/AssetOpsBench) — Industry 4.0 agent orchestration **and evaluation**, 2,483★ | **Apache-2.0** |
| **Vision / anomaly detection** | `open-edge-platform/anomalib` — 20+ algorithms, OpenVINO export, 6,414★ | Apache-2.0 |
| **Condition-monitoring tool surface** | [LGDiMaggio/predictive-maintenance-mcp](https://github.com/LGDiMaggio/predictive-maintenance-mcp) — MCP server, 118★ | **MIT** |
| **Datasets** | [kokikwbt/predictive-maintenance](https://github.com/kokikwbt/predictive-maintenance) — 177★ | **MIT** |

**How to wire it:** expose the client's historian, work-order system and `anomalib` inference endpoint
as **MCP tools** (the `predictive-maintenance-mcp` server is the reference shape). Run the agent inside
**AssetOpsBench**'s orchestration so that every proposed action — raise a work order, flag a batch, stop
a line — is **scored against the benchmark before it is wired to anything that acts.** Ship the
evaluation report as the pilot's deliverable, not a demo.

⚠️ **Two warnings.** First, **the line-stop action must be confirmation-gated** — the **P16** rule
applies on the plant floor exactly as in the cockpit: the agent's reasoning must not reach the actuator.
Second, **the dataset grant is a separate axis** (**N17**): check the licence of any benchmark data
before it touches a client deliverable.

**Regions:** **every region, and this is the one pattern that is equally sellable in all five** —
manufacturing is where the non-AV automotive money is, and LATAM has the installed base without the
regulatory overhead.

## P28 🆕 — Permissive EV battery estimator, simulator-trained

**The problem.** A client wants SOC/SOH/RUL estimation. The ML layer is 🟡 an **unmaintained long tail**
— 98 permissive repositories, none maintained (**N19**) — so there is nothing to adopt. But the
*expensive* parts, the physics and the embedded platform, are free.

**The stack:**

| Role | Component | Grant |
|---|---|---|
| **Physics simulator (training-data generator)** | [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) — DFN/P2D, SPM, SPMe, 1,742★ | **BSD-3-Clause** |
| **Embedded BMS platform** | [foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2) — Fraunhofer IISB, hw+sw, 512★ | **BSD-3** (sw) + CC-BY-4.0 (docs) |
| **Pack protocol corpus (brownfield)** | [patman15/BMS_BLE-HA](https://github.com/patman15/BMS_BLE-HA) ~20 vendors, 380★ · [fl4p/batmon-ha](https://github.com/fl4p/batmon-ha) 536★ | Apache-2.0 · MIT |
| **EV PID maps / field telemetry** | [nickn17/evDash](https://github.com/nickn17/evDash) — Hyundai/Kia/Renault EV, 186★ | **MIT** |
| **Model selection reference** | [FrankSuperG/electrochemical-battery-model-atlas](https://github.com/FrankSuperG/electrochemical-battery-model-atlas) | CC-BY-4.0 ⚠️ docs grant |

**How to wire it:**

1. **Parameterise a PyBaMM cell model** to the client's chemistry and form factor.
2. **Sweep it** — temperature, C-rate, depth-of-discharge, ageing — to synthesise a labelled degradation
   corpus. *This is the step that replaces the field data the client does not have, and it is the
   reason the long-tail gap is survivable.*
3. **Fit the estimator** on synthetic data; **calibrate on whatever real cycling data exists** (field
   data via `evDash`-style OBD/CAN logging, or the pack's own BMS via the protocol corpora).
4. **Deploy either greenfield on foxBMS** (BSD-3, so the estimator ships inside the BMS firmware) **or
   brownfield as a read-only estimator** alongside the incumbent BMS using the vendor protocol corpus.
5. **Validate against held-out real cycles, never against the simulator.** A simulator-trained
   estimator validated on simulator output measures nothing.

⚠️ **Quote this as a build, not an integration.** The simulator and platform are free and mature; the
estimator is bespoke work. **Say the split in the proposal** — it is the difference between a credible
estimate and a surprised client.

**Regions:** **EMEA first** — both anchors are EMEA-origin (Fraunhofer IISB; PyBaMM's community is
UK-centred), which answers a sovereignty question before it is asked. **APAC** second, where the
battery supply chain is.

## P29 🆕 — C-ITS message-layer deliverable, with the copyleft boundary drawn on purpose

**The problem.** This KB told you three days ago that all V2X work needs legal review in the SOW. That
was wrong (**`agents/top.md` W1**) and it was over-pricing a clean deliverable.

**The permissive core:**

| Role | Component | Grant |
|---|---|---|
| **ETSI ITS message encode/decode (CAM, DENM, CPM, VAM)** | [ika-rwth-aachen/etsi_its_messages](https://github.com/ika-rwth-aachen/etsi_its_messages) — ROS 2, RWTH Aachen **ika**, 83★ | **MIT** |
| **Cooperative-perception validation data** | [VjiaLi/V2U4Real](https://github.com/VjiaLi/V2U4Real) — CVPR 2026, vehicle-to-UAV, 75★ | **MIT** |
| **Standards-conformance agent surface** | [Nemeson/C-ITS-Expert](https://github.com/Nemeson/C-ITS-Expert) — validator, CLI + MCP, ⚠️ 1★ | **MIT** |
| **Transport** | `nanomq/nanomq` — MQTT for edge/SDV, 2,667★ *(held)* | MIT |

**How to wire it:** build the client's **message handling, validation and cooperative-perception fusion**
on `etsi_its_messages` inside ROS 2, transport over `nanomq`, validate against `V2U4Real`, and use
`C-ITS-Expert`'s validator **as a design reference for conformance checks you implement yourself** (1★
— do not take it as a dependency).

🔴 **Draw the boundary explicitly in the SOW, and put it in the architecture diagram:**

- ✅ **Message, validation, fusion, transport — MIT/permissive.** No legal review. Quote as
  build-on-open-source.
- ⛔ **Protocol stack — `vanetza` is CC-BY-NC.** Non-commercial. **Not a review item, a prohibition.**
  If the client needs a full ETSI stack, it is a commercial licence or a clean-room implementation, and
  that is a different project with a different price.
- ⚠️ **Simulation — `artery`, `veins`, `VaN3Twin` GPL-2.0; `mosaic` EPL-2.0.** Copyleft, but these are
  **tools, not shipped product**. Internal validation use is normally fine; **shipping or hosting a
  derivative is not.** This is the only part that needs legal review, and it is the cheap part.

**Regions:** **EMEA first** — ETSI C-ITS is the European standard and the anchor is a German
institute's, so the whole permissive core is EMEA-authored. Useful in **APAC** where China's V2X
deployment is large, with the caveat that Chinese C-V2X message sets differ from ETSI's.

## P30 🆕 — Licence remediation as a LATAM entry engagement

**The problem, measured.** **95 of the first 100 Hispanophone `automotriz` repositories carry no licence
file at all** (**N20**). No licence means **all rights reserved** — legally *less* usable than GPL. The
same statistic almost certainly describes a LATAM client's **internal** repositories, because it
describes the regional development culture, not just its public output.

**Why this is the right first engagement in the region:** it needs no regulatory trigger (LATAM has no
dated AI obligation — see `intel/market.md` → LATAM), it is cheap, it is fast, and it produces a finding
the client cannot dismiss: *their own code cannot be lawfully reused inside their own group.*

**The stack — the method is already built as P13, which this reuses rather than reinventing:**

| Step | Instrument | Note |
|---|---|---|
| **1. Enumerate** | `gh api -X GET search/repositories` + the client's own forges | 🔴 **Query in Spanish and Portuguese.** English-only enumeration is what hid 2,458 repositories from this KB for six passes. |
| **2. Liveness** | `git ls-remote --symref` | Returns the **default branch**, which step 3 needs |
| **3. Byte-read the grant** | `raw.githubusercontent.com/<o>/<r>/<branch>/<file>` | Probe `LICENSE`, `LICENSE.md`, `LICENSE.txt`, **`LICENCE`**, `COPYING`, **`LICENSE-MIT`**. ⚠️ **The British spelling and the Rust convention are both real and both produce false "no licence" verdicts.** |
| **4. Classify** | **none / permissive / weak copyleft / strong copyleft / non-commercial / dual-per-file** | ⚠️ Match **LESSER first** — LGPL's own text contains the string "GNU GENERAL PUBLIC LICENSE". ⚠️ A metadata-only grant (`package.json` with no LICENSE file) is **"declared", not "byte-read"** |
| **5. Remediate** | Add grants with author consent; quarantine what cannot be cleared | The deliverable |

**The deliverable:** a per-repository grant register, a remediation plan, and a **permissive baseline
policy** for new work. **Then the diligence relationship is in place before the AV/ADAS conversation
starts** — which, given Brazil's PL 2338/2023 will not be in force before 2027–2029, is the realistic
sequence.

⚠️ **Honest limit:** `gh api users/{login}` is **403** in this environment, so **author
location/affiliation cannot be verified programmatically here**. Origin is inferred from language and
institution. For a real engagement the client supplies the authorship facts — do not infer them in a
deliverable.

**Regions:** **LATAM** primarily. The *method* is global (**P13**), but the 95%-unlicensed statistic is
what makes it a door-opener specifically here.

---

## P31 🆕 — Charging conformance-and-evidence factory (NA + EMEA)

**Why this is the first recipe in the plane.** The regulation names protocol versions and a numeric uptime
target (**N29**), so the deliverable is not firmware — it is **a reproducible evidence file** that a named
duty is met. That is quotable as fixed scope.

**The duties this discharges.** 23 CFR 680.108 (**OCPI 2.2.1** network-to-network), 23 CFR 680.116
(**>97% average annual uptime** per port), California CEC (**OCPP 2.0.1** reporting for ports installed
on/after 2026-09-28), AFIR (**ISO 15118-20** by 2027-01-01, contested — scope against the duty, not the date).

**Wiring — all Apache-2.0, all byte-read (see `repos/foundations.md`):**

1. **Station side** — `EVerest/everest-core` (Apache-2.0, 11,356 B). The modular runtime. *Note its star
   count is unavailable: `search/repositories` 422s on this slug. Do not let that read as "small".*
2. **ISO 15118 -2/-20/-8** — `ecog-io/iso15118` (Apache-2.0, 250★) and SLAC via `ecog-io/pyslac`
   (Apache-2.0, 56★) or `EVerest/libslac` (Apache-2.0, 19★). **-20 is the piece the EMEA 2027 duty turns on.**
3. **Back office** — `citrineos/citrineos-core` (Apache-2.0, 311★), OCPP 2.0.1-native, LF Energy governed.
4. **Roaming duty** — `citrineos/citrineos-ocpi` (Apache-2.0, 23★). Small repo, but it is the one that
   maps onto 680.108.
5. **Schema gate in CI** — `solidstudiosh/ocpi-schema` (Apache-2.0, 20★) generates JSON-Schema for
   OCPI 2.1.1+. Fail the build on a non-conforming payload; the CI log *is* the evidence.
6. **Fleet you do not own** — `SAP/e-mobility-charging-stations-simulator` (Apache-2.0, 231★) and
   `monta-app/ocpp-emulator` (Apache-2.0, 182★) to generate load and uptime series at scale.
7. **Wire-level proof** — read the V2G exchange with `Sevenstax/FreeV2G` (**MIT**, 1,181 B — the API hides
   this grant). ⚠️ **Do not ship the Wireshark dissectors in the product**: `dsV2Gshark`'s `Wireshark/`
   directory is **GPL-2.0** and `ChargePoint/wireshark-v2g` resolves to **LGPL-3.0** via `openv2g`. Use
   them as **engineers' desk tools**, outside the deliverable boundary.

**Explicitly excluded from the fork.** `steve-community/steve` (GPL-3.0, 1,154★) and
`dallmann-consulting/OCPP.Core` (GPL-3.0, 304★). If a client already operates SteVe, integrate it
**across a process boundary** and do not derive from it.

**Deliverable.** A signed evidence pack: protocol-version conformance matrix, OCPI schema CI run,
simulated-fleet uptime series against the 97% line, and a duty→artefact mapping table. **Not** a charger.

**Stated assumption.** AFIR enforcement is per member state and this pass found **no national penalty
amounts and no 2026 enforcement cases**; price the evidence pack on the duty text, not on an expected fine.

---

## P32 🆕 — The operator-side charging agent (build, because it does not exist)

**This recipe exists because of a measurement, not a hunch.** `charging station agent license:apache-2.0`
returns **0**. The nine real MCP servers in this plane are all **driver-side**, median 1★ (**N24**). There
is nothing to compose on the operator side — so this is a build, on top of a protocol layer that is
already permissive and already solid.

**Wiring:**

1. **Device abstraction** — `evcc-io/evcc` (**MIT**, 7,654★). The single most valuable artefact in the
   plane for this purpose: it already normalises wallboxes, inverters, meters and vehicles across vendors.
   Do not rebuild this.
2. **Protocol spine** — `citrineos/citrineos-core` (Apache-2.0) for OCPP 2.0.1, or a language-matched
   library: `mobilityhouse/ocpp` (MIT, 1,052★, Python), `lorenzodonini/ocpp-go` (MIT, 376★, Go),
   `ChargeTimeEU/Java-OCA-OCPP` (MIT, 380★, Java), `matth-x/MicroOcpp` (MIT, 547★, embedded).
   ⚠️ `c-jimenez/open-ocpp` is **LGPL-2.1 on branch `develop`** — dynamic linking only.
3. **The decision core is NOT a language model.** Setpoints come from the optimization tier:
   `StavrosOrf/EV2Gym` (MIT, 250★) for the V2G/large-scale environment, `StavrosOrf/DT4EVs` (MIT, 23★)
   for offline RL, `StavrosOrf/EV-GNN` (MIT, 34★) for scaling, `TUMFTM/REVOL-E-TION` (Apache-2.0, 17★)
   for site-level energy optimization. **The model never chooses a current or a price**; it explains,
   drafts and routes. This follows the KB's standing rule that every credible automotive agent design has
   a human gate — here the gate is on **anything that moves power or money**.
4. **Agent surface** — model the MCP tool boundary on the nine byte-read-MIT driver-side servers
   (`javierojan/askacharge-mcp` is the only one that *operates* chargers rather than reading them).
   Treat them as **interface references, not dependencies** — single-author, median 1★.
5. **Test harness** — `shiv3/ocpp-cp-simulator` (Apache-2.0, 48★), written for exactly this: testing AI
   agents against OCPP. Build the eval before the agent.

**Hard exclusion.** `nader0913/ocpp-rag` (48★) is the most-starred OCPP knowledge/RAG/MCP repo and is
**PolyForm Noncommercial 1.0.0** — the API reports `NOASSERTION`, so nothing warns you. If the client's
team has already vendored it, that is a remediation finding.

**Risk to state in the SOW.** Three of the four optimization repos have the **same single maintainer**.
Fork-and-own them at the start of the engagement; do not treat them as an upstream.

---

## P33 🆕 — Chile interoperability registration, as a LATAM entry engagement

**Why Chile and why now.** LATAM is usually the advisory-shaped region in this KB. In *this* plane it is
the opposite: Chile has a **named protocol mandate, a registration platform and a dated 2026 instructivo**
— the hardest fact pattern of the four regions (**see `intel/market.md` → LATAM**).

**The instruments.** Ley 21.305 empowers the Ministry of Energy to regulate charging interoperability.
**Reglamento de Interoperabilidad DS 12** (Diario Oficial, May 2023) establishes the platform and rules
that **private-access chargers may not be used to provide charging service, nor be registered**. SEC's
instructivo — **Resolución 27547 EXENTA** (Oct 2024), superseded by **Resolución Exenta N°41458** (2026) —
fixes how to register and integrate. **Pliego Técnico 15 requires the communication protocol to be
OCPP 1.6 or higher.**

**Wiring:**

1. **Protocol floor is 1.6, not 2.0.1** — so `ChargeTimeEU/Java-OCA-OCPP` (MIT, 380★),
   `mobilityhouse/ocpp` (MIT, 1,052★) or `lorenzodonini/ocpp-go` (MIT, 376★) all clear the bar.
   `citrineos/citrineos-core` (Apache-2.0, 311★) clears it too and leaves 2.0.1 headroom —
   **recommended** where the client expects to grow into California-style 2.0.1 reporting.
2. **The platform feed** — DS 12 requires current charge-point information: operating status, hours,
   payment means, tariffs and available connectors. That is an OCPP→registry adapter plus a
   status/tariff projection, not an AI problem. Build it deterministically.
3. **Scoping rule that cuts in the client's favour** — the **private-charger exclusion** bounds the
   estate that must be registered. Establish which of the client's sites are public-access *first*; it
   is usually the single biggest lever on project size.
4. **AI layer, where it earns its place** — tariff/status reconciliation across sites, and a Spanish-language
   operator assistant over the registry. ⚠️ Note the fleet-wide finding that Spanish-language repo supply
   is persistently near zero: **choose embeddings by the language of the operator's own data**, not by
   benchmark rank.

**Deliverable.** A registration dossier against Resolución Exenta N°41458 + the conforming data feed.
**Target context:** the national roadmap targets **≥6,500 public charge points** (BCN, July 2026).

**Declared gap, stated to the client up front.** For **Brazil**, this pass found **zero** charging
interoperability regulation across its search legs; Mexico's **CRE A/108/2024** reached us only through a
*Chilean* parliamentary document (secondary). Neither is a basis for a fixed-scope registration project
yet. **Chile is the only LATAM country in this plane with a quotable compliance deliverable today.**

---

## P34 🆕 — Battery-passport readiness on Tractus-X, with the 18 Feb 2027 date as the scope boundary (EMEA-first, global supply)

**The duty, stated precisely.** Art. 77 of **Reg. (EU) 2023/1542** requires a digital battery passport
from **18 February 2027** for **EV batteries, LMT batteries and industrial batteries above 2 kWh**. The
responsible party is **the economic operator that places the battery on the EU market or puts it into
service** — so a Mexican or Brazilian cell/pack supplier selling into an EU OEM is inside the scope of
its customer's duty even though the regulation does not bind it directly. Two facts bound the work
usefully: there is **no retroactivity** (a battery placed on the market before 18 Feb 2027 never needs a
passport), and the **initial 2027 content set is thin** — identification, type, model and key technical
characteristics, with delegated acts to expand it later. Commission guidance **v3.2** currently marks
certain information groups *not to be filled in* at launch, pending the Omnibus provisions.

**Why that shape is commercially attractive:** the deadline is hard, the first-wave data requirement is
small, and the expansion is guaranteed. That is a **phase-1 fixed-price, phase-2 retainer**.

**The stack — every row byte-read Apache-2.0 or MIT:**

| Layer | Repo | Licence |
|---|---|---|
| Dataspace connector | [`eclipse-tractusx/tractusx-edc`](https://github.com/eclipse-tractusx/tractusx-edc) | Apache-2.0 |
| Whole-stack install | [`eclipse-tractusx/tractus-x-umbrella`](https://github.com/eclipse-tractusx/tractus-x-umbrella) | Apache-2.0 |
| Passport app | [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass) | Apache-2.0 |
| Twin registry | [`eclipse-tractusx/sldt-digital-twin-registry`](https://github.com/eclipse-tractusx/sldt-digital-twin-registry) | Apache-2.0 |
| Semantic models | [`eclipse-tractusx/sldt-semantic-models`](https://github.com/eclipse-tractusx/sldt-semantic-models) | CC-BY-4.0 (non-code, house rule) |
| AAS runtime | [`eclipse-basyx/basyx-java-server-sdk`](https://github.com/eclipse-basyx/basyx-java-server-sdk) | MIT |
| Conformance proof | [`admin-shell-io/aas-test-engines`](https://github.com/admin-shell-io/aas-test-engines) | Apache-2.0 |
| Passport validation | [`artiso-ai/dppvalidator`](https://github.com/artiso-ai/dppvalidator) | MIT |
| Integration surface | [`tractusx-sdk`](https://github.com/eclipse-tractusx/tractusx-sdk) (PyPI) | Apache-2.0 |

**Wiring.**
1. `helm install` the **umbrella** chart → a working connector + registry + portal in one namespace. This
   is the demo environment; do not hand-assemble it.
2. Model the battery as an **AAS submodel** using `sldt-semantic-models` + `admin-shell-io/submodel-templates`.
   Register the twin in the **Digital Twin Registry**.
3. Expose it through `tractusx-edc` under a Catena-X policy; consume it in `digital-product-pass`.
4. **Gate the pipeline on `aas-test-engines` + `dppvalidator` in CI** — this is the P26 "compliance as CI
   output" principle applied to a passport: the client's evidence is a regenerated test report, not a
   consultant's memo.
5. The **state-of-health** field is where this stops being a data-modelling job: SoH must be computed and
   refreshed over life. Reuse Layer H (`foxBMS`, EV/battery modelling) from `repos/foundations.md` for the
   estimator and feed it in as a dynamic submodel property.

**Two risks to put in the SOW in writing.**
- `digital-product-pass` was **last pushed 2025-09-18**. Verify it against the current release train
  (`R26.06`-style) before committing to a fixed scope; budget an upgrade spike.
- **Do not build on `sovity/edc-ce`** (96★, the most obvious "community edition"). Its default grant is
  **Elastic License 2.0**, which forbids offering the software to third parties as a managed service — a
  direct breach for a Globant-hosted deployment. Use `tractusx-edc`. See `agents/top.md` **T1**.

---

## P35 🆕 — Supplier-onboarding agent: PDF datasheet → AAS submodel → dataspace (the only agent row in this plane with real leverage)

**The problem, in the client's words.** Tier-2 and Tier-3 suppliers hold their part data in **PDF
datasheets and spreadsheets**. Catena-X needs it as typed AAS submodels. Today that conversion is manual,
and it is the single largest cost line in every onboarding programme —
`industry-core-hub`'s own pitch is *"onboarding to first data exchange in days, not months,"* which is an
admission that months is the status quo.

**The stack:**

| Role | Repo | ★ | Licence |
|---|---|---|---|
| PDF → AAS extraction | [`eclipse-basyx/basyx-pdf-to-aas`](https://github.com/eclipse-basyx/basyx-pdf-to-aas) | 17 | ✅ MIT |
| AAS tool surface for the agent | [`SAP/aas-mcp-server`](https://github.com/SAP/aas-mcp-server) | 9 | ✅ Apache-2.0 |
| AAS API specs (required input) | [`admin-shell-io/aas-specs-api`](https://github.com/admin-shell-io/aas-specs-api) `v3.2.0` | — | 📄 CC-BY-4.0 |
| AAS backend | [`basyx-java-server-sdk`](https://github.com/eclipse-basyx/basyx-java-server-sdk) or [`FA³ST`](https://github.com/FraunhoferIOSB/FAAAST-Service) | 84 / 94 | ✅ MIT / Apache-2.0 |
| Orchestration into the dataspace | [`industry-core-hub`](https://github.com/eclipse-tractusx/industry-core-hub) + [`tractusx-sdk`](https://github.com/eclipse-tractusx/tractusx-sdk) | 26 / 15 | ✅ Apache-2.0 |
| Human review UI | [`basyx-aas-web-ui`](https://github.com/eclipse-basyx/basyx-aas-web-ui) | 35 | ✅ MIT |
| Docs retrieval for the build team | [`artamrj/tractusx-rag-mcp`](https://github.com/artamrj/tractusx-rag-mcp) | 1 | ✅ Apache-2.0 |

**Wiring.**
1. `pdf2aas.convert('datasheet.pdf', eclass_id, 'submodel.json')` — pypdfium2 preprocessing, **ECLASS**
   dictionary for the property vocabulary, `PropertyLLMSearch` extractor, Technical Data submodel
   generator. Swap its default OpenAI client for the engagement's model.
2. Build the **AAS MCP server** from the IDTA Part 2 specs at tag `v3.2.0` (bundle one file per API) and
   point it at the AAS backend. The agent now reads and writes twins **through a standard API**, not a
   bespoke integration.
3. **Mandatory human gate.** Extracted properties land in `basyx-aas-web-ui` for supplier sign-off before
   publication. An extraction error here propagates into every consumer in the dataspace — treat it like
   P10's technician gate, not like a chatbot.
4. Publish via `industry-core-hub`; assert conformance with `aas-test-engines` in CI.

**Why this is the defensible bit.** The platform is settled and free; **this conversion step is where the
margin is**, and the agent tier here has a median of 3★ (see **N32**) — there is nothing to buy. Scope it
per-supplier-per-part-family with a measured extraction-accuracy SLA, since `pdf-to-aas` gives a testable
output and `tractusx-rag-mcp` demonstrates the norm of publishing an eval (100 % Hit@8, 98 % faithfulness,
80 % correctness on 60 questions) — **hold your own extraction agent to a published number too.**

---

## P36 🆕 — Tractus-X Accelerator: a funded, dated entry route for SMEs (EMEA, and it is a genuine filing counter)

**The opportunity, with dates.** The **Tractus-X Accelerator** entered its implementation phase on
**1 September 2026** and runs **2026–2029**, funded by the **German Federal Ministry for Economic Affairs
and Energy (BMWE)**, with **ARENA2036, Catena-X Automotive Network, Fraunhofer ISST and IDSA** as
partners. Its explicit target is **SMEs and mid-caps in automotive and adjacent sectors (including machine
building) that are not yet active in Catena-X**, and **applications are due by the end of December 2026.**

**Why this matters more than a market-size figure.** This KB's standing complaint about EMEA is that the
AI Act gives **duties without a filing counter** — nothing with a date and a queue to join. The
Accelerator *is* that counter: a named programme, a named funder, a closing date **five weeks out**, and a
cohort of exactly the companies that need integration help and cannot staff it. Pair it with **N33**'s now-dated
AI Act timeline and EMEA has, for the first time in this KB, both a duty calendar and an entry queue.

**The deliverable Globant can quote this quarter:** a **two-week Catena-X readiness assessment** producing
(a) the client's data-sharing use case mapped to a named CX standard — `puris` demonstrates the
vocabulary: *CX-0118, CX-0120, CX-0121, CX-0122, CX-0145, CX-0146, CX-0018*; (b) a running **umbrella**
deployment as proof of technical feasibility; (c) the gap list between their PLM/ERP data and the required
AAS submodels — i.e. the P35 backlog, priced.

**Demo environment, cheapest legitimate route:**
[`awslabs/minimum-viable-dataspace-on-aws`](https://github.com/awslabs/minimum-viable-dataspace-on-aws)
(**MIT-0** — *no attribution condition at all*, 945 B) or
[`awslabs/dataspace-connector-on-aws`](https://github.com/awslabs/dataspace-connector-on-aws)
(Apache-2.0, pushed 2026-11-21). For a non-automotive mobility variant, the same protocol stack runs under
[`Mobility-Data-Space/mds-edc`](https://github.com/Mobility-Data-Space/mds-edc) (Apache-2.0).

**Honest limits.** Catena-X's own scale figures — *21 KITs and >40 certified services* — are **as of
12/2025** and come from a partner presentation; **no independent 2026 data on how many companies are
actively exchanging data was reachable this pass.** Quote the programme's dates (primary, specific) and the
repository counts (measured: 83 repos in `org:eclipse-tractusx`), **not** the ecosystem adoption claims.

---

## P37 🆕 — SOVD diagnostic-access gateway: one API over a mixed-age fleet, with the legal boundary enforced in code

**Who it is for.** An OEM, a Tier-1 with a service obligation, or an independent-aftermarket group that
needs diagnostic access across vehicles spanning legacy UDS ECUs and new SDV platforms. **EMEA framing:**
exercising a live entitlement. **APAC framing:** matching what Geely/SAIC/BYD/Chery are reported to be
shipping. **NA framing:** mapping what is actually reachable.

**Why it is an adopt-not-build.** ASAM SOVD is reported in transfer to **ISO** (cited **ISO 17978**) and the
reference implementation is Apache-2.0 and pushed this week — see **N34** on why a *standard* yields
permissive supply where a *duty* does not.

**Wiring, in dependency order:**

1. **Core.** [`eclipse-opensovd/opensovd-core`](https://github.com/eclipse-opensovd/opensovd-core)
   (Apache-2.0, 22★, Rust) — SOVD server, client and gateway. Transport security from
   [`eclipse-opensovd/mbedtls-rs`](https://github.com/eclipse-opensovd/mbedtls-rs) (Apache-2.0).
2. **Make the legacy fleet addressable.**
   [`eclipse-opensovd/classic-diagnostic-adapter`](https://github.com/eclipse-opensovd/classic-diagnostic-adapter)
   (Apache-2.0, 31★) fronts existing **UDS** ECUs with a SOVD interface. For in-flight migration, add
   [`eclipse-opensovd/uds2sovd-proxy`](https://github.com/eclipse-opensovd/uds2sovd-proxy) (Apache-2.0).
   **This step is the integration revenue** — one API over an inhomogeneous fleet is the thing the client
   cannot buy.
3. **Reuse the diagnostic data the client already owns.**
   [`eclipse-opensovd/odx-converter`](https://github.com/eclipse-opensovd/odx-converter) (Apache-2.0, Kotlin)
   converts the OEM's **existing ODX** to MDD. **Estimate this first: it decides whether the project is
   affordable.** Re-authoring diagnostic descriptions is the cost that kills these programmes.
4. **Faults and observability.** [`eclipse-opensovd/fault-lib`](https://github.com/eclipse-opensovd/fault-lib)
   plus [`eclipse-opensovd/dlt-tracing-lib`](https://github.com/eclipse-opensovd/dlt-tracing-lib) (both Apache-2.0).
5. **Agent layer.** [`eclipse-opensovd/mdd-ui`](https://github.com/eclipse-opensovd/mdd-ui) (Apache-2.0)
   is a viewer **and MCP server** for MDD — it gives the model the *diagnostic schema*, so the agent knows
   what an ECU can be asked instead of guessing. Pattern the adapter on
   [`selfpatch/ros2_medkit_mcp`](https://github.com/selfpatch/ros2_medkit_mcp) (Apache-2.0), the reference
   LLM↔SOVD-REST bridge; [`selfpatch/ros2_medkit`](https://github.com/selfpatch/ros2_medkit) (**291★**) is
   the most-starred SOVD implementation in existence and worth reading before writing any of this.
6. **Conformance fixture.** [`MauroCerrato/sovd-lab`](https://github.com/MauroCerrato/sovd-lab)
   (Apache-2.0 **by reference** — 810 B short-form header, see `agents/top.md` **A3**) ships capability
   descriptions and OpenAPI specs to test a gateway against.

🔴 **The gate, and it is a legal boundary that maps exactly onto a code boundary:**

> **The EU Data Act grants access to vehicle *data*, not to vehicle *functions or resources*.**
> So the gateway exposes **read** operations to the agent and **refuses actuation**, structurally — not by
> prompt instruction. A data-access entitlement is never an actuation entitlement. Put the refusal in the
> gateway's route table so that it survives a model swap.

**Scope limits to write into the SOW.** Data "on the edge" that is immediately deleted is out of scope, and
inferred data is outside the Commission guidance's scope; **primary and pre-processed data are in**. Users
get access at no cost; recipients (parts distributors, service providers) on **FRAND** terms. Where access
runs through the **OBD-II port**, the user may not be required to buy a specialised tool or to have advanced
technical skills — which constrains the client's product design, not just its data policy.

**Staffing warning to give before the client discovers it.** The stack is **Rust**. This is a different
hiring problem from a Java/Python data-space engagement, and the EMEA talent constraint this KB already
records bites harder here.

**Billable artefacts:** (a) the ODX→MDD conversion feasibility estimate; (b) the mixed-fleet access map;
(c) an **MVBER/SERMI access-conformance report**; (d) for EMEA, the evidence pack for a filing into the
**MVBER impact assessment opened 29 Oct 2026** (regime expires 31 May 2028).

**What this pattern must not claim.** No EU primary legal text was reachable this pass
(`eur-lex.europa.eu` and `competition-policy.ec.europa.eu` do not resolve here), so **every date above is
secondary-sourced.** Re-verify against the OJ before putting a date in a client-facing compliance opinion.

---

## P38 🆕 — Warranty-claim pre-submission auditor: arithmetic first, model second, administrator signs

**Why this is a build and not an adopt — stated plainly because the KB's own trends file implies otherwise.**
`intel/trends.md` **T7** has called aftersales/warranty the commercial beachhead three times. Measured
supply for it: **`warranty claim` returns 830 repos whose top hits are terms-of-service text spam, and there
is no open-source warranty-claim anchor at any star level.** The beachhead has **zero** adoptable software.
Quote it as a build. (See **N39**.)

**Wiring:**

1. **Deterministic arithmetic gate, before any model touches the claim.**
   [`PerryLink/dsh-repair-order-qc`](https://github.com/PerryLink/dsh-repair-order-qc) (Apache-2.0, 3★,
   pushed 2026-11-22) checks that a work order's **line amounts, parts + labour totals and settlement total
   are arithmetically self-consistent**. There is no model in it. A claim that fails arithmetic is rejected
   *before* inference — cheaper, fully explainable, and it removes the largest class of denial without
   touching an LLM.
2. **Capture, built for a bay with no connectivity.**
   [`9081-ux/jobcard-ai`](https://github.com/9081-ux/jobcard-ai) (Apache-2.0) is offline-first, hybrid
   on-device. The right shape; dealership-SaaS demos routinely assume a network the bay does not have.
3. **Evidence retrieval.** [`aon082910/repair-hub`](https://github.com/aon082910/repair-hub) (MIT) for
   DTC lookup and wiring-diagram reference; fault/live-data evidence pulled through the **P37** gateway so
   the claim narrative cites machine-read values rather than typed ones.
4. **Only now the model**, for OEM-rule narrative matching: does the documented cause/correction text
   satisfy this OEM's policy for this operation code.

🔴 **Hard gates — all three are contractual, not stylistic:**

> 1. **The agent pre-checks; a warranty administrator attests and submits.** Attestation is the chargeback
>    boundary — the OEM recovers against that signature, so the agent must never hold it.
> 2. **Safety recalls are routed human-only, and the agent never drafts recall correspondence.**
> 3. **No denial-rate improvement is quoted to the client.** Every such figure traced back to a vendor with
>    a stake; **no independent denial-rate data exists.** Promise the arithmetic gate and the audit trail,
>    which are verifiable, and promise nothing about denial rates, which are not.

**Where it sells.** NA first — Cox Automotive's tracker shows AI use in service/fixed ops going **33%→39%
in a single quarter of 2026**, and warranty is the most mature application there. **Do not** lead with this
in LATAM, where the binding constraint is technicians rather than claim throughput (see **P39**).

---

## P39 🆕 — ADAS calibration triage: an agent whose job is to decide whether the shop can take the job

**Built against a measured number, not a forecast.** Roland Berger, *Aftermarket Pulse 2026*: **69% of
workshops with limited ADAS capability have already had to turn away repairs.** `ADAS calibration` had
**0 mentions** in this KB before 2026-11-28. This is revenue that **already walked out of the door**, which
is why the pattern targets a routing decision rather than a capability upgrade.

**The inversion that makes it work.** A shop that cannot calibrate cannot be sold a calibration agent. So
the agent does **not** perform or verify calibration. It answers one question, in the service drive, in
seconds:

> **"Can this shop complete this job today — and if not, where does it go, and what does the referral earn?"**

**Wiring:**

1. **Identify.** VIN decode → model/year/trim → **required-calibration determination** for the operations
   on the order. VIN decode supply is already held by this KB.
2. **Read the vehicle.** Fault and readiness data via the **P37** SOVD gateway where available, else
   OBD-II: [`oxibus/automotive_diag`](https://github.com/oxibus/automotive_diag) (Apache-2.0, 106★ — UDS,
   KWP2000, OBD-II; already held) or
   [`ETSoftwareStudio/obd-scanner-android`](https://github.com/ETSoftwareStudio/obd-scanner-android)
   (Apache-2.0, Kotlin/Compose) for a bay-floor Android tool.
3. **Retrieve the procedure.** [`aon082910/repair-hub`](https://github.com/aon082910/repair-hub) (MIT) for
   DTC/wiring reference; the shop's own equipment inventory and bay geometry as structured facts, **not**
   as prose in a prompt — static calibration needs target distance and floor space, and that is a lookup.
4. **Decide and route.** Three outcomes only: **do it here**, **refer out** (with the partner and the fee),
   or **decline with a reason**. Log every decision — the log becomes the capability-investment business
   case at the next review.

🔴 **The agent caps its own ambition, and this is the whole safety argument:**

> It **never issues a calibration-complete attestation** and never asserts that an ADAS function is
> correctly aligned. Those are safety claims with liability attached. The agent's output is a **routing
> decision plus the evidence for it** — a commercial judgement, which is exactly what a service advisor is
> already authorised to make.

**Regional fit, and it is the strongest in this KB for LATAM.** The constraint there is arithmetic: **fewer
than 1,500 qualified EV technicians against 8,000–10,000 projected demand by 2035**, with Brazil roughly
**50/50** independent vs official. Software that lets an **existing** technician complete work outside their
training, or route it correctly when they cannot, beats software that optimises a technician who does not
exist. Pair it with the Tier-1 training programmes already funding this channel — **ZF [pro]Tech and
MultiScan into Mexico** — as a partner motion rather than a competitive one. In EMEA the same artefact is
the evidence base for an **MVBER impact-assessment** filing: a shop-level record of access-driven turn-aways
is exactly the independent-operator harm the Commission's own evaluation says it lacks data on.

---

## P40 🆕 — The **one-pipeline software-update evidence chain** (R156 + MIIT/SAMR + CRA + CDC from a single build)

**Added 2026-11-28 (second pass).** Every repo named is byte-read and `ls-remote`-verified in
`repos/foundations.md` → *Layer P*.

**The problem this solves.** Four regions demand the same five facts about a software update in four
different tenses (see `intel/market.md` → *Global*): *what changed, against which baseline, signed by whom,
reaching which vehicles, with what outcome.* Clients build this four times, badly, from release notes and
spreadsheets after the fact. Evidence reconstructed afterwards is an assertion; evidence produced **by the
build** is a record.

**The wiring — deterministic end to end, and no model anywhere in it.**

```
   Yocto/OE image build
        │
        ├─ bootlin/meta-sbom-cve-check (MIT) ........ SBOM + CVE check AS A BUILD STEP
        │       └─ emits CycloneDX/SPDX for the exact image, not for a guess at it
        │
        ├─ anchore/syft (Apache-2.0) ................ SBOM for anything the layer missed
        │
        ├─ CycloneDX/cyclonedx-cli diff (Apache-2.0)   BASELINE → CANDIDATE component delta
        │       └─ `diff` is the automotive verb: an update's evidence IS a delta
        │
        ├─ anchore/grype (Apache-2.0) ............... delta → vulnerability findings
        │       └─ findings land in DependencyTrack/dependency-track (Apache-2.0) for continuity
        │
        ├─ sigstore/cosign (Apache-2.0) ............. sign the artefact
        ├─ sigstore/rekor (Apache-2.0) .............. append signature to a tamper-evident log
        ├─ in-toto/witness (Apache-2.0, 622★) ....... attest the pipeline step itself
        │       └─ in-toto/archivista (Apache-2.0) makes the chain QUERYABLE
        │
        └─ zekangl317-cyber/ota-policy-gate (MIT) ... RELEASE GATE: refuses the release
                │                                     unless lineage, SBOM delta, signed-manifest
                │                                     status, interface compatibility, authority
                │                                     drift, rollback + artifact binding all pass
                └─ mysteryljn/ecu-release-gate (MIT)  per-ECU reports → ONE exit code
                        ▼
        delivery: eclipse-hawkbit (EPL-2.0) or UpstreamDataInc/goosebit (Apache-2.0, DDI-compatible)
                  on-device: mendersoftware/mender (Apache-2.0) | mender-mcu (Apache-2.0, MCU-class)
                             | rauc (LGPL-2.1) | swupdate (GPL-2.0) | ostree (LGPL-2.0)
```

**The four reports that fall out of one pipeline:**

| Region | Artefact the same data produces |
|---|---|
| EMEA | R156 SUMS evidence + **RXSWIN** before/after record; CRA technical-file evidence **for the components that are in scope** (see the Art. 2(2)(c) boundary) |
| APAC | MIIT software-upgrade filing pack + SAMR recall-platform record + **pre-upgrade user-confirmation** capture |
| NA | Recall-remedy completion evidence, machine-readable — the thing currently missing (see `N48`) |
| LATAM | The **CDC** evidentiary record: what changed, who approved, what the owner was told, when |

**Stated assumptions, because they decide the quote.**
1. 🔴 **Licence line.** Everything in the CI half is **Apache-2.0/MIT**. The on-device half is
   **copyleft** unless the client takes Mender/`mender-mcu`/`rauc-rs`. **Settle this in week one** — it
   changes the deliverable, not just the paperwork (`N46`).
2. **`ota-policy-gate` does no cryptography and says so.** A real signature verifier (`cosign`) runs
   *before* it; the gate consumes the verification *status*. Do not let a demo blur this.
3. **RXSWIN handling is build-from-scratch.** No open tooling exists (measured). Quote it as bespoke.
4. **Regulatory dates are `ATTRIBUTED-UNVERIFIED`** in this pass — no primary register was reachable.
   **Scope against the duty, never the date**, and re-verify before any fixed-price commitment.
5. `spdx/tools-python` is ~8 months stale and `madpah/vexy` ~22 months. Use CycloneDX as the primary
   format path.

**Why it is sellable:** it is an **enablement** project whose business case the client has already funded —
the recall and release process they must run regardless. Per cycle 7's reading of Catena-X, that is the
strongest shape of engagement in this industry.

---

## P41 🆕 — **CVE triage agent on a platform that already holds the inventory** (the only place a model belongs in P40)

**Added 2026-11-28 (second pass).**

**The gap it fills.** `grype` produces findings; nobody has time to read them. The judgement call —
*is this CVE actually exploitable in this ECU's configuration?* — is the one genuinely
model-shaped step in the whole evidence chain, and its output format already exists: **VEX**.

**The wiring.**

```
DependencyTrack/dependency-track (Apache-2.0, 4,543★)   ← continuous inventory + REST API
        │  findings queue, per project version
        ▼
  triage agent (yours)
        ├─ DETERMINISTIC FIRST, per this KB's house rule:
        │    • is the component actually reachable in this image? (syft/SBOM relationship graph)
        │    • NVD CVSS + EPSS exploit prediction (masahiroid/sbom-vulnerability-scanner, Apache-2.0)
        │    • version-bump size, component criticality taxonomy
        ├─ MODEL ONLY THEN, and only to draft a RATIONALE
        └─ emits VEX (madpah/vexy, Apache-2.0 — format reference; it is ~22 months stale)
                ▼
        needs_review: MANDATORY on any "not affected" verdict
```

**Hold it to a published number, don't invent one.** Two evaluations exist and both are MIT:

- [steven1518/vex-bench](https://github.com/steven1518/vex-bench) (17★, **EMNLP 2026**) — benchmarks
  **LLM agents assessing exploitability** of supply-chain vulnerabilities. This is the accuracy number.
- [SE4CPS/releasetrain-triage-bench](https://github.com/SE4CPS/releasetrain-triage-bench) (0★) —
  benchmarks **guardrail compliance** of agentic update triage. **Adopt its framing, not just the repo:**
  it refuses to score an agent against one hard-coded "correct" patch order because that "punishes it for
  exercising judgement at all", and instead checks that output respects **pairwise constraints derived
  from externally verifiable facts**. That is the right way to evaluate *any* agent this KB proposes.

**The refusal that makes it safe to sell.** A "not affected" VEX statement is a **legal assertion to a
regulator or a customer**. The agent may draft it; a human signs it. `needs_review` is not a setting, it is
the product. Same discipline as **P501**'s rights/embargo gate in the education base and **P503**'s
"the word *fraud* never appears in a generated artefact".

---

## P42 🆕 — The **CRA/type-approval scoping inventory** (P20's boundary method, pointed at a second regime)

**Added 2026-11-28 (second pass). EMEA-first, and it resells.**

**The problem, and it is structural rather than technical.** CRA **Art. 2(2)(c)** excludes products already
covered by **Regulation (EU) 2019/2144**, so a **type-approved vehicle is generally out of CRA scope** —
but the exclusion attaches to **the approval, not the company**. The same Tier-1 module is therefore
**out** of scope when it ships inside an OEM's type approval and **in** scope when the same module ships as
an aftermarket or standalone product. No org chart answers this. (`ATTRIBUTED-UNVERIFIED`: Art. 2(2)(c),
the **11 Sep 2026** reporting date, the **11 Dec 2027** full-application date and the conflicting **June
2026** actively-exploited-vulnerability claim all come from secondaries — `eur-lex.europa.eu` was
unreachable.)

**The deliverable** is a per-product, per-route register: for every software-bearing product, which market
route it travels, which approval (if any) covers it, therefore which regime applies, therefore which
evidence it owes.

**The wiring — and the point is that it reuses P40's output, not new data collection.**

```
OpenChain-Project/CRA-Compliance (CC-BY-4.0, 28★)
    └─ checklist mapped to Reg (EU) 2024/2847, aligned ISO/IEC 18974 + 5230 + BSI TR-03183
    └─ CC-BY ⇒ YOU MAY ADAPT AND DELIVER IT WITH ATTRIBUTION  ← the licence is the enabler
         │
         ├─ product/route register (yours) ....... the billable artefact
         │     • route: OEM type approval | aftermarket | standalone software
         │     • regime: 2019/2144 + R155/R156 | CRA | both | neither
         │     • evidence owed: per-regime, drawn from P40's pipeline
         │
         ├─ OpenChain-Project/Automotive-SBOM (CC-BY-4.0) ... the SBOM data fields, as a CONTRACT SCHEDULE
         ├─ OpenChain-Project/SBOM-sg-SEPIA (CC-BY-4.0) ..... SPDX↔CycloneDX mapping (Bosch-originated)
         └─ DependencyTrack (Apache-2.0) ................... where the per-product evidence actually lives
```

**Why it bills twice.** This is the **same boundary-inventory method as P20** (the AI Act Annex I/Annex III
scoping artefact), on the **same evidence base**, for a **different regulation**. A studio that has built
P20 for a client has already built most of P42. Sell the method once; apply it per regime.

**Agent layer, if any:** keep it small. Classification of a product's market route is a **human legal
determination**. An agent may pre-fill the register from the SBOM/product catalogue and flag products whose
route is ambiguous — which is the useful 80% — and must never assert a scope conclusion.
`nirjharb/AutoCyberGraph` (2★, Apache-2.0) is the nearest open prototype of the graph this register wants;
it is a prototype and its author says so.

## P43 🆕 — **Cockpit agent on an adopted platform** (the plane's "adopt the platform, build the agent", with the safety line in the tool schema)

**Why this exists.** Measured 2026-11-28: the cockpit platform layer is permissive, maintained and large
(`eclipse-zenoh/zenoh` 3,379★, `android/car-samples` 470★, `toyota-connected/ivi-homescreen` 405★,
`google/automotive-design-compose` 211★, `meta-flutter/meta-flutter` 207★), while the agent tier that
targets those APIs is **three repositories, one of them on target, at 3★**. The platform decision is
settled and unbillable; the agent does not exist. Second independent confirmation of p943's data-space
finding on a different plane.

**Wiring, named.**

1. **Image and build** — [`meta-flutter/meta-flutter`](https://github.com/meta-flutter/meta-flutter)
   (**MIT**, 1,074 B, sha `5ce286fd27db`) as the Yocto layer, optionally on
   [`eclipse-leda/leda-distro`](https://github.com/eclipse-leda/leda-distro) (**Apache-2.0**) if the board
   also needs Kuksa/Velocitas/Ankaios.
2. **Cockpit shell** — [`toyota-connected/ivi-homescreen`](https://github.com/toyota-connected/ivi-homescreen)
   (**Apache-2.0**, 570 B appendix notice, sha `47f4d55b7333`). ⚠️ **Default branch is `v3.0`** — pin it
   explicitly; `ivi-homescreen-plugins` and `tcna-packages` default to **`v2.0`**. Use
   [`emb_cli`](https://github.com/toyota-connected/emb_cli) (**Apache-2.0**) to provision the workspace
   and cross-compile the AOT bundle, and
   [`ihs_wl_server`](https://github.com/toyota-connected/ihs_wl_server) (**Apache-2.0**) to host
   third-party Wayland apps inside the OEM shell.
3. **Display arbitration** — the [`COVESA/wayland-ivi-extension`](https://github.com/COVESA/wayland-ivi-extension)
   (**Apache-2.0**, 10,831 B in C-comment form) layer/surface protocol decides which app owns which screen
   region. ⚠️ Dormant ~20.5 months: **adopt the protocol, budget to maintain the implementation.**
4. **Transport** — [`eclipse-zenoh/zenoh`](https://github.com/eclipse-zenoh/zenoh)
   (**Apache-2.0 OR EPL-2.0**, 24,369 B dual, sha `30f2154460bd`; elect **Apache-2.0** and record the
   election in the BOM, because the API reports `NOASSERTION` — N50). Bridge an existing ROS 2/DDS stack
   with [`zenoh-plugin-ros2dds`](https://github.com/eclipse-zenoh/zenoh-plugin-ros2dds); reach MCUs with
   `zenoh-pico` (⚠️ licence inferred from the org convention, **byte-read it before shipping**).
5. **Signals** — `COVESA/vehicle_signal_specification` + the Kuksa databroker this KB already holds. The
   agent's tools are **VSS-typed**, not free-text.
6. **The agent** — modelled on [`autoharness/CarToolPlayground`](https://github.com/autoharness/CarToolPlayground)
   (**MIT**, 1,067 B, sha `49928981b504`, 3★) as **prior art, not a dependency**. Reach an AAOS target
   during development via [`iambiniyam/Android-ADB-MCP`](https://github.com/iambiniyam/Android-ADB-MCP)
   (**MIT**); there is **no AAOS-specific MCP server**, so that adapter is part of the build.
7. **Observability** — [`COVESA/dlt-daemon`](https://github.com/COVESA/dlt-daemon) (**MPL-2.0**, 16,724 B)
   with the already-held `dlt-viewer`. Every agent action emits a DLT record; that log *is* the evidence
   artefact.
8. **Simulation loop** — [`toyota-connected/ihs_carla_bridge`](https://github.com/toyota-connected/ihs_carla_bridge)
   (**Apache-2.0**) shares the embedder's headless-Vulkan surface with **CARLA/UE5**, so the cockpit can
   be driven against scenarios from **P1** without target hardware.

**Refusals, and the first one is not ours — it is Google's.**

- **Non-safety actuation only.** Google scoped its open AAOS SDV platform to the **non-safety parts of the
  vehicle** (2026-03-24). The agent's tool schema inherits that line: **VSS reads broad, actuation
  restricted to non-safety functions**, with no tool that can write a safety-relevant signal. This is not
  conservatism; it is the boundary the platform vendor drew, and the shelf corroborates it — the only open
  safety-rated HMI renderer, `Luxoft/Safe-Renderer` (**MPL-2.0**, 29★), has been abandoned since
  **2020-08-25** (N54).
- **MPL-2.0 is file-level copyleft.** Modified `dlt-daemon` or `capicxx` files ship back. Keep
  modifications in separate files.
- **Never vendor a GPL head unit "for reference".** `f-io/LIVI` (1,244★), `Omardigio/VoltaOS` (236★) and
  the rest of the top of the star ranking are GPL-3.0, and `fifthBro/mh2p-cluster` (204★) is
  **CC BY-NC-SA 4.0**, i.e. non-commercial (N55). They are legitimate *study* material and inadmissible
  *components*.
- **Pin default branches.** Four of 39 repos in this plane do not default to `main`/`master`.

---

## P44 🆕 — **Figma-to-cockpit delivery line**: the most studio-shaped engagement in the plane

**Why this exists.** [`google/automotive-design-compose`](https://github.com/google/automotive-design-compose)
(**Apache-2.0**, 11,357 B, sha `58d1e17ffe51`, 211★, pushed 2026-11-24) renders **Figma documents as live
AAOS screens** through Jetpack Compose. That inverts the normal cockpit delivery: the designer owns the
screen, and the Android engineer owns the contract rather than the pixels. For a design-and-engineering
studio this is the rare case where the **design tool is the production source**.

**Wiring, named.**

1. `google/automotive-design-compose` + [`automotive-design-compose-protos`](https://github.com/google/automotive-design-compose-protos)
   (**Apache-2.0**) — the renderer and its proto contract.
2. [`android/car-samples`](https://github.com/android/car-samples) (**Apache-2.0**, 10,771 B, 470★) and
   [`android/car-codelabs`](https://github.com/android/car-codelabs) (**Apache-2.0**) — the app contract
   and templates, first-party.
3. [`alexanderwolz/android_device_whaleshark_emulator`](https://github.com/alexanderwolz/android_device_whaleshark_emulator)
   (**Apache-2.0**, 11,347 B, 21★) — AAOS on **Apple Silicon** hosts, so designers iterate with **no
   target hardware**. ⚠️ Default branch **`android-15`**; ~19 months stale, so expect to re-base it onto
   the client's AAOS version.
4. [`danybony/automotive-dashboard`](https://github.com/danybony/automotive-dashboard) (**Apache-2.0**,
   11,356 B, 12★) — a readable Compose Multiplatform dial reference for cluster-*style* widgets that are
   **not** in the safety path.
5. For a Linux-based cockpit that still owes an Android app story,
   [`android-4-linux/a4l`](https://github.com/android-4-linux/a4l) (**Apache-2.0**, 5★, pushed 2026-11-28)
   runs unmodified APKs without an emulator. **Very young — prototype only.**

**The billable artefact** is not the screens. It is the **design-token → Compose contract**: the component
inventory, the naming and theming rules, the Figma-side lint that rejects a frame the renderer cannot
express, and the review gate that keeps a designer's change from silently altering a vehicle function.
That artefact is fixed-price-able and it is reusable across the client's whole cockpit programme.

**Refusals and caveats.**

- **Non-safety screens only.** Telltales, warnings and anything ASIL-rated are out of scope — see P43's
  first refusal and N54.
- **Google's AAOS SDV open-sourcing is a vendor announcement** (2026-03-24, non-safety parts, AOSP "later
  this year"). **Not independently verified here.** Scope the SOW against the AOSP code the client can
  actually fetch on the day of signature, never against the announcement.
- **One named production adopter exists: Renault Trafic e-Tech, late 2026.** Quote that, not an adoption
  rate — no independent AAOS adoption figure was reachable.
- The Qt HMI shelf is **ungranted as a class** (N56) and must not be used as a component source, however
  well it ranks for "automotive HMI".

---

## P45 🆕 — **The cockpit licence audit as a fixed-price artefact** (P19's shelf audit, specialised, with four failure modes evidenced this hour)

**Why this exists.** A cockpit BOM is where this KB's licence findings concentrate: in one hour on one
shelf, the detector was wrong in **four distinct ways**. A client assembling a cockpit from open source
cannot see any of them from the GitHub UI. The deliverable is a **per-repository grant ledger their legal
team can sign**.

**The procedure — each step exists because it caught something here.**

1. **Byte-read the grant with the full ladder; never trust the API field.** The ladder must include
   **`COPYING.<SPDX-ID>`**, `LICENCE`, `LICENSE-MIT` and lower-case variants across `main`, `master` and
   `develop` — 19 filenames — because a narrower ladder reports a real MIT grant as "unlicensed" and fails
   in the *safe-looking* direction (N40). Every "ungranted" verdict in this plane was re-probed against the
   widened ladder before publication, and all six survived. `org:eclipse-zenoh` → **32 repos, 22
   `NOASSERTION`, 9 null, exactly 1 clean SPDX id** — while the file contains the full Apache-2.0 text,
   the word `OR`, and the full EPL-2.0 text (N50). Conversely `NOASSERTION` was **correct** on
   `fifthBro/mh2p-cluster` (CC BY-NC-**SA**, non-commercial). **Never discard a `NOASSERTION` repo you
   need; never adopt one either.**
2. **Gate length two-sided, per licence family.** `NativoML/AAOSP` serves a **truncated** Apache-2.0 at
   6,311 B — §9 and the APPENDIX missing — which **passes** the "<2 KB = pointer" floor (N52). Meanwhile
   570 B *is* a valid grant when it is the Apache **appendix notice** form (N53). Expected ranges measured
   in this fleet: **GPL-3.0 = 35,148 B** (one hash across three unrelated estates), **MPL-2.0 = 16,724 or
   16,725 B**, **Apache-2.0 = nine lengths, unusable as a check** (N51). State the pipeline's
   trailing-newline convention, because two honest pipelines disagreed by one byte this pass.
3. **Read the default branch, and discover it rather than assume it.** `git ls-remote --symref <url> HEAD`
   gives liveness, default branch and renames in one call, no API and no attachment. Four of 39 repos here
   do not default to `main`/`master` — `ivi-homescreen` → `v3.0`, `ivi-homescreen-plugins` → `v2.0`,
   `tcna-packages` → `v2.0`, `whaleshark_emulator` → `android-15`. **Three of those were written down
   wrong before this step ran.**
4. **Separate GPL/AGPL/CC-NC from permissive *before* ranking by stars.** The six most-starred head units
   in this plane are copyleft and the 204★ entry is non-commercial (N55).
5. **Record what you could not measure.** AGL and Apertis are named cockpit platforms that are
   **unmeasurable** from a GitHub-only instrument: AGL's org is a tombstone pointing at an egress-refused
   gerrit, Apertis is not on GitHub, and `meta-agl`'s own licence calls the AGL layers "a mix of MIT and
   GPLv2" (N57). A ledger that silently omits them is worse than one that names the gap.

**Pricing and output.** Priced per repository in the BOM. Output is a table with, per row: resolved default
branch, licence path, **byte count and `sha256[0:12]`**, the elected licence where a grant is dual, a
copyleft/non-commercial verdict, a dormancy class (plain abandonment vs divergence — kept apart, per N58),
and an explicit **"not measurable"** row for anything off GitHub. Sell it as the precondition for P43 and
P44, because neither can be quoted fixed-price until the BOM's grants are known.

## P46 🆕 — **Tool-agnostic engineering-agent gateway on the FMI substrate** (the plane's "keep the tool, own the interchange")

**Why this shape.** The agent layer in automotive virtual engineering already exists and is bolted to the
tools the client pays for — MATLAB/Simulink, Ansys, CATIA/NX (N68, A-VE1). Replacing those tools is not an
engagement anyone wins. But adapters are per-vendor, disposable, and sometimes **not redistributable at
all** (N59). So the engagement splits in two, and only one half carries Globant's name.

**Tier 1 — adapters (the client's tools, the client's contracts, disposable).** Wire each tool the client
already licenses behind an MCP server:
- MATLAB/Simulink → [matlab/agentic-toolkit-installer](https://github.com/matlab/agentic-toolkit-installer)
  (MathWorks' own MCP Server + Agentic Toolkit). ⛔ **Run it against the client's seats; never vendor its
  code** — clause 3 licenses it solely for use with MathWorks products (N59).
- Ansys → [hongwenwang36-eng/ANSYS-Workbench-mcp](https://github.com/hongwenwang36-eng/ANSYS-Workbench-mcp)
  (MIT, Workbench journal + MAPDL batch) and
  [cavoiie/fluent-cfd-skill](https://github.com/cavoiie/fluent-cfd-skill) (MIT, Fluent/PyFluent).
- CAD → [Cai-aa/CAD-Agent-Hub](https://github.com/Cai-aa/CAD-Agent-Hub) (MIT — CATIA, SolidWorks,
  Siemens NX, Fusion).

**Tier 2 — the interchange layer (BSD/MIT, portable, this is the deliverable).**
Every model crossing a tool boundary crosses as an **FMU**, described by an **SSP** assembly:
- run FMUs with [CATIA-Systems/FMPy](https://github.com/CATIA-Systems/FMPy) (BSD-2) in Python or
  [NTNU-IHB/FMI4cpp](https://github.com/NTNU-IHB/FMI4cpp) (MIT) on the embedded/HIL side;
- package the client's own code as an FMU with
  [NTNU-IHB/PythonFMU](https://github.com/NTNU-IHB/PythonFMU) (MIT);
- orchestrate multi-FMU runs with
  [open-simulation-platform/libcosim](https://github.com/open-simulation-platform/libcosim) (MPL-2.0 —
  modified MPL *files* stay MPL, your own do not);
- cross a network/real-time boundary with [modelica/DCPLib](https://github.com/modelica/DCPLib) (BSD-3);
- and **prove the master loop is correct against
  [modelica/Reference-FMUs](https://github.com/modelica/Reference-FMUs)** (BSD-2) before any client model
  is attached. That step converts "our co-simulation works" into a pass/fail you can put in a report.
- expose the whole thing to the agent as one stable surface — the shape
  [lasttoss/fmi-lab](https://github.com/lasttoss/fmi-lab) (MIT) demonstrates: any FMU, one unchanged
  driver, over HTTP.

**Vehicle-domain content** (so this is not a generic CAE pattern):
[modelica/VehicleInterfaces](https://github.com/modelica/VehicleInterfaces) (BSD-3) for swappable
powertrain/chassis interfaces, [modelica/ModelicaStandardLibrary](https://github.com/modelica/ModelicaStandardLibrary)
(BSD-3) for the physics, [TUMFTM/Open-Car-Dynamics](https://github.com/TUMFTM/Open-Car-Dynamics)
(Apache-2.0) for multibody dynamics, [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) (BSD-3)
for the battery plant model.

**⛔ Refusals, written into the SOW.**
1. **Do not build on OpenModelica or OMSimulator** unless the client has bought **OSMC Level 2**
   membership — a non-member's only mode is AGPL-3.0 and this is a delivered product (N60).
2. **Do not vendor `matlab/*` code** into the deliverable (N59).
3. **Do not paste FMI/SSP/ASAM specification prose** into client documentation — the FMI and SSP spec
   documents are **CC-BY-SA-4.0** and ShareAlike propagates (N61). Cite by section number.
4. **Record the required runtime beside every licence.** A BSD-3 MathWorks example is still unusable where
   the client has no MATLAB seats (N64).
5. `needs_review` is mandatory on any agent-authored change to a **safety-relevant parameter** or to a
   model interface; the agent may propose, the engineer signs.

**Pricing and output.** Fixed-price per tool adapter (bounded, disposable) plus a T&M interchange build.
The artefact the client keeps is the **FMU + SSP assembly and the Reference-FMUs conformance report** —
portable across every tool contract they will sign after this one. That portability *is* the pitch.

## P47 🆕 — **Evidence-first virtual validation** (Bosch's "simulation is no longer enough" as a delivery line)

**The hook, in the industry's own words.** At the ASAM International Conference 2026, **Bosch Engineering
stated that simulation is no longer enough and that evidence is required** — and the conference theme was
the move "from SDVs to AI-defined vehicles", with AI accelerating test generation and validation while
standards carry interoperability and trust. That sentence is the whole business case: clients already own
simulation; what they cannot produce is **admissible evidence**.

**Wiring, end to end.**
1. **Scenario source** — ASAM **OpenSCENARIO XML**. ⚠️ Check the gate *per standard and per version*:
   1.3.1 states ASAM "allows unrestricted distribution of this standard", while OpenSCENARIO **DSL**
   v2.1.0 is "free of charge for members" and the non-member price is **not established** (N67).
2. **Plant model** — the FMI/SSP assembly from **P46** (`VehicleInterfaces` + `ModelicaStandardLibrary`,
   or `Open-Car-Dynamics` for multibody; `PyBaMM` where the battery is in scope).
3. **SIL/bus integration** — [vectorgrp/sil-kit](https://github.com/vectorgrp/sil-kit) (MIT, Vector
   Informatik): connect software-in-the-loop environments at the bus level, from the vendor whose tools the
   validation team already uses. Rare combination: **vendor-maintained *and* MIT**.
4. **Execution + triage** — the agent selects scenarios and parameter sweeps and triages results. It does
   **not** go inside the solver. Prior art for the shape:
   [eust-w/agentic-embedded-lab](https://github.com/eust-w/agentic-embedded-lab) (Apache-2.0) already
   frames itself as "evidence-driven validation";
   [Fraunhofer-IIS/fmugym](https://github.com/Fraunhofer-IIS/fmugym) (MIT) is the RL↔FMU bridge where a
   learned controller is in scope (⏸ 15 months idle — fork, don't depend).
5. **Evidence bundle** — reuse the SBOM/signing/attestation chain this KB catalogued in the
   software-update pass (**Layer P**, P40): the validation result, the model and scenario versions, the
   tool versions and the requirement it discharges, signed together.

**Which register consumes the bundle — and this is the regional variation, not the technology:**

| Region | Register the evidence is built for | Date |
|---|---|---|
| APAC (China) | **GB 44721-2026**, mandatory L3/L4 safety standard — non-conforming products may not be produced or sold | **effective 1 Jul 2027** |
| EMEA | EU AI Act **Annex I** embedded products (where motor vehicles sit), carried through type-approval law | **2 Aug 2028** |
| EMEA | Euro NCAP 2026 protocols; **EU Cyber Resilience Act** oversight beyond automotive-specific rules | live |
| NA | NHTSA FMVSS + Standing General Order; AEB rulemaking reported as standard by **2029** | live / 2029 |
| LATAM | **INMETRO** mandatory vehicle safety certification (Brazil); **Latin NCAP** 5-star protocols; Stellantis + Toyota AEB commitment on Brazilian-assembled cars | **2027** |

**Why it sells before the dates land.** The duty is dated; the *evidence capability* takes longer to build
than the notice period. And per the NA rule this KB carries — **never sell the deadline, sell the cost of a
duty the client already carries.**

**Pricing and output.** Phase 1 fixed-price: a traceability spine from requirement → scenario → run →
result → signature, demonstrated on one subsystem. Phase 2 T&M: coverage expansion. The billable artefact
is the **signed evidence bundle and its traceability**, never the simulation hours.

## P48 🆕 — **Requirements-to-model traceability with an MBSE agent, with the copyleft boundary drawn in the architecture**

**Why it is buildable now.** The MBSE tier is permissive or weak-copyleft (never AGPL), it has a **headless
API**, and — unusually — it has a **checker**, so an agent's edits can be *verified* instead of trusted.

**Wiring.**
- **Model store** — [eclipse-capella/capella](https://github.com/eclipse-capella/capella) (EPL-2.0) for
  Arcadia shops, or [gaphor/gaphor](https://github.com/gaphor/gaphor) (**Apache-2.0**, 2,294★) where the
  client has no incumbent and a fully permissive base is preferred.
- **The agent's hands** — [dbinfrago/py-capellambse](https://github.com/dbinfrago/py-capellambse)
  (Apache-2.0) for headless read/write of Capella models.
- **Requirements in** — [ebroecker/pyreqif](https://github.com/ebroecker/pyreqif) (BSD-2, ⚠️ default
  branch **`py3`**) to ingest ReqIF from the OEM, or Capella's own `capella-requirements-vp` add-on.
- **The gate** — every agent-authored edit must pass a **SysML v2 checker** before it is committed:
  [Systems-Modeling/SysML-v2-Pilot-Implementation](https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation)
  (EPL-2.0). The pattern of exposing the checker itself as an MCP server is published by
  [masaki-kato-119/verifying_SysML_v2_agentic_rag](https://github.com/masaki-kato-119/verifying_SysML_v2_agentic_rag)
  (MIT) — 0★, and it is still the right design.
- **Skills** — [jgsystemsconsulting/jgs-se-knowledge-packs](https://github.com/jgsystemsconsulting/jgs-se-knowledge-packs)
  (MIT, 74 knowledge packs + an `/se` orchestrator, 83 skills).

**🔴 The architecture decision, stated once and designed around.** EPL-2.0 is weak copyleft **at file
level**. Writing a Capella **add-on** means those add-on files must be published under EPL-2.0. Running a
**separate agent process** that drives Capella over `py-capellambse` (Apache-2.0) does **not** trigger it.
So: **the agent lives outside the workbench, always.** That is not a licence workaround — it is also the
better design, because it keeps the agent replaceable and the model store boring.

**⛔ Refusals.** The agent never commits an edit that fails the checker. It never edits a requirement —
only the model that traces to one. Safety-relevant allocations carry mandatory `needs_review`. And the
SysML v2 / FMI specification prose stays **cited, not pasted** (N61).

**Pricing and output.** Fixed-price discovery (ReqIF ingest + traceability baseline + checker in CI),
then per-subsystem model build. The artefact is a **requirement→model traceability matrix that regenerates
on every commit** — which is also a direct input to P47's evidence bundle and to the P42 scoping inventory.

---

## P49 🆕 — **The claims-agent evidence harness** (produce the NAIC model inventory, not another model)

**When to use.** A North American carrier (or a carrier's TPA) already runs AI somewhere in motor claims
and now owes an examiner a **model inventory with materiality classification** under the NAIC **AI Risk
Evaluation Supplement** (adopted by the Big Data and AI (H) Working Group **16 Nov 2026**; 12-state pilot;
reported **voluntary use 2027**). The client does not need a better damage model. They need **evidence
about the models they already have** — including the ones they *bought*.

**The wiring.**

| Step | Artefact | Licence | Role |
|---|---|---|---|
| 1. Inventory the models | this KB's **P13** licence-and-provenance diligence pattern | — | Enumerate every model in the claims path, including **vendor** models, with provenance and licence. The supplement asks for an inventory; P13 already produces one. |
| 2. Define the test set | [samarailly51-pixel/claimpilot-harness](https://github.com/samarailly51-pixel/claimpilot-harness) | **MIT** (1,089 B) | *"Crash-test insurance claim AI agents before production."* The harness is the instrument; the examiner wants its output. |
| 3. Exercise an adjudication path | [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws) | **MIT** (1,069 B) | Multi-agent **motor** claims adjudication (Bedrock, Strands, MCP, RAG). Use as the reference agent under test — **not** as the production decision-maker. |
| 4. Localise damage for the fixtures | [artemxdata/Car-Damage-Assessment-AI](https://github.com/artemxdata/Car-Damage-Assessment-AI) or [ReverendBayes/YOLO11m-Car-Damage-Detector](https://github.com/ReverendBayes/YOLO11m-Car-Damage-Detector) | **MIT** both | Generate perception fixtures. **Stop at localisation** — see the refusals. |
| 5. Emit the artefact | this KB's **P14** assurance-artefact factory | — | Materiality classification aligned to the **Financial Condition Examiners Handbook**, with a named human owner per model. |

**Written refusals — each one is a thing this pattern will not do.**

1. **It does not create a policyholder-facing model disclosure.** The supplement **does not require one**
   ("nothing in the supplement obliges an insurer to show a policyholder which model was involved in a
   denial"). Inventing one manufactures a duty the client never accepted, and it cannot be withdrawn once
   shipped.
2. **The agent proposes a reserve; a licensed adjuster signs it.** Non-negotiable, and it matches what the
   market leader already ships — CCC keeps **human estimators in final approval** with repairer-set
   confidence thresholds.
3. **The inventory is parameterised by state, never global.** The **GLM exclusion was left to the states**,
   so a single national answer is wrong by construction.
4. **It does not claim the Third-Party Data and Models framework as law.** That framework was only
   **exposed for comment until 31 Dec 2026**. Build the vendor-model evidence because it is prudent and
   because the carrier cannot audit its vendor — not because a rule compels it.
5. **It does not assert the "total loss" framing.** The trade press describes total-loss threshold review;
   **the adopted instrument's own sources do not corroborate that specificity.** Scope to what the
   instrument says.

**Why this sells.** The application tier is a **three-vendor oligopoly** the carrier cannot audit from the
inside. **An integrator producing evidence *about* a vendor's model fills a gap the vendor structurally
cannot fill for itself.**

---

## P50 🆕 — **Identity-first claims intake on free public registers** (and the deliberate stop line)

**When to use.** Any FNOL or photo-intake build, in any region — and especially EMEA/LATAM, where the
privacy gate is load-bearing.

**The wiring, in order. The order is the point.**

1. **Privacy first, before storage.** [`varungupta31/dashcam_anonymizer`](https://github.com/varungupta31/dashcam_anonymizer)
   (**MIT**, 1,068 B, 102★) blurs **human faces and vehicle licence plates** (YOLOv8) **as a pre-ingest
   step**. Under **GDPR** and **LGPD** this runs *before* the claim photo lands in durable storage, not as
   a later redaction job. It is the single most useful artefact on this plane for a non-US engagement.
2. **Identity from a free register.** [`cardog-ai/corgi`](https://github.com/cardog-ai/corgi) (**ISC**,
   743 B, 332★) or [`idlesign/vininfo`](https://github.com/idlesign/vininfo) (**BSD-3**, 1,500 B, 155★,
   offline) for VIN → year/make/model/plant, plus
   [`ShaggyTech/nhtsa-api-wrapper`](https://github.com/ShaggyTech/nhtsa-api-wrapper) (**MIT**, 1,090 B) for
   live **nhtsa.dot.gov vPIC** lookups. For PHP, [`sunrise-php/vin`](https://github.com/sunrise-php/vin)
   (**MIT**) is the only one that names **ISO-3779**. For Dart,
   [`adaptant-labs/vin-decoder-dart`](https://github.com/adaptant-labs/vin-decoder-dart) (**Apache-2.0**).
3. **Bridge to the service lane if the client owns it.** [`mickeyl/LTSupportAutomotive`](https://github.com/mickeyl/LTSupportAutomotive)
   (**MIT**, 257★) carries **OBD2 *and* VIN** in one library, linking this plane to the KB's held
   diagnostic-access plane (freeze-frame and DTC evidence alongside the photos).
4. **Damage localisation, and then stop.** [`artemxdata/Car-Damage-Assessment-AI`](https://github.com/artemxdata/Car-Damage-Assessment-AI)
   or [`ReverendBayes/YOLO11m-Car-Damage-Detector`](https://github.com/ReverendBayes/YOLO11m-Car-Damage-Detector)
   (**MIT** both) locate and classify damage regions.

> 🔴 **THE STOP LINE, and it is the whole architectural point of this pattern. The pipeline ends at
> "damage located". It does not price anything.** Pricing requires **ACES/PIES** parts data and
> **Audatex/Mitchell/CCC** labour times — licensed, **revocable**, non-transferable reference data.
> The deliverable boundary is drawn exactly where the free register ends (**N69**). Cross it and the
> deliverable becomes un-shippable, not merely expensive.

**Refusals.** (a) No structural-damage conclusion from photos — hidden damage beneath panels and
pre-existing conditions are documented limits of photo-only assessment, so the output is a **referral**,
not a determination. (b) Anonymisation is **not** optional per region; one pipeline, gate always on.
(c) `nicolasmetallo/car-damage-detector` (MIT, 146★) is cited for provenance only — **HEAD 2018**.
(d) Do **not** use [`IBM/watson-vehicle-damage-analyzer`](https://github.com/IBM/watson-vehicle-damage-analyzer):
genuine Apache-2.0, but it requires **IBM Watson Visual Recognition, a withdrawn service** (**N72**).

---

## P51 🆕 — **Reference-data procurement as a delivered artefact** (P13's licence audit, extended from code to DATA)

**When to use.** Before architecture on any claims, estimating, parts or aftermarket-catalogue engagement.
This pattern exists because **this plane's "can we ship it?" is a procurement question, not a text
question** — the same shape cycle 8 found in OSMC-PL, now generalised (**N70**).

**The deliverable is a signed matrix**, one row per data source, four columns: *what it permits* ·
*what it forbids downstream* · *what dies if the subscription lapses* · *who must sign*.

| Source | What to resolve | The trap |
|---|---|---|
| **ACES / PIES** (Auto Care Association) — VCdb, Qdb, PCdb, PAdb | Does the client hold a current subscription, at member or non-member rate? Which agreement version (a 2025-02-28 version exists; the framework was under structural revision)? | 🔴 The grant is *"limited, **revocable**, non-exclusive, non-transferrable, non-assignable"*, and **a third party must itself become an "Authorized Contractor" under a Limited Use License Agreement. GLOBANT IS THE THIRD PARTY** — the client's subscription does not cover the integrator. **Revocable** also means a shipped deliverable can be switched off. |
| **ACORD** (insurance messaging) | Which membership class, and note the price is set by **the client's own gross revenue**. Is the **APAC pilot's $2,500 creditable fee** the cheaper entry? Are **Forms** needed as well (separate track; Advantage Plus fees lowered June 2026; Big "I" members under $50M P&C revenue get a free Forms EULA)? | No published fee schedule for core P&C/L&A standards — **the price is a negotiation, so it must be a project assumption with an owner, not a TBD.** |
| **Incumbent estimating vendor** (CCC · Solera/Qapter · Tractable) | The **derived-data clause**: who owns the estimate output, and may it be used to train or evaluate anything? | The oligopoly's contract usually governs the output as well as the service. **This decides whether P49's evidence harness is even permitted** — resolve it before promising P49. |
| **Claim-photo corpus** | Consent basis and retention, per region (GDPR / LGPD / state law) | Photos arrive with faces and plates. **P50's anonymisation gate is the control**, and it belongs in this matrix as a stated mitigation. |

**Why it is billable on its own.** This is **P19's shelf audit specialised to data**, and on this plane it
is the *first* deliverable rather than a due-diligence afterthought: a client who has not resolved the
Authorized Contractor question has an architecture that cannot legally ship, and they usually do not know
it. The audit is cheap, fixed-price, and it de-risks everything downstream.

**Fleet-wide note.** The same gate shape sits in front of **OSMC** (Modelica), **ASAM** (automotive
standards), **Auto Care** (parts) and **ACORD** (insurance) — four consortia, three industries, and
**three of the four price the licence against the buyer's own size**. Run this pattern in any industry
whose core register is maintained by a consortium.


## P52 🆕 — **The Euro 7 energy & emissions evidence pipeline** (permissive physics, copyleft kept behind a process boundary, and a stop line before the dossier)

**Why it sells, and why now:** **Euro 7 — Regulation (EU) 2024/1257 — applied to new EU M1/N1 type approvals
on 29 November 2026.** It covers **brake particulates, tyre abrasion and battery durability**, so it binds
battery-electric programmes too (N80). There is **no open artefact for any of those three legs** (Layer R4),
and the EU's own type-approval simulator is **EUPL-1.1 and unmaintained since 2023**. The client has a live
obligation and the market has no product.

**The wiring, named:**

| Step | Artefact | Licence | Role |
|---|---|---|---|
| 1. Vehicle energy model | [NatLabRockies/fastsim](https://github.com/NatLabRockies/fastsim) | ✅ Apache-2.0 | Powertrain energy & efficiency over a duty cycle, ICE→HEV→PHEV→BEV. Default branch **`fastsim-3`** (N90). |
| 2. Link-level energy | [NatLabRockies/routee-powertrain](https://github.com/NatLabRockies/routee-powertrain) | ✅ BSD-3 | Turns a vehicle model into per-road-link energy. |
| 3. Network / duty-cycle context | [NatLabRockies/routee-compass](https://github.com/NatLabRockies/routee-compass) | ✅ BSD-3 | Energy-aware routing — generates realistic duty cycles instead of assuming WLTP. |
| 4. Traffic & emission factors | [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | ⚠️ **EPL-2.0** | HBEFA/PHEMlight emission modules. 🔴 **Runs as a separate process behind an interface — see the boundary rule below.** |
| 5. Inventory roll-up | [atmoschem/vein](https://github.com/atmoschem/vein) | ✅ MIT *(via `DESCRIPTION`, N83)* | Fleet/region emissions inventory. Brazilian-authored, maintained. |
| 6. Evidence artefact | this KB's **P14** assurance pattern + **P13** inventory | — | Dated, instrument-named evidence the client's technical service can read. |

🔴 **The architectural decision that is the pattern, not a footnote: EPL-2.0 is file-level copyleft.**
Modifications to SUMO's **own files** must be released; a **separate module that calls it** need not be. So
SUMO runs **as its own process behind a stable interface** (TraCI/libsumo), and no Globant or client code is
ever vendored into SUMO's tree. Decide this on day one — retrofitting a copyleft boundary after the fact is
the expensive version of this engagement. The same rule, more strictly, applies to **CO2MPAS (EUPL-1.1)**:
reciprocal licence, so it sits with the GPL, not with MIT (N85).

**Written refusals — five, and each exists because omitting it would manufacture a duty or a capability:**

1. **Does not claim WLTP or RDE equivalence.** The pipeline produces **engineering estimates**. The
   certified path runs through a **technical service**, and for EU CO2/NEDC correlation through **CO2MPAS**.
2. **Does not produce brake-particulate or tyre-abrasion numbers.** Euro 7's new legs have **no open
   measurement artefact at all** — this is a declared gap, and inventing a number here would be the worst
   possible failure on this plane. The pipeline **ends at energy and exhaust**.
3. **Does not redistribute CO2MPAS output, or CO2MPAS-derived code, under a permissive licence.**
4. **Does not assert a battery-durability result** from a consumption model; durability is a measured
   property, and the KB's held charging/EV estate is where that data lives.
5. **Does not sign the dossier.** The agent proposes; a **technical service and the approval authority**
   decide. (Same refusal shape as the claims plane's "a licensed adjuster signs".)

## P53 🆕 — **The four-of-five fleet-CO2 compliance engine** (and the region it deliberately omits, with the reason in the proposal)

**The insight that makes it a product rather than four spreadsheets:** EU 2019/631, China CAFC, India CAFE-3
and Brazil PROCONVE L8 all compute a **sales-weighted corporate fleet average**. It is the **same arithmetic
with different coefficients, credits and dates** — so one engine with the rule set **as data** serves four
regimes. The US federal regime is the odd one out: GHG standards **repealed 12 Feb 2026**, CAFE weakened with
**EVs excluded from the baseline** and **credit trading eliminated** (N81).

**Parameterise, never hardcode — every one of these has a scheduled change:**

| Regime | Rule-set parameters | Dated change to carry |
|---|---|---|
| **EU** | 2019/631 targets + Euro 7 type-approval gate | New types **29 Nov 2026**; all new **29 Nov 2027** |
| **China** | CAFC + NEV dual credit; NEV credit **48% (2026)**, **58% (2027)** | Proposal to **remove the multiplier** and require equivalent fuel consumption in electric driving from **2028.01** |
| **India** | CAFE-3, **3.0× EV super-credit**, **no NEV mandate** | In force **Apr 2027**, window closes **Mar 2032**; ~113 → ~77 g/km by FY2031-32 |
| **Brazil** | PROCONVE L8, sales-weighted corporate averaging | RDE limit **2× lab → 1.5× in 2027**; full phase-in **2029** PV / **2031** LCV |
| **US federal** | — **module deliberately absent** | No federal fleet-average obligation to compute |
| **US / California** | **CARB slot: present, empty, dated** | Waiver litigation unresolved — stay denied 5 Oct 2026, district stay 20 Oct 2026, Senate appeal 4 Nov 2026 |

**Why the omission is a selling point, not a gap:** stating in the proposal *why* there is no US federal CO2
module — with the instrument and the date — demonstrates exactly the regulatory literacy the client is
buying. Shipping a US module that computes a repealed obligation is the failure mode.

**Written refusals:** (1) does not forecast litigation outcomes — the CARB slot is built empty and dated;
(2) does not treat the China figures as primary (they are DieselNet-sourced, finalised 2025.11 — verify
against MIIT before contracting); (3) does not resolve the India 77 vs 78.90 g/km conflict — **both are
carried, with sources**; (4) does not file anything: the engine computes and evidences, a regulated entity
submits.

## P54 🆕 — **Licence triage for scientific & regulatory code, as a delivered artefact** (P13's audit extended to ecosystem conventions and publisher class)

**Why this is a separate pattern:** on this plane a licence audit run with the KB's previous method would
have produced **three wrong answers in one pass** — rejecting two genuinely MIT artefacts, and publishing a
false "unlicensed" against a 109★ government model. Scientific and regulatory code does not follow the
conventions that commercial open source does. **This is a billable diligence artefact, and it is cheap.**

**The step list, each step earned by a specific failure this pass:**

1. **If it is an R package, read `DESCRIPTION:License`.** The `LICENSE` file may be a **62-byte copyright
   stub** — `atmoschem/vein` declares `License: MIT + file LICENSE` in the manifest while GitHub reports
   **NOASSERTION** (N83). Generalises to the whole R ecosystem, which dominates emissions modelling.
2. **Probe licence paths case-insensitively.** `USEPA/EPA_MOVES_Model` serves its licence at **`License.txt`**;
   an uppercase-only probe returns a **false "no licence"** (N89). `raw.githubusercontent.com` is
   case-sensitive.
3. **Cross-check two independent instruments and treat disagreement as your own error.** GitHub's
   `NOASSERTION` contradicting a "no licence" byte probe is what caught step 2. **The probe is wrong until
   proven otherwise.**
4. **Compare word count, not byte length.** Standard MIT ≈ **168 words**; `climatiq-mcp-server` is 1,157 B
   (vs a 1,066–1,074 B cluster) purely from **indentation**, at 169 words (N84). Digest = exact clearance;
   word count = family identity; byte length = neither.
5. **Do not require a family title line.** `routee-compass` is a genuine **BSD-3** opening at
   `Copyright 2023` with no title; verify by **clause structure and prose** (3 numbered clauses +
   no-endorsement), and count **bullets as well as numbers**.
6. **Check for a licence that is only a *reference*.** MOVES is *"licensed pursuant to the GNU General Public
   License (GPL)"* with **no version and no body** — GPL-2 and GPL-3 are incompatible, so the obligation is
   **undetermined** and the artefact cannot be cleared without counsel (N89).
7. **Resolve the owner's current identity from the README, not the URL.** NREL is now **`NatLabRockies` /
   "National Laboratory of the Rockies"**, with copyright held by **"Alliance for Energy Innovation, LLC"**;
   `ls-remote` on the old path returns **LIVE** because GitHub redirects silently (N86). **A URL can be live
   and wrong at once.**
8. **Resolve the default branch by symref** before composing any raw URL — `fastsim-3` and `developer` are
   real default branches on this plane (N90).
9. **Record the publisher's class, because it predicts the outcome** (N82): regulator (EUPL / GPL-by-reference
   / nothing) vs national lab (permissive) vs academic (permissive, manifest-declared) vs agency data team
   (MIT).
10. **Record whether the grant is reciprocal.** **EUPL and EPL-2.0 both are**, and both sit on this plane's
    critical path — so this is an architecture input (P52), not a paperwork step.

**Deliverable:** a signed matrix, one row per artefact — grant, version, how it was established, reciprocal
yes/no, required runtime and whether that runtime still exists, owner's current legal identity, default
branch. **It is the artefact that makes P52 and P53 contractable.**


## P55 🆕 — Circularity accounting spine: **adopt the accounting, build the operations, rent the data**

**Plane:** vehicle circularity (seventh pass, 2026-11-30). **Why this pattern exists:** the ELV *operations*
tier is empty at any licence and any star count — three independent measurements — while the *accounting*
tier is large, maintained and permissive (**N92**). So the architecture is not "customise the platform" and
not "build everything"; it is a split, and the split line is where the open substrate stops.

**Wiring, named artefacts and licences byte-read 2026-11-30:**

| Step | Artefact | Licence | Role in the spine |
|---|---|---|---|
| 1. Engine | [ccomb/volca](https://github.com/ccomb/volca) **Apache-2.0** (11,357 B) | permissive | LCA engine with CLI/HTTP/Python/**MCP**. The agent surface and the compute in one artefact. Reads EcoSpold 2/1, SimaPro CSV, ILCD, openLCA JSON-LD, Brightway Excel. |
| 2. Framework | [brightway2](https://github.com/brightway-lca/brightway2) + [brightway2-calc](https://github.com/brightway-lca/brightway2-calc) + [brightway2-io](https://github.com/brightway-lca/brightway2-io) **BSD-3** | permissive | Where bespoke method code lives. `brightway2-io` is the component that touches licensed data — isolate it. |
| 3. Scenario projection | [polca/premise](https://github.com/polca/premise) **BSD-3** (pushed 2026-11-30) | permissive | Projects the inventory onto a future year. **Required**, because every target on this plane is dated (2027 Brazil, 2028 EU application, 2032 EU content). |
| 4. Regionalisation | [CIRAIG/Regioinvent](https://github.com/CIRAIG/Regioinvent) **BSD-3** | permissive | Makes a global dataset answer a **regional** question — the NA/EMEA/APAC/LATAM split this KB is organised around. |
| 5. Fleet material model | [IndEcol/RECC-ODYM](https://github.com/IndEcol/RECC-ODYM) **MIT** on [ODYM](https://github.com/IndEcol/ODYM) **MIT** | permissive | Dynamic stock-and-flow for a vehicle fleet. **Closest existing artefact — start here, do not start from nothing.** |
| 6. Time-explicit claims | [bw_timex](https://github.com/brightway-lca/bw_timex) **BSD-3** | permissive | Turns "15% by 2032" into a time-explicit computation rather than a spreadsheet assertion. |
| 7. Template for the missing piece | [NatLabRockies/PV_ICE](https://github.com/NatLabRockies/PV_ICE) **BSD-3** | permissive | The solar-PV circularity mass-flow model. **Read it before writing the vehicle one** — the stock-and-flow mathematics is not PV-specific. |
| 8. Developer agent | [JonasKlimt/ie_mcp](https://github.com/JonasKlimt/ie_mcp) **BSD-3** | permissive | MCP over the installed source/docs of 56 industrial-ecology packages. Raises delivery speed on an unfamiliar stack; **not** a client-facing agent. |

**Kept outside the product boundary, deliberately:** `olca-app` / `olca-ipc.py` (**MPL-2.0**, file-level
copyleft → integrate across the **IPC** boundary), `activity-browser` and `pymrio` (**LGPL-3.0** → link,
never absorb), `pylcaio` (**GPL-2.0**), `country_converter` (**GPL-3.0**, and it enters builds
transitively — pin and review it).

🔴 **Never ship `polca/unfold` (AGPL-3.0).** It packs and unpacks scenario databases, so it sits exactly on
the data-distribution step; a hosted service that distributes databases through it triggers AGPL §13. **This
is the single highest-risk dependency on the plane.**

**Written refusals — the pattern does not do these, and each refusal has a reason:**

1. **It does not ship a life-cycle inventory database.** ecoinvent is a paid subscription; **the engine is
   Globant's and the data is the client's line item from day one** (N93). Discovering this in delivery is
   the failure mode this refusal exists to prevent.
2. **It does not assert a single EU recycled-content percentage.** `.europa.eu` is unreachable from this
   session, secondary sources conflict, and this KB's standing rule forbids citing a threshold without the
   Official Journal. The deliverable carries **the conflict**, parameterised — see **P56**.
3. **It does not produce a dismantling or depollution operations system as an adoption.** Nothing exists to
   adopt. If the client wants one it is **new development, scoped and priced as such.**
4. **It does not represent `ie_mcp` as a client-facing capability.** It is a developer-productivity tool
   over package documentation; selling it as a circularity agent would misdescribe it.

---

## P56 🆕 — Recycled-content and recyclability declaration harness, **parameterised by jurisdiction because the dates genuinely conflict**

**Plane:** vehicle circularity. **The problem this solves:** a client with EU and Brazilian exposure faces
**two different obligations with two different earliest dates, and the EU figures cannot currently be
verified against primary sources from this environment.** A harness that hard-codes one percentage produces
a confident, wrong number.

**The statutory projections, each labelled with its evidential status:**

| Jurisdiction | Obligation as measured | Earliest date | Evidential status |
|---|---|---|---|
| **EU** | Reg. (EU) 2026/1738, in force **13-Aug-2026**, general application **1-Sep-2028**, phase-in to 2036. Recycled plastic in new vehicle types; **≥20% of that recyclate from closed loop** (ELVs or parts removed in use) per the provisional text. | ⚠️ **Conflicting:** 15% from 1-Sep-2032 (one source) · 15% within 6 years of entry into force and 25% within 10 (two sources) · a separate 30% ELV plastics *recycling* target from 1-Jan-2032 | 🔴 **Secondary only.** `eur-lex.europa.eu` and `www.europarl.europa.eu` both fail DNS resolution here. **Record all three readings; adopt none.** |
| **EU (passport)** | Digital **Circularity Vehicle Passport**, content per **Art. 11**, third-party write access under **Art. 13(6)(c)** | **1-Sep-2032** | Secondary; distinct from the battery passport at 18-Feb-2027 (**N102**) |
| **EU (strategy)** | Manufacturer corporate **circularity strategy** | **1-Sep-2029** | ⚠️ One source, **no article number** — carried as unverified |
| **Brazil** | **MOVER, Law 14.902/2024** — demonstrate **80–95% of vehicle materials recyclable or reusable** | **2027** | Secondary (July-2026 commentary); ⚠️ **not read in the *Diário Oficial da União*** |
| **China** | Interim Measures on retired NEV battery recycling, effective **1-Apr-2026**; **"vehicle-body integration"** — a missing battery renders the vehicle incomplete | **in force now** | Secondary; MOFCOM revision of the 2019 ELV Detailed Rules announced Nov-2026 |
| **US / Canada** | **No federal ELV or EV-battery EPR regime** | — | Measured absence (**N100**): obligation arrives via customer/export requirements, not domestic law |

**Wiring:** P55's spine, plus a declaration layer. One bill of materials → `brightway2-io` →
material/mass composition per component → `premise` + `bw_timex` for the dated projection → `Regioinvent`
for the regional variant → a per-jurisdiction rule module that emits the declaration **with its evidential
status attached to every figure**.

**Deliverable:** a recycled-content and recyclability declaration, **per component, with provenance**, plus a
**delta report**: what the same vehicle declares under each jurisdiction, and **which figures rest on
secondary sources**.

**Written refusals:**

1. **It does not emit a single consolidated "compliant / non-compliant" verdict for the EU.** The thresholds
   are not primary-verified. It emits the computation and the three candidate thresholds.
2. **It does not treat "40% recyclable" and "recycled content" as the same quantity.** Brazil's MOVER
   measures **recyclability/reusability of materials**; the EU measures **recycled input content**. They are
   different physical claims and a single field for both fabricates compliance.
3. **It does not reuse the battery-passport data model for the Circularity Vehicle Passport.** Different
   instrument, different scope, five years apart (**N102**).

---

## P57 🆕 — Regulatory-overlap instrument note as the billable artefact (CRMA Art. 28 × ELV Annex VI)

**Plane:** vehicle circularity. **Why this is a pattern and not a footnote:** this pass measured the first
instance in this KB of **a practitioner publishing an unresolved regulatory-overlap question in a public
tracker, with article numbers, before any vendor has modelled the product group** — and that question names
exactly the artefact class nobody sells.

**The question, as recorded in [odal-node/dpp-core](https://github.com/odal-node/dpp-core) issue #425**
(open, opened 2026-10-08, labelled `blocked/legal-advice`, `compliance`, `type/decision`): **Art. 28(8) of
Reg. (EU) 2024/1252** (Critical Raw Materials Act) provides that where Union harmonisation legislation sets
recycling-information requirements for **permanent magnets**, those requirements apply *in place of* Art. 28.
Does Reg. (EU) 2026/1738 therefore displace Art. 28(3)–(7) for motor vehicles? The tracker argues **not
cleanly**: Annex VI point 2 of 2026/1738 covers some e-drive motor information but **not** everything
Art. 28(4) requires (responsible person's details, magnet chemical composition, coatings/glues/additives);
**Recital 37 says the Art. 28 labelling obligations apply**; and Art. 28(8) can be read **per requirement or
per product**, a choice that changes the answer.

**The pattern:** produce the **applicability analysis**, not the legal position.

| Step | What is produced | Boundary |
|---|---|---|
| 1 | An instrument register: every instrument touching the client's product group, with its dates and its evidential status | Reads public sources and public trackers |
| 2 | An **overlap matrix**: requirement × instrument × "displaced / additional / unresolved" | Marks unresolved as **unresolved**; does not resolve it |
| 3 | A data-model impact note: which fields the overlap adds or removes, and the cost of each reading | Engineering consequence, not legal advice |
| 4 | A watch list wired to the public trackers that carry the question | Monitoring, not representation |

**Written refusals, and the first is the one that keeps this pattern honest:**

1. **It does not answer the legal question.** The repository that raised it says it is blocked pending a
   lawyer's reading, and **this KB could not primary-verify Art. 28(8) or Recital 37 because `.europa.eu`
   is unreachable from this session.** The deliverable records the question, the readings and the
   consequences; **a qualified lawyer answers it.**
2. **It does not file, sign or submit anything on the client's behalf**, and it does not draft the client's
   position to a regulator.
3. **It does not present the tracker's reasoning as settled law.** It is cited as a practitioner's argument
   with its provenance, date and labels — which is also how it is recorded in **N103**.
4. **It does not promise that the overlap will be resolved before a programme milestone.** The honest
   planning input is that **both readings must be survivable**, which is a design requirement.

**Why a client pays for it:** the engineering cost of the two readings differs (three extra mandatory
fields per magnet-bearing component, or none), the decision cannot be deferred past data-model freeze, and
**the analysis is reusable across every product group the client sells into the EU.** This is the
**"evidential capability, not time saved"** structure that the legal KB's P66 named and the retail KB's P50
reproduced — **third appearance, third industry.**

---

## P40 🆕 — The inspection-regime platform, built on a regulator's MIT estate (the certificate generator is yours to write)

**Region:** EMEA-first (ITV / PTI), reusable in LATAM and APAC with regime substitution. **Plane:** Layer T.

**Why this pattern exists.** This KB has recorded an empty station-side platform tier five times. On this
plane the tier is **occupied by the regulator** (N91), so for the first time the recipe is *adopt a running
national system* rather than *build from nothing*.

**Wiring, named repo by named repo.**

1. **Take the domain model and the reference data — these are the expensive parts and they are MIT.**
   - [`dvsa/cvs-svc-technical-records`](https://github.com/dvsa/cvs-svc-technical-records) (MIT, ★4) — the
     vehicle technical-record entity the whole plane hangs off.
   - [`dvsa/cvs-svc-defects`](https://github.com/dvsa/cvs-svc-defects) (**MIT**, `master/LICENSE`) — **the
     defect taxonomy.** A national regime's machine-readable fail-reason catalogue. You would otherwise
     have to license or reconstruct this; it is the single highest-value artefact on the plane.
2. **Take the transactional services.**
   [`dvsa/cvs-svc-test-results`](https://github.com/dvsa/cvs-svc-test-results) (MIT file / ISC metadata —
   record both, per N96) for result lifecycle; `dvsa/cvs-svc-enquiry` for the read path;
   `dvsa/cvs-tsk-update-test-stations` for the station register;
   `dvsa/cvs-svc-authoriser` for API-gateway auth; `dvsa/cvs-svc-app-logs` for diagnostics.
3. **Take the tester UI as a shape.** [`dvsa/cvs-app-vtm`](https://github.com/dvsa/cvs-app-vtm) (MIT, ★9,
   pushed **2026-11-30**) — Angular, and current.
4. **⚠️ REWRITE the document generator. Do not fork it.**
   [`dvsa/cvs-svc-doc-gen`](https://github.com/dvsa/cvs-svc-doc-gen) produces test certificates and
   Ministry plates and carries **no licence grant** (15 probes, all negative — N94). Treat as
   all-rights-reserved. **This is a bounded, well-specified build**: the taxonomy that drives it is MIT, so
   you are writing a renderer against a known schema, not reverse-engineering a regime.
5. **Substitute the regime semantics.** The estate encodes **UK** classes, Ministry plates and DVSA defect
   categories. Map to ITV / verificación / ATS / shaken. **This mapping is the billable work; the
   architecture is free.**
6. **Put the AI layer above the taxonomy, never inside the certificate.** An agent that proposes a defect
   classification from technician notes and photographs, cites the taxonomy node, and **stops at a
   recommendation**. The certificate is issued by an authorised human — which on this plane is not a design
   preference but the thing the missing licence is telling you.

**Stated assumptions.** Node 18+/TypeScript, Serverless on AWS Lambda + API Gateway (the estate's actual
stack). Several services were last pushed in 2025 — adopt, expect to maintain.
**Human gate:** certificate issuance. **Non-negotiable.**
**Why a client pays:** they acquire a working national inspection back end and a defect taxonomy for the
cost of a regime mapping and one renderer.

---

## P41 🆕 — Post-repair ADAS calibration evidence pipeline (North America, aimed at the duty that is being created as the state check is withdrawn)

**Region:** North America. **Plane:** Layer T × Layer O (SOVD).

**The thesis, from N102:** the US is deleting the periodic state inspection and creating a **per-event
post-repair ADAS obligation** (H.R.6688, introduced 12 December 2025, directing NHTSA to set calibration
guidelines after **repair, modification or component replacement**). The buyer moves from the station to
the **repairer, the insurer and the used-car retailer**.

**Wiring.**

1. **Trigger:** a repair order touching a sensor-bearing component. Source it from the shop system; if
   there is none, the KB's P17 permissive-ERP route applies.
2. **Pre/post electronic state:** read DTCs, readiness and Mode 06 before and after the repair.
   **Licence fork, decided explicitly (N93):** for a **hosted/SaaS** deliverable use
   [`SenseiIssei/Caruspex`](https://github.com/SenseiIssei/Caruspex) (**MIT**, OBD-II **and OBD-on-UDS** —
   UDS matters here because ADAS ECUs are not on legislated OBD PIDs) or
   [`speed785/open-mechanic`](https://github.com/speed785/open-mechanic) (**MIT**, ★61). Use
   `barracuda-fsh/pyobd` (★1,291) **only** where **GPL-2.0** is acceptable in the delivery model.
3. **Standardised access, not self-diagnosis alone:** route through the **SOVD** gateway from `P37`. This
   is the aftermarket's own stated requirement (N99) and it is what makes the evidence defensible rather
   than vendor-specific.
4. **Recall cross-check at the same moment**, because the vehicle is already identified:
   [`theluckystrike/nhtsa-vehicle-recalls-vin-mcp`](https://github.com/theluckystrike/nhtsa-vehicle-recalls-vin-mcp)
   (**MIT**, MCP) over NHTSA's free API. ⛔ **Not** `amattu2/NHTSA-wrapper` (**AGPL-3.0**) in anything hosted.
5. **Emit a signed evidence bundle:** VIN, component replaced, pre/post electronic state, calibration
   procedure performed, operator identity, timestamp, open recalls at time of release. Borrow the assurance
   artefact structure from `P14`.

**Assumptions.** H.R.6688 is **introduced, not enacted** — sell the evidence bundle on insurer and
liability grounds today, with the bill as the direction of travel. **Human gate:** the technician signs
calibration completion; the agent assembles evidence and never attests to it.
**Why a client pays:** when the state sticker disappears, the liability does not — and the party who can
produce a per-event evidence trail is the party who can price the risk.

---

## P42 🆕 — The 2 December boundary inventory, and the cross-border six-month certificate (EMEA, and the fuse is two days)

**Region:** EMEA. **Plane:** Layer T.

**Why now, precisely.** File **2025/0097(COD)** reaches a trilogue on **2 December 2026** that the Irish
Presidency expects to be conclusive, with three points still open: **digitalised vehicle registration
certificates**, **shorter intervals for vehicles over 10 years old**, and **the odometer question** (N98).
`P20` established that an inventory of *where a client sits relative to an unsettled boundary* is sellable
**because** the text is unsettled. Here the window is days, not quarters.

**Deliverable A — the scope inventory.** For each of the client's systems, state: is it inside revised PTI
scope under each of the three open resolutions; what evidence would the test demand; and what changes if
the >10-year interval tightens. Anchor every row to **Directive 2014/45/EU** as amended, plus the
**PM/NOx**, **airbag** and **mandatory recall** checks in Parliament's position, and the **six-month
temporary certificate** for an inspection performed in another Member State.

**Deliverable B — the cross-border certificate exchange, which is a real build.** A six-month
cross-recognised certificate requires: issuance in state A, validation in state B, revocation, and an audit
trail. Compose:
- `dvsa/cvs-svc-technical-records` + `dvsa/cvs-svc-defects` (MIT) for the vehicle and defect model;
- the **DVSA MOT History API** bulk/delta endpoint (`/v1/trade/vehicles/bulk-download`) as the worked
  example of distributing national inspection history at scale — 🔴 confirm the **OGL v3.0** claim, which
  this KB could **not** verify on a DVSA page, and note **only DVSA/DVA-NI rows carry pass/fail results**;
- **Chile's C.H.I.e as the reference implementation** (N103): an electronic certificate already substituting
  for a physical inspection, in force since the **18 June 2026** decree. **Bring this to the EMEA
  conversation — it does not know it has a precedent.**

**Deliverable C — the odometer leg.** The odometer question is on the 2 December table and
[`Garcy99/OpenOBD`](https://github.com/Garcy99/OpenOBD) (**MIT**) already implements
**odometer-and-VIN consistency across modules** — cross-module disagreement is the detectable signature of
tampering. ★0, so treat it as a reference implementation to harden, not a dependency to ship.

**Human gate:** the inventory is advice; no filing is made by an agent.
**Why a client pays:** the three open points are software questions, and after 2 December the inventory
becomes a compliance project with a fixed answer instead of an option with a choice.

---

## P43 🆕 — India ATS: the inspection application the rules describe (APAC, greenfield and mandatory)

**Region:** APAC (India). **Plane:** Layer T.

**The requirement is written in a gazette, not inferred.** The **Central Motor Vehicles (Sixth Amendment)
Rules, 2026** (gazette ref. **CG-DL-E-12052026-272469**, 12 May 2026) require that **light-motor-vehicle
fitness be done only through an Automated Testing Station**. Secondary reporting (labelled; internally
inconsistent on the issue date) adds: **10-second geo-tagged video via a central mobile app**, **slot
booking gated on real-time validation of insurance, permit and PUC**, **five-year** fitness cycle for
non-transport vehicles, **six-month retention of all logs, photos and videos for audit** (N101).

**Wiring.**

1. **Back end: `P40`, with CMVR semantics substituted for MOT semantics.** `dvsa/cvs-svc-technical-records`
   + `dvsa/cvs-svc-defects` + `dvsa/cvs-svc-test-results` (all MIT) give the record, taxonomy and result
   model. Rewrite the certificate renderer (N94).
2. **Capture app:** geo-tagged 10-second video with device attestation and a tamper-evident hash chain,
   because the retention duty is an **audit** duty — the artefact must be defensible six months later.
3. **Booking gate:** real-time validation against insurance, permit and PUC registers. This is three
   integrations and a policy decision about what happens when a register is down; that decision is where
   the client's risk lives, so surface it rather than defaulting it.
4. **Gate-side identification:** [`marvinraichur/ANPR`](https://github.com/marvinraichur/ANPR) (**MIT**,
   ★0) — YOLO plate detection + Tesseract OCR, already aimed at **vehicle-age and PUC compliance**, which
   is the Indian enforcement workflow. ★0: a starting point, not a dependency.
5. **The agent layer, where it is defensible:** classify a defect from technician notes plus the captured
   video frame, cite the taxonomy node, and **recommend**. The six-month audit duty makes the citation the
   product — an unexplainable verdict is a liability, not a feature.

**Assumptions.** Operational detail rests on one secondary source with conflicting dates — **verify against
the MoRTH gazette before build**. No open ATS platform exists to fork (declared gap 3).
**Human gate:** the fitness determination. **Why a client pays:** the regime is mandatory, dated, and
describes an application — geo-tagged video, a central booking app, three-register cross-validation and an
evidence-retention duty — rather than a garage. It is the clearest greenfield on this plane in any region.

---

> ### ⚠️ Numbering-integrity defect found on 2026-12-01 (not introduced by this pass)
>
> This file contains **four duplicated recipe IDs**. `P40`, `P41`, `P42` and `P43` each appear
> **twice**: once in the software-update / cockpit / FMI run (lines ~1798–1954) and again in the
> periodic-inspection run added on 2026-11-30 (lines ~2592–2711). The numeric maximum in the file is
> **P57**, so the 2026-11-30 pass restarted the sequence instead of continuing it.
>
> **This pass therefore numbered its recipes P58–P61**, continuing from the true maximum, and did
> **not** renumber the colliding blocks. Renumbering them is not safe to do blind: existing
> cross-references (e.g. "the P42 scoping inventory" in this file, and `P46` references in
> `agents/top.md` and `intel/trends.md`) resolve to the **earlier** occupants of those IDs, and each
> reference has to be read to see which recipe it means. Left as a deliberate, documented cleanup
> for a pass that can do it reference-by-reference.
>
> **Rule for future passes:** take the next ID from
> `grep -oE '^## P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`.
> A `tail -3` on the raw grep returns *file order*, not numeric order — which is exactly how the
> collision happened, and it nearly happened again this pass.

---

## P58 🆕 — The `.DDD` evidence ledger (EMEA, and the signature check is the product)

**Duty:** EU drivers' hours (Reg. 561/2006, as amended by 2020/1054) + the tachograph record
(Reg. 165/2014), **plus** working time (Dir. 2002/15/EC) — which is a *separate* duty with separate
arithmetic. Live trigger: LCVs over 2.5 t in international carriage/cabotage came into scope
**1 July 2026**.

**Wiring:**

1. **Acquire** — [Cautus76/tachograph-card-downloader](https://github.com/Cautus76/tachograph-card-downloader)
   (MIT, 1,065 B `b4122c0a67a7`) for Gen1/Gen2 driver-card pulls; vehicle-unit files arrive from the
   operator's existing telematics (`traccar/traccar`, Apache-2.0, already in this KB).
2. **Decode and verify** — [way-platform/tachograph-go](https://github.com/way-platform/tachograph-go)
   (MIT, Go SDK) as the service base, with
   [Syax89/DDDTachograph_Reader](https://github.com/Syax89/DDDTachograph_Reader) (MIT) or
   [assettrackhq/dddparser](https://github.com/assettrackhq/dddparser) (MIT) for
   **signature verification**.
   🔴 **Make signature verification a HARD GATE, not a warning.** An unverified `.DDD` is not a
   weaker record — it is **not a record**. A ledger that silently accepts unsigned files is worse
   than no ledger, because it manufactures confidence in inadmissible evidence.
3. **Judge** — [rucinpk/driver-hours](https://github.com/rucinpk/driver-hours) (**Apache-2.0**,
   11,358 B `cfc7749b96f6`): the only repo found that computes **561/2006 and 2002/15/EC
   separately**. Keep them separate in the output too; a combined "compliance score" is unappealable.
4. **Expose to agents** — [CSOAI-ORG/meok-eu-mobility-package-mcp](https://github.com/CSOAI-ORG/meok-eu-mobility-package-mcp)
   (MIT) for 561/2006 hours and the 4-week return-to-base obligation over MCP.
5. **Differentially test** against [traconiq/tachoparser](https://github.com/traconiq/tachoparser)
   — **AGPL-3.0, so run it as a separate oracle process and never link it into the deliverable.** It
   is the only implementation with **Gen2 v2**; use it to find where your MIT path is wrong, and
   budget for the Gen2 v2 gap you will find.

**Output:** a per-driver, per-period **evidence pack** — the signed source file, its verification
result, the two arithmetic verdicts, and the specific article cited — not a dashboard. Enforcement
has moved to **DSRC remote screening**, so the artefact must survive being read without a human present.

**Licence boundary:** MIT/Apache throughout the shipped path; AGPL strictly out-of-process.
❌ **Do not touch [Yasuke2000/tachoviewer](https://github.com/Yasuke2000/tachoviewer)** despite its
Belgian compliance checks and fine calculator: **BSL-1.1, non-commercial only, converts to MIT on
2036-04-17.**

---

## P59 🆕 — The registered-device reconciler (North America, and it is deliberately *not* an ELD)

**The gap this fills.** US ELD compliance attaches to a **vendor-self-certified, FMCSA-registered
device**, which FMCSA can revoke. On **2026-11-12 alone, 133 devices were removed** from the
Registered Devices List (121 revoked + 12 self-revoked), and from **2026-03-15** carriers still
running an earlier revoked batch were "considered as operating without an ELD" — an out-of-service
exposure created by someone else's paperwork. **No open artefact reconciles an installed fleet
against that register** (`driver card tachograph fleet compliance mcp` → 0 repos).

**Wiring:**

1. **Inventory** — installed ELD **make, model and firmware** per power unit, joined from the
   maintenance system and `traccar`-style telematics (Apache-2.0).
2. **Watch the register** — poll the FMCSA **Registered** and **Revoked** device lists on a schedule;
   store each snapshot **immutably with its retrieval date**, because the authoritative fact is
   *"this model was listed as revoked on this date"*, and that is what an audit argues about.
3. **Diff and age** — emit a worklist: unit → device → date it left the register → replacement
   deadline → days remaining. Sort by deadline, not by severity.
4. **Assemble the pack** — per unit, the evidence that a compliant device was fitted *before* the
   deadline, plus the **data-transfer instruction sheet** (still required after the 2026-07-22 rule
   rescinded the in-cab operator's manual).
5. **Report as exceptions, not a dashboard** — the deliverable is "these 14 tractors must be
   re-fitted by the 9th", not a compliance percentage.

🔴 **State plainly in the SOW that this is not an ELD and does not become one.** An unregistered
implementation cannot be compliant no matter how correct its arithmetic — that is the structural
reason NA has no open supply here. This product sits *beside* the certified device and manages the
risk the certification regime creates.

⚠️ **Re-check before quoting:** the eDVIR final rule (reported February 2026, with a reported
**2027-01-01** device/gateway sync deadline) is **vendor-blog-only** at the time of writing. If real
it is a dated obligation and belongs in this recipe's scope.

---

## P60 🆕 — The VAHAN fitness-gate pre-check (APAC / India, and it joins two planes of this KB)

**Duty:** CMVR **Rule 125H** — VLTD + emergency button. The enforcement instrument is **not a fine**:
following the Supreme Court's May 2026 direction, **no public service vehicle gets a fitness
certificate or permit unless its VLTD and emergency button are verified and reflected on VAHAN**.
Baseline compliance was reported at **under 1%**, and on **2026-09-15** the Court ordered every state
and UT to file a Rule 125H status report.

**Why this is one engagement and not two:** the fitness certificate is the instrument this KB
documented in **pass 18 (periodic inspection / roadworthiness)**. In India the telematics duty and
the roadworthiness duty **settle in the same queue, in VAHAN**. Build the integration once.

**Wiring:**

1. **Fleet register** — vehicle → registration date (the **2018-12-21** retrofit cut-off matters) →
   permit type → **fitness-certificate expiry**.
2. **Device provisioning state** — per vehicle: VLTD fitted, AIS-140 conformity reference, emergency
   button tested, **and whether that state is reflected in VAHAN** — which is the only state that
   counts. Expect the local device layer to be a **vendor SDK**: the only implementation found,
   [QuecPython/AIS-140](https://github.com/QuecPython/AIS-140), is **Quectel proprietary** (610 B
   `d4b4d4869c66`) despite a `NOASSERTION` label, so **budget a commercial device-SDK dependency
   from day one** instead of assuming an open protocol stack.
3. **Join to the inspection calendar** from pass 18 and rank by **certificate-expiry date**, because
   that is when non-compliance actually bites.
4. **Output** — a dated remediation queue per depot, plus the per-vehicle evidence bundle a state
   transport office will ask for, and a roll-up matching the state compliance report format.

⚠️ **Scope caveat to settle with the client before pricing:** whether **goods carriages** are
uniformly in scope is **unresolved** — sources conflict between "all commercial vehicles" and
"phased and state-driven", and Kerala (all commercial vehicles) differs from Odisha (PSVs, national
permit, hazardous goods). **Scope per state, not per country.**

❌ **Do not sell a format implementation in Japan.** The 改善基準告示 limits bind hard (**annual
3,300 h**, monthly 284 h, daily 13 h, 9 h hard rest floor) but **no mandated digital-tacho schema was
located**. The Japanese engagement is **duty-time optimisation against those caps**, not record
decoding.

---

## P61 🆕 — The cronotacógrafo conformity & retention warden (LATAM / Brazil)

**Duty:** Resolução CONTRAN **938/2022** (device technical specs; revoked Res. 92/1999) + Resolução
CONTRAN **993/2023 Annex I** technical notes (the mandatory-fitment list, replacing Res. 912/2022) +
**INMETRO/RBMLQ metrological verification** of the device as a regulated measuring instrument.

**The two independent failure modes nobody has joined up:**

1. **A lapsed INMETRO verification while the device still works.** The unit records perfectly and is
   nonetheless not a legal instrument. This is a **date problem**, not a telemetry problem, and it is
   invisible to every fleet platform in `verticals/solutions.md`.
2. **The post-crash evidence duty.** Under Res. 938 the **last 24 hours of vehicle operation data
   must remain available to the authorities for one year** after a crash — a window an ordinary
   90-day retention policy silently destroys. Seizure of the device additionally requires **written
   justification** from the authority, which is itself a document to capture.

**Wiring:**

1. **Fitment determination** — evaluate the Res. 993/2023 Annex I tests **separately and show the
   working**: **CMT ≥ 19 t**, **PBT > 4,536 kg**, **capable of > 60 km/h**. ⚠️ Confirm each threshold
   against Annex I; they are secondary-sourced here.
2. **Conformity table with validity intervals** — device → INMETRO verification date → expiry →
   RBMLQ body. Use [lfeabreu/cronotacografoAPI](https://github.com/lfeabreu/cronotacografoAPI)
   (**GPL-3.0** 35,149 B `3972dc9744f6`) as the register-lookup reference — **copyleft, so run it
   out-of-process** — or implement the lookup fresh.
   ⚠️ [mcp-dir/inmetro_cronotacografo-mcp](https://github.com/mcp-dir/inmetro_cronotacografo-mcp) is
   **MIT but platform-hosted, pay-per-query with prepaid credits**: the licence is free, **the data
   access is not**. Price it as a vendor dependency, not as open source.
3. **Retention index with no holes** — per vehicle, prove the 24-hour pre-crash window exists and is
   **intact for a full year**; alert on gaps **before** they are needed, since after a crash it is
   too late to re-create them.
4. **Crash-triggered sealing** — on an incident, freeze the window, stamp it, and attach the
   authority's written justification if the device is seized.
5. **Output: an exceptions report**, not a dashboard — expiring verifications, retention gaps, and
   vehicles whose fitment determination changed.

**Analogue-era note:** [jbr121/CRONOTACOGRAFOS](https://github.com/jbr121/CRONOTACOGRAFOS)
(**no grant**, pushed 2026-11-29) is the only artefact in this plane that reads **analogue discs**.
Brazilian fleets still hold analogue history; if a client does, that code is the only prior art — and
it needs a licence conversation with its author before any use.

---

## 🧭 Cross-cutting lesson — **the published format is the moat, and only a format invites open source**

Four regions, one duty, four regulatory designs — and the open-source supply tracks the **artefact
the regulator publishes**, not the strictness of the rule:

| What the regulator publishes | Region | Permissive open supply |
|---|---|---|
| **A file format** (`.DDD` / Annex IC, signed) | EMEA | **8 permissive repos**, 5 pushed within 90 days, 1 MCP server |
| **A device register** (self-certified, revocable) | North America | **None shippable** — 1 abandoned attempt (2018), a bootcamp curriculum |
| **Numeric limits only** | Japan | **Zero** |
| **A device spec + a certificate gate** | India | **One proprietary vendor SDK** |
| **A metrological approval regime** | Brazil | **3 local repos, 2 unusable as delivered** |

**The mechanism.** A format is a *specification anyone may implement*, so volunteers implement it and
the permissive tier appears. A **register** or a **certificate gate** makes conformity attach to an
**accredited artefact** rather than to correct behaviour — so a correct open implementation is still
non-compliant, and the only viable builders are accredited vendors. **Strictness is irrelevant**:
Japan has the hardest numeric limits located anywhere in this KB and produces nothing, because there
is no schema to write code against.

**How this refines the earlier patterns.** healthcare c16 established *"whoever publishes the norm
licenses it well"*; travel c18 narrowed it to *"only when the normaliser actually publishes"*;
education c19 found the obliged party publishing nothing at all. **This lesson names what must be
published for open supply to exist: not the rule, the file format.** A regulator can publish the
entire rulebook and still produce an empty ecosystem.

**How to use it when qualifying an engagement.** Ask one question first — *what artefact does the
regulator publish?*

- **A format** → the open tier exists. Your value is **evidence, verification and the appeal-proof
  pack**, because parsing is already commodity. Check licences hard: in this plane the mature parser
  is **AGPL** and the permissive ones are weeks old.
- **A register** → the open tier cannot exist. Your value is **reconciliation against the register**
  and managing the risk that someone else's certification creates. Say in writing that you are not
  building the certified device.
- **Limits only** → there is nothing to implement. Your value is **optimisation against the limits**.
- **A certificate gate** → the duty settles in the **certificate queue**, so join it to whatever
  else settles there (in India, the roadworthiness plane of pass 18) and expect a commercial device
  SDK in the stack.

**And the boundary that pattern 19 drew still holds here.** The agent **computes, assembles and
recommends**; a transport manager, a carrier safety official or a state transport office **issues**.
What survives a challenge is the **evidence pack** — which in this plane is also the cheapest thing
to build and the thing nobody has licensed.

---

## P62 🆕 — The R169 heavy-vehicle crash-record retrieval and privacy gate (EMEA, and the gate is the product)

**Numbering note.** IDs continue from the **true maximum, P61**, computed with
`grep -oE '^## P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`. File order is
**not** numeric order — that is what produced the documented P40–P43 collision in pase 18. The
collision above is still **not renumbered**, because existing cross-references resolve to the earlier
occupants of those IDs.

**The duty.** Reg (EU) 2019/2144 via Reg (EU) **2024/2220**: new types of **M2/M3/N2/N3** since
**7 Jan 2026**, all new vehicles from **7 Jan 2029**, technical requirements **UN R169** plus Articles
**3, 4 and 5** on retrieval, privacy and security. *(Secondary-grade.)*

**Step 0, and it is non-negotiable: the category router.** Before a single byte is parsed, resolve the
vehicle category and bind the instrument: **M1/N1 → UN R160** (Delegated Reg (EU) 2022/545);
**M2/M3/N2/N3 → UN R169**. Wrong branch means the wrong standard and the wrong test procedure. Vendor
documentation gets this wrong in public, so the router must assert the category from vehicle data,
never from a brief.

**Wiring, all permissive or weak-copyleft, licences byte-read:**

1. **Element vocabulary** — [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification)
   (MPL-2.0) to name every element once, so the same code serves R160 and R169 without a second schema.
2. **Signal definitions** — [cantools/cantools](https://github.com/cantools/cantools) (MIT) plus
   [ebroecker/canmatrix](https://github.com/ebroecker/canmatrix) (BSD-2-Clause) to ingest `.dbc`/`.arxml`.
3. **Retrieval transport** — [pylessard/python-udsoncan](https://github.com/pylessard/python-udsoncan)
   (MIT) for ISO 14229 (UDS); [linux-can/can-utils](https://github.com/linux-can/can-utils) under its
   **BSD-3-Clause** option (per-file SPDX — see `repos/foundations.md`) for the bus layer.
4. **Container** — [danielhrisca/asammdf](https://github.com/danielhrisca/asammdf) (**LGPL-3.0**; link,
   do not vendor) for ASAM MDF/MF4, or [sigmatactical-org/mdf4-rs](https://github.com/sigmatactical-org/mdf4-rs)
   (MIT) where a Rust service is preferred.
5. **The gate** — Articles 3/4/5 implemented as a **hard precondition**, not a report: authority to
   retrieve, purpose binding, integrity of the extracted record, and a retained proof that the pull
   itself was lawful. **A record retrieved outside this path is not a weak disclosure — it is not a
   lawful one.**
6. **Replay, optional and high-value in dispute work** —
   [pyoscx/scenariogeneration](https://github.com/pyoscx/scenariogeneration) (MPL-2.0) to express the
   recovered pre-crash window as linked OpenDRIVE/OpenSCENARIO, then
   [esmini/esmini](https://github.com/esmini/esmini) (MPL-2.0) to replay it.

**Licence posture.** Ship the MIT/BSD/Apache tier freely. MPL-2.0 is **file-level** copyleft and
LGPL-3.0 is **weak**: link them, return modifications to *those files*, never vendor their sources into
a proprietary binary. This is a materially easier posture than pase 19's AGPL-3.0 `OCA/fleet` base.

**Boundary.** The agent **computes, assembles and recommends**; the type-approval authority or the
responsible officer **discloses**. Do not build a decoder and call it compliance.

---

## P63 🆕 — The "if equipped" fleet inventory and consent reconciler (North America, and it is deliberately *not* a CDR)

**Why this exists.** 49 CFR Part 563 does **not** mandate fitment — it is an "if equipped" standard —
and **§563.12** makes the *download tool* a commercial obligation. So the two questions a US fleet
cannot answer are **"which of my VINs even has an EDR, at which element/rate tier"** and **"what did
this state's consent rule require on the date of this incident"**. Neither is a retrieval problem, and
retrieval is exactly the part the regulator has handed to commercial vendors.

**Build:**

1. **Tier split by build date.** The **Dec 2024 final rule** (`2024-29862`) took seven elements from
   **5 s @ 2 Hz** to **20 s @ 10 Hz**. Model the fleet as **two tiers**; never flatten them, because
   claiming 10 Hz resolution for a 2 Hz record misrepresents evidence.
2. **Element model** from Table I (3 mandatory) and Table II (4 conditional), expressed in **VSS**
   names so the same model serves P62 and P64.
3. **Consent gate as a closed, dated table per state** — owner consent or court order, with
   emergency-medical/research/repair exceptions; **Oregon** all registered owners; **Virginia**
   ownership surviving salvage transfer; **Connecticut** silent on salvage; **Washington** violation a
   misdemeanour; insurer-conditioning bars; **California** Veh. Code §9951. Snapshots must be
   **immutable and dated**, because the fact litigated is *"what did this state require on this date"*.
   Flag the state tier as stale-grade until re-verified against current statutes.
4. **🔴 Re-check before quoting:** FR `2026-09849` (2026-05-18), the eCFR correction at **91 FR 31368**,
   and notice `2026-05503` describing **15 essential + up to 30 additional** elements for
   **≤ 8,500 lbs GVWR**. If final, that element set **replaces** step 2.

**Say it in the SOW:** this deliverable **is not a CDR replacement, does not perform retrieval, and
does not certify a retrieved record.** Same discipline as pase 19's P59 ("it is not an ELD"), and for
the same reason — the regulated artifact is someone else's accredited product.

---

## P64 🆕 — The GB 39732 / AIS-192 element-set conformance matrix (APAC, and one schema is guaranteed to be wrong)

**The shape.** Four markets, four element sets, **one shared floor of 5 s of pre-crash data** (SAE, via
a US FR notice: Korea, Japan, China, EU, Russia).

**Build a matrix, not a schema:**

- **🇨🇳 China, GB 39732-2020 (M1)** — the only market with an explicit, dated **extraction** duty
  (all requirements including B-level elements and extraction for new type approvals from
  **2024-01-01**). Encode the testable conditions directly: lock on airbag/curtain deployment **or
  Δv ≥ 25 km/h within 150 ms**; non-volatile storage; independent power capability; **≥ 3 consecutive**
  events; anti-tamper and anti-deletion. Tier elements **17 A-level / 43 B-level**, B-level conditional
  on the vehicle having the function. Note the **GB/T 38892** video-recorder alternative path.
- **🇯🇵 Japan** — J-EDR (**Kokujigi 278/2008**) with **UN R160 incorporated 2021-09-30**; expect the
  R160 element set with a legacy national lineage underneath.
- **🇰🇷 Korea** — **KMVSS 56-2** since **2015**; R160 adoption **not established**, so treat the element
  set as nationally defined until verified.
- **🇮🇳 India** — **AIS-192**, horizon **2029-10-01**, fitment mandate **disputed**, and reportedly an
  **exclusion** list (no personal identification, location, date or time). Model India as
  "**excludes**", not "includes", or the mapping inverts.

**The deliverable** is the **overlap computation**: which elements satisfy two or more markets
unchanged, which need per-market capture, and which are *forbidden* in one market while required in
another (India's exclusions against China's B-level breadth is the live case). Budget for India
resolving either way; scope **per market**, never per region.

**Substrate:** VSS (MPL-2.0) for canonical names, `cantools` (MIT) + `canmatrix` (BSD-2-Clause) for
definitions, `asammdf` (LGPL-3.0) for the container,
[eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) (Apache-2.0) where
an in-vehicle signal server is wanted.

---

## P65 🆕 — The "caixa preta" disambiguation gate (LATAM / Brazil, and refusing to start is the feature)

**The problem is a word.** In Brazil **"caixa preta" ordinarily denotes the *cronotacógrafo***, not the
passenger-car EDR. A client asking for "black box data" is, on the balance of probability, asking for
the instrument of **pase 19's plane** — and a team that assumes EDR will scope against UN R160 and
build the wrong device, under a regulation that may not even apply in Brazil, for the wrong vehicle
category.

**The gate — two questions, answered on paper before any technical work:**

1. **Vehicle category?** Commercial (cited thresholds CMT ≥ 19 t, PBT > 4,536 kg, capable of exceeding
   60 km/h) → **cronotacógrafo**. Passenger car (M1) → EDR, and go to question 2.
2. **Which instrument, and under which act?** For the cronotacógrafo: **Res CONTRAN 938/2022** with the
   installation list in the technical notes of **Annex I of Res CONTRAN 993/2023**, **INMETRO**
   metrological control via **RBMLQ** (a valid verification certificate is *part of* conformity), and
   the duty that the **last 24 hours** of operating data remain available to authorities for **one
   year** after a crash. For the EDR: **status not established** — Res **717/2017** is a
   future-requirements list, the Res **886** claim is **unverified** with no official text located, and
   **ACEA 2023 records Brazil as "not adopted"** against UN R160.

**If the answer is "cronotacógrafo", stop and hand over pase 19's P61** (the conformity-and-retention
warden: expired INMETRO verification while the device still works, and the 24 h/one-year duty silently
broken by a 90-day retention policy). **Do not start a crash-record project.**

**If the answer really is the EDR**, the deliverable is an **inventory plus an evidence note** — what
is fitted, what can be read, what the retention position is — and explicitly **not a compliance
claim**, because the duty itself is unverified. Price it as a short assessment.

**Rest of region:** no EDR instrument located for **Mexico, Argentina, Chile, Colombia or Peru**.
**Colombia** regulates automated driving up to **SAE level 3**; **Brazil**'s pending AI bill would
classify autonomous vehicles as **high-risk AI systems**. Declared gaps.

**Boundary, unchanged across P62–P65 and consistent with pase 19 and education's pass 19:**
**the agent computes, assembles and recommends; the accountable human issues.**


## P66 🆕 — The concept-stage pedestrian head-protection surrogate (Global, and every component is named and licence-verified)

**The problem.** A full R127 / GTR 9 headform matrix is dozens of impact points, each an explicit FE
run. At concept stage, when the hood surface is still moving, nobody can afford that cycle — so the
pedestrian box gets guessed, and in **LATAM it is `worst-box-wins`**, meaning one bad guess caps the
vehicle's whole star rating (`N502`).

**The wiring. Every repo below was `ls-remote`-probed (`rc=0`) and had its licence byte-read this
pass; digests are in `repos/foundations.md` Layer AN.**

```
   hood surface mesh (client CAD)
        │
        ▼
 [1] TEST-POINT GRID GENERATOR          ← 🔴 DOES NOT EXIST. Build this. See §663.
        │   WAD contours, bonnet leading-edge + side reference lines,
        │   100 mm cells, child/adult zone assignment
        ▼
 [2] DOE DRIVER  ──────────────────▶ OpenCourant (AGPL-3.0, 481★)
        │   HoussemMouradi/OpenRadioss2PhysicsNeMo (MIT)        ← separate PROCESS
        │   varies thickness + impact position
        ▼
 [3] RESULT BRIDGE   Vortex-CAE/Vortex-Radioss (MPL-2.0, 40★)
        │   ANIM ──▶ d3plot                                     ← FILE boundary
        ▼
 [4] SURROGATE       NVIDIA/physicsnemo (Apache-2.0, 4,442★)
        │   examples/structural_mechanics/crash
        ▼
 [5] INJURY SCORING  vsk1729/crashmetrics (MIT, 5★)
        │   HIC15 per point; Euro NCAP AND Bharat NCAP scoring
        ▼
 [6] ORCHESTRATION   ManojMalavkar/Crash-Analyst_mAgent (MIT, 2★)
            ANSAApiAgent · PyDynaAgent · ModelCheckAgent · HPCOrchestrator
```

🔑 **The licence boundary is the whole reason this composes.** `OpenCourant` is **AGPL-3.0**, so it is
never linked and never embedded: it runs as a **separate process** and the permissive layer reads its
**ANIM / `d3plot` output files** (`N503`). ⇒ **the client's deliverable — stages [1], [4], [5], [6] —
stays MIT/Apache-2.0 and carries no network copyleft.** 📌 **This is a cleaner boundary than the one
`education` recommended for its copyleft ERP problem (LTI 1.3 / xAPI out of a GPL tree), because here
the interchange format is the engine's OWN NATIVE OUTPUT rather than an interoperability bolt-on.**

🥇 **Stage [1] is the billable gap and it is small.** `pedestrian impact test points` → **0** repos.
`bonnet leading edge reference line` → **0**. `WAD1000 WAD2100` → **0**. It is **pure computational
geometry on a surface mesh**: no solver licence, no human body model, no paid standard, no
proprietary data — the regulation's text is public. **A few hundred lines of permissive Python that
nobody has written.** ⚠️ **Read the WAD figures off R127 itself before implementing: this pass could
NOT byte-read the regulation (`G1152-1`), so the 1000/1500/1700/2100 mm contours and the 100 mm cell
size are `[MEMORY]` + secondary.**

🟢 **Stages [2]–[4] are already built and two days old** —
`OpenRadioss2PhysicsNeMo` (MIT, pushed 2026-12-22) does exactly this for a **bumper beam**, with a
**131-run** dataset on Hugging Face. ⇒ **the port is "swap the bumper-beam deck for a hood deck and
the pole for a headform", not a research project.**

⚠️ **Stated assumptions, not claims.** (a) The client's bottleneck is **cycle time at concept stage**,
not solver accuracy — ask this in discovery before proposing. (b) ANSA and META are **commercial**;
stage [6] assumes the client already licenses them. (c) **Nothing here was executed** (`G66-7`).
(d) A surrogate trained on bumper-beam DOE is **not** evidence for a hood; the retraining is real work.
🔴 **And the hard boundary: a surrogate is NEVER the approval dossier.** In EMEA/APAC this plane is a
**binding type approval** — only physical tests at an accredited facility approve a vehicle. The
surrogate's job is to make the physical test **pass the first time**.

## P685 🆕 — The dual-altitude regulatory census (fleet-level method, falsifiable, with its instrument committed)

**The defect it fixes.** The standing brief asks for one regional leg per region
(`AI {industry} {region} {year} adoption regulation players`). **`education` measured that this
returns a FALSE ZERO whenever the region does not legislate at the altitude the question assumes**
(`111-L3`). This pass converts that observation into a protocol and tests it in a second industry.

**The recipe.**

1. For each of the canonical five regions, ask the plane's regulatory question **twice**: once at the
   altitude the brief implies (region-as-bloc, or nation), once at **the altitude at which that region
   actually legislates this legal domain**.
2. Record **both counts**, never only the larger.
3. **Attach the reason to every zero.** A zero with a statute, a missing legislature or a named
   non-binding instrument beside it is a finding; a bare zero is an unfinished measurement (`N500`).
4. Name a **negative control** in advance — a case where the "correct" altitude must NOT produce an
   obligation — and report whether it held.
5. Commit the counts as **code with assertions**, so the claim is falsifiable later:
   `compose/code/p1152-altitude-gate/altitude_gate.py` + `altitude_gate_test.py`
   (8 assertions, **PASS**; run with `python3 -I`, which strips the script's own directory from
   `sys.path`, so the test reinserts it from `__file__`).

**Measured result, automotive pedestrian impact protection:**

| Region | Brief's altitude | Actual altitude | Shift | Why the low count is what it is |
|---|---|---|---|---|
| **North America** | state → **0** | federal → **2** | **+2** | 49 U.S.C. §30103(b)(1) **preempts** state standards |
| **EMEA** | national → **1** | supranational → **2** | **+1** | UN/EU legislates; national altitude finds *divergence* (UK has not adopted GSR2) |
| **APAC** | bloc → **0** | national → **2** | **+2** | **no APAC-wide legislature exists** — the bloc question is malformed |
| **LATAM** | bloc → **1** | national → **1** | **+0** | the honest negative result: altitude bought nothing here |

**Verdict: `STRUCTURAL`** (moved in 3 of 4). **Negative control: HELD** — state altitude produced no
fake US obligation, it produced the preemption statute.

🥇 **But the remedy is NOT "ask lower", which is what `111-L3` as written implies.** Education found US
*education* at **state** altitude; automotive *safety* is **federal with states barred**. ⇒ **the
productive altitude is a property of the (region × legal DOMAIN) pair** (`N499`). 🔑 **So the protocol
cannot ship as a fixed altitude table. Step 1 must be answered per domain, and the cheapest way to
answer it is to ask "which body is empowered to legislate THIS, and is any other body preempted?"
before asking what the rule says.**


## P67 🆕 — The seat-belt reminder timing layer on a permissive VSS runtime (Global, and every component is licence-verified at the byte)

**The problem.** UN R16 Annex 17, FMVSS 208, GB 14166-2024 §6.4.1.2–6.4.1.3, AIS-145 and Latin NCAP all
require the same function: *if a seat is occupied and its belt is unfastened, warn, and escalate.* No open
artefact implements it conformantly. The six repositories at the duty's own name are 0★ coursework
(`§664`).

**Why it is buildable anyway — the inputs are already standardised.** From
`COVESA/vehicle_signal_specification`, `spec/Cabin/Seat.vspec` (`master`, 11 590 B, byte-read):

```yaml
OccupancyStatus:  { datatype: string,  type: sensor, allowed: ["UNKNOWN","OCCUPIED","EMPTY"] }
IsBelted:         { datatype: boolean, type: sensor }
```

Instantiated **per row and position**, which is exactly the all-seats scope every instrument demands.

### The stack

| Layer | Component | ★ | Grant | Bytes | Role |
|---|---|---|---|---|---|
| Schema | [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | 455 | **MPL-2.0** | 16 725 | Defines the two operands, per seat |
| Runtime | [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | 86 | **Apache-2.0** | 11 357 | Serves them over gRPC with per-signal access control |
| Reference logic | [maimpilly/Virtual-AUTOSAR-Software-Component](https://github.com/maimpilly/Virtual-AUTOSAR-Software-Component) | 0 | **MIT** | 1 082 | The duty as an AUTOSAR SWC — **read it as a specification, not a dependency** |
| Requirements | [robertopalos/ACU_AEP-PSS](https://github.com/robertopalos/ACU_AEP-PSS) | 0 | GPL-2.0 | 18 047 | SBR software-component requirements. **GPL-2.0 — read, do not vendor** |
| Detection (**only if** the belt signal is unavailable) | [Megvii-BaseDetection/YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) | 10 762 | **Apache-2.0** | 11 371 | Permissive detector. **Not** `ultralytics` — see `§666` |

### Wiring

1. **Subscribe** to `Vehicle.Cabin.Seat.Row{N}.Pos{M}.OccupancyStatus` and `...IsBelted` on the KUKSA
   databroker. No model, no camera, no inference — **on a vehicle that already reports these, the whole
   detection problem is a subscription.**
2. **Evaluate** `OccupancyStatus == OCCUPIED ∧ ¬IsBelted` per seat.
3. **Escalate** on a per-jurisdiction timing table (`P686` — *this is the part that does not exist yet*):
   first-stage visual → audible after the interval → minimum duration → suppression on speed, door and
   ignition preconditions.
4. **Emit** a conformance trace per seat per trip: the evidence artefact homologation actually buys.
5. **Decide `UNKNOWN` explicitly and in writing.** `OccupancyStatus` admits it; **no regulation on this
   plane says what to do with it** (`§665`). Warn-on-unknown is defensible and annoying; silent-on-unknown
   is quiet and liability-bearing. **Pick one, record why, and surface it as a configuration item** — a
   client will ask inside the first hour.

### Assumptions, stated

- **The vehicle reports both signals.** If it reports occupancy but not belt state, step 1 collapses and
  the vision tier enters — at which point read `§666` before importing anything.
- **MPL-2.0 is file-level copyleft.** A timing layer built *alongside* VSS modifies none of its files and
  triggers no obligation. **Do not patch `Seat.vspec` in place** — extend with an overlay.
- **The AUTOSAR components are pedagogy.** They are MIT and they are correct as illustrations. **Vendoring
  a 0★ coursework SWC into a safety path is not what this pattern says.**
- 🔴 **Step 3 is blocked on document access, not engineering** (`G1153-1`).

## P686 🆕 — The per-jurisdiction SBR threshold table (fleet-level method, and the honest version is that this pass could not build it)

**What it is.** One machine-readable row per jurisdiction: escalation interval, minimum audible duration,
speed/door/ignition preconditions, suppression rules, scope exemptions, and a citation to the clause that
sets each number — UN R16 Annex 17 · FMVSS 208 · GB 14166-2024 §6.4.1.2–6.4.1.3 · AIS-145 · Latin NCAP
SA v2.0.1.

**Why it is the highest-value artefact on the plane.** It is the only missing piece between a finished
permissive substrate and a conformant implementation (`§670`), it is region-independent, it is small, and
**nobody has it** — not as open source, not as a product, not inside VSS (`grep` for
`chime|duration|audible|second` over `Seat.vspec` returns **0**).

**Why this pass did not build it.** 🔴 **Every primary register holding the numbers is allowlist-refused
from this session, under both `curl` and `WebFetch`** (`G1153-1`). Writing the table from secondary
sources would produce a **citable-looking artefact whose numbers nobody checked** — the precise failure
mode this KB has spent eleven passes learning to name. **It is specified here and left unbuilt, on
purpose.**

### Falsifiable, for whoever has the access

Build the table for **two** jurisdictions from primary text and compare the escalation intervals.

- **If the intervals differ**, the table is load-bearing: a single implementation cannot satisfy both and
  the timing layer must be **parameterised per market** — which makes `P67` step 3 a product, not a
  constant.
- **If they agree**, the duty is globally uniform in its numbers and differs only in scope and date, in
  which case the table collapses to a **scope matrix** and `P67` ships one hard-coded timing profile.

📌 **Control, named in advance:** check **GB 14166-2024 against UN R16**. China's standard is widely
described as R16-aligned, so if *those two* disagree on an interval, alignment claims on this plane cannot
be trusted anywhere and every "transposed from R16" sentence in this KB needs auditing.

⚠️ **Mine declared:** the author of this pattern never read a single one of those five documents. Every
clause number above came from a secondary source and **the clause numbers themselves may be wrong.**
