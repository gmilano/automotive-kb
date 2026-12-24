---
industry: automotive
region: Global
updated: 2026-12-24
---

# 🎯 AI agents & models — Automotive

> Open-source AI agents, policies and models for the automotive industry. Focus: MIT / Apache 2.0 / BSD.
> **Verification method this pass (2026-11-21):** all 174 repository URLs in this KB were probed with
> `git ls-remote` (existence/liveness) and 152 LICENSE files were byte-read from
> `raw.githubusercontent.com` (**HTTP 200** — it works, unlike `github.com`). Stars, forks, `pushed_at`
> and `archived` come from `gh api -X GET search/repositories`. See the channel table under **"What changed on 2026-11-21"**
> for the full channel table. **Nothing below is a page-read guess any more.**
>
> *Superseded note, kept for the record —* **2026-11-13:** `curl -sI` against `github.com` returns **HTTP 403**
> through this session's proxy — re-tested today on three URLs, including `api.github.com`, all 403. So
> licence and star figures are read from the **rendered repository page**, and where a licence had to be
> settled the file was fetched raw from `raw.githubusercontent.com` and read directly. That is how
> `autoware-safety-island` (Apache-2.0, not "Other") and `autoware_latent_drive` (**no licence at all**)
> were decided below.
> **`huggingface.co` still does not resolve in this session**, so no model-weight licence was verified
> first-hand. Every weights claim remains labelled unverified. `www.manilatimes.net` also failed to
> resolve, so the TIER IV press announcement was replaced with the primary source: the repositories.
>
> 🆕 = new this pass. 🔄 = licence/stars re-read today. ⏸ = URL re-probed, figures carried from an
> earlier pass and labelled rather than silently refreshed. **No row is a placeholder.**

## 💡 New on 2026-12-23 (**forty-fourth pass**, pase 54 / `p1151`) — the **mandated forward-lighting / adaptive-driving-beam (ADB) glare-control** plane: the first plane in this KB where **the regulation's own designation is the HIGHEST-precision token and the plain-English name of the part returns 44,547 irrelevant rows**

> **Plane chosen by measuring the KB in code**, not by recall: `grep -ric` over all eight canonical files
> returned `adaptive driving beam` = 0, `FMVSS 108` = 0, `candela` = 0, `luminous` = 0, `R123` = 0,
> `R149` = 0, `headlight` = 0. The only hits were six **"headlamp aim"** mentions, every one of them
> inside the roadworthiness sections and every one recording an **absence of tooling**. The plane was
> virgin; the absence was inherited.
> **Regulated quantity: luminous intensity in candela at defined angular test points**, with a ceiling
> on light thrown toward oncoming and preceding vehicles.
> **Verification this pass:** existence by `git ls-remote` (channel A), metadata by
> `gh api -X GET search/repositories` with `q=repo:` (channel B, corroborates only — it never condemns,
> per `education` `110-L2`), licence **bytes** from `raw.githubusercontent.com`. ⛔ **`curl -sI` was run
> only as an INSTRUMENT TEST, never as an oracle** (`§643`).

### The agent / artefact tier on this plane — **12 real rows, and the best one has 0 stars**

| Repo | Licence (read from file) | What it does | ★ | Pushed | Channel A |
| --- | --- | --- | --- | --- | --- |
| 🆕 [swiftugandan/cutline](https://github.com/swiftugandan/cutline) | **Apache-2.0** (`apache=4`, 11,357 B) | **The find of the pass.** Browser headlamp design: ray-traces LED projector and multi-facet reflector optics and **checks the beam against UN R149**; opens **IES / EULUMDAT** distributions and checks them against several markets' rules; places lamps on a vehicle model and checks mounting against **UN R48 and FMVSS 108**. Colours "every test point, line and zone" by result; exports a **candela table**; targets settable in **cd or lx**. Also names **CMVSS 108**, **UN R123 (AFS)**, **UN R148**, Taiwan **VSTD**, India **AIS-198 / AIS-199**. | **0** | 2026-10-22 | ALIVE |
| 🆕 [Dcodeshogun/ADB](https://github.com/Dcodeshogun/ADB) | **MIT** (grant ×1) | Adaptive driving beam simulation (Python) | 0 | 2026-10-31 | ALIVE |
| 🆕 [arvin-chamasemani/Adaptive-Driving-Beam-Simulation](https://github.com/arvin-chamasemani/Adaptive-Driving-Beam-Simulation) | **MIT** (grant ×1) | ADB simulation (Python) | 0 | 2025-12-25 | ALIVE |
| 🆕 [manireddy1702/lumisynx](https://github.com/manireddy1702/lumisynx) | 🔴 **no licence file on 10 paths** | LumiSynx: **cooperative V2V adaptive driving beam** on dual-core ESP32-S3 — the only V2X-coupled ADB artefact found | 1 | 2026-10-26 | ALIVE |
| 🆕 [sravankumar321-droid/smart-headlight1-app](https://github.com/sravankumar321-droid/smart-headlight1-app) | 🔴 **no licence file** | Smart adaptive headlight system app (HTML) | 1 | 2026-03-15 | ALIVE |
| 🆕 [ManojMohan-M/Adaptive-headlight](https://github.com/ManojMohan-M/Adaptive-headlight) | 🔴 **no licence file** | Adaptive headlight that responds to oncoming traffic | 1 | 2025-07-23 | ALIVE |
| 🆕 [Killamsetty-Rahul/Beam-Light-Detection-and-Intensity-Analysis-using-Computer-Vision](https://github.com/Killamsetty-Rahul/Beam-Light-Detection-and-Intensity-Analysis-using-Computer-Vision) | 🔴 **no licence file** | Real-time beam-light detection and intensity analysis with OpenCV | 1 | 2025-05-11 | ALIVE |
| 🆕 [Vishalkulkarni45/ADB](https://github.com/Vishalkulkarni45/ADB) | 🔴 **no licence file** | ADB described by its author as an automotive security system | 1 | 2023-02-16 | ALIVE |
| 🆕 [Pranavi771/adaptive-driving-beam-system](https://github.com/Pranavi771/adaptive-driving-beam-system) | 🔴 **no licence file** | ADB system (Python) | 0 | 2026-09-19 | ALIVE |
| 🆕 [sarwadnyawasu/Intelligent-Automotive-Safety-Adaptive-Lighting-System](https://github.com/sarwadnyawasu/Intelligent-Automotive-Safety-Adaptive-Lighting-System) | 🔴 **no licence file** | Intelligent adaptive lighting system | 0 | 2026-09-28 | ALIVE |
| 🆕 [rubentxo/unece-rss](https://github.com/rubentxo/unece-rss) | 🔴 **no licence file** | News feed over **UNECE R53, R148, R149** — a regulation-watch artefact, not a computation. **Pushed the day of this pass.** | 0 | 2026-12-23 | ALIVE |
| 🆕 [YeyingLab/night-enhancement](https://github.com/YeyingLab/night-enhancement) | **MIT** (`MIT`=2, `-w`=1, grant ×1) | ⚠️ **Adjacent, not on-function.** ECCV 2022 unsupervised night-image enhancement with **light-effect (glare) suppression** — it removes glare from an *image*, it does not bound glare from a *lamp*. Listed because it is the only high-adoption permissive artefact anywhere near this plane. | **468** | 2026-12-22 | ALIVE |

**Licence shape of the tier: 4 permissive of 12 (1 Apache-2.0, 3 MIT), 1 adjacent MIT, and 8 with NO
LICENCE FILE on ten probed paths.** 🔴 **Eight unlicensed artefacts cannot enter a paid engagement
whatever their merit** — and on this plane that is 67 % of the tier.

### 🥇🥇🥇 `§639` — SEARCH VOLUME IS **ANTI-CORRELATED** WITH YIELD, AND THIS PLANE PROVES IT ON ONE AXIS

| Token | Total | On-function in head 6 | What the token actually indexes |
| --- | --- | --- | --- |
| `FMVSS 108` | **0** | ⚪ n/a | The North America instrument **has no namesake at all** |
| `UN R149` | **2** | 🟢 **1 of 2** | **One of the two is `cutline`, the best artefact on the plane** |
| `adaptive driving beam` | **19** | 🟢 **6 of 6** | The function, spelled out in full |
| `candela` | **1,688** | 🔴 0 of 6 | Candela Technologies, a web-viz toolkit, an OLED utility |
| `headlamp` | **516** | 🔴 **0 of 6** | **Kubernetes** (`§640`) |
| `glare` | **1,180** | 🔴 0 of 6 | GlareDB, holographic CSS cards |
| `photometry` | **2,452** | 🔴 0 of 6 | **Astronomy** — `astropy/photutils` and friends |
| `ADB` | **44,547** | 🔴 **0 of 6** | **Android Debug Bridge** and adblock rule sets |

🥇 **The ordering is monotone and it is the reverse of the intuition the assignment encodes.** The
instrument's own designation returns **0 and 2**; the plain-English name of the part returns **516**
with nothing on-function; the three-letter abbreviation returns **44,547** with nothing on-function.
📌 **On a regulated plane the regulation's designation is the HIGHEST-PRECISION, LOWEST-RECALL token,
and a zero from it is the cheapest true negative available. `UN R149` returning exactly 2 rows, one of
which is the plane's only conforming implementation, is a 50 % hit rate — the best precision this KB has
recorded for any token.** ⇒ **Query the designation FIRST and the plain name LAST** (`P681`).
⚠️ **This is one plane and one axis.** It is consistent with `pase 36`'s "the licence filter and the
relevance filter are opposed", but **volume-vs-yield is a different pair** and this is its first
measurement. **Recorded as a one-plane result, not a law.**

### 🥇🥇 `§640` — A **FIFTH** NOISE MECHANISM: **ECOSYSTEM CAPTURE**, WHERE ONE FOREIGN PROJECT AND ITS PLUGINS FLOOD AN EXACT TOKEN

`headlamp` returns **516** rows. The head six are **kubernetes-sigs/headlamp** (7,814★, Apache-2.0, a
Kubernetes web UI), a Kubernetes homelab guide, **headlamp-k8s/plugins**, **KubeBuddy**,
**naval-group/headlamp-kubevirt** and **cloudnative-pg/cnpg-headlamp-plugin**. 🔴 **Six of six are
Kubernetes. Zero are vehicle forward lighting — the thing a headlamp has been since 1908.**

**Why this is its own mechanism, and not one of the four already recorded.** This KB holds
**substring** (`MIT` ⊂ `LIMITED`), **acronym collision** (`CMS` = camera monitor system / content
management system / a law firm), **attachment ambiguity** (`backup camera`, `N471`) and
**morpheme re-segmentation** (`ISOFIX` → `ISO` + `fix`, `53-L4`). **`headlamp` is none of them: the
token is EXACT, the domain sense is EXACT, the spelling is not shared, and there is no second
dictionary meaning.** What displaces the domain is that **one large project took the name and then grew
satellites that each carry it as a dependency marker** — `headlamp-k8s/plugins`,
`cnpg-headlamp-plugin`, `headlamp-kubevirt`. 📌 **The distinguishing test: in the other four mechanisms
the competing rows are mutually independent; here 5 of the 6 competitors are DOWNSTREAM OF THE SAME
PROJECT.** An acronym collision cannot be deduplicated away — ecosystem capture can, by collapsing a
dependency family to one row. ⇒ **mechanism 5, with a test that separates it from mechanism 2.**

### 🔴 `§641` — WHAT THIS PASS COULD NOT REACH

- 🔴 **Not one primary register was fetched.** The Federal Register ADB final rule (2022-02451), the
  UNECE R149 consolidated text, the South African Government Gazette, the GSO MY2026 list and the
  CONTRAN resolutions were all read **through secondary reporting and aggregator pages**. Every date
  below names its instrument, but **no date was verified against the issuing body this pass.**
- 🔴 **UN R149's own glare limits were NOT obtained.** Two searches returned its scope, its switch-off
  principle and its L3 extension, but **not its numeric lux ceilings**. `§644`'s divergence is therefore
  documented on the **US side only** (FMVSS 108 vs SAE J3069), which is a real divergence but **not the
  US-vs-UN comparison the plane needs.** Declared gap `G1151-1`.
- 🔴 **`IEC 62909-3:2026` for laser headlights in Saudi Arabia, the UAE and Qatar (effective 1 Oct 2026)
  rests on ONE trade article** and could not be confirmed on a GSO page. Carried as a **lead**, not a
  finding — `G1151-2`.
- 🔴 **`gh api repos/{owner}/{repo}` still refused** (34th consecutive pass) ⇒ `archived`, `pushed_at`
  and `full_name` come from `search/repositories`, never from the repo endpoint.
- ⛔ **Third-party code NOT executed**, 27th pass. `cutline` was read about and its licence byte-read;
  **it was never run, and its UN R149 conformance claim is therefore UNVERIFIED.**
- 🔴 **`G1151-4`, found by this pass's own hygiene gate and NOT caused by this pass: `compose/patterns.md`
  reuses four pattern identifiers.** `P40`, `P41`, `P42` and `P43` each head **two different patterns**
  (lines ~5958–6114 and ~6752–6871). **Not repaired here:** renumbering another pass's published pattern
  would rewrite history and break every inbound reference. **Declared, and the gate now separates
  duplicates introduced by a pass (red) from inherited ones (reported).**
- ⛔ **Zero outward actions: 0 issues, 0 PRs, 0 comments**, 44th consecutive pass — and there were eight
  real cases again (eight artefacts with no licence file on ten paths). **Nobody watched this run live
  ⇒ declared and not done.**

## 👶 New on 2026-12-23 (**forty-third pass**, pase 53 / `p1150`) — the **mandated child restraint / child occupant protection** plane (UN R129 i-Size · FMVSS No. 213 + 213a · GB 27887-2024 · CONTRAN Res. 819/2021): **every one of the four instruments returns EXACTLY ZERO repositories by name, and the plane's only permissive artefact was found by searching for the PHYSICS instead of the LAW** — plus the licence-name matcher is not merely wrong, it is **anti-correlated with permission**, and `curl -sI` is measured to carry **zero bits**

### 🥇🥇🥇 `§623` — THE HEADLINE: FOUR INSTRUMENTS, FOUR ZEROS, AND THE ONE REPOSITORY THAT EXISTS ANSWERS TO NEITHER

Measured this pass through `gh api -X GET search/repositories`, the channel this KB verified live
(`§608`), one query per instrument:

| Instrument | Region | Query as issued | `total_count` |
| --- | --- | --- | --- |
| UN R129 (i-Size) | EMEA | `UN R129 child restraint` | **0** |
| FMVSS No. 213 / 213a | North America | `FMVSS 213` | **0** |
| GB 27887-2024 | APAC | `GB 27887` | **0** |
| CONTRAN Res. 819/2021 | LATAM | `child restraint system` | **0** |

🔴 **Four instruments, four zeros — and the phrase `child restraint system` itself returns 0.**
🥇 **The find is what happened when the query stopped naming the LAW and started naming the PHYSICS.**
`crash dummy injury criteria` returns **1**, and that one is permissive, current and real:
**[`vsk1729/crashmetrics`](https://github.com/vsk1729/crashmetrics)** — **MIT**, 5★, pushed
**2026-11-30**, `git ls-remote` rc=0, `LICENSE` **byte-read at 1,082 B**
(`sha256_12 170531d4de44`), grant phrase `Permission is hereby granted` present **once**.
It computes **HIC, Nij and BrIC** — the injury criteria that *are* the regulated quantity on this
plane — for Euro NCAP and Bharat NCAP, out of LS-DYNA output.
📌 **So the supply is not absent, it is NAMED IN A DIFFERENT VOCABULARY.** The regulator writes
`R129` and `213a`; the code writes `HIC` and `Nij`. **A plane can read as empty for forty-three passes
because the KB has been asking in the regulator's words.**

### 🔴 `§624` — AND THAT REPOSITORY REFUTES THIS PASS'S OWN SEALED PREDICTION, WHICH IS WHY IT IS THE HEADLINE

`P1150-2` (sealed, `compose/predictions_pase53.md`) predicted **zero** permissive implementations of the
regulated quantity and named itself, in advance, as one of three lines that should be able to lose.
**It lost.** ⚠️ **The nuance is recorded and does NOT rescue the prediction:** `crashmetrics` targets
**vehicle** crash CAE under NCAP protocols, not the **child-restraint sled test** of R129 Annex 7 — the
dummy family is wrong (adult/Hybrid-III-class, not the **Q-series** the CRS instruments require) and
nothing in it reads a CRS approval. **But the envelope's criterion was "computes or certifies the
injury criterion", and it does, under MIT, live.** ⇒ **scored REFUTED on its letter, second
consecutive pass in which a zero-claim on a regulated quantity has fallen to exactly one repository**
(`pase 52`'s `P1149-5` fell the same way).

### 🥇🥇🥇 `§625` — THE LICENCE-NAME MATCHER IS ANTI-CORRELATED WITH PERMISSION, NOT MERELY INFLATED

`pase 52` (`§620`, `N468`) established that the `MIT` substring trap is two-sided. **This pass can put a
SIGN on it.** Four licence files byte-read from `raw.githubusercontent.com` (HTTP 200), every count run
against the bytes:

| Repository | Licence, read from the file's own title line | `grep -c 'MIT'` | `grep -cw 'MIT'` | `LIMITED` | `PERMITTED` |
| --- | --- | --- | --- | --- | --- |
| [`Cluude/aaam-2024-predicting-hic`](https://github.com/Cluude/aaam-2024-predicting-hic) | **GPL-3.0** (35,149 B) | **4** | 0 | 2 | 2 |
| [`KiddoFlux/KiddoFlux`](https://github.com/KiddoFlux/KiddoFlux) | **GNU GENERAL PUBLIC LICENSE** (35,109 B) | **4** | 0 | 2 | 2 |
| [`fboulnois/nhtsa-car-seat-safety`](https://github.com/fboulnois/nhtsa-car-seat-safety) | **BSD 4-Clause License** (1,676 B) | **2** | 0 | 2 | 0 |
| [`vsk1729/crashmetrics`](https://github.com/vsk1729/crashmetrics) | **MIT License** (1,082 B) | **2** | **1** | 1 | 0 |

🔴 **Read the first numeric column top to bottom: 4, 4, 2, 2. The two GPL-3.0 files score TWICE AS
"MIT" AS THE ACTUAL MIT FILE.** The matcher does not merely over-report; **on this sample it ranks the
licences in the exact reverse of their permissiveness**, because GPL-3.0 carries **both** `LIMITED`
(in `INCLUDING BUT NOT LIMITED TO`) **and** `PERMITTED` (in `as permitted above` / `PERMITTED`), giving
it two collision words where MIT has one.
📌 **This is strictly stronger than `§620`.** "Two-sided" says the instrument errs in both directions.
**Anti-correlated says the error has a DIRECTION THAT TRACKS THE THING BEING MEASURED** — so the more
copyleft a licence is, the more MIT it looks. A filter built on it would preferentially select
copyleft. 🔴 **And `grep -cw` is no remedy: it returns 0 for all three non-MIT files AND 0 for
`crewAIInc/crewAI`, which education's `110-A3` already showed grants MIT.** ⇒ **`53-L1`: the only
reading that survives is the GRANT PHRASE, and `Permission is hereby granted` is present exactly once
on this plane — in the one file that really is MIT.**

### 🥇🥇 `§626` — THE PLANE'S ONLY ON-THEME PERMISSIVE ARTEFACT CARRIES THE ONE BSD VARIANT GLOBANT CANNOT TREAT AS PERMISSIVE

[`fboulnois/nhtsa-car-seat-safety`](https://github.com/fboulnois/nhtsa-car-seat-safety) — an R analysis
of NHTSA's own infant and child car-seat data, `git ls-remote` rc=0, pushed **2022-06-27**, 1★ — is the
**only** artefact found on this plane whose subject actually *is* child restraints and whose licence is
in the BSD family. **It is BSD-4-Clause**, and the advertising clause is present in bytes at **line 16**
of its `LICENSE`: *"All advertising materials mentioning features or use of this software must…"*.
🔴 **The fleet prompt's shorthand is "MIT / Apache 2.0 / BSD".** BSD-4-Clause is **BSD**, is **OSI-era
but not OSI-approved**, and is **GPL-incompatible** precisely because of that clause.
📌 **So the shorthand that defines this KB's inclusion filter admits a licence that cannot be combined
with the copyleft half of the automotive stack this KB has already mapped** (`vanetza`, `artery`,
`mosaic`, `veins`). ⇒ **"BSD" is not a licence, it is a family with an incompatible member, and this
KB's filter has been naming the family for forty-three passes.**

### ⛔ `§627` — RECORDED, NOT TABLED

Found, probed, and deliberately **not** promoted to the agent table, with the reason:
`RafiKepecs/Injury-Biomechanics` (HIC calculations, **no licence file on 9 paths × 2 branches**, 0★,
2022-01-07) · `adeleyounis/Modelling-Neuronal-Impact-Following-a-Brain-Injury` (no licence) ·
`jtcass01/ForgetMeNot-Child-Car-Seat-Reminder` (no licence, 2019-12-11) ·
`JohnMcLear/Child-Car-Seat-Angle-Tester` (no licence, **2016-09-17**, a Cordova app) ·
`a-mitchell818/ZACE` (no licence, 2020-07-22) · `KiddoFlux/KiddoFlux` (**`archived: true`**, GPL-3.0,
and it is a school-run carpool app, not a restraint artefact).
🔴 **Six of nine rows on this plane have no licence file at all**, verified over
`LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING LICENSE-MIT license LICENSE.rst` on both
`main` and `master`. **Zero of them are tabled, and none is padded into the table to reach a count.**

## 🪞 New on 2026-12-23 (**forty-second pass**, pase 52 / `p1149`) — the **mandated indirect vision** plane (UN R46 · FMVSS No. 111 · GB 15084-2022 · CONTRAN 759/2018): **the first plane in this KB where the duty that has an OPEN CONFORMING IMPLEMENTATION is the only one of the four expressed as a SCALAR** — and the agent tier is **measurably empty**

**Why this plane, and it was nominated by this KB rather than chosen.** `pase 45` published `GB 15084` as a
Chinese blind-spot-detection mandate, marked it **UNVERIFIED**, noted in passing that it *"is in fact the
Chinese standard family for INDIRECT VISION DEVICES (mirrors)"*, and left a standing instruction in
`repos/trending.md`: **"VERIFY OR DROP `GB 15084`"** (`G1085-5`). **This pass pays `G1085-5`.** The
pre-seal whole-corpus census is in `compose/predictions_pase52.md`: `camera monitor system` 0 ·
`mirror replacement` 0 · `rear visibility` 0 · `FMVSS 111` 0 · `ISO 16505` 0 · `rearview` 0 · `backover` 0 ·
`fisheye` 0 · `AVM` 0 · `luminance` 0 · `bird's eye` 0. Twelve virgin tokens around five real ones.

🔵 **BOUNDARY, DECLARED BEFORE THE TABLE.** `pase 42` worked **UN R159 MOIS / R158 reversing / R151 BSIS** —
**DETECTION**, on **heavy** vehicles: a duty to *warn about* a road user. **This plane is what the driver
SEES** — indirect vision on M/N including passenger cars. Different duty, different instrument, different
buyer. The two are adjacent and are **not** merged here.

### 🥇🥇🥇 `§615` — THE HEADLINE: FOUR REGIONS, FOUR GRAMMATICAL FORMS OF ONE DUTY, AND ONLY THE SCALAR GOT IMPLEMENTED

| Region | Instrument | What the duty actually IS, grammatically | On-function open repos |
| --- | --- | --- | --- |
| **North America** | **FMVSS No. 111** (final rule 79 FR 19177, 2014-04-07; ≤ 10,000 lb GVWR; full compliance **1 May 2018**) | 🔢 **A SCALAR** — rear image on screen **within 2.0 s** of selecting reverse, over a **10 ft × 20 ft** zone | 🟢 **1** |
| **EMEA** | **UN R46** (devices for indirect vision) | ⚖️ **AN EQUIVALENCE** — a CMS may **replace** Class I/III (cars) or II/IV (commercial) mirrors *if* its field of vision is **at least equivalent** to the mirror replaced | 🔴 **0** |
| **APAC** | **GB 15084-2022** (replaces GB 15084-2013, in force **2023-07-01**, M/N + certain L) | 🧱 **A DEVICE CLASS** — performance + installation for indirect-vision devices, Classes **I–VI**, CMS defined as a camera-monitor combination | 🔴 **0** |
| **LATAM** | **CONTRAN Resolução 759/2018** (Brazil; new projects since **Jan 2025**, all new covered cars **1 Jan 2027**) | 🎛️ **A FUNCTION, TECHNOLOGY-NEUTRAL** — a rear **detection or monitoring** system; **a beeping sensor discharges it, no camera required** | 🔴 **0** |

📌 **`52-L1`, and it is a REFINEMENT of `51-L1` rather than a repeat.** `pase 51` concluded that *open supply
tracks the INTERFACE, not the duty* — true there, because that plane had a published wire format. **This
plane has no interface at all, and supply still appeared on exactly one of the four.** The variable that
survives both planes is narrower: **open supply tracks whatever the duty states as a MEASURABLE SCALAR.**
A deadline in seconds gets a CI gate. An *equivalence to a mirror class*, a *device class* and a
*technology-neutral function* get nothing, in three different languages.

### 🥇🥇🥇 `§616` — AND `P1149-5` IS REFUTED BY THAT ONE REPOSITORY, NINE DAYS OLD AND AT ZERO STARS

The envelope predicted **zero** conforming implementations, by analogy with `SOCE` (pase 38) and `R78`
(pase 50). **It is wrong, and the counterexample is complete.**

| Agent / artefact | Repo | Licence — **byte-read, grant-anchored** | ★ | What it does |
| --- | --- | --- | --- | --- |
| **Backing Event** | [kinnuworks/backing-event](https://github.com/kinnuworks/backing-event) | 🟢 **Apache-2.0** — grant phrase *"Licensed under the Apache License, Version 2.0"* at line **191**; `LICENSE` **11,358 B**, `c95bae1d1ce0` | **0★** | Boots a **QNX 8.0** head-unit image, selects reverse **the way the FMVSS 111 test does**, and **blocks any build change that makes the rear camera late, naming the start-up line that caused it** |

🥇 **It is on-function in the strict sense this KB uses: it computes the REGULATED QUANTITY and compares it
to the REGULATED THRESHOLD.** Its own published numbers: rear image within 2.0 s in **200 of 200** cold boots
(median **22 ms**, p99 **132 ms**, worst **600 ms**); **3 of 3** seeded regressions blocked with the offending
start-up line named (worst cases **4.73 s**, **6.74 s**, **4.70 s**); and the same camera chain started last,
where an app goes in the stock image, **missed 2.0 s in 10 of 10 boots**.

🟢 **AND IT DISCLAIMS ITSELF ACCURATELY, WHICH IS THE OPPOSITE OF `pase 51`'s STAR LEADER.** Its README says
in terms: *"no real users yet; it was built for this hackathon"*, names QEMU software emulation as the
target, gives **Wilson intervals** (98.1–100% on the 200-boot run; **43.9–100%** on the n=3 seeded runs), and
records that one clean change **was** blocked in an earlier run because under emulation it *"sits close to
the line"*. 📌 **`pase 51` found a 67★ MIT repository that disclaimed its own fitness while being sound.
This is the inverse: a 0★ repository whose self-assessment is more conservative than its evidence.** For a
studio the two are not symmetric — **this one can be quoted, because its limits are already written down.**

⚠️ **What it is NOT.** It is a **CI gate on a boot timeline**, not a type-approval test: no photometry, no
field-of-view geometry, no durability, and QEMU is not a vehicle. It discharges **none** of FMVSS 111 by
itself. **It is the harness you put the real bench inside.**

### 🔴 `§617` — THE AGENT TIER IS EMPTY, AND IT WAS MEASURED RATHER THAN ASSUMED

Three agent-shaped queries, run 2026-12-23: `ADAS agent LLM vehicle compliance` → **`TOTAL=0`** ·
`homologation agent type approval` → **`TOTAL=0`** · `vehicle regulation compliance agent MCP` → **`TOTAL=0`**.
📌 **Not "thin" — zero, on all three shapes.** There is no agentic layer anywhere near vehicle type approval,
on any of the four instruments. **Recorded as a measured absence, which is the only kind worth writing down.**

### ⛔ `§618` — RECORDED, NOT TABLED

- [`Tauvic/DriverAwareness`](https://github.com/Tauvic/DriverAwareness) — live, ⛔ **no licence file at 13
  paths**, **28★**. A "driver coach" using camera + sensors + ML. **Off-function** (watches the driver, not
  the driver's field of view) and ungranted. **The star leader of `camera monitor system automotive` and it
  is neither.**
- [`regulad/closecircuit`](https://github.com/regulad/closecircuit) — live, 🔴 **GPL-3.0** (`LICENSE`
  **35,149 B**, `3972dc9744f6`), **16★**. Open software **and hardware** for a backup camera. **On-theme,
  copyleft, and nowhere near a conformance claim.** See `§620` for what its licence file did to a
  name-based adjudicator.
- `G1087-8` **is REAFFIRMED and NOT paid**, for the fifth consecutive pass. The anti-theft / immobiliser
  plane stays excluded because *"a market map of open artefacts against the immobiliser duty reads, from the
  other side, as a parts list for stealing cars"*. 📌 **The rationale was re-read out of `agents/top.md`
  this pass rather than re-asserted from memory, which is the only way an inherited
  exclusion-by-judgement survives a forty-second pass.**

## 🏁 New on 2026-12-22 (**forty-first pass**, pase 51 / `p1148`) — the **mandated on-board emission monitoring (OBM)** plane: **the first plane in this KB where the regulated quantity has a complete, permissive, conforming open implementation — and it is on the OLDEST and LEAST strict of the four regional instruments, because that one is the only one with a published wire format**

> **Verification method this pass:** every URL probed with **`git ls-remote --symref`** (liveness +
> default branch; 9/9 live, invented control `gmilano/repo-inventado-control-p1148` **dead**); every
> licence **byte-read** from `raw.githubusercontent.com` and reported with **size + `sha256_12` + title
> line**; stars, forks and `pushed_at` from `gh api -X GET search/repositories`. **Gate 8 of this pass's
> audit re-probed all 26 added slugs with an 18-path list and reported ZERO API/file disagreements.**
> 🔴 **`curl -sI https://github.com/<repo>` returned HTTP 403 for two real names AND for the invented
> control, so the fleet prompt's `curl -sI` step was SUBSTITUTED, not performed** (`G1148-1`, third
> consecutive pass).
> 🔴 **New this pass — the probe list itself was the defect (`§608`).** A six-path read reported *"no
> licence"* on **3 of 14** repositories whose API record names one; **2 of the 3 had a real grant** at
> `LICENSE-CODE.txt` and at `license.txt`. **The rows below were re-probed with 16 paths.**

### 🥇🥇🥇 THE HEADLINE — ZERO FOR THE NEWEST DUTY, ONE MIT IMPLEMENTATION FOR THE OLDEST

`Euro 7` OBM (Impl. Reg. (EU) **2025/1707**, in force for new M1/N1 types since **29 Nov 2026**) returns
**zero** implementations: `inducement emissions` **0**, `emission malfunction indicator` **0**,
`NOx control diagnostic` **1** (0★, unlicensed). China's **GB 17691-2018 Annex Q** / **HJ 1239.3-2021**
returns a **complete MIT SDK for both protocol sides**. 📌 **The ranking signal on this plane is neither
stars nor recency: it is whether the instrument published a FORMAT.**

### The artefact tier — 9 rows, every URL probed live, every licence byte-read or its absence verified on 16 paths

| Artefact | Repo | Licence (byte-read) | ★ / forks | Pushed | Verdict |
| --- | --- | --- | --- | --- | --- |
| **Go SDK for HJ 1239.3-2021** — the binary protocol of China's heavy-duty remote emission supervision system, **both** vehicle terminal (§4) and enterprise platform (§5); TCP/IP, big-endian, BCC (XOR) checksum; names **GB 17691-2018 Annex Q** upstream; `v1.0.0`, Go ≥ 1.21 | [darkinno-tech/hj1239-go-sdk](https://github.com/darkinno-tech/hj1239-go-sdk) | **MIT**, 1,065 B, `266d4fce30c5` | 0 / 0 | 2026-08-28 | 🥇🥇🥇 **THE ROW OF THE PASS. The only complete, permissive implementation of a regulated emission-monitoring quantity this KB has found in 51 passes — at 0★.** `P1148-2` refuted here |
| **Chinese national-standard map** — GB 17691 Annex Q, **GB 32960**, JT/T 808 / 809 / 1078 / 905, GB 19056 and five provincial active-safety standards, each with version-compatibility notes | [gaochundong/gbprotocol](https://github.com/gaochundong/gbprotocol) | **MIT**, 1,067 B, `426d35ac4a5e` | **67 / 34** | 2022-11-16 | 🥇 **The star ceiling of the plane, and the best MAP of it.** 🔴 **Its README disclaims its own fitness — *"only for recording and study … no responsibility accepted"* (`§609`). Grant ≠ warranty; cite it as documentation, never as an implementation** |
| **Vehicle-device simulator** — talks real protocols to a real platform with no hardware: `JT/T 808` (2011/2013/2019), `JT/T 1078` A/V, `GB/T 32960` EV telemetry ✅ · **`HJ 1239` at `v0.3`** · `GB/T 19056` at `v0.3`; bulk device generation, auto-replies, CI green | [xiaowu-iot/wusim](https://github.com/xiaowu-iot/wusim) | **Apache-2.0**, 11,358 B, `cfc7749b96f6` | 10 / 7 | **2026-12-17** | 🥇 **The most actively maintained artefact on the plane and the most honest.** It labels the emission protocol **incomplete itself** (`§610`) — which is why it is a bench, not a conformance tool, today |
| **Protocol codec library** — pure Java + Netty, JDK 8; the encoder/decoder `wusim` delegates to | [xiaowu-iot/iot-protocols](https://github.com/xiaowu-iot/iot-protocols) | **Apache-2.0**, 11,358 B, `cfc7749b96f6` — **byte-identical to `wusim`'s** | 2 / 0 | **2026-12-17** | 🔵 **Same-estate confirmation by digest.** 🔴 **Its own description lists `HJ 212` (stationary sources), NOT `HJ 1239` — the delegation chain corroborates the `v0.3` label rather than contradicting it** |
| **Real-driving-emissions dataset + consumption model** — 1 Hz traces from Constanța (Romania), Willans calibration, out-of-sample check, EV energy balance, SUMO/**HBEFA4** scenarios; positions withheld for privacy; CAR2026 paper | [Beldugan/car2026-constanta-rde](https://github.com/Beldugan/car2026-constanta-rde) | **MIT** for `code/` — `LICENSE-CODE.txt`, 1,084 B, `ca016f5be5b7`; **data CC BY 4.0** (README only, no file) | 0 / 0 | 2026-09-29 | 🥇 **The only new EMEA artefact, and a `P657` two-grant row reproduced on a new plane.** 🔴 **A six-path probe called this "no licence" — it is the repository that exposed `§608`** |
| **Euro 7 compliance & risk modelling** — the only repository on Earth that names the regulation | [ShailjaB7901/Euro-7-Compliance-and-Risk-modelling-for-Vehicles](https://github.com/ShailjaB7901/Euro-7-Compliance-and-Risk-modelling-for-Vehicles) | ⛔ **NO licence file — 14 paths probed** (API also reports none) | 0 / 0 | 2026-04-06 | 🔴 **Live, on-topic, ungranted and three days short of nine months stale.** The whole EMEA open supply for a duty now in force |
| **Remote-monitoring terminal monitor** — `gb17691` + `gb32960` + `jt808` in one process | [lwp001/carmonitor](https://github.com/lwp001/carmonitor) | ⛔ **NO licence file — 16 paths** | 1 / 0 | 2023-06-14 | 🔵 **On-function and ungranted.** Cannot enter a paid engagement whatever its merit |
| **Diesel aftertreatment fault diagnostics** — monitors the SCR/DPF chain analytically | [Glitchfing/EmissionGuard-Intelligent-Diesel-Emission-Control-Fault-Diagnostics](https://github.com/Glitchfing/EmissionGuard-Intelligent-Diesel-Emission-Control-Fault-Diagnostics) | ⛔ **NO licence file — 16 paths** | 0 / 0 | **2026-12-11** | 🔵 **Eleven days old and the closest thing to an OBM analytics layer on the plane.** Ungranted |
| **EU type-approving simulator** — NEDC CO₂ from WLTP; the regulator's own code | [JRCSTU/CO2MPAS-TA](https://github.com/JRCSTU/CO2MPAS-TA) | ⚠️ **EUPL-1.1** (held since `pase 34`, 13,141 B `ea41d0dab8c7`) | **25** / 13 | 2023-11-15 | ⏸ **CARRIED, and re-measured: 27★ → 25★.** Reciprocal licence, unpushed since 2023, **losing stars in the month Euro 7 came into force** (`N462`) |

**Counts, stated plainly: 9 rows. 5 permissive** (3 × MIT, 2 × Apache-2.0), **1 reciprocal** (EUPL-1.1,
carried), **3 with no licence file at all**. **Star ceiling 67★; the one complete implementation of the
regulated quantity has 0★ and 0 forks.** 🔴 **Not one row implements the EMEA duty.**

### Rows found and NOT carried, with the reason

- [`lwp001/gb17691_rs`](https://github.com/lwp001/gb17691_rs) — live, ⛔ no licence, **0★**, and its own
  description says *"learn rust"*. **A learning exercise, recorded not tabled.**
- [`yueting1129/process_hbefa.py`](https://github.com/yueting1129/process_hbefa.py) — live, ⛔ no licence,
  0★. HBEFA emission-factor post-processing; **a script, not an artefact.**
- [`jgamblin/CarHackingTools`](https://github.com/jgamblin/CarHackingTools) — **MIT**, 986★, but an
  installer for CAN reverse-engineering tooling: **off-function for a monitoring duty and adjacent to the
  `G1087-8` exclusion. Recorded, not tabled, and the reason is written down so the next pass does not
  "discover" it.**
- `uholeschak/ediabaslib` — **GPL-3.0**, byte-read at **`license.md`** (34,627 B, `f2f55d3c6f0c`), 987★.
  **Off-function** (a BMW/VAG EDIABAS interpreter, not an emission monitor), so recorded and not tabled —
  but its grant is now READ rather than asserted. 🥇 **It was found by `p1148-path-gate`'s 18-path list
  after 16 hand-chosen paths had failed, which is why `G1148-6` opened and closed inside one pass.**

## 🏍️ New on 2026-12-22 (**fortieth pass**, pase 50 / `p1147`) — the **mandated powered-two-wheeler (L-category) braking** plane: **the first plane in this KB where the instrument everybody names does not contain the duty at all** — UN R78 and UN GTR No. 3 do **not** require ABS, FMVSS No. 122 only regulates ABS **if it is already fitted**, and the duty lives in a different instrument in each of the two regions that have one

**Why this plane.** `pase` 40–49 scoped every duty to **M and N** categories. In doing so this KB has
**ejected L-category artefacts six times while writing down that it was doing so** —
`agents/top.md:165`/`:166` (*"two-wheeler, not an M/N vehicle"*), `agents/top.md:4398` and
`agents/trending.md:743` (*"L-category, outside M/N scope of every instrument here"*),
`repos/trending.md:85` (*"the correct function on the wrong vehicle class"*), `repos/foundations.md:82`
(parked in layer **AU-4** and never worked) and `intel/market.md:4348` (Delegated Reg. (EU) **2025/1535**
excludes L-category from the CRA, recorded and not followed). 📌 **The blind spot was self-inflicted and
self-documented. This pass works the class, and the whole-word census that justified it is in
`compose/predictions_pase50.md`: `R78` 0 · `CBS` 0 · `anti-lock` 0 · `combined braking` 0 · `L3e-A2` 0 ·
`powered two-wheeler` 0 · `PTW` 0 · `168/2013` 0 · `AIS-150` 0 · `scooter` 0 · `moped` 0.** The two `ABS`
hits in 3.9 MB of corpus were both the **EDR "if recorded" logged field**, never a fitment duty.

🔴 **The plane this census pointed at FIRST, and why it was not worked.** The same census surfaced
`UN R161`/`UN R162` (anti-theft, immobiliser) at 1 hit each — debt **`G1087-8`**, which records the plane
as *deliberately* not worked because *"a market map of open artefacts against the immobiliser duty reads,
from the other side, as a parts list for stealing cars"*, and which says in terms that it is written down
*"so a later pass does not 'discover' the hole and fill it."* **`G1087-8` is REAFFIRMED, not paid.**
📌 **An inherited exclusion-by-judgement is the single easiest thing for a 40th pass to erode, because it
looks exactly like an unworked gap. Reporting that it was held is a result; silence would not be.**

### 🥇🥇🥇 THE HEADLINE — THE FITMENT DUTY AND THE PERFORMANCE STANDARD ARE DIFFERENT INSTRUMENTS, AND TWO OF FOUR REGIONS HOLD ONLY THE SECOND ONE

| Instrument | What it actually does | Does it require ABS to be fitted? |
| --- | --- | --- |
| **UN R78** / **UN GTR No. 3** | Braking **performance** for L-category | 🔴 **NO** — UNECE states plainly that *neither* requires ABS |
| **FMVSS No. 122** (77 FR 51650, eff. 1 Sep 2014; amended 86 FR 1292, 8 Jan 2021) | ABS **performance** requirements *"for motorcycles that are equipped with ABS"*, plus the ABS-malfunction telltale moved in from FMVSS 101 | 🔴 **NO** |
| **Reg. (EU) 168/2013, Annex VIII** | **Fitment** duty: ABS on new **L3e-A2 / L3e-A3**; **L3e-A1** may use ABS **or** CBS; **AxE** (enduro) and **AxT** (trial) exempt | 🟢 **YES — and it is not the UN text** |
| **Resolução CONTRAN 915/2022** (BR, signed 28 Mar 2022, DOU 1 Apr 2022, effective same day) | Brake-evaluation procedures **and** the obligation to use **ABS and/or CBS**; revoked 380/11, 395/11, 509/14, 519/15 | 🟢 **YES — "and/or", so CBS discharges it** |

📌 **The commercial consequence, stated plainly: a supplier who certifies a brake system to UN R78 or to
FMVSS No. 122 has satisfied the standard everyone cites and may still have fitted no ABS at all.**
Conformity to the named technical regulation **does not discharge the duty, because the duty is not in
it.** 🥇 **This is the nineteenth gate type in this KB and the first that is a property of the
INSTRUMENT'S SUBJECT — performance versus fitment — rather than of the duty, the artefact, the party,
the supply or the jurisdiction.** Every earlier gate asked *who must comply* or *with what*; this one
asks **whether the document cited is the document that binds.**

### The agent tier — 7 rows, every URL probed live with `git ls-remote`, every licence byte-read

🔧 **Instrument note, measured not assumed: `curl -sI` against `github.com` is BLIND in this session.**
It returned **HTTP 403 for all 11 names probed *and* for an invented control**
(`gmilano/repo-inventado-control-p1147`), so it cannot separate live from dead and **the fleet prompt's
`curl -sI` verification step was substituted, not skipped.** `git ls-remote` **does** discriminate:
**16 of 16 real names returned a HEAD hash, the invented control returned nothing.** Licences are
byte-read from `raw.githubusercontent.com` and adjudicated by the licence file's **TITLE LINE**, which
is `pase 49`'s `P656`. 🔴 **`gh api repos/{owner}/{repo}` is refused to this session** (repository scope),
so default branches come from `git ls-remote --symref` and metadata from `gh api search/repositories`.

| Agent / artefact | Repo | Licence — byte-read, title-line adjudicated | ★ / forks | Pushed | Lang | What it is, and what it is not |
| --- | --- | --- | --- | --- | --- | --- |
| 🆕 **ESP32-S3-Touch-OBD2** | [Gnzlt/ESP32-S3-Touch-OBD2](https://github.com/Gnzlt/ESP32-S3-Touch-OBD2) | ✅ **MIT** 1,073 B `b1cc656bc33c` — title line `MIT License` | **53★** / 7f | 2026-11-02 | C | **The highest-starred *permissive* artefact on the plane.** Live OBD2 dashboard for motorcycles on an ESP32-S3 touch display via a BLE ELM327. 🔴 Reads the bike; computes **no regulated quantity** |
| 🆕 **KTM-Nav-GEN3** | [Pavanayi1/KTM-Nav-GEN3](https://github.com/Pavanayi1/KTM-Nav-GEN3) | ✅ **MIT** 1,138 B `8c54a84bf41c` | **57★** / 22f | **2026-12-15** | Kotlin | **The most-starred artefact of any licence that is actively pushed.** Mirrors Google Maps turn-by-turn onto a KTM Gen-3 cluster, **on-device**. The forks/stars ratio (22/57) is the highest here — a sign of real reuse, not just bookmarking |
| 🆕 **revscope** | [santiquiroz/revscope](https://github.com/santiquiroz/revscope) | ✅ **Apache-2.0** 11,357 B `c71d239df917` | 5★ / 3f | 2026-11-11 | Kotlin | Android phone + cheap ELM327 → motorcycle or car trip computer. 🥇 **The ONLY row on this plane whose region is attributable from its DOCUMENTATION rather than guessed — `Colombia` appears 7× in the README** |
| 🆕 **ridedeck** | [yigitbuyukeren/ridedeck](https://github.com/yigitbuyukeren/ridedeck) | ✅ **Apache-2.0** 11,358 B `c95bae1d1ce0` | 3★ / 1f | **2026-12-21** | Kotlin | Motorcycle-**first** Android driving dashboard: GPS speed, voice navigation. Pushed the day before this pass. ⚠️ README is **14 bytes** — the code is newer than any description of it |
| 🆕 **iKawa** | [gabrielerandazzo/iKawa](https://github.com/gabrielerandazzo/iKawa) | ✅ **MIT** 1,074 B `ffb43351addc` | 7★ / 0f | 2026-07-28 | C | ESP32 auxiliary dashboard for Kawasaki motorcycles, acting as dashboard **and** vehicle interface at once |
| 🆕 **BMW R1300GS lighting controller** | [HagayBT/BMW-R1300GS-Smart-Backlight-Fog-Light-Controller](https://github.com/HagayBT/BMW-R1300GS-Smart-Backlight-Fog-Light-Controller) | ✅ **MIT** 1,064 B `d20fb9f873cc` | 7★ / 0f | 2026-05-23 | C++ | CAN-bus-integrated lighting controller reading factory CAN signals. **The only row that writes a vehicle function rather than reading one** |
| 🔴🆕 **RideConnect-iOS** | [Akshayykadam/RideConnect-iOS](https://github.com/Akshayykadam/RideConnect-iOS) | ⚠️🔴 **MIT BODY, UNEXECUTED TEMPLATE** 1,068 B `a568830569a0` — **title line is `Copyright (c) {{ year }} {{ organization }}`** | 8★ / 0f | 2026-11-30 | Swift | iPhone companion for KTM Duke 390/250 Gen 3, Adventure 390/250, Enduro 390, SMC R 390. **See `N446` — this is the finding of the pass on the licence axis** |

### 🥇🥇🥇 `N446` IN THE AGENT TABLE — THE FIRST LICENCE ERROR THIS KB HAS MEASURED THAT RUNS TOWARD *MORE* PERMISSIVE

`pase 49` established, over sixteen rows and four errors, that this KB's licence errors ran **uniformly**
in one direction: *a more permissive grant reported as less permissive* — i.e. toward **discarding a
usable asset**, which costs opportunity. **`RideConnect-iOS` is the first measured instance of the
opposite, and the opposite is the direction that costs money rather than opportunity.**

- `gh api search/repositories` reports `license.spdx_id = **MIT**`.
- The licence file byte-read from `raw.githubusercontent.com` carries the **complete MIT body** — which
  is why the classifier matches it — but its **first non-blank line is
  `Copyright (c) {{ year }} {{ organization }}`**, with **2 distinct unsubstituted placeholders**
  (`{{ year }}`, `{{ organization }}`) confirmed by `grep -o '{{[^}]*}}'`.
- 🔴 **So the grant names no grantor and no year.** A studio that reads the metadata field builds on it
  as MIT; a studio that reads the file finds a licence that **was never executed by anybody**.

📌 **This is the fleet prompt's own anti-pattern — *"NEVER leave a header or example row as data"* —
found in the WILD, inside a LICENCE, upstream of us.** The prompt warns the curator against shipping a
`| Nombre | Repo | Licencia |` row as an entity; here **the repository owner shipped
`{{ organization }}` as a copyright holder**, and the only instrument that catches it is a **title-line**
adjudicator. A first-hit ladder scanning for the string `MIT` anywhere in the file returns **MIT** and is
wrong in the expensive direction. 🥇 **`P656` (pase 49) was built to stop permissive grants being thrown
away; it turns out to also be the only thing standing between this KB and an unexecuted grant.**

## 🧭 New on 2026-12-22 (**thirty-ninth pass**, pase 49 / `p1142`) — the **broad-sweep** pass, run out of rotation: **the licence CLASSIFIER, not the licence CHANNEL, is where this KB's grant data breaks — four errors in sixteen rows and ALL FOUR run the same way, a more permissive grant reported as less permissive**

**Why this pass is not a duty plane.** `pase` 40–48 each took one mandated duty plane. This pass was
dispatched by the hourly scheduler, which is **frozen on `education`** (see `§591`), and it ran the
fleet-standard broad sweep instead: eight mandated searches, then verification. **The plane is the
VERIFICATION INSTRUMENT itself**, and it broke in a direction that costs money.

🥇🥇🥇 **THE HEADLINE — A FIRST-HIT LICENCE LADDER IS NOT A LICENCE DETECTOR, AND ITS ERRORS ARE NOT
RANDOM.** This pass wrote three successive classifiers over the **same** bytes from the **same** channel
(`raw.githubusercontent.com`, the channel this KB has used since `pase 21`). Measured error log:

| v | rule | rows wrong | what it got wrong | direction of the error |
| --- | --- | --- | --- | --- |
| v1 | first hit, MPL tested AFTER the GNU family | **3 / 15** | `esmini`, `COVESA/vehicle_signal_specification`, `COVESA/vsomeip` read as **AGPL/GPL** | **permissive → copyleft** |
| v2 | MPL/EPL first, but `AFFERO` before `LESSER` | **2** | `odoo/odoo` read as **AGPL**, `dolibarr/dolibarr` read as **AGPL** | **permissive → copyleft** |
| v2 | six fixed paths, case-sensitive | **1 false absence** | `frappe/erpnext` read as **NO-LICENCE-FILE** | **licence → no licence** |
| v3 | adjudicate by the licence file's **TITLE LINE**, + lowercase paths | **0 on re-test** | — | — |

📌 **`49-L1`: a licence file's identity is in its TITLE; its body names its NEIGHBOURS.** MPL-2.0 §1.12
defines "Secondary License" by **naming GPL, LGPL and AGPL**; GPL-3.0 **§13** names the **Affero**
licence. Any detector that greps the body for a licence name therefore reads the *neighbour* and reports
it as the *grant*. 🔴 **All four errors ran toward LESS permissive or NO grant — the direction that makes
Globant discard a reusable asset.** A classifier that errs this way is not conservative; it is
**silently destructive**, and it destroys exactly the assets this KB exists to find.

🥇🥇 **`NOASSERTION` SAVED THE MOST ON-THEME REPOSITORY OF THE PASS.** `auto-agent-protocol` reports
`license.spdx_id = NOASSERTION` through the search channel; its **file grants Apache-2.0** (title line
read). 📌 **`49-L2` confirms `technology`'s `62-L4` on a second industry and a second channel:
`NOASSERTION` is not a risk signal, it is an instruction to OPEN THE FILE.** Discarding on the metadata
would have thrown away the only agentic *automotive contract* this KB has ever found, pushed 8 days ago.

⚠️ **Credit where it is owed:** this pass did **not** discover the two-channel method — the header of this
very file records it from `pase 21`. What is new here is that the channel was never the weak link; **the
adjudicator was.**

### The verified agent tier — 15 rows, every one probed this pass

Liveness: `git ls-remote <url> HEAD` → SHA (rc 0) vs `rc 128`. Licence: **title line of the licence file
byte-read** from `raw.githubusercontent.com`. ⚠️ `gh api repos/{owner}/{repo}` is **BLIND** here — see
`§590`. Stars/`pushed` from the search channel. Control `gmilano/repo-inventado-control-49` → **DEAD**.

| Agent / model | Repo | Licence (title-read) | HEAD | ★ / pushed | What it actually is |
| --- | --- | --- | --- | --- | --- |
| openpilot | [commaai/openpilot](https://github.com/commaai/openpilot) | **MIT** | `104c687` | ★66 490 | Driving agent in production on 300+ car models; the reference open ADAS |
| sunnypilot | [sunnypilot/sunnypilot](https://github.com/sunnypilot/sunnypilot) | **MIT** | `fa0c401` | — | openpilot fork with a different intervention policy; same MIT grant |
| Apollo | [ApolloAuto/apollo](https://github.com/ApolloAuto/apollo) | **Apache-2.0** | `706a47a` | — | Full AV stack (Baidu); the APAC reference platform |
| Autoware | [autowarefoundation/autoware](https://github.com/autowarefoundation/autoware) | **Apache-2.0** | `cbca487` | — | ROS 2 AV stack; the EMEA/JP reference platform |
| Autoware Universe | [autowarefoundation/autoware_universe](https://github.com/autowarefoundation/autoware_universe) | **Apache-2.0** | `fa32400` | — | The module set Autoware actually ships |
| Alpamayo | [NVlabs/alpamayo](https://github.com/NVlabs/alpamayo) | **Apache-2.0** | `11a0e01` | ★2 098 · 2026-09-09 | NVIDIA's open AV reasoning model family — **the 2026 claim, verified** |
| DriveLM | [OpenDriveLab/DriveLM](https://github.com/OpenDriveLab/DriveLM) | **Apache-2.0** | `1de72a7` | — | Graph-of-thought VQA driving agent; language *as* the planner interface |
| Driving-with-LLMs | [wayveai/Driving-with-LLMs](https://github.com/wayveai/Driving-with-LLMs) | **Apache-2.0** | `fb323d6` | — | Wayve's LLM driving agent + its object-level prompt format |
| DriveLikeAHuman | [PJLab-ADG/DriveLikeAHuman](https://github.com/PJLab-ADG/DriveLikeAHuman) | **MIT** | `e17b7b5` | — | LLM reasoning agent; closed-loop in simulation |
| UniAD | [OpenDriveLab/UniAD](https://github.com/OpenDriveLab/UniAD) | **Apache-2.0** | `609ee08` | — | Planning-oriented unified perception→planning |
| VAD | [hustvl/VAD](https://github.com/hustvl/VAD) | **Apache-2.0** | `1688c4b` | — | Vectorised scene representation for end-to-end driving |
| SMARTS | [huawei-noah/SMARTS](https://github.com/huawei-noah/SMARTS) | **MIT** | `c113dd7` | ★1 136 · **2025-01-31** | Multi-agent driving-interaction platform. 🔴 **LIVE but DORMANT — 23 months unpushed** |
| auto-agent-protocol | [auto-agent-protocol/auto-agent-protocol](https://github.com/auto-agent-protocol/auto-agent-protocol) | **Apache-2.0** (API says `NOASSERTION` — refuted by file) | `d7c8e62` | ★115 · 2026-12-14 | 🥇 Open automotive contract for **MCP / A2A / Personal Agent Protocol**: dealer discovery, inventory, evidence, pricing, consented inquiries |
| CarDash | [surendranb/CarDash](https://github.com/surendranb/CarDash) | **MIT** | `01074df` | — | OBD-II AI assistant; the cheapest real retrofit demo on this shelf |
| open-mechanic | [speed785/open-mechanic](https://github.com/speed785/open-mechanic) | **MIT** | `fc01063` | ★77 · 2026-08-29 | OBD2 diagnostic assistant; head row of the `OBD2 AI` token |

### Rows found and REFUSED, with the reason

| Candidate | Why it is not in the table above |
| --- | --- |
| [XiaomiAutoL3/DriveZero](https://github.com/XiaomiAutoL3/DriveZero) | **LIVE (`73f4cd3`, ★157) but NO LICENCE FILE** — both channels agree. End-to-end driving, and **legally unusable**: no grant, no reuse. |
| [ThinkOffApp/CarWatch](https://github.com/ThinkOffApp/CarWatch) | **AGPL-3.0** (`c331a05`, ★308, title-read AND API agree). Real automotive agent — Pi 5 + dashcam + local AI — but AGPL is outside this KB's permissive brief. **Listed, not recommended.** |
| [OpenSparX/MasterAgent](https://github.com/OpenSparX/MasterAgent) | **Apache-2.0** (`432189c`, ★967) but **NOT automotive** — on-device agents on Qualcomm NPU. Head row of the `automotive AI agent` token and a **false positive for the industry**; genuinely useful as in-vehicle edge substrate. |
| [input-output-hk/daedalus](https://github.com/input-output-hk/daedalus) | 🔴 **NOISE.** Head row of `ADAS open source` (★1 243, Apache-2.0) and it is the **Cardano cryptocurrency wallet**. |


## 🍺 New on 2026-12-18 (**thirty-eighth pass**, pase 48 / `p1091`) — the mandated **alcohol-interlock installation facilitation** and **advanced impaired-driving prevention** plane (Delegated Reg. (EU) **2021/1243** · **EN 50436-7** · US IIJA **§ 24220** · **DADSS**): **the first plane in this KB where the binding duty is a CONNECTOR AND A DOCUMENT, and the document it names was WITHDRAWN while the duty kept pointing at it.** Second headline: `pase 47`'s replacement variable — *the implementation language predicts portability* — is **REFUTED here**, and the variable that actually predicts it is **whether the project stands on a DATASET or on a BOARD**

**Plane virginity, grepped before the envelope was sealed:** `EN 50436` **0** · `BAC` **0** ·
`breathalyzer` **0** · `DADSS` **0** · `drunk` **0** · `sobriety` **0** · `blood alcohol` **0** ·
`24220` **0** · `ignition interlock` **0** · `interlock` **1** (the *name* of 2021/1243 in a list of
amending acts) · `alcohol` **5**, and **all five are the roadside or licence side**, never fitment.
Positive controls on the neighbouring plane: `ADDW` **42** · `DDAW` **31** · `drowsiness` **22** ·
`DMS` **144**. This KB had measured *whether the driver is paying attention* and *what the police do at
the roadside*; it had never measured **whether the vehicle may be started at all**.

### 🥇🥇🥇 The duty is a socket and a PDF, and neither of them is code

`P1091-2` **ACCURATE.** Delegated Reg. (EU) 2021/1243 of 19 April 2021 requires **alcohol interlock
installation facilitation** in M and N category vehicles. Read literally, it asks the manufacturer for
three things, and **not one of them is a detection function**:

| What the regulation asks for | What it is |
|---|---|
| The vehicle must *"allow the fitting or retrofitting of an alcohol interlock complying with European Standards EN 50436-1:2014 or EN 50436-2:2014+A1:2015"* | a **wiring provision** |
| An *"alcohol interlock installation document ('installation document'), conforming to European Standard EN 50436-7:2016"*, covering **at least one** of that standard's Annex C options **3a, 3b or 3c** | a **PDF** |
| *"vehicle alcohol interlock facilitation information … is accessible in accordance with Annex X of Regulation (EU) 2018/858"* | a **publication duty** |

⚠️ All three quoted as the search channel surfaced them from the EUR-Lex text; **`eur-lex.europa.eu`
itself was refused by this session's network policy for the 37th consecutive time** (`G1091-1`), so the
regulation did **not** enter as primary law. 🔴 **A vehicle can be fully compliant with this duty while
containing zero lines of impairment-detection code.** The device is the *aftermarket's* problem; the OEM
owes a connector and a document.

### 🥇🥇🥇 And the document the binding law names has been WITHDRAWN

`P1091-3` **ACCURATE, and sharper than sealed.** The standard is paywalled as predicted — but the real
finding is one edition deeper:

| Edition | Status | Price found | Seller |
|---|---|---|---|
| **EN 50436-7:2016** — *the edition Delegated Reg. (EU) 2021/1243 names by date* | 🔴 **withdrawn from 1 August 2024** | **€16.12** incl. tax (PDF) | Estonian EVS |
| EN 50436-7:2016, national adoption | replaced by STN EN 50436-7:2024-10 | **€12.69** (PDF) | Slovak standards office |
| SS-EN 50436-7 (Swedish, 2017) | national edition | **433 SEK** (PDF) | SIS |
| **EN 50436-7:2024** — published **26 July 2024**, CENELEC **CLC/BTTF 116-2** | ✅ current | not published in any result | — |
| DIN EN 50436-7 ; VDE 0406-7:2025-06 | current German adoption | not published in any result | DIN |

🔴 **The binding instrument points at a withdrawn edition, and the current edition explicitly disclaims
the factory case**: EN 50436-7:2024 *"does not cover the installation of the alcohol interlock during the
production of the vehicle"*. So the standard that the vehicle-side duty cites is, by its own scope
statement, **an aftermarket fitter's document**. ⚠️ Secondary; the standards' own texts were not read,
only their catalogue entries.

📌 **Compare `pase 36`.** That pass measured the eCall MSD encoding at **1,385 SEK** and found one usable
repository at zero stars. This plane's gatekeeping document costs **433 SEK or €12–16** — roughly a
**third** — and the open tier is no better. **Price is not what is keeping this layer empty.**

### The rows. Sixteen, every one `git ls-remote` rc=0 and every licence byte-read

**Method, stated before the table.** Liveness is `git ls-remote` **by exit code with no pipe** — this KB
has twice refuted the fleet prompt's `curl -sI` instruction with controls, because GitHub serves **200**
from a soft page for a repository that does not exist. **Known-false control in the same sweep:**
`gmilano/this-is-a-known-false-control-p1091` → **rc=128**; positive control `commaai/openpilot` →
**rc=0**. `default_branch` was measured **before the first byte** — `P1091-9` **ACCURATE**, two of
sixteen are not on `main`. Licences are read from `raw.githubusercontent.com` (**200**) and published
with **byte count and digest**, so each verdict can be re-checked from its own row.

| Repository | Licence (byte-read) | ★ | Branch | Pushed | Language | `sensors_served` | On-function? |
|---|---|---|---|---|---|---|---|
| [danielmarchis/AlcoLock](https://github.com/danielmarchis/AlcoLock) | ✅ **MIT** 1,076 B `0e08257ea07c` | 0 | main | 2026-06-20 | C++ | **1** — MQ-3 | 🥇 **yes, and it is the only one that interlocks a vehicle** |
| [Candycran/passive-alcohol-drivetrain-control](https://github.com/Candycran/passive-alcohol-drivetrain-control) | 🔴 **NO LICENCE FILE** (5 filenames probed on `main`) | 1 | main | 2026-10-02 | C++ | **2** — alcohol vapour **+ CO₂ breath confirmation** | 🥇🥇 **yes, and it is the only PASSIVE architecture — and it is unusable** |
| [farzadnadiri/DriverStateNet](https://github.com/farzadnadiri/DriverStateNet) | ✅ **MIT** 1,402 B `cd2ae37d4180` — **API says `NOASSERTION`** | 0 | main | 2026-11-12 | Jupyter Notebook | **3** — sim telemetry + gaze + front camera | yes, multimodal |
| [Akram-Safiyazov/gaze-dwi-detection](https://github.com/Akram-Safiyazov/gaze-dwi-detection) | ✅ **MIT** 1,114 B `381248874ab0` | 1 | main | 2026-08-20 | Python | **1** — binocular gaze, 4 channels @ 60 Hz | yes, and **interpretable** |
| [Shriraam15/smart-helmet-c](https://github.com/Shriraam15/smart-helmet-c) | ✅ **MIT** 1,079 B `6a8d956e9a9b` | 1 | 🔴 **`master`** | 2026-09-30 | C | **1** — MQ-3 + crash | two-wheeler, not an M/N vehicle |
| [itsmeniranjankr/Smart-Helmet-System](https://github.com/itsmeniranjankr/Smart-Helmet-System) | ✅ **MIT** 1,069 B `ab2e14c455d7` | 2 | main | 2026-02-08 | HTML | **1** — MQ-3 | two-wheeler |
| [bg0710/alcohol-detection-machine-safety-interlock](https://github.com/bg0710/alcohol-detection-machine-safety-interlock) | ✅ **MIT** 1,070 B `cd1320bbc767` | 0 | main | 2026-09-29 | C | **1** — MQ-3 | **machine** safety, not a vehicle |
| [Rohan-Redd/Drunk-Driving-and-Detection-System](https://github.com/Rohan-Redd/Drunk-Driving-and-Detection-System) | ✅ **MIT** 1,077 B `27640e89ff25` | 0 | main | 2023-08-05 | — | **1** | Li-Fi demonstrator |
| [Mustafa9-CC/Alcohol-Breathalyzer](https://github.com/Mustafa9-CC/Alcohol-Breathalyzer) | ✅ **MIT** 1,070 B `dac7cb75e26c` | 1 | main | 2025-11-20 | — | **1** — MQ series + I²C LCD | bench breathalyser |
| [kdeoliveira/breathalyzer](https://github.com/kdeoliveira/breathalyzer) | ✅ **MIT** 1,074 B `99274467e32c` | 1 | 🔴 **`dev`** | 2022-06-16 | Java | **0** — phone app | no sensor |
| [bscript90/BS-Breathalyzer](https://github.com/bscript90/BS-Breathalyzer) | ✅ **MIT** 1,064 B `7958e068320a` | **20** | main | 2024-11-23 | Lua | **0** | 🔴 **no — a FiveM role-play script. The star leader of the plane is a VIDEO GAME MOD** |
| [STEPHANIE3004/voiture-robot-intelligente](https://github.com/STEPHANIE3004/voiture-robot-intelligente) | ✅ **MIT** 1,092 B `2ca3d2810a97` | 0 | main | 2026-12-14 | — | drowsiness, 5 signals | 🔴 **no — and it is the ONLY repository GitHub returns for the token `EN 50436`** |
| [bdne/OpenDriver](https://github.com/bdne/OpenDriver) | 🔴 **NO LICENCE FILE** (5 filenames probed on `main`) | 2 | main | 2025-08-27 | Python | **dataset** | the plane's only open *dataset* claim, and it is ungranted |
| [Badan78/Etilotest---AlcoLock](https://github.com/Badan78/Etilotest---AlcoLock) | 🔴 **NO LICENCE FILE** | 0 | main | **2026-12-07** | — | **1** | freshest on the plane; Romanian documentation |
| [Priscillacahino/AlcoLock_Bloqueio-Veicular-Antialcool](https://github.com/Priscillacahino/AlcoLock_Bloqueio-Veicular-Antialcool) | 🔴 **NO LICENCE FILE** | 1 | main | 2026-09-28 | — | **1** | Portuguese documentation |
| [Safwan-2006/8051-alcohol-ignition-interlock](https://github.com/Safwan-2006/8051-alcohol-ignition-interlock) | 🔴 **NO LICENCE FILE** | 0 | main | **2026-12-11** | — | **1** — MQ-3 on AT89C52 | 8051 coursework |

### 🥇🥇 `P1091-1` — HALF ACCURATE, AND THE REFUTED HALF KILLS `pase 47`'s REPLACEMENT VARIABLE

`pase 47` sealed `platforms_served ≤ 2` and measured **3**; its refutation nominated a replacement
variable — *"the two rows that abstract hardware as a design goal are both **Rust**"* — i.e. **the
implementation language predicts portability**. This pass re-issued the column as `sensors_served: N`
beside `language` and sealed two halves:

| Sealed half | Measured | Verdict |
|---|---|---|
| `≥ 60 %` of on-function rows serve exactly **one** sensor | **10 of 13 = 76.9 %** (n=13 on-function rows) | ✅ **ACCURATE** |
| **No Python row** serves more than one sensor | `DriverStateNet` is **Jupyter/Python** and serves **3** | 🔴 **REFUTED** |

🔴 **And the C++ rows split the other way.** `danielmarchis/AlcoLock` is C++ and serves **1**;
`Candycran/passive-alcohol-drivetrain-control` is C++ and serves **2**. The same language sits on both
sides of the line, so **language carries no signal on this plane at all**.

🥇 **The variable that does predict it: DATASET-BACKED vs BOARD-BACKED.** Every row that serves more than
one sensor stands on something that is not a board — `DriverStateNet` on Toyota Research Institute's
**Impaired Driving Dataset**, `Candycran` on a **MATLAB/Simulink** vehicle model. **Every** row that
stands on a physical board serves exactly one sensor, in C, C++, HTML and on an 8051 alike.
**Impact Globant**: when the question is *"can this be re-targeted to our customer's sensor set?"*, do
not ask what it is written in. Ask what it was **validated against**. A notebook on a dataset ports; a
firmware on an MQ-3 does not, however well it is written.

### 🔴 `P1091-5` REFUTED BY EXACTLY ONE — for the second consecutive pass

Sealed: `≤ 2` embarkable rows (live **and** permissive **and** on-function **and** automotive-framed).
Measured **3** — `danielmarchis/AlcoLock`, `Akram-Safiyazov/gaze-dwi-detection`,
`farzadnadiri/DriverStateNet`. 📌 **`pase 47` sealed a count and was refuted by one; `pase 48` sealed a
count and was refuted by one. Twice is not yet a law, and it is recorded so the third instance can be
recognised: my sealed counts on this plane run LOW by one.**

### 🥇🥇 A new `NOASSERTION` cause, and the first licence on any plane that names what it does NOT cover

`farzadnadiri/DriverStateNet` carries **1,402 B** where this KB's MIT band is **1,024–1,086 B**. The
excess is not a mutation: grant, conditions **and** warranty are all three **canonical and intact**, and
then an appendix follows after a `---` rule:

> *"This license covers the original code in this repository (`src/`, `notebooks/`, `scripts/`, `app/`,
> `tests/`) only. It does not cover, and does not grant any rights to, the Impaired Driving Dataset (IDD)
> or the vendored `dataset/` pipeline published by Toyota Research Institute, which are governed by their
> own terms."*

🔴 **GitHub's API labels this repository `NOASSERTION`.** That is a **new cause** for this KB's
`NOASSERTION` ledger: not a missing file, not a mutated grant, not a pointer — **a complete MIT grant
followed by a scope appendix.** The badge says "unknown" about a file that is *more* explicit than a bare
MIT, not less. 🥇 **This KB's oldest law — read the blob, not the badge — gets its sharpest case: here the
badge is not merely imprecise, it is inverted.**

📌 **And the appendix is a supplier doing this KB's own job.** `data/README.md` (read, 200) states TRI's
pipeline is *"vendored … with no LICENSE file, so its terms for redistribution aren't established -- it
isn't copied into this repo"*. An unaffiliated author reached the same verdict this KB reaches, and acted
on it by **not shipping the code**. ⚠️ TRI's dataset terms were **not** verified: `toyotaresearchinstitute.github.io`
was not fetched (`G1091-4`).

### 🥇 The tool/data gradient, measured TWICE and independently on one plane

| Row | Tool | Data |
|---|---|---|
| `farzadnadiri/DriverStateNet` | **MIT**, 1,402 B, byte-read | TRI **IDD** — *"not ours to release"*, separate terms |
| `Akram-Safiyazov/gaze-dwi-detection` | **MIT**, 1,114 B, byte-read | *"The raw 60 Hz recordings are not ours to release"* — only **derived** features ship |

`P1091-6` **ACCURATE on its face and nearly useless, as declared when sealed.** Of 16 rows, **10 carry a
readable licence file and 10 of those 10 are MIT** — **100 %** permissive. ⚠️ **That is not a rate**
(`education` debt 7): the denominator is 10 and the interesting number is the other one — **6 of 16 rows
have no licence file at all**, and they include **the only passive architecture on the plane**.
**Impact Globant**: on this plane the licence is never what blocks you. **The data is**, and in both
measured cases the author says so in writing. Budget a data-collection work package, not a licence review.

### 🔧 A correction to one of this KB's own published constants

This KB's second pass published the MIT band as **≈ 1,024–1,086 B** and has used it since to decide
whether a short file is a grant or a pointer. **Three of the ten MIT files read today sit above that
upper bound and all three are canonical**: `Akram-Safiyazov/gaze-dwi-detection` **1,114 B**,
`STEPHANIE3004/voiture-robot-intelligente` **1,092 B**, and — far outside — `farzadnadiri/DriverStateNet`
**1,402 B**. The cause is mundane and should have been predicted: **the copyright line is
variable-length**, and two holders on one line (*"Ryan Miller, Akram Safiyazov"*) or an accented
four-part name both push past 1,086 B. 🔧 **The band is a prior, not a test.** It is sound for spotting a
**sub-1 kB pointer**; it must never be used to reject a file for being *too long*, which is the direction
in which a scope appendix — the most informative thing a licence file can carry — makes it fail.

## 🧒 New on 2026-12-18 (**thirty-seventh pass**, pase 47 / `p1090`) — the **rated child-presence-detection (CPD) / in-cabin occupant-sensing** plane (Euro NCAP CPD · C-NCAP 2024 · Latin NCAP 2026 · US HOT CARS Act): **the first plane in this KB where NOT ONE of the four regions has a binding in-force fitment mandate — three run on a RATING and the one with the statute has no rule.** Second headline: the nominated boolean-to-count gate is **REFUTED by one**, and the thing that predicts portability turns out to be the **implementation language**

> **Plane virginity, controlled before the first search** (whole-token grep, eight content files):
> `child presence` **0** · `vital sign` **0** · `mmWave` **0** · `UWB` **0** · `60 GHz` **0** ·
> `HOT CARS` **0** · `heatstroke` **0** · `rear seat reminder` **0**. The 7 hits on `CPD` are **all
> seven the substring `CCPD`**, a licence-plate dataset — zero on-function.
> Positive controls in the same grep: `DMS` **144** · `driver monitoring` **31** · `Euro NCAP` **38** ·
> `occupant` **16** · `in-cabin` **12**.
> 📌 **This KB has measured *who is driving* thirty-one times. It had never once measured *who is left
> behind after the driver walks away*.**

### 🥇🥇🥇 `§574` — THE NOMINATED GATE, AND IT IS REFUTED BY ONE — BUT THE REFUTATION NAMES THE REAL VARIABLE

`education` `p1086` nominated re-issuing the `tied?` boolean as `instances_served: N`. The automotive
reading of "instance" is not a campus, it is a **sensor part number or a host board**, so the column is
re-issued here as **`platforms_served: N`** — `0` = no hardware target named, `1` = exactly one part and
one host, `N` = a family or an abstraction.

**I sealed `at most 2` rows in `N > 1`. Measured: `3` implementations.** 🔴 **`P1090-1` REFUTED, by one,
and published as refuted.**

| Row | Platforms named in the README, read by bytes | `platforms_served` |
|---|---|---|
| [thedevleon/bgt60trxx-rs](https://github.com/thedevleon/bgt60trxx-rs) | BGT60TR13C · BGT60TR13CTOBO1 · BGT60UTR11AIP × ESP32-C6 · ESP32-S3 | **6** (3 sensors × 2 hosts) |
| [KylinC/mmVital-Signs](https://github.com/KylinC/mmVital-Signs) | IWR6843AOPEVM · IWR6843ISK | **2** |
| [Bare-Metal-Mafia](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Bare-Metal-Mafia) | Gazebo simulation **and** real hardware, by construction | **≥2** |
| [Infineon/micropython-radar-bgt60](https://github.com/Infineon/micropython-radar-bgt60) | BGT60TR13C on PSoC 6 | **1** |
| [divide-by-cucumber/WioTerminal_BGT60_CPD](https://github.com/divide-by-cucumber/WioTerminal_BGT60_CPD) | Wio Terminal + BGT60LTR11AIP | **1** |
| [mobility-lab-vsb/sdv-ivi-cpd-app](https://github.com/mobility-lab-vsb/sdv-ivi-cpd-app) · [Six_In_Sync](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Six_In_Sync) | no hardware named — consume signals only | **0** |
| the four CV / dataset rows below | no hardware named | **0** |

🥇 **What the refutation buys, which the boolean never could: the variable that predicts portability is
the IMPLEMENTATION LANGUAGE, not the licence and not the star count.** The two rows that abstract the
hardware *as a design goal* — `bgt60trxx-rs` (a `no_std` async SPI library over a sensor **family**) and
`Bare-Metal-Mafia` (whose README forbids CAN, GPIO, UDS and SOME/IP inside `guardian.rs` and permits only
uProtocol service URIs) — **are both Rust**. The Python and Arduino rows are written against one board and
serve one board. **`mmVital-Signs` is the honest middle: Python, `N=2`, but both boards are the same TI
family — it serves two parts, not two architectures.**
🔧 **So `platforms_served` needs a second digit to be a buying signal: `N` parts across `M` architectures.
`bgt60trxx-rs` is `6/2`; `mmVital-Signs` is `2/1`. A boolean lost both digits.**

### The agent and model tier — **10 rows, all 10 resolved by SHA, all 10 licences byte-read**

No row here is a header and no row is an example. Ten real repositories were found on this plane and ten
rows are written. Liveness by `git ls-remote` **exit code, no pipe**; licence by byte-read from
`raw.githubusercontent.com` with `default_branch` taken from `search/repositories` (see `§577`).

| Repo | Licence (bytes, `sha256_12`) | ★ | Branch | Last push | `platforms_served` | What it actually does |
|---|---|---|---|---|---|---|
| [mobility-lab-vsb/sdv-ivi-cpd-app](https://github.com/mobility-lab-vsb/sdv-ivi-cpd-app) | **GPL-3.0** (35,149 B, `3972dc9744f6`) | 2 | `main` | 2026-08-20 | **0** | The only in-vehicle CPD **HMI** on the plane. Subscribes to six `Vehicle.Cabin.ChildPresenceDetection.*` signals on a **KUKSA databroker**; escalation countdown, cabin temperature, breathing; SSE to the UI, MQTT v5 to cloud. VŠB Ostrava (**EMEA**, Czechia) |
| [Eclipse-SDV-Hackathon-Chapter-Four/Bare-Metal-Mafia](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Bare-Metal-Mafia) | **Apache-2.0** (11,357 B, `c71d239df917`) | 1 | `main` | 2026-10-10 | **≥2** | "Guardian Loop": detect child → read cabin temperature → grade the danger → act (A/C, windows, alarm). Rust `guardian.rs` over **uProtocol + Zenoh + ROS 2/Gazebo**. Ships a `docs/Achieved.md` that states what it did **not** achieve |
| [Eclipse-SDV-Hackathon-Chapter-Four/Six_In_Sync](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Six_In_Sync) | 🔴 **NO LICENCE FILE** (5 names × `main`, all 404) | 1 | `main` | 2026-10-08 | **0** | The same Guardian Loop brief, same org, same hackathon week, uProtocol — **and no grant** |
| [Infineon/micropython-radar-bgt60](https://github.com/Infineon/micropython-radar-bgt60) | **MIT** (1,080 B, `1d41c3640d45`) | 8 | `main` | **2026-12-14** | **1** | MicroPython driver for **XENSIV BGT60TR13C**, the 60 GHz part the CPD market is actually built on. Pushed four days before this pass |
| [Infineon/arduino-xensiv-radar-sensor-bgt60tr13](https://github.com/Infineon/arduino-xensiv-radar-sensor-bgt60tr13) | **MIT** (1,080 B, `1d41c3640d45` — **byte-identical to the row above**) | 8 | `main` | 2026-07-30 | **1** | Arduino library for the same part |
| [Infineon/radar-bgt60](https://github.com/Infineon/radar-bgt60) | **MIT** (1,080 B, `5fe09e8d1b49`) | 15 | **`master`** | 2026-05-18 | **1** | C++ library, BGT60LTR11AIP (presence/motion, not vital signs) |
| [thedevleon/bgt60trxx-rs](https://github.com/thedevleon/bgt60trxx-rs) | **MIT** (1,061 B, `0f1ea196a73c`) | 5 | `main` | 2025-04-14 | **6** | `no_std`, async Rust SPI driver across the **BGT60TRxx family**. The most portable row on the plane |
| [KylinC/mmVital-Signs](https://github.com/KylinC/mmVital-Signs) | **Apache-2.0** (11,357 B, `c71d239df917`) | **245** | `main` | 2023-05-11 | **2** | The most-starred **vital-signs** implementation: standard Python API over TI IWR6843. **Not automotive** — and stale since 2023 |
| [phish-tech/mmWave-Heartbeat-Dataset-Preprocessing-Toolbox-](https://github.com/phish-tech/mmWave-Heartbeat-Dataset-Preprocessing-Toolbox-) | **MIT** (1,067 B, `a26ce3092110`) | 68 | `main` | 2026-04-15 | **0** | Raw 77 GHz `.bin` data **plus** a MATLAB preprocessing pipeline — the data tier, and it is **permissive** |
| [Rc-W024/VS_DATASET](https://github.com/Rc-W024/VS_DATASET) | **MIT** (1,067 B, `e195223160c2`) | 16 | `main` | **2026-12-10** | **0** | 120 GHz mmWave radar vital-signal dataset, paper-backed, pushed eight days before this pass |

**Second tier — on-function CPD, automotive-framed, and every one of them a single-author project.**
Written because a KB that publishes only the ★245 row would hide that *the people solving the actual duty
have no stars at all*.

| Repo | Licence (bytes) | ★ | Branch | Region evidence, read from code/docs — **never from the name** |
|---|---|---|---|---|
| [divide-by-cucumber/WioTerminal_BGT60_CPD](https://github.com/divide-by-cucumber/WioTerminal_BGT60_CPD) | **GPL-3.0** (35,149 B) | 0 | `main` | Seeed Wio Terminal + Infineon BGT60 — hardware named, **no region evidence in the repo**: not attributed |
| [ThiagoGSL/Child_in_Car_Safety_Detection_System](https://github.com/ThiagoGSL/Child_in_Car_Safety_Detection_System) | **MIT** (1,069 B, `026d889b9367`) | 0 | `main` | README is **204 B** — too thin to attribute. ⚠️ **Not attributed to LATAM**: a Portuguese-looking author name is not regional evidence (`education` debt 10) |
| [QsingularityAi/Child_presence_detection_yolo](https://github.com/QsingularityAi/Child_presence_detection_yolo) | **MIT** (1,071 B, `8a5f364a3a0c`) | 0 | `main` | YOLO-based; no hardware, no domain, no region evidence |
| [bogdan734/cv-video-analytics](https://github.com/bogdan734/cv-video-analytics) | **MIT** (1,073 B, `4e1f4e6a5f30`) | 0 | `main` | YOLO11 + ByteTrack/BoT-SORT on **CCTV footage**, not in-cabin — adjacent, not on-function |

### 🔴🔴 `§575` — A 1,180-BYTE LICENCE FILE IN THE MIT LENGTH BAND THAT **NEGATES** THE MIT GRANT

[luizfasiqueira/byd-car-sdk](https://github.com/luizfasiqueira/byd-car-sdk) (★3, branch **`master`**) is
one of the three independent carriers of the `ChildPresenceDetection` signal name (`§576`). GitHub labels
it **`NOASSERTION`**. Byte-read, the file is **1,180 B** and begins **`All Rights Reserved`**:

> *"This software and associated documentation files (the "Software") are proprietary. **No license,
> express or implied, is granted** to any person to use, copy, modify, merge, publish, distribute,
> sublicense, and/or sell copies of the Software, except with the prior written permission…"*

🥇 **Sixth failure mode of this KB's licence detector, and the nastiest so far.** The file keeps **MIT's
verb list verbatim** — *use, copy, modify, merge, publish, distribute, sublicense, and/or sell* — and
inverts the one word that matters. It also sits **inside the MIT length band** this KB established in the
Catena-X pass (MIT ≈ 1,024–1,086 B; this is 1,180 B, 94 B over the top of the band but far below every
other licence's canonical length).
🔧 **The repaired rule: the length band is NECESSARY AND NOT SUFFICIENT, because a NEGATED MIT sits next
to the band and reads as MIT to anything that matches phrases. Anchor on the TITLE LINE — this file's
title line is `All Rights Reserved`, and that is the whole finding.** (Same shape as the OCPP pass's
GPL-3.0-named-AGPL defect, one level deeper: there the body lied, here the *vocabulary* does.)

### `§576` — THE SIGNAL NAME EXISTS IN THREE INDEPENDENT PLACES AND IN **NONE** OF THEM IS IT A STANDARD

`search/code` on the artefact name `ChildPresenceDetection` returns **113 code hits**. Three independent
carriers, each verified by byte-read:

| Carrier | Evidence | What it means |
|---|---|---|
| **An OEM cloud protocol** | [openhab/openhab-addons](https://github.com/openhab/openhab-addons) (**EPL-2.0**, ★2,065, pushed **2026-12-18**) carries `ChildPresenceDetectionWarningLastEvent` in `bundles/org.openhab.binding.mercedesme/proto/vehicle-events.proto` (**102,577 B**, read) | Mercedes-Benz **already emits** the signal. It reached the open through a **smart-home** project, reverse-engineered |
| **An OEM device SDK** | `BydVehicleData.java`, present in ≥4 repos incl. [luizfasiqueira/byd-car-sdk](https://github.com/luizfasiqueira/byd-car-sdk) | BYD's Android automotive surface exposes a CPD field — and every open copy is **proprietary or unlicensed** (`§575`) |
| **A silicon vendor's demo** | `common/Demo_Classes/ChildPresenceDetection.py` (2,022 B, read) vendored into [Astinger8/capstone](https://github.com/Astinger8/capstone) and [kirtirajsinhparmar1/MMwave-Multi-Person-Tracking-with-Posture-Estimation-](https://github.com/kirtirajsinhparmar1/MMwave-Multi-Person-Tracking-with-Posture-Estimation-) | TI's own CPD demo class. **It carries no copyright header and both host repos carry no licence file** |

🔴🔴 **And the standard does not have it.** `org:COVESA ChildPresenceDetection` = **0 code hits**.
`org:eclipse-kuksa ChildPresenceDetection` = **0 code hits**.
`spec/Cabin/ChildPresenceDetection.vspec` on `COVESA/vehicle_signal_specification@master` = **404**, while
`spec/Cabin/Cabin.vspec` = **200, 5,989 B** (read; its only child-related entry is
`IsWindowChildLockEngaged`).

🥇🥇 **`§576`, the law: A VSS-SHAPED SIGNAL PATH IS NOT EVIDENCE THAT THE SIGNAL IS IN VSS.** The VŠB app
subscribes to `Vehicle.Cabin.ChildPresenceDetection.SystemStatus`, `…IsCPDSystemActive`,
`…NotificationTime`, `…DelayNotification`, `…IsDeveloperOptionActive` and `…UWBBreathing`. Every one of
those is in the `Vehicle.Cabin.*` namespace and **not one of them is upstream**. The path is
indistinguishable from a standard signal by inspection, which is exactly what makes it dangerous: an
integrator who greps the namespace concludes the interface is portable, and it is a private overlay.
🔧 **This is the licence law one layer up: read the SPEC, not the NAMESPACE — the same mistake as reading
the badge instead of the blob.** Commercially it is the plane's best news: **the overlay is six signals
long, and writing the upstream proposal is a two-week contribution, not a product.**

### `§577` — CHANNEL CORRECTION: `search/*` IS ORG-BLIND, `repos/{owner}/{repo}` IS SCOPE-GATED

`gh api repos/COVESA/vehicle_signal_specification` returns **HTTP 403** — *"GitHub access to this
repository is not enabled for this session"* — while `gh api search/repositories -f q='repo:COVESA/…'`
returns the full row **including `default_branch`**, and `raw.githubusercontent.com` serves the bytes.
Fourteenth consecutive pass in which a `repos/...` sub-resource is refused outside `gmilano/*`.
🔧 **`education` debt 8 said "measure `default_branch` before the first byte". The repaired instruction is
`measure it FROM `search/repositories`, because the endpoint that exists to answer it is refused.`**
Measured on this plane: **3 of 24 rows are not `main`** — `Infineon/radar-bgt60`,
`Infineon/arduino-radar-bgt60` and `luizfasiqueira/byd-car-sdk` are **`master`**, plus `COVESA/vss-tools`.
🥇 **`P1090-9` ACCURATE.** Assuming `main` would have 404'd four rows and published them as empty.

### 🔴 Declared gaps, `G1090-*`

- **`G1090-1` — no primary source on this plane was reachable.** Eight hosts refused by this session's
  network policy, each a `403 connect_rejected` from the egress proxy: `cdn.euroncap.com`,
  `www.c-ncap.org.cn`, `www.latinncap.com`, `arxiv.org`, `image-ppubs.uspto.gov`, `www.govinfo.gov`,
  `www.congress.gov` and `eur-lex.europa.eu`. **Every regulatory fact in this pass is therefore SECONDARY
  and labelled.** Protocol text quoted below is **relayed through the search channel, not byte-read by
  me**, and is marked ⚠️ relayed. Per the proxy contract these denials were **not retried** and no other
  host was probed to see which would work.
- **`G1090-2` — `eur-lex.europa.eu` refused for the 36th consecutive time.** No AI Act, GSR II or UN
  regulation date enters this KB as primary law. **`P1090-10` ACCURATE on all three channels.**
- **`G1090-3` — Korea and Japan returned nothing on-function.** Searched: the regional leg plus the
  C-NCAP/GB leg. Neither surfaced a Korean (KNCAP) or Japanese CPD protocol. **Recorded as not
  established, not as absent.**
- **`G1090-4` — the TI CPD demo class is in the open only as unlicensed vendored copies.**
  `org:TexasInstruments radar` = **0 repositories**; `org:TexasInstruments ChildPresenceDetection` =
  **0 code**. The vendor reference implementation for the duty is **not on GitHub at all**. Its licence
  terms live on TI's own portal, which was not probed (see the proxy contract above), so the terms of the
  vendored copies are **unknown, not permissive**.

## 🔋 New on 2026-12-18 (**thirty-sixth pass**, pase 46 / `p1089`) — the **mandated REESS thermal-propagation** plane (UN R100 Rev.3 · UN GTR No. 20 · GB 38031-2025 · FMVSS 305a · AIS-156): **the first plane in this KB where the duty's NUMBER is in the code and the duty's NAME is nowhere in it.** The gate is not the party, the moment, the decoder, the class or the missing grant — **it is the FORM OF THE EVIDENCE, and it is different in every region for the same physical pack**

**The duty, stated once so every row below can be read against it.** UN R100 Rev.3 requires that an
internal short circuit causing a **single-cell thermal runaway** either expose occupants to no
hazard at all, **or** trigger an advance warning, after which **for 5 minutes** no fire, no
explosion and no smoke in the passenger compartment may occur. That five-minute window is the only
number on this plane that every jurisdiction argues about, and it is the number this pass went
looking for in source code.

### 🥇🥇🥇 `§222` — THE DUTY'S MAGNITUDE SURVIVES INTO CODE WHERE THE DUTY'S NAME DOES NOT

`crakashp2905-hub/battery-management-system-digital-twin` — **MIT, licence byte-read (1 071 B)**,
`git ls-remote` `rc=0` — ships `bms/prognostics.py` whose signature is, verbatim from
`raw.githubusercontent.com`:

```python
def thermal_runaway_probability(temperature_C: float, dT_dt_C_per_s: float, *,
                                onset_C: float = 70.0, onset_sigma_C: float = 8.0,
                                ...
                                horizons_s: tuple = (30.0, 300.0, 1800.0)
                                ) -> RunawayForecast:
```

📌 **`300.0` seconds is UN R100 Rev.3's five-minute window, encoded as a default argument.** The
same repository's `bms/propagation.py` exposes `propagation_arrested_below()`, documented in-file as
deciding whether *"a single-cell runaway does **not** cascade"* — **which is the pass criterion of
GB 38031-2025 and of GTR 20 Phase 2, written as a function.**

🔴 **And the name is absent.** A grep over the repository's **28 759 B** README for
`r100|reess|gtr|unece|38031|fmvss` returns **0**. ⚠️ **Scope declared:** that is a README-level
measurement, not a repository-level one, because this repository **cannot be enumerated by
`search/code` at all** (`§223`), so no claim is made about its other files.

🥇 **`N405` — the channel law gains a FOURTH axis: MAGNITUDE.** `pase 43` ruled *search the
instrument, not the function*. `pase 44` ruled *`search/code` is popularity-gated, so pair every
query with WebSearch*. `pase 45` ruled *AND-of-words, never a phrase.* **This pass adds: where the
regulator fixes a NUMBER, search for the NUMBER.** A regulator writes prose, a programmer writes
symbols — and when the programmer has no reason to write the regulator's word, the one thing both
must agree on is the **quantity**.

### The rows — nine on-plane artefacts, every URL probed live, every licence byte-read

`chemistries_covered` is published as a **count, not a boolean**, discharging `education` `p1086`'s
first debt — and the honest value for six of nine rows is **`undeclared`**, not a number (`§225`).

| Repo | Licence (byte-read, bytes) | ★ / size / pushed / default branch | `chemistries_covered` | Distance to the duty |
|---|---|---|---|---|
| [crakashp2905-hub/battery-management-system-digital-twin](https://github.com/crakashp2905-hub/battery-management-system-digital-twin) | 🥇 **MIT** (1 071 B) | ⚠️ **stars/size/push UNMEASURABLE — `422` (`§223`)**; branch `main` confirmed by a `200` on `README.md` | **7, DECLARED** (NMC, LFP, LMFP, LTO, NCA, LMO, SSB, each with a runaway-onset °C) | 🥇🥇 **Closest. Encodes the 300 s horizon and the arrest criterion** |
| [Not-Shubham09/Thermion](https://github.com/Not-Shubham09/Thermion) | **MIT** (1 078 B) | 0★ / 45 492 KB / 2026-08-08 / `main` | `undeclared` | 🥇 Second artefact defining `thermal_runaway_probability`, in TypeScript telemetry |
| [foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2) | 🔴 GitHub says **"Other" / NOASSERTION**; byte-read says **BSD-3-Clause** (1 626 B) **+ CC-BY-4.0** (18 681 B) | **531★** / 22 874 KB / 2026-10-08 / **`master`** | `undeclared` (and the token channel's "8" is **refuted by inspection** — `§225`) | 🥇 The production BMS platform; Fraunhofer IISB, OSHWA UID DE000128 |
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | **BSD-3-Clause** (`LICENSE.txt`, 1 494 B) | **1 764★** / 228 740 KB / 2026-12-17 / `main` | `undeclared`; **NCA parameter set inspected and real** (`NCA_Kim2011.py`) | 🔵 Farthest. Physics, not duty |
| [pybamm-team/liionpack](https://github.com/pybamm-team/liionpack) | **MIT** (1 068 B) | 121★ / 39 604 KB / 2026-12-14 / **`develop`** | `undeclared` | 🔵 Pack-level, which is the regulated unit — but no thermal criterion |
| [jepegit/cellpy](https://github.com/jepegit/cellpy) | **MIT** (`LICENSE.md`, 1 078 B) | 113★ / 488 507 KB / **2026-12-18 (today)** / **`master`** | `undeclared` (token channel refuted by inspection) | 🔵 Cell-test data extraction — the evidence pipeline, not the criterion |
| [TRI-AMDD/beep](https://github.com/TRI-AMDD/beep) | **Apache-2.0** (10 777 B) | 164★ / 450 418 KB / 2026-02-09 / `main` | `undeclared` | 🔵 Cycling-data platform from Toyota Research Institute |
| [microsoft/BatteryML](https://github.com/microsoft/BatteryML) | **MIT** (1 141 B) | **790★** / 1 976 KB / **2024-12-18** / `main` | **0** — no chemistry token resolves | ⛔ **ARCHIVED.** Last push is **two years ago to the day** |
| [BatterySafety/BatterySafety](https://github.com/BatterySafety/BatterySafety) | ⛔ **NONE-OF-6** | 5★ / 1 078 KB / 2021-10-27 / **`master`** | `undeclared` | 🥇 **Modelica models for thermal runaway AND TR propagation — the closest physics to the duty, and ungranted** |

📌 **Nine rows, nine live URLs, nine licences decided by reading bytes rather than a badge. No row
is a header, a placeholder or an example.** Four of the nine default to **`master`** or
**`develop`**, not `main` — assuming `main` would have produced four 404s and published four
artefacts as empty (`education` `p1086` debt 8, paid again with cases).

🔴🔴 **`§221` — THE EIGHTEENTH GATE TYPE, AND IT REFUTES WHAT I SEALED.** I sealed `P1089-1`:
the gate is **DESTRUCTIVE TEST**, because conformity means burning the article and no quantity of
open source can produce a burned vehicle. **Refuted, and the refutation is worth more than the
prediction.** Measured this pass:

| Jurisdiction | Instrument | What the evidence IS | Open source can produce it? |
|---|---|---|---|
| 🇨🇳 China | **GB 38031-2025**, new type approvals from **2026-07-01**, existing from **2027-07-01** | **No fire, no explosion for 2 hours** after a triggered single-cell runaway; SOC ≥ 95 %; ≤ 60 °C at monitoring points | ⛔ **No.** The article is destroyed |
| 🌍 UN / 🇪🇺 EU | **UN R100 Rev.3**; **GTR 20 Phase 2 Amd. 1 (GRSP/2026/3)** | **Either** a physical test with five initiation options **or a RISK-MANAGEMENT APPROACH** | 🥇 **Partly — the risk-management path is a document and a model** |
| 🇺🇸 US | **FMVSS No. 305a**, 89 FR 104318, effective **2025-02-18**, GTR 20 incorporated by reference | **Documentation made available to NHTSA on request**, covering external charging, active driving and parking | 🥇🥇 **Yes. The regulated artefact IS a document** |
| 🇮🇳 India | **AIS-156** Amd. 3 / Amd. 4 (12/2023), CMVR type approval via ARAI / ICAT | Physical propagation test **plus an audio-visual warning to occupants**, cell-to-cell spacing, µP BMS with data logging | ⛔ Test ⛔ / 🥇 the warning and the log are software |

🥇🥇 **The gate is therefore the FORM OF THE EVIDENCE, and it is a property of the JURISDICTION, not
of the duty, the artefact, the party or the supply. One physical pack, four incompatible proofs.**
📌 **The commercial consequence is the sharpest this KB has recorded: the only path open source can
occupy is the one the largest regulatory market chose, and it is a DOCUMENT.** A studio cannot sell
a Chinese burn test. It can absolutely sell the FMVSS 305a evidence file and the GTR 20
risk-management dossier — and `bms/propagation.py` above is a defensible model to put in it.

🔵 **`§227` — THE BRIEF'S LICENCE FAMILIES WIN THIS PLANE, AFTER LOSING THE LAST TWO.** `pase 44`
found the substrate mis-partied; `pase 45` found it MPL-2.0 with the regulator's own code granting
nothing. Here **five of five** leading substrate repositories are MIT / Apache-2.0 / BSD
(`P1089-2` **confirmed 5/5**) — and the single most useful one hides its grant behind GitHub's
**"Other"** label. 📌 **Read the file; the badge is not the grant.**

## 🛣️ New on 2026-12-17 (**thirty-fifth pass**, pase 45 / `p1088`) — the **mandated automated lane keeping (UN R157 ALKS)** plane: **the first plane in this KB where the duty's reference implementation is THE REGULATOR'S OWN CODE AND IT CARRIES NO LICENCE AT ALL.** The gate is not the party, the moment, the decoder or the class — **it is the GRANT THAT WAS NEVER MADE**, and the artefact that reuses that code ships it onward under MPL-2.0 to 958 stars

**Plane:** UN R157 (Automated Lane Keeping Systems), Category M1, plus DSSAD, transition demand and
the minimum risk manoeuvre. **Chosen on measured grounds** — `R157` had **0** occurrences in this
file, in `repos/foundations.md` and in `intel/trends.md` before today. All clause detail is
**SECONDARY** (`G1088-1`): `unece.org` and `eur-lex.europa.eu` are both refused by this session's
network policy, **36th consecutive pass**.

### 🥇🥇🥇 The headline, and it is a supply-chain licence defect on the most duty-aware artefact of the plane

`esmini/esmini` ships **`ControllerALKS_R157SM.cpp`** (52,604 B, byte-read today,
`sha256 eadfe338b43f`) — an implementation of **four benchmark human-driver safety models for ALKS
evaluation**, with the regulation's own numbers present as named constants (`br_min_(4.0)`,
`br_max_(6.0)`). Its header says, verbatim and including the original typo:

> *"The implementaiton is higly inspired by the open source project:
> https://github.com/ec-jrc/JRC-FSM — Some code has been reused with attempt to generalize wrt
> number of vehicles, lane widths and driving direction."*

🔴🔴 **`ec-jrc/JRC-FSM` — the European Commission Joint Research Centre's own "Regulation 157 Safety
Models" — HAS NO LICENCE.** Eight paths probed on its default branch (`LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `COPYING`, `COPYING.txt`, `LICENCE`, `licence.txt`, `NOTICE`): **all HTTP 404**, only
`README.md` returns 200. ⇒ **No grant of any kind.** A studio cannot build on it, and the 958★
artefact that reused it redistributes under **MPL-2.0**. 📌 **This is a named legal-review item, not
a caution: esmini's own file says code was reused, and the source granted nothing.** It is not an
allegation of infringement — it is the fact pattern, and it needs counsel before any client work.

### The agent / artefact tier on this plane, measured today

**Licence column states HOW it was established.** `git ls-remote` probed every URL (**15/15 live,
1/1 invented control dead** — `curl -sI` does not discriminate through this proxy). Stars, branch
and `pushed_at` from `gh api -X GET search/repositories`.

| Artefact | Repo | Licence (how established) | ★ | Pushed | What it is on this plane |
|---|---|---|---|---|---|
| 🆕 🥇 esmini ALKS R157 controller | [esmini/esmini](https://github.com/esmini/esmini) | **MPL-2.0** — byte-read `LICENSE` 16,726 B + in-file header | 958 | 2026-12-15 | The only executable implementation of the ALKS benchmark driver models. `br_min_ 4.0` / `br_max_ 6.0` m/s² as constants |
| 🆕 🔴 EC JRC R157 safety models | [ec-jrc/JRC-FSM](https://github.com/ec-jrc/JRC-FSM) | **NONE** — 8 licence paths probed, all HTTP 404 | 14 | 2021-10-14 | *"Regulation 157 Safety Models"*: the regulator's own four models + `cut_in`, `cut_out`, `car_following`. **Unusable as supply** |
| 🆕 BMW ALKS scenario set | [openMSL/sl-3-1-osc-alks-scenarios](https://github.com/openMSL/sl-3-1-osc-alks-scenarios) | **MPL-2.0** — byte-read; API says `NOASSERTION` (cause #10) | 127 | 2025-02-11 | R157 Annex 3 scenarios in OpenSCENARIO. Copyright **BMW AG 2020-2024** |
| 🆕 RWTH Aachen ALKS scenarios | [ika-rwth-aachen/alks-scenarios](https://github.com/ika-rwth-aachen/alks-scenarios) | **MIT** — byte-read 1,115 B, RWTH Aachen 2025 | 11 | 2026-10-27 | Regenerates Annex 3 pp. 45-56 cut-in / cut-out / deceleration cases. **The only MIT artefact naming the clause range** |
| 🆕 ALKS scenario sampler | [leanderpeter/alks-scenario-sampler](https://github.com/leanderpeter/alks-scenario-sampler) | **NONE** — API `license: null` | 7 | 2021-06-14 | Samples the Annex 3 parameter space. Abandoned, and ungranted |
| 🆕 Credible ALKS architecture | [virtual-vehicle/Credible-Simulation](https://github.com/virtual-vehicle/Credible-Simulation) | **NONE** — API `license: null` | 6 | 2023-11-10 | SysML description of the R157 ALKS architecture, mapping tests to HIL/MIL/SIL |
| 🆕 Automotive engineering skills | [jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite) | **MIT** — byte-read 1,071 B | 2,877 | 2026-10-16 | 152 installable skills for ISO 26262 / 21434 / 21448 / ASPICE / AUTOSAR. 🔴 **Nothing on R157 or type approval** — the richest agent artefact on the shelf is silent on the duty |
| ⏸ Aftermarket L2 stack | [commaai/openpilot](https://github.com/commaai/openpilot) | **MIT** — carried from `pase 44`, URL re-probed today | 65,167 | (pase 44) | Outside the instrument entirely: R157 binds the manufacturer at type approval |

### 🔴 What the ranking says, sixth consecutive plane

**2,877★ (standards skills, silent on the duty) → 958★ (implements the models, MPL-2.0) → 127★
(scenarios, BMW) → 14★ (the regulator's own code, no licence) → 7★ and 6★ (abandoned).**
`P1088-3` **confirmed**: stars run inversely to proximity to the duty, and the bottom of the ranking
is now occupied by **the regulator itself**.

## 🛞 New on 2026-12-17 (**thirty-fourth pass**, pase 44 / `p1087`) — the **mandated driver control assistance (UN R171 DCAS)** plane: **the first plane in this KB where the duty's only real implementation is INVISIBLE TO THE SEARCH CHANNEL THIS KB COMMITTED LAST PASS.** The gate is neither code, data, class nor decoder — **it is the PARTY and the MOMENT**: R171 binds the vehicle manufacturer, at type approval, and open source is never that party

**The duty.** **UN R171** governs type approval of **Category M and N** vehicles with regard to
**Driver Control Assistance Systems** — the instrument behind what the market sells as "Level 2".
The driver drives throughout; the system assists. Entered into force **2024-09-22**; the **01 series**
consolidated text is **OJ L 2025/1899**, in force **2025-09-26**; WP.29 adopted an **02 series** in
**June 2026**. **(EU) 2019/2144 Annex II** carries UN R171 at item **E10**, binding it to M/N
vehicles *so equipped*. ⚠️ **ALL clause detail below is SECONDARY** — `unece.org` and
`eur-lex.europa.eu` are both refused by this session's network policy (`G1087-1`), **the
thirty-fifth consecutive pass without a primary read.**

### 🥇🥇🥇 The headline: the one artefact that implements the duty returns ZERO on the channel this KB committed to last pass

`pase 43` committed a law and an instrument: *on a mandated plane, search the INSTRUMENT
designation with `search/code`, not the FUNCTION name with `search/repositories`.* This pass ran
it. `search/code "UN R171"` returned **238** hits. Read one by one, the head of that result is
**prose** — a Korean wiki page, news digests, personal research logs, and a class this KB has not
recorded before: **LLM-generated compliance artefacts** (`CLAUDE.md`, `artifacts/01_legal_brief.md`,
`assurance/08-analyses/fmea/item-definition.md`).

🔴🔴 **And the one repository on earth that actually tests a DCAS against R171 clause by clause is
NOT IN THOSE 238.** `github.com/LUOaini1213/r171-dcas-highway-assist` — **MIT**, 2.06 MB, 55
clause-level requirements, 775 OpenSCENARIO cases — returns **`0`** for `repo:… R171`, **`0`** for
`DCAS`, and **`0`** even for `esmini`, a word that is unavoidable in its own build. **GitHub has
not indexed its code at all.** It has **0 stars** and was created **2026-10-28**.

📌 **`search/code` is POPULARITY-GATED (`N395`).** On a *new* instrument the only duty-aware code is
**young and unstarred** — exactly the code the index omits. **`pase 43`'s law got the TOKEN right
and the CHANNEL right only because R160 is old enough to be indexed.** The artefact above was found
by **WebSearch**, a channel `p1086`'s gate does not model at all. ⇒ The repaired instrument
(`compose/code/p1087-channel-gate`) now emits a WebSearch query **beside every** `search/code` query,
and that is not an optimisation — without it this plane reads as empty.

### 🥇🥇 The gate: PARTY and MOMENT, and it is new to this register

Fifteen gate types stand in this KB — price, publication, definition, unit, accreditation, identity,
stratification, ego vehicle class, data licence, decoder. This plane adds a sixteenth, and it is not
a property of any artefact. **R171 binds *the vehicle manufacturer*, *at type approval*.** The best
open artefact on the plane is **`commaai/openpilot` — 65,167★, MIT, pushed today** — and it is an
**aftermarket retrofit**. It is not the manufacturer and it is not present at the moment of
approval, so the instrument does not reach it. 🔴 **Nothing about the licence, the code quality or
the star count can change that**, which is why this gate is worth naming separately: every other
gate in this KB could in principle be bought, negotiated or coded around. This one cannot.

🥇 **`openpilot` does not name the instrument, and the one time it appears to, it is an accident.**
`repo:commaai/openpilot "R171"` → **0**. `"type approval"` → **0**. `"R79"` → **0**. `"DCAS"` → **6**
— and all six are false. Read in bytes, `tools/scripts/car/clear_dtc.py`
(**1,586 B**, `sha256 7236387c358c…`) matches at **byte offset 473**, inside
`broa`**`dcas`**`t`. **The acronym of the regulation is a substring of the most ordinary word in
bus code.**

### The agent / artefact tier on this plane — eleven rows, every URL `ls-remote`-verified

🔴 **These are REAL rows. `21/21` URLs resolved live under `git ls-remote`; `1/1` invented control
(`gmilano/this-repo-does-not-exist-control-p1087`) resolved DEAD.** Licences are
`license.spdx_id` from `search/repositories`; `branch` is `default_branch`, **asked before any byte
read** — and it earned its keep twice over (see the ⚠️ below the table).

| Artefact | ★ | Licence | Branch | Pushed | What it is, and where it sits against the duty |
|---|---|---|---|---|---|
| `github.com/commaai/openpilot` | 65,167 | **MIT** | `master` | 2026-12-17 | The function itself, on 300+ car models. 🔴 **Aftermarket ⇒ outside R171 entirely.** Names `DCAS` only inside `broadcast` |
| `github.com/carla-simulator/carla` | 14,846 | **MIT** | `ue58-dev` | 2026-12-17 | The simulator most R171 scenario work runs in. ⚠️ **default branch is `ue58-dev`, not `main`** |
| `github.com/autowarefoundation/autoware` | 12,324 | **Apache-2.0** | `main` | 2026-12-17 | Full AD stack. Aimed a level *above* DCAS — assists nothing, drives |
| `github.com/commaai/opendbc` | 3,672 | **MIT** | `master` | 2026-12-17 | The bus dictionary. The substrate every DCAS retrofit stands on |
| `github.com/commaai/panda` | 1,719 | **MIT** | `master` | 2026-12-02 | The CAN interface hardware/firmware under `openpilot` |
| `github.com/fzi-forschungszentrum-informatik/Lanelet2` | 986 | **BSD-3-Clause** | `master` | 2026-10-10 | Map framework for automated driving — the ODD substrate R171 needs |
| `github.com/esmini/esmini` | 958 | **MPL-2.0** | `master` | 2026-12-15 | OpenSCENARIO player. 🟢 **The harness below runs in it.** Weak copyleft, not permissive |
| `github.com/tier4/scenario_simulator_v2` | 158 | **Apache-2.0** | `master` | 2026-12-17 | Scenario runner for Autoware — the platform-tier test executor |
| `github.com/eclipse-score/score` | 117 | **Apache-2.0** | `main` | 2026-12-17 | Eclipse S-CORE safety platform. 🟢 **A consortium, not a hobbyist — 117★ badly understates it** |
| `github.com/jherrodthomas/LionDriver` | 98 | **MIT** | `liondriver-dev` | 2026-12-16 | 🔴 **Names `UN R79, UN R171 (non-US markets)` in an FMEA item definition** (25,281 B, line 185). ⚠️ **default branch is `liondriver-dev`; the same path on `main` returns `404` — verified both ways** |
| 🥇 `github.com/LUOaini1213/r171-dcas-highway-assist` | **0** | **MIT** | `main` | 2026-11-08 | **The only artefact that tests a DCAS against R171 clause by clause.** 55 requirements, 775 cases. **Invisible to `search/code`** |

⚠️ **Two of eleven rows have a default branch that is neither `main` nor `master`.** `pase 43`'s
debt 7 — *ask `default_branch` before reading bytes* — is the only reason the `LionDriver` clause
was read instead of published as unreachable. **The `404` on `main` was executed as a control, not
assumed.**

### 🔴 What this tier is NOT, said plainly

The rows above are **capability**, not **conformance**. `openpilot` performs the function superbly
and cannot be type-approved. The harness that *does* speak R171's language is **one person's
AI-assisted personal project with zero stars**, whose author writes, in his own README:
**「不声称任何功能符合 UN R171」** — *does not claim any function conforms to UN R171* — and labels
every result **model-only**. 📌 **This KB repeats that disclaimer rather than laundering it: the
plane has no conformance artefact, it has one honest rehearsal of what a conformance artefact would
have to argue.**

## 📼 New on 2026-12-15 (**thirty-third pass**, pase 43 / `p1086`) — the **mandated crash-event recording** plane (UN R160 · UN R169 · 49 CFR Part 563): **the first plane in this KB where the regulated artefact is COMPELLED TO EXIST BY LAW AND IS UNREADABLE BY LICENCE.** The gate is neither the code, nor the data, nor the ego class — **it is the DECODER**

**The duty.** **UN R160** mandates an Event Data Recorder on **M1/N1** (cars and vans); **UN R169**
extends it to **M2/M3/N2/N3** (buses and heavy trucks), with a **January 2026** new-type milestone;
both sit under **Reg. (EU) 2019/2144** (GSR2). The United States has had **49 CFR Part 563 /
FMVSS 563** for far longer. The regulated quantity is a **tamper-evident pre/post-crash freeze
frame** — a fixed list of data elements sampled across a window around the trigger.
⚠️ **Secondary-sourced throughout (`G1086-1`): `eur-lex.europa.eu` and `unece.org` both remain
unreachable from this session — NINETEENTH consecutive pass.**

🔴 **A CORRECTION TO THIS PASS'S OWN OPENING PREMISE, MADE BEFORE ANY ROW WAS WRITTEN.** The pass
began looking for a *UN R160* 2026 milestone. There isn't one: **the January 2026 date belongs to
UN R169, the heavy-vehicle instrument.** R160 is M1/N1, R169 is M2/M3/N2/N3. 📌 **`pase 42` taught
that a plane can be gated by the ego vehicle class; this pass found the ego class hiding in the
REGULATION NUMBER itself. Two adjacent instrument numbers, two different vehicle populations, one
easily-swapped digit.**

### 🥇🥇🥇 THE FINDING: THE RECORD IS COMPULSORY AND THE KEY TO IT IS A TRADE SECRET

Every prior gate in this KB withheld something that could in principle be asked for. This one
withholds the **meaning of a mandated byte**. The record must exist; the **per-OEM translation
table that turns it into engineering units is asserted as proprietary**. Bosch stated it in a 2021
American Arbitration Association filing — *"the Bosch CDR Software embodies Bosch's trade secrets,
proprietary technology and processes"* — and Bosch's own material describes working **directly with
the various automotive OEMs to obtain proprietary data translations**. A 2026 peer-reviewed study
of digital vehicle forensics describes such tools as having **internal decoding logic that is opaque
and complex to validate independently**. ⚠️ **Vendor-aligned and academic secondary sources; no
primary register was reachable (`G1086-1`).**

⇒ 📌 **`P1086-3` SEALED AND CONFIRMED: there is NO open-source implementation of an OEM EDR decode
translation table — not permissive, not copyleft, not unlicensed.** Open supply stops at the
**transport layer** (CAN · OBD-II · DoIP · J1939) and at **crash physics**, and does not cross into
**vendor record interpretation.**

### 🥇🥇 AND THE SECOND HALF OF THE GATE, WHICH IS A DIRECTION

**Open supply on this plane WRITES. The duty needs something that READS.** Every automotive artefact
found below implements *its own* recorder with *its own* format — `/var/edr/event-NNN.edr`,
an SD card, an ESP32 ring buffer. **Not one reads a factory module's record.** 📌 **A new gate type
for the fleet: THE DIRECTION GATE. Supply and duty can occupy the same function, the same licence
and the same week, and still not meet, because one writes and the other must read.**

### What actually occupies the tier — verified 2026-12-15, **every URL probed live with `git ls-remote`**, every MIT licence **byte-read** and run through `p1077`'s own normaliser

| agent / artefact | repo | ★ | licence | what it does | direction |
|---|---|---|---|---|---|
| **BrakeBox** 🆕 | `github.com/himanshu748/brakebox-qnx` | 0 | **MIT** (byte-read; `anchored_ws` **1,032 B / `7c9b48b52dec`**) | QNX OS 8.0 `/dev/edr` resource manager: `SCHED_FIFO` prio-60 100 Hz ring, 500-sample pre-event (`-5.0 s`) + 50-sample tail (`+0.5 s`), CRC32 + SHA-256 **hash-chained** freeze frames to `0444` files, refuses tamper `devctl()` with `EROFS`; on-device Welford cruise-envelope scorer + AEB near-miss detection | 🔴 **WRITER** |
| **Ambre** 🆕 | `github.com/Tradoooo/ambre` | 0 | **Apache-2.0** (field) | QNX 8.0 EDR that **exhaustively explores every power-cut state** rather than sampling lucky reboots; ships a WASM emulator so a visitor cuts power in their own browser | 🔴 **WRITER** |
| **nearfield360** 🆕 | `github.com/Mohamed-ahmed-shokry/nearfield360` | 0 | **Apache-2.0** (field) | **DSSAD** recorder (`src/nearfield360/dssad/recorder.py`, `dssad/models.py`, `cli/dssad.py`) — the *automated-driving* sibling duty, not EDR | 🟡 WRITER, **adjacent instrument** |
| **Forensic Hawkeye** 🆕 | `github.com/Gautam-R-Patil/Hawkeye` | 1 | 🔴 **none** | **OpenEnv-compatible RL environment in which AI agents audit vehicle-crash evidence** — the only agent-shaped artefact on the plane | 🟢 **READER** (of synthetic evidence) |
| **CrashScope-AI** 🆕 | `github.com/MiChaelinzo/CrashScope-AI` | 3 | **CC0-1.0** | AI analysis of traffic incidents for rapid accident reconstruction | 🟢 reader (of narrative/CV input) |
| **manzar-ai** 🆕 | `github.com/syedmuhammadalimahdi12/manzar-ai` | 3 | 🔴 **none** | AI traffic-accident reconstruction and digital-forensics platform using computer vision | 🟢 reader (of imagery) |
| **AutoForensic_Ai** 🆕 | `github.com/MANGESHcodecode/AutoForensic_Ai` | 1 | 🔴 **none** | InsurTech pipeline: automated vehicle-damage inspection and claim assessment | 🟢 reader (of imagery) |
| **aegis-fleet** 🆕 | `github.com/AAH20/aegis-fleet` | 2 | **Apache-2.0** | Autonomous-fleet black box + GRC assurance spine + mission-forensics plane (**PX4 drones**, not road vehicles) | 🟡 both, **wrong vehicle** |
| **pycrash** 🆕 | `github.com/joe-cormier/pycrash` | **19** | **GPL-3.0** | Vehicle motion and impact simulation from fundamental physics — **the genuine star ceiling of this plane** | 🟢 reader (of reconstructed inputs) |

**Nine rows. All nine resolved live on 2026-12-15. No row is a placeholder, and the table is nine
rows long because nine artefacts were verified — not because a minimum was met.** 🔴 **Four of the
nine carry NO licence at all, which is this plane's defining commercial fact and is measured, not
impressionistic — see `N377` for the population rate.**

## 🚛 New on 2026-12-13 (**thirty-second pass**, pase 42) — the **mandated heavy-vehicle vulnerable-road-user detection** plane (UN R159 MOIS · UN R158 reversing · UN R151 BSIS): **the first plane in this KB where the gate is the EGO VEHICLE CLASS.** Open supply is abundant and mounted on the wrong vehicle — and the most-starred artefact that drives a truck drives it inside **a video game**

**The duty.** Reg. (EU) 2019/2144 (GSR2) obliges, for **N2/N3 trucks and M2/M3 buses**, systems
that detect pedestrians and cyclists in the vehicle's near field: **UN R159** for the *moving-off
information system* (MOIS — detection directly ahead at start-off or slow straight travel),
**UN R158** for *reversing detection*, **UN R151** for *blind-spot information* (BSIS). The
type-approval detail sits in the **2021/535** family; UN R159 itself entered the UN system as
**E/ECE/TRANS/505/Rev.3/Add.158** (6 July 2021). A UNECE working-group proposal (`GRSG-132-21`,
Sept 2026) would add three approval routes — vehicle with integrated MOIS (Part I), vehicle with
an approved component fitted (Part II), and the component or separate technical unit itself
(Part III). ⚠️ **It is a PROPOSAL; this pass could not confirm adoption (`G1085-1`).**
⚠️ **All clause detail is secondary-sourced — `eur-lex.europa.eu` and `unece.org` both return
`connect_rejected, HTTP 403` from this session, EIGHTEENTH consecutive pass (`N365`, `G1085-2`).**

🥇🥇🥇 **THE GATE, AND IT IS A NEW ONE: THE EGO VEHICLE CLASS.** Every prior gate in this KB
withheld a thing — a price (`pase 36`), an accreditation (`37`), a definition (`38`), a unit
(`40`) — or scattered the parts across layers (`41`). **This one withholds nothing and scatters
nothing. The supply is abundant, permissive, active, and bolted to a passenger car.**

| tier | query | repos | ★ ceiling | what the ceiling actually is |
|---|---|---|---|---|
| car-ego pedestrian detection | `pedestrian detection` | **3,483** | **1,322** | `YonghaoHe/LFFD…`, MIT — a *face* detector that also does pedestrians |
| VRU by the regulator's own words | `vulnerable road user detection` | 16 | 37 | a 2014 video-surveillance repo, **no licence** |
| **real-truck near field** | `truck blind spot` | **16** | **2** | alert-system sketches; one is a `PITCH-A-THON` entry |
| heavy-vehicle perception | `heavy vehicle perception` | **1** | **0** | `Apurva-0210/Autera` (India, HCV ADAS) |
| truck near-field obstacle | `near field obstacle detection truck` | **0** | — | — |
| bus BEV perception | `bus BEV perception` | **0** | — | — |
| cab-over ADAS | `cabover adas` | **0** | — | — |
| MOIS **as a function** | `MOIS moving off information` | **0** | — | — |
| truck ADAS, any | `truck adas` | 20 | **184** | 🥇 **`Lyric0620/ETSAuto` — ADAS for *Euro Truck Simulator 2*, A VIDEO GAME** |

⇒ **`3,483` repos and `1,322★` on the vehicle the duty does not bind; `16` repos and `2★` on the
vehicle it does.** Applying `education` `p1083`'s exercise/product separation with the threshold
**DECLARED** (usable permissive licence **AND** `> 2★`, where `2★` is the *measured* ceiling of
the real-truck tier, not a constant of nature): **PRODUCT-TRUCK count = 0.** The engine therefore
reports **`3,483:0`** and refuses to divide — *"ABSENCE, not a ratio; do not order against it"*.

🥇🥇🥇 **AND THE THIRD CLASS, WHICH THE FLEET HAS NOT NEEDED BEFORE: THE SIMULATED EGO.**
`education` nominated the automotive exercise-class by name ("the final-year CAN-bus simulator or
toy ADAS project") and **it reproduced exactly** — but this plane forced a class beyond it. The
heavy-vehicle corpus is not mainly students; **it is mainly a GAME-MOD corpus**:
`truck adas` tops out at **ETSAuto, 184★, MIT, for Euro Truck Simulator 2**, and
`euro truck simulator autopilot` returns **19 repos, ceiling 92★** (`BrunoTh/ETS2Autopilot`, MIT,
self-labelled **OBSOLETE**). 📌 **A census of heavy-vehicle autonomy that does not separate the
SIMULATED ego from the REAL one measures a Steam catalogue.**

### The duty's name — 55 code hits, and not one of them is perception

`"moving off information system"` returns **55** hits / **30 distinct repos** in the first 40.
They are **legal-text corpora**: `lexifina/european-union-law`, `lexifina/malaysia-law`,
`lexifina/bahrain-law`, `droid-f/fedlex` (Swiss), `legalize-dev/legalize-eu`,
`ParthKalkar/regulatory-reference-resolver`, `chichiwang523/regulation_Assitant`,
`AutoZYX-Labs/ad-standards-tracker` — and **`genify/vw-abbreviation`, a carmaker's abbreviation
dictionary**. 🔴 **Zero perception repositories.** ⇒ **The duty's name is held by the people who
scrape law, and the function is held by the people who drive cars. `pase 41` found the ELKS duty
surviving as a comment on a dashboard icon; here it survives as a DICTIONARY ENTRY.**

### 🚛 Tabled this pass — every URL probed live with `git ls-remote` 2026-12-13, every licence byte-read from `raw.githubusercontent.com`

| agent / model | repo | ★ | licence (bytes) | layer | ego class | pushed |
|---|---|---|---|---|---|---|
| 🆕 **truckscenes-devkit** | `github.com/TUMFTM/truckscenes-devkit` | 75 | **Apache-2.0** (559 B short notice; field says `NOASSERTION`) | DATA TOOL | **TRUCK** | 2026-07-23 |
| 🆕 **MultiModal-TruckGuard** | `github.com/Yue506/MultiModal-TruckGuard` | 1 | **MIT** (1,060 B, grant `7c9b48b52dec`) | FUNCTION | **TRUCK** | 2026-03-13 |
| 🆕 **Autera** | `github.com/Apurva-0210/Autera` | 0 | **MIT** (1,133 B) — 🔴 **byte-identical to CARLA's, CVC Barcelona's copyright intact** | FUNCTION | **TRUCK** (HCV, India) | 2026-10-19 |
| 🆕 **ADAS-Thermal …VRU-Segmentation** | `github.com/mnkyalo/ADAS-Thermal-Nighttime-Perception-VRU-Segmentation` | 1 | **MIT** (1,071 B, grant `7c9b48b52dec`) | FUNCTION (thermal/night) | car | 2026-07-24 |
| 🆕 **Pedestron** | `github.com/hasanirtiza/Pedestron` | 702 | **Apache-2.0** (11,400 B, Open-MMLab header) | FUNCTION | car | 2024-12-04 |
| 🆕 **LFFD** | `github.com/YonghaoHe/LFFD-A-Light-and-Fast-Face-Detector-for-Edge-Devices` | 1,322 | **MIT** (1,068 B, grant `7c9b48b52dec`) | FUNCTION (edge) | car | 2021-03-08 |
| 🆕 **detection_method** | `github.com/necator9/detection_method` | 7 | **Apache-2.0** (11,357 B) | FUNCTION (low-power edge) | car | 2022-04-29 |
| 🆕 **kuaikai_perception** | `github.com/pixmoving-moveit/kuaikai_perception` | 6 | **BSD-3-Clause** (1,516 B) | FUNCTION | car (China) | 2018-06-16 |
| 🆕 **ETSAuto** | `github.com/Lyric0620/ETSAuto` | 184 | `MIT` **by field; 7 filenames × 3 branches found NO file ⇒ UNVERIFIED, not "unlicensed"** | FUNCTION | 🎮 **SIMULATED** | 2024-03-12 |
| 🆕 **ETS2Autopilot** | `github.com/BrunoTh/ETS2Autopilot` | 92 | **MIT** | FUNCTION | 🎮 **SIMULATED** (self-labelled OBSOLETE) | 2020-11-06 |
| 🆕 **ad-standards-tracker** | `github.com/AutoZYX-Labs/ad-standards-tracker` | 1 | **Apache-2.0** | **LAW** | n/a | 2026-07-07 |
| 🔄 **legalize-eu** | `github.com/legalize-dev/legalize-eu` | 39 | **split by asset class** — software MIT (*in another repo*), content **CC BY 4.0**, metadata **CC0 1.0** (768 B, byte-read) | **LAW** | n/a | 2026-12-11 |
| ⏸ **openpilot** | `github.com/commaai/openpilot` | 64,390 | **MIT** | FUNCTION | car | 2026-12-12 |
| ⏸ **autoware_universe** | `github.com/autowarefoundation/autoware_universe` | 1,842 | **Apache-2.0** | FUNCTION + PLANNING | car | 2026-12-11 |
| ⏸ **apollo** | `github.com/ApolloAuto/apollo` | 26,945 | **Apache-2.0** | FUNCTION | car | 2026-12-11 |
| ⏸ **nuscenes-devkit** | `github.com/nutonomy/nuscenes-devkit` | 2,832 | **Apache-2.0** (549 B short notice; field `NOASSERTION`) | DATA TOOL | car | 2026-08-06 |

🔴 **Declared on this tier.** **No artefact was executed** (`G1085-3`) — text, licences, metadata
and byte-reads only. `XiaomiAutoL3/DriveZero` (155★, pushed 2026-10-26) is live and on-plane but
**no licence file was found on 7 names × 3 branches**, so it is recorded as **UNVERIFIED, not
unlicensed** — the limitation `education` `p1083` made explicit: *a raw fetch cannot prove an
absence.* `tudelft-iv/RTCnet` (75★, radar multi-class road-user detection, **GPL-3.0**, 35,149 B
byte-read) is **on-plane and not build-on for a permissive deliverable**, and is recorded for
completeness rather than tabled as a base.

🥇 **`G1084-5` CLOSED for `legalize-eu` by byte-read.** `pase 41` carried it as *field-read, not
byte-read*. The bytes resolve it, and the cause of `NOASSERTION` is **new**: the file is not a
licence at all but a **licensing STATEMENT covering two asset classes in two different
repositories** — MIT for a pipeline that lives elsewhere, CC BY 4.0 / CC0 1.0 for the legal text.
📌 **A repo can be permissive in its code and restricted in its payload, and one SPDX field
cannot say so.**

## 🛣️ New on 2026-12-12 (**thirty-first pass**, pase 41) — the **mandated emergency-lane-keeping (ELKS / LDWS + CDCF)** plane: **the first plane in this KB where open supply is ABUNDANT — 64,383★ under MIT — and the duty is still unmet, because supply is STRATIFIED into four populated layers that no artefact bridges.** And the plane's most prominent artefact names **one** body of law: the one with **no requirement for the function it performs**

**The duty.** Every new vehicle sold in the EU must carry an **emergency lane-keeping
system**: it must **warn** when the vehicle drifts over a lane marking and then **steer it
back**. Instruments: **Reg. (EU) 2019/2144** (GSR2) for the obligation, **Commission
Implementing Reg. (EU) 2021/646 of 19 April 2021** for the type-approval procedure, and
**UN R79** for the steering equipment and its *corrective steering function*. ELKS is
formally **LDWS + CDCF** (corrective directional control function). New M1/N1 **types**
needed it from **2022-07-06**; **all new vehicles since July 2024**.
⚠️ **Everything legal in this section is secondary-sourced: `eur-lex.europa.eu`,
`unece.org`, `static.nhtsa.gov` and `www.sac.gov.cn` all returned
`connect_rejected, HTTP 403` (`N364`, `G1084-1`) — seventeenth consecutive pass.**

🥇🥇🥇 **HEADLINE ONE — THE GATE IS STRATIFICATION, AND IT IS THE FIRST GATE MADE OF
ABUNDANCE.** Every plane from `pase 35` to `pase 39` measured open supply at or near
**zero**; `pase 40` found it **non-zero and mis-specified**. This plane is neither. Supply
here is **large, permissive, actively maintained — and layered**:

| layer | what it supplies | best open artefact measured | ★ | licence (bytes read) |
|---|---|---|---|---|
| **FUNCTION** | steers the car back into the lane | `commaai/openpilot` | 64,383 | MIT |
| **SIGNAL** | the OEM system's state on the bus | `commaai/opendbc` | 3,647 | MIT |
| **LAW** | who the duty binds, and from when | `ValentinStrach/eu-law-lean` | 17 | Apache-2.0 |
| **EVIDENCE** | a score from a test outcome | `Euro-NCAP/euroncap_rating_2026` | 6 | Apache-2.0 |

🔴 **All four layers are populated. Not one artefact spans two of them. And the thing a
type approval actually consumes — "this vehicle passed the 2021/646 test" — is produced by
none of them.** ⇒ **Open supply is not missing on this plane; it is DISCONNECTED.** Note
the star gradient: **64,383 → 3,647 → 17 → 6**. Stars track distance from the duty, and
they track it inversely. Recipes `P614`–`P619` are all bridges.

🥇🥇🥇 **HEADLINE TWO — THE 64,383★ ARTEFACT NAMES EXACTLY ONE BODY OF LAW, AND IT IS THE
ONE THAT DOES NOT REQUIRE WHAT THE ARTEFACT DOES.** Measured by repository-scoped search,
not inferred:

| query against `repo:commaai/openpilot` | hits |
|---|---|
| `FMVSS` (US federal motor vehicle safety standards) | **1** |
| `ELKS` | **0** |
| `"2021/646"` (the ELKS type-approval regulation) | **0** |
| `"R79"` (the UN steering regulation) | **0** |
| `"2019/2144"` (the GSR2 obligation) | **0** |

**`docs/SAFETY.md` (3,638 B, byte-read) says openpilot "is developed in good faith to be
compliant with FMVSS requirements".** There is **no US federal lane-keeping mandate** —
FMVSS does not require the function openpilot performs. **The single jurisdiction that
*does* mandate it is never named anywhere in the repository.** ⇒ **The artefact is
oriented toward the law of the market that does not ask for it, and is silent about the
law of the market that does.** For a studio this is the whole EMEA opportunity in one
sentence, and it is `P616`.

🥇🥇 **HEADLINE THREE — A NEW GATE WITHIN THE GATE: THE BINDING TERMS ARE NOT LICENCE
TERMS, AND NO LICENCE FILTER CAN SEE THEM.** `commaai/openpilot`'s `LICENSE` is **1,059 B
of bare MIT** — **zero** occurrences of `safety`, `road`, `certif` or `FMVSS`. The
conditions that actually bind a forking studio live in `docs/SAFETY.md` and are enforced
**by service-access revocation**, not by copyright:

- *"your fork cannot use the openpilot trademark"*
- *"your fork must preserve the full safety test suite and all tests must pass"*
- *"Failure to comply with these standards will get you and your users banned from
  comma.ai servers."*

⇒ **`spdx_id` = `MIT` is true and tells a studio nothing that matters.** The restriction is
real, enforced, and sits in a body of law (contract and trademark) that no SPDX field
models. 📌 **Sixth consecutive pass in which the licence field is the wrong instrument —
and the first in which the licence file is entirely CORRECT and still insufficient.** Gate
named: **the access-revocation gate**. ⚠️ **The KB's gate counter is itself inconsistent —
`pase 37` published "the sixteenth gate type", `pase 40` "the fourteenth". This pass
publishes NO ordinal (`G1084-8`); the taxonomy needs a census, not another increment.**

### The agent / artefact tier on this plane — **16 real rows**, every licence byte-read or field-read this pass, every URL resolved live

| artefact | repo | ★ | `spdx_id` | licence, bytes-read | layer | what it actually produces | pushed |
|---|---|---|---|---|---|---|---|
| openpilot | `github.com/commaai/openpilot` | 64,383 | `MIT` | MIT, 1,059 B / `716ce815a046` | FUNCTION | L2 lane centering + ACC on 300+ models; **binding terms outside the licence** | 2026-12-12 |
| Autoware | `github.com/autowarefoundation/autoware` | 12,310 | `Apache-2.0` | field-read | FUNCTION | ROS 2 autonomous-driving stack; lateral control among many | 2026-12-10 |
| opendbc | `github.com/commaai/opendbc` | 3,647 | `MIT` | field-read | SIGNAL | CAN databases; **holds the OEM ELKS signal** (see headline four) | 2026-12-12 |
| sunnypilot | `github.com/sunnypilot/sunnypilot` | 2,216 | `MIT` | MIT, 1,059 B / `716ce815a046` | FUNCTION | openpilot fork; **licence byte-identical to upstream, names only comma.ai** | 2026-12-12 |
| Ultra-Fast-Lane-Detection | `github.com/cfzd/Ultra-Fast-Lane-Detection` | 2,073 | `MIT` | MIT, 1,061 B / `66d13eaad717` | FUNCTION | row-anchor lane detector; the perception half of LDWS | 2022-12-14 |
| panda | `github.com/commaai/panda` | 1,715 | `MIT` | field-read | SIGNAL | CAN interface firmware + safety model enforcement | 2026-12-02 |
| LaneATT | `github.com/lucastabelini/LaneATT` | 700 | `MIT` | MIT, 1,071 B / `1ea79412da5c` | FUNCTION | attention-guided real-time lane detection (CVPR 2021); **LATAM-authored, read from the bytes** | 2022-10-09 |
| lanedet | `github.com/Turoad/lanedet` | 623 | `Apache-2.0` | Apache-2.0, grant 9,989 B / `b5f751827d25` | FUNCTION | lane-detection toolbox, several models | 2022-03-31 |
| CLRNet | `github.com/Turoad/CLRNet` | 602 | `Apache-2.0` | Apache-2.0, grant 9,989 B / `b5f751827d25` | FUNCTION | cross-layer refinement lane detector | 2024-07-16 |
| OpenLane | `github.com/OpenDriveLab/OpenLane` | 575 | `Apache-2.0` | field-read | FUNCTION | large-scale 3D lane dataset + benchmark | 2025-07-02 |
| DriveZero | `github.com/XiaomiAutoL3/DriveZero` | 155 | **`null`** | **no `LICENSE` file — HTTP 404** | FUNCTION | end-to-end driving beyond human demonstrations; **legally unusable as published** | 2026-10-26 |
| VIA-AI | `github.com/via-intelligent-vision/VIA-AI` | 59 | `MIT` | MIT, 1,079 B / `e1928283dc4c` | FUNCTION | driver-assistance app: ACC + lane keeping + CAN; **last pushed 2019-12-05** | 2019-12-05 |
| legalize-eu | `github.com/legalize-dev/legalize-eu` | 39 | `NOASSERTION` | field-read, **not byte-read** (`G1084-5`) | LAW | EU legal texts as Markdown, incl. `32021R0646` | 2026-12-11 |
| Automotive-AI | `github.com/Eloquent-Algorithmics/Automotive-AI` | 38 | `MIT` | field-read | FUNCTION | voice assistant + OBD-II for technicians; off-plane but on-industry | 2025-05-03 |
| eu-law-lean | `github.com/ValentinStrach/eu-law-lean` | 17 | `Apache-2.0` | field-read | **LAW** | **GSR2 formalised in Lean 4**, 138 defs/theorems, Annex II row C3 = ELKS | 2026-12-12 |
| euroncap_rating_2026 | `github.com/Euro-NCAP/euroncap_rating_2026` | 6 | `Apache-2.0` | Apache-2.0, 11,357 B raw | **EVIDENCE** | **the assessment body's own 2026 lane-departure scoring model** | 2026-12-03 |

🟢 **Control:** `fake-owner-xyz/this-does-not-exist-control` resolved `NOT_FOUND`, so the
resolver distinguishes live from dead. ⚠️ **`VIA-AI` is the cautionary row: `59★`, clean
MIT, exactly on-plane by description — and SEVEN YEARS STALE. Description relevance and
licence cleanliness both pass; the repo is dead. Neither filter catches it; `pushed_at`
does.**

🔴 **Declared on this tier.** **Not one artefact was executed** (`G1084-2`) — every verdict
above is from licences, metadata and committed bytes. `Autoware`, `opendbc`, `panda`,
`OpenLane` and `Automotive-AI` are **field-read only**, not byte-read (`G1084-5`).

## 🫧 New on 2026-12-12 (**thirtieth pass**, pase 40) — the **brake-particle (brake PM₁₀)** plane: **the agent tier on this plane is EMPTY, and saying so is the finding** — while the general automotive agent tier below was re-verified repo by repo, and **two of its best-known members carry licences nobody can act on**

**Why the plane has no agents.** A brake PM₁₀ number is produced by a **dynamometer in a test house**,
not by software in a vehicle. There is no bus signal for "grams of brake dust", so there is nothing for
an in-vehicle agent to read and nothing for a fleet agent to aggregate. **The compliance artefact is a
test report.** Searched and found nothing agent-shaped: `UN R179` **0** repositories,
`GTR 24 brake` **0**, `PM10 brake` **0**, `brake emission factor` **0** (controls
`brake particulate zebra quixote pelican p1083` **0**, `automotive brake unicorn quantum p1083` **0**,
both run before any count was recorded). 📌 **The five repositories that do measure brake PM are
MODELS, not agents, and they are catalogued in `repos/foundations.md` under Layer AN — where they
belong, because a studio builds *on* them rather than *calls* them.**

### The general automotive agent tier — re-verified 2026-12-12, every row read from the API

> **Method.** Liveness by `git ls-remote` (**31 of 31 LIVE**, invented control **DEAD**). Metadata from
> `gh api -X GET search/repositories -f q='repo:owner/name'`. 🔴 **`curl -sI` on `github.com` returned
> **403 for all 31**, live or not — it is not a liveness test in this harness and never was (`N351a`).**
> 🔴 **`gh api repos/{owner}/{repo}` still 403s for unattached repositories — 19th consecutive
> confirmation.** Licence column = what the API reports; where that is wrong, the row says so.

| agent / model | repo | licence (API) | ★ | last push | what it is |
|---|---|---|---|---|---|
| openpilot | [commaai/openpilot](https://github.com/commaai/openpilot) | **MIT** | 64,380 | 2026-12-12 | Driver-assistance / robotics OS; lane centering + ACC on 300+ car models. Licence byte-read: **1,059 B** / `e887da78698c` |
| sunnypilot | [sunnypilot/sunnypilot](https://github.com/sunnypilot/sunnypilot) | **MIT** | 2,216 | 2026-12-12 | openpilot fork with a different tuning/feature policy; actively maintained |
| Apollo | [ApolloAuto/apollo](https://github.com/ApolloAuto/apollo) | **Apache-2.0** | 26,943 | 2026-12-11 | Full autonomous-driving platform (perception → planning → control) |
| CARLA | [carla-simulator/carla](https://github.com/carla-simulator/carla) | **MIT** | 14,801 | 2026-12-12 | Simulator for AV research; the standard scenario harness. Licence **1,133 B** / `4113e862a20d` |
| Autoware | [autowarefoundation/autoware](https://github.com/autowarefoundation/autoware) | **Apache-2.0** | 12,310 | 2026-12-10 | Meta-repository for the Autoware AD stack. ⚠️ **It is a submodule shell — `search/code` for `brake` inside it returns 0 (`N351d`); the code lives in sibling repos** |
| automotive skills suite | [jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite) | **MIT** | 2,880 | 2026-10-16 | 100+ installable agent skills for automotive engineering areas incl. ISO standards work. **The closest thing on this list to an agentic layer a studio can drop in** |
| DI-drive | [opendilab/DI-drive](https://github.com/opendilab/DI-drive) | **Apache-2.0** | 638 | 2025-03-13 | Decision-intelligence platform for AD simulation. ⚠️ **No push in ~21 months — treat as a reference, not a dependency** |
| DriveZero | [XiaomiAutoL3/DriveZero](https://github.com/XiaomiAutoL3/DriveZero) | 🔴 **none** | 155 | 2026-10-26 | End-to-end driving "beyond human demonstrations". 🔴 **No licence file: published, not licensed. Unusable commercially until the owner adds one** |
| LMOS runtime | [eclipse-lmos/lmos-runtime](https://github.com/eclipse-lmos/lmos-runtime) | ⚠️ `NOASSERTION` | 47 | 2026-12-11 | Dynamic agent routing and conversation handover; the Eclipse answer to vendor-hosted agents. ⚠️ **Licence not byte-read this pass (`G1083-7`)** |
| nuScenes devkit | [nutonomy/nuscenes-devkit](https://github.com/nutonomy/nuscenes-devkit) | ⚠️ `NOASSERTION` | 2,832 | 2026-08-06 | Devkit for the nuScenes AV dataset. 🔴 **Believed non-commercial terms — if so, a hard blocker on a 2,832★ artefact. NOT verified this pass (`G1083-7`)** |
| CarDash | [surendranb/CarDash](https://github.com/surendranb/CarDash) | **MIT** | 63 | 2026-08-03 | AI-assisted OBD2 dashboard/assistant; small but genuinely agentic over live vehicle data |
| Automotive-AI | [Eloquent-Algorithmics/Automotive-AI](https://github.com/Eloquent-Algorithmics/Automotive-AI) | **MIT** | 38 | 2025-05-03 | Voice assistant for mobile auto-service operations. ⚠️ Last push 2025-05 |

**12 rows, 12 real repositories, 12 live URLs.** 🥇 **The commercially useful split: 7 are MIT or
Apache-2.0 and buildable today; 1 has no licence at all; 2 read `NOASSERTION` and need a human before
a proposal names them; 2 are maintained-stale.** 📌 **The two `NOASSERTION` rows are exactly the trap
`N342`/`N343` is about — the field is one value covering opposite truths, so a row that reads
`NOASSERTION` is a question, never an answer.**

## 🧠 New on 2026-12-08 (**twenty-third pass**, pase 33) — the **driver-state monitoring** plane (DDAW + ADDW): the first plane in this KB whose regulated output is an **inference about a human being**, and the first where **the binding licence is on the WEIGHTS and is not in a licence file at all**

**The plane.** Two duties, both carried by Regulation (EU) **2019/2144** (GSR2): **DDAW** (driver drowsiness and
attention warning) and **ADDW** (advanced driver distraction warning). ADDW became compulsory for **new types on
2024-07-07** and for **every new vehicle on 2026-07-07** — so the duty has been fully in force for **five months**
at the date of this pass. Unlike every earlier plane in this KB, the regulated artefact does not measure the
vehicle: it measures **the driver's eyes, head and attention**, and emits a warning.

🥇🥇 **THE FINDING OF THE PASS, AND IT INVERTS THE WAY THIS KB HAS READ LICENCES FOR THIRTY-TWO PASSES.**
On this plane **the licence that binds is on the model weights, not on the code — and the plane's largest base
does not carry a licence file at all.** `deepinsight/insightface` (**30.392★, 6.143 forks, pushed 2026-10-19**)
has **no licence file**: I probed **20 filename variants × 3 refs (`HEAD`, `master`, `main`) = 60 requests, every
one 404**, with the same instrument returning `commaai/openpilot/LICENSE` at HTTP 200 as its control. GitHub
reports `NONE`. The grant exists **only as prose in README §License**, and **it splits in two**:

> *"The code of InsightFace is released under the MIT License. There is no limitation for both academic and
> commercial usage."* — and — *"The training data containing the annotation (**and the models trained with these
> data**) are available for **non-commercial research purposes only**."*

⇒ ***!!! **THE CODE IS COMMERCIAL-FRIENDLY AND THE WEIGHTS ARE NOT, THE SPLIT IS DECLARED NOWHERE A MACHINE CAN
READ IT, AND `buffalo_l` REQUIRES AN EMAIL TO `recognition-oss-pack@insightface.ai` BEFORE USE.** On a plane whose
whole function is face inference, **the repo's SPDX field is the wrong field to read** (`N254`, `N255`).*** !!!

🟢 **And the plane has one scrupulously honest counter-example, which is the artefact to copy the PRACTICE from.**
`cosanlab/py-feat` (**404★, pushed 2026-12-07**) ships **MIT** (3.731 B · `4d093ef08d07`) and then spends the rest
of the file saying what MIT does *not* cover: *"An MIT implementation license does not establish every checkpoint's
commercial-use or redistribution permissions."* It names the exact trap — its ArcFace ResNet50 checkpoint
(`w600k_r50.onnx`, repackaged `arcface_r50.safetensors`) **inherits InsightFace's non-commercial terms**, and
WebFace600K/WebFace260M are **non-commercial research only** — and tells commercial users they *"may need to
substitute a different identity model."* 📌 **py-feat also links `insightface/blob/master/LICENSE` and annotates
it "(MIT)" — and that file 404s.** Even the careful downstream believes in a licence file that does not exist.

🔴 **The second-largest base is not open either, and it says so in a file nobody reads.**
`TadasBaltrusaitis/OpenFace` (**7.807★, 1.909 forks, last push 2024-06-01**, GitHub `NOASSERTION`) carries **two**
licence artefacts and **no `LICENSE`**: `Copyright.txt` (3.896 B · `2a9a446fd827`) and `OpenFace-license.txt`
(7.450 B · `36c3769073a6`), whose first line is **"OPENFACE SOFTWARE LICENSE AGREEMENT — ACADEMIC OR NON-PROFIT
ORGANIZATION NONCOMMERCIAL RESEARCH USE ONLY"**; commercial enquiries go to CMU. ⇒ **30.392★ + 7.807★ = 38.199★
of this plane's face-inference weight is commercially unusable, and NEITHER states it in a licence file.**

### The agent/model tier — **13 real rows**, every licence byte-read this pass, every URL probed live

| Artefact | Repo | Licence (byte-read, bytes · sha256-12) | ★ | Pushed | Role on the plane, and the catch |
|---|---|---|---|---|---|
| **ai-driver-safety** | [Inferensys/ai-driver-safety](https://github.com/Inferensys/ai-driver-safety) | 🥇 **Apache-2.0** 9.004 B · `2ef0ad0d74bb` — GitHub says **NOASSERTION**, wrongly (see below) | **84** | 2026-11-13 | **Star leader for the duty's common name.** Fully operative Apache grant; the SPDX field would make you discard it |
| **openpilot** | [commaai/openpilot](https://github.com/commaai/openpilot) | **MIT** 1.059 B · `716ce815a046` | **64.342** | 2026-12-08 | Ships a real driver monitor — but for **L2 engagement**, a *different* regulated object than ADDW |
| **GazeTracking** | [antoinelame/GazeTracking](https://github.com/antoinelame/GazeTracking) | **MIT** 1.069 B · `c2dc89b8c04b` | 2.652 | 2026-04-27 | Pupil/gaze direction — the ADDW input, webcam-grade |
| **head-pose-estimation** | [yinguobing/head-pose-estimation](https://github.com/yinguobing/head-pose-estimation) | **MIT** 1.068 B · `4bec7eec4a58` | 1.358 | 2024-09-02 | Head pose; the "eyes off road" geometry |
| **L2CS-Net** | [Ahmednull/L2CS-Net](https://github.com/Ahmednull/L2CS-Net) | **MIT** 1.074 B · `fee4412d8f04` | 540 | 2024-02-02 | Published gaze-angle model; the closest thing to an ADDW-grade estimator under MIT |
| **py-feat** | [cosanlab/py-feat](https://github.com/cosanlab/py-feat) | **MIT** 3.731 B · `4d093ef08d07` **+ explicit non-commercial WEIGHTS notice** | 404 | 2026-12-07 | 🥇 **The honest one.** Copy its licence-disclosure practice, not just its code |
| **pytorch_mpiigaze** | [hysts/pytorch_mpiigaze](https://github.com/hysts/pytorch_mpiigaze) | **MIT** 1.062 B · `c6e3b4d167f3` | 381 | 2026-10-13 | MPIIGaze appearance-based gaze; **check the dataset terms, not the repo** |
| **ViT-DD** | [PurdueDigitalTwin/ViT-DD](https://github.com/PurdueDigitalTwin/ViT-DD) | **MIT** 1.080 B · `0c25a7b291b5` | 33 | 2023-04-04 | Multi-task vision transformer for **driver distraction** — academic, dormant |
| **DMS-YOLOv8** | [Arrowes/DMS-YOLOv8](https://github.com/Arrowes/DMS-YOLOv8) | **Apache-2.0** 11.558 B · `1eb85fc97224` | 19 | 2024-04-15 | Driver-behaviour detection. ⚠️ `requirements.txt` read this pass: **torch/torchvision/opencv, NO ultralytics** — it is *not* AGPL by dependency |
| **Driver-Drowsiness-Detector** | [GTruf/Driver-Drowsiness-Detector](https://github.com/GTruf/Driver-Drowsiness-Detector) | **MIT** 1.098 B · `68cea25557ca` (title `The MIT License (MIT)`) | 9 | 2024-07-04 | C++ EAR + YOLO thesis prototype; the only C++ member with a real licence |
| **OpenFace** | [TadasBaltrusaitis/OpenFace](https://github.com/TadasBaltrusaitis/OpenFace) | ⛔ **NONCOMMERCIAL RESEARCH ONLY** — `OpenFace-license.txt` 7.450 B · `36c3769073a6` + `Copyright.txt` 3.896 B · `2a9a446fd827` | 7.807 | 2024-06-01 | **Not usable by Globant.** The most-cited toolkit on the plane, and it is not open source |
| **insightface** | [deepinsight/insightface](https://github.com/deepinsight/insightface) | ⛔ **NO LICENCE FILE** (60 probes) — README: **code MIT, weights non-commercial** | **30.392** | 2026-10-19 | Code usable, **weights not**. The plane's biggest trap |
| **volvo-ddd** | [vtl/volvo-ddd](https://github.com/vtl/volvo-ddd) | **GPL-3.0** 35.141 B · `589ed823e9a8` | 74 | 2022-01-10 | Star leader for `"driver distraction"`; **copyleft and dormant four years** |

🥇🥇 **THE SECOND FINDING, AND IT IS A FREE CORRECTION TO EVERY STAR-AND-SPDX SCREEN THIS KB HAS RUN.**
`Inferensys/ai-driver-safety` is the **#1 result for the plane's common name** and GitHub reports **`NOASSERTION`**.
Its `LICENSE` is **Apache-2.0 with all nine operative sections present, in order** — Definitions, Grant of Copyright
License, Grant of Patent License, Redistribution, Submission of Contributions, Trademarks, Disclaimer of Warranty,
Limitation of Liability, Accepting Warranty or Additional Liability. What is missing is the **APPENDIX ("how to apply
the licence"), 0 occurrences**, and the canonical **three-space indent** on the section headers. **11.357 − 9.004 =
2.353 bytes, and not one of them is operative.** ⇒ ***!!! **`NOASSERTION` HERE IS A FORMATTING ARTEFACT, NOT A LEGAL
ONE. A pipeline that filters on `license.spdx_id` DISCARDS THE BEST ARTEFACT ON THE PLANE and KEEPS the two whose
weights cannot be used. The SPDX field is wrong in both directions on this plane, and the only fix is to read the
file** (`N256`).*** !!!

⚠️ **AN INSTRUMENT FALSE NEGATIVE I CAUGHT ON MYSELF, WRITTEN DOWN BECAUSE IT WOULD HAVE BECOME DATA.** My first
licence probe reported *"NO LICENCE FILE"* for `frappe/hrms`. That was **my bug, not the repo's**: the file is
**lowercase `license.txt`** (34.916 B · `f333043685c8`, GPL-3.0) and my 7-path probe only tried `LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `COPYING`, `COPYING.txt`, `licence`, `LICENSE.rst`. **`raw.githubusercontent.com` is
case-sensitive.** The insightface headline above was re-run at **20 variants × 3 refs with a passing control**
precisely because of this (`N257`). 📌 **Probe case variants, and always carry a repo you KNOW has a licence as a
control, or "absent" means "absent from my list".**

## 🚦 New on 2026-12-08 (**twenty-second pass**, pase 32) — the **intelligent speed assistance (ISA)** plane (type approval, the speed-limit value, map vs camera, the legal default): the duty is 17 months old and **the 936★ implementation reads a constant out of a config file**

### 🥇🥇 THE FINDING OF THE PASS: THE FEATURE LIST SAYS ISA AND THE ISSUE TRACKER SAYS OTHERWISE

`autowarefoundation/vision_pilot` — **936★, 198 forks, Apache-2.0, pushed 2026-12-07 (the day before this
pass)** — lists **"ISA — intelligent speed assist"** among its features on **line 56 of its README**. Its own
**open issue #395**, *"feature: map-based intelligent speed assist"*, opened **2026-07-29** and still open at
the time of this pass, states that the stack **"currently assumes a fixed speed limit as set in the Vision
Pilot config file"**, that this **"does not account for sections of the road where the speed may be reduced…
or roads where the speed limit changes"**, and that consequently **"the Vision Pilot system may violate"** the
limit.

⇒ ***!!! **THE WHOLE OPEN STAR-WEIGHT OF THIS PLANE RESTS ON A CONSTANT IN A CONFIGURATION FILE.** The README
is not lying — "ISA" is the feature's name — but the mechanism the EU type-approval regime contemplates
(a location-resolved limit) is **filed as a wish against the project by its own maintainers.** ***METHOD,
TRANSFERABLE AND NEARLY FREE: DIFF THE FEATURE LIST AGAINST THE ISSUE TRACKER.** travel-45 read the
"not handled" sections of the two best artefacts; this pass reads the gap between what a README advertises
and what its maintainers have filed against themselves. **It cost two API calls and it reversed the
conclusion of the pass.*** !!!***

🟢 **And issue #395 is also the best free design document on the plane**: it specifies the intended route —
Overpass is rejected for rate limits, `.osm.pbf` via **libosmium/protozero**, strip everything but roads with
speed limits, index into an **R-tree** for GPS lookup, develop against the **OpenLane** dataset. **A client
asking "how would you build map-based ISA?" can be answered out of the upstream project's own issue, which
means the design is not the differentiator — the DATA and its provenance are** (`P556`, `P561`).

### 🥇 GATE 15 — THE PUBLIC-DATABASE GATE, and it is the first gate in this KB where the licence is not on the code

Gate 13 (pase 30) asked what **instrument** a duty needs. Gate 14 (pase 31) asked what the duty's **output**
looks like. **Gate 15 asks what the duty's INPUT is.** Where the input is a public database, supply forms
around **data**, and the binding licence becomes a **database or content** licence — **CC BY-SA 2.0, ODbL** —
which **GitHub's licence field does not report**. On this plane every code licence is clean and permissive and
**every single one of them sits on share-alike data** (`N244`, `N245`, `P561`).

### The agent tier — eight real rows, every licence byte-read, every URL verified ALIVE by `git ls-remote`

| Agent / implementation | Repo | Licence (byte-read) | ★ | Last push | What it actually does |
|---|---|---|---|---|---|
| **Vision Pilot** (ISA as a feature name) | [autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot) | **Apache-2.0** — 11.356 B · `43070e2d4e53`, word sequence identical to canonical | **936** | 2026-12-07 | Open L2 ADAS stack. Lists ISA; **issue #395 confirms the limit is a config constant** |
| **OSM Legal Default Speeds** | [westnordost/osm-legal-default-speeds](https://github.com/westnordost/osm-legal-default-speeds) | **BSD-3-Clause** — 1.500 B · `e8af0c5c435b` at `master/LICENSE.txt`; **data CC BY-SA 2.0** | **31** | 2026-02-04 | Kotlin multiplatform rule base: infers the **legal default** limit where OSM has no explicit tag. **The only one of its kind on Earth** |
| **ISA in CARLA** (traffic-sign path) | [CamilaNChavez/intelligent-speed-assistance](https://github.com/CamilaNChavez/intelligent-speed-assistance) | **NONE** — 11 filenames × `main`,`master` = 404; `README.md` 200 | 0 | 2026-08-13 | AI-based ISA in CARLA with sign recognition, a state machine and driver feedback (German) |
| **Camera-based ISA** | [Magz94/carla-intelligent-speed-assistance](https://github.com/Magz94/carla-intelligent-speed-assistance) | **NONE** — proven absent, `README.md` 200 | 0 | 2026-11-24 | YOLOv3-tiny + OpenCV + CARLA. **Created 2026-11-24 — fourteen days before this pass** |
| **ISA regulation study** | [michaelmnemonic/intelligent-speed-assistance-system](https://github.com/michaelmnemonic/intelligent-speed-assistance-system) | **NONE** — proven absent, `README.md` 200 | 0 | 2026-06-07 | *"Exploring the EU's regulation of intelligent speed assistance systems"*. **HTML — a study, not a system** |
| **Speed Limit Display** | [sroddier/Speed-Limit-Display](https://github.com/sroddier/Speed-Limit-Display) | **MIT** — 1.065 B · `b27dce8aaf03` | 3 | 2023-05-15 | Web app: current limit + nearby cameras from OSM. **The only permissive end-user ISA-shaped app measured** |
| **Home Assistant road limits** | [taisau/ha-road-speed-limits](https://github.com/taisau/ha-road-speed-limits) | **NONE** — proven absent, `README.md` 200 | 0 | 2026-03-01 | Resolves the limit at a position from **OSM, TomTom and HERE** — the only artefact that treats the source as pluggable |
| **Speed-limit ETA** | [Bosaj/speed-limit-eta](https://github.com/Bosaj/speed-limit-eta) | **NOASSERTION** — non-informative in both directions (travel-45) | 0 | 2026-11-15 | Route travel-time from OSM posted limits. **Consumes the value for a non-safety purpose** |

🔴 **The shape of that table is the plane.** **One artefact above 31★, and it is not an ISA — it advertises
one. Three repositories actually named "intelligent speed assistance": ZERO stars between all three, ZERO
licence files between all three.** The usable artefact on the plane is a **jurisdictional rule base**, and it
exists because the regulator did not publish the numbers.

### 🀄 `N253` — on this plane, star-rank is ANTI-correlated with relevance, and the noise has three species

`intelligent speed assistance` returns **59** repositories. Sorted by stars, the top of its own distribution
is: a **Git CLI tool** (4★, matched on "intelligent…assistant"), a **cluster of eight Mercedes-Benz Kaggle
homework repos** (1★ each, matched because the boilerplate description contains "automobile" and
"intelligence"), and a **router tech-support spam repo** (2★). **The three real implementations rank last.**
⇒ **Count with the API; never rank with stars on a multi-word query.** Companion counts, all unqualified:
`speed limit assistance` **19**, `overspeed warning` **15**, `speed limit inference` **14**,
`ISA type approval` **0**.

### 🔴 Declared gaps this pass

- 🔴 **No primary regulatory text read** — 2019/2144, 2021/1958, 2023/1675, CMVR Rule 118, AIS-018, GB 7258
  and the Article 14 review are **all secondary** (`1076-G2`, 24th consecutive fleet pass).
- 🔴 **`osm-legal-default-speeds` was READ, NOT RUN.** It is Kotlin/Maven; this pass executed **its published
  dataset** against **my own** resolver instead (`P556`, 14/14). **The library's own inference engine remains
  unverified against mine — that is item (a) for pase 33** (`1076-G9`).
- 🔴 **`maxspeed` coverage not independently measured.** The "47 % of segments untagged" figure is one city
  (Phoenix, AZ) from a secondary source (`1076-G3`).
- ⚠️ **The camera path was not measured as a population.** `speed limit recognition` **93**,
  `speed limit sign detection` **90**, `traffic sign recognition GTSRB` **571** — **counted and unswept**, and
  the GTSRB figure is certainly dominated by coursework. **Do not quote it as supply.**

## 🛞 New on 2026-12-07 (**twenty-first pass**, pase 31) — the **tyre** plane (type approval, label, pressure, tread depth, abrasion, retreading, end-of-life): the duty on **ONE PHYSICAL OBJECT GOVERNED AT EIGHT SEPARATE MOMENTS BY FOUR DIFFERENT PARTIES** — and it is the first plane in 31 passes where **the agent tier forms at exactly one of the eight moments, the one whose artefact is BROADCAST IN THE CLEAR (372★), while the moment next to it — the same object, the same instant, the same duty-bearer — tops out at ONE STAR**

**Why this plane is not the Euro 7 plane this KB already has.** Census anchored in the 8 tracked files
**before any search ran**, word-boundary regex (not substring), and **attributed hit by hit**: `tyre`/`tyres`
**12 hits, all 12 attributable to Euro 7's non-exhaust *emissions* leg** (brake particulates + tyre abrasion
as a tailpipe-adjacent limit) plus one INMETRO mention. The tyre **as a regulated artefact in its own right**
was virgin on twelve anchors: `TPMS` **0** · `tread depth` **0** · `retread` **0** · `R117` **0** ·
`2020/740` **0** · `rolling resistance` **0** · `wet grip` **0** · `FMVSS 138` **0** · `TREAD Act` **0** ·
`GRPE` **0** · `tyre pressure` **0** · `particle emission` **0**. **Virgin plane, proved by attribution, not by absence of the word.**

### 🥇 Gate 14, the broadcast gate — and it is the first gate in this KB that an OEM creates by accident

| Moment of the tyre's regulated life | Duty-bearer | What the duty's artefact physically IS | Census | Open ceiling | Licence of that ceiling |
|---|---|---|---|---|---|
| **1. Type approval** — rolling resistance, wet grip, noise (**UN R117**) | manufacturer | a lab test against a reference tyre | `UNECE R117` **0** · `SRTT standard reference test tyre` **0** · `rolling resistance tyre` 6 | 6★ | MIT |
| **2. Abrasion** (Euro 7 — a *brand-new* duty) | manufacturer | an on-road convoy test, index vs SRTT | `tyre abrasion` **2** | 1★ | 🟢 **EUPL-1.2 (RIVM — institutional)** |
| **3. Point of sale** — the label (**Reg (EU) 2020/740**) | supplier **+ dealer** | a printed label + an EPREL record | `tyre label` **9** | 7★ | 🟢 BSD-3-Clause |
| **4. In use — pressure** (**FMVSS 138** / EU GSR) | the vehicle itself | 🥇 **a 315/433 MHz radio frame, unencrypted** | `TPMS tire pressure monitoring` **60** · `tyre pressure monitoring` 55 | 🥇 **372★** | 🔴 **NONE, AND ARCHIVED** |
| **5. In use — tread depth** | driver / operator | a physical gauge pressed into a groove | `tire tread depth` **18** · `tyre tread image segmentation` **0** | 🔴 **1★** | 🔴 **CC BY-NC 4.0 (non-commercial)** |
| **6. Retreading** (UN R108/R109) | the retreader | a re-approval of a used casing | `retreading tyre` **7** | 1★ | 🔴 NONE |
| **7. End of life** — ELT / EPR | producer + importer | a tonnage declaration to a state register | `end of life tyre recycling` **2** | 5★ | 🔴 NONE, last push **2017** |
| **8. Circularity** — Digital Product Passport | producer | a data carrier on the sidewall | `tyre digital product passport` **0** | — | — |

**Read the table down the "what the artefact physically IS" column and the gate states itself.** Seven of the
eight moments produce an artefact that is a *document*, a *lab result*, a *declaration* or a *physical
measurement* — and seven of the eight have a ceiling between **0★ and 7★**. The eighth moment produces an
artefact that is a **radio transmission**, and it has **372★**. ⇒ **`N229`: on this plane the open tier does
not track the duty's importance, its universality, its enforceability or its age. It tracks exactly one
property — whether the duty's output leaves the vehicle as a signal a third party can receive without
anyone's permission.**

🥇 **`N230` — Gate 14 INVERTS pase 30's Gate 13 without contradicting it, and the pair is now a tool.**
Pase 30 established that a **legally calibrated sensor cannot be forked** (weigh-in-motion: 5★ and "all
rights reserved"). **That is still true here** — nobody has forked a TPMS sensor, and FMVSS 138 compliance
requires the OEM's. But TPMS **transmits**, and *reception* needs no counterparty's consent. ⇒ **Gate 13
governs the INSTRUMENT; Gate 14 governs the instrument's OUTPUT. A legally mandated sensor can have a closed
body and an open exhaust — and the exhaust is where the open tier lands.**

🔴 **`N231` — AND THE SUPPLY GATE 14 PRODUCES IS UNUSABLE, WHICH IS THE COMMERCIALLY IMPORTANT HALF.**
The three most-starred purpose-built TPMS tools on Earth total **538★** and **not one has a licence file**:

| Agent / tool | Repo | Licence (byte-read) | Stars | State |
|---|---|---|---|---|
| **TPMS decoding tools** (the plane's ceiling) | [jboone/tpms](https://github.com/jboone/tpms) | 🔴 **NONE** — absence proved, **14 filenames × both cases** on `master` | **372★**, 73 forks | 🔴 **`archived: true`**, last push **2020-12-02** |
| **GNU Radio TPMS blocks** | [jboone/gr-tpms](https://github.com/jboone/gr-tpms) | **GPL-2.0** — 18,026 B / `39db8f9acf03` | 189★, 33 forks | push 2022-03-22 — ⚠️ copyleft |
| **BLE/433 MHz TPMS decoder** | [andi38/TPMS](https://github.com/andi38/TPMS) | 🔴 **NONE** — absence proved, 14 names × both cases on `main` | 147★, 16 forks | 🟢 push **2026-10-22**, live |
| **ESP32 BLE TPMS** | [ra6070/BLE-TPMS](https://github.com/ra6070/BLE-TPMS) | 🟢 **MIT** — 1,063 B / `ca4e93238901` | 132★, 12 forks | push 2020-08-10 |
| **Arduino TPMS build** | [upiir/arduino_tpms_tire_pressure](https://github.com/upiir/arduino_tpms_tire_pressure) | 🟢 **MIT** — 1,061 B / `85904faa2a34` | 140★, 21 forks | push 2025-07-31 |
| **RfCat TPMS** | [dominicgs/pyTPMS](https://github.com/dominicgs/pyTPMS) | 🔴 **NONE** — absence proved on `master` | 19★ | push 2016-05-27 |
| **Offline TPMS monitor** (JK Tyre Treel sensors) | [AsahiConsultants/tpms-libre](https://github.com/AsahiConsultants/tpms-libre) | 🟢 **MIT** — 1,083 B / `4292723c7464` | 3★ | 🟢 push **2026-10-24** |
| **TPMS state machine model** | [Raunak5/tpms-simulink-stateflow](https://github.com/Raunak5/tpms-simulink-stateflow) | 🟢 **MIT** — 1,067 B / `ccb969e073d9` | 0★ | 🟢 push 2026-09-13 — **the only artefact naming FMVSS 138** |

⇒ **`N231`: a broadcast attracts RESEARCHERS, and researchers do not add LICENSE files.** Every one of the
unlicensed three is a **software-defined-radio / reverse-engineering** tool, not a compliance tool. **Gate 14
predicts STARS, not USABILITY** — and the one moment of the tyre's life with real open supply is the one
moment Globant **cannot legally build on**. 🔵 **Second-order consequence worth a security conversation:** a
state-mandated sensor that radiates a **persistent unique identifier in the clear** is a vehicle-tracking
surface, which is why this tier is populated by researchers in the first place.

### The agent tier at the other seven moments — every row byte-read, nine real agents

| Agent | Repo | Licence (byte-read / channel) | Stars · push | What it actually does |
|---|---|---|---|---|
| **Tyre friction & abrasion emission model** 🥇 | [rivm-syso/tyre-friction-abrasion-emission](https://github.com/rivm-syso/tyre-friction-abrasion-emission) | 🟢 **EUPL-1.2** — 13,829 B / `2684098cbd75` | 1★ · **2026-08-31** | 🥇 **The ONLY institutional publication on the entire plane** — RIVM, the Netherlands' national public-health & environment institute. Models the exact quantity Euro 7 is about to limit. |
| **Tyre abrasion risk maps** | [sweetfamine/TireWay](https://github.com/sweetfamine/TireWay) | **GPL-3.0** — 35,149 B / `3972dc9744f6` | 0★ · 2026-05-21 | Generates risk maps for tyre-abrasion particle release. ⚠️ Copyleft. |
| **Tread-depth estimator from a photo** | [UnCodeSpecial/tire-tread-depth-estimator](https://github.com/UnCodeSpecial/tire-tread-depth-estimator) | 🔴 **CC BY-NC 4.0** — 1,166 B / `40682457fc14`; GitHub says `NOASSERTION` | 1★ · 2026-06-09 | 🔴 **The only *licensed* tread-depth estimator in existence — and the licence forbids commercial use and is not a software licence at all** (`N238`). |
| **Tread-wear prediction** | [JamesTheGiblet/tyre-forge](https://github.com/JamesTheGiblet/tyre-forge) | 🟢 **MIT** — 1,073 B / `037ac68754d5` | 1★ · 2025-12-17 | Exponential-decay wear model → miles until replacement. **Usable as the forecast half of `P550`.** |
| **Tyre ID off a moving wheel** | [rd3n-ai/machine-vision-tire-id-conveyor](https://github.com/rd3n-ai/machine-vision-tire-id-conveyor) | 🟢 **MIT** — 1,069 B / `f40d2aa8cb2d` | 1★ · **2026-11-11** | Reads brand / size / **DOT code** off a tyre on a conveyor. **The closest thing on the plane to a DPP data-capture agent.** |
| **VIN → recall sheet** | [rohit-jsfreaky/tirekick](https://github.com/rohit-jsfreaky/tirekick) | 🟢 **MIT** — 1,070 B / `a3520dc45ef9` | 0★ · **2026-11-22** | Type a VIN, get a recall sheet. **Joins this plane to this KB's recall plane.** |
| **Tyre defect inspection** | [PRIYANSHU0805/tyre-defect-detection](https://github.com/PRIYANSHU0805/tyre-defect-detection) | 🔴 **NONE** — absence proved, 14 names × both cases; existence proved by **raw 200 on `README.md`** | 1★ · 2026-06-08 | MobileNetV2 classification + YOLO localisation. |
| **Sidewall text extraction** | [esolnguyen/tire-sidewall-text-extraction](https://github.com/esolnguyen/tire-sidewall-text-extraction) | 🔴 **NONE** — absence proved; existence proved by raw 200 | 1★ · 2026-09-29 | Manufacturer / model / size / **DOT** from sidewall images. |
| **MLLM tyre-size OCR benchmark** | [aminKMT/Tire_Size_Recognition_MLLMs](https://github.com/aminKMT/Tire_Size_Recognition_MLLMs) | 🔴 **NONE** — absence proved; existence proved by raw 200 | 0★ · 2026-08-15 | Compares Gemini / GPT-4o / Gemma on sidewall OCR. **The only evaluation artefact on the plane.** |

**Count, stated plainly as this file requires: nine agents at the non-TPMS moments, of which SIX carry a
licence this studio can build on and THREE carry none.** Adding the TPMS tier gives **17 real agents**, and
**six of the 17 have no licence file at all** — absence proved repo by repo, never assumed.

### 🀄 `N239` — `tyre` is a FALSE FRIEND AT THE TOP OF ITS OWN DISTRIBUTION, with three noise species at once

`tyre` → **6,613 repositories**, and **not one of the top five is a tyre**:

| Rank | Repo | Stars | Licence | What it really is | Noise species |
|---|---|---|---|---|---|
| 1 | `librecorsa/librecorsa` | 375★ | AGPL-3.0 | browser racing simulator (has *simulated* tyre temps) | **simulation** |
| 2 | `sandmed1a/u-he-tyrell-n6` | 324★ | NOASSERTION | **a software synthesiser** | **substring — "**Tyre**ll"** |
| 3 | `Drup/tyre` | 182★ | ISC (739 B / `32093bccf615`) | **"TY**ped **RE**gular expressions", an OCaml library | **acronym collision** |
| 4 | `ra6070/BLE-TPMS` | 132★ | MIT | ✅ actually on-plane | — |
| 5 | `aitzzmati-dot/u-he-tyrell-n6-synthesizer` | 119★ | MIT | the same synthesiser again | **substring** |

🧪 **AND THIS KB PREDICTED IT BEFORE THE QUERY RAN — second confirmation of `N171`.** `agents/trending.md`
already records, from an earlier pass: **"`tire` 51 raw → 0 word-boundary (all `en*tire*`)"**. ⇒ **A KB's own
vocabulary predicts a plane's noise. Add to the permanent ingest-exclusion list (`1073-R4`): `Drup/tyre`,
`sandmed1a/u-he-tyrell-n6`, `aitzzmati-dot/u-he-tyrell-n6-synthesizer`.**

### 🔴 Declared gaps this pass

- 🔴 **`1075-G1` — the 2026 FMVSS 138 amendment is NOT confirmed.** A trade site reports NHTSA finalised a
  self-sealing-tyre validation pathway on **2026-07-08** under **Docket NHTSA-2025-0021**, effective
  **2026-10-01**. **Not located in the Federal Register.** Do not cite it to a client.
- 🔴 **`1075-G2` — the abrasion NUMBER must not be quoted.** The limit WP.29 adopted is an **index against the
  SRTT (1.00 for normal and snow tyres, para 6.1.1)**, not a mass per km. ⚠️ **The "0.22 g/km/tonne falling to
  0.12" figure circulating in trade press is NOT corroborated by UNECE's own wording.**
- 🔴 **`1075-G5` — `unece.org` AND `eur-lex.europa.eu` both fail DNS in this environment.** Every date on this
  plane is therefore **secondary-sourced**. This confirms and *extends* the KB's standing `N143`: it is no
  longer only UNECE, it is the Official Journal too. **Both primary registers for this plane are unreachable.**
- 🔴 **No agent exists for moments 1, 6, 7 or 8.** `UNECE R117` **0** · `SRTT` **0** ·
  `tyre digital product passport` **0** · retreading ceiling 1★ unlicensed · ELT ceiling 5★ unlicensed and
  last pushed **2017**. **The newest duty (abrasion) and the oldest (retreading) are both empty.**
- 🔴 **No APAC- or LATAM-origin agent on this plane.** Every licensed agent above originates in EMEA or North
  America, except `AsahiConsultants/tpms-libre`, which targets **Indian JK Tyre Treel** sensors — **the single
  APAC-facing artefact on the plane, and it is one consultancy's 3★ side project.**
- ⚠️ **`dominicgs/pyTPMS`: per-field result, per `1073-R2`.** Existence **MEASURED** via
  `search/repositories` (`repo:` qualifier). Existence via `raw.githubusercontent.com` **NOT MEASURED** — no
  200 on 7 candidate paths. Licence **MEASURED as ABSENT**. Published as three separate facts, not one verdict.

## 🏋️ New on 2026-12-07 (**twentieth pass**, pase 30) — the **heavy-vehicle mass & dimension compliance** plane (weights and dimensions, overload, oversize/overweight permits, weigh-in-motion): the duty on the **LOAD'S MASS AND GEOMETRY** — and it is the first plane in 30 passes whose gate is made of **physics rather than information**, so the duty's own measurement has a **5★ proprietary ceiling** while the duty's avoidance has an **8,275★ BSD-2-Clause one**

**Why this plane, and the census was anchored BEFORE searching and attributed one by one.** This KB has
measured the **vehicle** (type approval, inspection, recall, odometer), the **driver** (licence, training,
hours), the **shipment** (dangerous goods), the **insurer** and — in pase 29 — the **firm**. It had never
measured **the load's mass and geometry**: the one duty that applies to a truck on every road on Earth every
day it moves. Census before the first query, counted separately across the **six curated shelves** and the
**two append-only logs** (per education's `1073-R1`): `axle load` **0/0**, `weigh-in-motion` **0/0**, `WIM`
**0/0**, `abnormal load` **0/0**, `oversize` **0/0**, `overweight` **0/0**, `special permit` **0/0**,
`96/53` **0/0**, `ECMT` **0/0**. The terms `weights and dimensions` and `overload` returned **1 hit each,
and attribution shows both are the SAME line** — pase 29's own census paragraph, which measured them at zero
and then worked a different plane. **Virgin plane, proved by attribution rather than assumed from a zero.**

> **Verification channels used this pass, and one of them is the prompt's and it does not work.**
> 🔴🔴 **`curl -sI https://github.com/owner/repo` VERIFIES NOTHING HERE, and this pass re-proved it with a
> positive/negative control: `valhalla/valhalla` → **403** and a deliberately fabricated repository name →
> **403**. Identical responses. A pass following the fleet prompt literally would either reject every real
> row or accept any invention.** 🟢 The two channels that do work: `gh api -X GET search/repositories`
> (metadata) and a **200 from `raw.githubusercontent.com` on a real path** (existence + licence bytes). Every
> row below was verified on both, and the fabricated control repository failed all 16 of its probes.
> 🔴 **`eur-lex.europa.eu`, `wiki.openstreetmap.org` and `taginfo.openstreetmap.org` do not resolve from this
> session** (DNS, network policy) — see `1074-G1`, which this makes structurally unclosable rather than merely hard.

### 🥇 THE FINDING OF THE PASS: GATE 13 IS MADE OF PHYSICS, AND IT PUSHES THE WHOLE OPEN TIER ONTO THE OTHER HALF OF THE DUTY

Twelve gate types in this KB have all gated **information**. This one gates **a legally calibrated sensor**.
You cannot prove a vehicle is overloaded without weighing it on a device whose calibration the law
recognises — a weighbridge, or a sensor buried in the carriageway. It cannot be forked. So the open tier
is not merely small on the measurement side; it is **5★ and proprietary**, while the *planning* side of the
identical duty is the most-starred permissive substrate this KB has recorded anywhere. **India's 2026 fee
rules state the gate as law: "In the absence of such facilities, no overload fee will be charged" (`N223`).**

### The agent tier, and it is nine real rows — every licence byte-read, every URL verified on a working channel

| Agent / skill set | ★ | Licence (byte-read: bytes / SHA-256 prefix) | Pushed | What it actually does |
|---|---|---|---|---|
| [`x3allamerican/skills`](https://github.com/x3allamerican/skills) | **5** | **Apache-2.0** — 11,357 B / `c71d239df917` | 2026-05-16 | Open-source **Agent Skills for DOT / FMCSA compliance**, droppable into any coding agent. The only genuine compliance artefact in a 577-repository sweep (`N227`). Re-measured byte-for-byte against pase 29. |
| [`Skull4721/hos-compliance-auditor`](https://github.com/Skull4721/hos-compliance-auditor) | 1 | **MIT** — 1,066 B / `2d8dcaace364` | **2026-12-07** | Hours-of-service compliance auditor. Adjacent duty (driver hours, pase 9), but the only MIT compliance *auditor* pattern on the carrier side; pushed the day of this pass. |
| [`andylua-beep/kales-heavyhaul-tipper-compliance`](https://github.com/andylua-beep/kales-heavyhaul-tipper-compliance) | 0 | **MIT** — 1,097 B / `588cadd9db14` | 2026-11-22 | Heavy-haul tipper compliance. 🥇 **The only repository on GitHub that matches `bridge formula axle` — the query returns `total=1`.** Also the licence file that collides on byte-count with education's Kolibri (`N228`). |
| [`lailarallc/dimension-weight-integrity`](https://github.com/lailarallc/dimension-weight-integrity) | 0 | **MIT** — 1,085 B / `0a32c847c552` | **2026-12-07** | Dimension/weight integrity checking — one of only 2 results for `freight weight compliance`, and pushed the day of this pass. |
| [`fahiiim/Right-Route-App-OCR-Module`](https://github.com/fahiiim/Right-Route-App-OCR-Module) | 0 | **MIT** — 1,072 B / `a9f6620d9956` | 2026-11-26 | OCR module of a truck-permit routing app: reads the permit document. One of only 2 results for `truck permit routing`. |
| [`fahiiim/Right-Route-App-AI-Voice-Module-`](https://github.com/fahiiim/Right-Route-App-AI-Voice-Module-) | 0 | **Apache-2.0** (metadata; not byte-read) | 2025-12-22 | Voice module of the same permit-routing app. Licence **measured by metadata only** — declared, not byte-read (`1073-R2`). |
| [`Ryder-07/Truck_overloading_detection`](https://github.com/Ryder-07/Truck_overloading_detection) | **4** | 🔴 **NO LICENCE** — 12 probes, `main`/`master` × 6 filenames; metadata agrees `NONE` | 2022-09-10 | Vision-based truck overloading detection. **The ★ ceiling of `overload detection truck` (`total=8`) and it is unusable: no licence, stale four years.** |
| [`djamfikr7/smartscalepro`](https://github.com/djamfikr7/smartscalepro) | 0 | 🔴 **NO LICENCE** — 12 probes; existence confirmed via `main/.gitignore` → 200 | 2026-12-03 | Smart weighbridge/scale software. Live, four days old, and unlicensed. |
| [`dtjohnson83/dot-mcp`](https://github.com/dtjohnson83/dot-mcp) | 0 | 🔴 **NO LICENCE** (metadata `NONE`) | 2026-05-31 | An **MCP server for DOT** data. Listed because the MCP-server shape is the right one for this plane; the licence makes it a reference, not a base. |

**What the table says.** Nine rows, and **six of the nine have been pushed in 2026**; two were pushed **on the
day of this pass**. So the plane is not dormant — it is *nascent and unlicensed*. **Five rows are permissive
and byte-read (4 MIT + 1 Apache-2.0); one is Apache-2.0 by metadata only; three have no licence at all.** The
combined star count of all nine is **10**. ⇒ **There is no agent to adopt on this plane. There is a gap, and
`P545`–`P549` are how to fill it.**

### 🔴 The proprietary ceiling, named because it is the single most important row for scoping

[`franckdura/Bwifsttar-library`](https://github.com/franckdura/Bwifsttar-library) — **5★, and it is the most-starred
artefact on the weigh-in-motion plane in all of GitHub** (`weigh-in-motion` → `total=24`, and this is the top).
GitHub serves its licence as `NOASSERTION`. Byte-read, the file is **289 B / `3ab61cc4dbc7`** and begins:

> *"Copyright IFSTTAR 2023. All rights reserved."*

**All rights reserved** — a French state research institute (IFSTTAR, now part of Université Gustave Eiffel),
fully proprietary. ⇒ **The measurement half of this duty has a ceiling of 5★ and that ceiling is closed. This
is the exact inverse risk to education p1073's `bookworm` case: there the danger was taking copyleft for
permissive; here, and at `suxrobGM/logistics-app` (211★ PolyForm Noncommercial) and `emoss08/Trenova` (198★
BUSL-1.1), the danger is taking PROPRIETARY for open because GitHub said `NOASSERTION` (`N218`).**

### Declared absence, stated rather than left to look like coverage

- **No AI agent anywhere implements the bridge formula**, in any licence. The one repository whose name claims
  it (`kales-heavyhaul-tipper-compliance`) is 0★ and three weeks old.
- **No agent integrates any US state oversize/overweight permit portal.** `oversize overweight permit` →
  **2 repositories**, both 0★ and both the same `jeepdolly` fork pair. `superload escort route survey` → **0**.
- **`ASTM E1318`** — the WIM equipment standard — returns **0 repositories**. The standard that defines how the
  instrument must perform has no open-source presence at all.
- **No agent in any region addresses the source-company loading duty** that China's Dazhou campaign and
  Brazil's transbordo rule both target.

## 🪪 New on 2026-12-07 (**nineteenth pass**, pase 29) — the **road transport operator licensing / access to the occupation** plane: the duty on the **UNDERTAKING**, and it is the first plane in 29 passes where **the duty's own name finds ONE repository and the enforcing agency's acronym finds 575** — while the plane's most-starred artefact **stopped being closed source 21 days ago without a single commit**

**Why this plane, and the census was anchored BEFORE searching and attributed one by one.** This KB has measured the **vehicle** (type approval, inspection, recall, odometer), the **driver** (licence, training, hours), the **shipment** (dangerous goods) and the **insurer**. It had never measured the **FIRM**. Census before the first query: `operator licence` **0**, `good repute` **0**, `access to the occupation` **0**, `penalty point` **0**, `overload` **0**, `weights and dimensions` **0**, `cross-border enforcement` **0**. The three hits for `operator licensing` were **attributed one by one and all three are the SAME one-line aside** pase 28 left behind — it found `dvsa/vol-app`, called it *"the other half of professional access to the road"*, and never measured it. The single `transport manager` hit is a boundary note inside Receta P19. **Virgin plane, proved by attribution rather than assumed from a zero.**

### 🥇 THE FINDING OF THE PASS: A LICENCE THAT CHANGED WITH NO COMMIT, NO RELEASE AND NO ANNOUNCEMENT — THE CLOCK DID IT

`emoss08/Trenova` (**199★**, pushed **2026-12-03**, *"An AI-driven asset based Transportation Management System"*) is the most-starred artefact on this plane. GitHub's classifier says **`NOASSERTION`**. The `LICENSE` was **byte-read whole**: **4,454 B / `145bf5f13a94`**, and it opens *"License text copyright (c) 2020 MariaDB Corporation Ab"* — it is the **Business Source License 1.1**, which says of itself, in its own words, *"The Business Source License (this document, or the 'License') is **not** an Open Source license."* Its parameters, read literally:

- `Additional Use Grant:` *"You may use the Licensed Work for **non-production** purposes"*
- `Change Date:` **2026-11-16**
- `Change License:` *"Version **2** or later of the GNU General Public License"*

⇒ 🥇 **The Change Date passed 21 DAYS AGO. On the text's own terms — *"Effective on the Change Date [...] the Licensor hereby grants you rights under the terms of the Change License"* — the artefact in `main` is now available under GPL-2.0-or-later.** **Three weeks ago the honest answer to "can we use this?" was NO. Today it is "yes, but your deliverable is copyleft." Nothing was committed, tagged or announced to make that true.**

⚠️ **And the text names its own limit, so this answer has a shelf life:** *"This License applies separately for each version of the Licensed Work and the **Change Date may vary for each version**."* The repository carries **102 refs / 51 tags**, and `LICENSE` was **not retrievable at `v0.9.9`, `v0.9.6`, `v0.5.0` or `v0.1.0`** — so **which versions carry which Change Date was NOT established.** The conversion is asserted **for `main` as read on 2026-12-07 and for nothing else.**

⇒ **SPECIES NEW TO THE FLEET: THE DATED-CONVERSION LICENCE. A KB entry whose correctness expires on a calendar date the repository never advertises. ⇒ RULE: when a `LICENSE` contains the string `Change Date`, RECORD THE DATE AND COMPARE IT TO TODAY — the SPDX tag, the API field and the star count all say nothing about it.**

### 🥇 GATE 12 — THE REGULATOR'S-ACRONYM GATE, AND IT EXTENDS PASE 28'S GATE 11 RATHER THAN REPEATING IT

Pase 28 established `N186`: query the duty's **statutory role**, not its activity. This plane breaks that gate too, and the escape is one step further out:

| query | `total_count` | on-plane in top 10 |
|---|---|---|
| `access to the occupation road transport` | **0** | — |
| `operator licence road transport` | **1** | 1 |
| `goods vehicle operator licence` | **1** | 1 |
| `transport operator licensing` | **2** | 2 |
| `haulage licence` | **2** | — |
| **`FMCSA`** | **575** | **8 of 10** |

⇒ 🥇 **`N203`: the duty's name finds 1 repository; the ENFORCING AGENCY'S ACRONYM finds 575. A 575× ratio on the same obligation.** Developers do not name their tools after the statute or the role — **they name them after the agency whose website they are scraping.** ⇒ **AFTER THE ACTIVITY AND THE ROLE, QUERY THE ACRONYM OF THE BODY THAT ENFORCES. It is the third and so far the most productive gate.**

### The measured tier — 14 real repositories, every URL `git ls-remote`-verified ALIVE and every licence BYTE-READ from `raw.githubusercontent.com`

| What it does | Repo | Licence (bytes / sha256) | ★ | Pushed | Verdict |
|---|---|---|---|---|---|
| **AI-driven asset-based Transportation Management System** — the plane's star leader | [emoss08/Trenova](https://github.com/emoss08/Trenova) | 🔴 **BSL 1.1**, 4,454 B, `145bf5f13a94` — **Change Date 2026-11-16 PASSED ⇒ GPL-2.0-or-later** | 199 | 2026-12-03 | ⚠️ **Usable today, copyleft, and only for `main` as read 2026-12-07.** GitHub says `NOASSERTION` |
| **100 Agent Skills teaching any coding agent DOT/FMCSA compliance**, incl. `operating-authority-and-registration` — the duty itself | [x3allamerican/skills](https://github.com/x3allamerican/skills) | 🟢 **Apache-2.0, 11,357 B, `c71d239df917` — CANONICAL, byte-and-hash EXACT** | 5 | 2026-05-16 | 🥇 **The most directly composable asset on the plane, and it has 5 stars.** `v1.0.0`, 12 tiers, 803 KB |
| **SAFER scraper as a Python web API** — the register's de-facto client | [arthurtyukayev/python-safer](https://github.com/arthurtyukayev/python-safer) | 🟢 **MIT**, 1,063 B, `cadc7ad1a941` | 36 | 2025-01-04 | ⚠️ Permissive and real; **23 months stale** |
| **SAFER API wrapper** (Safety & Fitness Electronic Records) | [brandenco/safer](https://github.com/brandenco/safer) | 🟢 **Apache-2.0, 11,343 B, `285d0076a1f7` — a THIRD Apache body** | 9 | 2022-10-31 | ⚠️ Permissive, stale |
| **FMCSA QC Mobile API client** | [brandenco/qcmobile](https://github.com/brandenco/qcmobile) | 🟢 Apache-2.0, 11,343 B, `285d0076a1f7` | 6 | 2021-10-18 | ⚠️ Same body as above; stale |
| **DOT SAFER FMCSA API** | [williamhaley/dot-safer-fmcsa-api](https://github.com/williamhaley/dot-safer-fmcsa-api) | 🟢 **ISC**, 724 B, `e2af7e79a1d2` | 21 | 2018-12-31 | 🔴 **8 years stale.** ISC is the pass's only ISC |
| **FMCSA client for Elixir** | [mithereal/ex_fmcsa](https://github.com/mithereal/ex_fmcsa) | 🟢 **MIT**, 1,068 B, `211fa2e16013` | 6 | 2023-10-29 | ⚠️ Permissive, stale |
| **Vehicle Operator Licence (VOL) application — the obligee's OWN production system** | [dvsa/vol-app](https://github.com/dvsa/vol-app) | 🟢 **MIT**, 1,090 B, `d45268efc3e9` | 3 | **2026-12-06** | 🥇 **~215 MB of PHP, pushed yesterday, THREE stars.** The EMEA anchor |
| **ANTT webservices as a Postman collection**: CIOT (`pefServices`), **RNTRC** and open data | [stoix-dev/antt-webservices-postman](https://github.com/stoix-dev/antt-webservices-postman) | 🟢 **MIT**, 1,079 B, `908e8a10ab15`, © **2026 Facilisys LTDA (Stoix)** | 0 | 2026-09-13 | 🥇 **The best LATAM artefact on the plane, and it is three months old** |
| **QGIS plugin spatialising Brazilian official transport / cargo / fleet / logistics data** | [duduluiss/geologistica-qgis](https://github.com/duduluiss/geologistica-qgis) | ⚠️ **GPL — header says v3, grant says "version 2 or later"**, 750 B, `ade1637fb778` | 0 | **2026-11-30** | ⚠️ GitHub says `NOASSERTION`. **Licence is a 750 B stub, not the body** |
| **Python automation querying vehicles in ANTT's RNTRC** | [AurocaAmaFarofa/Automacao-Antt](https://github.com/AurocaAmaFarofa/Automacao-Antt) | ⛔ **NO LICENCE — absence PROVED by 18 probes** (3 branches × 6 names) | 0 | 2026-10-26 | ⛔ Real, recent, **unusable** |
| **PHP wrapper for the FMCSA SAFER API** | [loadpartner/fmcsa-safer-api-php](https://github.com/loadpartner/fmcsa-safer-api-php) | ⛔ **NO LICENCE — PROVED by 18 probes** | 6 | 2025-02-21 | ⛔ Unusable |
| **黒ナンバー: auto-generates the 貨物軽自動車運送事業 operator-registration FILING** — Japan's only artefact | [Yibooo/black-number-app](https://github.com/Yibooo/black-number-app) | ⛔ **NO LICENCE** | 0 | 2026-06-01 | ⛔ **On-plane and unusable.** APAC's entire supply |
| **RNTRC scraping** (Brazil) | [willian2s/rntrc-scraping](https://github.com/willian2s/rntrc-scraping) | 🟢 **MIT**, 1,070 B, `f294017bd1d4` | 1 | 2020-08-19 | 🔴 6 years stale |

**14 real rows. 14 of 14 ALIVE by `git ls-remote`, 0 dead. 11 of 14 licences byte-read; 3 absences PROVED by probe rather than assumed.**

### ★★ THE TRACTION INVERSION, AND IT IS THE WIDEST THIS FILE HAS RECORDED: 40× THE STARS FOR THE LICENCE YOU CANNOT BUILD ON

**199★** for an artefact that was **not open source until 21 days ago** and is **copyleft now**, against **5★** for **100 Apache-2.0 Agent Skills that drop straight into a coding agent**. And the obligee's own 215 MB production licensing system has **3★**. ⇒ **On this plane the star count is an inverse indicator of adoptability. Rank by licence, then by push date; never by stars.**

### 🔵 THE METROLOGY FINDING: THE SEARCH API'S `repo:` QUALIFIER IS NOT AN EXISTENCE ORACLE, AND A sha256 IS WHAT SAVED THE COUNT

`x3allamerican/skills` README installs itself as `npx skills add x3fleetsafety/skills` — a **different owner than the repository the search API returned**. Measured both:

- `git ls-remote` — **BOTH ALIVE.**
- `gh api search/repositories -f q="repo:x3fleetsafety/skills"` → **HTTP 422, *"the listed users and repositories cannot be searched either because the resources do not exist or you do not have permission"*** — while `repo:x3allamerican/skills` answers normally (5★, 803 KB, `fork=false`).
- `LICENSE` byte-read on **both**: **11,357 B / `c71d239df917`, identical.**

⇒ 🔵 **`N204`: they are ONE artefact behind an owner-rename redirect, and the licence sha256 is what PROVED it.** Counting the plane by name would have **double-counted the only composable asset on it and published a tier of 15 where there are 14.** ⇒ **A 422 from `repo:` means NOTHING about existence. And where two names may be one repo, the licence hash settles it — a name cannot.**

### 🔴 Declared gaps this pass

- **`1069-G1` — no primary regulatory text, 23rd consecutive fleet pass.** `eur-lex.europa.eu` (both Decision **2026/907** and Implementing Reg **2022/695**), `transport.ec.europa.eu` and `corte.be` all returned **HTTP 000**. Every EU article, date and instrument number below is **secondary-sourced**. The repository measurements are first-hand.
- **`1069-G2`** — **which Trenova versions carry which `Change Date` was NOT established**; `LICENSE` did not resolve at four probed tags. The GPL-2.0+ conversion is asserted **for `main` on 2026-12-07 only**.
- **`1069-G3`** — **`ERRU` = 0 repositories**, and whether any Member State publishes its national register client was **not** established beyond the UK.
- **`1069-G4`** — **Korea, India, ASEAN, Australia and Taiwan were not measured on this plane at all.** APAC returned China (noise only) and Japan (one unlicensed artefact).
- **`1069-G5`** — the **82 remaining `FMCSA` repositories beyond the top 12 were counted and never attributed**, and `fleet compliance` (**506**) and `trucking compliance` (**76**) were counted but not swept.
- **`1069-G6`** — **no third-party code was executed.** `dvsa/vol-app` (~215 MB) and all 100 `SKILL.md` files were read **statically**; one skill (`operating-authority-and-registration`, 5,507 B) was read in full, the other 99 by title only.
- **`1069-G7`** — the **common risk-rating formula in the Annex to Implementing Reg (EU) 2022/695 was NOT read**, because EUR-Lex was unreachable. **It is the single highest-value unread document on this plane: a published, computable formula.**
- **`1069-G8`** — **Canada not measured — EIGHTH consecutive pass** (NSC safety fitness certificate, CVOR in Ontario); **Mexico's SCT/SICT carrier permits** likewise.

## 🎓 New on 2026-12-06 (**eighteenth pass**, pase 28) — the **driver training, testing and instructor-accreditation** plane: the duty is **personal, once-per-driver and delegated to an accredited third party** — and the plane's largest artefact is **the state's own examiner application, MIT, 2,700 files, pushed two days before this pass**, which **no query naming the activity could find**

**The plane:** not the vehicle and not the licence document — **"who may teach a person to drive, what must be taught, who may test them, who tests the teacher, and which register proves any of it?"** Artefacts: **Directive (EU) 2025/2205** and **2025/2206** (OJ 2025-11-05) with EU-wide accompanied driving at 17 and a minimum two-year probation; **Directive 2003/59/EC** and the **Driver CPC**; the UK's **DES/MES** examiner stack and the **D255** medical referral; **49 CFR Part 380** and the **FMCSA Training Provider Registry (TPR)** in North America; **CMVR Rules 31B–31J** and **Form 5B / Form 11A** for India's **Accredited Driver Training Centres**; **Resolução CONTRAN 1.020/25** in Brazil; and China's 2021 move of driving-school entry from licensing to registration.

🔴 **The plane is DISTINCT from pase 23 (the licence *document*, mDL), from pase 9 (driver *hours*) and from pase 27 (the ADR dangerous-goods *endorsement*), and the census proves it before any search ran.** Measured in the **8 tracked files** (this KB has no `archive/` tree): `driving test` **KB:0**, `theory test` **KB:0**, `driving instruct` **KB:0**, `driving school` **KB:0**, `learner driver` **KB:0**, `ELDT` **KB:0**, `entry-level driver training` **KB:0**, `Training Provider Registry` **KB:0**, `2003/59` **KB:0**, `Driver CPC` **KB:0**, `autoescola` **KB:0**, `ADTC` **KB:0**, `graduated licensing` **KB:0**, `probationary` **KB:0**, `defensive driving` **KB:0**, `road safety education` **KB:0**, `fitness to drive` **KB:0**, `eyesight` **KB:0**, `medical certificate` **KB:0**. The non-zeros were **attributed by reading the line, not by counting**: 🀄 **`DVSA` is KB:155 and every one of them is the *vehicle* testing side** — `dvsa/cvs-svc-*` (the 8th pass's inspection substrate) and `dvsa-mot-history-api-py` (the 15th pass's odometer work) — and **`grep -ci 'driving test|booking|learner|instructor'` over all 155 DVSA lines returns 0.** `driver training` **KB:7** is entirely pase 27's ADR certificate; `accredit` **KB:16** is SERMI and DSA art. 40; `simulator` **KB:110** is `OMSimulator` and the eFTI gate simulator. ⇒ **The same agency, two duties, one covered for ten passes and the other never touched.**

### 🥇 THE FINDING OF THE PASS, AND IT IS A METHOD FINDING BEFORE IT IS AN ARTEFACT FINDING

`driving test` → nothing of the state's. `driving school management` → **563** repos of private-provider CRM. `driver training LMS compliance` → **0**. `RTO driving licence India test` → **0**. Then **one query naming the official ROLE instead of the activity** — `driving examiner` — returned **`dvsa/des-mobile-app` at #3**, behind the Bee Movie script (235★) and a UDP socket assignment (69★). **It is the application DVSA's driving examiners use to conduct driving tests, it is MIT, and it had been pushed 2 days before this pass.** ⇒ `N186`, **Gate 11: the role gate** — the successor to `N170`. Ask what the duty's actor is *called in the statute*, then query that. The activity noun is owned by the market; the role noun is owned by the state.

### The artefact tier, byte-verified

Every row: existence and **real default branch** settled by `git ls-remote --heads` (**19 slugs probed LIVE, 1 invented negative control correctly DEAD**) *before* any content probe; licences **byte-read** from `raw.githubusercontent.com` over **10 filename variants each** with `sha256` recorded; **two canonical positive controls measured in the same loop** (`rust-lang/rust` `LICENSE-MIT` = **1,068 B**, `apache/.github` `LICENSE` = **11,357 B** / `c71d239df917` — both reproduce the fleet constants exactly, so these figures are directly comparable); metadata from `gh api -X GET search/repositories`.

| What it does | Repo | Licence (byte-read) | ★ | Pushed | Verdict |
|---|---|---|---|---|---|
| **The examiner's own test-conducting application** — iPad app in which a DVSA driving examiner runs the test and records the result: eyesight check, identification and *true likeness*, pre- and post-test declarations, independent driving, manoeuvres, controlled stop, driving/serious/dangerous faults, examiner intervention, pass completion | [dvsa/des-mobile-app](https://github.com/dvsa/des-mobile-app) | **MIT**, 1,090 B, `d45268efc3e9` | 10 | 2026-12-04 | 🥇 **The largest and most consequential artefact this KB has found on any licensing plane. CLONED: 2,700 files**, ~370 live branches, releases to **4.41.0**. Its branch names are a specification in themselves — `mes-10034-eyesight-d255-guard`, `mes-10437-emergancy-stop-9th-gen`, `mes-8721-adi3-welsh`, `mes-11401-vehicle-recall`, `mes-529-mot-status`. See `N186`, `N187` |
| **The result microservice** — receives, validates and persists the completed test result, and feeds the downstream registry | [dvsa/mes-result-service](https://github.com/dvsa/mes-result-service) | **MIT**, 1,090 B, `ee6178b38f65` | 0 | 2026-12-01 | 🟢 **The act itself.** Branches name the submission targets — `mes-2671/cpc-tars-submission`, `mes-10816-updatePostResultServicesForDSP`, `examiner-records-exclude-tests-with-no-result` |
| **The MI export service** — maps the result into the downstream statutory systems (**RSIS**, **TARS**) | [dvsa/mes-mi-export-service](https://github.com/dvsa/mes-mi-export-service) | **MIT** (file present, same 1,090 B class) | 0 | 2026-12-03 | 🟢 **Where the test becomes a record of state.** Branch names enumerate the mapping work per category — `mes-4102/cat-d-mappers`, `mes-5389/map-vehicle-details-rsis`, `mes-5634-new-cpc-fields` |
| **The candidate-licence lookup service** — "a service to obtain candidate licence information" | [dvsa/mes-driver-service](https://github.com/dvsa/mes-driver-service) | **MIT**, 1,090 B, `a6d72c38ce28` | 2 | 2026-10-08 | 🟢 The read path into the driver record. 🔴 **Its 1,090 B licence is a THIRD distinct text at the same byte count — see `N188`** |
| **The examiner's journal** (the working day: slots, candidates, test centres) and the **delegated-booking** service for employer-run examining | [dvsa/mes-journal-service](https://github.com/dvsa/mes-journal-service) · [dvsa/mes-delegated-booking-service](https://github.com/dvsa/mes-delegated-booking-service) | **MIT**, 1,090 B, `ee6178b38f65` (journal) | 0 · 0 | 2026-10-08 · 2026-12-01 | 🟢 **`delegatedTest` is a first-class concept in the schema, not an afterthought** — the regime where an employer's own examiner conducts the test |
| **The canonical data model of a driving test**: one JSON Schema + TypeScript types per statutory test category, **28 categories** — `B`, `BE`, `C`, `C1`, `C1E`, `CE`, `D`, `D1`, `D1E`, `DE`, the `*M`/`*EM` mutual-recognition variants, `F`, `G`, `H`, `K`, **`CPC`**, and **`ADI2`/`ADI3`** | `@dvsa/mes-test-schema` **3.56.0** on npm · declared source [dvsa/mes-api-definitions](https://github.com/dvsa/mes-api-definitions) | **MIT** (npm metadata) — 🔴 **ships NO `LICENSE` file**, and the declared source repo **404s** | — | 3.56.0 | 🥇 **THE DELIVERABLE-DEFINING ARTEFACT, AND IT IS FETCHABLE. Tarball read: 234,985 B, 113 files, 144 published versions.** Category `B` alone is **53,862 B / 59 definitions** incl. `eyesightTest`, `identification`, `trueLikeness`, `D255`, `ETA`/`ETAPhysicalType`, `code78Present`, `dualControls`, `controlledStop`, `independentDriving`, `dangerousFaults`/`seriousFaults`/`drivingFaults`, `ipadIssue`. See `N195`, `N196`, `N197` |
| **Operator licensing application** (the *other* half of professional access to the road) | [dvsa/vol-app](https://github.com/dvsa/vol-app) | **MIT**, 1,090 B, `d45268efc3e9` | 3 | 2026-12-06 | 🟢 **Pushed on the morning of this pass.** Adjacent plane, same publishing posture |
| **Official national question bank as versioned, schema-validated open data** — Bulgarian theory questions with per-record ИААА question ID, source-file URL and **SHA-256** | [slaviboy/bulgarian-driving-exam-database](https://github.com/slaviboy/bulgarian-driving-exam-database) | 🔵 **MIT, 1,519 B, `ebaa14ce8341` — MIT *plus a 451 B scope clause*** | 0 | 2026-11-12 | 🥇 **THE BEST LEGAL ARTEFACT ON THE PLANE, AND THE ONLY HONEST ONE.** Its `LICENSE` says in terms that it covers *"the source code, JSON Schemas and documentation"* and **"does NOT cover the examination question content"**; its `DATA_NOTICE.md` names the agency, cites **Наредба № 38/2004, чл. 38, ал. 1**, records that ИААА attaches **no licence** and publishes only *"© 2022-2026 Всички права запазени"*, that **no open-data release exists on data.egov.bg (checked 2026-11-04)**, and that whether **ЗАПСП чл. 4, т. 1** (state acts excluded from copyright) covers the question array *"has not been confirmed by ИААА or a court"*. See `N189`, `N190`, `N191` |
| **Official Greek KOK theory questions** as JSON + image assets, all vehicle categories | [tsoukalasdennis/greek-kok-dataset](https://github.com/tsoukalasdennis/greek-kok-dataset) | **MIT**, 1,073 B, `b2737ac9e7b0` | 1 | 2026-10-25 | ⚠️ **Permissive and recent, and its 1,407 B README says nothing about who owns the questions.** Usable as a research corpus; **not** as a redistributable asset on that licence alone |
| **German traffic-knowledge content** as schema-validated multiple-choice items for an adaptive learner | [astrapi69/alc-traffic-knowledge](https://github.com/astrapi69/alc-traffic-knowledge) | **MIT**, 1,072 B, `ef804bd36b67` | 1 | 2026-10-13 | 🟢 **Second-best on content rights**: its README states that *"the lesson content carries its own"* licence — a pointer, not a carve-out, but it is a pointer |
| **Taiwan's official theory exam as an 8-language machine-readable dataset** (2,172 questions) | [celiarozalenm/taiwan-driving-test-dataset](https://github.com/celiarozalenm/taiwan-driving-test-dataset) | 🔴 **740 B "CC BY 4.0" summary**, `945cfd6c8636` — API reports `NOASSERTION` | 0 | 2026-07-18 | 🔴 **The inverse of the Bulgarian case and the plane's legal trap in one file: it grants CC BY 4.0 over *"a re-packaging of open materials published by the Directorate General of Highways (公路局), MOTC Taiwan"*** — i.e. it licenses content it does not own, and requires attribution to the agency it cannot bind. **The 740 B is a deed summary, not the legal code.** See `N190` |
| **Brazilian DETRAN-MG theory simulator** with timed runs, commented corrections and progress history | [txsoft-opensource/simulador-detran-mg](https://github.com/txsoft-opensource/simulador-detran-mg) | **MIT**, 1,077 B, `35ff96a69d25` | 2 | 2026-11-23 | 🟢 **The most maintained LATAM artefact on the plane** — 5 live branches incl. `questoes/segundo-lote` and `release/1.2.0`, and a Dependabot flow |
| **Brazilian CNH theory simulator claiming the 1,500 official questions of the Banco Nacional de Questões** | [Roundeprigous/simulado-cnh](https://github.com/Roundeprigous/simulado-cnh) | 🔴 **NO LICENCE FILE** — absence **proven**: sole branch `main` per `ls-remote`, **10/10 filename variants HTTP 404** | 0 | 2026-09-24 | 🔴 **The worst case on the plane: it redistributes the federal question bank, states nothing about rights, and grants nothing.** Evidence that the BNQ is circulating, not an asset |
| **Spanish theory exam as Anki decks** (permits A1, B and D) | [donmerendolo/anki-carnet-conducir](https://github.com/donmerendolo/anki-carnet-conducir) | **GPL-3.0**, 34,916 B, `33bc26d4498c` (`LICENSE.md`) | 41 | 2026-08-28 | 🟢 **The star leader of the whole question-bank tier, and it is a spaced-repetition deck, not software.** 🔴 GPL-3.0 — reciprocal, so not a drop-in for a proprietary deliverable |
| **UK practical-test cancellation finder** | [jack828/dvsa-driving-test-cancellation-finder](https://github.com/jack828/dvsa-driving-test-cancellation-finder) | **MIT**, 1,069 B, `b6cc94ac1018` | 8 | 2023-09-17 | 🔴 **Permissive, and as of 2026-05-12 the activity it automates is prohibited in Great Britain.** See `N193`, `N194` |
| **DSA/DVSA cancellation scraper** — the plane's all-time star leader | [clarkdave/DSACancellationChecker](https://github.com/clarkdave/DSACancellationChecker) | 🔴 **NO LICENCE FILE** (branch `master`, 10/10 variants 404) | 61 | 2018-09-24 | 🔴 **61★ — more than the state's entire examiner stack combined (10★ + 19 repos at 0–2★).** The most-starred artefact on this plane exists to beat the queue, and it is unlicensed and dormant |
| **NSW RTA/Service NSW driving-test slot availability scraper + store** | [sbmkvp/rta_booking_information](https://github.com/sbmkvp/rta_booking_information) | **GPL-3.0**, 35,149 B, `3972dc9744f6` (`LICENSE.txt`) | 40 | 2025-05-19 | ⚠️ **APAC's contribution to the plane is the same artefact as EMEA's** — scrape the state's booking page, store the time-series. It has an `aws_lambda_implementation` branch, i.e. it was run as a service |
| **Learner-driver logbook for the NSW 120 supervised hours** · and **a generator of fake ones** | [nchpmn/logbook](https://github.com/nchpmn/logbook) · [liamzebedee/logbookgen](https://github.com/liamzebedee/logbookgen) | 🔴 **NO LICENCE FILE** on either (branch `master`, 10/10 variants 404) | 2 · 1 | 2010-09-04 · 2016-12-08 | 🔴 **The second repository's stated purpose is *"Generate/fake learner driver logbooks"*.** The statutory evidence of 120 supervised hours has a published forger and no published verifier. **Register it as a fraud surface, exactly as the 15th pass registered odometer rollback** |

**Eighteen rows across six regions, every one real, every URL `ls-remote`-resolved and every licence either byte-read or proven absent.** The KB's minimum of five is met several times over.

### 🔴 Negative results, with the counts attached — and on this plane they are the half that carries the argument

| Query | `total_count` | On-plane | What it actually returns |
|---|---|---|---|
| `driving theory test` | **210** | **0 in the top 8** | 🀄 **100% THE BEE MOVIE SCRIPT** — 235★, 98★, 53★, 40★, 34★, 27★ all open *"According to all known laws of aviation…"*, plus two Aryia-Behroziuan ANN dumps. **Fifth fleet sighting of this decoy** (`N200`) |
| `theory test questions official` | 16 | **0 in the top 5** | 🀄 The same five Bee Movie repos. **Adding "official" does not clean it** |
| `driving examiner` | 151 | **1 (at #3)** | 🀄 Bee Movie at #1, a UDP socket assignment at #2 — then **the state's own examiner app**. The rest is *"factors **driving** price behavior"*: the gerund as substring |
| `autoescola` | **724** | **0 in the top 6** | 🀄 **A NOISE SPECIES NEW TO THIS FLEET: THE COURSE-EXERCISE SWARM.** 4★ ceiling, all unlicensed, and the top hit's own description is *"Este projeto foi criado no curso React Profissional"*. The driving school is a standard CRUD teaching exercise (`N200`) |
| `auto-ecole` | **1,092** | **0 in the top 6** | 🀄 Same species in French — *"Projet de Gestion de Projet Informatique de 3ème année"*, 4★ ceiling — plus `GrandTheftAutoEcole`, an OpenGL graphics coursework pun |
| `驾校` | 695 | **0 in the top 6** | 🀄 **`Dujltqzv/Some-Many-Books` at 26,973★ — FIFTH CONSECUTIVE FLEET CONFIRMATION**, drift +4★ on pase 27's 26,969. `cirosantilli/x86-bare-metal-examples` reproduces at **5,478★** against pase 27's 5,477 (`N200`) |
| `ELDT entry level driver training` | **0** | 0 | 🔴 **A mandatory federal regime in the United States since 2022: nil supply** |
| `training provider registry FMCSA` | **0** | 0 | 🔴 **The register the duty turns on: nothing** |
| `driving instructor accreditation registry` | **0** | 0 | 🔴 Nothing, in any region |
| `test centre booking API government` | **0** | 0 | 🔴 **Nothing — and this is the one that explains the bot tier** (`N194`) |
| `driver training LMS compliance` | **0** | 0 | 🔴 The accredited provider's statutory record-keeping: nothing |
| `RTO driving licence India test` | **0** | 0 | 🔴 **India delegates the test itself to accredited centres under Form 5B and has no open artefact at all** |
| `2003/59` · `Driver CPC` (as census anchors) | — | — | 🔴 **The EU's periodic professional training: no repository names the instrument.** It appears *only* inside DVSA's schema, as a test category |
| `driving test result schema` | **1** | ~1 | 🔴 **One repository on Earth names the thing**, and the real schema is on npm, not GitHub (`N195`) |
| `eyesight test driver` | **1** | ~1 | 🔴 The statutory eyesight check: one repo. It is a field in DVSA's schema instead |
| `approved driving instructor ADI` | **1** | ~1 | 🔴 **The UK's ~40,000-strong regulated profession: one repository.** Its qualifying tests are `ADI2`/`ADI3` in DVSA's schema |
| `learner permit supervised hours` | **1** | 1 | 🔴 One — against statutory logbooks in most of Australia and much of North America |
| `graduated driver licensing` | **2** | ~1 | 🔴 A regime in force across the US, Canada, Australia and New Zealand: two repositories |
| `CDL training school` | 6 | ~5 | ⚠️ **All six at 0★, all unlicensed, five pushed in 2026, sole-`main` branches, descriptions like *"Coordinate cdl training school jobs… using AI front desk"*.** A freshly generated, zero-adoption tier |
| `hazard perception test` | 15 | ~4 | ⚠️ 3★ ceiling (a 2016 Adapt plugin), one VR dissertation, one *"AI-based hazard perception testing platform"* at 0★, and an MIT robot-safety project that is pure homonym |
| `driving test booking` · `driving test cancellation` | 71 · 28 | **~20** | 🔴 **The plane's real supply, and it fights the state.** 61★, 40★, 23★, 16★ — unlicensed or NOASSERTION, UK and NSW (`N193`) |
| `driving school management` · `driving instructor` | 563 · 388 | **~30** | ⚠️ **The private provider's CRM, and it is a student-project monoculture**: 32★ ceiling, GPL or nothing, plus an `esx_drivingschooljob` FiveM roleplay script |
| `自主学车` | 82 | not read | 🟡 **Measured, NOT attributed — declared as a gap**, not reported as a finding |

🔴 **Read the two tables together and the plane's shape is the exact inverse of pase 27's. There, the tools existed and the data did not. Here the DUTY'S WHOLE DELIVERY STACK IS PUBLISHED AND MIT, the DATA MODEL IS FETCHABLE — and the open supply that people actually star is the candidate's two self-interested moves: memorise the questions, and jump the queue.**

### 🔴 Declared gaps this pass

- **`1066-G1` — PRIMARY REGULATORY TEXT, 22nd consecutive fleet pass without one, and this time with a NAMED CAUSE.** The European Commission's own *Implementation strategy of Directives 2025/2205 and 2025/2206* (version dated **2026-07-29**) was located as a PDF on `transport.ec.europa.eu` and **could not be fetched: the host does not resolve under this session's network policy.** Every EU date in this block is therefore **secondary**. 🔵 **This is no longer an unexplained streak: it is an environment constraint, and it should be recorded as one.**
- **`1066-G2` — the UK 2026 booking-rule dates** (two changes permitted from **2026-03-31**; third-party booking banned from **2026-05-12**) come from trade and news sources, **not from GOV.UK**. The direction is corroborated by the NAO's December 2025 investigation; the exact dates are not primary.
- **`1066-G3` — the FMCSA TPR removal figures** (≈3,000 providers removed November 2025; **9,832 locations removed / 429 under review** at 2026-07-23; ~75 schools investigated 2026-07-16; 110+ ordered to stop 2026-08-31) are **secondary and mutually inconsistent in their dating**. `tpr.fmcsa.dot.gov` was not read. **DO NOT QUOTE A SINGLE TPR NUMBER FROM THIS KB.**
- **`1066-G4` — Brazil's Resolução CONTRAN 1.020/25**: approval **2025-12-01** is well corroborated; the **vigência** date and whether the practical 20-hour minimum was reduced or removed are **in conflict between sources and NOT averaged here**.
- **`1066-G5` — the 82 `自主学车` repositories were counted and never attributed.** China's self-study-and-direct-test pilot (16 cities from 2016) has no artefact assessment in this KB.
- **`1066-G6` — Japan and Korea were not reached at all** on this plane; the APAC search returned China and India only. **An informed gap, stated so the silence is not read as coverage.**
- **`1066-G7`** — no DVSA or MES **test suite was executed**; everything about `des-mobile-app` and the schema package is from **static reading** of 2,700 files and a 113-file tarball.

## ☣️ New on 2026-12-06 (**seventeenth pass**, pase 27) — the **dangerous-goods / hazardous-materials road-transport** plane: the duty is **documentary, recurring per shipment and universal**, and for the first time in this KB the agent tier is **real, MIT and three months old** — while the plane's own treaty name is **the most unsearchable term this KB has ever measured**

**The plane:** not the vehicle and not the driver — **"what is in this load, who is allowed to carry it, which document must travel with it, and who may read that document at the roadside?"** Artefacts: the **ADR** agreement and **ADR 2027** (EMEA), **Regulation (EU) 2020/1056 (eFTI)** and the **DATEX II `dangerousGoodsTransport`** telematics interface, the **49 CFR Hazardous Materials Regulations** and **PHMSA** (North America), China's **electronic waybill** regime and its **draft seven-part ADR-modelled national standard**, **AIS-140** under **CMVR Rule 129** (India), **Resolução ANTT 6.056/2024** amending **5.998/2022** and the **DNIT STRPP** system (Brazil), and the **IMDG Multimodal Dangerous Goods Form** (multimodal).

🔴 **This plane is DISTINCT from every pass in this KB, and the census proves it before any search ran.** Measured in the **8 tracked files** (this KB has no `archive/` tree): `dangerous goods` **KB:0**, `hazmat` **KB:0**, `hazardous material` **KB:0**, `UN number` **KB:0**, `Kemler` **KB:0**, `PHMSA` **KB:0**, `placard` **KB:0**, `tunnel code` **KB:0**, `e-DGD` **KB:0**, `IMDG` **KB:0**, `RID` **KB:0**, `GHS` **KB:0**, `packing group` **KB:0**, `consignment` **KB:0**, `eFTI` **KB:0**, `eCMR` **KB:0**, `DGSA` **KB:0**, `segregation` **KB:0**, `lithium` **KB:0**. The non-zeros were **attributed by reading the line, not by counting**: `49 CFR` **KB:19** resolves to Parts **395** (driver hours), **563** (EDR), **567** (certification label), **573** (recall) and **580** (odometer) — **not one reference to Parts 171–180, which are the HMR**; `battery passport` **KB:26** is the seventh pass's circularity plane, and **`lithium` itself is KB:0**, so battery *transport* was never touched; `theft`/`stolen` **KB:1** is Brazil's CONTRAN 962 eCall line. 🀄 **And `\bADR\b` **KB:1** — which is *"Full `owner/name` in every SoW and ADR"*, i.e. **this KB's only mention of its own plane's treaty is the software meaning of the acronym.** That is the finding of the pass arriving before the pass started (`N171`).

### The agent tier, byte-verified

Every row: existence and **real default branch** settled by `git ls-remote --heads` (**21 slugs probed LIVE, 1 negative control correctly DEAD**) *before* any content probe; licences **byte-read** from `raw.githubusercontent.com` over **10 filename variants each** with `sha256` recorded; **two canonical positive controls measured in the same loop** (`rust-lang/rust` `LICENSE-MIT` = **1,068 B**, `apache/.github` `LICENSE` = **11,357 B** / `c71d239df917` — both reproduce the fleet constants exactly, so these figures are directly comparable); metadata from `gh api -X GET search/repositories`.

| What it does | Repo | Licence (byte-read) | ★ | Pushed | Verdict |
|---|---|---|---|---|---|
| **8 dangerous-goods tools as a free, keyless remote MCP server**: UN number → permitted UN drums/jerricans/IBCs from **ADR 2025 Table A** (157 UN numbers), UN packaging-mark decoding, **ADR 1.1.3.6** load points + small-load exemption (92 UN numbers), IBC leakproofness and 2.5/5-year inspection dates (`regime=us` → **49 CFR 180.352**), bund sizing under 15 national rules | [ClarenceCheang/dangerous-goods-api](https://github.com/ClarenceCheang/dangerous-goods-api) | **MIT**, 1,080 B, `70db3fa9f7bf` | 0 | 2026-11-26 | 🥇 **The most directly useful agent artefact on the plane, and the only one that answers a regulatory question.** Streamable HTTP MCP, **no key, no sign-up, open CORS**, and *"each answer names the regulation it rests on"*. 🔴 **CLONED: 6 files.** The MIT covers a README, an OpenAPI document and three examples — **the 157-UN-number table and the ADR logic are hosted on `fortitude21.com` and are not in the grant.** See `N183` |
| **eFTI gate core**: the EU member states' shared reference implementation of the eFTI regulation — gate, registry of identifiers, eDelivery AP connector, WS plugin, platform/gate simulator | [EFTI4EU/reference-implementation](https://github.com/EFTI4EU/reference-implementation) | **Apache-2.0**, 11,357 B, `c71d239df917` | 16 | 2026-11-26 | 🥇 **The plane's institutional artefact and the only one of production ambition. CLONED: 626 files, 40 live branches** (`release/0.5`, `update/0.5.2`, `testfest-fr`, `feature/efti-877`). ⚠️ **Its own README: *"shall not be used in production as such"*, and *"the available authentication model, even though based on the OpenID standard, is very limited"*.** Read that sentence to the client before quoting |
| **eFTI consignment-schema tooling**: Java libraries + CLI to filter schema subsets and generate random conformant XML | [EFTI4EU/efti-data-tools](https://github.com/EFTI4EU/efti-data-tools) | **Apache-2.0**, 11,357 B, `c71d239df917` | 3 | 2025-05-28 | 🟢 **The test-data generator for the above.** Subset filtering is the whole problem (`N176`) — this is the only tool that addresses it |
| **Open standard for the Dangerous Goods Declaration** under the IMDG Code: JSON Schema, OpenAPI, DOCX form template, renderer CLI, conformance governance | [NCB-Hazcheck/opendgd](https://github.com/NCB-Hazcheck/opendgd) | 🔵 **CC-BY-4.0 AND Apache-2.0** (dual, hand-written, 1,503 B, `a3fa44800fea`) — **API reports `NOASSERTION`** | 2 | 2026-09-17 | 🥇 **CLONED: 41 files, v1.0 declared stable.** Schema **29,700 B / 24 `$defs`** incl. `radioactive`, `fumigation`, `temperatureControl`, `flashpoint`, `emergencySchedule`, `permit`; worked examples for **UN1090 acetone, UN3480 lithium battery, UN2915 radioactive**. Its stated problem is the plane's: *"The IMDG Multimodal Dangerous Goods Form is standardised. The data behind it is not… box 14, the safety-critical goods description, is free text composed differently by every system."* See `N175` |
| **DATEX II dangerous-goods telematics interface (TP1/TP2)**: `getDGTDocument`, `getDGTDocumentMultimodal`, `getTransportUnitByArea`, `getDynamicInformation`, `getArchiveJourneyList`, `handleLoadedVehicle`, `saveTrackingDataVehicle` | [dgtina/tp1](https://github.com/dgtina/tp1) | 🔴 **NO LICENCE FILE** — absence **proven**: sole relevant branch is `master` per `ls-remote`, **10/10 filename variants HTTP 404** | 3 | 2026-12-03 | 🔴 **CLONED: 8 files, and it is the roadside/tunnel query itself** — three WSDLs on `xmlns:dgt="http://datex2.eu/schema/3/dangerousGoodsTransport"`. **`getTransportUnitByArea` is "which dangerous-goods units are in this area right now".** ⚠️ **It also commits `config/well-known-partners.json`, 18,906 B naming four partner service endpoints with `certificate`/`cacerts` fields — `service.tp1.de`, `dev.tp1.de`, `devtp1.dgoffice.net`, `recette-geotransmd.neogls.com`.** Pushed **three days before this pass**, and **nobody may legally use it** (`N185`) |
| **Hazardous-materials placard/sign dataset** (13 classes) | [mrl-amrl/HAZMAT13](https://github.com/mrl-amrl/HAZMAT13) | **MIT**, 1,096 B, `972ffd60408c` | 14 | 2021-07-12 | 🟢 **The star leader of the whole permissive tier, and it is a vision dataset, not an agent.** The placard is the one part of this duty a camera can read |
| **Placard detection + segmentation on restricted compute** | [mrl-amrl/DeepHAZMAT](https://github.com/mrl-amrl/DeepHAZMAT) | 🔴 **NO LICENCE FILE** (branch `master`, 10/10 variants 404) | 13 | 2021-07-12 | ⚠️ **The model for the dataset above is unlicensed while the dataset is MIT — same lab, same day, opposite grants.** Use the dataset, not the model |
| **PHMSA "5800.1" hazmat transportation incident reports**, decades of them | [data-liberation-project/phmsa-hazmat-incident-reports](https://github.com/data-liberation-project/phmsa-hazmat-incident-reports) | 🔴 **NO LICENCE FILE** (branch `main`, 10/10 variants 404) | 12 | 2025-07-26 | 🟢 **The only open outcome data on the plane anywhere** — what actually went wrong, per incident. 🔴 Unlicensed, so it is evidence to read, not an asset to redistribute |
| **n8n community node** and **Make.com app** for a freight-tools API incl. ADR dangerous goods | [SoapyRED/n8n-nodes-freightutils](https://github.com/SoapyRED/n8n-nodes-freightutils) · [SoapyRED/make-freightutils](https://github.com/SoapyRED/make-freightutils) | **MIT**, 1,087 B, `62103725b7e4` (**byte-identical across both**) | 1 · 1 | 2026-08-19 · 2026-11-06 | 🟢 **The low-code integration tier exists and is permissive.** Same author, same licence bytes; `make-freightutils` carries a live `feat/adr-lookup-table-a-columns` branch |
| **PHP client for a commercial freight REST API** (quotations, bookings, labels, tracking, **ADR data**) | [very-code-com/cargoboard-php](https://github.com/very-code-com/cargoboard-php) | **Apache-2.0**, **11,358 B**, `c95bae1d1ce0` | 0 | 2026-08-21 | 🟢 Permissive client, commercial carrier behind it. 🔴 **And its licence file is the pass's metrology bombshell — a THIRD Apache body that collides on byte count with the fleet's recorded second one (`N174`)** |
| **ANTT "Produtos Perigosos" official-source lookup, as an MCP server** | [mcp-dir/antt_produtos_perigosos-mcp](https://github.com/mcp-dir/antt_produtos_perigosos-mcp) | **MIT**, 1,081 B, `6998025002ea` | 0 | 2026-08-30 | ⚠️ **"Platform-hosted, pay per query with prepaid credit"** — the agent layer *itself* is the metered product. **Fifth sighting of permissive-tool-over-paid-register, first one that is an MCP server** |
| **Persian/Farsi Emergency Response Guidebook**, offline-first PWA for firefighters | [yasinganji207-design/erg-fa](https://github.com/yasinganji207-design/erg-fa) | **MIT**, **1,068 B**, `9890e1a3706a` | 0 | 2026-11-14 | 🟢 **The first-responder tier, and the only non-Latin-script permissive artefact on the plane.** 🔴 Its licence is **1,068 B — the same byte count as `rust-lang/rust` and a different text** (`N174`) |
| **Collaborative-supervision prototype for China's DG road transport** (dispatch wall, 3-D situation display, alarms, waybills) | [xiaomingbuild/hazmat-logistics-demo](https://github.com/xiaomingbuild/hazmat-logistics-demo) | **AGPL-3.0**, 34,020 B, `d8a6cc31abc1` | 0 | — | ⚠️ **China's entire purpose-built open tier, and it declares itself fictional**: *"虚构地区与程序生成地图"* — invented region, procedurally generated map. **AGPL-3.0 on a demo.** See `N178` |
| **YOLOv5 dangerous-goods monitoring system** | [URS1023/dangerous_goods_monitoring_system_based_on_yolov5](https://github.com/URS1023/dangerous_goods_monitoring_system_based_on_yolov5) | **AGPL-3.0**, 34,523 B, `0d96a4ff68ad` | 6 | 2025-01-08 | ⚠️ Vision again. **AGPL-3.0 — unusable in a proprietary client deliverable without reciprocity** |

**Fourteen rows, every one real, every URL `ls-remote`-resolved and every licence either byte-read or proven absent.** The KB's minimum of five is met several times over — which on this plane is itself the news, because **thirteen of the sixteen previous passes found a tier of two or three**.

### 🔴 Negative results, with the counts attached — and the reason they are the most important table in this block

| Query | `total_count` | On-plane | What it actually returns |
|---|---|---|---|
| `ADR` | **71,473** | **0 in the top 10** | 🀄 **The plane's own treaty name. SIX unrelated meanings** — see `N171` |
| `ADR agreement transport` | **0** | 0 | 🔴 **Qualifying the acronym collapses it to nothing** |
| `ADR Table A dangerous goods` | **0** | 0 | 🔴 **The plane's foundational dataset** |
| `UN dangerous goods list dataset` | **0** | 0 | 🔴 Same |
| `UNECE dangerous goods` | **0** | 0 | 🔴 Same |
| `UN numbers dataset chemical` | **0** | 0 | 🔴 Same |
| `hazmat table 172.101` | **0** | 0 | 🔴 Same — the US Hazardous Materials Table |
| `dangerous goods database open data` | **0** | 0 | 🔴 **Six independent queries at zero. See `N177`** |
| `DGSA dangerous goods safety adviser` | **0** | 0 | 🔴 **A statutory appointed role across the whole of the EU: nil supply** |
| `tunnel code dangerous goods` | **0** | 0 | 🔴 ADR tunnel restriction codes: nothing |
| `Kemler code` | **0** | 0 | 🔴 Nothing |
| `UN 3480 lithium battery transport` | **0** | 0 | 🔴 **The EV industry's own dangerous good: nothing** |
| `lithium battery transport regulation` | **0** | 0 | 🔴 Nothing |
| `dangerous goods packing instruction` | **0** | 0 | 🔴 Nothing |
| `safety data sheet GHS parser` | **0** | 0 | 🔴 Nothing |
| `hazmat transport routing` | **0** | 0 | 🔴 Nothing — against a commercial "hazmat routing compliance" category sized at **US$2.8 Bn** (`N182`) |
| `hazardous goods logistics AI` | **0** | 0 | 🔴 Nothing |
| `IMDG` | 175 | **0** | 🀄 **100% In-Memory Data Grid** — Hazelcast and Oracle Coherence (`N172`) |
| `eCMR` | 145 | **0** | 🀄 **European Conference on Mobile Robots**, plus extracellular matrix, plus a Tang server. **Zero electronic consignment notes** |
| `hazmat` | 561 | ~6 | 🀄 **Top hit is an AI-agent containment tool at 183★**; then `cryptography.hazmat`, insecure GitHub Actions, a maths library, and an FTC robotics repo at 329★ (`N173`) |
| `eFTI` | 184 | **3** | 🀄 Top hit is **Escape from Tarkov icons (26★)**; the EU's own gate is **#2 at 16★** |
| `dangerous goods` | 120 | ~8 | 🀄 **Elite Dangerous** (the video game) plus a Max/MSP synthesiser |
| `危险货物运输` | 8 | **2** | 🀄 Top hit **`Dujltqzv/Some-Many-Books` at 26,969★** — fourth consecutive fleet confirmation (`N184`) |
| `produtos perigosos` | 14 | **~10** | 🟢 **The largest on-plane yield of any regional query, and almost all of it is the ENFORCER's checklist** (`N180`) |
| `mercancias peligrosas transporte` | 2 | **1** | `consejeroADR/web-adr` (Spain), 0★, **no licence** — the account name is the Spanish term for DGSA |
| `dangerous goods driver training` | **1** | 1 | 🔴 **One repository on Earth, 0★, dormant since 2021**, against a mandatory certificate in every ADR contracting party |
| `emergency response guidebook` | 4 | **3** | 🟢 Incl. the MIT Farsi PWA above and an unlicensed ERG 2012 |

🔴 **Read the two halves together and the plane's shape is unmistakable: the TOOLS exist and are permissive, the DATA they need does not exist at all, and the one term that would find either is unusable.**

## 🛡️ New on 2026-12-05 (**sixteenth pass**, pase 26) — the **compulsory motor-insurance verification** plane: the duty covers **every vehicle on Earth**, eight jurisdictions in five regions were measured, and the entire permissive agent tier is **seven repositories whose combined star count is 18** — with the only purpose-built UK artefact being an **unlicensed scraper of a consumer web form**

**The plane:** not the claim and not the premium — **the question "is this vehicle insured right now, who is allowed to ask, and what does the channel answer?"** Artefacts: the **Motor Insurance Database (MID)** and **Continuous Insurance Enforcement** (UK), **Directive (EU) 2021/2118** and the **Green Card / IMIC** system (EMEA), the **IICMVA Model User Guide for Implementing Online Insurance Verification** (US states), **自賠責保険** (Japan), **交强险** (China), **SOAT**/**RUNT** (Colombia), **SPVAT**/**DPVAT** (Brazil), **VAHAN + IIB** (India) and the **NIID**/`AskNIID` short code (Nigeria).

🔴 **This plane is DISTINCT from the fifth pass (post-crash claims) and from this KB's standing UBI / insurance-telematics gap, and the census proves it before any search ran:** `third party liability` **KB:0**, `insurance register` **KB:0**, `compulsory insurance` **KB:0**, `SOAT` **KB:0**, `DPVAT` **KB:0**, `askMID` **KB:0**, `Green Card` **KB:0**, `自賠責` **KB:0**, `交强险` **KB:0**. The 56 pre-existing `insurance` mentions were read line by line and attributed: **claims adjudication** (fifth pass), **UBI/telematics** (a declared gap, premium side), **ACORD messaging**, and India's PUC/permit/insurance **booking gate** noted in passing on the inspection plane. **Nothing in this KB had ever asked whether the vehicle is insured.**

### The agent tier, byte-verified

Every row below: existence settled by `git ls-remote` (**11 slugs probed LIVE, 1 negative control correctly DEAD**), licence **byte-read** from `raw.githubusercontent.com` with `sha256` recorded, metadata from `gh api -X GET search/repositories`.

| What it does | Repo | Licence (byte-read) | ★ | Pushed | Verdict |
|---|---|---|---|---|---|
| **P&C policy underwriting + multi-tenant policy administration** | [kishorjakkula/LatticePolicy](https://github.com/kishorjakkula/LatticePolicy) | **Apache-2.0**, 11,358 B, `cfc7749b96f6` | 13 | 2026-12-01 | 🟢 **The whole plane's star leader, and it is the insurer's side, not the register's.** Active four days before this pass |
| **Vehicle companion app with document/insurance expiry tracking** | [SAM0-0/AUTO-TRACK](https://github.com/SAM0-0/AUTO-TRACK) | **MIT**, 1,063 B, `c6de92884144` | 3 | 2026-09-26 | 🟢 Owner-side expiry tracking. **Extends this KB's measured MIT floor down by one byte** |
| **SOAT digital certificate generation microservice** (.NET 6, hexagonal, iText 9.5.0) | [jeyson-pereira/Kfshe.Soat.Certificados](https://github.com/jeyson-pereira/Kfshe.Soat.Certificados) | **MIT**, 1,071 B, `fade366a48c1` | 1 | 2026-06-01 | 🔴 **CLONED, 35 files: the repositories are backed by `DataMockHelper.cs` / `DatosColombiaHelper.cs`. It renders Colombia's compulsory-insurance certificate and MOCKS the register.** Ships `plantillaSoat.pdf`, a template of the real certificate |
| **VAHAN-keyed vehicle record ledger** | [Priyanshuchaudhary-hub/vahan-ledger](https://github.com/Priyanshuchaudhary-hub/vahan-ledger) | **Apache-2.0**, 11,357 B, `c71d239df917` | 1 | 2025-10-24 | ⚠️ India-shaped, dormant 14 months |
| **OpenAPI 3.1 spec + Postman collection for RUNT / SIMIT / SOAT / FASECOLDA** | [placapi/placapi-openapi](https://github.com/placapi/placapi-openapi) | **CC0-1.0**, 7,048 B, `a2010f343487` | 0 | 2026-11-30 | 🥇 **The single most useful artefact on the plane — and it is the spec of a PAID API.** See the licence-scope finding below |
| **Node client for the same API** | [placapi/placapi-node](https://github.com/placapi/placapi-node) | **MIT**, 1,064 B, `505110881c19` | 0 | 2026-09-08 | 🟢 Permissive client, paid service behind it |
| **Scraper of the askMID consumer web form** | [piscesfunny/askmid-scraper](https://github.com/piscesfunny/askmid-scraper) | 🔴 **NO LICENCE FILE** on `main` or `master` (HTTP 404 both) | 0 | 2022-01-10 | 🔴 **The ONLY purpose-built UK artefact on the plane is an unlicensed scraper, dormant since 2022. Nobody may legally use it** |

**Seven real rows. There is no eighth.** Everything else returned by the plane's queries was a student claims demo, a homonym or a decoy — see below.

### 🔴 Negative results, with the counts attached

| Query | `total_count` | On-plane | What it actually returns |
|---|---|---|---|
| `IICMVA` | **0** | 0 | 🔴 **The US model that several states oblige every insurer to implement has ZERO open-source presence** |
| `uninsured motorist database` | **0** | 0 | Nothing at all |
| `insurance reporting DMV state` | **0** | 0 | Nothing at all |
| `green card insurance bureau vehicle` | **0** | 0 | Nothing at all |
| `SORN DVLA vehicle` | **0** | 0 | Nothing at all |
| `CTP green slip insurance` | **0** | 0 | 🔴 **Australia's compulsory-third-party regime: nil open supply** |
| `vehicle registration insurance check africa` | **0** | 0 | 🔴 **Africa: nil, and Nigeria has a live national database** |
| `insurance certificate verification VIN` | **0** | 0 | Nothing at all |
| `consulta vehicular API Colombia` | **0** | 0 | 🔴 **Zero — for a plane where this pass had ALREADY verified a Colombian artefact. See `N167`** |
| `motor insurance verification` | 19 | **0** | Student claims/risk demos, 2★ ceiling, almost all unlicensed |
| `insurance verification vehicle` | 56 | **0** | Same tier, 2★ ceiling |
| `motor insurance API` | 48 | **0** | Premium calculators and claim agents |
| `car insurance check` | 68 | **0** | Dealership and damage-classification projects |
| `askMID` | **5** | **1** | `askmidwife` (**MIDWIFE**), `AskMiddleEast-Census` (**substring**), `AutoMID` — and the one scraper |
| `自賠責` | **6** | **0** | 🔴 Top hit by stars is a **26,944★ Chinese book list** — see the decoy finding |
| `交强险` | **81** | **0** | Same 26,944★ book list, then `x86-bare-metal-examples` at 5,476★ |
| `SOAT placa` | 10 | **4** | ⚠️ Includes `soat_tech_challenger_1` — **"SOAT" is also a Brazilian software-architecture course tag** |
| `VAHAN insurance vehicle` | 8 | **1** | 3★ ceiling; the rest are unrelated `Vahan*` names |

### 🀄 THE DECOY FINDING, AND IT IS A STRUCTURAL CONTAMINANT OF THIS FLEET, NOT AN ANECDOTE

`自賠責` and `交强险` **both** return **`Dujltqzv/Some-Many-Books` (26,944★)** as the top result by stars. **That is the same repository, at the same star count, that the fleet's education pass recorded as the top hit for `性犯罪歴`.** Three unrelated CJK legal terms, two industries, two planes, one 26,944★ book list. ==> **Sorting CJK queries by stars is actively harmful: a single viral CJK repository out-stars every compliance artefact on Earth and will top any short CJK query in any industry. Read `total_count` and the on-plane count; never the leaderboard** (`N165`).

### 🔴 THE LICENCE FINDING OF THE PASS: A SCOPE LIMITATION WRITTEN IN A LANGUAGE NO DETECTOR READS

`placapi/placapi-openapi` reports **`CC0-1.0`** through the API and carries a full **7,048 B** CC0 legal code at `LICENSE`. **It also ships a second file, `LICENSE.es`, 229 B**, which says — in Spanish — that *"Los archivos `openapi.json` y `postman.json` de este repositorio se dedican al dominio publico bajo CC0 1.0."* ==> **The dedication is scoped to two files, and the scope exists only in the non-English sidecar. GitHub's `license` field reports CC0 for the repository.** 🔴 **A licence detector that reads `LICENSE` and stops will over-grant here.** This is the first scope-limitation-by-sidecar reading recorded in this KB, and it is the fourth distinct way this tree has now seen the API's `license` field fail to describe the bytes (`N163`).

## 🔁 New on 2026-12-04 (**fourteenth pass**, pase 24) — the **safety-recall / defect-notification** plane: the agent tier here is the **first oversupplied tier in this KB** — **nine** MCP servers, eight of them MIT/Apache, all wrapping **one** free government API — while the region whose duty actually bites has **zero**

**The plane:** who must announce a defect, to whom, and who verifies the fix was done. Artefacts: the
**49 CFR Part 573** defect report (US), the **EU Safety Gate / RAPEX** notification plus the new
roadworthiness recall-repair check (EMEA), **SAMR**'s proactive recall plan (China), **MLIT**'s recall and
improvement-measure notification (Japan), and the **Senacon** recall under the Código de Defesa do
Consumidor (Brazil).

**Window:** 2026-12-04 ~21:50Z. Plane chosen by control grep against all eight live files *before* any
search ran: `Part 573` **2**, `NMVTIS` **0**, `usage-based` **0** — while `recall` returned 65 hits that
are all incidental (a four-row "recall substrate" tier logged under the PTI plane on 2026-11-30, plus
passing mentions). So the *substrate* had been glimpsed and the *plane* had never been worked.

### The headline: detection is free and ninefold; **completion** is the scarce asset — and that is Gate 7

Every repo below answers the same question — *does this VIN have an open recall?* — and it is the question
nobody is paid to answer, because [api.nhtsa.gov](https://api.nhtsa.gov) answers it for free. The question
that is *not* answered anywhere in open source is *did the owner come in and get it fixed?* Brazil is the
proof: it has the hardest-wired duty on Earth (an open recall **blocks vehicle licensing**) and, on
Senacon/Senatran figures reported in 2026, **3.8 million vehicles are still on the road unfixed** and
**fewer than half** of the vehicles called in have been repaired. The binding constraint on this plane is
**completion, not detection**. See `intel/trends.md` **N131** for the gate and **N132** for the
inverse-supply law measured across four regions.

### The MCP recall tier — nine servers, one upstream

All nine URLs resolved live with `git ls-remote --symref HEAD` on 2026-12-04; every licence below was
**byte-read** from `raw.githubusercontent.com` (**HTTP 200**; `github.com` remains **403** through this
session's proxy, re-tested this pass). Stars/pushes from `gh api -X GET search/repositories`. An invented
slug returned **DEAD** as a negative control.

| 🆕 Repo | Licence (bytes, sha256-12) | ★ | Last push | Branch | Role |
|---|---|--:|---|---|---|
| [cyanheads/nhtsa-vehicle-safety-mcp-server](https://github.com/cyanheads/nhtsa-vehicle-safety-mcp-server) | ⚠️ **Apache-2.0, body REWORDED** (10,772 B, `a0d03b5044e2`) | **3** | 2026-11-16 | `main` | The most-starred server on the plane. VIN decode, recalls, complaints, crash ratings, investigations; STDIO or HTTP. **Its licence text is not canonical Apache-2.0 — see N137 before shipping it** |
| [pipeworx-io/mcp-jp-mlit-recalls](https://github.com/pipeworx-io/mcp-jp-mlit-recalls) | ✅ **MIT** (1,070 B, `42501667035e`) | 0 | 2026-11-18 | `main` | 🇯🇵 **The only non-US national recall register with an MCP server anywhere.** Japan MLIT recall and *improvement-measure* notifications. **Found only by the Japanese-language query — see N135** |
| [theluckystrike/nhtsa-vehicle-recalls-vin-mcp](https://github.com/theluckystrike/nhtsa-vehicle-recalls-vin-mcp) | ✅ **MIT** (1,071 B, `e98e0516b5f7`) | 0 | **2026-12-01** | `main` | VIN → recalls / vPIC decode / safety ratings. **Carried forward from pase 18 and re-measured: pushed again three days before this pass and still ★0** |
| [arhancanli/recall-check-mcp](https://github.com/arhancanli/recall-check-mcp) | ✅ **MIT** (1,068 B, `1a075877f1cb`) | 1 | 2026-10-31 | `main` | One check across **CPSC, FDA and NHTSA**, matched by name, model number, **UPC or VIN**. The widest matching surface of the nine |
| [carvectorio/carvector-mcp](https://github.com/carvectorio/carvector-mcp) | ✅ **MIT** (1,069 B, `a76c3fcecf3e`) | 1 | 2026-09-19 | `main` | Specs + federal recalls + **OBD-II DTC reference**. The only one that joins the recall to a fault code |
| [BabbagesCabbages/whichtrim-mcp](https://github.com/BabbagesCabbages/whichtrim-mcp) | ✅ **MIT** (1,066 B, `d0ff7c8ee04b`) | 1 | 2026-09-28 | `main` | US vehicle records: recalls, **service bulletins (TSBs)**, trouble codes, VIN decode |
| [santex85/us-recalls-mcp](https://github.com/santex85/us-recalls-mcp) | ✅ **MIT** (1,076 B, `65d5401b5fc5`) | 0 | 2026-11-18 | `main` | FDA + NHTSA + CPSC; search, recent recalls, vehicle recalls |
| [jgoodnight318/mcp-vehicle-data](https://github.com/jgoodnight318/mcp-vehicle-data) | ✅ **MIT** (1,072 B, `adbadf7c7fbe`) | 0 | 2026-09-03 | `main` | VIN decode, safety recalls, consumer complaints |
| ⛔ [amattu2/NHTSA-wrapper](https://github.com/amattu2/NHTSA-wrapper) | 🔴 **AGPL-3.0** (34,523 B, `8486a10c4393`) | 2 | 2025-03-02 | `master` | PHP VIN decoder + recall lookup. **AGPL and the deliverable here is always hosted — excluded** |

**Read the table as a shape, not as a menu.** Eight permissive servers, built independently between
2026-09-03 and 2026-12-01, doing substantially the same thing, with a combined **6★**. There is no
differentiation to win here and no moat to build: pick one, pin the commit, and spend the engineering
budget on the completion side instead (`compose/patterns.md` **P516**).

### Two agent-tier rows that are *not* MCP, and one that cannot be used

- [fearmikey/Garage](https://github.com/fearmikey/Garage) — ✅ **MIT** (1,066 B, `573b6f77a32f`), **★20**,
  pushed 2026-11-30, branch `master`. Privacy-first FOSS Android vehicle manager: maintenance, fuel, EV
  charging **and recall tracking**. **The most-starred thing on this plane that a consumer actually runs**,
  and the only owner-side client in the set — which matters, because the owner is who completion depends on.
- [thartmannsgruber-ai/eu-product-safety-engine](https://github.com/thartmannsgruber-ai/eu-product-safety-engine)
  — ✅ **MIT** (1,079 B, `063f71c301fc`), ★0, pushed 2026-11-24, branch `main`. EU **Safety Gate / RAPEX /
  GPSR** screening. **This single ★0 repo is the entire purpose-built permissive supply for EMEA on this
  plane.** Carried forward from pase 18 and re-measured: unchanged.
- ⚠️ [auto-dot-dev/sdk](https://github.com/auto-dot-dev/sdk) — **no licence file**, ★4, pushed 2026-12-03.
  The most-starred *recent* mover (VIN decode, listings, specs, OEM build data, MCP server) and it
  **cannot be used**: no grant, so no permission. Named because its absence of a licence is the finding.

### 🔴 Honest negatives this pass — searched, measured, written down

- **LATAM open supply on this plane is zero, and it is measured, not assumed.** `recall chassi veiculo
  in:name,description` returns **TOTAL=0** on all of GitHub. Brazil has the strongest recall lever in this
  KB (licensing block, CRLV-e, a reported **R$293.47** fine) and **not one repository**. This is the
  sharpest build-not-buy gap on the plane.
- **China: no live open supply**, despite SAMR running the **largest recall in the country's history on
  2026-08-21** (hidden door handles, ~4.3M vehicles, nine companies, mostly Tesla as reported). `召回 汽车`
  returns **3** repositories and two of them are **retrieval-augmented-generation** projects — 召回 is the
  standard Chinese ML term for *retrieval/recall*, not the automotive sense. The third,
  `Beknown-J/CarRecall`, is an **NHTSA** dataset last touched **2018** and unlicensed. See **N133**.
- **No open implementation of the Part 573 report itself.** Nine servers *read* NHTSA's published recall
  data; **none writes a Part 573 filing**, none models the **§573.7 eight-consecutive-quarterly-status-report**
  obligation, and none tracks completion rate. The regulated artefact has no open producer — only open
  consumers. Same shape this KB found on the crash-record plane (pase 19), from the opposite direction.
- **`topic:recall` is unusable for this plane** and that is a finding about method, not about automotive:
  395 repositories, and **none of the top eight by stars is a vehicle recall** (they are screen-recording
  memory search, Telegram/WeChat anti-delete plugins, and an ML recommender-metrics library). **N133**.

## 🪪 New on 2026-12-04 (**thirteenth pass**, pase 23) — the **digital driving licence / mDL** plane: for the first time in this KB the permissive code is **complete, maintained and free**, and the barrier has moved to the **trust list** — AAMVA's own toolkit says a reader can be fully ISO-conformant and still fail

**The plane.** Who proves **entitlement to drive**, and who verifies that proof. The artefact is the
ISO/IEC 18013-5 **mdoc** — a CBOR credential presented from the holder's phone over BLE/NFC (proximity)
or, under ISO/IEC 18013-7, over the internet.

**Frontier declared against three planes this KB already holds — measured, not assumed:**

| Already held | What it governs | This plane | Overlap found |
|---|---|---|---|
| 11th pass — conformity certificate | the **vehicle's** document (CoC / MCO) and eIDAS-**1** signature validation (PAdES/CAdES, EU DSS) | the **driver's** credential, ISO 18013-5 device retrieval | `AAMVA` appears in both — there it is a **print spec for title paperwork**, here it is the mDL standard. Same body, different artefact. |
| 9th pass — driver hours / tachograph | the **driver card** that records **driving time** (Reg. 165/2014), vehicle-mounted | the credential that proves **entitlement**, holder-mounted | `driver card` 10 hits, all tachograph. Zero on mdoc. |
| 3rd pass — data space | `eclipse-edc/IdentityHub`, DCP verifiable credentials for **machine participants** | a **person's** licence | the only prior "VC wallet" in this KB is a data-space component, not an identity wallet. |

Census before searching the web: `mdoc` **0**, `18013` **0**, `EUDI` **0**, `verifiable credential` **0**,
`selective disclosure` **0**, `OpenID4VP` **0**, `SD-JWT` **0**, `ISO 23220` **0**, `age verification` **0**,
`KYC` **0** — against controls `tachograph` **72**, `type approval` **102**, `VIN` **139**.
`eIDAS` was **17 and all of them were e-signature validation**; `AAMVA` **3 and all of them were the print
spec**. Both were read, not counted.

### The agents and components — 15 rows, all live, all metadata read from the API on 2026-12-04

`git ls-remote` on every URL below: **35/35 live**, plus a deliberately invented slug that correctly came
back DEAD. ★ and dates are the API's, not a README's.

| Component | ★ | Licence | Pushed | Lang | What it actually does |
|---|---|---|---|---|---|
| [openwallet-foundation/multipaz](https://github.com/openwallet-foundation/multipaz) | 303 | ✅ Apache-2.0 (11,358 B `cfc7749b96f6`) | 2026-12-03 | Kotlin | **The best asset of the plane and the only complete one.** ISO 18013-5 proximity, ISO 18013-7:2025 + W3C Digital Credentials API + OpenID4VP 1.0, mdoc **and** SD-JWT VC, NFC reader/card emulation (NCI 2.0), `multipaz-facenet` on-device face match + active liveness, `multipaz-doctypes` with mDL and EU PID types, `multipaz-longfellow` zero-knowledge proofs. |
| [eu-digital-identity-wallet/eudi-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) | 245 | ⚠️ EUPL-1.2 (13,961 B `7fe97aa18fcf`) | 2026-12-03 | Kotlin | The EU's **reference wallet app**. Copyleft — see the gradient note below. |
| [procivis/one-core](https://github.com/procivis/one-core) | 164 | ✅ Apache-2.0 | 2026-11-25 | Rust | Issuer + verifier + wallet core from an open-core vendor. Most-starred Rust implementation. |
| [procivis/one-wallet](https://github.com/procivis/one-wallet) | 154 | ✅ Apache-2.0 | 2026-11-25 | TypeScript | The wallet app that pairs with `one-core`. |
| [a-sit-plus/vck](https://github.com/a-sit-plus/vck) | 79 | ✅ Apache-2.0 | 2026-12-03 | Kotlin | Austria (A-SIT Plus) credential library; committed the day before this pass. |
| [spruceid/sprucekit-mobile](https://github.com/spruceid/sprucekit-mobile) | 20 | ✅ Apache-2.0 | 2026-12-03 | Swift | Mobile wallet SDK, actively committed. |
| [spruceid/isomdl](https://github.com/spruceid/isomdl) | 18 | ✅ Apache-2.0 | 2026-10-26 | Rust | The upstream of the `isomdl` forks (`bouncrlabs`, `Indicio-tech`). |
| [stelauconseil/mdoc-web-verifier](https://github.com/stelauconseil/mdoc-web-verifier) | 8 | ✅ Apache-2.0 | 2026-11-13 | JavaScript | Browser-side mdoc **verifier** — the rare permissive reader. |
| [openwallet-foundation-labs/expo-mdoc-data-transfer](https://github.com/openwallet-foundation-labs/expo-mdoc-data-transfer) | 6 | ✅ Apache-2.0 | 2026-12-01 | Kotlin | Expo/React Native bridge for 18013-5 device retrieval. |
| [pagopa/io-react-native-iso18013](https://github.com/pagopa/io-react-native-iso18013) | 3 | ✅ MIT | 2026-12-03 | Kotlin | Italy (PagoPA). MIT, and pushed the day before this pass. |
| [b2cm/iso_mdoc](https://github.com/b2cm/iso_mdoc) | 3 | ✅ BSD-3-Clause | 2026-08-12 | Dart | The only BSD implementation found, and the only Dart one. |
| [MyNextID/mDL-verifier](https://github.com/MyNextID/mDL-verifier) | 2 | ✅ MIT | 2025-08-13 | — | Standalone MIT verifier; **16 months without a push**, so reference not dependency. |
| [a-sit-plus/mobile-driving-licence-credential](https://github.com/a-sit-plus/mobile-driving-licence-credential) | 2 | ✅ Apache-2.0 | 2026-06-15 | Kotlin | The mDL credential definition split out as its own artefact. |
| [dvla/mdoc-builder](https://github.com/dvla/mdoc-builder) | 1 | ✅ MIT (1,060 B `c36db01404df`) | 2026-04-16 | Java | **The UK DVLA — the licence-issuing authority itself — ships an mdoc builder under MIT.** ★1, and ~7½ months stale. |
| [auth0-lab/mdl](https://github.com/auth0-lab/mdl) | 91 | ✅ Apache-2.0 | 2026-05-21 | TypeScript | ⛔ **ARCHIVED 2026-05-21.** The most-starred *dedicated* mDL library on GitHub is read-only. |

### ★★★ The finding that decides the sale: **the code is free, the trust anchors are not**

Every other compliance plane in this KB ended with "no permissive implementation exists". This one ends the
opposite way — and the barrier simply moved one layer up.

AAMVA's **Law Enforcement mDL Toolkit** (April 2026) states that a reader which is ISO/IEC 18013-5 compliant
but **lacks AAMVA DTS (Digital Trust Service) integration may fail to validate some credentials**. So an
Apache-2.0 verifier can be perfectly conformant and still not read a real US licence, because what it is
missing is not code but **issuer trust anchors**.

Measured supply of that trust layer: `VICAL mdoc` **0 repos**, `IACA certificates mDL` **0 repos**. The only
two artefacts that exist at all:

| Trust-layer artefact | ★ | Licence | Pushed | State |
|---|---|---|---|---|
| [Mobile-Driver-License/ISO-18013-IACA-Certs](https://github.com/Mobile-Driver-License/ISO-18013-IACA-Certs) | 2 | ✅ Apache-2.0 | 2025-03-19 | ⛔ **archived** |
| [lukasjhan/vical](https://github.com/lukasjhan/vical) | 1 | ⛔ **no licence file** | 2025-11-26 | alive, unlicensed |

**=> SIXTH GATE TYPE FOR THE FLEET: THE ROOT-OF-TRUST / TRUST-LIST GATE.** It is not accreditation (DSA
art.40), not incorporation (CAC), not an approved-device list, not incumbent-to-success (retail 23), not the
third-party schema (enterprise 36) and not the paid standard (automotive 22). Here the specification is
partly free, the code is fully free and complete, **and the gated asset is membership of the trust service
that distributes the issuer certificates.** A better licence does not dislodge it; being on the trust list
does. This is also the **fourth independent sighting of this KB's most reliable prediction — permissive
tool, restricted register** — and the strongest, because this time the permissive tool is genuinely
production-grade.

### Certification is split by item, which is the part a bid has to price

AAMVA mDL Implementation Guidelines **v1.6 (July 2026)**, Appendix B: checking the **app, wallet and PKI**
against 18013-5 requires **independent expert certification** (except the Appendix D certificate
requirements), while checking **app functionality** is **self-certified**. The crypto and protocol need a
third party; the behaviour does not.

### ⚠️ The archived-leader trap — a star-ranked catalogue of this plane recommends dead code

Four of the plane's best-known libraries are read-only, and the most-starred dedicated one is among them:

| Repo | ★ | Licence | Last push | Status |
|---|---|---|---|---|
| [auth0-lab/mdl](https://github.com/auth0-lab/mdl) | 91 | Apache-2.0 | 2026-05-21 | ⛔ archived — points users to `mdoc-ts` |
| [openwallet-foundation-labs/mdoc-ts](https://github.com/openwallet-foundation-labs/mdoc-ts) | 13 | Apache-2.0 | 2026-09-28 | ⛔ archived — moved into Identity Common; npm still `@owf/mdoc` |

`openwallet-foundation-labs/mdl-js` (9★, Apache-2.0, 2026-02-26) is deprecated in favour of `mdoc-ts`, which
is itself archived — **a deprecation chain whose final link is read-only.** The live successor is
`openwallet-foundation/multipaz`, which no star ranking of the term `mdl` surfaces at all.

### ⚠️ Homonym trap #4 for the fleet, and the worst measured so far

| Query | Total | What the top hits actually are |
|---|---|---|
| `mdoc` | 694 | `scalameta/mdoc` **402★** (Scala documentation), `aiming-lab/MDocAgent` **356★** (multi-modal document agent), `millermedeiros/mdoc` **202★** (JS docs). The ISO sense is a **minority of its own search term**. |
| `mobile drivers license` | 49 | Top hit `18601949127/DiDiCallCar` **1,166★** — a Chinese ride-hailing repo that matches because **the owner's username is digits**. |
| `18013` (the control) | 341 | Clean at the top, but the tail is student repos (`1801321029_-`) and a package hash containing `18013` — a **substring** trap. |

Series: `tenan` → multi-tenant (retail 23), `egress` → network egress (enterprise 35), `GloBE` → the globe
icon (enterprise 36), `mdoc` → a Scala doc tool (here). **The rule holds and gains a corollary: the control
term can have a substring trap of its own, so sample the hits in every direction and never report
`total_count`.**

## 🛣️ New on 2026-12-03 (**twelfth pass**, pase 22) — the **road-use charging / toll-declaration** plane: the wire format and the official conformance tests are public, **and not one of them carries a licence** — the entire permissive, purpose-built supply of this plane is **one repo with 0★**

**Plane chosen before any web search**, by a bounded anchored census over all eight files of this KB:
`toll`/`tolling` **0**, `EETS` **0**, `Eurovignette` **0**, `FASTag` **0**, `OBU`/`on-board unit` **0**,
`road-user charging` **0**, `ISO 12813` **0**, `vignette` **0**, `congestion charge` **0**, `free flow` **0**,
`E-ZPass` **0**, `emission class` **0**, `distance-based` **0**, `maut` **0** — against `tachograph` **84 / 5 headers**
and `type-approval` **101 / 4 headers**, which is what this KB already holds. Virgin ground, confirmed twice.

### The finding, and it names a **fifth gate** for the fleet's catalogue

In the retail KB's trade-funds plane the **buyer** published the wire format and omitted the one message that takes
the money. Here the inversion is sharper: **the standards body published the conformance test suite and omitted the
grant.** CEN project teams PT0140/PT0141 shipped the TTCN-3 test suites for ISO/TS 17575-1 (Charging) and 17575-3
(Context Data) to GitHub — and left them unlicensed. The reason is structural and it is the gate:

> **GATE 5 — THE PAID STANDARD.** The specification you must implement is a *purchased document* that may not be
> redistributed. You can therefore never put the data dictionary inside the repository, so the repository can never
> be self-contained, so there is no incentive to licence it properly. After (1) accreditation (DSA art. 40),
> (2) incorporation/nationality (CAC), (3) certification / approved-device list (DPP, AMWA) and (4) the
> contingent-fee incumbent (retail trade funds), this is the fifth distinct gate type the fleet has measured — and
> it is the only one that **suppresses licensing itself** rather than suppressing entry.

Falsifier recorded: find a permissively-licensed repo that embeds a complete EFC data dictionary (EN 15509 or
ISO/TS 17575 attribute set) in-tree. If one exists, the paid-standard mechanism is wrong.

### Measured supply — 7 on-plane repos, **2 permissive by file, 1 permissive only in source headers**

| Repo | Licence (measured) | ★ | Last commit | Files | What it actually is |
|---|---|---|---|---|---|
| [rmwesley/rse_dsrc_app](https://github.com/rmwesley/rse_dsrc_app) | **NONE** — no root licence file (7 names × 2 branches checked) | 1 | 2026-09-15 | 102 | The most complete open **road-side DSRC tolling** stack found anywhere: `dsrc_l7/` with UPER (ASN.1) serialization, `dsrc_perso_l7` personalization, `check_derived_keys.py`, `bac_l2`/`bac_l7` beacon layers. Cites **EN 15509 ×18** and **ISO 14906**. Unusable twice over — see below. |
| [oipithesecond/vehicle-classifier-and-toll-generator](https://github.com/oipithesecond/vehicle-classifier-and-toll-generator) | **MIT** (1,061 B, `38ebef613e77`) | 0 | 2026-08-20 | 19 | **The only permissive purpose-built repo in the plane.** Ships trained weights (`best.pt`) for **RT-DETR-Large and YOLOv10s axle detection** plus toll generation. Axle count is the fee discriminator in every EU and Indian tariff — this is the one open model aimed at it. |
| [homelith/arib-t75-dsrc-toolkit](https://github.com/homelith/arib-t75-dsrc-toolkit) | **MIT, in source headers only** — no root licence file; `mdcdscr/mdcdscr.go` carries `// MIT License // Copyright (c) 2020 homelith` | 2 | 2021-12-24 | 9 | Captures and decodes the **ARIB STD-T75 5.8 GHz DSRC** that Japan's ETC runs on. GNU Radio flowgraphs + Go MDC descrambler + pcap merger. |
| [yujinakayama/japan_etc](https://github.com/yujinakayama/japan_etc) | **MIT** (`LICENSE.txt`, 1,080 B, `5505be0e76d2`) | 3 | — (push 2021-09-17) | — | Japanese ETC tollbooth-number database (ETC料金所番号). The reference table a Japanese toll decoder needs. |
| [ruubhagat/V2X-Lane-Clearing-Toll-System](https://github.com/ruubhagat/V2X-Lane-Clearing-Toll-System) | **GPL-2.0**, and it is in **`COPYING`**, not `LICENSE` (17,987 B, `ab15fd526bd8`) | 0 | — (push 2026-03-29) | — | Unified V2X framework: emergency-vehicle lane clearing + contactless toll collection. Copyleft — do not link into a client back office. |
| [GSuntecSolutions/TollPlaza-AI-Monitoring-System](https://github.com/GSuntecSolutions/TollPlaza-AI-Monitoring-System) | **NONE** | 6 | 2025-12-21 | 8 | Highest-starred "electronic toll collection" result on all of GitHub. It is 8 files — `anpr.py`, a README and docs. **The top of this domain's ranking is a documentation repo.** |
| [kiruthika-8/SNAP_YOUR_TOLL](https://github.com/kiruthika-8/SNAP_YOUR_TOLL) | **NONE** | 1 | 2026-03-20 | 6 | GNSS boothless charging: one Raspberry Pi script + one ESP32 `.ino` on-vehicle unit. The entire open GNSS-tolling "agent" tier is this. |

### `rse_dsrc_app` is unusable **twice over**, and the second reason is the one nobody checks

Beyond having no licence, **three of its six named dependencies do not exist on PyPI** — measured, not assumed:

| Dependency | PyPI | Reading |
|---|---|---|
| `pycrate` | **HTTP 200** | Public ASN.1 toolkit |
| `baudot` | **HTTP 200** | Public |
| `iso3166` | **HTTP 200** | Public |
| `axxes_asn_compiles` | **HTTP 404** | Private — the name is **Axxès**, a French EETS provider |
| `custom_its_decoders` | **HTTP 404** | Private |
| `obu_dsrc_security` | **HTTP 404** | Private — the OBU security layer, i.e. the part that matters |

Its README also reaches a **"HTTP Kapsch USET module"**. So the one substantial open implementation of European
DSRC tolling is a **client of two proprietary incumbents** (Kapsch TrafficCom, Axxès) and its security layer is
closed. **A repo can be fully public, recently committed, and still be a façade over private packages — always
resolve the dependency list, not just the licence.**

### Three term collisions, all measured — the plane's own vocabulary belongs to other domains

| Search term | What GitHub actually returns at the top | The real subject's best rank |
|---|---|---|
| `FASTag` (India's national tolling brand) | **547★ `ag2ai/fastagency`** (Apache-2.0), 68★ `fastagent-sh/fastagent`, 58★ `HKUDS/FastAgent`, 30★ `armanzeroeight/fastagent-plugins` — **AI agent frameworks**; "FASTag" is a substring of "FastAgent" | **27★ `ForceGT/india-toll-plazas`** → ≈ **20:1 against the real subject** |
| `congestion pricing` | **Electricity markets and blockchain gas**: 29★ `ITDProject/ERCOTTestSystem` (BSD-3), 26★ `krose/entsoeapi`, 13★ `kyribaker/7bus_LMPs`, 3★ `lucas-chainlabs/Ethereum-Gas-Analytics` | 4★ `ezramechaber/congestion-revenue-calculator` (MTA revenue, no licence) |
| `road user charging` | **NICEHASH terms of service** (83★), EV-charging routing, crypto exchanges | **Zero** road-pricing repos in the top 7 |

This is the same instrument failure this KB recorded for `EDR` (endpoint security 8,828 : 27) and `ecoc`
(8,671 repos of *eco-*anything). **Now a standing property: in this KB, every plane whose acronym is also a
consumer or finance word has had its supply undercounted. Anchor, then measure, then search.**

## 🆕 New on 2026-12-02 (**eleventh pass**) — the **conformity certificate / first-registration** plane: `certificate of conformity vehicle` returns **exactly one repository on all of GitHub**, it is MIT, it has **0★**, and its purpose is to rebuild the paper document the EU abolished

**The measurement, first, because it is the finding.** This plane carries a duty that bit on
**5 July 2026** across the entire EU, applies to every single vehicle produced, and has a transitional
window that closed on **29 November 2026 — three days before this pass**. The open-source agent tier for
it is **one repository**:

| Query (`gh api search/repositories`) | TOTAL |
|---|---|
| `certificate of conformity vehicle` | **1** |
| `COC XML vehicle IVI` | **1** (the same repo) |
| `eCoC type approval` | **0** |
| `whole vehicle type approval` | **0** |
| `vehicle registration certificate parser` | **0** |
| `mcp server vehicle registration` | **0** |
| `certificate of conformity mcp` | **0** |
| `type approval compliance agent LLM` | **0** |
| `VIN decoder` (the substrate, for contrast) | **842** |

**842 to 1.** The identity of the vehicle is one of the best-served niches in open source; the *statutory
document that makes that vehicle registrable* is one repository with no stars. This is the widest
duty-to-supply gap recorded in this KB, and unlike pase 20's EDR gap it is **not** an acronym-collision
artefact — the repo exists, it is real, and it is alone.

### 🔴 The one repo on the plane, and read its own disclaimer before pricing anything

| Agent / tool | Licence | ★ | Pushed | What it actually does |
|---|---|---|---|---|
| [dealerweb/ecoc](https://github.com/dealerweb/ecoc) | **MIT** (1.066 B, sha `43d88bbcd5b5`) | 0 | 2026-11-24 | **The only eCoC artefact in open source.** Pure PHP 8.2+, **no network access**. Reads the **IVI** (Initial Vehicle Information) XML data set — IVI **1.x and 2.0** — and renders it as a readable CoC paper: PDF, A5 booklet or HTML, in **DE/EN/FR**. Created 2026-11-04. |

Its README states the frontier itself, and this is the most useful sentence on the plane:

> "Only the XML is the data set. Anything rendered from it is a reading aid and no certificate of
> conformity, every page says so. **It is not meant to be presented to registration authorities.**"

**Read that against the calendar.** The EU's transitional arrangement permitted paper CoCs *or eCoC
print-outs* until **29 Nov 2026** (see `intel/market.md`, EMEA, for the source and the conflict in the
sourcing). This repo was pushed **2026-11-24, five days before that window closed**, and its entire
output class is print-outs. The maintainer is not confused about this — the disclaimer is in the repo and
on every rendered page. **The tool is a reading aid for a document nobody in the building can read, not a
compliance artefact.** Anyone who sells it as the latter is selling a breach.

### The rest of the tier is signature-validation, not conformity — and that distinction is the engagement

No repo below knows what a vehicle is. They validate the **electronic seal** that makes an eCoC
authentic, which is the half of the duty that general-purpose eIDAS tooling already covers. All licences
below are as reported by `gh api -X GET search/repositories`; the two marked ✅ were additionally
byte-read from `raw.githubusercontent.com`.

| Agent / tool | Licence | ★ | Pushed | What it does, and why it is on this plane |
|---|---|---|---|---|
| [juraj-jumic/eidas-validator](https://github.com/juraj-jumic/eidas-validator) | **MIT** ✅ (1.068 B, sha `ae935aa332c4`) | 0 | 2026-10-12 | Plain-language validator for qualified e-signatures in PDFs, **built on EU DSS**. Milestone M1 = trusted lists. Emits `--engine-report` DSS XML for the technical view. **Its own README: "MIT. EU DSS is LGPL-2.1 and is used unmodified as a library; see NOTICE."** |
| [toresoft/sign-verify](https://github.com/toresoft/sign-verify) | **GPL-3.0** | 0 | 2026-11-07 | REST service for eIDAS signature verification (PAdES, CAdES, XAdES, JAdES, ASiC), built on EU DSS. The same engine as the row above, **wrapped under copyleft instead of MIT** — see `intel/trends.md` N105. |
| [vystydp/signinspector](https://github.com/vystydp/signinspector) | **MIT** | 0 | 2026-05-17 | Browser-side validation of digitally signed PDFs including eIDAS/PAdES. Runs client-side, so the document never leaves the operator's machine. |
| [gmb-lib/go-validation-answer](https://github.com/gmb-lib/go-validation-answer) | **MIT** | 0 | 2026-11-17 | Normalises qualified signature-validation reports into one stable wire-ready answer. The glue you need when two authorities hand back different report dialects. |
| [DanBondarenko/digidocpp-rs](https://github.com/DanBondarenko/digidocpp-rs) | **Apache-2.0** | 4 | 2026-11-30 | Safe Rust bindings to `libdigidocpp`: create and validate eIDAS signatures in ASiC-E/XAdES containers. Pushed two days before this pass. |
| [brifle-de/ex_crypto_sign](https://github.com/brifle-de/ex_crypto_sign) | **MIT** | 2 | 2025-12-15 | Elixir library to create and validate XAdES signatures. |
| [Avenged/TSLSpain.QualifiedTrustList](https://github.com/Avenged/TSLSpain.QualifiedTrustList) | **MIT** | 0 | 2025-07-07 | Accesses and parses the **Trusted Service List** of qualified trust providers. The piece that answers "is this seal from an authority I must accept?" |
| [Haivan160001/regulation-search](https://github.com/Haivan160001/regulation-search) | **MIT** | 1 | 2026-08-31 | Local RAG over **UNECE vehicle regulations**, answering with the exact citation (Annex, paragraph, page). German-language description. The only retrieval agent in this KB that cites regulation text positionally rather than paraphrasing it. |
| [RevTpark/vahan-scraper](https://github.com/RevTpark/vahan-scraper) | **NONE** ⚠️ | 11 | 2026-04-22 | Scraper for India's **VAHAN** registry. The only artefact found anywhere touching the Indian end of this plane — and it has **no licence**, so it is unusable in a client deliverable. |

**Nine real rows. Nine real repos. One of them is the duty; eight are the seal and the registry around
it.** No row here is a header, a template or an example. If the table looks short for a plane this large,
that is the plane, not the table.

### What is NOT here, searched and empty

- **No MCP tier at all.** Three independent queries return 0 (table above). Every other plane in this KB
  has at least a toy MCP server; this one has none.
- **Nothing that validates an IVI document against its XSD and reports *which field* fails.** The schema
  is published (IVI 2.0, 2026-09-28, on the EUCARIS portal); no repo consumes it as a conformance check.
- **Nothing that reconciles an eCoC against a national register.** That is the entire business process at
  first registration, in every one of the five regions, and open supply is zero.
- **Nothing on the Chinese, Japanese or Indian instruments.** `合格证` 468 repos / `出厂合格证` 17 /
  `完成検査` 4 / `Form 22 vahan` 0 — and every single ranked hit is a false positive. See
  `intel/trends.md` N108 for the collision mechanisms, which are now a reproducible result.

## 🔎 New on 2026-12-01 (**tenth pass**) — the **crash-record** plane (EDR / DSSAD): the agent tier is **empty**, the acronym belongs to another industry by 8,828 to 27, and the regulated artifact has **no open-source reader anywhere on Earth**

**What was measured.** This plane is the vehicle's own memory of a collision: what it must record, who
may read it, and in what format. It was **virgin** in this KB before today — census over 17,814 lines
of Markdown returned `R160` 0, `R169` 0, `2022/545` 0, `Part 563` 0, `GB 39732` 0, `crash data` 0,
`Crash Data Retrieval` 0, `CDR` 0, `black box` 0, `triggering threshold` 0, `delta-v` 0, `J1698` 0,
`asammdf` 0, `MF4` 0, `forensic` 0, `chain of custody` 0. Exactly **one** line mentioned it:
`intel/trends.md:2379`, which lists "**EDR mandatory 7 Jan 2026**" among dated obligations and then
never builds the plane. **This KB announced the duty eleven days ago and never read it.** Five weeks
before it bit, nobody here had named the instrument.

### 🔴 The headline, and it is a correction to this KB's own line

The one line we had is **underspecified in exactly the way that makes a team build the wrong thing**.
There is not one EDR regulation; there are **two, split by vehicle category**:

| Category | UN instrument | EU route (secondary-grade) | Dates reported |
|---|---|---|---|
| **M1 / N1** (cars, light vans) | **UN R160** | Delegated Reg **(EU) 2022/545** | earlier phase; exact M1 dates **not established this pass** |
| **M2 / M3 / N2 / N3** (buses, coaches, heavy trucks, tractors) | **UN R169** — *not R160* | Reg **(EU) 2024/2220**, published Oct 2024 | **new types 7 Jan 2026** · **all new vehicles 7 Jan 2029** |

Both hang off Regulation (EU) **2019/2144** (GSR2). The EU heavy-vehicle act requires UN R169 **plus its
own Articles 3, 4 and 5** on data retrieval, privacy and security of data.

**Several vendor pages apply R160 to trucks. That is wrong, and it is the expensive kind of wrong** — a
supplier who certifies a coach against R160 has certified against the light-vehicle standard. Our own
trends line named neither the category nor the instrument, so it could not have caught this.

### 🔴 The agent tier: not thin — *zero*

Searches run first-hand against `search/repositories`, both `sort=stars` and `sort=updated`:

| Query | Total repos | Verdict |
|---|---|---|
| `crash report automation insurance agent` | **0** | nothing exists |
| `automotive compliance agent regulation LLM` | **0** | nothing exists |
| `crash data retrieval vehicle` | **0** | nothing exists |
| `accident reconstruction vehicle open source` | **0** | nothing exists |
| `J1698` (the SAE EDR standard) | **0** | nothing exists |
| `vehicle forensics telematics crash evidence` | **0** | nothing exists |
| `crash pulse delta-v vehicle` | **0** | nothing exists |
| `vehicle crash reconstruction simulation` | **1** | 0★, unlicensed, academic |
| `"event data recorder" vehicle` | **27** | max **1★**; student Arduino/PIC projects |

**Nine of these ten queries are the regulated artifact itself.** Seven return nothing at all.

### The nearest real agent-tier artifacts — *none of them is on-plane*

Every row URL-verified with `git ls-remote`; every licence **byte-read** from `raw.githubusercontent.com`
with size and `sha256` prefix. Stars and `pushed_at` from the search API.

| Repo | Licence (byte-read) | ★ | Pushed | What it is |
|---|---|---|---|---|
| [Haivan160001/regulation-search](https://github.com/Haivan160001/regulation-search) | **MIT** 1,068 B `d06dab238ba2` | 1 | 2026-08-31 | Local RAG over **UNECE vehicle regulations**, answering with an exact citation (Annex, paragraph, page). The only artifact found anywhere that targets the instrument *text* — and it is a 1★ side project |
| [colecrouter/ecu-explorer](https://github.com/colecrouter/ecu-explorer) | **GPL-3.0** 32,226 B `d1f8b716e612` | 6 | 2026-11-16 | ROM analysis, real-time ECU telemetry and calibration monorepo |
| [sparesparrow/mia](https://github.com/sparesparrow/mia) | **MIT** 1,065 B `f831d622e2ba` | 3 | 2026-11-29 | Vehicle telemetry/IoT platform (ESP32, RPi, C++17 core) that exposes **MCP tools** |
| [Zenotech-bv/teslafi-mcp](https://github.com/Zenotech-bv/teslafi-mcp) | **MIT** 1,068 B `3e0c0a295fcf` | 2 | 2026-11-13 | MCP server over the TeslaFi API: live status, drive and charge history |
| [Rakhi260/Agentic-Vehicle-Copilot](https://github.com/Rakhi260/Agentic-Vehicle-Copilot) | **MIT** 1,064 B `e67a817ad996` | 0 | 2026-11-11 | RAG + FAISS multi-agent vehicle **diagnostic** copilot |
| [Poisson48/SocketSpy](https://github.com/Poisson48/SocketSpy) | **GPL-3.0** 35,148 B `8b1ba204bb69` | 0 | 2026-06-03 | Linux CAN analysis platform: live monitor, DBC decode, Lua scripting |
| [watermj/agentic-diagnostic-assistant](https://github.com/watermj/agentic-diagnostic-assistant) | **NONE** — absence proved over 2 branches × 9 filenames | 0 | 2026-10-23 | LLM vehicle diagnostics with tool calling and human-in-the-loop |
| [nicanornicolas/autoxpress-agent](https://github.com/nicanornicolas/autoxpress-agent) | `NOASSERTION` → **PROPRIETARY** 2,830 B `2453be727d24` | 1 | 2026-03-12 | ⛔ Service-advisor agent. Its LICENSE is titled **"# PROPRIETARY SOFTWARE LICENSE NOTICE"**, "All rights reserved" — **not open source, do not build on it** |

Seven real rows plus one explicit do-not-use. **Not one of them reads an EDR record.** The genre that
exists is the *diagnostic copilot*; the genre the regulation demands does not exist.

### The only two licensed repos in the entire automotive-EDR namespace

| Repo | Licence (byte-read) | ★ | Pushed | What it is |
|---|---|---|---|---|
| [Ganesh-645/Automotive-Black-Box-EDR](https://github.com/Ganesh-645/Automotive-Black-Box-EDR) | **MIT** 1,062 B `9189676a7e0e` | 1 | 2026-06-15 | ESP32 EDR: crash detection, SD-card logging, MQTT. **The most-starred repo in the whole plane, at one star** |
| [SanketMahakalkar/Car-Black-box](https://github.com/SanketMahakalkar/Car-Black-box) | **MIT** 1,072 B `7878a7097c92` | 0 | 2026-02-12 | PIC16F877A recorder: speed, gear shifts, collision events |

Of 27 repos matching `"event data recorder" vehicle`, **two carry a licence file.** The rest are
unlicensed coursework. Sorted by `pushed_at` the live ones (Sep–Nov 2026) are all 0★ PIC/Arduino builds
— so the namespace is not *abandoned*, it is **permanently a classroom**: new entrants arrive monthly
and none of them is building the regulated artifact.

### 🔴 The instrument defect of this pass: **never search the acronym**

`EDR` in 2026 is **Endpoint Detection and Response**, and the security meaning owns the namespace:

| Query | Total | Top of the ranking |
|---|---|---|
| `EDR` | **11,288** | `SnailSploit/Claude-Red` 11,776★ · `matro7sh/BypassAV` 3,495★ · `ComodoSecurity/openedr` 2,759★ · `optiv/ScareCrow` 2,893★ |
| `EDR in:name` | **8,828** | `tsale/EDR-Telemetry` 2,008★ · `netero1010/EDRSilencer` 1,921★ · `tkmru/awesome-edr-bypass` 1,610★ · `Tsuzat/Edra` 680★ (*a Svelte rich-text editor*) |
| `"event data recorder" vehicle` | **27** | max 1★ |

**Zero automotive repos in the top ten of either sort.** The ratio against the automotive meaning is
about **8,828 : 27**. And `DSSAD` — UNECE's acronym for the Data Storage System for Automated Driving,
the EDR's sibling required alongside automated driving — returns **76 repos that are all keyboard
mash**: `dssad`, `dssads`, `adsasd`, `d-sa-da-s`. **Not one is real.**

This is a **third distinct collision class**, and the two earlier defences both fail against it:

- `\b` word boundaries (pase 19's fix for `ELD`/`MES`) do nothing — `EDR` *is* the whole token.
- Reading the description (pase 19's fix for metaphor appropriation, `tachograph agent`) does nothing
  for `DSSAD`, because the description **is literally** `dssad`.

The only defence is to **search the expanded phrase**. The automotive crash-record namespace is
reachable *exclusively* through `"event data recorder"`. Any pass that searches `EDR` on this plane
will measure the security industry and report it as automotive supply.

## 🔎 New on 2026-12-01 (**ninth pass**) — the **driver-hours / tachograph** plane: the mature implementation is AGPL, the permissive tier is three weeks old, and two repos prove a root-file licence check is worthless

**Plane:** driver hours, duty time and the tachograph record (EU `.DDD`, US ELD, BR cronotacógrafo,
IN VLTD, JP 改善基準告示). **Virgin by whole-word control grep** before any search, over 16,748 lines:
`tachograph` 0, `hours of service` 0, `DDD` 0, `AETR` 0, `165/2014` 0, `HOS` 0, `driver fatigue` 0,
`cabotage` 0, `axle` 0, `weighbridge` 0, `IFTA` 0, `smart tachograph` 0, `Stoneridge` 0, `VDO` 0,
`digital tachograph` 0, `remote.*download` 0. **Declared NOT virgin instead of resold:** `recall` 60,
`odometer` 23 (both already have tiers — see the recall/MCP tier above and the mileage-integrity gap),
`DMS` 78, `warranty` 34, `homologation` 19, `FMCSA` 2 (two passing mentions in AV rulemaking counts).
**Substring traps caught and discarded:** a first census put `ELD` at 228 and `MES` at 401 — `ELD`
matches "fi**eld**"/"w**eld**ed" and `MES` matches "ti**mes**"; with word boundaries they are **1 and 2**,
and the single `ELD` hit is this KB's own note about that very trap. `weigh` 93 is "weight".

**28/28 URLs live** (`git ls-remote`, 0 dead, cross-checked against the diff); **24 repos' licence state established by byte-read** (19 licence files read with `sha256`; 5 absences proved over 2 branches × 9 filename variants); metadata from `gh api -X GET search/repositories`.

### 🔴 Two repos, mirror-image licence failures, and a root-file check scores them identically

This is the sharpest instance of the licence gate this fleet has found, because the two cases fail in
**opposite directions** and **every cheap check ranks them the same**:

| Repo | What a root-file check sees | What GitHub's API label says | What the bytes say | Verdict |
|---|---|---|---|---|
| [jugglingcats/tachograph-reader](https://github.com/jugglingcats/tachograph-reader) | **no LICENSE** (2 branches × 9 filename variants, all 404) | `license: None` | **a complete MIT grant in `README.md` lines 60–66** — permission clause, "included in all copies", full warranty disclaimer, `Copyright (C) 2014-2020 Alfie Kirkpatrick` | ✅ **USABLE** |
| [Yasuke2000/tachoviewer](https://github.com/Yasuke2000/tachoviewer) | `LICENSE` **present**, 3,448 B | `NOASSERTION` | **Business Source License 1.1** (`934eba2b7d87`) — Licensor David Delporte, Additional Use Grant *"non-commercial purposes"* only, **Change Date 2036-04-17**, Change License MIT | ❌ **NOT open source for ten more years** |

Read that table twice. The repo with **no licence file** is the one Globant can ship. The repo with a
licence file is **source-available, non-commercial**, and does not become MIT until **April 2036**.
"Does a LICENSE file exist in the root?" gets both wrong. "What does the API say?" returns the same
useless token (`None`/`NOASSERTION`) for both. Only reading the **whole repo surface as bytes**
separates them — and it separates them into opposite verdicts. The eight-to-ten failure forms logged
in earlier passes (absence, abbreviation, metadata-only, out-of-root, three-in-one, damaged body,
template-without-holder, delegation-to-a-404) were all *one-directional*: the check was too generous.
**This pair is bidirectional**, and it is why `jugglingcats` — at **94★ the most-starred repo in the
entire plane** — would have been thrown away by every automated scan, including GitHub's own.

### 🔴 `NOASSERTION` returned three different answers in one window, and none of them was open source

| Repo | API label | Bytes read | Reality |
|---|---|---|---|
| [Yasuke2000/tachoviewer](https://github.com/Yasuke2000/tachoviewer) | `NOASSERTION` | 3,448 B `934eba2b7d87` | **BSL 1.1**, non-commercial, converts 2036-04-17 |
| [olegbacalu-maker/tachoplan](https://github.com/olegbacalu-maker/tachoplan) | `NOASSERTION` | 830 B `3a4e8b2b14bb` | **"All rights reserved"** — a bare proprietary notice |
| [QuecPython/AIS-140](https://github.com/QuecPython/AIS-140) | `NOASSERTION` | 610 B `d4b4d4869c66` | **Quectel Wireless Solution proprietary**, "All Rights Reserved" |

Compare the education KB's pass 19, where `NOASSERTION` resolved to MIT, LGPL and LGPL-with-a-404.
There the label was *noisy*. **Here it is noisy and the noise is all in one direction: 3 of 3 are
not open source.** The label is not data in either KB, but it is not even reliably *mis*-leading in a
consistent way — so it can never be used as a prior. Only the byte-read counts.

### The plane's actual supply — permissive tier (what Globant can build on)

| Repo | Licence (byte-read) | ★ | Pushed | What it is |
|---|---|---|---|---|
| [Syax89/DDDTachograph_Reader](https://github.com/Syax89/DDDTachograph_Reader) | **MIT** 1,063 B `dd8709ad37f8` | 18 | 2026-11-13 | `.DDD` analyser: full decoding **plus digital-signature verification** |
| [way-platform/tachograph-go](https://github.com/way-platform/tachograph-go) | **MIT** 1,081 B `f3fe3e99f1c9` (Way Data Technologies Oy) | 17 | 2026-10-14 | Go SDK for `.DDD` files — the only one with a corporate copyright holder |
| [flespi-software/TachoBox](https://github.com/flespi-software/TachoBox) | **MIT** 1,063 B `6ec1796d8b0e` | 3 | 2026-11-10 | Web `.DDD` viewer **with an EU 561/2006 drivers'-hours compliance engine** |
| [assettrackhq/dddparser](https://github.com/assettrackhq/dddparser) | **MIT** 1,079 B `1c8834c1319e` | 1 | **2026-11-30** | Parse **and verify** `.DDD`: driver cards + vehicle units, Gen1/Gen2 — pushed yesterday |
| [rucinpk/driver-hours](https://github.com/rucinpk/driver-hours) | **Apache-2.0** 11,358 B `cfc7749b96f6` | 0 | 2026-09-17 | Pure-Python **561/2006 *and* 2002/15/EC** engine: shifts, breaks, violations |
| [CSOAI-ORG/meok-eu-mobility-package-mcp](https://github.com/CSOAI-ORG/meok-eu-mobility-package-mcp) | **MIT** 1,090 B `877954ab0553` | 0 | 2026-10-08 | **The only MCP server in the plane**: 561/2006 hours + the 4-week return-to-base rule |
| [Cautus76/tachograph-card-downloader](https://github.com/Cautus76/tachograph-card-downloader) | **MIT** 1,065 B `b4122c0a67a7` | 0 | 2026-09-02 | Experimental Python **driver-card downloader**, Gen1 and Gen2 |
| [kampkelly/ELDTripTracker](https://github.com/kampkelly/ELDTripTracker) | **MIT** 1,074 B `17ff50fccb37` | 2 | 2026-02-22 | Django/React US ELD trip planner + log sheets (see the NA note below) |

Eight permissive rows, all verified. **Five of the eight were pushed in the last 90 days and four in
the last 60** — this is a tier that did not exist when this KB was started.

### 🔴 Maturity runs *opposite* to permissiveness — which inverts the shape of every earlier plane

| Repo | Licence (byte-read) | ★ | Pushed | Why it matters |
|---|---|---|---|---|
| [traconiq/tachoparser](https://github.com/traconiq/tachoparser) | **AGPL-3.0** 34,260 B `00352ab19865` | **62** | 2026-11-02 | **The most complete implementation in the plane**: VU *and* driver-card data, **Gen1, Gen2 and Gen2 v2** |
| [mbolaric/esm-parser](https://github.com/mbolaric/esm-parser) | **GPL-3.0** 35,149 B `3972dc9744f6` | 0 | 2026-10-23 | `.DDD` parsing library, actively pushed |
| [OCA/fleet](https://github.com/OCA/fleet) | **AGPL-3.0** 34,523 B `0d96a4ff68ad` | 62 | 2026-11-28 | Odoo Community Association fleet modules — the vertical hook |

In **healthcare c16, travel c18 and education c19** the shape was: *permissive substrate, unlicensed
or absent domain layer.* **This plane is the reverse.** The domain layer is MIT and alive; the
**mature, feature-complete** implementation is the one under the hardest copyleft in the fleet
(AGPL-3.0 — network clause). So the engagement decision flips too: the cheap path is not "take the
mature thing", it is "take the young permissive thing and pay to finish it", because
Gen2 v2 support is exactly what `tachoparser` has and the MIT tier mostly does not.

> **Note on the AGPL pair:** `tachoparser` 34,260 B and `OCA/fleet` 34,523 B carry the **same SPDX
> label and differ by 263 bytes**. Same lesson as the Apache-2.0 control below: the label does not
> identify the grant, and neither does the byte count.

### ❌ No grant at all — and one of them is the plane's most-complete unlicensed artefact

| Repo | Licence probe result | ★ | Pushed | What is locked up |
|---|---|---|---|---|
| [Kinglong84/TachoVision-Pro](https://github.com/Kinglong84/TachoVision-Pro) | **no file**, 2 branches × 9 names | 4 | 2026-10-20 | `.DDD` card analyser citing Reg. CE 561/2006 directly |
| [shayanmohd/dutyclock](https://github.com/shayanmohd/dutyclock) | **no file**, 2 branches × 9 names | 0 | 2026-10-18 | Offline hours countdowns for **561/2006, AETR, van and GB rules** — the only repo naming all four regimes |
| [reubenshaffer2/openeld](https://github.com/reubenshaffer2/openeld) | **no file**, 2 branches × 9 names | 9 | 2018-11-07 | "A fully open ELD for drivers of CMVs" — the only serious open ELD attempt, **dead eight years** |
| [jbr121/CRONOTACOGRAFOS](https://github.com/jbr121/CRONOTACOGRAFOS) | **no file**, 2 branches × 9 names | 1 | 2026-11-29 | `CronotaScan` — **analogue** cronotacógrafo disc reader (PGI Univali, Brazil) |

### 🌏 LATAM and APAC supply — it exists, and that is itself the finding

| Repo | Licence (byte-read) | ★ | Pushed | Region / note |
|---|---|---|---|---|
| [lfeabreu/cronotacografoAPI](https://github.com/lfeabreu/cronotacografoAPI) | **GPL-3.0** 35,149 B `3972dc9744f6` | 0 | 2024-01-29 | **LATAM** — API over INMETRO's cronotacógrafo register |
| [mcp-dir/inmetro_cronotacografo-mcp](https://github.com/mcp-dir/inmetro_cronotacografo-mcp) | **MIT** 1,081 B `a62afa7c449a` | 0 | 2026-08-30 | **LATAM** — MIT *wrapper*, but **platform-hosted, pay-per-query with prepaid credits**: the licence is free, the service is not |
| [QuecPython/AIS-140](https://github.com/QuecPython/AIS-140) | **Quectel proprietary** 610 B `d4b4d4869c66` | 3 | 2025-04-30 | **APAC** — the only AIS-140 protocol implementation found, and it is a vendor SDK |

Earlier passes recorded a "zero LATAM-origin supply" finding and then withdrew it. **This plane
confirms the withdrawal was right**: there are three Brazil-origin artefacts, one of them pushed two
days ago. But the shape is unflattering — **2 of 3 have no usable grant or no free service**, and the
one GPL artefact is a register lookup, not a compliance engine.

### 🃏 The collision in this plane is *semantic*, not substring — so word boundaries cannot save you

`tachograph agent` returns **2 repos. Both are AI-agent dashboards.**

| Repo | Licence | ★ | What it actually is |
|---|---|---|---|
| [kosako/tachograph](https://github.com/kosako/tachograph) | MIT | 0 | "A compact instrument cluster **for your coding agents** (Claude Code / Codex)" |
| [Minkhanov/tacho-arkiv](https://github.com/Minkhanov/tacho-arkiv) | MIT | 0 | "A tachograph **for AI agents** on Arkiv: leased authority, sealed records" |
| [noirebox/noirebox](https://github.com/noirebox/noirebox) | MIT | 3 | "The **flight data recorder for AI agents**" — returned by `fleet compliance agent LLM` |
| [agentdesktop-dev/agentdesktop](https://github.com/agentdesktop-dev/agentdesktop) | Apache-2.0 | 189 | Top hit for `fleet management open source`: "management layer **for AI tools across a desktop fleet**" |

> ⚠️ **The licences in this one table are GitHub API labels, not byte-reads.** These four repos
> are listed only to document the collision — none is automotive, so none was licence-probed. Given
> what this same pass found about `NOASSERTION`, do not rely on those four labels for anything.

Four instances, one window. Travel's `IMO`/`port` and education's `508B`-inside-a-sha256 were
**substring accidents**, killable with `\b`. **This is deliberate metaphor appropriation**: in 2026 the
vocabulary of vehicle recorders and fleets has been borrowed wholesale by AI-agent observability
tooling. `\btachograph\b` matches these *correctly*. The only filter that works is **reading the
description**, which means this class of false positive cannot be automated away the way the last two
planes' could.

### The agentic layer in the actual domain is one repo

`tachograph remote download` → **0 repos.** `driver card tachograph fleet compliance mcp` → **0 repos.**
The entire agentic surface of a regime covering millions of drivers is
[meok-eu-mobility-package-mcp](https://github.com/CSOAI-ORG/meok-eu-mobility-package-mcp) (MIT, **0★**,
one month old). Contrast the same window: `tachograph` overall returns **155** repos. **The plane is
not unpopulated — it is populated with parsers and empty where the judgement is.**


## 🔎 New on 2026-11-30 (**eighth pass**) — the **periodic-inspection / roadworthiness (PTI)** plane: **the regulator is the open-source vendor**, and the one unlicensed component is the one that mints the certificate

**Window:** 2026-11-30 ~19:40–20:30Z. **Virgin by control grep over the cloned corpus** (`grep -roEw`,
whole-word, so the substring trap that bit the fourth, sixth and seventh passes is excluded):
`PTI` 0, `MOT` 0, `ITV` 0, `VSOC` 0, `SGO` 0, `RAPEX` 0, `PUC` 0, and case-insensitively
`roadworthiness` 0, `periodic technical inspection` 0, `vehicle inspection` 0, `verificación vehicular` 0,
`revisión técnica` 0, `inspección técnica` 0, `emissions inspection` 0, `smog check` 0,
`roadside inspection` 0, `market surveillance` 0, `in-service conformity` 0, `conformity of production` 0,
`field action` 0, `safety gate` 0, `campaign number` 0, `shaken` 0 — **against** `OBD` 53, `NHTSA` 63,
`VIN` 50, `R156` 35, `CSMS` 32 (and note `CSMS` here means *Charging Station* Management System from the
second pass, **not** the R155 Cyber Security Management System — a live homonym inside this KB).

**Why this plane and not another.** This KB already knows **who may read the vehicle** (Layer O, SOVD /
diagnostic access) and **who may change its software** (Layer P, SUMS / UNECE R156). It had never measured
**who must re-verify the vehicle after it is sold, and on what evidence** — the only moment in a vehicle's
life when a *third party who is neither the OEM, the dealer nor the owner* is legally required to inspect
it. That is the PTI plane, and it was at zero under every name it goes by, in four languages.

### The headline: the station-side tier is **not** empty, and the publisher is a national regulator

Five previous passes of this KB recorded an empty platform tier and concluded the layer did not exist. **On
this plane that conclusion would have been wrong.** The UK's **DVSA** — the Driver & Vehicle Standards
Agency, the regulator that runs the MOT — publishes its vehicle-testing estate on GitHub under **MIT**, and
is still pushing to it today. All licences below were **byte-read** from `raw.githubusercontent.com`
(HTTP 200, the method this KB uses because `github.com` returns 403 through this session's proxy), and all
26 URLs in this pass were probed with `git ls-remote` → **26/26 live**.

| 🆕 Repo | Licence (byte-read) | ★ | Last push | What it is |
|---|---|---|---|---|
| [dvsa/cvs-app-vtm](https://github.com/dvsa/cvs-app-vtm) | **MIT** (`master/LICENSE`) | 9 | 2026-11-30 | Angular front end for managing vehicle **and test** information — the tester's screen |
| [dvsa/cvs-svc-defects](https://github.com/dvsa/cvs-svc-defects) | **MIT** (`master/LICENSE`) | 0 | 2025-02-21 | **The defect taxonomy used when testing vehicles.** The machine-readable fail-reason catalogue of a national regime |
| [dvsa/cvs-svc-technical-records](https://github.com/dvsa/cvs-svc-technical-records) | **MIT** | 4 | 2025-07-18 | Vehicle technical-record microservice |
| [dvsa/cvs-svc-test-results](https://github.com/dvsa/cvs-svc-test-results) | **MIT** (file) / `ISC` (package.json) | 2 | 2025-09-11 | Test-result management. **Licence file and metadata disagree — see N96** |
| [dvsa/cvs-svc-enquiry](https://github.com/dvsa/cvs-svc-enquiry) | **MIT** | 0 | 2025-10-13 | Vehicle and test information enquiry service |
| [dvsa/cvs-tsk-update-test-stations](https://github.com/dvsa/cvs-tsk-update-test-stations) | **MIT** | 2 | 2025-06-16 | Keeps the **test-station** register in sync |
| [dvsa/mot-public-api](https://github.com/dvsa/mot-public-api) | **MIT** (`master/LICENSE`) | 7 | 2026-03-27 | The MOT public API |
| [dvsa/hvt-assurance-acceptance-testsuite](https://github.com/dvsa/hvt-assurance-acceptance-testsuite) | **MIT** | 0 | 2026-05-07 | Assurance acceptance suite for **Heavy Vehicle Testing** |
| [dvsa/cvs-svc-authoriser](https://github.com/dvsa/cvs-svc-authoriser) | **MIT** (file) / `ISC` (package.json) | 0 | 2026-11-27 | API-gateway custom authoriser. **Same file/metadata disagreement** |
| ⚠️ [dvsa/cvs-svc-doc-gen](https://github.com/dvsa/cvs-svc-doc-gen) | **NONE — no licence at all** | 0 | 2026-11-27 | **Produces test certificates and Ministry plates.** See below |

### The open/closed line is drawn at exactly one component, and it is not about money

`cvs-svc-doc-gen` was probed for a licence grant on **three branches × five filenames** plus its package
metadata. Every probe is a verified negative:

```
main/LICENSE 404   main/LICENSE.md 404   main/LICENCE 404   main/LICENSE.txt 404   main/COPYING 404
master/* 404 (all five)        develop/* 404 (all five)
master/package.json 200  →  "license": ABSENT      develop/package.json 200  →  "license": ABSENT
```

Twelve of the thirteen repos measured carry a real MIT `LICENSE` file. **The one that does not is the one
that mints the legal document.** Everything that *measures* the vehicle is MIT; the thing that *issues the
certificate and the Ministry plate* carries no grant. This is a **new form** of the pattern this KB has
now recorded four times as "permissive tool, paid register" (fifth pass, sixth pass, seventh pass): here
the boundary is not a subscription, it is **the legal authority to issue the document**. Nobody is selling
you the certificate generator — they simply have not granted you the right to run it. **For an engagement
this is the better news of the two:** a paid register cannot be substituted, but a document generator can
be rewritten, and the taxonomy you need to drive it (`cvs-svc-defects`) *is* MIT.

### The citizen side of the same plane is **inverted**: copyleft where the regulator is permissive

The tier a private workshop, a fleet or a consumer would actually use — read the car, predict whether it
will pass — exists, is busy, and is **majority copyleft**. Of nine repos measured, **six are GPL and three
are MIT**:

| 🆕 Repo | Licence (byte-read) | ★ | Last push | What it does on this plane |
|---|---|---|---|---|
| [barracuda-fsh/pyobd](https://github.com/barracuda-fsh/pyobd) | **GPL-2.0** | 1,291 | 2026-11-27 | The flagship of the tier. OBD-II diagnostic tool, actively maintained |
| [provrb/obdium](https://github.com/provrb/obdium) | **GPL-3.0** | 508 | 2026-11-30 | Rust/ELM327. Readiness for both compression- and spark-ignition, offline VIN decode. **Pushed today** |
| [Foadsf/OpenOBD](https://github.com/Foadsf/OpenOBD) | **GPL-3.0** | 39 | 2026-11-01 | Android/ELM327, **no network permission**. Readiness since-clear *and* this-drive-cycle |
| [SenseiIssei/Caruspex](https://github.com/SenseiIssei/Caruspex) | **MIT** | 10 | 2026-11-25 | C++20/Qt6, OBD-II **and OBD-on-UDS**. Plain-language readiness + PDF workshop report |
| [speed785/open-mechanic](https://github.com/speed785/open-mechanic) | **MIT** | 61 | 2026-08-29 | OBD-II adapter + Claude API → plain-English diagnosis. **The agent row of this tier** |
| 🎯 [Garcy99/OpenOBD](https://github.com/Garcy99/OpenOBD) | **MIT** | **0** | 2026-11-27 | **The only repo in the tier that names the regimes:** emission-readiness verdict for **smog check / ITV / MOT**, Mode 06, PDF pre-inspection report, **odometer and VIN consistency across modules** |
| [alexfare/pyobd](https://github.com/alexfare/pyobd) | **GPL-2.0** | 0 | 2026-11-29 | Readiness monitors + Mode 06, cross-platform rework |
| [jeffcaldwellca/elm327-obd](https://github.com/jeffcaldwellca/elm327-obd) | **GPL-2.0** | 1 | 2026-10-01 | Python TUI; readiness monitors, Mode 22 PIDs |
| [liviu-hariton/obdaryn](https://github.com/liviu-hariton/obdaryn) | **GPL-3.0** | 0 | 2026-11-15 | **Read-only by design**; estimates likelihood of passing the emissions check |

**The constraint this puts on an engagement, stated plainly:** on the citizen side of this plane
**permissive-and-proven does not exist.** You choose between *permissive and unproven*
(`Garcy99/OpenOBD`, ★0, three days old — the only repo that models the actual inspection regimes) and
*proven and copyleft* (`barracuda-fsh/pyobd` ★1,291, `provrb/obdium` ★508). This is the mirror image of
the regulator side, in the same week, on the same plane — and it is the first time this KB has measured
both sides of one plane and found the licence gradient running in **opposite** directions.

### The recall tier appeared in the last eight weeks, in MCP form, exactly as the EU moves to require it

The European Parliament's position on the roadworthiness revision lists **airbag checks and mandatory
recall checks** among the changes (see `intel/market.md`, EMEA). An agent tier for precisely that check
materialised in the last two months and is **MIT across the board** — but every row is ★0, so this is a
real tier of unproven parts, labelled as such:

| 🆕 Repo | Licence (byte-read) | ★ | Last push | Role |
|---|---|---|---|---|
| [theluckystrike/nhtsa-vehicle-recalls-vin-mcp](https://github.com/theluckystrike/nhtsa-vehicle-recalls-vin-mcp) | **MIT** | 0 | 2026-11-27 | **MCP server**: VIN → NHTSA recalls, VIN decode, safety ratings. The agent-facing contract for the recall check |
| [thartmannsgruber-ai/eu-product-safety-engine](https://github.com/thartmannsgruber-ai/eu-product-safety-engine) | **MIT** | 0 | 2026-11-24 | **EU Safety Gate / RAPEX / GPSR** screening — the EMEA counterpart register |
| [CrispPointStudio/nhtsa-recalls-api](https://github.com/CrispPointStudio/nhtsa-recalls-api) | **MIT** | 0 | 2026-10-13 | JSON REST API over NHTSA recalls by year/make/model |
| [suncal/recall-radar](https://github.com/suncal/recall-radar) | **MIT** | 0 | 2026-10-07 | Recall intelligence over six free government APIs (CPSC, NHTSA, FDA…) |
| ⛔ [amattu2/NHTSA-wrapper](https://github.com/amattu2/NHTSA-wrapper) | **AGPL-3.0** | 2 | 2025-03-02 | PHP NHTSA/VIN wrapper. **AGPL — do not put it in a hosted deliverable** |

### Honest negatives this pass — searched, found nothing usable, written down

- **An independent (non-regulator) inspection-station platform does not exist in open source.** Three
  candidates were probed and all three fail the bar: `thomstan/Auto-check-vehicle-inspection-system`
  (★0, **no licence**), `salman-devX/AutoNova` (★0, **no licence**),
  `Mahrozr0amzan/autocheck-pakistan-pro` (★0, **no licence**). Live URLs, but ★0 *and* unlicensed is not
  a foundation. **The only credible station-side estate on this plane is the regulator's own** — which is
  the headline, arrived at from the opposite direction.
- **No open source for inspection-lane test equipment.** Roller brake testers, headlamp aim, emissions
  benches: no repository found that speaks to the hardware or to a national lane protocol. The ANPR layer
  exists but is adjacent, not statutory — `marvinraichur/ANPR` (**MIT**, ★0, 2026-10-15) does YOLO plate
  detection plus Tesseract OCR aimed at **vehicle-age and PUC compliance** checking, which is the India
  enforcement workflow, not the lane.
- **No agent for the thing the industry is actually asking for.** Aftermarket suppliers argue PTI should
  verify that a mandated ADAS system is *present, calibrated and able to perform its function* rather than
  re-run type approval. **No repository implements that check.** It is the clearest build-not-buy gap on
  this plane.
- **China's annual inspection (年检 / nianjian) reform: not found.** Searched; English-language results
  returned nothing on a 2026 reform. Recorded as an **informed gap**, not as coverage. A Chinese-language
  leg is the next step and should not be skipped — APAC regulation on this plane is where the volume is.

## 🆕 What changed on 2026-11-28 (**fourth pass**) — the **virtual-engineering / co-simulation** plane: the agent layer here **exists**, and it formed around the tools the client already pays for

**Window:** 2026-11-28 ~22:30Z. Plane chosen by control grep against all eight live files before any
search ran: `FMI` 0, `Modelica` 0, `OpenModelica` 0, `FMPy` 0, `Capella` 0, `Simulink` 0, `CAE` 0,
`co-simulation` 1, `virtual validation` 0, `scenario-based` 0 — while `AUTOSAR` (59) and `SysML` (15) were
already held. So the **software-architecture** half of model-based development was covered and the
**physics-model / co-simulation** half was empty. Two candidate planes were rejected by probe first:
simulation-for-AV is **already held** (`CARLA` 42, `OpenDRIVE` 36, `esmini` 7, `SUMO` 6 — all real
matches), and dealer/telematics is held (`dealership` 75, `telematics` 53, `Traccar` 17).

**🔴 Substring trap caught before it chose a plane, 3rd consecutive pass.** `ACES` returned 39
case-insensitive hits — of which **38 were `replaces` / `spaces` / `traces` / `places` / `surfaces` /
`interfaces` / `faces`** and exactly one was the aftermarket catalogue standard. `ELV` returned 9 hits,
**all nine** `twelve` / `shelved` / `themselves` / `shelves` / `devuelve` / `resuelven`. Both the
aftermarket-catalogue and the end-of-life-vehicle planes are therefore **virgin ground, not covered** —
recorded here so the next pass can take either. INSPECT THE MATCHES, NEVER THE COUNT.

### 🔴 A-VE1. The plane's structural finding, and it is the **second independent sighting** of a shape this KB first measured in the data-space plane

The agent tier in automotive virtual engineering is **not** missing. It is **large, MIT-dominant, and
attached to proprietary tools** — and it is nearly absent on the open standards underneath. Measured this
pass, stars as of 2026-11-28:

| Agent surface | Stars | Licence (byte-read) | Sits on top of |
|---|---|---|---|
| [mixelpixx/KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | **3,613★** | MIT | KiCad (open) |
| [daobataotie/CAD-MCP](https://github.com/daobataotie/CAD-MCP) | 747★ | MIT | commercial CAD |
| [U-C4N/Autocad-MCP](https://github.com/U-C4N/Autocad-MCP) | 404★ | MIT | **AutoCAD** (proprietary) |
| [Cai-aa/CAD-Agent-Hub](https://github.com/Cai-aa/CAD-Agent-Hub) | 203★ | ✅ MIT (1,063 B, `f53e71e8302c`) | **CATIA, SolidWorks, Siemens NX, Fusion** |
| [hongwenwang36-eng/ANSYS-Workbench-mcp](https://github.com/hongwenwang36-eng/ANSYS-Workbench-mcp) | 118★ | ✅ MIT (1,074 B, `51ca2b6f7baa`) | **Ansys Workbench + MAPDL** |
| [cavoiie/fluent-cfd-skill](https://github.com/cavoiie/fluent-cfd-skill) | 92★ | ✅ MIT (1,065 B, `d46bfea4d6a2`) | **Ansys Fluent / PyFluent** |
| [knewnothing-git/ansys-mcp-server](https://github.com/knewnothing-git/ansys-mcp-server) | 71★ | ✅ MIT (1,085 B, `59ed3fdd1fea`) | Ansys products — ⏸ **stale, HEAD 2025-09-14** |
| [matlab/agentic-toolkit-installer](https://github.com/matlab/agentic-toolkit-installer) | 57★ | ⛔ **NOT open source** — see A-VE2 | **MATLAB + Simulink**, by MathWorks itself |

Against the open FMI / Modelica substrate, the same measurement:

| Agent surface on the **open** standards | Stars | Licence (byte-read) |
|---|---|---|
| [Fraunhofer-IIS/fmugym](https://github.com/Fraunhofer-IIS/fmugym) | 32★ | ✅ MIT (1,126 B, `8e542320c8dd`) — RL ↔ FMU bridge. ⏸ HEAD 2025-09-03 |
| [odeplus/MCP](https://github.com/odeplus/MCP) | 22★ | ✅ MIT (1,080 B, `536c6785f72d`) — MCP server that runs Modelica simulations |
| [superWorldSavior/mcp-modelica](https://github.com/superWorldSavior/mcp-modelica) | 2★ | ✅ MIT (1,065 B, `431d4e7fdea0`) — ⚠️ drives **OpenModelica**, see A-VE3 |
| [afeefkt/agentic-sysmodel](https://github.com/afeefkt/agentic-sysmodel) | 1★ | MIT (API) — requirements → verified OpenModelica model |
| [LasseTy/fmi-mcp](https://github.com/LasseTy/fmi-mcp) | 0★ | MIT (API) — self-described "vibe coded FMI mcp server" |
| [lasttoss/fmi-lab](https://github.com/lasttoss/fmi-lab) | 0★ | MIT (API) — run any FMU through one driver, expose over HTTP |

**The number: the most-starred agent surface on the open FMI/Modelica standards is 22★, and the median of
the six is ≈1.5★ — while the platform beneath them is 1,505★ / 635★ / 602★ / 386★ and the agent layer on
the *proprietary* equivalents runs to 3,613★.**

**Why this is not a repeat of cycle 7.** In the data-space plane (p943) the finding was that *no
Catena-X-native agent framework existed at all* — the layer was simply unbuilt, so "adopt the platform,
build the agent" followed. Here the layer **is** built; it chose the other side. The decisive evidence is
that **MathWorks ships its own MCP server and Agentic Toolkit from the official `matlab` org** — the
proprietary incumbent productised the agent surface before the open ecosystem did. So the rule for this
plane is sharper and it is uncomfortable:

> **The engineering agent your client wants runs on the tool they already pay for.** An automotive
> engineering-AI engagement is wiring agents into MATLAB/Simulink, Ansys and CATIA/NX seats the client
> already owns — *not* into an open Modelica tool chain. The open BSD/MIT **FMI layer** is where the
> *portable* work goes, because it is the only part the client can keep when the tool contract changes.

That split is what P46 is built on, and it is the whole reason P46 separates the *adapter* tier (per-tool,
disposable, often not redistributable) from the *interchange* tier (FMI/SSP, BSD-2/MIT, the deliverable).

### 🔴 A-VE2. **Tenth named form of the licence defect, and the most deceptive one this KB has recorded: BSD-shaped text with an appended field-of-use clause**

[matlab/agentic-toolkit-installer](https://github.com/matlab/agentic-toolkit-installer) (57★, official
MathWorks org, HEAD 2026-11-19) carries `LICENSE.md`, 1,761 B, `sha256[0:12]=2eb513144e31`. It opens
`Copyright 2026 The MathWorks, Inc. / All rights reserved.` and then reproduces the familiar BSD
redistribution structure — clause 1 source notice, clause 2 binary notice, then the verbatim
all-caps BSD warranty disclaimer. **Every byte-read grep this KB has built matches it**: the string
`Redistribution and use in source and binary forms, with or without modification, are permitted provided
that the following conditions are met` is present and exact.

Then comes clause 3:

> *"3. In all cases, the software is, and all modifications and derivatives of the software shall be,
> licensed to you solely for use in conjunction with MathWorks products and service offerings."*

That is a **field-of-use restriction**. It fails the Open Source Definition §6 (no discrimination against
fields of endeavour), so the artefact is **not open source** despite reading as BSD for its first
1,400 bytes. **GitHub's `NOASSERTION` is CORRECT here** — the first time this pass that the API beat the
byte-read.

**Why this is worse than cycle 7's `sovity/edc-ce` finding.** That file *named* a licence (Elastic 2.0)
and a grep for the name would have caught it. This file **names nothing** and imitates a permissive
licence's structure, so name-matching cannot see it and the canonical-length gate cannot either
(1,761 B sits plausibly between MIT's ~1,050 B and BSD-3's ~1,500 B). **New fleet-wide rule: COUNT THE
CLAUSES. BSD-2 has two, BSD-3 has three and the third is the no-endorsement clause. Any numbered clause
beyond the family's expected count, or a third clause that is not "neither the name … may be used to
endorse", must be read as prose.** Practically: Globant may *use* this installer against a client's own
MathWorks seats, but **may not vendor its code into a tool-agnostic deliverable** — which is exactly the
boundary P46 enforces.

### 🔴 A-VE3. The plane's flagship is **AGPL-or-pay**, and the fee is scaled to the buyer's size

[OpenModelica](https://github.com/OpenModelica/OpenModelica) is the most-starred artefact in this plane
(1,505★, HEAD on branch **`master`**) and the only complete open Modelica tool chain. GitHub reports
`NOASSERTION`. **There is no licence file at any of nine canonical paths.** The grant is at
**`OSMC-License.txt`** — a project-specific filename reachable only by following the licence **badge in
the README** — 13,296 B, `sha256[0:12]=0839c8f6294b`. It is **OSMC Public License v1.8**, and it has three
modes:

| Mode | Who | What it permits |
|---|---|---|
| **GNU AGPL v3** | anyone, member or not | use + redistribution under AGPL-3.0 |
| **OSMC-Internal-EPL** | **Level 1** OSMC members | use/redistribution **only within the member's own legal entity**; annual fee **scaled to organisation size including affiliates** |
| **OSMC-External-EPL** | **Level 2** OSMC members | redistribution **to parties outside** the member's organisation, including bundling with the member's own **proprietary** software |

**For a non-member the only available mode is AGPL-3.0.** So a hosted or delivered product built on
OpenModelica carries AGPL network-copyleft obligations unless Globant buys **Level 2** membership —
Level 1 does not help delivery, it is internal-use only.

**This propagates across the whole estate.** [OMSimulator](https://github.com/OpenModelica/OMSimulator)
(99★) — the FMI/SSP co-simulation environment, the single most useful artefact in the plane — serves the
**byte-identical** file: same 13,296 B, same `0839c8f6294b`. Verified, not assumed.

**New class, and it is not the Elastic License shape.** Elastic 2.0 (cycle 7) *forbids* a use. OSMC-PL
**sells** it: the permissive-equivalent grant is **purchasable and tiered by the licensee's own size**.
This is the first artefact in this KB where the answer to *"can we ship it?"* depends on an
**organisational subscription** rather than on text in a file. Consequence, stated plainly: **for FMI
co-simulation, build on FMPy (BSD-2), FMI4cpp (MIT), PythonFMU (MIT) and libcosim (MPL-2.0) — not on
OMSimulator.** That is an architecture decision, not a preference.

### A-VE4. The gaps, written as gaps

- **No automotive-specific engineering agent exists.** Every row in A-VE1 is tool-specific or
  domain-neutral; none is vehicle-domain-aware. `mcp server automotive simulation` and
  `fmi mcp server` return nothing automotive. This is open ground, and it is where P46 differentiates.
- **No APAC-origin open agent surface on this plane.** The one Modelica MCP server from the region,
  [ACupOfHim/mworks-mcp-server](https://github.com/ACupOfHim/mworks-mcp-server) (1★, **no licence file**),
  drives **MWORKS.Sysplorer** — a *commercial* Chinese Modelica tool. So APAC's Modelica tooling is
  commercial too; the pattern in A-VE1 is not Western-specific.
- **No LATAM-origin FMI / Modelica / MBSE repository found at all.** Unmeasured supply, declared.
- **Short-query rule confirmed a 4th time, and it would have published a fabricated gap.**
  `reinforcement learning simulink fmu control` (5 terms) = **0 repositories**. The same cell as
  `fmu reinforcement learning` (3 terms) = **7 repositories**, topped by Fraunhofer's `fmugym` at 32★.
  Likewise `LLM agent simulation engineering CAE` (5 terms) = 1 repo at 0★, while `ansys mcp` = 7 repos
  topped by 118★. **Re-probe every 0-result cell SHORT before writing it down as absence.**

## 🆕 What changed on 2026-11-28 (**third pass**) — the **cockpit / IVI platform** plane: the thinnest agent tier in this KB sits under the largest permissive platform in it

**Window:** 2026-11-28 ~16:40Z. Plane: cockpit OS, compositor, service middleware and app platform —
virgin by control grep (`AGL` 0, `android automotive` 0, `AAOS` 0, `apertis` 0, `genivi` 0, `zenoh` 0,
`weston` 0, `chariott` 0, `instrument cluster` 0, `infotainment` 1-and-unrelated).

**The finding, stated as a ratio.** The platform under the cockpit is large, permissive and actively
maintained: `eclipse-zenoh/zenoh` **3,379★**, `android/car-samples` **470★**,
`toyota-connected/ivi-homescreen` **405★**, `google/automotive-design-compose` **211★**,
`meta-flutter/meta-flutter` **207★**, `eclipse-ankaios/ankaios` 146★ (already held). The agent tier that
targets those platform APIs is **three repositories, two of which are not automotive**, and the single
on-target one has **3★**. This is the second independent confirmation of p943's data-space conclusion on a
different plane: **adopt the platform, build the agent.**

### The measured agent tier for this plane — three real rows, and that is all there is

Fewer real rows beat padding. These are byte-read and live; nothing here is a placeholder.

| Agent | Repo | Licence (byte-read) | ★ | Last push | What it actually is |
|---|---|---|---|---|---|
| 🆕 CarToolPlayground | [autoharness/CarToolPlayground](https://github.com/autoharness/CarToolPlayground) | **MIT** — 1,067 B, sha `49928981b504` | 3 | 2026-07-26 | **The only on-target artefact in the plane.** An LLM chat assistant that controls vehicle functions through a tool interface — i.e. the cockpit-agent shape, as a demo. Prior art for **P504**, not a dependency. |
| 🆕 bubbaloop | [kornia/bubbaloop](https://github.com/kornia/bubbaloop) | **Apache-2.0** — 11,356 B, sha `43070e2d4e53` (**byte-identical to `danybony/automotive-dashboard`**, unrelated estate) | 30 | 2026-06-26 | Single-binary Rust agent server for cameras/sensors/robots. **Robotics, not automotive** — included because it is the closest thing to an edge agent runtime that speaks to a zenoh-shaped world. Adjacent, labelled. |
| 🆕 Android-ADB-MCP | [iambiniyam/Android-ADB-MCP](https://github.com/iambiniyam/Android-ADB-MCP) | **MIT** — 1,076 B, sha `96107bf77f7a` | 0 | 2026-09-11 | Go MCP server exposing 47 typed tools over `adb`. **Generic Android, not AAOS** — but `adb` is how an agent reaches an AAOS target, so it is the nearest usable bridge. Adjacent, labelled. |

### Gaps written as gaps — what was searched and what was missing

These legs ran and returned **nothing adoptable**. An informed gap is information:

| Search leg | Result |
|---|---|
| `in-vehicle voice assistant open source` | **0 items** |
| `cockpit agent LLM vehicle` | 1 repo, 0★, unlicensed, unrelated portfolio project |
| `mcp server android automotive` | 1 repo, 0★ — the generic `adb` bridge above; **no AAOS-specific MCP server exists** |
| `zenoh agent MCP` | **no automotive result**; hits are robotics/memory projects |
| `AAOS LLM assistant` | 1 repo, 3★ — the row above |
| `slint embedded automotive` | **0 items** |
| `rust automotive HMI stars:>50` | **0 items** |

**Measured absences worth selling against:** there is **no agent that drives the AAOS Car API**, **no
agent that speaks the Wayland/IVI surface-control protocol**, **no agent wired to the Flutter embedder's
platform channels**, and **no MCP server for any cockpit platform in this plane**. The cockpit agents this
KB already holds — `yancent-dao/cockpit-agent-sim` (MIT, 98★), `neura-edit/omni-intent` (MIT, 1★),
`superdeman/cockpit-agent` — all sit **above** an unnamed platform. This pass names the platform they
should sit on.

### The boundary that decides what an agent may do here

Google's own 2026-03-24 announcement open-sources the **AAOS SDV platform** and scopes it explicitly to
the **non-safety parts of the vehicle**. That is not merely a licensing fact, it is the **tool-schema
boundary for any cockpit agent**: read vehicle signals freely, actuate only non-safety functions. The
evidence that the other side of that line is closed is on the shelf — `Luxoft/Safe-Renderer` (MPL-2.0,
29★) is the *only* open safety-rated HMI renderer in the plane and it has not been pushed since
**2020-08-25**. See **N54** and the refusals in **P504**.

## 🆕 What changed on 2026-11-28 (**second pass**) — the **software-update / SUMS evidence** plane, where the agent layer is the thinnest this KB has ever measured

**Window:** 2026-11-28 ~15:40Z. **Fifth plane** of this KB's automotive line and **virgin ground**: a
control grep across all nine files returned **0 mentions** of `hawkBit`, `OSTree`, `TUF`, `in-toto`,
`sigstore`, `cosign`, `CycloneDX`, `RXSWIN`, `secure boot`, `rollback`, `delta update`, `CVE`,
`vulnerability`, `code signing`, `OpenChain`, `Cyber Resilience`, `trivy`, `syft` or `grype`, and
**1** for `SBOM` / **3** for `software update`. `R155` (13), `R156` (11), `CSMS` (30) and `UNECE` (34)
appear **only as regulatory prose** — this KB has cited the software-update mandate repeatedly and had
**never once measured the supply that discharges it**.

**Channel:** stars/SPDX/`pushed_at` from `gh api -X GET search/repositories`; **every licence byte-read**
from `raw.githubusercontent.com` (8-filename ladder × default branch resolved by
`git ls-remote --symref HEAD`); liveness from `git ls-remote`. **46 candidate slugs probed, 46 live,
0 dead; control slug correctly dead.**

> 🔴 **Instrument blackout, now on its fourth consecutive plane (`W2`/`T82` holding).** `unece.org`,
> `eur-lex.europa.eu` and `www.nhtsa.gov` all return **`000`** (no connection) in this session, while
> `raw.githubusercontent.com` returns **200** on the same command. **No primary regulatory text was
> reachable this pass.** Every R155/R156, CRA, MIIT/SAMR, NHTSA and CONTRAN statement below is from a
> **reachable secondary** and is labelled `ATTRIBUTED-UNVERIFIED`. Also recorded: `gh api repos/<o>/<r>/contents`
> returns **403** for repositories not attached to this session, so the **contents API is not a
> file-level reader here** — `raw.githubusercontent.com` is the only one.

### 🆕 A-SU1. The headline: **the duty is global, the tooling is generic, and nothing automotive-specific automates it**

The plane divides into three tiers and the division is the commercial finding:

1. **Update transport** (get a signed image onto an ECU) — mature, high-star, and **copyleft-dominant**.
2. **Supply-chain evidence** (SBOM, attestation, VEX, transparency log) — mature, high-star, and
   **Apache-2.0-dominant**, but **entirely generic**: nothing in it knows what a vehicle or an RXSWIN is.
3. **The automotive compliance join** (turn tiers 1+2 into R156/CSMS/CRA evidence) — **does not exist as
   a product.** It is five single-author repos at **0–4★** written in the last three months.

Measured absences, each one a search that ran and returned what it returned:

| Query | Result | Reading |
|---|---|---|
| `ota update agent LLM vehicle` | **0 repos** | No agentic update tooling for vehicles exists on GitHub. |
| `ISO 24089 software update engineering` | **0 repos** | The software-update *engineering* standard has no open implementation. |
| `RXSWIN` | **0 relevant repos** | Top hits are `ReactiveX/RxSwing` (RxJava/Swing bindings). The type-approval software identifier has **no open management tooling**; only one 0★ unlicensed repo names it. |
| `UNECE R156 software update management` | **exactly 1 repo** | A 0★ MIT simulator (below). That is the whole open R156 shelf. |
| `automotive SBOM vulnerability management` | **0 repos** | **False absence** — `sbom automotive` returns 5. See `N45`. |

### 🆕 A-SU2. The agent / automation tier — 11 rows, and the star column is the point

Honest framing: **one** row here is above 100★, and it is not automotive. The rest are 0–26★ and most were
first pushed between **September and November 2026**. This is a **pre-product tier**, recorded as such —
the same shape cycle 7 found in the data-space plane, only more extreme.

| Agent / tool | ★ | Licence (byte-read) | What it actually is |
|---|---|---|---|
| [in-toto/witness](https://github.com/in-toto/witness) | 622 | ✅ Apache-2.0 (11,346 B) | **The only >100★ automation in this plane.** Pluggable framework that *observes a build/release step and emits a signed in-toto attestation* — "this artefact was produced by this pipeline from these inputs". This is the generic engine an R156 evidence chain is built on, and it is licensed for it. Knows nothing about vehicles. |
| [madpah/vexy](https://github.com/madpah/vexy) | 26 | ✅ Apache-2.0 (11,357 B) | Generates **VEX** (Vulnerability Exploitability eXchange) documents as CycloneDX. The artefact a supplier owes an OEM to say "this CVE is in our SBOM but not exploitable". ⚠️ **Last push 2025-01-19 (~22 months)** — plain abandonment class, usable as a format reference, not as a dependency. |
| [steven1518/vex-bench](https://github.com/steven1518/vex-bench) | 17 | ✅ MIT (1,067 B) | **EMNLP 2026** benchmark for *LLM agents assessing exploitability* of supply-chain vulnerabilities. The only published evaluation in the plane: if you sell CVE triage, this is the number to hold yourself to, exactly as cycle 7 said of `tractusx-rag-mcp`'s 60-question eval. |
| [masahiroid/sbom-vulnerability-scanner](https://github.com/masahiroid/sbom-vulnerability-scanner) | 4 | ✅ Apache-2.0 (9,509 B — appendix omitted, terms complete; see `N44`) | CycloneDX + SPDX generator, scanner, **EPSS** exploit predictor, VEX engine and compliance audit in one CLI. The closest thing to an end-to-end permissive evidence tool. |
| [nirjharb/AutoCyberGraph](https://github.com/nirjharb/AutoCyberGraph) | 2 | ✅ Apache-2.0 (11,388 B) | **The only automotive-native one.** Self-described *prototype* (v0.1.0): FastAPI + graph data layer holding a traceability spine, a **Change Impact Engine** and a **Cybersecurity Release Gate** — i.e. ISO 21434/R155 evidence as a queryable graph. Python 3.11+/Node 20+, CI badge green. Prototype, named as such by its author. |
| [noviqtechnologies/vexa-oss](https://github.com/noviqtechnologies/vexa-oss) | 1 | ✅ MIT (1,074 B) | "VEX with AI". Smallest viable shape of model-assisted exploitability triage. |
| [shulanpan-spec/sbom-converter](https://github.com/shulanpan-spec/sbom-converter) | 1 | ✅ MIT (1,067 B) | **Automotive SBOM Excel → SPDX 2.3 JSON.** Handles **VBF part numbers** (a Volvo/Geely-family flash-file convention), `CONTAINS`/`DEPENDS_ON` relationships and multi-value cells. Unglamorous and exactly right: the real automotive SBOM arrives as a spreadsheet, and this is the hours-to-seconds step before any of the tier-2 tooling can run. |
| [zekangl317-cyber/ota-policy-gate](https://github.com/zekangl317-cyber/ota-policy-gate) | 0 | ✅ MIT (1,086 B) | **Deterministic CI gate for OTA release evidence**, joining seven domains: release-name lineage, SBOM dependency/licence deltas, signed-manifest verification *metadata*, interface-removal/contract compatibility, authority-tuple drift, rollback status + artifact binding, and per-delta risk budgets with expiring exceptions. Python 3.11+, **zero third-party runtime deps**, emits deterministic JSON + Markdown. **Declares its own refusal in bold: "does not verify signatures and does not implement cryptography"** — run a real verifier first and feed it the status. |
| [mysteryljn/ecu-release-gate](https://github.com/mysteryljn/ecu-release-gate) | 0 | ✅ MIT (1,067 B) | Aggregates separate **ECU** release reports (firmware image, memory budget, SBOM policy, SARIF security findings) into **one reviewable CI decision and one exit code**; JSON/Markdown/self-contained HTML. Never re-parses the underlying formats, never executes a build, rejects escaping paths, **fails closed** on an unrecognised status. States plainly it is "a release evidence gate, not a safety or security certification tool". |
| [SE4CPS/releasetrain-triage-bench](https://github.com/SE4CPS/releasetrain-triage-bench) | 0 | ✅ MIT (1,063 B) | Benchmark for **guardrail compliance of agentic update triage**. Its framing is the most useful idea in the tier: it refuses to score an agent against one hard-coded "correct" patch order, because that "punishes it for exercising judgement at all", and instead checks whether output respects **pairwise constraints derived from externally verifiable facts** (NVD CVSS, version-bump size, a component-criticality taxonomy). **Adopt this evaluation shape, not just the repo.** |
| [kajalhoskul/hyundai-ota-security-sim](https://github.com/kajalhoskul/hyundai-ota-security-sim) | 0 | ✅ MIT (1,071 B) | Runnable **R156 SUMS cryptographic core**: FastAPI OTA server with signed firmware campaigns, simulated fleet clients that verify before installing, and **three attack scripts that are supposed to fail** — rogue-key (Ed25519 key pinned at manufacture), tampered-firmware (signature over original bytes), and **downgrade** (valid signature is not enough; version must be strictly newer). The downgrade case is the one most in-house implementations get wrong. ⚠️ **Names a real OEM in the title and claims "60+ countries" for R156** — both are the author's framing, unverified here; treat as a teaching artefact, not an endorsement or a Hyundai artefact. |

> **How to read this table commercially.** Tier 3 is empty of products but **not** empty of ideas: three
> independent authors converged on *deterministic evidence gates that refuse to do the model's job*
> (`ota-policy-gate` won't do crypto, `ecu-release-gate` won't re-parse or certify,
> `releasetrain-triage-bench` won't assert one true ranking). That convergence is this KB's own
> deterministic-before-the-model house rule arriving from three strangers at once — the same signal cycle 7
> read from two independent MIT EDC-MCP adapters. **The interface is stabilising before the product exists.**

## 🆕 What changed on 2026-11-28 — the **diagnostic-access / aftermarket** plane, and it is the first counter-example to this KB's own N18 thesis

**Window:** 2026-11-28 ~14:40Z. Fourth plane of this KB's automotive line, and **virgin ground**: a control
grep across all nine files returned **0 mentions** of `SOVD`, `ISO 17978`, `right to repair`, `SERMI`,
`MVBER`, `Data Act`, `2023/2854`, `FRAND`, `data recipient`, `ADPA`, `FIGIEFA`, `TecDoc`, `odometer`,
`ADAS calibration`, `openxc` or `ros2_medkit`. This matters because **this file's own `T7` has said three
times that "aftersales and warranty remains the commercial beachhead, and it is agentic"** — and the KB had
never once researched the data-access regime or the workshop-side supply that the beachhead rests on.

**Channel:** stars/SPDX/`pushed_at`/`archived` from `gh api -X GET search/repositories`; **every licence
byte-read** from `raw.githubusercontent.com` (7 filenames × default branch resolved by
`git ls-remote --symref HEAD`); liveness from `git ls-remote`. **34 candidate slugs probed, 34 live, 0 dead.**

> 🔴 **Instrument blackout to record, and it is new.** `eur-lex.europa.eu` and
> `competition-policy.ec.europa.eu` **do not resolve in this session** (`getaddrinfo ENOTFOUND` — outside
> the allowed network domains). So **no EU primary legal text was reachable this pass.** Every Data Act,
> MVBER and Right-to-Repair date in this pass comes from a **reachable secondary** and is labelled as such.
> This is the first EMEA primary-register blackout in this KB — previous passes read the OJ directly.
> `curl -sI` remains useless here (403/000 against live hosts), exactly as **W2** recorded on 2026-11-21.

### 🆕 A1. The plane's anchor — **Eclipse OpenSOVD**, 17 repos, Apache-2.0, pushed this week

ASAM **SOVD** (Service-Oriented Vehicle Diagnostics) is the REST/HTTP successor to UDS for
software-defined vehicles, and it is the mechanism by which an independent workshop gets diagnostic
access to an SDV at all. ASAM states SOVD is **being transferred to ISO** (cited as **ISO 17978**) "for
adoption in future international regulations"; **SOVD 1.2.0** kicked off November 2025 with release
scheduled **March 2028** (ASAM conference material, secondary).

| Agent / tool | ★ | Licence (byte-read) | What it actually is |
|---|---|---|---|
| [selfpatch/ros2_medkit_mcp](https://github.com/selfpatch/ros2_medkit_mcp) | 6 | ✅ Apache-2.0 (11,356 B) | **MCP server bridging LLM agents to a SOVD REST API.** The reference implementation for "let an agent read faults and live data over SOVD". Built for ROS 2, but the surface it speaks is the automotive standard — the adapter is the transferable part. |
| [eclipse-opensovd/mdd-ui](https://github.com/eclipse-opensovd/mdd-ui) | 2 | ✅ Apache-2.0 (10,764 B) | **Viewer *and MCP server* for MDD files** (Rust). MDD is OpenSOVD's compiled diagnostic-description format. This is the row that lets an agent read *what a given ECU can be asked*, rather than guessing — i.e. the diagnostic schema, not just the responses. |
| [PerryLink/dsh-repair-order-qc](https://github.com/PerryLink/dsh-repair-order-qc) | 3 | ✅ Apache-2.0 (11,338 B) | **Repair-order settlement check**, Chinese independent aftermarket. Verifies that a work order's line amounts, parts + labour totals and settlement total are **arithmetically self-consistent**. No model anywhere in it. This is **this KB's own deterministic-before-the-model house rule, shipped by somebody else** — and it is the cheapest possible first component of a warranty agent. |
| [9081-ux/jobcard-ai](https://github.com/9081-ux/jobcard-ai) | 1 | ✅ Apache-2.0 (11,346 B) | Offline-first field-repair **work-order notebook**, hybrid on-device + Firebase AI Logic. Tiny, but it is the correct *shape* for a workshop bay: the connectivity assumption is "none", which is the one assumption dealership-SaaS demos always get wrong. |
| [aon082910/repair-hub](https://github.com/aon082910/repair-hub) | 3 | ✅ MIT (1,065 B) | Self-hosted repair-reference app: vehicles, **DTC lookup, wiring diagrams**, estimates. The reference-data shape an ADAS/diagnostic triage agent retrieves against. |
| [Joost-vanAndel/OBDvis](https://github.com/Joost-vanAndel/OBDvis) | 2 | ✅ Apache-2.0 (10,377 B) | Android OBD-II monitoring with charts, DTCs and **explainable** vehicle diagnostics. The "explainable" claim is the author's, unmeasured — but the read-only framing is right. |

**Honest headline for this tier, and it repeats the data-space finding exactly:** the platform under these
agents is substantial (OpenSOVD core 50★/31★/22★, `ros2_medkit` **291★**) while **the median of the six
agent rows above is 2.5★**. Adopt the platform, build the agent — for the third plane running.

### 🔴 A2. **The counter-example to N18**, and it bounds a thesis this KB has asserted twice

**N18 holds that "in automotive, the closer a layer sits to a legal mandate, the worse its open-source
licensing gets"** — evidenced by OCPI (charging) and the battery passport (unlicensed data model, AGPL app,
stale Apache base). **The diagnostic-access layer breaks it.** SOVD is heading *into* regulatory reference
(ISO transfer, explicitly "for adoption in future international regulations"), and its open-source
implementation is **clean Apache-2.0 across 12 of 17 repos, Eclipse-governed, and pushed this week**.

**The distinction, which is the actually useful form of N18:**

> A layer converging on a **standard** produces permissive reference implementations, because standards
> bodies need adoption. A layer converging on a **duty** produces proprietary compliance products, because
> duty-bearers buy indemnity. **Ask which one the client's deadline comes from.** Battery passport = duty →
> expect to buy or build. SOVD = standard → expect to adopt.

N18 is **bounded, not overturned**: both prior sightings were duties, and both verdicts stand.

### 🔴 A3. Licence-detector findings **4 and 5** — and one of them clears a repo the N30 rule flagged

**N30** (2026-11-24) established: *compare the licence file's byte size against the canonical length of the
licence it names; anything under ~2 KB naming Apache/GPL/LGPL/AGPL/MPL/EPL is a pointer.* Two new cases:

**4th finding — short-and-named can be a *real* grant. `MauroCerrato/sovd-lab`: `LICENSE` = 810 B, names
"Apache License".** The N30 rule flags it, and GitHub's classifier returns `NOASSERTION`. Reading it as
prose: it is the **Apache-2.0 short-form header notice**, carrying the canonical incorporation clause
*"Licensed under the Apache License, Version 2.0 … You may obtain a copy of the License at
http://www.apache.org/licenses/LICENSE-2.0"* — **and no carve-out of any kind.** That is a genuine
Apache-2.0 grant by reference. So N30 needs its second step stated:

> **Short does not mean fake. Short means unresolved — read it.** If the short file *incorporates* the named
> licence by reference (`Licensed under … You may obtain a copy at <canonical URL>`) and carves nothing out,
> **the grant is real**. If it says *"the default throughout the repository is X, unless…"*, it is a pointer
> to something else — the `sovity/edc-ce` case. The discriminator is **incorporation vs. default-setting**,
> not length.

**5th finding — a BSD-3-Clause licence file does not contain the string `BSD`.** All five `openxc/*`
`LICENSE` files are **1,503 B** and are genuine BSD-3-Clause (*"Copyright (c) 2012 Ford Motor Company"*,
all three clauses verbatim) — yet a name-grep across `Apache License|GNU …|MIT License|BSD|Mozilla|Eclipse|
Elastic|Creative Commons` returned **empty** for every one of them. Any detector keyed on licence *names*
silently misses BSD-family grants. Match the **clause text** (`Redistributions of source code must retain`),
not the family name. *(Side note, cosmetic only: openxc never filled in the `<organization>` and
`<COPYRIGHT HOLDER>` template placeholders. Not a licensing defect.)*

### 🔴 A4. **FLEET-WIDE EXCLUSION — the whole `databricks-industry-solutions` org is proprietary**

This belongs in **every KB in this fleet**, not just automotive. `databricks-industry-solutions/parts-demand-forecasting`
(10★) is the top-ranked result for `parts demand forecasting` and looks like an adoptable accelerator.
Its `LICENSE` is **3,432 B** and reads, byte-read:

> *"This library (the "Software") **may not be used except in connection with the Licensee's use of the
> Databricks Platform Services** … the Software constitutes **Databricks Confidential Information** …
> **you may not make derivative works** of Software … This license **terminates automatically** upon the
> termination of the Agreement."*

**That is not open source.** Confirmed **org-wide**, not per-repo: `databricks-industry-solutions/digital-twin`
carries the same instrument (**3,416 B**, same two restrictive clauses). The org publishes dozens of
industry "solution accelerators" across every vertical this fleet covers, under a licence that permits
viewing and compiling but **no derivative works and no use off the Databricks platform**.

| Repo | ★ | Verdict |
|---|---|---|
| [databricks-industry-solutions/parts-demand-forecasting](https://github.com/databricks-industry-solutions/parts-demand-forecasting) | 10 | 🔴 **Proprietary, Databricks-platform-locked** (3,432 B). No derivative works; auto-terminating; Confidential Information. Hard exclusion — and it is the **top hit** for its query, so it will be found again. |
| [databricks-industry-solutions/digital-twin](https://github.com/databricks-industry-solutions/digital-twin) | — | 🔴 Same licence (3,416 B). Probed only to establish the org-wide rule. **Assume the whole org.** |
| [ClassicMiniDIY/UltraLog](https://github.com/ClassicMiniDIY/UltraLog) | 50 | ⚠️ **AGPL-3.0** (34,502 B, byte-read). The most-starred aftermarket-ECU log viewer. Network copyleft: excluded from hosted delivery, fine as an internal tool. |
| [himanshupradeep/Test-Automation-Framework-for-SOVD-UDS-Diagnostics](https://github.com/himanshupradeep/Test-Automation-Framework-for-SOVD-UDS-Diagnostics) | 4 | 🔴 **No licence file.** The only SOVD/UDS *test-automation* framework found. Cannot be vendored — and it is precisely the component a conformance engagement would want. |

**Also flagged, inside the anchor org itself:** 5 of the 17 `eclipse-opensovd` repos carry **no `LICENSE`
file** — `cpp-bindings`, `cand-relay` (both code, both pushed within the last three weeks), `cda-addons`,
`.github`, `.eclipsefdn`. An Eclipse project's house convention is Apache-2.0, but **IP clearance is
per-repo**. Do not assume the org's licence covers the repo you actually vendor.

### 🔴 A5. Declared gaps 2026-11-28 — searched, measured, found nothing, recorded

An informed gap is information; silence looks exactly like coverage.

| Cell searched | Result | Verdict |
|---|---|---|
| `warranty claim` | 830 repos; **top hits are terms-of-service text spam**, not software | 🔴 **No open-source warranty-claim anchor at any star level.** This KB's own declared beachhead (`T7`) has **zero** adoptable supply. It is a **build**, not an adopt — see **P38**. |
| `odometer fraud detection` | **0 repos** | 🔴 No open anchor for mileage integrity. |
| `odometer` (short-query re-probe) | 1,601 repos — and they are **animated number counters** (`HubSpot/odometer` 7,284★, `barvian/number-flow` 7,842★) and **visual-odometry SLAM** | 🔴 **Vocabulary collision, 4th in this KB.** In open source `odometer` never means mileage. Gap stands *because* the re-probe was done. |
| `sermi` | 201 repos, all substring noise (`serminal`, `sermilik`…) | 🔴 **Zero open-source SERMI tooling.** The EU's security-related-repair accreditation scheme has no open implementation. |
| `tecdoc parts catalog` | 4 repos, **all 0★, all no-licence**, several RapidAPI scrapers of a commercial catalogue | 🔴 Parts-identification data is a **commercial-licence market** (TecAlliance) — same verdict shape as Damoov/telematics. Note TecAlliance is *acquiring* AI diagnostics (Autotecnic), i.e. consolidating, not opening. |
| `parts demand forecasting` | 133 repos; best is **proprietary** (above), remainder are student projects ≤14★ | 🔴 Thin-to-absent. No permissive anchor worth naming. |

**Short-query rule confirmed a 4th time, and it was the finding of this pass.**
`sovd automotive diagnostics` (4 terms) returned **4 repos** and would have supported a fabricated
"SOVD has no open-source supply" claim. `sovd` alone returned **115**, and `org:eclipse-opensovd` returned
**17 Apache-2.0 repos pushed this week**. **Re-probe every thin cell with the shortest possible query
before writing a gap.**

## 🆕 What changed on 2026-11-24 — third pass: the **data-space / supply-chain** plane, and a 96★ connector that is **not open source**

**Window:** 2026-11-24 ~02:00Z. This is the **third pass of 2026-11-24** (00:56Z charging-interface work
and the 01:56Z pass are both preserved below, unchanged). **Why a third plane rather than a re-read:**
a control grep across all nine files returned **0 mentions** of `Catena-X`, `Tractus-X`, `dataspace`,
`data space`, `battery passport`, `Lanelet2`, `intrusion detection`, `UBI` or `insurance telematics`.
The automotive **supply-chain data-space** layer — the one the EU's battery-passport and
due-diligence duties actually land on — was absent from this KB entirely.

**Channel:** stars/SPDX/`pushed_at` from `gh api -X GET search/repositories`; **every licence byte-read**
from `raw.githubusercontent.com`, 8 filenames × (default branch resolved by `git ls-remote --symref HEAD`,
`main`, `master`); liveness from `git ls-remote --exit-code`. **Control: a fabricated slug returned DEAD**,
so the probe discriminates.

### 🔴 T1. THE FINDING OF THIS PASS — a licence file that *names* Apache-2.0 while *granting* Elastic License 2.0

`sovity/edc-ce` is the **most-starred third-party EDC distribution** (96★, pushed 2026-10-16) and the top
hit for `topic:catena-x`. The GitHub API reports `NOASSERTION`. Its `LICENSE` byte-reads at **439 B** and
says, verbatim:

> *"Source code in this repository is either licensed under (i) the "Elastic License 2.0" or (ii) an
> "Apache License 2.0" … The **default throughout the repository is the "Elastic License 2.0"**, unless
> the header or NOTICE file specifies another license."*

**Elastic License 2.0 is not an open-source licence** — it forbids providing the software to third
parties as a managed service and forbids circumventing its licence-key functions. For Globant that is a
**hard exclusion** wherever a client would host it for others, which is the normal data-space deployment.

**This defeated this pass's own detector.** The grep matched the string `Apache License` and returned
"Apache-2.0" — the byte-read was performed correctly and *still* produced the wrong verdict, because the
file is a **pointer**, not a grant.

> **🔴 NEW RULE, CARRY IT TO EVERY KB IN THIS FLEET — compare the licence file's byte size to the
> canonical length of the licence it names.** Measured canonical Apache-2.0 in this pass: **10,141 –
> 11,559 B** (the spread is appendix/notice variation; `eclipse-edc/*` = 10,172 B, `tractusx-*` =
> 11,356–11,559 B). A file of **439 B that names Apache-2.0 is a routing statement about other files**,
> and the grant is whatever those files say. Any licence file **under ~2 KB that names Apache, GPL, MPL
> or EPL** must be read as prose before it is recorded. Short-and-permissive is only safe for MIT/BSD/MIT-0,
> whose canonical texts genuinely are ~0.9–1.5 KB.

This is the **third** sighting-class of "the SPDX field under-declares" in this KB and the first where
the *under-declaration was the honest answer* — `NOASSERTION` was correct and the byte-read was misleading.

### 🆕 T2. Agent tier of this plane — nine rows, and the honest headline is that **the big ones are vendor-shaped and the rest are tiny**

`catena-x agent` returns **4 repositories in total** (top result 1★, and two are unrelated). There is **no
Catena-X-native agent framework.** What exists is an adapter tier over the Asset Administration Shell and
the EDC, and it is where the real work is:

| Agent / tool | ★ | Licence (byte-read) | What it actually is |
|---|---|---|---|
| [SAP/aas-mcp-server](https://github.com/SAP/aas-mcp-server) | 9 | ✅ Apache-2.0 (11,356 B) | **OpenAPI→MCP bridge for Asset Administration Shell APIs.** Exposes any AAS-compliant backend as MCP tools; needs the IDTA Part 2 specs from `admin-shell-io/aas-specs-api` (tag `v3.2.0`). Backend-agnostic: SAP BNAC, Eclipse BaSyx or FA³ST. **Vendor-maintained, permissive, and the single most useful row in this plane.** |
| [eclipse-basyx/basyx-pdf-to-aas](https://github.com/eclipse-basyx/basyx-pdf-to-aas) | 17 | ✅ MIT (1,081 B) | **PDF datasheet → AAS submodel via LLM.** `pdf2aas.convert('datasheet.pdf', eclass_id, 'submodel.json')`. pypdfium2 + ECLASS dictionary + `PropertyLLMSearch` + Technical Data submodel generator. This is **supplier data onboarding**, the costliest manual step in a data-space project. |
| [artamrj/tractusx-rag-mcp](https://github.com/artamrj/tractusx-rag-mcp) | 1 | ✅ Apache-2.0 (11,357 B) | Tractus-X documentation RAG **+ MCP server** (3 read-only tools). Java 21 / Spring Boot 4.1 / LangChain4j / pgvector HNSW + Postgres FTS, weighted RRF; reads 330 doc pages without cloning; Helm chart, Prometheus, Grafana. **Publishes a 60-question test set: 100 % Hit@8, 98 % faithfulness, 80 % correctness** — a measured retrieval claim, which is rare at 1★. |
| [artiso-ai/dppvalidator](https://github.com/artiso-ai/dppvalidator) | 10 | ✅ MIT (1,065 B) | Digital-Product-Passport validator. |
| [hadijannat/aas-ai-editor](https://github.com/hadijannat/aas-ai-editor) | 3 | ✅ MIT (1,083 B) | LLM-assisted AAS editing. |
| [soofi-project/edc-mcp](https://github.com/soofi-project/edc-mcp) | 3 | ✅ MIT (1,065 B) | MCP server over an EDC connector. |
| [Pareo-AI/pythia-edc](https://github.com/Pareo-AI/pythia-edc) | 2 | ✅ MIT (1,079 B) | EDC agent tooling; pushed 2026-11-23 (**active today**). |
| [connected-intelligent-systems/edc-mcp](https://github.com/connected-intelligent-systems/edc-mcp) | 0 | ✅ MIT (1,065 B) | Second independent EDC MCP server. Recorded because **two independent MIT implementations of the same adapter** is a signal the interface is stabilising. |
| [dungnotnull/scope3-carbon-emissions-tracking-agent-skill](https://github.com/dungnotnull/scope3-carbon-emissions-tracking-agent-skill) | 4 | ✅ MIT (byte-read) | Scope-3 emissions tracking as an agent **skill** — the PCF side of the passport duty. |

**Stated plainly to a client:** median star count of the eight non-SAP rows is **3**. This plane's agent
tier is **pre-product**. The *platform* tier under it (**T3**, `repos/foundations.md`) is production-grade
and carries nine-figure industrial backing. **The billable shape here is therefore "build the agent, adopt
the platform" — not "adopt an agent".**

### ⚠️ T3. Research-tier rows rejected on licence — and one is a *bespoke* non-commercial licence

| Repo | ★ | Verdict |
|---|---|---|
| [sovity/edc-ce](https://github.com/sovity/edc-ce) | 96 | 🔴 **Elastic License 2.0 by default** (439 B pointer file, see **T1**). Not open source. Hard exclusion for hosted delivery. |
| [quickhdsdc/AAS_LLMAgent_MCP_Server](https://github.com/quickhdsdc/AAS_LLMAgent_MCP_Server) | 1 | 🔴 **"Dachuan Shi Non-Commercial Research License 1.0"**, `SPDX-License-Identifier: LicenseRef-Dachuan-Shi-NC-1.0`, 4,789 B, effective 2026-10-20. Grants non-commercial research/teaching only. A **bespoke, author-named** NC licence — 3rd bespoke-NC class in this KB. |
| [EunomiaUPM/ds-agent](https://github.com/EunomiaUPM/ds-agent) | 5 | ⚠️ **AGPL-3.0** (35,148 B). The only repo literally named "dataspace agent". Network-copyleft: excluded from hosted delivery. |
| [open-dpp/open-dpp](https://github.com/open-dpp/open-dpp) | 35 | ⚠️ **AGPL-3.0** (34,522 B). The most-starred *maintained* DPP application (pushed 2026-11-23). Usable only as a self-hosted client deployment, never as Globant-hosted multi-tenant. |
| [YuchenXia/AASbyLLM](https://github.com/YuchenXia/AASbyLLM) | 21 | ⚠️ **CC-BY-4.0 on code** (18,655 B; verified **no** NonCommercial, **no** NoDerivatives). A content licence applied to software: no patent grant, no warranty disclaimer tuned for code. Cite it, don't vendor it. |
| [Mobile-Telematics/TelematicsApp-Android](https://github.com/Mobile-Telematics/TelematicsApp-Android) | 76 | 🔴 **Proprietary — "Damoov Service Terms"** (18,721 B), an agreement with Damoov Pte. Ltd (Singapore), not a licence grant. Also iOS (40★, 19,393 B) and the Flutter demo (25★). **This is the #1 hit for `insurance telematics` and it is a commercial SDK wrapper.** Recorded so it is not re-found as open source. |
| [batterypass/BatteryPassDataModel](https://github.com/batterypass/BatteryPassDataModel) | 70 | 🔴 **No licence file** (8 filenames × 3 branches). See **N31** in `intel/trends.md`: the data model for a *legally mandated* passport carries no grant. |

### ✅ T4. The CC-BY-4.0 readings in Tractus-X are the **documented convention**, not a defect

Four CC files were byte-read and **all four are plain CC-BY-4.0 — zero NonCommercial, zero NoDerivatives**
(checked by string, not by SPDX): `eclipse-tractusx/sldt-semantic-models` (16,677 B),
`admin-shell-io/aas-specs-metamodel` (18,650 B), `admin-shell-io/submodel-templates` (18,649 B),
`admin-shell-io/aas-specs-api` (18,650 B).

`eclipse-tractusx/industry-core-hub` carries **both** badges — *Apache 2.0 License* for code and
*CC-BY-4.0* for non-code. So in this ecosystem **CC-BY-4.0 on a semantic-model or specification repo is
the house rule**, and flagging it as a licence risk would be a false positive. **Flag it only when the
repo ships executable code** (which is exactly why `AASbyLLM` above *is* flagged).

## 🆕 What changed on 2026-11-24 — the V2X licence verdict reverses, and the model tier gains four permissive rows

**Window:** 2026-11-21 14:52Z → 2026-11-24. First pass since the four same-day passes of 2026-11-21.
**Channel:** `gh api -X GET search/repositories` for stars/forks/SPDX/`pushed_at`; every licence below
**byte-read** from `raw.githubusercontent.com`; every address probed with `git ls-remote`
(**47 new addresses probed, 47 live, 0 dead**).

### ⚠️ W1. 🔴 CORRECTION TO THIS KB — "the V2X/C-ITS layer has no permissive anchor at all" is **false**

The 2026-11-21 pass wrote, as a planning input, that the V2X layer *"has NO PERMISSIVE ANCHOR AT ALL"*
and that V2X work must therefore quote legal review in the SOW. **That is wrong as stated.**

[ika-rwth-aachen/etsi_its_messages](https://github.com/ika-rwth-aachen/etsi_its_messages) is **MIT**
— byte-read, `LICENSE`, 1,117 bytes, *"Copyright (c) Institute for Automotive Engineering (ika), RWTH
Aachen University"* — 83★, pushed 2026-10-28. It is ROS 2 support for **ETSI ITS messages** (CAM, DENM,
CPM, VAM): the encode/decode layer of the C-ITS stack, from a named automotive-engineering institute.

**The accurate claim is layered, not blanket:**

| C-ITS sub-layer | Licence reality (byte-read) | How to quote it |
|---|---|---|
| **Message / encoding** | **Permissive.** `etsi_its_messages` **MIT**; [VjiaLi/V2U4Real](https://github.com/VjiaLi/V2U4Real) **MIT** (75★, CVPR 2026 V2X-UAV dataset) | Build-on-open-source. No legal review needed for the message layer. |
| **Protocol stack** | **Non-commercial.** `riebl/vanetza` **CC-BY-NC** (231★) | Hard exclusion. Not a licence question, a prohibition. |
| **Simulation** | **Copyleft throughout.** `riebl/artery` GPL-2.0 (234★); `sommer/veins` GPL-2.0 (331★); 🆕 `DriveX-devs/VaN3Twin` **GPL-2.0** (167★, byte-read 17,987 B); `eclipse-mosaic/mosaic` EPL-2.0 (118★) | Legal review in the SOW — but for *simulation*, which is a tool, not shipped product. |

**Why the error mattered:** the blanket version priced legal review into every V2X engagement. The
layered version says a C-ITS **message-handling** deliverable is clean, and only the simulation and
stack layers carry the cost. *General lesson: a layer-wide licence verdict is only as good as the
sub-layer with the most rows — re-check it when any new row lands in that layer.*

### 🆕 W2. Model tier — four permissive driving-model rows, all byte-read Apache-2.0

| Repo | Licence (byte-read) | ★ | Pushed | What it is |
|---|---|--:|---|---|
| [fudan-generative-vision/WAM-Flow](https://github.com/fudan-generative-vision/WAM-Flow) | **Apache-2.0** — `LICENSE`, 11,357 B, canonical | 376 | 2026-09-03 | **CVPR 2026.** Parallel coarse-to-fine motion planning via discrete flow matching. The planner tier, not the perception tier. APAC-origin (Fudan). |
| [RenzKa/simlingo](https://github.com/RenzKa/simlingo) | **Apache-2.0** — `LICENSE`, 11,380 B | 480 | ⏸ 2025-08-25 | **CVPR 2025 Spotlight.** SimLingo/CarLLaVA — vision-only *closed-loop* driving with language. Closed-loop is the part that matters: most VLA repos are open-loop benchmarks. ⚠️ 15 months since last push. |
| [AutoLab-SAI-SJTU/GE2EAD](https://github.com/AutoLab-SAI-SJTU/GE2EAD) | **Apache-2.0** — `LICENSE`, 11,357 B | 218 | 2026-10-29 | Curated corpus of E2E / VLM / VLA / hybrid driving papers with organised taxonomy. A survey index, **not** runnable code — use it to pick a teacher model for **P6**, not as a base. |
| [fudan-generative-vision/WAM-Diff2](https://github.com/fudan-generative-vision/WAM-Diff2) | **Apache-2.0** — `LICENSE`, 11,357 B | 105 | 2026-08-19 | Hierarchical AR-to-diffusion distillation for efficient driving VLA. The *distillation* step of **P6** published as code. |

**The Apache-2.0-by-convention pattern holds for a third consecutive pass:** 4 of 4 new model rows are
Apache-2.0. The research tier of this industry is licence-safe by convention — but see the standing
caveat: **the weights are a separate grant and `huggingface.co` still does not resolve from this
session**, so no weights claim below is first-hand.

### 🆕 W3. Agent / skill tier — five new rows, and the honest note is that four of them are tiny

| Repo | Licence (byte-read) | ★ | Pushed | What it is, and what it is worth |
|---|---|--:|---|---|
| [LGDiMaggio/predictive-maintenance-mcp](https://github.com/LGDiMaggio/predictive-maintenance-mcp) | **MIT** — `LICENSE`, 1,080 B | **118** | 2026-11-23 | **The real one.** MCP server turning an LLM into a condition-monitoring assistant for reliability engineers. Pushed yesterday. First maintained MCP server for the *plant-floor* side of automotive — see **P27**. |
| [Nemeson/C-ITS-Expert](https://github.com/Nemeson/C-ITS-Expert) | **MIT** — `LICENSE`, 1,069 B | 1 | 2026-10-10 | V2X / C-ITS protocol-engineering skill suite **and validator** (CLI + MCP). ⚠️ **1★.** Recorded because it is the only agent-shaped artefact in the C-ITS layer and it pairs with `etsi_its_messages` (W1) — read it as a design reference, not a dependency. |
| [dsdtsolutionsllc/manus-automotive-skills-suite](https://github.com/dsdtsolutionsllc/manus-automotive-skills-suite) | **MIT** — index-reported | 2 | 2026-08-15 | Manus-compatible conversion of the **152 skills (76 builder/reviewer pairs)** of `jherrodthomas/automotive-skills-suite`. Useful as evidence the skills-suite format is being **ported across agent runtimes**; no new content of its own. |
| [eric-rolph/beamng-mcp](https://github.com/eric-rolph/beamng-mcp) | **MIT** — index-reported | 2 | 2026-11-23 | Local-first MCP server for **BeamNG.drive** via BeamNGpy. ⚠️ 2★. Relevant only because it is a *second* sim-behind-MCP design after `drivingbench_harness_code`, which is the pattern **P15** rests on. |
| [SrinivasReddyMudem/automotive-lifecycle-agents](https://github.com/SrinivasReddyMudem/automotive-lifecycle-agents) | **MIT** — index-reported | 0 | 2026-10-21 | Agents for automotive SW engineering roles (developer, tester, integrator, project lead). ⚠️ **0★.** Recorded as a shape, not a recommendation. |
| [decionis/kervix](https://github.com/decionis/kervix) | **Apache-2.0** — `LICENSE`, 11,358 B | 0 | 2026-11-21 | **Kernel-enforced execution authority for AI agents on QNX 8.0** — *"agents propose; QNX decides."* ⚠️ **0★, created three days ago.** Recorded because the **architecture** is the one **P16** argues for (the reason never reaches the controller) and this is the first repo to put it in the kernel. Watch, do not adopt. |

**Say the quiet part out loud:** one of these six has a community (118★). The other five are 0–2★. They
are recorded because *the shapes* are the finding — an MCP-wrapped simulator, a kernel-gated agent, a
ported skill suite — and shapes are what a studio reuses. **Do not put a 0★ repo in a client proposal
as a dependency.**

### 🔄 W4. Anchor re-measurement — one instrument only, and openpilot moved

All four read from `gh api search/repositories` on 2026-11-24 (**not** page-rendered — see the standing
rule in `intel/trends.md` **N15** about never refreshing a count with a different instrument):

| Anchor | ★ (search index) | Forks | Licence | Pushed |
|---|--:|--:|---|---|
| [commaai/openpilot](https://github.com/commaai/openpilot) | **64,220** ⬆ from ~63,000 | 11,407 | MIT | **2026-11-24** (today) |
| [carla-simulator/carla](https://github.com/carla-simulator/carla) | 14,692 | 4,753 | MIT | 2026-11-23 |
| [autowarefoundation/autoware](https://github.com/autowarefoundation/autoware) | 12,275 | 3,753 | Apache-2.0 | 2026-11-20 |
| [autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot) | 929 | 198 | Apache-2.0 | 2026-11-23 |

**[cobanov/teslamate-mcp](https://github.com/cobanov/teslamate-mcp) holds its title: 142★, MIT, pushed
2026-11-14 — still the largest automotive MCP server by an order of magnitude.** Verified by enumerating
the field rather than asserting it: `MyTeslaMate/mcp-tesla` 5★, `lodordev/mcp-teslamate-fleet` 2★,
`xalc/teslamate-mcp` 0★, `volspan-deployments/teslamateapi-mcp` 0★ (NOASSERTION). **The automotive MCP
ecosystem is one repo and a tail.**

## 🆕 What changed on 2026-11-21 — third pass (13:40Z)

**No new agent rows this pass, and that is the accurate result** — the discovery legs went after three
standing gaps rather than at the agent layer, which was swept twice already today (09:55Z, 12:45Z).
What changed is **two gap verdicts, one licence axis, and one method correction.**

### W1. ✅ Shelf re-verified independently — 193 slugs, 190 live, 3 dead, 0 licence errors

Re-probed every repository reference in all eight files (**193 distinct owner/name slugs**) with a **different liveness oracle**
than the 12:45Z pass used. **190 live, 3 dead — the same three already recorded, none a recommendation.**
A claimed-vs-measured differ flagged **25 rows; all 25 were the differ's own artefact** (a line naming
several repos and several licences, or the base's own claimed-vs-measured table being read as data).
**The KB was correct in 25 of 25.** Two independent re-measurements 55 minutes apart agree exactly, so
**further whole-shelf re-probing is now low-value** — discovery and primary-source access are the binding
constraints, not rot.

### W2. 🔴 Method correction — the standing instruction to verify URLs with `curl -sI` returns no information here

The fleet's task spec says *"verify every URL before writing it (`curl -sI`)."* Executed literally
against `github.com` from this environment, **it cannot distinguish a live repo from one that does not
exist**: the proxy answers **403 for `torvalds/linux`** and **403 for a nonsense slug**, identically.
This KB already knew `github.com` is 403 (**N10**); what is new is that **the 403 is uniform, so the
probe is not a weak test but a null one.**

**Use `git ls-remote --symref https://github.com/<o>/<r> HEAD`.** It discriminates correctly **and**
returns the **default branch**, which the `raw.githubusercontent.com` licence read needs. Guessing that
branch `main`-then-`master` is a silent false-negative generator — measured this pass:
`anomalib` = `main`, `awslabs/sagemaker-defect-detection` = **`mainline`**, `hcengineering/platform` =
**`develop`**. `compose/patterns.md` **P19** channel 1 updated accordingly.

### W3. 🔴 A licence axis this KB's discipline cannot see: the dataset grant

Byte-reading `LICENSE` — this file's core discipline — is **blind by construction** to the licence of the
data a model was fitted to, and for an AI repo **that is usually the binding grant.** The specimen:
`anomalib` is **Apache-2.0**, while **MVTec AD**, the benchmark the whole industrial-inspection layer
reports against, is **CC BY-NC-SA 4.0 — non-commercial.** Shipping weights trained on it, or **quoting
its benchmark number in a commercial proposal**, is NC-data commercial use. Full treatment:
`intel/trends.md` **N17**; diligence step folded into **P13**/**P19**.

**Corollary that inverts a standing reading:** `NOASSERTION` is frequently **caused by** a dataset
attribution appended to otherwise-verbatim licence text (`MayankGangwal-code/ev-battery-soc-estimation`
appends an *LG 18650HG2 … CC BY 4.0* credit; `PythonRobotics` inserts a contributors URL). GitHub's
classifier is near-exact-match, so **`NOASSERTION` tracks conscientious authorship, not risk** — the
careless repos here have no licence file at all and measure `NONE`.

### W4. 🔄 Two `NOASSERTION` rows resolved, fixing an internal contradiction

`compose/patterns.md` **P19** already recorded the byte-read answers for both, while
`repos/foundations.md` still told readers to *"settle before any use."* **A reader of one file was
getting worse advice than a reader of the other.** Both rows are now corrected in place:
**`AtsushiSakai/PythonRobotics` = MIT** (30,951★, cleanly usable, nothing pending) and
**`autoas/as` = dual GPL-3.0 **OR** Commercial** (so the "settle it" step is a procurement conversation,
not a licence investigation — worth knowing for the only substantial open AUTOSAR BSW).

### W5. 🔴 Gap verdicts — one closed, one confirmed-with-a-reason, one restated correctly

| Gap | Standing record | This pass |
|---|---|---|
| **Plant-floor / manufacturing quality AI** | `0 repos`, 5 passes | ✅ **CLOSED.** `open-edge-platform/anomalib`, Apache-2.0, **6,414★**, pushed 2026-11-20. **Five passes missed it because every query said *automotive*; it calls itself industrial anomaly detection.** `repos/foundations.md` Layer G |
| **DMS (driver monitoring)** | "none", 7 passes | 🔴 **CONFIRMED OPEN, with the reason.** The only framework-grade open DMS is GPL-3.0, **1★**, unpushed since **2024-03-08**. Everything else is a 0–3★ eye-aspect-ratio demo. **Mandated capability, zero adoptable open supply → this KB's strongest build-vs-adopt case** (`intel/trends.md` **N18**) |
| **EV / battery AI** | `0 repos`, 5 passes | 🔄 **RESTATED.** The layer is populated but **uniformly sub-scale** — best candidates 83★ (dormant 22 months) and 0★. Correct statement: **"nothing above hobby scale," not "nothing exists."** The consensus architecture (EKF for state, ML for residual) is worth taking even though no code is |

### W6. 🔴 Declared gaps 2026-11-21 (third pass) — searched, found nothing, recorded

- **UAW contract language on AI/automation** — nothing found. Live question for any US plant engagement.
- **AI quality inspection in Chinese / Japanese / Korean auto plants**, as distinct from robotics —
  very little. APAC's plant story is robot density; inspection judgement is the gap.
- **Brazilian automotive AI inspection deployments** — nothing. Brazil appears only in aggregate
  investment figures; **no measured AI-adoption rate exists for any LATAM country** in this KB.
- **2026 AV regulation for Thailand, Indonesia or Vietnam** — none found; the authoritative ASEAN AV
  landscape report is **2024** and stale.
- **`Reg. (EU) 2026/1744`** — second secondary sighting, still no primary source (`eur-lex` DNS-dead,
  7th pass). **Two secondary sightings sharing one possible upstream is not corroboration.**
- **Excluded sources now three:** `coldai.org` (uncorroborable AIAG attribution) joins `x-pilot` and
  `streamlinefeed.co.ke`.

---

## 🆕 What changed on 2026-11-21 — second pass (verification, 12:45Z)

**Rotation sent a second pass at automotive on the same day.** The 09:55Z base was **verified, not
rewritten**. Two new permissive rows, one rejection, and a licence layer that held up under independent
re-measurement.

### V1. ✅ The licence layer was re-measured from scratch and came back clean — 0 errors in 182 rows

All 188 `github.com/<owner>/<repo>` URLs in the eight files were re-probed via batched
`gh api -X GET search/repositories` (8 slugs per query), returning measured stars, forks, SPDX,
`pushed_at` and `archived` for **182 rows**. Every row whose written licence disagreed with the measured
SPDX was then **byte-read from `raw.githubusercontent.com`**.

| Result | Count |
|---|--:|
| URLs probed | **188** |
| Live | **185** |
| Dead | **3** — *the same 3 the 09:55Z pass already recorded*, none a recommendation |
| Rows where written licence ≠ measured SPDX | **20** |
| **Of those, real errors in this base** | **0** |
| Archived repos presented as live | **0** |

**All 20 flags resolved in the base's favour, in two distinct ways** — and the split is the useful part:

- **13 flags were `NOASSERTION`-as-pointer**, exactly as this KB's standing rule predicts. Byte-read
  verdicts: `nutonomy/nuscenes-devkit` **is** Apache-2.0 (549-byte pointer header); `odoo/odoo` **is**
  LGPL-3.0 (43,529 bytes); `auto-agent-protocol` **is** Apache-2.0 for code/schemas with **CC BY 4.0
  documentation** — a dual arrangement, which is why its `LICENSE` is a short 5,290 bytes and why the API
  cannot classify it. **The written rows were right and the API was wrong in every case.**
- **7 flags were the detector catching the base's own warning prose.** `petrpatek/obd2-mcp-server` and
  `cyrusdavirusss/j2534-mcp-server` are flagged because their cells contain the word *MIT* — inside the
  sentence **"README says MIT; there is NO `LICENSE` file"**. `autowarefoundation/AWSIM` is flagged for
  containing *Apache-2.0* inside **"🔴 bespoke AWSIM License — **Not Apache-2.0**"**.
  `waymo-research/waymo-open-dataset` already carries the **`wdl_limited/` carve-out**. **A base that
  states its own exceptions precisely will trip a naive licence differ; that is a feature of the base, not
  a defect.** Any future automated checker must read the cell, not grep it.

### V2. 🔴 Method finding: the licence-filename list is not the instrument — the row is

Probing `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING` and `NOTICE` on `main`, `master` and
`develop` returned **404 on all 18 combinations** for `autowarefoundation/autoware-safety-island`, which
would have been written up as *"claimed Apache-2.0, no licence file exists"* — **a false correction
against a correct base.** The repo carries a **full 10,894-byte Apache-2.0 text in `license.rst`**
(reStructuredText, hence GitHub's `NOASSERTION`), and its README header carries
`SPDX-License-Identifier: Apache-2.0` under an **Arm Limited** copyright.

**The row already said `license.rst`.** The rule for every later pass: **read the evidence a row cites
before re-probing it.** Extend the probe list with `license.rst` / `LICENSE.rst`.

### V3. 🆕 Two new rows, both permissive, both byte-read

| Repo | Licence (byte-read 2026-11-21) | ★ | Why it is here |
|---|---|--:|---|
| [LogosIntelligenceLab/SGDrive](https://github.com/LogosIntelligenceLab/SGDrive) | **MIT**, 1,077 bytes | 81 | **The only MIT-licensed driving model in this KB.** See *Driving policies & VLA models*. |
| [TUM-AVS/FM-AD-Survey](https://github.com/TUM-AVS/FM-AD-Survey) | **Apache-2.0**, 11,337 bytes (canonical) | 249 | TU Munich foundation-models-for-AD survey, pushed 2026-11-19. See *Survey/index layer*. |

### V4. 🔴 Rejected on licence: Xiaomi's L3 org shipped a 147★ model with no grant

[XiaomiAutoL3/DriveZero](https://github.com/XiaomiAutoL3/DriveZero) — **147★, measured `NONE`, no licence
file.** *"End-to-end driving beyond human demonstrations."* **Rejected.** Noteworthy because this KB
already holds **Xiaomi's `recogdrive` as Apache-2.0 (631★)**: **the same vendor is inconsistent across its
own repositories, so vendor reputation is not a licence signal.** Re-probe later — an unlicensed 147★
model is a plausible candidate for a grant being added.

### V5. 📈 Drift: the shelf is stable, and the movement is concentrated in one cluster

Of rows with ≥200 claimed stars, **the largest absolute moves are all in the VLA / world-model layer**:
`NVlabs/alpamayo-recipes` **205 → 245 (+40)**, `NVlabs/alpamayo2` **287 → 314 (+27)**,
`QwenLM/Qwen-Drive-1.0` **537 → 563 (+26)**, `OpenDriveLab/WorldEngine` **520 → 542 (+22)**. Everything
else with a large base moved by single digits (`openpilot` **64,192**, `PythonRobotics` 30,951 → 30,953).
**Attention is concentrating on the open VLA/world-model frontier, not on the stacks** — and the NVIDIA
Alpamayo line is the centre of it. Fast movers on a small base: `autowarefoundation/autoware_latent_drive`
**42 → 95**, `superdeman/cockpit-agent` **1 → 30**.
⚠️ **These are drift-since-the-row-was-written, not a measured growth rate** — rows carry snapshot dates
from 2026-10-31 through 2026-11-21. Direction is sound; do not quote a per-day figure.

### V6. 🔴 Declared gaps 2026-11-21 (verification pass) — searched, found nothing, recorded

| Query / target | Result |
|---|---|
| `SpaceDrive in:name` (named as a CVPR 2026 driving paper by an aggregator) | **No such repository resolves.** The aggregator named a paper, not a reachable repo. |
| `carlover` (named MIT automotive assistant via an ecosystems aggregator) | **5 repos, all 0–3★, all unlicensed junk.** The specific slug the aggregator cited does not resolve. **Second aggregator-sourced candidate to evaporate in one pass.** |
| Dealership ERP/CRM, permissive | **7th consecutive negative.** Leg returned general-purpose ERP only: `Dolibarr` **GPL-3.0** (7,889★, correctly held as copyleft), `YetiForceCRM` **`NOASSERTION` and unpushed since Sep 2024**, `SuiteCRM` did not resolve. **`open-mercato` (MIT, 1,953★) remains the only permissive option and it is a framework, not a dealership product.** |
| Model **weights** licences | **Unverifiable from this environment, 6th consecutive pass** — `huggingface.co` DNS-dead, re-probed this pass. |

---


## 🆕 What changed on 2026-11-21

**Channel breakthrough — the verification problem this file has carried since 2026-10-26 is solved.**
Every pass since then recorded that `curl -sI https://github.com` is **HTTP 403** and concluded that
licences and liveness therefore had to be inferred from rendered pages. Re-tested today: `github.com`
and `api.github.com` are still 403, **but two channels do work and were never tried together.**

| Channel | Status today | What it settles authoritatively |
|---|---|---|
| `git ls-remote --heads https://github.com/<owner>/<repo>` | ✅ works | **Existence and liveness.** Returns a 40-hex SHA for a live repo; fails with a credential prompt for one that is gone. Distinguishes live from 404 with no API quota. |
| `curl https://raw.githubusercontent.com/<o>/<r>/<branch>/LICENSE` | ✅ **HTTP 200** | **The licence grant, byte for byte.** No SPDX guessing. |
| `gh api -X GET search/repositories -f q='repo:<o>/<r>'` | ✅ works | Stars, forks, `pushed_at`, `archived`, `license.spdx_id`. |
| `gh api repos/<o>/<r>` | 🔴 403 | Per-repo REST is scoped to this session's own repositories. Use the **search** endpoint instead. |
| `curl -sI https://github.com` / `api.github.com` | 🔴 403 | Host policy. Not retryable — do not route around it. |
| `huggingface.co` | 🔴 does not resolve | Still no first-hand model-weight licence. Unchanged. |

**Consequence: this pass verified all 174 repository URLs in the KB and byte-read 152 LICENSE files.**
No row in this base is now a page-read guess. Future passes should start from these four channels.

### 1. 🔴 URL sweep: 174 URLs probed, 170 live, 3 genuinely dead, 1 false positive

All 174 distinct `github.com/<owner>/<repo>` URLs across the eight KB files were probed with
`git ls-remote`. **The result is better than it looks:** of the 3 dead URLs, **none is a recommendation.**

| Dead URL | Where it sits | Status |
|---|---|---|
| [RobertSloan22/tars-car-mcp](https://github.com/RobertSloan22/tars-car-mcp) | `agents/top.md` **exclusions** table + `agents/trending.md` as *"Rejected"* | Gone. It was already excluded for having no licence and being gated on a proprietary desktop app. **Its removal confirms the exclusion** — kept as a record, not promoted. |
| [luca1234413/MotionBastard](https://github.com/luca1234413/MotionBastard) | Legacy *"Pipeline automático"* block (2026-07-02) in both trending files | Gone. Already flagged in-file as **not automotive software** (After Effects motion design). |
| [vaisakhvenugopal/Deconstructing-BYD-s-Technology-Architecture](https://github.com/vaisakhvenugopal/Deconstructing-BYD-s-Technology-Architecture) | Same legacy block | Gone. Licence was `?` — never a usable grant. |

**Known false positives for the next sweep** (these are valid URLs that are not repositories, so
`git ls-remote` correctly fails on them — do not re-flag them):
`github.com/orgs/autowarefoundation` (organisation listing), `github.com/topics/automotive-ai` and
`github.com/topics/autonomous-driving` (topic pages — both verified to render, and both are **working
discovery channels** for this industry; see `repos/trending.md`). A sweep script should skip the
`orgs/` and `topics/` path prefixes.

**The pattern worth keeping:** all three dead URLs were **0★ rows added by an automated discovery pass**,
and all three had already been labelled unusable by a later human-grade pass. 0★ repositories are not
merely low-signal — **they are the ones that vanish.** Every repository in this base with ≥1★ is live.

### 2. ✅ Licence census by byte-read — and the published shelf beat the automated read 8 times

152 of the 170 live repos serve a LICENSE file; **18 serve none** (all 18 already labelled "no licence"
or licence-from-README in this base — see §4). Census of the 152:

| Grant (byte-read) | Count | Buildable for Globant? |
|---|--:|---|
| Apache-2.0 | 79 | ✅ Yes |
| MIT | 52 | ✅ Yes |
| MPL-2.0 | 3 | ✅ Yes — file-level copyleft only |
| BSD-3-Clause / BSD-2-Clause | 3 / 1 | ✅ Yes |
| EPL-2.0 | 2 | ✅ Yes — weak, file-level copyleft |
| CC0-1.0 | 3 | ✅ Yes (these are lists, not code) |
| AGPL-3.0 | 3 | ⚠️ Network copyleft — service-boundary risk |
| GPL-3.0 / GPL-2.0 | 3 / 2 | ⚠️ Strong copyleft |
| LGPL-3.0 / LGPL-2.1 | 2 / 1 | ⚠️ Linking exception only |
| **Total** | **152** | **143 permissive-or-weak (94%)** |

**The important result is a negative one.** An automated licence classifier run over these same 152 files
disagreed with this base's published cells on 8 repositories — **and the published cells were right every
time.** The cause is a single trap worth recording permanently:

> **Every GNU-family, MPL and EPL licence text names *other* licences inside its own body.**
> MPL-2.0 §1.12 defines "Secondary License" as the GPL/LGPL/**AGPL**. GPL-3.0 §13 references the
> **AGPL**. LGPL-3.0 appends the full GPL text. EPL-2.0 names **GPL-2.0** as a Secondary License.
> So *any* classifier that substring-matches a licence name anywhere in the file misclassifies.
> **Key on the document's title line, never on names appearing in the body.**

| Repo | Naive automated read | Published here (correct) |
|---|---|---|
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | AGPL-3.0 | **MPL-2.0** |
| [esmini/esmini](https://github.com/esmini/esmini) | AGPL-3.0 | **MPL-2.0** |
| [odoo/odoo](https://github.com/odoo/odoo) | AGPL-3.0 | **LGPL-3.0** |
| [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | AGPL-3.0 | **GPL-3.0** |
| [winterautollc/OpenAutoCore](https://github.com/winterautollc/OpenAutoCore) | AGPL-3.0 | **GPL-3.0** |
| [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | GPL-2.0 | **EPL-2.0** |
| [hcengineering/platform](https://github.com/hcengineering/platform) | GPL-2.0 | **EPL-2.0** |
| [openremote/openremote](https://github.com/openremote/openremote) | Apache-2.0 | **AGPL-3.0** |

The `openremote` case is the sharpest: its `LICENSE` is **172,870 bytes** because it bundles a full
dependency-licence listing that contains the Apache text. The project's *own* grant is in the first
paragraph — **AGPL-3.0**. A size-aware reader catches this; a substring matcher cannot.

**`odoo/odoo` is worth stating plainly**, because the rotation brief names Odoo as the ERP exemplar:
its LICENSE header reads *"Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3
(LGPLv3) … Since the LGPL is a set of additional permissions on top of the GPL, the text of the GPL is
included at the bottom as well."* **LGPL-3.0, byte-confirmed** — which is precisely why proprietary Odoo
modules are viable where they would not be under GPL or AGPL.

### 3. 🔴 Four licence cells the API cannot answer and this pass filled by byte-read

`license.spdx_id` returns `NOASSERTION` or `NONE` for these. The byte-read settles all four:

| Repo | ★ | API says | **Byte-read grant** | Why it matters |
|---|--:|---|---|---|
| [autoas/as](https://github.com/autoas/as) | 965 | `NOASSERTION` | **GPL-3.0 *OR* Commercial (dual)** — LICENSE opens *"Dual License: GPLv3 and Commercial"* | Was `NOASSERTION` here too. An AUTOSAR-class stack with a **commercial escape hatch** is a materially different procurement conversation from GPL-only. |
| [openremote/fleet-management](https://github.com/openremote/fleet-management) | 51 | `NOASSERTION` | **AGPL-3.0** | Was `NOASSERTION` here. Network copyleft on a fleet backend — now a known constraint, not an unknown. |
| [COVESA/vss-tools](https://github.com/COVESA/vss-tools) | 81 | `MPL-2.0` | **MPL-2.0** | Was *"⚪ not read this pass"*. Cell now filled. |
| [AtsushiSakai/PythonRobotics](https://github.com/AtsushiSakai/PythonRobotics) | 30,954 | `NOASSERTION` | **MIT** (*"The MIT License (MIT)"*) | The largest repo touching this base had no usable licence field. It is plain MIT. |

[waymo-research/waymo-open-dataset](https://github.com/waymo-research/waymo-open-dataset) (3,438★) shows
why `NOASSERTION` happens and why it must not be read as "no licence": the LICENSE states the repo is
**Apache-2.0 *excluding* `src/waymo_open_dataset/wdl_limited`**, which carries its own terms. A named
carve-out directory is actionable; `NOASSERTION` is not. **Use the code, avoid that one directory, and
treat the dataset itself as separately licensed.**

### 4. ✅ The 18 repos with no LICENSE file — this base already had them right

All 18 were cross-checked against their published cells. **No corrections needed.** Two are worth noting
because their cells are *better* than a LICENSE-file probe can be:
[TrampolineRTOS/trampoline](https://github.com/TrampolineRTOS/trampoline) (**GPL-2.0**) and
[navariltd/Fleet-Management-System](https://github.com/navariltd/Fleet-Management-System) (**GPL-3.0**)
serve no LICENSE file; this base read their grant from the README and source headers. A probe that only
fetches `LICENSE` would have downgraded both to "no licence" — **a regression dressed as a refresh.**

### 5. 🔄 Correction that changes a decision: Huly's *repo* is not frozen — its *hosted service* is

This base records `hcengineering/platform` (28,161★, EPL-2.0) as *"frozen and no longer actively
maintained"*, and `compose/patterns.md` cites it as the cautionary liveness example. **The underlying
notice says something different.** The README banner reads: *"The hosted Huly service is being
discontinued because its hosting is no longer being funded … migrate as soon as possible — we can help
you move to either a self-hosted setup or a hosted option."*

First-hand repository state today: `pushed_at` **2026-11-09**, `archived` **false**, and the last five
commits are real fixes, not README edits alone — `fix(github): do not persist the Octokit client in the
user integration secret` (2026-11-05), `fix(gantt)` (2026-11-04), `fix(contact)` (2026-11-02).

**The conflation was "hosted SaaS shutting down" → "project dead", and it runs the wrong way for us.**
The vendor's own recommended path is now **self-hosting**, the code is live, and EPL-2.0 is weak
file-level copyleft. For a Globant engagement that would self-host anyway, Huly moved from *avoid* to
*viable*. The genuine risk is commercial sustainability of the upstream, not abandonment of the code.
The liveness lesson in `compose/patterns.md` still stands — **but it needs a different example**, because
this one was never a case of a dead repo.

### 6. 🆕 New rows this pass — four small agents, one rejection

| Agent | Repo | Licence (byte-read) | ★ | Last push | What it does | Origin |
|---|---|---|--:|---|---|---|
| 🆕 Dealer AI Skills | [arielcoro/dealer-ai-skills](https://github.com/arielcoro/dealer-ai-skills) | **MIT** | 3 | 2026-10-21 | Installable agent skills for **car-dealer retail ops**: SEO/AEO/GEO, BDC, F&I, fixed ops, equity mining, customer lifecycle. Runs on Claude Code, Codex, Cursor, Gemini CLI. | **North America** — US franchise/independent dealer vocabulary (BDC, F&I, equity mining) throughout |
| 🆕 Waypoint | [rogue-media-lab/waypoint](https://github.com/rogue-media-lab/waypoint) | **MIT** | 1 | 2026-11-13 | Service-advisor assistant over SQLite with **VIN decoding and labour-time lookup**. | North America (service-advisor / labour-guide model) |
| 🆕 OmniIntent | [neura-edit/omni-intent](https://github.com/neura-edit/omni-intent) | **MIT** | 1 | 2026-10-03 | **On-device multi-intent routing + deterministic slot extraction** for cockpits, Kotlin. Explicitly *"zero auto-regressive generation delay, automotive-grade determinism"* — no LLM in the hot path. | Not stated |
| 🆕 deeptest-talking-manual | [keklikci/deeptest-talking-manual-26](https://github.com/keklikci/deeptest-talking-manual-26) | **MIT** | 0 | 2026-08-20 | Test generator that hunts **omitted safety warnings** in LLM-backed owner's-manual assistants. | Not stated |
| 🔴 **REJECTED** | [mikko-lab/kopilotti-sales-demo](https://github.com/mikko-lab/kopilotti-sales-demo) | 🔴 **"All Rights Reserved"** | 0 | 2026-10-14 | Used-car price negotiation with rule-based safety bounds. Interesting design; **no grant whatsoever** — LICENSE reads *"No part … may be copied, distributed, modified, or used commercially without prior written permission."* | — |

**`omni-intent` is the one with a design idea worth stealing even at 1★:** it treats cockpit intent as a
*routing* problem with deterministic slot extraction rather than a generation problem, which is the only
shape that survives an automotive latency budget. It pairs directly with the C1–C5 cockpit-AI grading
China published this year (see `intel/market.md`).

**`dealer-ai-skills` is the first dealer-retail agent in this base with a real MIT grant.** It is 3★ and
single-author — but the §1 finding applies in reverse: it is ≥1★, live, and licensed, and it occupies the
dealership-operations slot this base previously had to fill with general-purpose ERP/CRM.

### 7. 🔴 Declared gaps 2026-11-21 — searched, found nothing, recorded

- **No open-source dealership DMS exists.** Searched `open source platform automotive ERP CRM dealership
  MIT Apache` plus iDempiere / XTuple / Compiere / OFBiz / Krayin / Huly / Open Mercato. Every result is a
  **general-purpose** ERP/CRM. There is no open DMS with inventory, F&I and deal-desk modules. `xtuple/xtuple`
  is **gone** (404 today). [idempiere/idempiere](https://github.com/idempiere/idempiere) is live (678★,
  pushed 2026-11-20) but **GPL-2.0** — see `verticals/solutions.md`.
- **No LATAM-origin automotive AI repository found.** Four region-scoped searches run. Not one
  LATAM-origin automotive agent or platform surfaced. This is an **informed gap, not coverage** — see the
  LATAM subsection of `intel/market.md` for what the region does have (industrial policy, no AI-specific
  automotive rule).
- **No GitHub "trending for automotive" feed** — sixth consecutive pass recording this. The working
  substitute remains the search API with star and date floors, documented in `repos/trending.md`.
- **`huggingface.co` still does not resolve**, so no model-weight licence is first-hand. Unchanged since
  2026-10-26.

---

## 🆕 What changed on 2026-11-19

> **Verification method this pass.** `curl -sI https://github.com/...` and `https://api.github.com/...`
> both return **HTTP 403** through this session's egress proxy (re-tested today, host-level policy
> denial — not a GitHub rate limit). Two channels do work and both were used:
> 1. **`gh api -X GET search/repositories`** — this is the GitHub REST API itself, so
>    `license.spdx_id`, `stargazers_count`, `forks_count`, `pushed_at`, `created_at` and
>    `open_issues_count` below are **first-hand API fields**, not scraped numbers. Every repo in this
>    section was re-queried by exact `repo:owner/name` and **returned**; a 404 would have returned
>    nothing. 39 of 39 resolved.
> 2. **rendered repository page** (for README substance) and **`raw.githubusercontent.com`** (for the
>    LICENSE file byte-for-byte, which is how `AWSIM` was settled below).
>
> `huggingface.co` still does not resolve in this session, so **no model-weight licence was verified
> first-hand** this pass either. Weights claims stay labelled unverified.

### 1. 🆕 The headline: the automotive agent layer is no longer a 0–26★ curiosity. It is 2,907★, and it is a *compliance* agent, not a driving agent.

For four passes this KB has recorded the automotive agent layer as real but tiny — "0–8 stars",
then "0–26 stars". That framing is now wrong, and it was wrong because the KB was looking in the
vehicle and not in the engineering office.

**[jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite)** —
**MIT, 2,907★, 141 forks**, created 2026-05-01, last push 2026-10-16 — is **two orders of magnitude
larger than anything previously recorded in this category**. It is 76 *builder + reviewer* skill pairs
(the About line says "100+", the page header says 152 — the count is inconsistent on the repo's own
page, recorded here as found) covering, read from the rendered page:

- **ISO 26262** functional safety — HARA, FSC/TSC, hardware and software lanes, FMEDA, safety case
- **ISO/SAE 21434** cybersecurity — TARA, cybersecurity goals, incident response, secure coding
- **ISO 21448 (SOTIF)** for ADAS/AV
- **AIAG-VDA / IATF 16949** — APQP, DFMEA, PFMEA, control plans, PPAP
- **Automotive SPICE** — assessment, gap analysis, improvement plans
- **Bus & diagnostics** — CAN/DBC, LIN, FlexRay, automotive Ethernet, K-Matrix, bus load, gateway
  routing; UDS, DTCs, CDD, ODX, DEM configuration
- **AUTOSAR** Classic and Adaptive; **calibration** (A2L, DCM); **MBSE/SysML**; **V&V** with
  traceability matrices; programme management (risk registers, gate reviews, change impact)

Each builder takes JSON input plus an upstream artefact and **emits `.xlsx`**; each builder is paired
with a reviewer skill that checks the builder's output and produces a dashboard, and **reviewers never
modify source artefacts** — gaps become recommended actions. Installation is "Save skill" in Cowork or
Claude Desktop; **the page does not mention Claude Code or any non-Claude runtime.**

**Why this matters more than its star count:** this is the *deliverable* side of an automotive
engagement, not the vehicle side. It is the artefact pack a Tier-1 programme actually ships.

**🔴 Engagement risk, stated plainly:** the repository page carries **no disclaimer that outputs are
not certified** and no statement that a qualified engineer must validate them — while advertising
coverage of six safety/quality standards and the word "compliance". Treat generated artefacts as
**drafts for a named responsible engineer to own**. Do not let a client see an ISO 26262 safety-case
spreadsheet whose provenance is an unreviewed skill run. See `compose/patterns.md` → **P14**.

### 2. 🆕 "Assurance-as-code" is now a category, not an anecdote — three independent projects, one of them created today

| Repo | Licence | ★ / forks | Created | What it actually ships |
|---|---|---|---|---|
| [jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite) | **MIT** | 2,907★ / 141f | 2026-05-01 | 76 builder+reviewer skill pairs → `.xlsx` artefacts across ISO 26262 / 21434 / 21448 / ASPICE / AIAG-VDA |
| [jherrodthomas/LionDriver](https://github.com/jherrodthomas/LionDriver) | **MIT** | 65★ / 3f | 2026-10-09 | openpilot derivative carrying a **living safety case: 36 claims, 50 evidence items, 42 open defeaters, 0 accepted**; 89 V-cycle work products (85 draft, 4 skeleton) |
| [Lieubk/automotive-safety-security-assurance-kit](https://github.com/Lieubk/automotive-safety-security-assurance-kit) | **MIT** | 2★ / 0f | **2026-11-19 (today)** | Claude Code skills, agents and a **trace engine** for Automotive SPICE 3.1/4.0, ISO 26262, ISO/SAE 21434 — "the toolkit drafts and checks; people decide" |

**The contrast between rows 1 and 2 is the finding.** Same author, same month, opposite epistemics:

- **LionDriver** cites ISO 26262, ISO 21448, ISO/SAE 21434, **ISO/PAS 8800**, **UL 4600** and
  Automotive SPICE, and then **explicitly claims no compliance, because no assessment has been
  performed**. It publishes **42 unresolved defeaters** against its own safety case, says no release
  build exists, says development builds must not be used on public roads outside a controlled test
  regime, names its first *evaluated* configuration (**Toyota Corolla E210**) and states that **no
  configuration is yet assurance-supported**. Its field-monitoring process has a first live case tied
  to **NHTSA PE26007**. Automated checks of inherited safety code run in CI but are **not yet reviewed
  as evidence**.
- **automotive-skills-suite** has 45× the stars and none of that hedging.

For a studio, LionDriver is the better *template* and the skills suite is the better *tool*. Row 3
(created today, 2★) matters only as the third independent data point: **two projects is a coincidence,
three in six weeks is a category.** Expect clients to arrive holding one of these.

### 3. 🆕 Agents now drive real cars, on a published harness, with a hard speed ceiling — this closes a standing gap

**[aditya-ramabadran/drivingbench_harness_code](https://github.com/aditya-ramabadran/drivingbench_harness_code)**
— **MIT, 63★, 8 forks**, created 2026-09-18, pushed 2026-11-11. Earlier passes recorded that there was
no benchmark in which an LLM agent actually actuates a vehicle. There is now.

- **MCP server name:** `drivingbench_sandbox`. Three tools, read from the page:
  `observe()` → road image(s) + state summary (speed, measured steering, whether a command is
  executing, timestamp, **image age**); `set_motion(direction, steering_pct 0–100, speed 0.5–3.5 m/s,
  duration 5–60 s, reason)` where **the `reason` string is logged for the operator and never sent to
  the controller**; `stop_now()` → cancel + brake.
- **Safety envelope:** operator-set speed ceiling (**default 3 m/s**), **hard cutoff at 6 m/s**,
  command expiry, and cancellation on brake / gas / steering override / disengagement. Described as
  *"research software for closed courses"*, parking-lot speed, human supervising.
- **Real platforms:** a **comma four** on a pinned openpilot build (upstream `59fcd340`); a **Toyota
  with torque steering** (recent TSS2, developed on a Corolla); a **Tesla Model 3 HW3** with angle
  steering. Laptop side: macOS + Python 3.12 + `uv`; Linux can run the gateway in the foreground.
- **Simulator:** the v1.1 course as a **Gaussian splat**, real control stack over a Tesla model fitted
  from logs, scored on progress / cone contacts / finish exactly as the real car. Runs with placeholder
  frames if you have no splat.
- **Three client classes benchmarked:** chat models via MCP clients (Codex, Claude Code, Cursor); API
  models via a runner loop (OpenRouter, Gemini API); and **trained driving policies / VLAs served over
  HTTP returning timed curvature + speed plans** — so an open VLA and a chat model compete on one
  harness.
- **Traces:** every tool call, telemetry sample, settings change and **image the model saw** is
  recorded and replayable in a browser viewer.
- ⚠️ **No results and no leaderboard are published on the repository page.** It links `drivingbench.com`;
  no scores are visible, Releases is empty. So this is a **harness finding, not a ranking finding** —
  do not quote a DrivingBench score to a client.

The `reason`-is-never-sent design and the image-age field are the two details worth copying into any
Globant vehicle-agent architecture: the first stops prompt text reaching an actuator, the second makes
staleness a first-class input.

### 4. 🆕 The openpilot ecosystem is a layer, and the hardware bundle is coming apart

Previous passes treated openpilot as a single row. It is a supply chain, and this pass it visibly
*unbundled from comma's hardware*:

| Repo | Licence | ★ / forks | What it is |
|---|---|---|---|
| [commaai/openpilot](https://github.com/commaai/openpilot) | **MIT** | **64,177★** / 11,410f | The anchor. 300+ supported cars. Pushed 2026-11-19. |
| [sunnypilot/sunnypilot](https://github.com/sunnypilot/sunnypilot) | **MIT** | 2,178★ / — | 350+ makes/models, tracks comma's safety policy |
| [zoompilot/jetlink](https://github.com/zoompilot/jetlink) | **MIT** | 57★ / **40f** | **Runs openpilot's large driving model on Jetson Orin Nano, macOS, iOS, Android and CUDA laptops** with only a comma device and a USB3 cable |
| [zoompilot/zoompilot](https://github.com/zoompilot/zoompilot) | **MIT** | 37★ / 31f | Driver-assistance for **Mazda** and others; pushed 2026-11-19 |
| [StarPilotHQ/StarPilot](https://github.com/StarPilotHQ/StarPilot) | **MIT** | 163★ | Tuning-focused fork |
| [YassineYousfi/openpilot.distill](https://github.com/YassineYousfi/openpilot.distill) | **MIT** | 38★ | **Distil openpilot using your own drives** |
| [commaai/connect](https://github.com/commaai/connect) | **MIT** | 153★ | Fleet/experience management for openpilot |

**Read `jetlink`'s fork-to-star ratio (40 forks on 57 stars).** That is a *build* signal, not a
bookmarking signal — people are porting it. Combined with `openpilot.distill`, the MIT driving model is
becoming portable to hardware a client already owns. For a Globant engagement this moves "can we run a
real driving model on the client's compute?" from a research question to an integration question.

### 5. 🆕 The vehicle-data MCP layer grew a 142★ leader, and the useful ones are read-only by default

| Repo | Licence | ★ | What it exposes |
|---|---|---|---|
| [cobanov/teslamate-mcp](https://github.com/cobanov/teslamate-mcp) | **MIT** | **142★** / 25f | Queries a **TeslaMate** database — drive/charge history and analytics. **Now the largest automotive MCP server recorded in this KB.** 0 open issues. |
| [cyanheads/nhtsa-vehicle-safety-mcp-server](https://github.com/cyanheads/nhtsa-vehicle-safety-mcp-server) | **Apache-2.0** | 3★ | **VIN decode, recalls, complaints, crash ratings, investigations** over NHTSA data. STDIO or Streamable HTTP. |
| [AbbottDevelopments/shopmonkey-mcp-server](https://github.com/AbbottDevelopments/shopmonkey-mcp-server) | **MIT** | 3★ / 8f | **69 tools** over the Shopmonkey REST API v3 — work orders, customers, vehicles, inventory, appointments, labour |
| [october-dev/car-use](https://github.com/october-dev/car-use) | **MIT** | 7★ | "Let your agent use your car" — reads and diagnoses real cars over **OBD-II**, with a **built-in virtual car**. 36 open issues (very young, created 2026-11-11). |
| [christianOrona/wtfault-scanner](https://github.com/christianOrona/wtfault-scanner) | **Apache-2.0** | 3★ | Agentic OBD-II scanner, *"never makes anything up"* — reads every module on the bus and **every number is clickable back to the raw bytes** |
| [Sherin-SEF-AI/CanLab](https://github.com/Sherin-SEF-AI/CanLab) | **MIT** | 94★ / 9f | CAN-capture reverse engineering: finds counters/checksums/signal boundaries, DBC builder verified against real frames, exports **DBC + openpilot + Wireshark** dissectors. **Injection is bench-only and stays disarmed until armed.** |
| [bpawnzZ/lemonwrench](https://github.com/bpawnzZ/lemonwrench) | **MIT** | 21★ | Agent skill: **free OEM service manuals → procedure, torque table, labelled figures. 69 makes, 1960–2025.** |
| [zimconsulting-ops/med-vehicle-intelligence](https://github.com/zimconsulting-ops/med-vehicle-intelligence) | **MIT** | 1★ | 4-tool repair/maintenance advisory MCP server |

The **design convention has settled**: read-only by default, injection/actuation explicitly disarmed,
provenance clickable to raw bytes. `wtfault-scanner` and `CanLab` are the two to copy. This is the same
human-gate pattern recorded as **T8** in `intel/trends.md`, now visible in the code rather than the
README.

### 6. 🆕 Cockpit, requirements and procurement agents — the non-driving automotive agent spread

| Repo | Licence | ★ | Role |
|---|---|---|---|
| [yancent-dao/cockpit-agent-sim](https://github.com/yancent-dao/cockpit-agent-sim) | **MIT** | 98★ | Smart-cockpit agent framework (CN): zero-backend, **tiered permissions, confirmation flow**, card orchestration, **fast/slow dual-layer**, real third-party integrations; "add a capability = add data, not code" |
| [yorkeccak/takt](https://github.com/yorkeccak/takt) | **MIT** | 19★ | Deep-research agent for **automotive procurement and R&D** — one prompt → board-ready PDF/PPTX/DOCX/CSV from 100+ sources (patents, SEC filings, papers) |
| [BUAksakal/reqlens](https://github.com/BUAksakal/reqlens) | **MIT** | 3★ | **LangGraph supervisor + LlamaIndex RAG** agents extract requirements from PDF specs and flag conflicts and vague wording, **engineer in the loop** |
| [aws-samples/sample-manufacturing-automotive-ai-toolkit](https://github.com/aws-samples/sample-manufacturing-automotive-ai-toolkit) | **MIT-0** | 19★ / 7f | **First hyperscaler-published** automotive + manufacturing agent sample set. **MIT-0 = no attribution requirement**, the most permissive licence in this KB. |
| [LeventKent/automotive-sdlc-agent-for-mil-sil-hil](https://github.com/LeventKent/automotive-sdlc-agent-for-mil-sil-hil) | **MIT** | 2★ | V-model MIL/SIL/HIL tooling agent |
| [ThinkOffApp/CarWatch](https://github.com/ThinkOffApp/CarWatch) | 🔴 **AGPL-3.0** | **306★** / 20f | "Your car as a chat-room agent": Raspberry Pi 5 + dashcam + local AI. **Highest-starred automotive agent after the skills suite — and unusable in a client deliverable.** |

`cockpit-agent-sim`'s **fast/slow dual layer + confirmation flow + tiered permissions** is the most
directly reusable in-vehicle HMI agent architecture found so far, and it is MIT.

### 7. 🆕 Driving-policy and world-model layer — this is where APAC and the labs are

| Repo | Licence | ★ | Venue / note |
|---|---|---|---|
| [xiaomi-research/recogdrive](https://github.com/xiaomi-research/recogdrive) | **Apache-2.0** | **631★** / 78f | **ICLR 2026** — reinforced cognitive framework for end-to-end AD. **Xiaomi Research.** Pushed 2026-11-19. |
| [nv-tlabs/omni-dreams](https://github.com/nv-tlabs/omni-dreams) | **Apache-2.0** | 367★ | **NVIDIA OmniDreams** — world model generating photorealistic AV-sim video **in real time** |
| [LMD0311/HERMES](https://github.com/LMD0311/HERMES) | **Apache-2.0** | 265★ | ICCV 2025 — unified driving world model, 3D understanding + generation |
| [H-EmbodVis/SimWAM](https://github.com/H-EmbodVis/SimWAM) | **MIT** (LICENSE read raw; GitHub API says `NOASSERTION`) | 212★ | Simple World Action Model for E2E AD |
| [curryqka/AgentThink](https://github.com/curryqka/AgentThink) | **Apache-2.0** | 154★ | **EMNLP 2025** — agent-style VQA for autonomous driving |
| [TabGuigui/WorldDrive](https://github.com/TabGuigui/WorldDrive) | **Apache-2.0** | 85★ | **NeurIPS 2026** — unifies scene generation and planning |
| [AFARI-Research/WA-JEPA](https://github.com/AFARI-Research/WA-JEPA) | **Apache-2.0** | 89★ | Video-JEPA rethought for world-action modelling |
| [HaoranZhuExplorer/AD-E2E-JEPA](https://github.com/HaoranZhuExplorer/AD-E2E-JEPA) | **Apache-2.0** | 82★ | JEPA for E2E AD |
| [H-EmbodVis/HERMESV2](https://github.com/H-EmbodVis/HERMESV2) | **Apache-2.0** | 73★ | **IEEE TPAMI** — HERMES++ |
| [chenshi3/DriveWAM](https://github.com/chenshi3/DriveWAM) | **Apache-2.0** | 70★ | **NeurIPS 2026** — video generative priors for world-action modelling |
| [ASGuard-UCI/safedrive-vla](https://github.com/ASGuard-UCI/safedrive-vla) | **Apache-2.0** | 36★ | **CoRL 2026** — navigation-conditioned world-model dreaming, conflict-aware |
| [OpenDriveLab/ViRA](https://github.com/OpenDriveLab/ViRA) | **Apache-2.0** | 38★ | *"Do better visual representations always lead to better end-to-end AD?"* |
| [FrankRun/WCog-VLA](https://github.com/FrankRun/WCog-VLA) | 🔴 **no licence** | 76★ | Dual-level world-cognitive VLA — **do not use** |
| [xiongqi123123/MarginAD](https://github.com/xiongqi123123/MarginAD) | 🔴 **no licence** | 41★ | Safety- and physics-aware planning — **do not use** |

**Apache-2.0 is now the overwhelming default in this layer** (11 of 14 rows), which is a change worth
recording: the research tier has become *licence-safe by convention*. The two no-licence rows are
listed so nobody re-searches them.

### 8. 🆕 Survey/index layer — the cheapest way to stay current between passes

| Repo | Licence | ★ | Why track it |
|---|---|---|---|
| 🆕 [TUM-AVS/FM-AD-Survey](https://github.com/TUM-AVS/FM-AD-Survey) | **Apache-2.0** (`LICENSE` byte-read 2026-11-21, 11,337 bytes — full canonical text) | **249★** | **New to this KB, and it is the academically strongest index in this layer.** Foundation-models-for-autonomous-driving survey from **TU Munich's Autonomous Vehicle Systems chair** — a named university group rather than an anonymous awesome-list, which is why it is worth tracking separately from the lists above. **Pushed 2026-11-19, i.e. actively maintained.** Use it as the between-pass reading list for the VLA/world-model layer in section 7. |
| [Thinklab-SJTU/Awesome-LLM4AD](https://github.com/Thinklab-SJTU/Awesome-LLM4AD) | **Apache-2.0** | **1,906★** / 115f | LLM/VLM/VLA/world-model for AD, continually updated. **The single best map of this space.** |
| [iDoka/awesome-canbus](https://github.com/iDoka/awesome-canbus) | **CC0-1.0** | **3,571★** / 426f | CAN bus tools, hardware, resources — security/RE oriented |
| [worldbench/awesome-3d-4d-world-models](https://github.com/worldbench/awesome-3d-4d-world-models) | **Apache-2.0** | 1,031★ | **TPAMI 2026** survey of 3D/4D world modelling |
| [leofan90/Awesome-World-Models](https://github.com/leofan90/Awesome-World-Models) | **BSD-3-Clause** | 2,059★ | World models incl. AD |
| [LMD0311/Awesome-World-Model](https://github.com/LMD0311/Awesome-World-Model) | 🔴 no licence | 2,304★ | Reference only — **do not vendor the list** |
| [Little-Podi/Collaborative_Perception](https://github.com/Little-Podi/Collaborative_Perception) | 🔴 no licence | 639★ | V2I/V2V/V2X cooperative-perception digest. Reference only. |
| [szenergy/awesome-lidar](https://github.com/szenergy/awesome-lidar) | **CC0-1.0** | 1,373★ | LiDAR vendors, datasets, algorithms |
| [RYNing/Awesome-Post-Training-In-Autonomous-Driving-Papers](https://github.com/RYNing/Awesome-Post-Training-In-Autonomous-Driving-Papers) | `NOASSERTION` | 43★ | Post-training for E2E AD — distillation, preference alignment, RL, test-time refinement. Supports **T3**. |

### 9. 🔴 Licence findings that change a decision this pass

1. **`autowarefoundation/AWSIM` is NOT Apache-2.0.** The GitHub API reports `NOASSERTION`; the LICENSE
   file fetched raw from `raw.githubusercontent.com/autowarefoundation/AWSIM/main/LICENSE` begins
   *"AWSIM Licenses — AWSIM License Applies to autowarefoundation/AWSIM repositories and all content
   contained in the Releases"*. It is a **bespoke licence**, 765★/163f. Autoware itself
   (Apache-2.0) and `autoware_universe` (Apache-2.0) are unaffected. **Read the AWSIM terms before any
   client simulation deliverable depends on it.**
2. **`auto-agent-protocol/auto-agent-protocol`** — API reports `NOASSERTION`; the LICENSE file at
   `main` is the **Apache License 2.0 verbatim**. GitHub's classifier is producing a false negative,
   as recorded on 2026-11-13 for other repos. Figures today: **112★, pushed 2026-11-19.**
   Still: confirm there is no second licence file before relying on it.
3. **🆕 Name collision, and it is a procurement hazard.**
   [visionpilot-project/VisionPilot](https://github.com/visionpilot-project/VisionPilot) — **MIT, 43★**,
   a BeamNG.tech-based modular AD *simulation* platform with Foxglove visualisation — is **a different
   project** from
   [autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot) —
   **Apache-2.0, 928★/197f**, the productionizable L2 ADAS stack. Different owners, different licences,
   different purpose, near-identical names. **Always paste the full `owner/name`** in a statement of
   work.
4. **`TOSUN-Shanghai/TSMaster`** — **LGPL-2.1, 442★** — bus monitoring/simulation/diagnostics/
   calibration across Vector, IXXAT, PEAK, Kvaser and others. The page states it is **free for research
   and education for some features**. LGPL **plus** feature-gating: treat as a tool, never as a
   component of a shipped product.
5. **`ThinkOffApp/CarWatch` — AGPL-3.0, 306★.** Strong network copyleft. Reference architecture only.

### 10. 🔴 Declared gaps 2026-11-19 — searched, found nothing, recorded so nobody re-runs it

These are **informed gaps**, with the query that produced them:

| Query run (`gh api search/repositories`) | Result |
|---|---|
| `EV battery charging AI in:name,description pushed:>2026-08-01 stars:>15` | **0 repos.** There is no maintained, non-trivial open EV-charging/battery-AI project above 15★ in the last quarter. |
| `automotive manufacturing quality inspection AI in:name,description pushed:>2026-06-01 stars:>3` | **0 repos.** The plant-floor vision/quality layer is **entirely proprietary** in open source terms. |
| `fleet management telematics in:name,description pushed:>2026-08-01 stars:>5` | **2 repos only** (`openremote/fleet-management` 51★ `NOASSERTION`; `santoshiimind/fleet-management-system` Apache-2.0 8★). Confirms the telematics gap for a fifth pass. |
| `car dealership management in:name,description,topics pushed:>2026-01-01` | 408 repos, **highest star count = 5**, overwhelmingly unlicensed student projects. **The DMS gap is re-confirmed with a fresh query** — see `verticals/solutions.md`. |
| Region of origin, automotive agents | **No LATAM-origin automotive AI repository was found in any query this pass.** Origins observed: US, China, Germany, Türkiye, Korea, India. This is a real gap, not an absence of searching — see `intel/market.md` → LATAM. |
| Model weights | `huggingface.co` does not resolve through this session's proxy. **No weight licence verified first-hand.** |

## What changed on 2026-11-13

1. 🆕 **The headline: there is now a credible Apache-2.0 production L2 ADAS stack, and it is not a research
   model.** `autowarefoundation/vision_pilot` — **Apache-2.0, 927★, 196 forks, 4,282 commits** — is
   *"a productionizable and safety certifiable implementation of an open-source L2 ADAS system."* It ships
   **ACC, FCW, AEB, LKAS, LDW, ISA and single-lane hands-free highway Autopilot**, runs **mapless** (no HD
   maps), and its roadmap names **ISO 26262 and ISO 8800** verification. For four passes this KB has said
   the only large permissive automotive codebase was openpilot (MIT). That is no longer the only one, and
   the new one is **Apache-2.0 and foundation-governed**.
2. 🆕 **The Autoware Foundation shipped an entire E2E model zoo in three days (10–12 Nov 2026).** Not one
   release: `vision_pilot`, `alpamayo-autoware`, `autoware_latent_drive`, `scene_3d`, `ego_lanes`,
   `autoware.trucks`, plus `agnocast` infrastructure. Eight repositories verified below. The open E2E
   driving field stopped being "a few competing models" and became **one vendor-neutral org publishing a
   stack**.
3. 🔴 **And one of them cannot be used.** `autoware_latent_drive` (42★) has **no licence**: no sidebar
   field, no statement in the README, and `LICENSE`, `LICENSE.md`, `LICENSE.txt` and `license.rst` all
   **404 on `main`**. It is the third instance of this exact defect in this KB (after `j2534-mcp-server`
   and, in the education KB, `mcp-canvas-lms`) — and the first time it has happened **inside a major
   foundation's own org**. A repository being published by the Autoware Foundation is not a licence.
4. 🟢 **A GitHub "Other" licence label was wrong, and reading the file fixed it.**
   `autoware-safety-island` (8★, 608 commits) shows as **"Other"** in the org listing because its licence
   lives in **`license.rst`**, not `LICENSE`. Fetched raw, it is **verbatim Apache License 2.0**. Shelved
   as Apache-2.0. GitHub's detector is not the licence.
5. 🆕 **The diagnostics-agent category got its first double-digit-star real agent, and it moved under a new
   name.** `farzadnadiri/mcp-can` — the URL every search result still gives — **now resolves to
   `farzadnadiri/Peykan`** (MIT, 26★). A rename, same defect class as the `openedx/edx-platform` →
   `openedx/openedx-platform` rename this pipeline recorded in the education KB. **26★ makes it the
   highest-starred actual diagnostic agent found in four passes** (Auto Agent Protocol's 110★ is a *spec*,
   not an agent).
6. ⬆️ **openpilot 64.0k → 64.1k**, and it now says **300+** supported cars. 🆕 Its fork
   **`sunnypilot/sunnypilot` (MIT, 2.2k★, 19,012 commits) claims 350+ car makes and models** — more
   vehicle coverage than upstream, under the same MIT grant. This KB had no row for it.
7. 🔄 **Autoware 12.2k★ — unchanged** from 2026-10-31.

## Headline finding — revised this pass

For three passes this KB recorded: *"the automotive AI agent category is not where the permissively-licensed
value is; the buildable assets are driving policies and SDV infrastructure."* **That is now half wrong, and
the half that changed is the important one.**

Repeating the mandated searches (`top open source AI agents automotive 2026 github MIT`,
`github trending automotive AI 2026`) *still* returns general-purpose agent frameworks with no automotive
content — OpenClaw, OpenCode, OpenHands, CrewAI, Hermes Agent, AutoGPT (the last reported **archived
28 Jan 2026**). The generic-agent search channel remains a dead end for this industry and should be
treated as such.

**But the industry-specific channel is now productive.** Searching for the *mechanism* rather than the
category — `automotive MCP server vehicle diagnostics agent open source github 2026` — returned **eight
distinct vehicle-diagnostics MCP servers**, five of which this KB had no row for. The lesson for the next
pass is methodological: **in automotive, search the protocol, not the buzzword.**

## Production & reference ADAS stacks

| Agent / stack | Repo | Licence | Stars | What it is |
|---|---|---|--:|---|
| 🆕🔄 **Vision Pilot** | [autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot) | Apache-2.0 | 927 | **The most consequential new row in this KB this pass.** *"Free and fully open-source L2 ADAS stack powered by End-to-End AI technology"* — and in the README, *"a productionizable and safety certifiable implementation."* Features: **ACC, FCW, AEB, LKAS, LDW, ISA, single-lane hands-free highway Autopilot**, **mapless** (no 3D HD maps). Architecture is a *"Hybrid End-to-End AI Architecture"*: data *"processed in parallel by perception AI models for safety, and End-to-End AI models for performance"* — three models: **AutoSpeed** (closest in-path object), **AutoSteer** (ego path waypoints), **AutoDrive** (E2E distance + in-path presence + road curvature). Input: **a single front monocular camera, 52–55° HFOV, 1–2 MP**. Runs on **ONNX Runtime**, GPU (CUDA) or **CPU**, Docker, optional ROS 2, closed-loop in **CARLA 0.9.16**. v1.0 artifacts (`VisionPilot-1.0-x86_64.deb`). Roadmap: radar fusion, 8 MP/120° camera, **ISO 26262 + ISO 8800**. 196 forks, 4,282 commits. ⚠️ "Safety certifiable" is an aspiration — certification is a roadmap item, not a status. Note the README's clone command says `autoware_vision_pilot.git` while the repo is `vision_pilot`. |
| 🔄 **openpilot** | [commaai/openpilot](https://github.com/commaai/openpilot) | MIT | 64.1k | *"openpilot is an operating system for robotics. Currently, it upgrades the driver assistance system on 300+ supported cars."* Still the largest permissive automotive codebase. 64.0k → **64.1k** this pass. |
| 🆕 **sunnypilot** | [sunnypilot/sunnypilot](https://github.com/sunnypilot/sunnypilot) | MIT | 2.2k | *"sunnypilot is an open source driver assistance system."* The significant openpilot fork, **MIT like upstream**, and it advertises *"over 350 supported car makes and models"* — **broader vehicle coverage than openpilot's own 300+**. 19,012 commits. For an engagement whose blocker is "is this client's vehicle supported", the fork may answer yes where upstream answers no. |
| 🔄 **Autoware** | [autowarefoundation/autoware](https://github.com/autowarefoundation/autoware) | Apache-2.0 | 12.2k | *"Autoware - the world's leading open-source software project for autonomous driving."* ROS 2 based, vendor-neutral foundation governance. Unchanged this pass. |
| 🔄 **Apollo** | [ApolloAuto/apollo](https://github.com/ApolloAuto/apollo) | Apache-2.0 | 26.9k | Baidu's open AV platform; README line is **Apollo 11.0**, *"focuses on the large-scale deployment of functional autonomous vehicles."* ⚠️ Partially open — HD maps and cloud services retained. Figures carried from 2026-10-31. |
| 🆕 **autoware.trucks** | [autowarefoundation/autoware.trucks](https://github.com/autowarefoundation/autoware.trucks) | Apache-2.0 | 2 | *"Everything specific to trucking autonomy."* README: an open-source system for **highway trucking autonomy, starting at SAE Level 2+ highway piloting and working toward Level 4**. 9 commits — this is a charter, not a codebase, and is listed as a **watch item** because trucking is where North American autonomy money is actually moving (see Kodiak in `intel/market.md`). |

## Driving policies & VLA models

| Agent / model | Repo | Licence | Stars | What it is |
|---|---|---|--:|---|
| 🆕 **SGDrive** | [LogosIntelligenceLab/SGDrive](https://github.com/LogosIntelligenceLab/SGDrive) | **MIT** (`LICENSE` byte-read 2026-11-21, 1,077 bytes, *"Copyright (c) 2025 Logos Robotics Group"*) | 81 | **New to this KB.** CVPR-2026-cited driving model from Logos Robotics Group. **The reason to care is the licence, not the star count: MIT is the most permissive grant in this entire table** — every other model row here is Apache-2.0 at best, and several carry no grant at all. For a client deliverable that must be sublicensed or shipped inside a proprietary stack, **an 81★ MIT model can be worth more than an 800★ Apache-2.0 one**. Last pushed 2026-10-23. ⚠️ Small project, single-org provenance, no independent reproduction found — treat as a licence-safe starting point, not a production policy. |
| 🆕 **alpamayo-autoware** | [autowarefoundation/alpamayo-autoware](https://github.com/autowarefoundation/alpamayo-autoware) | Apache-2.0 | 161 | **Autoware Foundation's fork of `NVlabs/alpamayo`**, updated 11 Nov 2026, default branch **`alpamayo2.0-edge`**, 42 commits, no description set. Significant as *governance*, not as new science: the vendor-neutral foundation is now carrying its own edge branch of NVIDIA's model rather than consuming releases. If you build on Alpamayo for a client who cares about vendor neutrality, **this is the fork to track**. |
| 🆕 **autoware_latent_drive** | [autowarefoundation/autoware_latent_drive](https://github.com/autowarefoundation/autoware_latent_drive) | 🔴 **NO LICENCE** — see exclusions | 42 | Listed here for findability and **excluded from use below**. LatentDrive: a **camera-only** E2E planner whose video encoder is a **V-JEPA ViT-L**, planning *"in that latent space"* with *"no object detection or tracking in between"*. Takes the **last 2 s of front-camera video + six route points + ego motion**, outputs a **4 s ego trajectory at 10 Hz**. Ships a **TensorRT C++ inference library with no ROS dependency**, plus an offline sample and a ROS 2 node. Targets ROS 2 Jazzy, CUDA 13.0, TensorRT 10.13. Two ONNX models on HF (3-camera and 1-camera). README: *"This is a research model: it is not a certified driving system and must not control a vehicle on public roads."* **No benchmarks** — evidence is qualitative open-loop replay; the plan *"is drawn, not executed."* |
| 🆕 **Senna** | [hustvl/Senna](https://github.com/hustvl/Senna) | Apache-2.0 | 559 | *"[IJCV 2026] Senna: Bridging Large Vision-Language Models and End-to-End Autonomous Driving."* A peer-reviewed (IJCV 2026) VLM↔E2E bridge from HUST's vision lab — the academic line alongside OpenDriveVLA, and a useful second opinion on how to attach a language model to a planner without replacing it. 16 commits. |
| ⏸ **Alpamayo 2 Super** | [NVlabs/alpamayo2](https://github.com/NVlabs/alpamayo2) | Apache-2.0 | 287 | Open **34B** multi-task AV foundation model: 32B VLM backbone + 2B diffusion expert. Largest open AV model in this KB. Figures carried from 2026-10-31. |
| ⏸ **Alpamayo 1.5** | [NVlabs/alpamayo1.5](https://github.com/NVlabs/alpamayo1.5) | Apache-2.0 (code) · ⚠️ **OpenMDW-1.1 (weights)** | 370 | Open 10B reasoning VLA: RL-enhanced reasoning, navigation guidance, VQA. The practical starting point of NVIDIA's line and the one the published recipes target. |
| ⏸ **Alpamayo 1 Nano** | [NVlabs/alpamayo](https://github.com/NVlabs/alpamayo) | Apache-2.0 | 2.1k | Original 10B reasoning VLA, driving trajectories + Chain-of-Causation reasoning. ⚠️ Banner: *"no longer under active development and will receive only limited maintenance updates."* **Do not start here** — start from `alpamayo-autoware` or `alpamayo2`. |
| ⏸ **Alpamayo Recipes** | [NVlabs/alpamayo-recipes](https://github.com/NVlabs/alpamayo-recipes) | Apache-2.0 | 217 | The developer hub: Alpamayo 1 / 1.5 SFT (HF Trainer + DeepSpeed), 1.x RL post-training (Cosmos-RL + GRPO), **1.5 quantization (FP8, NVFP4+FP8 mixed)** via Model Optimizer Toolkit, dataset curation and checkpoint conversion. |
| ⏸ **OpenDriveVLA** | [DriveVLA/OpenDriveVLA](https://github.com/DriveVLA/OpenDriveVLA) | Apache-2.0 | 824 | **[AAAI 2026]** E2E driving with a large VLA. A **0.5B checkpoint** is published — the smallest open AV VLA here, so the realistic candidate where Alpamayo needs ≥24 GB VRAM. |
| ⏸ **AutoE2E v1.0** | [autowarefoundation/auto_e2e](https://github.com/autowarefoundation/auto_e2e) | Apache-2.0 (`LICENSE` read raw 2026-10-31) | 184 | Autoware Foundation's camera-first E2E model, first tagged 29 Oct 2026. **79.9M parameters**, six surround cameras at 10 Hz → BEV grid, optional map raster, GRU planner emitting **6.4 s of acceleration and curvature**. ~76 FPS (SwinV2-Tiny, RTX 5080, batch 1 — project's own figure). Org listing shows it updated **10 Nov 2026**. |
| ⏸ **Qwen-Drive-1.0** | [QwenLM/Qwen-Drive-1.0](https://github.com/QwenLM/Qwen-Drive-1.0) | Apache-2.0 | 537 | Alibaba's **Qwen3.5-4B** VLM + BEV perception head + flow-matching Planning Expert. Leads AutoE2E's own eight-model benchmark (ADE 0.565 m / FDE 1.397 m @ 3 s). The 4B middle rung between OpenDriveVLA (0.5B) and Alpamayo 1.5 (10B). |
| ⏸ **WorldEngine** | [OpenDriveLab/WorldEngine](https://github.com/OpenDriveLab/WorldEngine) | Apache-2.0 | 528 | Post-training for AD: imitation-learn a base policy, mine failure-prone scenarios from real logs, rebuild with 3D Gaussian Splatting, refine with RL. |
| ⏸ **UniAD** | [OpenDriveLab/UniAD](https://github.com/OpenDriveLab/UniAD) | Apache-2.0 | 4.8k | *"[CVPR 2023 Best Paper Award] Planning-oriented Autonomous Driving."* Reference architecture for unified perception→prediction→planning. |
| ⏸ **DriveLM** | [OpenDriveLab/DriveLM](https://github.com/OpenDriveLab/DriveLM) | Apache-2.0 (code) | 1.4k | ECCV 2024 Oral: driving with graph VQA. ⚠️ Language **data** is CC BY-NC-SA 4.0 — non-commercial. Code reusable, dataset not. |

## 🆕 Perception models from the Autoware stack (new layer this pass)

These are the components *under* Vision Pilot. Both are **early** (1–2★) but both are Apache-2.0 and both
are the published pieces of a named foundation model, which makes them more credible than their star
counts suggest.

| Model | Repo | Licence | ★ | What it is |
|---|---|---|--:|---|
| 🆕 **Scene3D** | [autowarefoundation/scene_3d](https://github.com/autowarefoundation/scene_3d) | Apache-2.0 | 2 | *"Open-source AI model for monocular depth estimation."* Produces **high-resolution relative depth maps** (per-pixel nearer/farther) from a single camera. README states it is **part of the AutoSeg Foundation Model, the core of the vision pipeline for the Autoware Autonomous Highway Pilot System**. Includes **Scene3DLite, distilled from DepthAnythingV2** — the distilled variant is the deployable one. 3 commits. |
| 🆕 **EgoLanes** | [autowarefoundation/ego_lanes](https://github.com/autowarefoundation/ego_lanes) | Apache-2.0 | 1 | *"Semantic segmentation and classification of lane lines."* README calls it a *"legacy semantic end-to-end lane boundary segmentation network"* — segments driving lanes from monocular frames **without HD maps**. 30 commits. The word "legacy" is the maintainers' own; treat it as a baseline to beat, not a target. |

## 🆕 Vehicle-diagnostics agents — the category grew, and got its first real contender

Last pass recorded this category as *"real but pre-traction, 0–8★."* It is now **0–26★** and there are
**eight** distinct MCP servers in it. Still small. But the shape changed: there is now one agent with
double-digit stars, a dual-licensed safety-first implementation, and a clear convergence on
**simulator-first** design so the thing can be demonstrated without a vehicle.

| Agent | Repo | Licence | ★ | Region | What it is |
|---|---|---|--:|---|---|
| 🆕 **Peykan** (was `mcp-can`) | [farzadnadiri/Peykan](https://github.com/farzadnadiri/Peykan) | MIT | 26 | EMEA | **Highest-starred real diagnostic agent in this KB.** *"Talk to Your Car Using AI."* Covers **CAN bus, OBD-II, UDS and SAE J1939** — J1939 is the **commercial-vehicle/truck** bus, which no other agent here touches, and it pairs directly with the trucking autonomy line above. Ships a **simulator, a Docker setup and a live dashboard**. 29 commits. 🔴 **Addressing note: every search result still points at `farzadnadiri/mcp-can`, which now resolves to `Peykan`.** Record the new name; the old one will rot. |
| ⏸ **Vehicle Diagnostic Assistant** | [castlebbs/Vehicle-Diagnostic-Assistant](https://github.com/castlebbs/Vehicle-Diagnostic-Assistant) | MIT (`LICENSE` read raw; © 2025 Ghislaine and David Robert) | 8 | EMEA | **Still the most complete reference design in the category.** Gradio UI → **LangGraph** agent (InMemorySaver, UUID sessions) → **MCP server over streamable HTTP / JSON-RPC 2.0** with `get_system_status`, `send_elm327_command`, `get_history`. Sandboxed OBD-II formula evaluator, VIN decoder against the **NHTSA vPIC API**, repair-tutorial search. Hardware: W600-B800 MCU (FreeRTOS + lwIP) → UART 38400 → ELM327 → CAN. |
| 🆕 **obd-mcp-server** | [ayhammouda/obd-mcp-server](https://github.com/ayhammouda/obd-mcp-server) | **Apache-2.0 + MIT (dual — "Apache-2.0, MIT licenses found")** | 1 | Global | *"Safety-first, read-only MCP server for vehicle diagnostics with simulator-first OBD-II, ELM327, and extensible UDS profiles."* The **design** is the contribution: **read-only by construction**, a **deterministic simulator as the default backend**, and **seven typed MCP tools** for discovery, signal reads and DTC reads. Dual Apache-2.0/MIT is the most permissive grant in the category. 19 commits, 1★ — so: borrow the architecture, do not depend on the project. Not on PyPI or the MCP Registry. |
| ⏸ **obd2-mcp** | [shoka-jp/obd2-mcp](https://github.com/shoka-jp/obd2-mcp) | MIT (`LICENSE` read raw; © 2026 Sho Kamakura) | 2 | APAC | *"MCP server: let AI assistants read your car via ELM327 — DTCs, live data, freeze frame, VIN."* **Bundles a mock vehicle, so it runs with no hardware** — still the cheapest way to put a real vehicle-signal tool in front of a client in a workshop. |
| ⏸ **automotive-ai-skills** | [shoka-jp/automotive-ai-skills](https://github.com/shoka-jp/automotive-ai-skills) | MIT (`LICENSE` read raw) | — | APAC | Companion skill pack to `obd2-mcp` from the same author: diagnostics, maintenance, repair, EV topics. Star count not re-read this pass. |
| 🆕 **vehicle-mcp** | [vehicle-platform/vehicle-mcp](https://github.com/vehicle-platform/vehicle-mcp) | MIT | 0 | Global | **A secondary-source correction.** A search summary described this as *"a skeleton, with no code yet."* The repository page contradicts that: **v0.2.0**, a stdio MCP server with `src/vehicle_mcp`, a `tests` directory, **CI workflows**, a table of read-only tools, and **51 commits**. Read-only telemetry, originally aimed at motorcycle projects. 0★. It is small, not empty — and "no code yet" would have been wrong data in this KB. |
| ⏸ **Auto Agent Protocol** | [auto-agent-protocol/auto-agent-protocol](https://github.com/auto-agent-protocol/auto-agent-protocol) | **Apache-2.0** (spec, schemas, code) · docs **CC BY 4.0** | 110 | Global | Not an agent — the **contract agents use to reach a dealership**. Dealer discovery, inventory, evidence, pricing and consented inquiries over **MCP + A2A + PAP**. v3.1 is additive over the published 3.0 contract; AAP 2.x must complete the 3.0 migration first. Discovery = dealer domain publishes an Agent Card, a Poppy document and `llms.txt` pointing at live MCP/A2A/PAP endpoints. Still the only thing here with a governance story. |

**How to read this section in a client conversation — unchanged and now better evidenced.** The plumbing
standardised before the agents arrived: **MCP is settled as the transport** (all eight projects use it),
ELM327/OBD-II, J2534 and now **J1939** are settled as the physical layer, and the convention is converging
on **read-only + simulator-first**. Nobody has built the diagnostic agent that wins. The integration
contracts exist; the differentiated product does not.

## Perception toolboxes

| Toolbox | Repo | Licence | Stars | What it is |
|---|---|---|--:|---|
| ⏸ **mmdetection3d** | [open-mmlab/mmdetection3d](https://github.com/open-mmlab/mmdetection3d) | Apache-2.0 | 6.6k | OpenMMLab's platform for general 3D object detection. |
| ⏸ **OpenPCDet** | [open-mmlab/OpenPCDet](https://github.com/open-mmlab/OpenPCDet) | Apache-2.0 | 5.7k | Toolbox for LiDAR-based 3D object detection. |
| ⏸ **Pylot** | [erdos-project/pylot](https://github.com/erdos-project/pylot) | Apache-2.0 | 535 | Modular AD platform running on CARLA **and real vehicles**. |

## Simulation & closed-loop evaluation

| Tool | Repo | Licence | Stars | What it is |
|---|---|---|--:|---|
| ⏸ **AlpaSim** | [NVlabs/alpasim](https://github.com/NVlabs/alpasim) | Apache-2.0 | 1.3k | AV simulation platform for developing and testing E2E AV policies. Pairs with Alpamayo. |
| ⏸ **AlpaGym** | [NVlabs/alpagym](https://github.com/NVlabs/alpagym) | Apache-2.0 | 163 | RL framework for E2E driving policies; runs closed-loop on AlpaSim. |
| ⏸ **PCLA** | [MasoudJTehrani/PCLA](https://github.com/MasoudJTehrani/PCLA) | Apache-2.0 | 104 | Framework for testing autonomous agents in CARLA. |
| 🆕 **autoware_carla_scenario** | [autowarefoundation/autoware_carla_scenario](https://github.com/autowarefoundation/autoware_carla_scenario) | Apache-2.0 | 0 | Pushed **13 Nov 2026** — today — and **0★ with no description set**, so this is a repository being created as this pass was written. Relevant because Vision Pilot's closed-loop story is **CARLA 0.9.16**, and scenario definitions are what a regression factory (P1) consumes. Watch it; do not plan on it. |

## 🆕 Survey indexes worth tracking (not code, but the best map of the model space)

| Index | Repo | Licence | ★ | What it is |
|---|---|---|--:|---|
| 🆕 **Awesome-VLA4AD** | [JohnsonJiang1996/Awesome-VLA4AD](https://github.com/JohnsonJiang1996/Awesome-VLA4AD) | Apache-2.0 | 631 | Companion repo to the survey *"A Survey on Vision–Language–Action Models for Autonomous Driving."* Groups work into pre-VLA VLM explainers, modular VLA4AD and end-to-end VLA4AD; indexes DriveGPT-4, OpenDriveVLA, DriveMoE, ReCogDrive, SimLingo. |
| 🆕 **awesome-vla-for-ad** | [worldbench/awesome-vla-for-ad](https://github.com/worldbench/awesome-vla-for-ad) | MIT | 524 | *"Vision-Language-Action Models for Autonomous Driving: Past, Present, and Future."* 103 commits; separates vision-action from VLA models; carries 2026 entries (AutoMoT, ChainFlow-VLA, SafeDriveVLA, Scene-Adaptive VLA, HiST-VLA). ⚠️ **At least five near-identical forks of this list exist** (`776styjsu`, `tongnie`, `ruiguoz`, `mengmengliu1998`, `worldbench`) with differing entries. `worldbench` appears to be the upstream (it links `worldbench.github.io/vla4ad`). **Cite the upstream, not whichever fork a search returns** — otherwise this KB acquires five rows for one artefact. |

## ⚠️ Verified but NOT usable — do not queue these for a licence probe

All exist; none can be built on. Re-confirmed or newly probed 2026-11-13.

| Repo | ★ | Licence state | Why it is excluded |
|---|--:|---|---|
| 🆕 [autowarefoundation/autoware_latent_drive](https://github.com/autowarefoundation/autoware_latent_drive) | 42 | 🔴 **NO LICENCE.** No sidebar field; **no licence statement anywhere in the README**; `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.rst` **all 404 on `main`** (probed raw, 2026-11-13) | **The most important exclusion this pass, because of who published it.** A V-JEPA-based camera-only latent planner inside the **Autoware Foundation's own org** — and there is no grant. Its sibling `autoware-safety-island` *does* have a licence, in `license.rst`, which proves the org knows how; this repo simply has none. Also self-declared research-only: *"must not control a vehicle on public roads."* **Read as a design reference. Ask the foundation to add the file.** |
| 🆕 [petrpatek/obd2-mcp-server](https://github.com/petrpatek/obd2-mcp-server) | 12 | ⚠️ **README has a "License" section saying MIT; there is NO licence field and no `LICENSE` file** | Connects Claude to OBD-II via `python-obd` and a $15 Bluetooth ELM327; ships a **1,937-code Ford-specific DTC database**, which is the genuinely useful asset here. Only 5 commits. **Identical defect to `j2534-mcp-server` below — a licence sentence in a README is not a grant.** This is now the **third** occurrence of this pattern in the automotive KB alone. |
| 🆕 [RobertSloan22/tars-car-mcp](https://github.com/RobertSloan22/tars-car-mcp) | 0 | 🔴 **No licence field** | Exposes OBD-II, UDS, **GM bidirectional** and CAN diagnostics to Claude. GM bidirectional control is a deep capability — and it is **gated on the proprietary TARS desktop app being installed and running**, so even with a licence it would be a client for closed software. **1 commit.** |
| ⏸ [cyrusdavirusss/j2534-mcp-server](https://github.com/cyrusdavirusss/j2534-mcp-server) | 0 | ⚠️ **README says "MIT"; NO `LICENSE` file** — probed `LICENSE`, `LICENSE.md`, `LICENSE.txt` on `main` and `master`, all 404 | Still the technically deepest agent that cannot be used. J2534 PassThru: adapter control, CAN channels, UDS/OBD-II/KWP2000, DTC lookup, PID decoding; tested on Toyota/Lexus. **J2534 is the professional diagnostic interface** — far deeper into the vehicle than ELM327. |
| ⏸ [carvectorio/carvector-mcp](https://github.com/carvectorio/carvector-mcp) | 1 | MIT (client only) | The MIT grant is real but nearly empty: the client *"bundles no data"*, every call forwards to the keyed CarVector API, and it **exits without `CARVECTOR_API_KEY`**. A proprietary data service with an open client. |
| ⏸ [rgy2291929165-boop/vehicle-diagnosis-agent](https://github.com/rgy2291929165-boop/vehicle-diagnosis-agent) | — | not read | EV fault analysis with RAG + LangGraph + MCP **and a human-approval gate** — the gate pattern this KB recommends, arrived at independently. README calls it a learning project on **simulated data catalogues**. |
| ⏸ [Hemanth-N-code/Connected-Car-AI-Support-Agent](https://github.com/Hemanth-N-code/Connected-Car-AI-Support-Agent) | 0 | **No licence** (README badge: "Academic Evaluation") | LangGraph state machine, intent routing over CRM + telematics + subscription data, ChromaDB RAG over service manuals, human technician sign-off before any vehicle action. Data sources are mock JSON. **Design reference only.** |
| ⏸ [JeffreyYu-Dev/Car](https://github.com/JeffreyYu-Dev/Car) | 0 | **No licence** | LLM vehicle diagnostics, small in-car + large cloud model split. No grant. |
| ⏸ [DatariusAI/AI-in-Automotive](https://github.com/DatariusAI/AI-in-Automotive) | 0 | **No licence** | Daily-refreshed feed of automotive AI papers/code from arXiv and GitHub. Usable as a **reading feed**, not as code — and it is a genuinely good one: it surfaced `hustvl/Senna` above. |

## Licence flags that decide an engagement

- **Clean for a proprietary client deliverable:** 🆕 **Vision Pilot**, 🆕 **alpamayo-autoware**,
  🆕 **Scene3D**, 🆕 **EgoLanes**, 🆕 **autoware.trucks**, 🆕 **agnocast**, 🆕 **autoware-safety-island**,
  🆕 **Senna**, 🆕 **Awesome-VLA4AD** (all Apache-2.0); Autoware, Apollo code, AlpaSim, AlpaGym, Alpamayo
  *code*, Alpamayo 2, OpenDriveVLA, WorldEngine, UniAD, mmdetection3d, OpenPCDet, AutoE2E, Qwen-Drive-1.0,
  Auto Agent Protocol spec/schemas/code (Apache-2.0); openpilot, 🆕 **sunnypilot**, 🆕 **Peykan**,
  🆕 **vehicle-mcp**, 🆕 **awesome-vla-for-ad**, `obd2-mcp`, `automotive-ai-skills`,
  `Vehicle-Diagnostic-Assistant` (MIT); 🆕 **obd-mcp-server** (dual Apache-2.0/MIT).
- 🆕 **Three licence traps that look like grants, all the same shape.** `autoware_latent_drive` (**no file,
  no statement, major foundation**), `petrpatek/obd2-mcp-server` (**README says MIT, no file**),
  `j2534-mcp-server` (**README says MIT, no file**). Plus `tars-car-mcp` (no licence *and* gated on
  proprietary software) and `carvector-mcp` (real MIT, keyed proprietary data). **The recurring rule: read
  the file, not the README, and not the org's reputation.**
- 🆕 **GitHub's licence detector produces false negatives too.** `autoware-safety-island` reads as
  **"Other"** in the org listing purely because the file is named `license.rst`. It is verbatim
  Apache-2.0. A KB that trusts the label loses a usable Apache-2.0 repo; a KB that reads the file keeps it.
  **"Other" is a prompt to fetch the file, not a verdict.**
- **Model-weight licences remain a separate question from code licences.** Alpamayo 1.5's weights are
  **OpenMDW-1.1**, not Apache-2.0. Do not assume a repository badge covers a checkpoint.
- **Non-commercial data traps:** DriveLM's language data (CC BY-NC-SA 4.0), and most AV *datasets*.
  Code licence and dataset licence are routinely different — check both, every time.
- **Documentation can be licensed apart from the spec.** Auto Agent Protocol: Apache-2.0 for spec/schemas/
  code, **CC BY 4.0 for documentation prose**.
- 🆕 **Watch for enterprise carve-outs in "MIT" platforms.** `open-mercato` is MIT with
  `packages/enterprise` under a **separate commercial licence** (see `verticals/solutions.md`). The repo
  badge says MIT; the directory tree says otherwise.

## 🔴 Declared gaps this pass

1. **Model weights still unverified.** `huggingface.co` does not resolve from this session (consistent with
   the proxy's allowed-domain policy), so **no model-weight licence on this page was read first-hand**.
   This matters because the KB has already caught one code/weights split (Alpamayo 1.5) and because
   `autoware_latent_drive`'s training details and both ONNX models live **only** on Hugging Face —
   its repo has no licence, so **the model card is the only place a grant could exist**.
   **Action:** ask for `huggingface.co` to be added to the session's allowed domains. Until then, do not
   ship a fine-tuned derivative of any model on this page.
2. **The TIER IV announcement itself could not be read.** `www.manilatimes.net` does not resolve, and the
   release was reported on 11 Nov 2026 as covering *"multiple end-to-end autonomous driving AI models."*
   The repositories were used as the primary source instead, which is the better source — but the
   announcement's own framing (and any licence statement in it) is **unread**.
3. **No benchmark comparison was published for the new models.** `vision_pilot` ships no benchmark;
   `autoware_latent_drive` explicitly ships none. So the eight-model ADE/FDE table carried in this KB
   from AutoE2E's README on 2026-10-31 is **still the only published multi-model open comparison**, and it
   now covers a *minority* of the available models. **It is ageing, and it was never like-for-like.**

---
*Verified 2026-11-13 (previous pass 2026-10-31). 🆕 = new this pass. 🔄 = licence and stars re-read from the repository page today. ⏸ = carried from an earlier pass with the figures labelled. Stars are GitHub's rounded display values.*

---

## 🆕 Added 2026-11-21 (fourth pass) — in-vehicle diagnostics agents, byte-read

Three real agents, all **MIT** and all byte-read this pass. They were found by **short** `gh` queries
after the long-query defect was identified (`agents/trending.md` → this date). Only the first is a
recommendation; the other two are recorded because a 2026 listicle presents them as current and
**their own bytes say otherwise.**

| Agent | Repo | Licence (byte-read) | ★ / forks | Verdict |
|---|---|---|--:|---|
| 🆕 **CarDash** | [surendranb/CarDash](https://github.com/surendranb/CarDash) | **MIT** — `main/LICENSE`, 1,079 b | **61** / — | ✅ **Use this one.** Android (Kotlin + Jetpack Compose) OBD-II dashboard, **pushed 2026-08-03**. Real-time metrics + deep diagnostics over the OBD-II port, a **persistent local vehicle-health ledger in Room/SQLite**, and **Google Gemini as an on-demand assistant** — i.e. the LLM is a *feature of a working telemetry app*, not the app. Privacy posture is stated in the README and is unusually strong for this category: *"No Account Required"*, *"No Data Collection"*, *"No Analytics"*, *"No Advertisements"*, *"100% Local Storage … Your vehicle data belongs to you alone."* **That architecture — local ledger, cloud LLM only on demand — is the one to copy for any consumer-facing vehicle agent under GDPR or Brazil's LGPD.** |
| 🆕 **Automotive-AI** | [Eloquent-Algorithmics/Automotive-AI](https://github.com/Eloquent-Algorithmics/Automotive-AI) | **MIT** — `main/LICENSE`, 1,061 b | 38 / 14 | ⚠️ **Reference implementation, stale model.** *"Developed to assist in managing day-to-day operations of a mobile automotive diagnostic, and car key replacement business."* Voice-activated hands-free diagnostics: NLP + TTS + STT + an **OBD-II ELM327** dongle, 127 commits. Voice commands are concrete and worth copying as a command surface — `read trouble codes`, `freeze frame data`, `pending trouble codes`, `clear trouble codes`, `engine coolant temperature`, `time run with MIL on`. ⚠️ **README's newest dated entry is 2024-03-17 and it pins `gpt-3.5-turbo-0125`.** The *shape* is current; the model and SDK are two years old. 🔴 **And its documented no-car test path is `Ircama/ELM327-emulator`, which is CC-BY-NC — unusable in a paid engagement.** Substitute `the-can-opener/simple-elm` (MIT) or real hardware. |
| 🆕 **VIA-AI** | [via-intelligent-vision/VIA-AI](https://github.com/via-intelligent-vision/VIA-AI) | **MIT** — `master/LICENSE`, 1,079 b | 59 / 26 | ⛔ **Historical interest only — do not propose.** *"Open source driver assistance app"* with **ACC, LKAS and CAN bus integration** running on an Android phone. The licence file reads **`Copyright (c) 2019 VIA, Inc.`**, the repo shows **1 commit**, and the hardware requirements are **comma.ai White Panda + Giraffe** (both long discontinued) on an **HTC U11+, U12+ or Pixel 2** with Android 8.0. **A phone-based L2 stack is a dead branch; `autowarefoundation/vision_pilot` (Apache-2.0, 927★) is the live answer to the same question.** |

> ⚠️ **Freshness trap, logged as a recurring class.** `medevel.com`'s *"Top 15 Open-Source Car AI
> Projects … (2026)"* presents VIA-AI as a current option. **The article's year is not the repo's
> freshness.** This is the licence-badge-on-a-listicle pathology one layer up — same fix: open the
> bytes. (That article could not be read first-hand; `medevel.com` does not resolve from this session.
> Names came from snippets, then every row above was verified against `raw.githubusercontent.com` and
> the rendered repo page.)

### ❌ Negative results from this leg

- **`DriveSense`** → [TensorTrove/DriveSense](https://github.com/TensorTrove/DriveSense): real and
  **MIT**, but **4★ and last pushed 2024-08-09.** Too small and too stale to carry a row.
- **`XiaomiAutoL3/DriveZero` re-probed as the third pass requested: still no licence file.** Both
  `main` and `master` serve a README; no `LICENSE`/`LICENSE.md`/`LICENSE.txt`/`COPYING` on either.
  **Open item stays open; still excluded** (147★, unlicensed).
- 🔴 **`hypery11/flipper-tesla-fsd`** (1,336★, `NOASSERTION`) surfaced on stars and is **excluded on
  suitability, not only licence**: *"nag killer, FSD region unlock"* defeats manufacturer restrictions
  and driver-attention monitoring. **Not appropriate for a client engagement whatever its grant.**
  Recorded so a later pass does not surface it as a find.

---

## 🔌 New on 2026-11-24 (second pass) — the charging-interface plane, and why its agent tier is empty

**Plane opened this pass.** Control before searching: `OCPP`, `OCPI`, `EVerest`, `SteVe` and
`charging station` returned **0 mentions across all 9 files** of this KB. The charging interface is
virgin ground here, and it sits inside this KB's own charter (*"EV ecosistema"*).

### The finding that shapes the whole plane: a 765× asymmetry, and the agent tier is keyword collisions

One instrument (`gh api -X GET search/repositories`, 2026-11-24) across both layers:

| Query | Repos | Top repo by stars | What the top repo actually is |
|---|---|---|---|
| `ocpp` | 1,863 | **7,654★** `evcc-io/evcc` | Real. Smart-charging daemon, MIT. |
| `ocpi` | 437 | 602★ `ocpi/ocpi` | Real — but it is the *specification*, not software. |
| `iso15118` | 85 | 250★ `ecog-io/iso15118` | Real. Protocol implementation, Apache-2.0. |
| `csms ev charging` | 48 | 1,154★ `steve-community/steve` | Real. CSMS, **GPL-3.0**. |
| `ev charging agent` | 224 | 538★ `AndyShaman/BYDMate` | ❌ **Collision** — a BYD DiLink head-unit app, no licence. |
| `ev charging llm` | 33 | 32★ `NERVsystems/osmmcp` | ❌ **Collision** — an OpenStreetMap MCP; EV charging is one tool among many. |
| `ocpp agent` | 10 | 48★ `shiv3/ocpp-cp-simulator` | Partly — a *simulator for testing* agents, not an agent. |
| `charging station copilot` | 3 | 229★ `danderfer/Comp_Sci_Sem_2` | ❌ **Collision** — a university coursework repo. |
| `charging station agent license:apache-2.0` | **0** | — | — |

**Say it precisely:** it is not that the operator-side charging agent is rare. It is that the category
does not exist, and the search index fills the hole with collisions — a map server, a phone app, a
student's coursework. `7,654★` of protocol software against a best honest agent-tier figure of `10★`
is **765×**. The licence-filtered probe closes it: `charging station agent license:apache-2.0` = **0**
means *one does not exist*, not *we did not find one*.

### What the agent tier really contains: driver-side MCP servers, single-author, byte-read MIT

All eight licences below were **byte-read** from `raw.githubusercontent.com`; none came from the API field.

| Repo | ★ | Licence (byte-read) | What it does |
|---|---|---|---|
| [shiv3/ocpp-cp-simulator](https://github.com/shiv3/ocpp-cp-simulator) | 48 | ✅ Apache-2.0 (11,356 B, `main/LICENSE`) | OCPP charge-point simulator **explicitly for AI-agent testing** + CSMS development. The test harness, not the agent. |
| [Casperjuel/abrp-mcp](https://github.com/Casperjuel/abrp-mcp) | 10 | ✅ MIT (1,067 B, `main/LICENSE`) | MCP server for A Better Route Planner (Iternio) — charging-stop routing. |
| [mattoddie/bluelink-mcp](https://github.com/mattoddie/bluelink-mcp) | 3 | ✅ MIT (1,066 B) | MCP for Hyundai Bluelink / Kia Connect — charge state. |
| [holger1411/unofficialzaptecMCP](https://github.com/holger1411/unofficialzaptecMCP) | 2 | ✅ MIT (1,072 B) | MCP for Zaptec chargers (status, history). |
| [Zenotech-bv/teslafi-mcp](https://github.com/Zenotech-bv/teslafi-mcp) | 2 | ✅ MIT (1,068 B) | MCP over the TeslaFi API. |
| [stuchapin909/open-charge-finder](https://github.com/stuchapin909/open-charge-finder) | 1 | ✅ MIT (1,069 B) | MCP giving agents charging-station location data. |
| [mahrukhzulfiqar/gridwise](https://github.com/mahrukhzulfiqar/gridwise) | 1 | ✅ MIT (1,063 B) | Cheapest/greenest time to charge, Denmark. |
| [winsparking/chargingnearme-mcp](https://github.com/winsparking/chargingnearme-mcp) | 0 | ✅ MIT (1,073 B) | Hosted MCP, US public stations. |
| [javierojan/askacharge-mcp](https://github.com/javierojan/askacharge-mcp) | 0 | ✅ MIT (1,091 B) | MCP to let an agent **operate** a network of chargers. |

**Every one is driver-side.** They answer *where do I charge* and *what is my car doing*. **Not one is
operator-side** — nothing prices a session, dispatches a technician, or clears a roaming dispute.
Median 1★, max 10★, all single-author. Treat them as **interface references, never as dependencies**.

### The optimization tier is real — and it is RL/MPC, not LLM

This is where the plane's genuine intelligence lives. Calling these "agents" without the caveat would
misdescribe the ecosystem, so the caveat is the point: **they decide setpoints by optimization, and no
language model is in the loop.**

| Repo | ★ | Licence (byte-read) | Role |
|---|---|---|---|
| [StavrosOrf/EV2Gym](https://github.com/StavrosOrf/EV2Gym) | 250 | ✅ MIT (1,076 B, `main/LICENSE`) | V2G simulation environment for **large-scale EV charging optimization**; multi-agent RL gym. The anchor of this tier. |
| [StavrosOrf/EV-GNN](https://github.com/StavrosOrf/EV-GNN) | 34 | ✅ MIT (1,076 B) | Graph neural nets to make RL scale in optimal charging. |
| [StavrosOrf/DT4EVs](https://github.com/StavrosOrf/DT4EVs) | 23 | ✅ MIT (1,076 B) | Decision Transformer, **offline** RL for charging problems. |
| [TUMFTM/REVOL-E-TION](https://github.com/TUMFTM/REVOL-E-TION) | 17 | ✅ Apache-2.0 (11,364 B) | Site-level energy-system optimization toolbox including EV fleets (TU München). |

One author (`StavrosOrf`) holds three of the four. **Single-maintainer concentration risk, stated.**

### ⛔ Excluded this pass, with the reason

| Repo | ★ | Licence (byte-read) | Why excluded |
|---|---|---|---|
| [nader0913/ocpp-rag](https://github.com/nader0913/ocpp-rag) | 48 | 🔴 **PolyForm Noncommercial 1.0.0** (4,712 B, `main/LICENSE`) | The **most-starred OCPP knowledge/RAG/MCP repo there is** — and it is non-commercial. API field says `NOASSERTION`, so nothing warns you. **Hard exclusion for a consultancy.** Second PolyForm-NC sighting in this fleet (first: `squid-protocol/gitgalaxy`, technology plane). |
| [AndyShaman/BYDMate](https://github.com/AndyShaman/BYDMate) | 538 | 🔴 No licence field | Not an agent framework — a BYD DiLink head-unit app with a voice feature. Keyword collision; recorded so the next pass does not re-find it. |

---

## ♻️ New on 2026-11-30 (seventh pass) — the **vehicle circularity** plane: the agent tier is an **LCA engine that speaks MCP**, and the dismantling agent does not exist

**Window:** 2026-11-30 ~12:40Z. Plane virgin by control grep over the eight cloned files before any search
ran (`remanufactur` 0, `dismantl` 0, `recycl` 0, `recycled content` 0, `circular economy` 0, `scrappage` 0,
`CRMA` 0, `LCA` 0, `brightway` 0, `openLCA` 0, `ecoinvent` 0, `material flow` 0). Every licence below was
**byte-read** from `raw.githubusercontent.com` after resolving the default branch by symref; the probe tried
13 filename and case variants, and an invented slug returned DEAD as a negative control.

**Held, and deliberately not reopened:** the battery passport and generic DPP tooling (data-space pass,
`DPP` = 19 real hits), emissions and Euro 7 (sixth pass, this morning), post-crash claims and `salvage`
(fifth pass), aftermarket catalogue, homologation and CO2MPAS.

### ♻️ A-CIRC1. The agent tier, and the ranking is by what each artefact actually does

| Agent surface | ★ | Licence (byte-read) | HEAD | What it is, and what it is not |
|---|--:|---|---|---|
| [ccomb/volca](https://github.com/ccomb/volca) | **12** | ✅ **Apache-2.0** (11,357 B, `7df059597099`) | **2026-11-30** | **The one to build on.** A complete LCA engine — sparse-matrix inventories, impact scores, supply-chain walk, what-if supplier swaps, named scenarios, `explain-cf` for why a flow has or lacks a characterisation factor — exposed over **CLI, HTTP, Python and MCP**. Reads EcoSpold 2/1, SimaPro CSV, ILCD, openLCA JSON-LD, Brightway Excel. **Ships no database** (N93). Pushed the day of this pass. |
| [JonasKlimt/ie_mcp](https://github.com/JonasKlimt/ie_mcp) | 3 | ✅ **BSD-3-Clause** (1,527 B, `7570cc6a7c3a`) | 2026-11-11 | MCP server over the **installed** source and matching docs of **56 industrial-ecology packages**. Explicitly built to prevent version mismatch and hallucinated API answers. 🔴 **A developer-productivity agent, not a domain agent** — it helps an engineer write Brightway code; it does not assess a vehicle. Tabled as such. |
| [odal-node/dpp-core](https://github.com/odal-node/dpp-core) | 2 | ✅ **Apache-2.0** (10,787 B, `3e57f4e4e07a`) | 2026-11-29 | Product-passport core. Its value to this KB is **issue #425** (N103), not its code. |
| [greencalculus/greencalculus-mcp](https://github.com/greencalculus/greencalculus-mcp) | 0 | ✅ **MIT** (1,070 B, `6853013177d1`) | 2026-09-16 | MCP over *sourced* carbon emission factors. **Permissive wrapper over someone else's register** — the N93 shape, third sighting. |
| [prism-lca/life-cycle-assessment-mcp](https://github.com/prism-lca/life-cycle-assessment-mcp) | 1 | ❌ **No licence file** | 2026-11-25 | "LCA engine with MCP and REST server." On-plane and fresh; **unusable as a base until licensed**, so it is a watch item, not a dependency. |
| [fr3dyos/mcp-LCA-UFRJ](https://github.com/fr3dyos/mcp-LCA-UFRJ) | 0 | ❌ **No licence file** | 2026-08-16 | **The only LATAM-origin artefact on this plane** (UFRJ, Rio de Janeiro). Tabled at 0★ because origin is the finding: Brazil has the earliest binding deadline (N99) and one unlicensed MCP server. |

### 🔴 A-CIRC2. The agent that the law actually calls for, and its measured count is zero

Regulation (EU) 2026/1738 obliges a **Digital Circularity Vehicle Passport** from **1-Sep-2032** carrying
dismantling, removal/replacement, material-composition and recycled-content information per component
(**Art. 11**), with third-party write access constrained under **Art. 13(6)(c)**. The agent that assembles
that record from a bill of materials, or that answers a dismantler's question from it, **does not exist at
any licence and at any star count.** Searched: `end-of-life vehicle dismantling` (1 repo, 0★, unlicensed,
and it is a scrap-yard's marketing site), `vehicle scrappage` (2 repos, both 0★ unlicensed),
`recycled content compliance` (1 repo, Apache-2.0, and it is for **packaging**, not vehicles).

**This is the third consecutive measurement of the same emptiness** — two earlier passes found only
`Saalamandras/odoo-vfu-manager` (0★, unlicensed). It is a settled property of the plane. **Do not re-probe
for an operations agent; price it as new development.**

### 🔴 A-CIRC3. Declared gaps — seventh pass

| Gap | What was searched | Verdict |
|---|---|---|
| Dismantling / depollution agent | `end-of-life vehicle dismantling`, `vehicle scrappage`, `dismantling information` | 🔴 **Empty, third measurement.** Nothing licensed, nothing above 0★. |
| Recycled-content declaration agent | `recycled content compliance`, `topic:circular-economy` | 🔴 Nearest artefact is `eu-ppwr-compliance-tracker` (Apache-2.0) and it is **packaging**. For vehicles: nothing. |
| IDIS integration | `IDIS dismantling information` + the regulation's own text | ⚠️ **Not established.** IDIS is the incumbent proprietary standardised dismantling-information system; **how Reg. 2026/1738 formally ties to it could not be determined**, because `.europa.eu` is unreachable from this session. Declared gap, not an absence. |
| Dynamic vehicle-fleet material model | `org:IndEcol`, `ODYM` | ⚠️ **Partially held by adjacency:** `RECC-ODYM` (32★, MIT) is the closest existing artefact. It is a research model, not a product. |
| LATAM supply | `mcp LCA`, Portuguese/Spanish heads | 🔴 **One artefact, unlicensed, 0★** (`mcp-LCA-UFRJ`). Widest obligation-to-tooling gap on the plane (N99). |

## 🌍 New on 2026-11-30 (sixth pass) — the **vehicle energy & emissions** plane: the agent tier is **corporate carbon accounting**, and the certification agent **does not exist**

🔴 **The honest headline, stated before the table so it cannot be read off as padding: not one agent-shaped
artefact on this plane touches type approval, WLTP, RDE, a fleet-CO2 filing or a homologation dossier.**
Five MIT agent artefacts exist and all five are **Scope-1/2/3 corporate GHG accounting** — the same axis as
the single `scope3-*` skill this KB already held. The vehicle-certification agent is not thin; it is
**absent**, while the physics layer (Layer R in `repos/foundations.md`) is permissive and maintained.

**This is the 5th independent sighting of the platform/agent asymmetry**, and the mechanism is the one the
claims plane established: the best-shaped agent here, `climatiq-mcp-server`, is **MIT code wrapped around a
commercial emission-factor API**. Permissive wrapper, paid register. The free register reaches exactly as
far as it reaches.

| Repo | ★ | Licence (byte-read) | HEAD | Branch | What it actually does — and its limit |
|---|--:|---|---|---|---|
| [Wal33D/OBD-Droid](https://github.com/Wal33D/OBD-Droid) | 32 | ✅ **MIT** (1,074 B, `c4d54de7dd2b`) | **2026-11-27** | `main` | Android OBD-II diagnostics with live data, fault codes, **emissions-readiness / I-M testing** and vehicle history. **The only artefact bridging the held diagnostics plane to this one** — I-M readiness monitors are the one emissions datum a vehicle will volunteer over a $20 dongle. Pushed 3 days before this pass. |
| [jagan-shanmugam/climatiq-mcp-server](https://github.com/jagan-shanmugam/climatiq-mcp-server) | 12 | ✅ **MIT** (1,157 B, `6d1bbc204601`) | 2025-03-28 | `main` | **MCP server** exposing the Climatiq emission-factor API as agent tools. The best *shape* on the plane — and 🔴 **the register behind it is commercial**, so the artefact is a client, not a capability. ⚠️ Its MIT is **1,157 B against this KB's 1,066–1,074 B cluster**; the 90-byte excess is **four-space indentation**, not an added clause (169 words vs 168). See **N84**. |
| [AIAnytime/Your-Carbon-Footprint](https://github.com/AIAnytime/Your-Carbon-Footprint) | 11 | ✅ **MIT** (1,067 B, `08ce1d580483`) | 2025-07-04 | `main` | "Carbon accounting with AI agents." Corporate GHG, **not vehicle**. Stale by 17 months. |
| [lxzxl/carbonink](https://github.com/lxzxl/carbonink) | 4 | ✅ **MIT** (1,066 B, `ab72560f3bb7`) | **2026-11-29** | `main` | Local-first, SQLite-backed GHG accounting desktop app (macOS/Windows). **Freshest artefact in this table — pushed the day before this pass** — and still corporate-scope, not vehicle. Useful as an *offline evidence store* pattern, which is why it is tabled at 4★. |
| [carbonstop/skills](https://github.com/carbonstop/skills) | 3 | ✅ **MIT** (1,067 B, `87ed218b3df9`) | 2026-09-09 | `main` | Open **agent skills** for emission factors and carbon accounting. Shape is right — packaged skills, not a monolith — scope is corporate. |
| [Nikeandocean/carbon-accounting-specs](https://github.com/Nikeandocean/carbon-accounting-specs) | 1 | ✅ **MIT** (1,069 B, `12a2b4333990`) | 2026-06-25 | `master` | **A machine-readable GHG Protocol Scope-2 compliance spec written *for* AI agents.** 1★, and tabled anyway because it is the only artefact on the plane that treats *the regulation itself* as the deliverable — which is exactly the shape a Euro 7 or CAFE-3 obligation needs. **"Thin at 1★" and "absent" are different findings.** |

### ❌ Verified but NOT usable on this plane

| Artefact | Verdict |
|---|---|
| `starrybodies/ghg-calculator` · 14★ **and** `gaiaaiagent/ghg-calculator` · 3★ | ❌ **No licence**, both. Same "967 embedded factors + CLI + MCP server + Claude Code skill" project published twice under different owners — so the star count is split across duplicates and neither is grantable. |
| `gprathiba776-ops/CarbonGuard` · 1★ · `shreebharathick/agentic-esg-platform` · 0★ | ❌ No licence; ESG copilots, no vehicle content. |
| `mlco2/codecarbon` · 1,956★ · `hubblo-org/scaphandre` · 2,018★ | ❌ **The collision that defines this plane** — *compute* carbon, not vehicles, and they outstar every genuine artefact here. See **N87**. |
| `someone1644/greenfleet-ai` · 0★ | ❌ No licence. Named "Intelligent Fleet Decarbonization & Route Optimization… Quantum-Inspired Annealing" — the 0★/no-licence/buzzword signature this KB rejects on sight. |

### 🔴 Declared gaps — sixth pass

- **No type-approval or homologation agent exists**, in any region, under any licence. Searched:
  `vehicle certification compliance` (6 repos total, all 0★ and unlicensed), `emission factor`,
  `emissions MCP server`, `carbon accounting agent`, `fleet decarbonization`.
- **No agent for Euro 7's new legs** (brake particulates, tyre abrasion, battery durability) — a regulation
  that applied to new type approvals **the day before this pass**.
- **No LATAM- or APAC-origin agent artefact on this plane.** The LATAM presence here is in the *physics*
  layer (`atmoschem/*`, Brazil — Layer R), and it is academic rather than regulatory.

## 🧾 New on 2026-11-29 (fifth pass) — the **post-crash claims plane**: the agent tier exists, it is MIT, and it stops dead where priced reference data begins

**Window:** 2026-11-29 ~12:40Z. Plane chosen by control grep *before* searching: `damage assess` 0,
`insurance claim` 0, `total loss` 0, `salvage` 0, `body shop` 0, `subrogation` 0, `actuarial` 0,
`underwrit` 0, `appraisal` 1 — while `aftermarket` (39) and `telematics` (69) were **held**. The four
`insurance` contexts already in this KB all say the same thing: *UBI / insurance **telematics** has no
open-source anchor and the top hit is a commercial SDK.* That is the **pre-loss** axis. This pass works
the **post-loss** axis — FNOL → damage perception → estimate → adjudication → total loss / salvage /
subrogation — and the answer there is different.

> 🔴 **The finding that governs this whole plane: the open/closed boundary is drawn by the licensing of
> the REFERENCE DATA, not the licensing of the code.** Identity is open because NHTSA vPIC is a free
> public register. Valuation is closed because parts prices and labour times are sold by subscription
> (ACES/PIES, Audatex, Mitchell, CCC). Every star count below follows that line, not a code-licence line.

### The four tiers, measured

| Tier | Open-source supply | Why |
|---|---|---|
| **Identity** (VIN → year/make/model/trim) | **Rich, permissive, actively maintained** — 7 artefacts, 37–332★, two pushed within 14 days of this pass | NHTSA **vPIC** is a free public API. No gate. |
| **Perception** (photo → damage located) | **Half-open** — code is MIT/Apache, but the median artefact is a stale student project; the freshest well-maintained one solves **privacy**, not valuation | Training data is insurers' own claim photos. That is Tractable's moat, and it is not redistributable. |
| **Valuation** (damage → priced line-item estimate) | 🔴 **EMPTY. The top hit for `repair estimate parts pricing` has ZERO stars, and so does every other hit.** | ACES/PIES reference databases are a paid, **revocable**, non-transferable subscription. You cannot open-source a priced parts catalogue. |
| **Application** (end-to-end claim) | 🔴 **A three-vendor global oligopoly**: **CCC** (NA), **Solera / Qapter** (APAC + LATAM), **Tractable** (LATAM + global) | The moat is the priced catalogue plus the claim-photo corpus, not the model. |

### Agent tier — real, permissive, on-plane

| Agent | Repo | Licence (byte-read) | ★ | HEAD | What it is |
|---|---|---|--:|---|---|
| ⭐ **Motor claims adjudication (multi-agent)** | [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws) | **MIT** (1,069 B, `6948e8700df8`) | 23 | 2026-11-23 | *"Full-stack multi-agent AI for **motor claims adjudication** on AWS: Bedrock, Strands agents, QLoRA, RAG, MCP, AgentCore."* **The best on-plane agent artefact found, and it is six days old.** Motor-specific, not generic insurance. |
| ⭐ **Claims-agent test harness** | [samarailly51-pixel/claimpilot-harness](https://github.com/samarailly51-pixel/claimpilot-harness) | **MIT** (1,089 B, `97c21a31d979`) | 22 | 2026-08-24 | *"Crash-test insurance claim AI agents before production."* **An evaluation harness for claims agents** — which is exactly the artefact the NAIC examiner supplement's model inventory consumes. See **P49**. |
| **Damage assessment CV** | [artemxdata/Car-Damage-Assessment-AI](https://github.com/artemxdata/Car-Damage-Assessment-AI) | **MIT** (1,067 B, `3652f67f1e93`) | 23 | 2026-05-19 | *"Computer Vision system for automatic car damage detection and assessment."* Freshest of the damage-CV set. |
| **Damage detector (YOLO11m)** | [ReverendBayes/YOLO11m-Car-Damage-Detector](https://github.com/ReverendBayes/YOLO11m-Car-Damage-Detector) | **MIT** (1,071 B, `1ef5646cf985`) | 46 | 2025-06-01 | Custom YOLO11m for car body damage classification. Self-reported *99% shattered glass / 96% flat tyre* — **vendor-style self-report, labelled, not independently verified.** |
| **Damage detection (Mask R-CNN)** | [EashanKaushik/car-damage-detecting-MaskRCNN](https://github.com/EashanKaushik/car-damage-detecting-MaskRCNN) | **Apache-2.0** (11,357 B, `c71d239df917`) | 36 | 2021-08-13 | Mask R-CNN damage detection. ⚠️ Stale (2021). |
| **Dent/scratch segmentation** | [nicolasmetallo/car-damage-detector](https://github.com/nicolasmetallo/car-damage-detector) | **MIT** (1,073 B, `fa36d28d63d4`) | 146 | 2018-10-18 | Most-starred permissive damage detector. ⚠️ **HEAD 2018** — Keras/TF-era. Cite for provenance, do not build on it. |
| **FNOL intake assistant** | [mahesh7199/fnol-ai-agent](https://github.com/mahesh7199/fnol-ai-agent) | **MIT** (1,071 B, `e1c193bcf94c`) | 1 | 2026-08-04 | First Notice of Loss intake via LLM + structured workflow. 1★ — a **shape to copy, not a dependency**. |
| **Claims automation accelerator** | [MSUSAzureAccelerators/AI-Powered-Insurance-Claims-Automation-Accelerator](https://github.com/MSUSAzureAccelerators/AI-Powered-Insurance-Claims-Automation-Accelerator) | **MIT** (1,162 B, `9906940f61b1`) | 22 | 2023-04-27 | Microsoft accelerator; cognitive-services claim processing. ⚠️ Stale (2023), pre-agentic. |
| **Subrogation (three artefacts)** | [b-s-q-r/nj-subro-ai-agent](https://github.com/b-s-q-r/nj-subro-ai-agent) · [Ronith2906/subrogation-recovery-engine](https://github.com/Ronith2906/subrogation-recovery-engine) · [sanjay-saxena/subrogation-network](https://github.com/sanjay-saxena/subrogation-network) | MIT · MIT · Apache-2.0 | 1 · 1 · 1 | 2026 | **All three at 1★.** Recorded because the subrogation cell is *not* empty — see N76 on how nearly it was published as empty. |

### 🔴 Rejected this pass, with the reason

| Artefact | Verdict |
|---|---|
| [databricks-industry-solutions/smart-claims](https://github.com/databricks-industry-solutions/smart-claims) · 37★ | 🔴 **Platform-tethered, not open source — and this RECONFIRMS the fleet-wide exclusion already recorded in this file (§A4).** `LICENSE` is **3,432 B** (`add559c71eba`) — the *same byte length* as the `parts-demand-forecasting` licence that established the rule. *"may not be used except in connection with the Licensee's use of the Databricks Platform Services"*, *"Databricks **Confidential Information**"*, **no derivative works**, and *"If you have not agreed to an Agreement … you may not use the Software or view, copy or compile"*. **Not a new form — an independent confirmation on a new repo, a new vertical and a new query surface** (top-5 of `topic:insurance claims`, at 37★ vs the 10★ repo that established the rule, so it is *more* likely to be found). Its header line is literally `[Project Name]` — **an unfilled template placeholder shipped inside a legal instrument.** |
| [ispras/casr](https://github.com/ispras/casr) · **364★** Apache-2.0 | 🔴 **Vocabulary collision, and the highest-starred false positive this plane produced.** Top hit for `crash severity`; it is *"Collect crash (or UndefinedBehaviorSanitizer error) reports, triage, and estimate severity"* — **software fuzzing crash triage, not vehicle crashes.** |
| [IBM/watson-vehicle-damage-analyzer](https://github.com/IBM/watson-vehicle-damage-analyzer) · 62★ Apache-2.0 | ⚠️ **Genuine Apache-2.0 over a WITHDRAWN runtime.** HEAD **2020-11-18**; it posts images to **IBM Watson Visual Recognition**, a service IBM discontinued. The grant is clean and the artefact cannot run. See **N72**. |
| [neokt/car-damage-detective](https://github.com/neokt/car-damage-detective) · 219★ | ❌ **No licence file.** Second-most-starred damage detector and unusable. |
| [ThinkOffApp/CarWatch](https://github.com/ThinkOffApp/CarWatch) · 306★ | ❌ **AGPL-3.0.** Freshest dashcam artefact on the plane (2026-11-27) and network-copyleft. |
| [api-evangelist/acord](https://github.com/api-evangelist/acord) · 5★ | ❌ **No licence**, and an API-spec *catalogue* rather than an implementation. **The only ACORD-shaped repo that exists** — see N70. |
| [rebrowser/copart-dataset](https://github.com/rebrowser/copart-dataset) · 9★ | ❌ No licence; a **salvage-auction scraper**, not a total-loss artefact. |
| `danderfer/Comp_Sci_Sem_2` · 229★ | ❌ **Collision reconfirmed** — already held in this KB as a university course repo. Still the top hit for `car damage`. |

## 🧭 New on 2026-12-05 (fifteenth pass) — the **odometer / mileage-integrity** plane: the agent tier is **twelve repositories with zero stars between all twelve**, and the tier that *does* exist sits under the vendor noun, not the legal one

**Method, 2026-12-05.** Liveness by `git ls-remote` (**15 LIVE, 2 negative controls correctly DEAD**).
Every licence **byte-read** from `raw.githubusercontent.com/<slug>/HEAD/<file>` via
`curl -o file; wc -c < file; sha256sum file` — **never a shell variable**, which strips the trailing
newline and reports a false sha. Positive control **`apache/.github` 11,357 B `c71d239df917`** (canonical).
Metadata from `gh api -X GET search/repositories`. **This closes a nomination this file has carried for
several passes** (`agents/top.md:1099`: `odometer fraud detection` → **0 repos**).

### The on-plane agent tier — thirteen artefacts probed, and the star column is the finding

| Agent / artefact | Licence (byte-read) | ★ | Pushed | Verdict |
|---|---|---|---|---|
| 🎯 [navyansh1/CAR-OBD-Dashboard-AI](https://github.com/navyansh1/CAR-OBD-Dashboard-AI) | **MIT** 1,073 B `d09c59e60f35` | **29** | 2026-11-24 | **The best-starred permissive artefact reachable on this plane.** Live OBD-II dashboard over cheap ELM327 adapters: health check, per-cylinder data. It **reads** mileage; it does not judge it. |
| 🎯 [tkachakech/fuel-fraud-forensics](https://github.com/tkachakech/fuel-fraud-forensics) | **MIT** 1,067 B `388de577e17a` | 0 | 2026-04-14 | **The only permissive forensic tool on the plane.** Python; detects systemic irregularities **and odometer falsification**. Permissive, live, unknown — the clearest adopt-and-extend candidate here. |
| 🎯 [Garcy99/OpenOBD](https://github.com/Garcy99/OpenOBD) | **MIT** 1,077 B `c3bbc4dc6b63` | 0 | 2026-11-27 | Already held in this KB. **Odometer-and-VIN consistency across modules** — the actual detection primitive, since cross-module disagreement is the tampering signature, not a low reading. |
| 🎯 [FrancoisChastel/OpenVIN](https://github.com/FrancoisChastel/OpenVIN) | **MIT** 1,070 B `80b57efe5e45` | 2 | 2026-08-29 | *"Free, open-source vehicle history reports — a transparent alternative to paid VIN reports."* **The only repository on Earth that states this plane's product thesis**, and it has two stars. |
| [yycc99876-code/vehicle-lifecycle-recorder](https://github.com/yycc99876-code/vehicle-lifecycle-recorder) | **MIT** 1,071 B `326967125d95` | 0 | 2025-12-14 | DApp smart contract for mileage + history. Permissive — and a ledger, which is **not** the mandated artefact (`N147`). |
| ⚠️ [go4vik/CAR-OBD-Dashboard-AI](https://github.com/go4vik/CAR-OBD-Dashboard-AI) | **MIT** 1,073 B `d09c59e60f35` | 0 | 2026-12-01 | 🔴 **A clone, not an upstream.** Byte- **and sha-identical** licence to `navyansh1` plus an identical description, pushed 7 days later. **Counting it as supply double-counts one artefact.** |
| [Zoran-Janjic/truemeter-api](https://github.com/Zoran-Janjic/truemeter-api) | ❌ **No licence file** (17 names) | 0 | 2025-11-29 | The only **ML inference service** aimed at the duty itself (FastAPI, odometer-fraud detection in used cars). **Unusable as published.** |
| [BenasKc/SKAM-odometer-fraud](https://github.com/BenasKc/SKAM-odometer-fraud) | ❌ **No licence file** | 0 | **2026-11-27** | Freshest on the plane — **8 days before this pass**. No description, no licence, no readme. |
| [iclaudiumihaila/chatgpt-uk-mot-checker](https://github.com/iclaudiumihaila/chatgpt-uk-mot-checker) | ❌ **No licence file** | 0 | 2025-11-17 | An LLM app over the DVSA MOT history — i.e. an agent over **the only machine-readable government mileage channel on the plane**. Unlicensed. |
| [romkravets/freecartop](https://github.com/romkravets/freecartop) | ❌ **No licence file** | 0 | 2026-07-22 | AI listing analyser for the **Ukrainian** market, naming odometer fraud explicitly. The only EMEA-origin agent found — and Ukraine is a **9.5% rollback** market. |
| [Ptcd/junkyard-management-standalone](https://github.com/Ptcd/junkyard-management-standalone) | ❌ **No licence file** | 0 | 2025-07-02 | 🔴 **The only NMVTIS-reporting implementation that exists**, and it is a junkyard management system. |
| [WorkDapp/OdometerFraud](https://github.com/WorkDapp/OdometerFraud) | ❌ **GPL-3.0** 35,149 B `3972dc9744f6` | 0 | 2024-05-30 | Copyleft and stale. Byte/sha pair is now a **four-industry constant** — see `N152`. |
| [vmsaif/blockChainCarMilageTracker](https://github.com/vmsaif/blockChainCarMilageTracker) | 🔴 **Elastic License 2.0** 3,757 B `c6772efcca92`, at **`LICENCE.md`** | 0 | — | **Not open source.** ELv2 forbids offering the software as a managed service — the one delivery model this plane needs. Found only via the British `.md` spelling (`N153`). |

**Licence shape: 5 permissive of 13 · 5 with no licence file at all · 1 GPL-3.0 · 1 ELv2 — and one of the
five permissive is a clone.** ==> **Distinct, permissive, on-plane artefacts: four.** Counting repos
overstates supply roughly 3×; counting stars reports it correctly as **nil**.

### 🔎 Where the supply actually is — the category noun beats both the legal noun and the brand

| Query | TOTAL | ≥10★ | Reading |
|---|---|---|---|
| `odometer fraud` / `odometer rollback` / `mileage fraud` / `odometer tampering` | 13 / 6 / 5 / 5 | **0 / 0 / 0 / 0** | 🔴 The legal noun is a desert in four spellings. |
| `mileage rollback detection` | **0** | **0** | 🔴 **Absolute zero — the query returns nothing at all.** |
| `odometer reading` | 121 | **0** | Readers exist; none adopted. |
| `nmvtis` | 9 | **0** | 🔴 The US federal register has no adopted client. |
| `odometer management system` | 12 | **0** | Japan's industry term. Desert. |
| `vehicle history report` | 136 | **4** | 🟢 **The category noun. The supply is here.** |
| `carfax` | 303 | **2** | 🟢 The commercial category's brand. |
| `obd mileage` | 11 | **4** | 🟢 **Highest ≥10★ density of any on-plane query.** |
| `vin check history` | 25 | **1** | 🟢 |
| `car-pass` | 1,580 | 25 | 🔴 **100% homonym — not one of the 25 is related.** See `N151`. |
| `quilometragem` / `odometro` / `kilometraje adulterado` | 163 / 89 / **0** | **0 / 0 / 0** | 🔴 **LATAM: zero, by three queries in two languages.** |

### 🔴 Declared gaps this pass

- 🔴 **No agent exists for the thing the EU just mandated.** `N145`: member states must record periodic-test
  odometer readings in national registers. **There is no permissive artefact that ingests, validates and
  serves a mileage series — the four distinct permissive artefacts all stop at the reading.**
- 🔴 **No regional origin outside NA/EU, again.** The only non-NA/EU-origin agent on this plane is
  `romkravets/freecartop` (Ukraine, **unlicensed**). **No APAC- or LATAM-origin permissive agent exists.**
- 🔴 **China returned nothing** on this plane despite a targeted bilingual query. **Declared, not inferred.**
- ⚠️ **The Japanese Odometer Management System (走行管理システム) integration route was not investigated** —
  it decides whether `P523` is an API build or a document pile. **The highest-value unknown left open.**

## 🛢️ New on 2026-12-08 (**twenty-fourth pass**, pase 34) — the **OBFCM / real-world fuel-and-energy counter** plane: the regulator **de-gates the data and a private standards body re-gates the schema**, so ~60–70 M vehicles carry a mandated counter and the entire open reader tier is **one MIT repository at 1★**

**The plane.** Since **1 January 2021** every new M1/N1 type-approved in the EU must carry an **on-board
fuel and energy consumption monitoring (OBFCM)** device: a set of lifetime counters for fuel burned,
energy consumed and distance travelled. Introduced by **Regulation (EU) 2018/1832**, which inserted
**Annex XXII** into **Regulation (EU) 2017/1151**; collection and reporting procedures in **Implementing
Regulation (EU) 2021/392**. Manufacturers and Member States report to the Commission **annually by
1 April**; Member States have collected the data **at periodic roadworthiness tests since 20 May 2023**.

**Why this plane is different from the thirty-three before it.** On every earlier plane the duty's output
was gated *against* us — a trust list, a paywalled standard, a register with no endpoint, a calibrated
sensor. Here the regulation does the **opposite**: Annex XXII point 3 requires the signals be available
**through the standard diagnostic connector to a generic scan tool**, and the readout be
*"free of charge and not subject to any specific conditions."* **The law explicitly creates a public read
channel on tens of millions of vehicles.** And the open tier is four repositories.

🥇 **The cause, and it is the finding: the duty publishes the PARAMETER LIST and defers the ENCODING.**
Annex XXII names *which* quantities the counter holds. It does **not** publish byte order, field widths or
scaling — those live in **SAE J1979-DA**, the *Digital Annex* of E/E Diagnostic Test Modes, a **paid**
standards product (latest edition **`J1979DA_202607`**). SAE's own description confirms the split: the
Digital Annex is what "maintains a global registry of … **PIDs** … **Unit and Scaling Identifiers
(UASIDs)**, and **INFOTYPEs**." ⇒ ***!!! **A duty can be legally open and practically closed at the same
time, and the variable is not permission — it is whether the FORMAT is published. The regulator de-gated
the data; a private standards body re-gated the schema; the net effect on open supply is
indistinguishable from a prohibition.*** !!!

📌 **This confirms and sharpens this file's own cross-cutting lesson** (`compose/patterns.md`: *"the
published format is the moat, and only a format invites open source"*). OBFCM is the **control case**: the
same duty, with access *mandated free*, still produces near-zero supply **because the format is split in
two and only the cheap half is public.** Format beats permission.

### The agent tier — **4 real repositories, and that is the whole tier**

Census run **2026-12-08** with `gh api -X GET search/repositories`. `OBFCM` returns **6**, and the 6 are
**4 real artefacts + 1 noise artefact counted twice** (see the duplicate note below). Liveness by
`git ls-remote` exit code (all `exit=0`; two invented controls `exit=128`). Licences **byte-read** from
`raw.githubusercontent.com` with `curl -s -o FILE -w '%{http_code}'` — all **HTTP 200**.

| Agent / tool | Repo | Licence (byte-read) | ★ | Pushed | What it actually does |
|---|---|---|---|---|---|
| **obfcm** — the only reader | https://github.com/Anush-aj/obfcm | **MIT**, 1,075 B / `47a371dfed86` | **1** | 2026-08-28 | Reads the lifetime counters over **Service 09, InfoType `0x17`**. ISO-TP reassembly (multi-frame, multi-ECU, 11- and 29-bit headers) **8/8 tests**; plausibility validation **70/70 tests**; a constraint **layout solver**. Self-describes as *"the first open-source implementation."* |
| **LDV_OBFCM** — the analysis side | https://github.com/camilofdlr/LDV_OBFCM | **MIT**, 1,067 B / `368a1dfb492a` | 0 | **2026-11-13** | Machine learning on the **determinants of real-world emissions by powertrain** — how far the gap is explained by observable technical and operational variables. **Freshest artefact on the plane.** |
| **obfcmQualityChecker** | https://github.com/philipposk/obfcmQualityChecker | **MIT**, 1,086 B / `1634c0caeb96` | 0 | 2025-12-24 | Data-quality checking of OBFCM records — the step a Member State needs before it forwards anything. |
| **FSD transfer leg** (German) | https://github.com/crautenberg/VID-115747-OBFCM-Standardwerte-automatisch-auslesen-und-an-FSD-bertragen | 🔴 **NO LICENCE FILE** (5 filenames probed) | 0 | **2020-07-30** | *"OBFCM-Standardwerte automatisch auslesen und an FSD übertragen"* — read the values and transmit them to the German PTI data centre. **The only artefact anywhere for the Member-State forwarding leg, and it has not been touched in six years.** |

**Four rows, because four real repositories exist. The minimum of five is not met and is not padded.**

🔴 **The reader is one capture short of working, and says so.** `Anush-aj/obfcm`'s own status table marks
protocol, ISO-TP reassembly, decoding, plausibility and the solver **done**, the record shape, scales and
sentinel **known**, and *"confirmation on a European vehicle"* **❌ — "one capture away."** Its layout was
solved from a paired raw/decoded capture of a **2020 Ford E-350** (CarDAQ-Plus 3, Mode 9 InfoType 17).
⚠️ **So the single artefact on the plane is unconfirmed on the vehicle population the duty actually
governs.** That is the most precise statement of the gap available, and it is the project's own.

🟢 **What it pinned down without buying the standard, from VCDS output for 14 vehicles** (VW, Audi, Škoda,
SEAT and a MAN truck, across petrol, diesel, hybrid and BEV — Ross-Tech forum thread 36805, recorded in
the repo as a reference capture): **(1)** every parameter is a **Recent/Lifetime pair**, so there are
**four values, not two**; **(2)** order is **distance before fuel, Recent before Lifetime**; **(3)** scales
are **1/10 for km and 1/100 for litres**; **(4)** **all-bits-set is a "not available" sentinel**, which
VCDS renders *signed*, so unpopulated windows print as `-0.1 km` and `-0.01 L`. 📌 **Point (4) is the
expensive one: decoding the sentinel as a number silently corrupts every average computed downstream.**
Largest values observed — **6,886.07 L** and **59,663.0 km** — require **≥3-byte fields**.

### 🔴 The established open OBD tier does not carry this duty at all

| Probe (`search/code`, 2026-12-08) | Result |
|---|---|
| `OBFCM repo:brendan-w/python-OBD` | **0** |
| `OBFCM repo:fr3ts0n/AndrOBD` | **0** |
| `InfoType+17 fuel` | **0** |
| `obfcm elm327` | **2** — the project itself measured **0** on 2026-08-28 |
| `lifetimeFuelConsumed` | **12** — the project itself measured **0** on 2026-08-28 |

⚠️ **The two non-zero rows are consistent with the project's own files now being indexed; I did not
attribute the hits owner by owner.** The direction is nevertheless measured: **the two most-used open OBD
libraries in existence return zero for the acronym of a duty that covers every new EU car since 2021.**
🔵 Treat the repo-scoped zeroes as *consistent with* the project's claim rather than as proof — the
education pass (`p1076`) demonstrated that code search's `path:` qualifier is unreliable, and repo-scoped
queries share that machinery.

### 🔴 Noise series #37 — `ObfcMenu`, and it is the **same artefact twice**

(Pase 33 closed at **#36** — do not reassign.) Two of the six `OBFCM` hits are
**`obfcdk/obfcMenu`** and **`nightterm/ObfcMenu`**: **mod menus for the VR game *Gorilla Tag***, nothing to
do with vehicles. **Cause: a CamelCase prefix collision** — `OBFC` is the opening of *obfuscated*, so
`ObfcMenu` reads as the duty's acronym to a substring matcher. 🟢 **And the two READMEs are
BYTE-IDENTICAL — 1,037 B / `eac2edea1f14` on both** — so one artefact is counted twice.
📌 **New census rule: deduplicate by content hash before reporting a total. A census of 6 on this plane is
really 4 real + 1 noise artefact in 2 copies, and the raw count overstates both the supply and the noise.**

### 🧪 Licence metrology — this plane **falsifies the reproducibility of N138's constant**, and the
### defective recipe destroys an operative clause

Three MIT files, **three distinct raw sizes** (1,086 / 1,075 / 1,067 B) and **three distinct raw hashes**,
whose **grants are genuinely identical**. `intel/trends.md` **N138** tells successors to *"strip the
`Copyright (c) <year> <holder>` line and collapse all whitespace"* and expect **1,020 B / `fe2a9817987f`**.
**Six implementations of that sentence were measured and none returns 1,020 B:**

| recipe | result | converges? | keeps MIT's attribution clause? |
|---|---|---|---|
| `raw` | 1086 / 1075 / 1067 B | ❌ 3 classes | ✅ |
| `collapse_only` | 1080 / 1070 / 1062 B | ❌ 3 classes | ✅ |
| `grep_copyright` | 886 B / `0cf9c32c0a77` | ✅ | 🔴 **destroyed** |
| `grep_copyright_ws` | **882 B / `0639e2b4373c`** | ✅ | 🔴 **destroyed** |
| `anchored` | 1036 B / `ac94220a7c12` | ✅ | ✅ |
| **`anchored_ws`** ← use this | **1032 B / `7c9b48b52dec`** | ✅ | ✅ |

🥇 **The defect is substantive.** The natural shell reading — `grep -v -i copyright` — deletes MIT's own
binding clause, *"The **above copyright notice** and this permission notice shall be included in all copies
or substantial portions of the Software"*, **because the clause contains the word.** That clause is what
makes MIT attribution-preserving, so a normaliser that drops it **cannot distinguish MIT from a
no-attribution grant.** Two consequences, both asserted as executable tests: **(a) wrap-sensitivity** — the
clause spans two lines, dropping the one with the word leaves the orphan *"copies or substantial portions
of the Software."*, so **re-wrapping the same clause changes the "normalised" hash of a byte-identical
grant**; **(b) collision** — on one wrap, a file **with** the clause and a file **without** it normalise to
the **same** hash. The fix is one anchor: `^\s*copyright\b`.

📌 **§171 — PUBLISH THE NORMALISER, NOT THE NUMBER.** A licence constant is meaningless without the
byte-exact function that produced it. **When a later pass cannot reproduce an inherited constant, the first
hypothesis is a different recipe, not a different licence.** Shipped as
**`compose/code/p1077-mit-grant-normaliser/`** (stdlib only, `python3 -I`, **13 invariants, exit 0**, both
constants pinned and re-verified against the three real files). `constants.tsv` carries **both** the
defective and the anchored column, because older rows in this KB were recorded nearer the first —
**do not reassign the old column to the new one.**

### 🔴 Declared gaps — twenty-fourth pass (pase 34)

- 🔴 **No agent exists for the three conjuncts that are not "read the counter."** The duty is
  **conjunctive** — read **+ inform the owner of the opt-out right + forward to the authority + delete at
  each hop** — and **all four open artefacts address only the reading.** Consent capture, the forwarding
  leg and storage-limitation enforcement have **zero** artefacts (the one forwarding repo is unlicensed and
  dead since 2020).
- 🔴 **No APAC-, LATAM- or North-America-origin artefact on this plane.** All four real repos are
  EU/UK-facing. **Declared, not inferred.**
- 🔴 **The Commission report due in December 2026** — the method for adjusting each manufacturer's average
  specific CO₂ from 2030 using OBFCM data — **was not found published** as of this pass. Searched; not
  located. **An informed gap, not coverage.**
- ⚠️ **The SAE J1979-DA price (reported as $100–300) is the reader project's figure, not one this pass
  read.** The *structural* claim — that scaling and INFOTYPEs live in the paid Digital Annex — **is**
  confirmed by SAE's own product description. **Quote the structure, not the price.**
- ⚠️ **"~60–70 million vehicles" is the project's estimate, not a registration-register figure.**
- ⚠️ **`www.mdpi.com` failed DNS resolution (HTTP 000)**, so the Slovak field-test paper
  (Tapák et al., *Energies* 2023, 16(19):6861) was **read only through secondary summaries**. Its headline
  figures are attributed, not verified. **Escalate as an environment request** — cumulative with passes
  29–38 of the fleet.

## 🛑 New on 2026-12-08 (**twenty-fifth pass**, pase 35) — the **mandated automatic-emergency-braking** plane: the duty's own regulator **proposed postponing it eleven days ago**, the instrument number `FMVSS 127` returns **ZERO repositories**, and the best artefact on the plane has **zero stars** and reproduces the exact failure mode the regulator cites

🥇🥇 **The first plane in this KB whose compliance artefact is not a FILE.** Every plane measured so far —
OBFCM counters, odometer registers, tachograph records, mileage certificates, recall notices — produces a
**document or a data readout**, and the question was always *"who may receive it, and is the encoding
published?"* **Mandated AEB produces a stopped car.** The duty binds the vehicle manufacturer, is verified
on a **test track with robot platforms and soft targets**, and emits **no artefact anybody can parse**.
⇒ ***!!! **`1078-G3` — THIS IS THE CONTROL CASE THAT FALSIFIES THE INHERITED "FORMAT GATE" AS A GENERAL
LAW.** Pase 31 measured a **372×** supply difference and attributed it to **permission**. Pase 34 corrected
that to **"format dominates permission — ask whether the ENCODING is published."** On this plane **neither
variable is binding**: no permission is required of anyone, and the test procedures are published (US
**Federal Register**, **Euro NCAP** protocol PDFs, **UNECE** R152 text) — ⚠️ *attributed, not verified; all
three domains returned HTTP 000 this pass.* **And open supply is still three repositories at 0–1★.**
📌 **§174 — ask FIRST whether the compliance artefact is a FILE. If the duty's output is a physical event,
open supply will be absent no matter how open the permission and the format are — and what the client needs
is not a reader but the EVIDENCE PIPELINE wrapped around a physical test.*** !!!

🥇 **`1078-G1` — THE REGULATOR IS RETREATING, AND IT IS THE ONLY REGION WHERE THE DUTY WAS NEVER IN FORCE.**
**NHTSA published an NPRM on 2026-11-27** (**91 FR 76683**, Docket **NHTSA-2026-2476**, RIN **2127-AM69**)
proposing to move **FMVSS 127** from **2029-09-01 → 2031-09-01**, with small-volume manufacturers,
final-stage manufacturers and alterers to **2032-09-01**; **comments close 2027-01-26**. The stated
rationale includes uncertainty about real-world safety effect and **concern that the requirements produce
FALSE ACTIVATIONS which could themselves cause rear-end crashes**, and it follows Alliance for Automotive
Innovation litigation **held in abeyance** in the D.C. Circuit. **The 2029-09-01 date remains in force until
a final rule changes it.** **Eleven days old at measurement.**

### The agent tier of the mandated-AEB plane — **eight real rows, and the best one has zero stars**

All eight verified on **2026-12-08** through `search/repositories` with `repo:<slug>` (stars, SPDX,
`archived`, `pushed_at` in one call — still the best channel). **Licence files byte-read**; constants in
`compose/code/p1078-mit-grant-reconciler/constants.tsv`.

| Artefact | Repo | Licence | ★ | Last push | What it actually is |
|---|---|---|---|---|---|
| **`r152-aeb-scenario-tests`** 🥇 | https://github.com/LUOaini1213/r152-aeb-scenario-tests | **MIT** (1,067 B / `b8706e9c1630`) | **0** | 2026-11-08 | **The only artefact on the plane that starts from the regulation.** Runs R152 + Euro NCAP CCRs/CCRm/CCRb in **esmini**, requirements clause-annotated in `aebtest/regulations.py` |
| `openpilot` | https://github.com/commaai/openpilot | **MIT** (1,059 B / `716ce815a046`) | **64,343** | 2026-12-08 | A shipping ADAS stack — **not a compliance artefact**, and not a vehicle manufacturer's submission |
| `carla-aebs` | https://github.com/kpandey008/carla-aebs | **MIT** (1,072 B / `88a3e4f84892`) | 48 | 2021-01-31 | AEB implemented inside CARLA. **Stale 5 years** |
| `Automatic-Emergency-Braking` | https://github.com/kuldeepbishnoi/Automatic-Emergency-Braking | **MIT** | 40 | 2021-02-24 | Deep-learning AEB coursework. **The most-starred thing named after the duty.** Stale 5 years |
| `Dual-AEB` | https://github.com/ChipsICU/Dual-AEB | **MIT** (1,065 B / `0b8946a4e4fa`) | 23 | 2025-02-27 | Research code accompanying a Dual-AEB paper |
| `EmergencyBrakingSystem.jl` | https://github.com/sisl/EmergencyBrakingSystem.jl | **MIT** | 16 | 2020-04-03 | Stanford ISL pedestrian-avoidance AEB in Julia. **Stale 6 years** |
| `evidence-trail` | https://github.com/qianyi0206/evidence-trail | **MIT** (1,056 B / `1126322e2cc8`) | 1 | 2026-09-16 | Document-evidence agent, ships a **GB 39901 demo** — the only artefact naming China's instrument |
| `warrant` | https://github.com/PDGamerSG/warrant | 🔴 **NONE** | 0 | 2026-11-30 | *"Which braking tests still count after this software change?"* — **asks exactly the right question and cannot be used: no licence** |

🔴 **Read the column, not the rows: the tier named after the duty is STUDENT WORK.** Excluding `openpilot`
(which is a product, not a compliance artefact) the **entire** open AEB tier peaks at **48★**, and the two
highest-starred entries have been **stale for five years**. Nothing here is a manufacturer's evidence
pipeline, a technical service's dossier builder, or a track-test harness.

🥇🥇 **`1078-A1` — THE BEST ARTEFACT ON THE PLANE HAS ZERO STARS, IS WRITTEN IN CHINESE, AND INDEPENDENTLY
REPRODUCES THE EXACT FAILURE MODE THE US REGULATOR CITES AS ITS REASON TO POSTPONE.**
`LUOaini1213/r152-aeb-scenario-tests` sources its requirements from **EUR-Lex consolidated text OJ L
2024/2497 (UN R152, 02-series, Supplement 3)** and **Euro NCAP *Crash Avoidance — Frontal Collisions*
Protocol v1.2 (2026-07)**, cites the clause for every number in code, and measures:

| What it measured | Result |
|---|---|
| R152 §5.2.1.2 braking demand ≥ 5 m/s² (literal reading) | **12 of 19 points fail** on the upstream default parameters |
| R152 collision-speed limits, 6 official points | all within limits on both parameter sets |
| Pressure angle at +0.2 s added latency, τ 0.4 s | **4 of 6 official points exceed** the limit before re-tuning; 0 after |
| **1-frame phantom target at TTC 1.8 s** | **6 m/s² false braking, 10.8 km/h speed lost** |
| Single-bit frame corruption, signal level | **313 false/early brakings without AUTOSAR E2E; 0 with it** |
| 100 ms full-bus burst near brake onset | 30 of 330 combinations exceed (worst 38.0 km/h vs 35 limit) |

⚠️⚠️ **NOT CITABLE AS EVIDENCE ABOUT REAL VEHICLES, AND THE AUTHOR SAYS SO FIRST.** Thresholds and plant
model are the author's own project assumptions, the README **explicitly disclaims any R152 or Euro NCAP
conformity claim**, and **AI-assisted authorship is declared**. **Cite it as an artefact and as a method —
never as a measurement of how real AEB behaves.** 🔵 **What is nonetheless remarkable is the coincidence of
direction:** a 0★ repository and a US federal rulemaking **independently identify false activation as the
binding problem**, and the repository is the one with a reproducible harness attached.

🔵 **`1078-M3` — star count is misleading on this layer for the THIRD distinct reason.** Pase 34 found a
**1★** repo was the only licence-clean path. Here the figure is **0★** — and the artefact is not merely
licence-clean, it is the only one that **starts from the regulation's text instead of from a dataset**.
📌 **On regulated planes, popularity measures reuse by hobbyists; it does not measure proximity to the duty.**

### 🔴 Declared gaps — twenty-fifth pass (pase 35)

- 🔴 **ZERO agents for the duty's actual buyers.** Nothing open addresses the **technical service's dossier**
  (EMEA type approval) or the **manufacturer's self-certification evidence file** (North America). The
  plane's only artefact asking that question, `PDGamerSG/warrant`, is **unlicensed**.
- 🔴 **`"FMVSS 127"` → 0 repositories; `"FMVSS127"` → 0.** The duty governing light vehicles in the largest
  single auto market by revenue has **no open artefact that names it**. Measured, not inferred.
- 🔴 **openPASS — the one open platform purpose-built for prospective ADAS/AEB effectiveness assessment —
  could not be measured at all.** See `repos/foundations.md` Layer AC: absent from GitHub under three
  probed names, and its canonical host returned HTTP 000.
- ⚠️ **No LATAM- or North-America-origin artefact on this plane.** The eight rows are US, Spanish, Indian
  and Chinese in origin; **Brazil, which has the earliest live stage of the duty, publishes nothing.**
  **Declared, not inferred.**
- ⚠️ **The Brazilian CONTRAN resolution NUMBER was not identified**, and its normative status is
  **conflicted** in sources — see `intel/market.md` LATAM. Dates used here are **attributed**.
- ⚠️ **`www.federalregister.gov`, `www.govinfo.gov`, `cdn.euroncap.com`, `unece.org`, `www.gov.br` and
  `gitlab.eclipse.org` all failed DNS resolution (HTTP 000 / ENOTFOUND)**, so **every regulatory text in
  this section is attributed to secondary coverage, not read.** **Eleventh consecutive fleet pass.**

## 🆘 New on 2026-12-09 (**twenty-sixth pass**, pase 36) — the **mandated in-vehicle emergency call (eCall / UN R144)** plane: the compliance artefact is a **file** and its encoding is formally **published**, yet the open tier is **one usable repository at zero stars** — because the encoding costs **1,385 SEK**

**Read this before quoting anything below.** The duty binds the **vehicle manufacturer**. It has
been mandatory on new EU M1/N1 type approvals since **2018-03-31** (Regulation (EU) **2015/758**),
is approved internationally under **UN R144** (AECS), and its compliance artefact is the **Minimum
Set of Data (MSD)** defined by **EN 15722:2020**. The live obligation is the migration off
circuit-switched networks: **Delegated Regulation (EU) 2024/1180** requires **packet-switched**
(4G/5G) eCall for **new M1/N1 types from 2026-01-01** and **all new vehicles from 2027-01-01**.
⚠️ **No primary legal text was read this pass** — see `intel/trends.md` **N303** for the corrected
cause and `intel/market.md` for the date conflicts.

### The agent tier — licences READ FROM THE FILE, never from the API's `spdx_id`

| agent / artefact | ★ | licence, read from bytes | pushed | what it does, and whether it is usable |
|---|---|---|---|---|
| [weltond/AutomationWithCANalyzer](https://github.com/weltond/AutomationWithCANalyzer) | 70 | 🔴 **NO LICENCE FILE** | 2019-01-18 | Full eCall test automation driven from CANalyzer/CANoe. **The plane's star leader — and legally unusable.** Absence proved: 14 filenames on the real branch (`master`), positive control `README.md`→200, negative control→404. |
| [weltond/eCall-MSD-Decoder](https://github.com/weltond/eCall-MSD-Decoder) | 43 | 🔴 **NO LICENCE FILE** | 2018-05-09 | Tkinter GUI that **decodes the MSD**. The most precisely on-plane artefact in existence. **Unusable.** |
| [jonesir/ecallmsdperencoder](https://github.com/jonesir/ecallmsdperencoder) | 10 | 🔴 **NO LICENCE FILE** | 2017-09-29 | **Encodes** the MSD in ASN.1 **PER** — the actual wire format the regulation requires. **Unusable.** |
| [rizwan3659/ecall-router](https://github.com/rizwan3659/ecall-router) | 0 | ✅ **MIT**, 1,068 B / `9abdd54d67d6` | 2026-09-22 | **IMS** emergency-call routing in C: serial LRF+RDF lookups vs cell-based PSAP routing. 🟢 **The ONLY permissively-licensed, on-plane artefact that addresses the packet-switched path the 2026-01-01 duty requires — and it has zero stars.** |
| [ellanetworks/psap](https://github.com/ellanetworks/psap) | 1 | ⚠️ **BUSL-1.1**, 2,724 B / `316d2fbdb28a` (API: `NOASSERTION`) | **2026-12-08** | A Public Safety Answering Point for emergency calls and texts. **Freshest artefact on the plane**, and **source-available, not open source** — usable only after its change date. **Do not put it in a deliverable on the strength of the API label.** |
| [NhanLa13688/eCall](https://github.com/NhanLa13688/eCall) | 4 | 🔴 **COUNTERFEIT MIT**, 1,257 B / `8c2e4475a002` (API: `NOASSERTION`) | 2025-01-21 | A vehicle eCall system. Canonical MIT grant **and** canonical MIT warranty, with the **conditions sentence deleted** and replaced by terms including **"No evil use"** — a field-of-use restriction. **Not open source.** |
| [Yeely0162/Ecall](https://github.com/Yeely0162/Ecall) | 4 | 🔴 **PolyForm Noncommercial 1.0.0**, 4,709 B / `272193c86b16` (API: `NOASSERTION`) | 2026-10-13 | eCall work on a Vohive base. **Commercially forbidden outright.** |

**Seven real rows. Exactly ONE is usable in a client deliverable, and it has zero stars.** Every
licence above was fetched from `raw.githubusercontent.com` on the repository's **real** default
branch and hashed; the figures are in `compose/code/p1079-licence-identity/constants.tsv`.

### 🥇🥇🥇 The tier's defining property: the licence filter and the relevance filter are OPPOSED

Rank the 12 most-starred repositories matching `eCall` and read every licence, and the result is
not a thin tier — it is an **inverted** one:

- **Every permissively-licensed repository in that top 12 is off-plane.** `vzroman/ecall` (9★, MIT)
  is batched calls over **Erlang** distribution. `abdelazeem201/5-Stage-Pipeline-RISC-V-RV32I` (9★,
  MIT) matches because **`ecall` is the RISC-V system-call instruction**. `i4Ds/ecallisto_ng` (3★,
  MIT) is a **radio-astronomy** spectrometer. `charliehass/ecallen` (11★, GPL-3.0) is an **Allen
  Institute for Brain Science** package. `eCaller/eCallerEpidemia{Web,Backend,Movil}` (3×, GPL-3.0)
  is an **epidemics** application.
- **Every on-plane repository is unlicensed or unusable**, as the table above shows — **123★ with no
  licence file at all** across the three leaders.

⇒ ***!!! The filter a studio applies by reflex — "MIT or Apache 2.0, most stars" — returns a set
that is 100 % off-plane and excludes every artefact that has anything to do with a vehicle. Apply
the two filters in series and the answer is empty; apply them in parallel and the answer is wrong.
On this plane you must name the plane in the query and then read every licence by hand. !!!***

### 🥇🥇 Where the supply actually is — and it is on the side the duty does NOT bind

| side of the duty | bound by Reg. 2015/758 | open supply measured |
|---|---|---|
| **in-vehicle**: MSD generation, in-band / PS transmission | **the manufacturer** | 5 repos · **123★ unlicensed** · **0★ usable permissive** |
| **receiving / transport**: SIP, IMS, PSAP, routing | the **member state** | **12,174★** — FreeSWITCH 5,358★, Kamailio 3,019★ (GPL-2.0, read from file), Open5GS 2,839★, `docker_open5gs` 598★, sofia-sip 360★ |

📌 **`12,174 : 0` on usable permissive supply.** 🔵 **Engagement consequence, and it is the first
question to ask a client on this plane: a client who must COMPLY inherits nothing and must buy a
standard; a client who must RECEIVE inherits a mature, actively-maintained stack. Three of those
five receiving-side repositories were pushed on the day of this pass.** See `repos/foundations.md`
**Layer AJ** for the substrate and its licence triggers.

### ⚠️ Declared on this tier

- 🔴 **Nothing in this tier is an "agent" in the sense the rest of this file uses.** All seven rows
  are decoders, encoders, routers and test harnesses. **There is no LLM-based, planning or tool-using
  agent on the mandated-eCall plane at all**, and this section declines to promote a general-purpose
  framework into the tier to reach a count. **Measured, not inferred.**
- 🔴 **The in-band modem — the component every pre-2026 eCall depends on — has no measurable open
  implementation.** `"in-band modem"` → **0** repositories, `"NG eCall"` → **0**, `"UNECE R144"` →
  **0**, against `eCall` → **215** and `eCall in:name` → **180**. 📌 **The instrument-number rule
  reproduces for a fourth consecutive pass: the common noun finds CAPABILITY, the number finds
  COMPLIANCE, and here the number finds nothing.**
- ⚠️ **No LATAM- or North-America-origin artefact on this plane**, and the only artefact of any
  origin addressing the **packet-switched** path is the 0★ MIT router.
- 🔴 **Every regulatory statement in this section is attributed to secondary coverage, not read.**
  `eur-lex.europa.eu`, `unece.org`, `www.federalregister.gov` and `gitlab.eclipse.org` are **outside
  this session's egress allowlist** — and that is a **correction**: eleven previous passes recorded
  this as "failed DNS resolution", which the proxy's own diagnostic contradicts. **Twelfth
  consecutive fleet pass without primary text.** See `intel/trends.md` **N303**.

## 🔧 New on 2026-12-10 (**twenty-seventh pass**, pase 37) — the **mandated repair & maintenance information (RMI / SERMI) access** plane: the gated asset is the **IDENTITY of the repairer**, so open supply is **structurally zero and will stay zero at any budget** — and the plane's headline count of **205 repositories** turned out to be **noise with a measured floor**

**The duty and who bears it.** Under **Regulation (EU) 2018/858, Annex X** the **vehicle
manufacturer** owes repair and maintenance information to **independent operators** on a
non-discriminatory basis. For the **security-related** subset — immobiliser, key coding, anti-theft
— access runs through the **SERMI** scheme: a national **Conformity Assessment Body (CAB)** approves
the operator and authorises its *named employees*, and a **Trust Centre** issues the certificates
and security tokens. **The duty-bearer is the OEM; the client a studio is usually hired by is the
independent operator or the tool vendor on the other side of the gate.**

🥇🥇🥇 **The new gate type: the ACCREDITATION GATE.** This KB has catalogued gates made of channel
(`N157`), format (`pase 34`), root-of-trust (`pase 23`), instrument/physics (`pase 30`), schema
(`pase 34`) and price (`pase 36`). **This one is made of legal identity.** The gated asset is a
credential *about a person and a company* — issued after conformity assessment and, in the UK
implementation, after **criminal-record checks on technicians**. ⇒ ***!!! **NO FORK CAN ISSUE ITSELF
A SERMI TOKEN. EVERY PREVIOUS GATE IN THIS KB COULD IN PRINCIPLE BE DISSOLVED BY MONEY (BUY THE
STANDARD) OR BY EFFORT (IMPLEMENT THE FORMAT). AN ACCREDITATION GATE CANNOT BE, BECAUSE THE THING
WITHHELD IS NOT INFORMATION — IT IS PERMISSION ATTACHED TO A LEGAL PERSON. SO THE PREDICTION IS
FALSIFIABLE AND SHARP: OPEN SUPPLY ON THIS PLANE IS ZERO AND WILL REMAIN ZERO REGARDLESS OF
BUDGET.*** !!!

🟢 **And the measurement agrees — once the instrument is controlled.** `SERMI` → **205**, but seven
domain conjunctions (`SERMI vehicle`, `automotive`, `repair`, `diagnostic`, `RMI`, `accreditation`,
`Digidentity`) return **0 each**; `"security-related repair and maintenance"` → **0**;
`"Regulation (EU) 2018/858"` → **0**; `"vehiclesermi"` → **0**; and invented five-letter siblings
`ZERMI`/`QERMI`/`XERMI` return **31**/**11**/**9**. **The 205 is indistinguishable from an invented
string. See `§180` in `agents/trending.md`.**

🔵 **The agent tier that DOES exist (verified this pass; all MIT or Apache-2.0; liveness by
`git ls-remote` exit code with two invented controls at `rc=128`). None of these is on the RMI
plane — they are driving and cabin agents, and that is the finding:**

| Agent / model | Repo | Licence | Stars | Size | Pushed | On the RMI plane? |
|---|---|---|---|---|---|---|
| openpilot — ADAS stack, 300+ vehicles | [commaai/openpilot](https://github.com/commaai/openpilot) | MIT | 64,370 | 1,613,766 KB | 2026-12-10 | no |
| Autoware — AD stack (meta-repository) | [autowarefoundation/autoware](https://github.com/autowarefoundation/autoware) | Apache-2.0 | 12,308 | 2,506 KB | 2026-12-09 | no |
| Alpamayo — AV reasoning VLA (inference code) | [NVlabs/alpamayo](https://github.com/NVlabs/alpamayo) | Apache-2.0 (code) | 2,088 | 632 KB | 2026-09-09 | no |
| AlpaSim — end-to-end AV simulation | [NVlabs/alpasim](https://github.com/NVlabs/alpasim) | Apache-2.0 | 1,330 | 20,710 KB | 2026-12-10 | no |
| Alpamayo recipes — fine-tuning / derivatives | [NVlabs/alpamayo-recipes](https://github.com/NVlabs/alpamayo-recipes) | Apache-2.0 | 263 | 7,271 KB | 2026-12-03 | no |
| VIA-AI — ACC / LKAS / CAN-bus app | [via-intelligent-vision/VIA-AI](https://github.com/via-intelligent-vision/VIA-AI) | MIT | 59 | 305,808 KB | 2019-12-05 | no |
| Automotive-AI — voice assistant for technicians | [Eloquent-Algorithmics/Automotive-AI](https://github.com/Eloquent-Algorithmics/Automotive-AI) | MIT | 38 | 411 KB | 2025-05-03 | **adjacent** — workshop-side, not gated |

⚠️ **`VIA-AI` last push 2026 − 7 = 2019-12-05. Real, MIT, on topic, and unmaintained; listed with
the date attached so nobody quotes it as live.** ⚠️ **The Alpamayo row's licence is the CODE half
only: NVIDIA licenses the weights under `OpenMDW-1.1`, which `license:` cannot express at all
(HTTP 422, not 0 — `§186`).**

📌 **STARS AND BYTES DISAGREE, AND THE DISAGREEMENT IS THE USEFUL PART** (education's nomination (c),
confirmed here). `autoware` has **12,308★ in 2,506 KB**; `openpilot` has **64,370★ in
1,613,766 KB**. **That is 5.2× the stars against 644× the bytes.** 🔵 **`autoware` is a
meta-repository — a launcher and a manifest set — so an estimate that sized the engagement from its
star count would be wrong by nearly three orders of magnitude. Size the work in bytes; measure
adoption in stars.**

🟢 **The one artefact that is genuinely on the workshop side of this plane** is
`Eloquent-Algorithmics/Automotive-AI` (**MIT, 38★, 411 KB**) — a voice assistant for technicians.
**It is small, permissive, and the correct starting point for the non-gated half of an RMI
engagement.** 🔴 **There is no open artefact for the gated half, and `§180` explains why the KB could
easily have believed otherwise.**

## 🔋 New on 2026-12-11 (**twenty-eighth pass**, pase 38) — the **mandated battery-durability monitoring (SOCE / SOCR)** plane: the duty went live twelve days ago, the regulated quantity returns **zero** repositories worldwide, and the quantity the open world *does* build is **a different quantity with a similar name**

**The duty.** **UN GTR No. 22 (In-vehicle Battery Durability**, finalised 2021) requires a light-duty
electrified vehicle to carry **two on-board monitors**: **SOCE** (*State of Certified Energy* — usable
energy now, as a percentage of the energy certified at type approval) and **SOCR** (the range-based
counterpart). The EU implements it through **Regulation (EU) 2024/1257 (Euro 7)**, which attaches
**minimum performance thresholds** to the SOCE monitor and obliges the manufacturer to make the reading
available **to the driver** (in-car display or connected app). The thresholds reported for the EU are:

| Vehicle class | SOCE floor to 5 y / 100 000 km | SOCE floor to 8 y / 160 000 km |
|---|---|---|
| M1 passenger cars | **80 %** | **72 %** |
| N1 light commercial | **75 %** | **67 %** |
| Plug-in hybrids (reported) | 75 % | 65 % |
| *UN GTR 22 light-duty baseline* | *80 %* | ***70 %*** |

**Dates.** Euro 7 applies to **new types** of M1/N1 from **2026-11-29** — **twelve days before this
pass** — and to **all new M1/N1 vehicles** from **2027-11-29**; the German text of Implementing
Regulation **(EU) 2025/1706** gives small-volume M1/N1 manufacturers until **2030-07-01**. ⚠️ **Every
date and every threshold in this section is from SECONDARY sources** — `eur-lex.europa.eu` is
unreachable from this session on **both** available channels (see `G1081-1`).

🥇🥇🥇 **`§188` — THE DEFINITION GAP, AND IT IS NOT A SUPPLY GAP. THE REGULATED QUANTITY HAS ZERO
OPEN IMPLEMENTATIONS; THE UNREGULATED QUANTITY WITH THE SIMILAR NAME HAS 112.** Measured today through
`gh api -X GET search/repositories`: `"state of certified energy"` → **0 repositories**.
`"state of certified range"` → **0**. `"UN GTR 22"` → **0**. `"Euro 7" battery` → **0**. `"2024/1257"`
→ **0**. And the sharpest probe available, because the regulation mandates **both** monitors so any
conforming implementation must name both: **`SOCE SOCR` → 0** and **`"SOCE" "SOCR"` → 0**. Meanwhile
`battery state of health license:mit` → **112**. 📌 **The open world has built a great deal of battery
software. It has built none of the quantity the law asks for, and the reason is not effort — it is that
"state of health" and "state of certified energy" are different measurements, and only one of them is
in the regulation.** 🔵 This is why the plane is worth an engagement: the gap is a **definition**, which
is cheap to close for whoever knows it exists, and invisible to whoever greps for `SOH`.

🔴🔴🔴 **`§189` · THE REGULATED ACRONYM IS UNSEARCHABLE IN ITS OWN DOMAIN, AND THE COLLISION IS NOT
NOISE — IT IS THE SINGLE MOST COMMON PHRASE IN BATTERY SOFTWARE.** Bare `SOCE` returns **1 015
repositories**. GitHub's code index is **case-insensitive**, and in battery firmware the four
characters `SocE` are always the start of **`SocEstimation`** — *state of **charge** estimation*. Proven
by byte-read, not inferred: in `foxBMS/foxbms-2`, `SOCE` matches 4 files, uppercase `SOCE` appears
**0** times, and all 8 mixed-case occurrences are `se_tableSocEstimation` /
`TEST_SE_GetTableSocEstimation`. The two repositories returned by `SOCE battery` are
`VarshiniPoreddy/SOCEstimation` ("Soc Estimation of Li-Po Battery") and `aeronautjohn/socestimator`.
📌 **So the acronym of the regulated quantity is a prefix of the name of the *adjacent, unregulated*
quantity, inside the very domain where you must search. There is no query shape that separates them —
`SOCE` in battery code means state of charge, every time.** ⛔ **Never report a `SOCE` count as a
measurement of this plane. Query the words (`"state of certified energy"`), never the acronym.**

🥇🥇 **`§190` · A FALSE NON-ZERO WITH A MECHANISM NOBODY HAS FILED, AND THE INVENTED-STRING CONTROL
WOULD HAVE *VALIDATED* IT.** `repo:stuartpittaway/diyBMSv4 SOCE` → **6 files**. All six are
`*/export/*-bom.html` — **generated KiCad bills of materials** — and the literal match is inside a
base64 blob: `rr13HYe8IUSOCEK4IsmJgd09`. 🟢 **I then proved the six are ONE fact: the identical
substring is present in `ModuleV450`, `ModuleV440` and `TemperaturePCB` BOMs — a single embedded asset
replicated by the generator.** ⚠️ **And the pase-37 control FAILS here: invented four-character strings
`SOCZ`, `ZOCE`, `QXZE`, `JQVE`, `BTWE` all return 0 in the same repository, so the invented-string floor
says "6 is signal". It is not.** 📌 **THE RULE: `search/code` counts FILES, and a generator turns one
accidental substring into N files. READ THE PATHS BEFORE THE COUNT — when every hit shares one generated
path pattern, the count is 1, whatever the number says.**

🥇🥇 **`§191` · SO THE INVENTED-STRING FLOOR IS NECESSARY AND NOT SUFFICIENT, AND THIS REFINES pase 37
`§180` RATHER THAN REPEATING IT.** `SOCE` = 1 015 against invented same-shape controls `ZOCE` 31,
`QOCE` 19, `XOCE` 69, `SOQE` 34, `SOCZ` 67, `KOCE` 333. **1 015 is 3× the highest control and ~15–30×
the typical one, so the floor classifies it as SIGNAL — and the true on-plane count is 0.** What killed
it was the other two instruments: **nine domain conjunctions** (`vehicle` 0, `automotive` 0, `BMS` 0,
`durability` 0, `state of health` 0, `electric vehicle` 0, `SOCR` 0) and **21 hits read by name**, of
which zero are on-plane. 📌 **The floor tests SHAPE. It cannot test DOMAIN, and an acronym that is a
PREFIX of real words inflates past any single-character substitution control.**

🥇🥇 **`§192` · THE POSITIVE CONTROL PER REPOSITORY SILENCED A THIRD OF MY SAMPLE, AND TWO CONTROLS
BEAT ONE.** Following pase 37's nomination (b) I ran a control token for **each** repository, and used
**two**: one derived from the name and one from the domain. **`microsoft/BatteryML` returns 0 for
`batteryml` AND 0 for `battery`; `NREL/BLAST-Lite` returns 0 for `blastlite` AND 0 for `battery`.**
Both are live (`git ls-remote` rc=0) and both are **unindexable by this token**, so their zeros are
**UNMEASURED, not empty**. My denominator fell from **6 to 4 measurable repositories by the control,
not by choice** — education's `§184` reproduced on a second industry, twice in one sample. 📌 **Use
TWO controls: a name can legitimately tokenise away (`BLAST-Lite` → `blast`,`lite`), but a domain word
as central as `battery` cannot. One control alone cannot tell "not indexed" from "name not a token".**

🔵 **`§199` — AND THE GAP IS NOMENCLATURE, NOT CAPABILITY.** `foxBMS/foxbms-2` already maintains
**both** a `se_tableSocEstimation` and a `se_tableSohEstimation`: the architecture for a second,
independent health monitor is in place. What is absent is the regulated *definition* — `certified` 0,
`SOCR` 0, `durability` 0, `Euro 7` 0, `GTR` 0, `1257` 0 across both state-estimation sources. **The
client does not need a new estimator. The client needs the estimator it has to emit the quantity the
type-approval authority asks for.**

### The agent / artefact tier on this plane, measured today

Liveness by `git ls-remote --exit-code` (invented control `gmilano/invented-control-p1081` → rc=128);
stars, size and `pushed_at` from `gh api -X GET search/repositories`; **every licence byte-read from
`raw.githubusercontent.com`** with its size and `sha256` prefix. "Regulated vocabulary" is the count of
`"state of certified energy"` / `SOCE` / `SOCR` inside the repository, reported **only** where that
repository's own positive controls returned non-zero.

| Repo | Licence (byte-read) | ★ / size / last push | Role on this plane | Regulated vocabulary |
|---|---|---|---|---|
| [foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2) | **BSD-3-Clause** (software) + CC-BY-4.0 (hw/docs), via a licence *index* — `1 185 B`, `0a8714c7c7eb` | 525★ / 22 874 KB / 2026-10-08 | the only automotive-grade open BMS firmware here; Fraunhofer IISB | **0** — 4 `SOCE` hits are all `SocEstimation` |
| [LibreSolar/bms-firmware](https://github.com/LibreSolar/bms-firmware) | **Apache-2.0** | 280★ / 6 275 KB / **2026-12-08** | Zephyr-based BMS firmware (bq769x0/bq769x2/ISL94202); the most recently pushed artefact on the plane | **0** (control `battery` = 21) |
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | BSD-style, `LICENSE.txt` `1 494 B`, `e32e218b9184` | — / — / live | physics-based degradation modelling; where a fade exponent would come from | **0**; `state of health` appears 9× and **only in notebooks/citations** |
| [TRI-AMDD/beep](https://github.com/TRI-AMDD/beep) | **Apache-2.0**, `10 777 B`, `b9f985489aac` ⚠️ `580 B` short of this KB's canonical `11 357 B` | — / — / live | battery cycling-data pipeline (Toyota Research) | **0** (control `beep` = 199) |
| [jepegit/cellpy](https://github.com/jepegit/cellpy) | **MIT**, `1 078 B`, `4fbc7ed118d3` — inside this KB's published MIT band `1 032–1 094 B` | — / — / live | cell-test data wrangling | **0** (control `cellpy` = 862) |
| [microsoft/BatteryML](https://github.com/microsoft/BatteryML) | **MIT**, `1 141 B`, `c2cfccb812fe` | — / — / live | ML on battery degradation (SOC/SOH/RUL) | **UNMEASURED** — both controls 0, repo not indexable |
| [NREL/BLAST-Lite](https://github.com/NREL/BLAST-Lite) | `1 521 B`, `89e665ed7949`, reads `Copyright (c) 2023, Alliance for Energy Innovation, LLC`; SPDX id **not** classified by me | — / — / live | battery lifetime / degradation model library | **UNMEASURED** — both controls 0, repo not indexable |
| [stuartpittaway/diyBMSv4](https://github.com/stuartpittaway/diyBMSv4) | ⛔ **CC Attribution-NonCommercial**, `1 431 B`, `3fc4ad60cf3a` — **not an open-source licence; unusable in a paid engagement** | **1 148★** / 177 638 KB / 2026-10-25 | the most-starred open BMS; DIY pack monitor | **0** — the 6 `SOCE` hits are one base64 blob × 6 generated BOMs (`§190`) |

⚠️ **`EN-NOID/ENNOID-BMS-Firmware` is named in the trade write-ups and returned `rc=128`** on
`git ls-remote` — the slug I was given does not resolve, so it is **not** in the table rather than in
it with a guess. 📌 **Eight rows, every URL probed live, two of them declared UNMEASURED rather than
zero. No row is a header, a placeholder or an example.**

## 🔊 New on 2026-12-11 (**twenty-ninth pass**, pase 39) — the **mandated minimum-sound (AVAS)** plane: the first plane in this KB where the regulated quantity **HAS a conforming open implementation** — and it conforms by **declining to meet the other jurisdiction's clause**

The duty: an electric or hybrid vehicle must *emit* a sound at low speed so pedestrians can hear
it. The regulated quantity is **not "a sound"** — it is a **sound-pressure level in named
one-third-octave bands at named vehicle speeds**, plus a **pitch that shifts with road speed**.
Instruments: **UN R138** + **Reg. (EU) 540/2014** Annex VIII as amended by **Del. Reg. (EU)
2019/839** (EMEA), **FMVSS No. 141 / 49 CFR 571.141** (North America), **AIS-173** (India, new M/N
EV models since **2026-10-01**), **GB/T 37153** (China). **Every deadline on this plane is in the
past.**

⚠️ **Verification method, pase 39.** Liveness by `git ls-remote --exit-code --symref`, **15/15
`rc=0`**, against two invented controls at **`rc=128`**. Metadata by
`gh api -X GET search/repositories -f q=repo:<slug>`, because **`gh api repos/{owner}/{repo}` is
refused by this session's GitHub scope while the `repo:` search qualifier is not** — a new channel,
filed as `§207`, and the reason every figure below is a search-API figure. Licences **byte-read**
from `raw.githubusercontent.com` across **six** candidate filenames, sizes and `sha256₁₂`
published. ⛔ **`curl -sI` remains unusable here — now the fifth industry to confirm it; the fleet
prompt still says `curl -sI` and still should be corrected.** Regulated vocabulary counted with a
**positive control token per repository**, and reported **only** where that control returned
non-zero.

### The agent tier — nine artefacts, and the ranking signal is absent rather than inverted

| Repo | Licence (byte-read) | ★ / size / last push | Role on this plane | Regulated vocabulary |
|---|---|---|---|---|
| [elecnix/ev-sound-synth](https://github.com/elecnix/ev-sound-synth) | **MIT**, `1 075 B`, `e16acc951fb7` | **0★** / 57 KB / **2026-12-04** | 🥇 the **only** artefact that implements *and re-measures* the regulated quantity: 13 bands 315–5000 Hz, four-band option at `400/800/1600/3150`, speed staircase, 3 dB step, reverse alert, 69 tests, pure `numpy` | **carries the FMVSS 141 tables in code** (`evsound/fmvss141.py`, `2 940 B`, `0a48ab66e8f1`) |
| [csteinmetz1/ev-sound-analysis](https://github.com/csteinmetz1/ev-sound-analysis) | ⛔ **NONE-OF-6** | 1★ / 884 KB / 2019-06-09 | the **compliance analyser** — the billable artefact itself | `FMVSS 141` in its description |
| [bkullukcu/SemanticAVAS](https://github.com/bkullukcu/SemanticAVAS) | **MIT + trailing scope note**, `1 212 B`, `5cb56f21d54c`; API says `NOASSERTION` (`§208`) | 0★ / 329 KB / **2026-12-10** | perceptual / semantic prediction for warning sounds | — |
| [muhammadfikri-dev/esp32-ev-avas-sound-synthesizer](https://github.com/muhammadfikri-dev/esp32-ev-avas-sound-synthesizer) | **MIT**, `1 071 B`, `7d8eb4898ac3` | 0★ / 14 KB / 2026-09-01 | ESP32 AVAS synthesiser, declared production firmware; **the only APAC-origin permissive artefact** | — |
| [AKNIN2001/FIAMM-AVAS---GEN2-S32K144-Project](https://github.com/AKNIN2001/FIAMM-AVAS---GEN2-S32K144-Project) | ⛔ **NONE-OF-6** | 0★ / **24 521 KB** / 2025-09-12 | the only **automotive-grade** unit: a supplier GEN2 AVAS on an **NXP S32K144** | — |
| [adamlauming/AVAS](https://github.com/adamlauming/AVAS) | ⛔ **NONE-OF-6** | **3★** / 17 705 KB / 2021-03-11 | the plane's **entire star ceiling**, at three stars | — |
| [toneauaudio/AURAS](https://github.com/toneauaudio/AURAS) | ⛔ **NONE-OF-6** | 1★ / **7 KB** / 2024-02-02 | declared AVAS prototype; 7 KB is the whole repo | — |
| [ebok0292-code/Emoto-speed](https://github.com/ebok0292-code/Emoto-speed) | ⛔ **NONE-OF-6** | 1★ / 208 KB / 2026-04-26 | AVAS for electric **bikes** — **L-category, outside M/N scope** of every instrument here | — |
| [zzj198998/VehicleHailer-Android](https://github.com/zzj198998/VehicleHailer-Android) | ⛔ **NONE-OF-6** | 0★ / 11 561 KB / 2026-05-15 | 🔵 repurposes the **mandated** AVAS speaker as an outdoor **PA system** (`§220`) | — |

📌 **Nine rows, nine URLs probed live. Three MIT, six with no licence file at any of six names. No
row is a header, a placeholder or an example.**

🔴🔴 **`§219` — THE UNLICENSED SIX CONTAIN EXACTLY THE TWO ARTEFACTS A PROPOSAL WOULD WANT.** The
FMVSS-141 **compliance analyser** and the only **automotive-grade** unit (a real supplier's GEN2 on
an NXP S32K144) are both `NONE-OF-6`. 📌 **The probe cannot by itself distinguish "no licence file"
from "repository does not exist" — my invented control also returned `NONE-OF-6` — so the
discrimination comes from the *independent* `git ls-remote` result, `rc=0` for all nine. Pase 38's
`§199` demanded exactly that pairing and it is what makes these six absences publishable.**

🔴 **`§218` — STAR RANK HAS NO DISCRIMINATING POWER HERE, AND THAT IS A THIRD FAILURE MODE.** Pase
31 found a plane whose tier was *absent*; pase 38 found one where star rank ran *opposite* to
usability. This one is **flat**: the maximum is **3★**, the conforming implementation has **0★**,
and there is no ordering to exploit. 📌 **Sort by licence, then by push date, and on this plane do
not sort by stars at all.**

🥇 **`§220` — THE REGULATED ACTUATOR HAS AN UNREGULATED SECOND USE, AND THERE IS OPEN CODE FOR
IT.** `VehicleHailer-Android` (11 561 KB, pushed 2026-05-15) drives the **AVAS loudspeaker** to
broadcast arbitrary voice outside the vehicle. 📌 **Every instrument on this plane regulates what
the AVAS must emit and none of them regulates what else may be emitted through the same
transducer. R138's requirement that the alert be continuous and not confusable is the clause this
would reach, and no source found addresses it. The first plane in this KB where the compliance risk
is a THIRD-PARTY APP rather than the OEM's own design.**

## 🚶 New on 2026-12-24 (**forty-fifth pass**, pase 55) — the **mandated pedestrian impact-protection** plane: the regulated quantity returns **ZERO** on every one of its six designations, the one real agent on the plane is **MIT at 2★**, and the word "pedestrian" in open source means **detection, never protection**

**The duty:** a vehicle's frontal structure must limit injury to a struck pedestrian. The regulated
quantity is **HIC (head injury criterion) measured at a grid of test points on the bonnet, fenders
and windscreen frame**, plus legform and pelvis criteria on the bumper and grille. Instruments:
**UN R127 04-series** (EMEA, via **Regulation (EU) 2025/460**), **UN GTR No. 9** (the global
technical regulation), **FMVSS No. 228** (North America — **proposed, not final**),
**GB 24550-2024** (China — **mandatory, in force**), **AIS-100** (India — phased).

**Test parameters** ⚠️ *(secondary — a design-calculator and a compliance guide; `unece.org` is
refused by this session's network policy, so no clause was byte-read):* headform fired at
**9.7 m/s (35 km/h)**; **3.5 kg child headform at 50°**, **4.5 kg adult headform at 65°** to the
horizontal; injury judged on **HIC15**.

### 🥇 `§660` — THE PLANE'S OWN ACRONYM IS UNSEARCHABLE IN ITS OWN DOMAIN, AND THIS IS A NEW NOISE MECHANISM

`HIC` returns **3,962** case-insensitive matches in this KB's eight canonical files and only **16**
word-bounded ones. The 3,946 phantoms are **`vehicle` (1,790)**, **`which` (1,437)** and
**`vehicles` (555)**. 📌 **The regulated quantity's acronym is a substring of the single most common
noun in an automotive corpus — so the token is unsearchable in automotive *because* the corpus is
automotive.** Filed as mechanism **SUBSTRING-OF-THE-DOMAIN-NOUN** (`#413`), the **sixth** in this
KB's census and the first whose collision is generated by the subject matter rather than by English.
🔵 It reproduces on GitHub too: of 4 rows for `head injury criterion HIC`, one is an **emergency-room
RLC circuit design** project and one is **neuronal concussion modelling** — 2 of 4 off-function.

### The agent tier: one real member, found only under a workflow noun

| Agent | Repo | Licence (byte-read) | Bytes / `sha256_12` | ★ | Pushed | What it is |
|---|---|---|---|---|---|---|
| **SafetyAgent / Crash-Analyst** | [`ManojMalavkar/Crash-Analyst_mAgent`](https://github.com/ManojMalavkar/Crash-Analyst_mAgent) | **MIT** (grant phrase ×1) | 1,070 B / `4264f4ab5a4c` | 2 | 2026-09-14 | **multi-agent** CAE safety platform: ANSA pre-processing → LS-DYNA solve → META post-processing → HPC orchestration. Named sub-agents (`ANSAApiAgent`, `PyDynaAgent`, `ModelCheckAgent`, `HPCOrchestrator`) |
| **Solver→physics-ML bridge** | [`HoussemMouradi/OpenRadioss2PhysicsNeMo`](https://github.com/HoussemMouradi/OpenRadioss2PhysicsNeMo) | **MIT** | 1,072 B / `e5f773453034` | 28 | **2026-12-22** | generates bumper-beam crash runs with **OpenCourant** and trains the **NVIDIA PhysicsNeMo** crash example on them; ships a **131-run** pre-generated dataset on Hugging Face |
| **Injury arithmetic** | [`vsk1729/crashmetrics`](https://github.com/vsk1729/crashmetrics) | **MIT** | 1,082 B / `170531d4de44` | 5 | 2026-11-30 | **Euro NCAP *and* Bharat NCAP** scores, dummy injury criteria (HIC, Nij, BrIC), LS-DYNA output readers. *(Already held by this KB from the occupant plane — re-verified, not newly found.)* |

**Three rows, and they are three real repositories.** 📌 **Only `Crash-Analyst_mAgent` is an agent in
the architectural sense**; the other two are a bridge and a library, and they are listed because the
agent tier is too thin to read alone. 🔴 **None of the three is pedestrian-specific. The pedestrian
*duty* has no agent at all.**

### 🥇 `§661` — "PEDESTRIAN" IN OPEN SOURCE MEANS DETECTION, AND THE RATIO IS 3,532 : 0

Measured via `gh api -X GET search/repositories`, row counts as returned:

| Query | Rows | On-function |
|---|---|---|
| `pedestrian detection` | **3,532** | the sensing plane — huge, and already held by this KB (`R159`, AEB) |
| `pedestrian protection homologation` | **0** | — |
| `pedestrian headform` | **0** | — |
| `headform HIC bonnet` | **0** | — |
| `UN R127` | **0** | — |
| `ECE R127` | **0** | — |
| `GTR 9 pedestrian` | **0** | — |
| `GB 24550` | **0** | — |
| `AIS-100 pedestrian` | **0** | — |
| `FMVSS 108 pedestrian` | **0** | — |
| `headform impact` | **1** | **0 of 1** — a **helmet** IMU reconstruction project, not a vehicle |

📌 **Six regulatory designations, six zeros.** This KB's standing law is that *the regulation's own
designation is the highest-precision token* (`pase 54`). **On this plane precision buys a clean zero
rather than a clean hit — and that is still the right instrument, because the zero is now a
MEASUREMENT instead of an impression.** 🔑 **The commercial reading is the inverse of the count:
open source has poured 3,532 repositories into *seeing* the pedestrian and zero into *surviving the
impact with* one. The first is a solved, commoditised sensing problem; the second is an unserved
compliance problem on four continents.**

### 🥇 `§662` — THE HUMAN BODY MODEL IS NEVER PERMISSIVE (`55-P5` confirmed)

`THUMS human body model` → **0**. `GHBMC` → **0**. `open human body model finite element` → **0**.
The only openly licensed family is academic: **VIVA+** (Chalmers). Its one GitHub deployment,
[`LegenDaVinci/vivaplus-50m-cockpit-frontal`](https://github.com/LegenDaVinci/vivaplus-50m-cockpit-frontal)
(0★, pushed **2026-12-20**, 23,866 KB), **is reported `Apache-2.0` by the GitHub API and ships an
`LGPL-3.0` model** — root `LICENSE` 11,357 B `sha256_12 c71d239df917` covers *only work added in
this repo*, while `vivaplus/LICENSE.md` is 7,651 B `sha256_12 da7eabb7bafd` with
"GNU LESSER GENERAL PUBLIC" ×6. ⇒ **the arithmetic above the model can be MIT; the model itself
cannot.** See `§659` for why the API badge is structurally untrustworthy here.

## 🔔 New on 2026-12-24 (**forty-sixth pass**, pase 56) — the **mandated seat-belt reminder (SBR)** plane: the regulated quantity is **not absent, it is PEDAGOGY** — six real implementations of the duty, every one of them 0★ coursework, while the plane's abundant tier declares **MIT over an AGPL-3.0 runtime**

> Plane virgin at open (`d969969`) by whole-word control grep over the eight canonical files:
> `seat belt` **0** · `SBR` **0** · `belt reminder` **0** · `buckle` **0** · `R16` **0** ·
> `FMVSS 208` **0** · `GB 14166` **0** · `AIS-145` **0** · `IsBelted` **0**, against controls
> `odometer` **149** / `eCall` **136** / `EDR` **136**.
> Sealed predictions: `compose/predictions_pase56.md` (9 244 B, `sha256-12 0a43a67eb39a`, commit
> `1e12fef`, pushed **before the first search**).
> Instrument: `compose/code/p1153-dependency-gate/` (10 assertions, PASS).

### 🥇🥇🥇 `§664` — THE REGULATED QUANTITY RETURNS **SIX**, NOT ZERO, AND ALL SIX ARE CLASSROOM EXERCISES

Twenty-three consecutive passes of this KB have opened by finding the regulated quantity empty. This
pass predicted the twenty-fourth (`56-P1`) **and declared in the sealed envelope that landing it would
be worth nothing**. It half-landed, and the half that failed is the finding.

**By DESIGNATION the quantity is empty, exactly as predicted** — measured with
`gh api -X GET search/repositories`, which works in this session (`§667`):

| Query | Rows |
|---|---|
| `"FMVSS 208"` | **0** |
| `"UNECE R16"` | **0** |
| `"GB 14166"` | **0** |
| `"SBR" automotive` | **0** |

**By FUNCTION NAME it is not empty — it returns six**, and that is a state this KB has never recorded:

| Query | Rows |
|---|---|
| `"seat belt reminder"` | **6** |
| `"seatbelt reminder"` | 3 |
| `"seat belt warning"` | 23 |
| `"belt minder"` | 1 |

Every one of the six is **0★**. Four are **AUTOSAR / STM32 teaching artefacts** — a university software
component, an STM32 board exercise, and two repositories (`MemoHernandez20/AEP_PSS_ACU` and
`robertopalos/ACU_AEP-PSS`) that are **the same ACU AEP course project under two owners**. 🔑 **This is
the first plane in this KB where the duty's own implementation EXISTS and is a classroom exercise.** The
previous twenty-three passes recorded "nobody built it"; this one records **"it is only ever built by
people learning to build it"**, which is a different market and a different risk. A studio does not
inherit a maintained component here — it inherits a teaching pattern that is known-good as pedagogy and
unvalidated as product.

### The agent / artefact tier on this plane, measured today

All rows: liveness `git ls-remote` **rc=0**, default branch **resolved** with `--symref` (never guessed),
licence **byte-read** from `raw.githubusercontent.com`, grant adjudicated from **operative text**.
Stars via the `search/repositories` workaround of `§667`.

| Repo | ★ | Declared grant | Bytes | Branch | Verdict | What it actually is |
|---|---|---|---|---|---|---|
| [commaai/openpilot](https://github.com/commaai/openpilot) | 66 716 | **MIT** | 1 059 | `master` | CLEAN | The ADAS platform. Carries no SBR duty, but is the only live in-cabin stack at scale |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | 455 | **MPL-2.0** | 16 725 | `master` | CLEAN | **Holds the duty's entire input vector** — see `§665` |
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | 86 | **Apache-2.0** | 11 357 | `main` | CLEAN | The VSS runtime. The permissive place to put the timing logic |
| [sankethsj/seatbelt-detection](https://github.com/sankethsj/seatbelt-detection) | 16 | MIT | 1 069 | `master` | 🔴 **GRANT_ON_WRONG_ARTEFACT** | YOLOv5 belt detector; imports `ultralytics` **and** `yolov5` |
| [granthgg/Distracted-Drowsy-Driver-Detection](https://github.com/granthgg/Distracted-Drowsy-Driver-Detection) | 10 | MIT | 1 070 | `main` | 🔴 **GRANT_ON_WRONG_ARTEFACT** | In-cabin driver-state app incl. belt state |
| [aditii27/seatbelt-detection-using-yolov11](https://github.com/aditii27/seatbelt-detection-using-yolov11) | 3 | MIT | 1 067 | `main` | 🔴 **GRANT_ON_WRONG_ARTEFACT** | Web app over YOLOv11 |
| [RohithYB-JR/Seat_belt_detection](https://github.com/RohithYB-JR/Seat_belt_detection) | 1 | MIT | 1 067 | `main` | 🔴 **GRANT_ON_WRONG_ARTEFACT** | Modular OpenCV + YOLO11 detector |
| [tahir48/Seat-Belt-Fastness-Detection-Using-Yolov5-on-In-Cabin-Images](https://github.com/tahir48/Seat-Belt-Fastness-Detection-Using-Yolov5-on-In-Cabin-Images) | 7 | **UNRESOLVED** | 0 | **`development`** | UNRESOLVED | The only repo framed as *in-cabin* by name. **No LICENSE on any branch** |
| [maimpilly/Virtual-AUTOSAR-Software-Component](https://github.com/maimpilly/Virtual-AUTOSAR-Software-Component) | 0 | **MIT** | 1 082 | `main` | CLEAN | **The duty itself, as an AUTOSAR SWC.** Pedagogy, and the cleanest grant on the plane |
| [Jashan-ux/Seat-belt-reminder-system](https://github.com/Jashan-ux/Seat-belt-reminder-system) | 0 | **MIT** | 1 069 | `main` | CLEAN | The duty itself, simplified. Pedagogy |
| [robertopalos/ACU_AEP-PSS](https://github.com/robertopalos/ACU_AEP-PSS) | 0 | GPL-2.0 | 18 047 | `master` | CLEAN | SBR software-component **requirements**, course project |
| [vinayagamoorthy05/STM32-Automotive-Seat-Belt-Reminder](https://github.com/vinayagamoorthy05/STM32-Automotive-Seat-Belt-Reminder) | 0 | **UNRESOLVED** | 0 | `main` | UNRESOLVED | STM32 board exercise |
| [buiTannn/SeatBelt_AUTOSAR](https://github.com/buiTannn/SeatBelt_AUTOSAR) | 4 | **UNRESOLVED** | 0 | `main` | UNRESOLVED | Simulink + AUTOSAR Blockset model |

**13 rows, 13 live.** A fourteenth slug (`gmilano/this-slug-cannot-exist-p1153`) was probed as a
**negative control and came back DEAD**, which is how the liveness channel is shown to discriminate at
all (`§667`).

### 🥇🥇🥇 `§665` — THE DUTY'S **ENTIRE INPUT VECTOR** IS ALREADY STANDARDISED, AND THE ONLY MISSING PIECE IS THE CLOCK

Sealed prediction `56-P5` said COVESA's Vehicle Signal Specification would contain a per-seat belt
signal. **Confirmed, byte-read from `spec/Cabin/Seat.vspec` on `master`** (11 590 B; `main` 404s, so the
branch was resolved and not guessed):

```yaml
OccupancyStatus:
  datatype: string
  type: sensor
  allowed: ["UNKNOWN", "OCCUPIED", "EMPTY"]
  description: Occupancy status of the seat.

IsBelted:
  datatype: boolean
  type: sensor
  description: Is the belt engaged.
```

The duty is **exactly** `OccupancyStatus == OCCUPIED ∧ ¬IsBelted ⇒ escalating warning`. Both operands
are standardised, per seat, in an open specification — and `Seat.vspec` is instantiated per row and
position, so the all-seats scope that UN R16, GB 14166-2024 and FMVSS 208 each demand is already
addressed by the data model.

🔑 **What is absent is the one thing the regulation is actually about: TIME.** `grep -icE
'chime|warning|duration|second|audible|reminder'` over `Seat.vspec` returns **0**. The standard holds the
*state*; the duty is a *function of state over time* — first-stage visual, escalation to audible after a
threshold, minimum duration, suppression rules. **That gap is the deliverable, and it is small.**

🔴 **`56-P5` is confirmed on the signal and REFUTED on the licence.** The envelope predicted
**Apache-2.0**. VSS is **MPL-2.0** — byte-read, 16 725 B, `sha256-12 1f256ecad192`, header
`Mozilla Public License Version 2.0`. MPL-2.0 is **file-level copyleft**, not permissive. It is workable
(obligations attach only to modified VSS files, and a studio adding a timing layer alongside modifies
none of them), but **this KB's stated MIT/Apache/BSD filter would have excluded the single most useful
artefact on the plane.** The filter is the error, not the licence.

⚠️ **`OccupancyStatus` admits `UNKNOWN`, and no regulation on this plane says what to do with it.** The
open data model is honest about an indeterminate precondition; R16, FMVSS 208 and GB 14166 are written as
though occupancy were decidable. Every implementation must therefore pick a default — warn or stay
silent — and **that choice is unregulated and liability-bearing.** Named here because it is the first
question a client will ask and no instrument answers it.

### 🥇🥇 `§666` — THE ABUNDANT TIER DECLARES **MIT** AND RUNS ON **AGPL-3.0**, AND EVERY LICENCE FIELD IN THIS FLEET REPORTS IT AS PERMISSIVE

Sealed prediction `56-P3` said the popular detectors would **carry** AGPL-3.0. **Refuted in that form —
and the truth is worse.** They declare **MIT**, from the canonical template, at **1 067–1 070 B**. And
they import `ultralytics`, which is **AGPL-3.0 at 34 523 B** (`sha256-12 0d96a4ff68ad`, header
`GNU AFFERO GENERAL PUBLIC LICENSE`).

**Four of the plane's vision repositories are in this state**, measured by
`compose/code/p1153-dependency-gate/` from declared manifests. The declared grant covers the **wrapper**;
the obligation lives in the **model**. A studio reading the licence field — in this KB, on GitHub, or in
any SBOM that trusts the repository's own declaration — sees MIT and ships an AGPL-3.0 network service.

🔑 **This is a new gate type for this KB: the grant is on the WRONG ARTEFACT.** Every prior grant gate
here adjudicates a licence *document*. `p1088-grant-gate` reads that document correctly and still returns
MIT for all four, because the document **is** MIT. The defect is not in the text, the reading, or the
channel — it is in **which object the text governs**.

⚠️ **Declared floor, not census:** the gate reads declared manifests only. A vendored weight file, a
README `pip install`, or a notebook `!pip` line is invisible to it. **Four is a lower bound.**

### 🥇🥇 `§667` — THE FLEET'S TWO CONTRADICTORY CLAIMS ABOUT GITHUB METADATA ARE **BOTH TRUE**, AND THE GAP IS CLOSED

`education`'s `G111-1` closed its pass declaring the GitHub metadata channel shut, so **no star count in
that KB is confirmed**. `pase 55` of *this* KB claimed it re-measured row counts with
`gh api -X GET search/repositories`. The envelope (§3) recorded that these cannot both hold in general
and committed to testing it. **Measured, and the resolution is clean — they are different endpoints:**

| Call | Result |
|---|---|
| `gh api repos/commaai/openpilot` | 🔴 **HTTP 403** — "GitHub access to this repository is not enabled for this session" |
| `gh api -X GET search/repositories -f q='openpilot'` | 🟢 **200**, `total_count` = 1 550 |
| `gh api -X GET search/repositories -f q='repo:commaai/openpilot'` | 🟢 **200** — `stargazers_count` **66 714**, `license.spdx_id` `MIT`, `pushed_at` `2026-12-24` |

🔑 **`q=repo:<owner>/<name>` recovers through the OPEN endpoint exactly the per-repository metadata the
CLOSED endpoint denies.** `G111-1` is **closed with a workaround**, for the whole fleet, and every ★
figure in this pass was obtained that way.

🔴 **But it is not a liveness test, and this is where `education`'s `G111-3` bites.** The same query on
the invented control slug returns **HTTP 422 Validation Failed** — *"the resources do not exist **or you
do not have permission to view them**"*. **422 conflates "absent" with "forbidden"**, so it can never
establish absence. **Liveness stays with `git ls-remote`.**

### 🔴 `§668` — THE VERIFIER THE STANDING BRIEF MANDATES IS STILL A CONSTANT FUNCTION, NOW REPLICATED OUTSIDE THE KB THAT FOUND IT

The permanent brief orders *"Verify every URL before writing it (`curl -sI`). A 404 is not a finding."*
`education`'s `111-L1` found that instrument has **zero discriminating power**. **Re-run here on an
automotive pair, because a law asserted once in another KB is a hypothesis in this one:**

| Target | `curl -sI` response |
|---|---|
| `github.com/commaai/openpilot` (**live, 66 716★**) | `HTTP/1.1 200 Connection Established` → `HTTP/1.1 403 Forbidden`, `Content-Length: 843` |
| `github.com/gmilano/this-slug-cannot-exist-p1153` (**invented**) | `HTTP/1.1 200 Connection Established` → `HTTP/1.1 403 Forbidden`, `Content-Length: 843` |

**Byte-identical, down to the content length.** The same pair under `git ls-remote`: **`rc=0`** and
**`rc=128`**. 📌 **Second industry to measure it, first replication outside `education`. Any pass that
obeys the brief literally believes it verified and did not.** The instrument of record in this KB remains
`git ls-remote`.
