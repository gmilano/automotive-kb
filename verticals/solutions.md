---
industry: automotive
region: Global
updated: 2026-12-24
---

# 🏭 Vertical platforms — Automotive

> Real, running open-source systems that can be customised with an AI layer on top.
> Model: start from something that already works, add the agentic layer above it.
> **Verified 2026-11-21:** licences **byte-read** from `raw.githubusercontent.com` (HTTP 200), liveness
> via `git ls-remote`, stars/push dates via `gh api -X GET search/repositories`.
>
> *Superseded note —* verified 2026-11-13 (`curl -sI` on `github.com` and `api.github.com` both return **HTTP 403** through
> this session's proxy, re-tested today, so licences and stars are read from the rendered repository page;
> 🆕 = new this pass, 🔄 = licence/stars re-read today, ⏸ = carried forward and labelled).

## 💡 New on 2026-12-23 (forty-fourth pass, pase 54 / `p1151`) — the **forward-lighting / ADB conformance** category: **the platform tier is empty, and this time the emptiness was measured five ways**

> **Five platform queries, five zeros.** `headlamp aim test lane equipment` = **0**;
> `goniophotometer control software platform` = **0**; `lighting type approval management system` = **0**;
> `beam pattern test bench automotive` = **0**; `photometric laboratory LIMS lighting` = **0**.
> **`total_count: 0` on all five** — not "nothing relevant in the head rows", but **no repositories at
> all**. The envelope predicted four queries; five were run and all five returned the same.

### 🔴 The category the duty creates has no open member, and the commercial tier is named

The buyers on this plane — type-approval labs, OEM lighting departments, periodic-inspection lanes — are
served entirely by **proprietary** products: **Radiant Vision Systems PM-HL** (headlamp evaluation on a
ProMetric imaging photometer), **Radiant HT**, and **STS** goniophotometer software sold by
subscription. 📌 **This is the inspection-lane finding of `pase 23` recurring one layer up:** that pass
recorded "no roller brake tester, headlamp aim or emissions bench interface" among inspection equipment,
and **three passes of lighting-specific querying have now confirmed the headlamp-aim half of it
directly.** It is a **recurrence, not a new gate type.**

### What to start from instead — and on this plane the list is genuinely short but NOT empty

🟢 **`swiftugandan/cutline` (Apache-2.0) is the closest thing to a platform that exists**, and it is the
only artefact found anywhere that pairs a beam with an instrument: it ray-traces projector and reflector
optics, checks against **UN R149**, reads **IES / EULUMDAT**, checks mounting against **UN R48 and
FMVSS 108**, and exports a **candela table**. ⚠️ **Three honest caveats, all measured:**
1. **0 stars, created 2026-10-08, pushed 2026-10-22** — **2.5 months old.** There is no adoption signal
   to lean on, and this KB's standing finding applies: **on regulated planes the ranking signal is
   absent rather than inverted.**
2. **Solo-author portfolio project.** The same owner holds **45 repositories**, including
   `linefocus` (solar-collector ray tracing), `powerstudio` (IEC load flow) and `bricklab` — a family of
   browser-based engineering tools by one author. **Bus factor 1**, and that belongs in a risk register.
3. ⛔ **Its conformance claim is UNVERIFIED by this pass.** The code was not executed (27th consecutive
   pass); the UN R149 check was read from its README, not reproduced.

🟢 **Below it, Layer BA is genuinely usable**: `richard-viney/iesna` (MIT, TypeScript) to parse and
sample, `sammorrell/lidrs` (MIT, Rust) to span IES and EULUMDAT, `jvbelenky/photompy` (MIT) to **write**
a distribution back out. ⛔ **Do not reach for `holg/eulumdat-rs` (29★, the most adopted) in a client
deliverable: it is AGPL-3.0.** On this plane **the most-adopted base and the licensable base are
different repositories** — the layer's defining commercial fact.

### 🔵 The honest sales line for this tier

The client is not buying optics — their lamp supplier already has a tuned beam and the standards bodies
have already fixed the numbers. **They are buying the evidence that one beam clears the tables of every
jurisdiction they ship into**, and the awkward part is that **the jurisdictions do not agree even
inside the United States**: FMVSS 108 defines an ADB headlamp by reference to **SAE J3069**, yet NHTSA
**declined J3069's 125 % lower-beam tolerance allowance** and adopted glare limits that differ from
J3069's own (`§645`). **That gap — one beam, two conformance arguments — is a test harness and a
document, not a research project** (`P683`, `P684`).

## 👶 New on 2026-12-23 (forty-third pass, pase 53 / `p1150`) — the **child restraint conformance** category: the platform tier is a **NINTH failure mode, and it is the first in which the duty's holder is a PRIVATE HOUSEHOLD** — so there is no enterprise to sell a platform to, and that is a property of the duty rather than of the software

### 🥇🥇 `§632` — THE NINTH FAILURE MODE, NAMED

The eight modes this KB has catalogued are: no platform exists · platform exists but models the wrong
vehicle class · platform is an institution, not software · platform belongs to the regulator of another
continent · the gated asset is an identity · the artefact is compelled by law and unreadable by licence ·
the duty binds a party open source can never be · the duty is technology-neutral so the deliverable is a
decision. **This plane adds the ninth: THE DUTY'S HOLDER IS NOT AN ORGANISATION.**

| Instrument | Region | Who the duty binds | Is there an enterprise buyer? |
| --- | --- | --- | --- |
| UN R129 (i-Size) | EMEA | the **seat manufacturer**, at type approval | yes — but ~12 firms worldwide |
| FMVSS No. 213 / 213a | North America | the **seat manufacturer**, by self-certification | yes — same ~12 firms |
| GB 27887-2024 | APAC | the **seat manufacturer**, via CCC | yes — plus the CCC test houses |
| CONTRAN Res. 819/2021 + CTB Art. 64 | LATAM | 🔴 **the DRIVER** | 🔴 **no** |

🔴 **Platform tier measured: zero.** `child restraint approval type` **0** · `Euro NCAP child occupant
protection` **0** · `ISOFIX anchorage vehicle` **0** · `child restraint system` **0**. **There is no
open-source system whose domain object is a child restraint approval, and this pass states plainly that
it does not expect one to appear**, because three of the four instruments have a combined addressable
market of roughly a dozen manufacturers and the fourth addresses households.
⇒ **`P1150-6` CONFIRMED.**

### 🟡 What a studio actually sells here, by region — and three of the four are NOT a platform sale

- **North America.** 🔴 **The deadline already passed: FMVSS No. 213a's compliance date was
  2026-12-05, eighteen days before this pass**, set by the final rule published in the *Federal
  Register* on **2026-09-09** (docket **NHTSA-2025-0046**, RIN **2127-AM62**, effective 2026-10-09),
  which moved it from 2025-06-30 to align with FMVSS No. 213b. **The sale is retrospective
  evidence-assembly, not readiness work** — plus the same rule removed the **CRABI-12MO** dummy from
  forward-facing tests and exempted school-bus restraints from side-impact requirements subject to
  labelling, so every existing test matrix needs re-indexing. *Secondary reporting says the date was
  reached; the Federal Register notice is the authority and is cited above.*
- **EMEA.** The sale is **R44 inventory and fleet exposure**, not R129 conformance. R44 seats have not
  been type-approved since **2021-09-01** and could not be sold in the EU after **2024-09-01**, but
  **existing seats remain legal to use for their service life, and no use-ban date exists.** 🔴 A
  manufacturer source records that an end date for R44 **booster** use *"is being discussed by
  regulators, but is yet to be finalized"* ⇒ **the deliverable is a watching brief with a trigger, not
  a migration.** ⚠️ UNECE's own FAQ states R129 *does not replace* R44 — a point that predates the 2024
  sales cutoff and is routinely quoted as if current.
- **APAC.** The sale is a **certificate-transition calendar**. **GB 27887-2024** was issued
  2024-09-29, took effect **2025-07-01** and abolished GB 27887-2011 on the same day; the CCC rules
  **CCAP-C22-03:2025** took effect 2025-05-01, with old certificates convertible until
  **2026-07-01** (non-built-in) and **2027-07-01** (built-in). 🔴 **The 2026-07-01 gate has already
  passed.** A **new** standard, **GB/T 47246-2026** (*机动车儿童乘员用约束系统电子功能技术规范*,
  electronic-function specification for CRS), is listed on the national platform — **recommended
  (`GB/T`), not mandatory**, and **its scope was not verified this pass**: declared as a lead, not as a
  finding.
- **LATAM.** 🔴 **Not a compliance sale at all.** The duty binds the driver under **CTB Art. 64** and
  **Res. 819/2021** (children under 10 and under 1.45 m), enforced as an *infração gravíssima* under
  **Art. 168**. **There is no corporate obligor**, so the honest product is **public-sector or insurer
  education and enforcement analytics**, and saying so is the deliverable.

### 🔵 The honest sales line for this tier

> *"On child restraints there is no platform to customise and we do not expect one — three of the four
> instruments bind about a dozen manufacturers worldwide and the fourth binds parents. What we can
> build is the evidence layer: injury-criterion computation on open code (`crashmetrics`, MIT), and a
> jurisdiction-parameterised test matrix. For North America that work is already retrospective; the
> 213a date was 5 December 2026."*

## 🪞 New on 2026-12-23 (forty-second pass, pase 52 / `p1149`) — the **indirect-vision conformance** category: the platform tier is a **RECURRENCE of the fourth failure mode (no platform at all)** — and this pass can finally say *why* that mode recurs, because the duty's grammar predicts it

**The category.** A buyer on this plane is an OEM, a bus or truck operator, or a Tier-1 mirror/camera
supplier who must show that a camera monitor system clears the table of the jurisdiction it ships into:
**UN R46** (EMEA), **FMVSS No. 111** (North America), **GB 15084-2022** (APAC), **CONTRAN 759/2018** (LATAM).

### 🔴 The platform tier, and `P1149-9` holds

**There is no platform.** Not a thin one, not a foreign one, not a regulator's one — **none**, on any of the
four instruments. `ECE R46 mirror` **0** · `ISO 16505` **0** · `GB 15084` **0** · `CMS mirror replacement
truck` **0** · `retrovisor camera` **0**. 📌 **`P1149-9` predicted a RECURRENCE rather than a ninth new
failure mode, and that is what this is:** the **fourth** mode, first recorded at `pase 39` on the AVAS
plane — *"there is no platform at all, and the plane's whole population would fit in one repository"*.
**Eight modes stands. No ninth.**

🥇🥇 **What is new is not the mode, it is the EXPLANATION — and `pase 39` could not have had it.** `pase 39`
recorded the empty tier as a fact about a small plane. **This pass has four instruments side by side and
the emptiness tracks their GRAMMAR, not their size:**

| Instrument | Duty's grammatical form | Platform | On-function repos |
| --- | --- | --- | --- |
| FMVSS No. 111 | 🔢 a **scalar** (2.0 s, 10 ft × 20 ft) | 🔴 none | 🟢 **1** |
| UN R46 | ⚖️ an **equivalence** to a mirror class | 🔴 none | 🔴 **0** |
| GB 15084-2022 | 🧱 a **device class** (I–VI) | 🔴 none | 🔴 **0** |
| CONTRAN 759/2018 | 🎛️ a **technology-neutral function** | 🔴 none | 🔴 **0** |

📌 **A platform needs a stable thing to be a platform FOR.** A scalar gives you one (a timer, a budget, a
gate) and it got a repository within nine days of someone caring. An *equivalence to a mirror class* gives
you a geometry problem whose answer changes with every vehicle; a *device class* gives you a test house; a
*technology-neutral function* gives you a choice between a camera and a beeper. **None of those three is a
product boundary, which is why none of them has a platform.** 🥇 **This is the first time in this KB that an
empty platform tier has been explained by a property of the LAW rather than by the size of the market.**

### 🟡 What a studio actually sells here, by region — and one of the four is NOT a compliance sale

- **North America** — 🟢 **The only region where the sale is a GATE.** `kinnuworks/backing-event`
  (**Apache-2.0**, 0★) already blocks a build whose rear camera misses **2.0 s** and names the start-up line
  that did it. **The deliverable is that gate wired into a real head unit and a real bench, with the QEMU
  caveat removed** — its own README says the numbers come from software emulation, so replacing the target
  *is* the engagement. **Price it as integration plus evidence, not as research.**
- **EMEA** — 🔵 **The sale is GEOMETRY AND A DOCUMENT.** R46 asks that the CMS field of vision be *at least
  equivalent* to the mirror class it replaces (Class I/III on cars, II/IV on commercial vehicles), and
  **ISO 16505 — which carries the performance and test procedure — returns zero repositories and is priced
  in CHF behind a host this session cannot reach.** The buyable artefact is a **field-of-view equivalence
  pack**: camera model (start from `eowjd0512/fisheye-calib-adapter`, **MIT**, 186★, copyright held by a
  real ADAS supplier), the ocular-point geometry, the test targets, and the argument. ⚠️ **Quote the
  standard's purchase as a line item; this pass could not price it (`G1149-4`).**
- **APAC** — 🔵 **The sale is a TEST MATRIX against a device class.** GB 15084-2022 has been in force since
  **2023-07-01** and tests Classes **I–VI** on resolution, contrast, distortion and sharpness. **Zero open
  artefacts on GitHub** — and ⛔ **Gitee was not censused**, so that zero is a GitHub zero. **The honest
  pitch is a conformance matrix plus a bench, built with a Chinese test house, not a software product.**
- **LATAM** — 🔴 **AND HERE THE HONEST ANSWER IS THAT THERE MAY BE NO VISION WORK AT ALL.** CONTRAN
  **759/2018** requires a rear **detection or monitoring** system — mandatory for new projects since
  **January 2025** and for all covered new cars from **1 January 2027** — and **a rear sensor with an
  audible alert satisfies it**. 📌 **A studio that walks into a Brazilian engagement selling camera
  conformance is selling against a duty its client can discharge with a parking sensor.** 🥇 **The
  sellable thing in LATAM is the DECISION: which of the two routes the client takes before 2027, what it
  costs per unit, and what it forecloses.** That is a short advisory, and **saying so is worth more than a
  camera proposal that loses on price.** ⚠️ Secondary sources only (Terra, AutoMais, LegisWeb); the
  official CONTRAN text is unreadable from here.

### 🔵 The honest sales line for this tier

The client is not buying image stitching — **seven permissive repositories already stitch four fisheye
cameras into a bird's-eye view, and `§619` shows none of them mentions a regulation.** They are buying
**the evidence that a specific camera, in a specific vehicle, clears a specific jurisdiction's table** —
and the awkward part is that the four jurisdictions do not even agree on **what kind of thing** is being
regulated: a deadline, an equivalence, a device class, and a function. 🥇 **That is four different
evidence packs from one bill of materials, and it is a document-and-bench engagement, not a research
project.** ⚠️ **The one genuinely missing substrate is small enough to name: a licensed glass-to-glass
latency rig. The only one found (`mkturkcan/glass2glass`) has no licence file at 13 paths (`§622`).**

## 🏁 New on 2026-12-22 (forty-first pass, pase 51 / `p1148`) — the **on-board emission monitoring (OBM) compliance** category: the platform tier is an **EIGHTH failure mode, and it is the first in which the platform EXISTS, IS PERMISSIVE, IS CURRENT — AND BELONGS TO THE REGULATOR OF A DIFFERENT CONTINENT**

**`P1148-8` was wrong, and usefully so.** The envelope predicted an empty platform tier and a *recurrence*
of one of the seven known failure modes. Measured: **the tier is not empty.** There is a running,
permissive, actively maintained platform stack for exactly this duty — `wusim` + `iot-protocols` +
`hj1239-go-sdk` — and it implements **China's** instrument. **For the European duty the tier is empty;
for the Chinese duty it is adequate. The same category is served and unserved depending on jurisdiction.**

### 🥇🥇 The eighth failure mode, named

| Platform tier, as measured | Verdict |
| --- | --- |
| A platform for the **Chinese** duty (terminal ↔ enterprise ↔ local ↔ national) | 🟢 **EXISTS and is PERMISSIVE** — `wusim` (Apache-2.0, pushed 2026-12-17) simulates the device side and ships its own test platform; `hj1239-go-sdk` (MIT) encodes both protocol sides |
| A platform for the **European** duty (OBM counters, warning/inducement state, type-approval evidence) | 🔴 **DOES NOT EXIST** — zero repositories, and the only one that names Euro 7 is unlicensed and 0★ |
| A platform for the **North American** duty (OBD-II readiness and malfunction records across a fleet) | ⚠️ **GENERIC ONLY** — fleet telematics with an OBD-II path (`santoshiimind/fleet-management-system`, **Apache-2.0**, 10,764 B `1c8a6cc7ab1a`, 9★); nothing emission-specific |
| A platform for the **Brazilian** duty | ⛔ **NOT APPLICABLE YET** — the conformity target (`OBD Br3`) has not been issued (`N460`) |

📌 **Eighth failure mode: THE PLATFORM IS JURISDICTION-BOUND.** The previous seven were about existence,
licence, institution-not-software, class coverage and the like. This one is new: the category's platform
is real and reusable **and its data model encodes one regulator's architecture** — a four-tier hierarchy
with a national endpoint. 🔧 **Which means the honest answer to "can we start from open source?" on this
plane is: *yes in China, no in Europe, partially in North America, and not yet in Brazil* — and that
sentence is itself the deliverable for a client with vehicles in more than one of them.**

### What a studio can actually customise here, by region

- **APAC.** Start from `wusim` as the bench and `hj1239-go-sdk` as the codec; use `gbprotocol` as the
  standards map and **not** as an implementation (`§609`). The missing piece is the **enterprise
  platform** itself — ingest, retention, the 10-second cadence, the 24-hour OBD cadence — which is
  ordinary backend work against a published format. **Quote it as build-on-open-source.**
- **EMEA.** There is no base. The deliverable is the **counter twin and the evidence pack** (`P669`), and
  the only reusable asset found is a **research dataset** (`Beldugan/car2026-constanta-rde`, MIT code +
  CC BY 4.0 data) that can calibrate a model but discharges nothing. **Quote it as BUILD, with the
  2.5 × / 1,400 km / 2,400 km figures flagged as secondary (`G1148-2`).**
- **North America.** No duty on the regulated quantity, so **no compliance product.** The sellable item
  is the instrument-object opinion (`P667`) plus a readiness inventory on the permissive diagnostics
  layer. 🔴 **Do not quote a Euro 7 programme into a US fleet.**
- **LATAM.** A **watching brief** on OBD Br3 and an OBD Br2 inventory (`P670`), sold explicitly as *not*
  a conformity claim, because there is nothing yet to conform to.

### 🔵 The honest sales line for this tier

**The client is not buying an emission monitor — their ECU supplier already builds one, and in Europe the
type approval forecloses the question.** What they are buying is **the ability to answer, per market,
what their vehicles must SAY about their own emissions and to whom** — a flag to the driver in California,
a counter and an inducement in Europe, a packet every ten seconds to a state platform in China, and a
2009 specification in Brazil. 📌 **That is an integration and evidence problem with four incompatible
answers, and the open code that exists serves exactly one of them.**

## 🏍️ New on 2026-12-22 (fortieth pass, pase 50 / `p1147`) — the **powered-two-wheeler (L-category) compliance** category: the platform tier is a **seventh failure mode, and it is the first that is a failure of CLASS COVERAGE rather than of existence** — every platform that could serve this duty exists, is permissive, is maintained, and **models a four-wheeled vehicle**

**`P1147-7` ACCURATE.** The prediction sealed before the first search was *"there is no permissive
two-wheeler-specific vertical platform — no 'Odoo for motorcycle dealers', no open PTW fleet system."*
Measured: **there is not.** But the shape of the absence is not the shape the prediction assumed.

| Platform tier, as measured | Verdict |
| --- | --- |
| **A permissive PTW dealer / workshop / fleet platform** | ⛔ **Does not exist.** `scooter fleet management` returns **21** repositories; the head row is a student mini-project at 5★ with **no licence**, and the only MIT row (`naordabush/scooter-management-system`) is a MERN coursework exercise at **0★** |
| **A permissive automotive ERP** | ⛔ **Still does not exist** — re-confirming `pase 49`'s business-tier finding at `§593` on a second, independent plane. `frappe/erpnext` publishes an *automotive manufacturing* page and is **GPL-3.0**; `odoo/odoo` community is **GPL-3.0** |
| **A permissive business BASE to build one on** | 🟢 **Yes, and it is a CRM, not an ERP** — `Krayin` (**MIT**) and `Huly` (**Apache-2.0**). Both are **class-agnostic**: nothing in either knows what a vehicle is, let alone an L3e-A2 |
| **A permissive vehicle platform that could carry the duty** | 🔴 **Exists and is the wrong class.** Everything this KB has banked across 39 passes — COVESA **VSS**, uProtocol, the SOAFEE/Autoware stack — is specified against **M and N** vehicles. The signal catalogue has no two-wheeler branch |

### 🥇🥇 The seventh failure mode, named

The six platform-tier failure modes this KB has recorded were all about **existence**: no platform
(AVAS), a platform on the wrong side of the duty (eCall), a telematics server that never mentions the
regulation (RMI), a platform one definition short (SOCE), a platform missing six signal definitions
(CPD), and a platform that is an **institution** rather than software (alcohol interlock). 🥇 **The
seventh is different: the platform tier is RICH, PERMISSIVE, MAINTAINED AND COMPLETE — for a vehicle
with four wheels. The gap is not a missing product; it is a missing CLASS in products that are
otherwise ready.** 📌 **Which makes this the cheapest platform gap this KB has ever mapped: the work is
an L-category branch of an existing signal catalogue, not a new platform.**

🔧 **The sellable shape.** A **VSS L-category overlay** — the two-wheeler branch COVESA does not ship —
plus the brake-state signals the duty actually needs (wheel-speed pair, ABS active, ABS fault, CBS
linkage state, lean angle). It is specification work on top of an Apache-2.0 catalogue, it is not
blocked by any licence, and it is the one deliverable on this plane that **both** the EMEA duty
(168/2013 Annex VIII) and the APAC duties (Thailand, India) would consume unchanged. See `P661`.

## 🧭 New on 2026-12-22 (thirty-ninth pass, pase 49 / `p1142`) — the **business-application tier**: there is **no permissive automotive ERP**, the only permissive business base is a **CRM**, and the platform the search channel called Apache-2.0 is **EPL-2.0**

**The mandated vertical search** (`open source platform automotive ERP CRM MIT Apache`) returned a clean
negative that is worth more than a padded table: **no open-source platform combines automotive ERP and
CRM under MIT or Apache.** Every row below was probed this pass; licences read from the **title line**.

| Platform | Repo | Licence (title-read) | HEAD | Automotive fit | Verdict for Globant |
| --- | --- | --- | --- | --- | --- |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** ⚠️ *v2 read this as AGPL* | `cb390c0` | Fleet, maintenance, inventory, repair-order modules exist | 🟢 **The realistic ERP base.** LGPL is **library-level**: custom modules can stay proprietary. *The AGPL misread would have killed this row.* |
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** (`master/license.txt`, **lowercase**) | `d97a5c0` | Vendor publishes an automotive-manufacturing ERP page | 🟡 Strong copyleft. Viable as a **hosted** product, hostile to embedded redistribution. ⚠️ *v2 reported NO-LICENCE-FILE — a **false absence** from case-sensitive path probing.* |
| **Dolibarr** | [dolibarr/dolibarr](https://github.com/dolibarr/dolibarr) | **GPL-3.0** ⚠️ *v2 read this as AGPL* | `ccd3319` | Generic ERP/CRM; dealer-scale, not OEM-scale | 🟡 Same shape as ERPNext, smaller surface |
| **Krayin CRM** | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** | `d8f5615` | Generic CRM; no automotive module | 🟢 **The ONLY permissive business-application base found.** It is a CRM, **not** an ERP — the dealer-CRM half of the brief and nothing more. |
| **Huly** | [hcengineering/platform](https://github.com/hcengineering/platform) | 🔴 **EPL-2.0** — *the search channel asserted **Apache-2.0*** | `a1dd19d` | Generic work platform | 🟡 Usable, but **not the permissive base the search result advertised.** |

🔴 **`§593` — THE CATEGORY ABSENCE, STATED PLAINLY.** Dealer management systems (DMS) — the system an
automotive retail engagement actually runs on — have **no open-source entrant at all** under any licence.
Tekion, CDK, Reynolds & Reynolds are **proprietary**. 📌 **For a dealer engagement the base layer does not
exist and must be priced as build, not configure.** The nearest permissive starting point is **Krayin
(MIT) + `auto-agent-protocol` (Apache-2.0)** — a CRM and a contract, not a DMS.

🟢 **What IS permissive and automotive-specific** is the *vehicle* platform tier, not the *business* tier:
**Eclipse KUKSA + Velocitas (Apache-2.0)** and **COVESA VSS (MPL-2.0)** — see Layer AV. **The permissive
assets sit on the vehicle side of the business/vehicle line, and every engagement should be scoped
knowing which side of that line it is on.**


## 🍺 New on 2026-12-18 (thirty-eighth pass, pase 48 / `p1091`) — the **alcohol-interlock compliance** category: the platform tier is a **sixth failure mode, and it is the first one that is not software at all — the platform is an INSTITUTION**

This KB has now measured six shapes of the platform tier on a mandated or rated plane:

| Shape | Plane | What stood where the platform should be |
|---|---|---|
| 1 · empty | RMI / SERMI (`pase 37`) | nothing |
| 2 · a simulator | ALKS R157 (`pase 45`) | a test tool wearing a platform's clothes |
| 3 · no platform at all | AVAS (`pase 39`) | the whole population was one tier |
| 4 · the regulator's own estate | PTI / MOT (eighth pass) | **DVSA publishing its national system as MIT** |
| 5 · present and nearly complete | CPD (`pase 47`) | a permissive, daily-pushed platform missing six signal definitions |
| **6 · an institution** | **alcohol interlock (`pase 48`)** | 🔴 **a calibration network, a monitoring authority and a device-approval list — none of which is code** |

🥇 **The finding, stated plainly.** Ask "what platform runs an alcohol-interlock regime?" and the answer
is not a server. It is: an **approved device list**, a **calibration network** that re-certifies each unit
on a cycle, a **monitoring authority** that receives the logs, and a **reporting duty** back to a court or
an employer. A commercial India-focused source puts the absence in exactly those words — *"no calibration
network, no monitoring authority and no official device approval list"* ⚠️ (single commercial source,
`alcobreath.in`, labelled). 🔧 **A software vendor cannot sell into this tier until the institution
exists, and where the institution exists (US state programmes) the vendors ARE the institution.** That is
why the open tier is empty and will stay empty: there is nothing to be open *about*.

### 🥇🥇 But the duty has a second attachment point, and THAT one is a software market

| Region | Who the duty binds | What they need |
|---|---|---|
| **EMEA** | the **vehicle manufacturer** — a connector and a PDF | type-approval documentation, not a platform |
| **North America** | the **convicted driver** and the **state programme** | the institution above |
| **APAC (Japan)** | 🥇 **the EMPLOYER** — commercial operators have owed mandatory breath checks since **2011** (green plates), extended in **2022** to certain businesses running **white, private-use plates** ⚠️ secondary | **a fleet compliance record**, which is ordinary enterprise software |
| **LATAM (Brazil)** | the **enforcement agency** — CONTRAN Res. **1.031/2026** sets metrological requirements for the etilômetro, a roadside pre-test and the content of the art. 165 notice ⚠️ secondary | **an evidence chain**, which is ordinary enterprise software |

📌 **Two of the four regions attach the duty to an ORGANISATION rather than to a vehicle, and those two
are the only ones with a buyable software deliverable.** Japan's operator obligation makes the buyer a
fleet manager; Brazil's evidentiary rules make the buyer an agency. Neither needs a gram of vehicle code.

### The platforms to build that on — already held by this KB, newly connected to this plane

| Platform | Licence, **re-read today** | ★ | Pushed | Why it fits |
|---|---|---|---|---|
| [traccar/traccar](https://github.com/traccar/traccar) | ✅ **Apache-2.0**, 11,358 B `cfc7749b96f6` (`master`) | **8,357** | **2026-12-17** | 🥇 **The base for the Japanese shape.** Mature fleet/GPS platform, Java, 28.7 MB, 200+ protocols. An interlock event is one more device message; the compliance record is one more report. Permissive, so Globant can host it for a client |
| [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | 🔴 **AGPL-3.0**, 34,353 B `cf968c541adc` (`main`) | 5,167 | **2026-12-18** | Richer operations model (driver app, freight), pushed today — but **AGPL-3.0 reaches network use**. ⚠️ **Exclude from any Globant-hosted offering** unless the client takes the copyleft; same shape as the `sovity/edc-ce` exclusion from the third pass |

🔧 **Licence lengths check out against this KB's own constants**, which is why they are published here with
their bytes: Apache-2.0 measured **11,358 B** inside the KB's band of **10,141–11,559 B**; AGPL-3.0
measured **34,353 B** against the KB's **≈ 34,522 B**. Neither is a short pointer; both are real grants.

🔴 **What this category does NOT have, declared rather than left silent:** no open **device-approval
registry**, no open **calibration-interval scheduler**, no open **EN 50436-7 installation-document
generator** — and that last one is the only artefact the European duty actually names. `EN 50436` returns
**one** repository on GitHub and it is a student robot car doing drowsiness detection.

## 🧒 New on 2026-12-18 (thirty-seventh pass, pase 47 / `p1090`) — the **child-presence-detection conformance** category: the platform tier is a **fifth failure mode**, and it is the first one that is *good news* — **the platform exists, is permissive, is pushed daily, and is missing exactly six signal definitions**

This KB has now measured five shapes of the platform tier on a mandated or rated plane:

| Shape | Plane | What stood where the platform should be |
|---|---|---|
| 1 · empty | RMI / SERMI (`pase 37`) | nothing |
| 2 · a simulator | ALKS R157 (`pase 45`) | a test tool wearing a platform's clothes |
| 3 · no platform at all | AVAS (`pase 39`) | the whole population was one tier |
| 4 · exists, one definition short | battery health SOCE (`pase 38`) | a platform plus a missing definition |
| **5 · exists, permissive, live — and the GAP IS NAMED** | **CPD (`pase 47`)** | **a platform plus a six-signal overlay that is not upstream** |

### The real platforms, and what each one is and is not

| Platform | Licence (byte-read) | Live? | What it genuinely gives a CPD engagement | What it does not |
|---|---|---|---|---|
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **Apache-2.0** (11,357 B) | ✅ pushed **2026-12-17** | The in-vehicle signal bus a CPD feature publishes to and the HMI subscribes from. Rust, production-shaped, Eclipse-governed | Does **not** define the CPD signals — it transports whatever the overlay declares |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) + [COVESA/vss-tools](https://github.com/COVESA/vss-tools) | spec + **MPL-2.0** (16,725 B) | ✅ tools pushed **2026-12-16** | The vocabulary and the compiler. **This is where the CPD overlay belongs** | 🔴 **Carries no `ChildPresenceDetection` branch today** — `spec/Cabin/ChildPresenceDetection.vspec` = **404**, `org:COVESA ChildPresenceDetection` = **0 code hits** |
| **Eclipse uProtocol** (as used by [Bare-Metal-Mafia](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Bare-Metal-Mafia), **Apache-2.0**) | Apache-2.0 | ✅ 2026-10-10 | The service abstraction that makes the feature survive a sensor swap — the only row on the plane whose README **forbids** CAN/GPIO/UDS/SOME/IP inside the feature logic | Is a transport contract, not a CPD implementation |
| [openhab/openhab-addons](https://github.com/openhab/openhab-addons) | **EPL-2.0**, ★2,065 | ✅ pushed **2026-12-18** | Proof that the **OEM already emits a CPD warning event** (Mercedes `vehicle-events.proto`, 102,577 B, byte-read) and a working consumer of it | Is **home automation**. It is evidence, not a vehicle platform |

### 🥇 The deliverable this shape creates, and it is unusually cheap

**The gap is six signal names.** The VŠB application proves what an OEM-grade CPD HMI needs from the bus:
`SystemStatus` · `IsCPDSystemActive` · `NotificationTime` · `DelayNotification` ·
`IsDeveloperOptionActive` · `UWBBreathing`. None is upstream. All six sit under `Vehicle.Cabin.*`, so an
integrator reading the code assumes they are standard.

🔧 **Therefore the first engagement on this plane is not a build, it is a STANDARDISATION contribution:
author the `Vehicle.Cabin.ChildPresenceDetection` branch as a VSS overlay, compile it with `vss-tools`,
run it on `kuksa-databroker`, and take it to COVESA.** It is weeks of work, it is Apache/MPL-clean, it
makes the client the reference implementer of a signal every OEM in four rating regimes will need, and
**it is the one deliverable on this plane that no competitor can also be first at.**

⚠️ **The honest counterweight:** this is standards work. It has no revenue in the quarter it is done, it
requires a client willing to be named upstream, and if COVESA adopts a *different* shape the overlay has
to be migrated. Sell it as a **door**, with the conformance work behind it priced separately.

### 🔴 The vertical platforms that do NOT exist on this plane — declared, with what was searched

- **No CPD conformance harness.** Searched `CPD euro ncap` (**1** repository), `child presence detection`
  (23, none a harness), `rear seat occupant detection` (**0**). Nothing scores a system against Euro
  NCAP's scenario table, C-NCAP's three scenarios / eight test cases, or Latin NCAP 2026.
- **No in-cabin dataset platform.** The four permissive vital-sign datasets are **bench or room captures**;
  none is in a cabin and none has a child subject. **The data gap is the subject and the setting, not the
  licence.**
- **No aftermarket CPD product line.** C-NCAP 2024 explicitly requires the system to be **integrated into
  the vehicle rather than added as an aftermarket part** ⚠️ (relayed via the search channel; `c-ncap.org.cn`
  is refused to this session). **A retrofit business on this plane is foreclosed by the rating itself** —
  worth knowing before anyone scopes one.

## 🔋 New on 2026-12-18 (thirty-sixth pass, pase 46 / `p1089`) — the **REESS thermal-propagation conformance** category: **for the first time on a mandated plane in this KB, the platform tier EXISTS, is permissive, and is maintained by a Fraunhofer institute.** What is missing is one layer up: the **evidence pack**, and its shape changes at every border

**Measured, not assumed.** The search was for a customisable *platform* on this plane — something a
studio can take, extend and ship, the way Odoo is an ERP or OpenMRS is an EMR. Unlike `pase 44` and
`pase 45`, **the answer is yes.**

### What to start from — four real platforms, licences byte-read

| Platform | Repo / product | Licence | Customisable into | 🔴 The catch |
|---|---|---|---|---|
| **BMS firmware platform** | [foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2) — Fraunhofer IISB | **BSD-3-Clause** (software, 1 626 B) + **CC-BY-4.0** (hardware & docs, 18 681 B); GitHub shows only **"Other"** | The warning path itself: R100's advance-warning signal, AIS-156's audio-visual alert, GB 38031's alarm — all are BMS outputs | 🔴 Fraunhofer states the free version **"is not intended for immediate use in commercial products"**; the BSD grant permits it, **certification is what does not come free** |
| **Pack simulation** | [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) + [liionpack](https://github.com/pybamm-team/liionpack) | **BSD-3-Clause** / **MIT** | The GTR 20 Phase 2 **risk-management dossier** — the one compliance path that is a model rather than a fire | 🔴 `liionpack` defaults to **`develop`**, not `main` |
| **Cell-test evidence** | [jepegit/cellpy](https://github.com/jepegit/cellpy) + [TRI-AMDD/beep](https://github.com/TRI-AMDD/beep) | **MIT** / **Apache-2.0** | The data spine under an FMVSS 305a documentation package | 🔴 `cellpy` defaults to **`master`** |
| **Charging-side safety** | [EVerest/EVerest](https://github.com/EVerest/EVerest) | **Apache-2.0** (11 357 B), 314★, **pushed today** | Isolation-fault detection and session logging — the fault R100 regulates is most often *detected* by the charger | 🔴 Wrong side of the connector for type approval; right side for in-service evidence |

### 🔴🔴 The category that does not exist, and it is the one a client would pay for

**There is no open — or, on the evidence found, commercial — platform that assembles a REESS
thermal-propagation EVIDENCE PACK.** That is the artefact the duty actually consumes, and its shape
is **different in each of the four jurisdictions measured this pass** (`§221`):

| If the client ships into | The deliverable is | Can be built on the four platforms above? |
|---|---|---|
| 🇺🇸 **United States** — FMVSS 305a, in force since 2025-02-18 | **A documentation package held ready for NHTSA on request**, covering external charging, active driving and parking | 🥇🥇 **Yes — entirely. This is a software and document engagement** |
| 🌍 **UN / 🇪🇺 EU** — UN R100 Rev.3, GTR 20 Ph. 2 Amd. 1 | **Either** a physical test with five initiation options **or a risk-management approach** | 🥇 **The risk-management path, yes.** The test path, no |
| 🇨🇳 **China** — GB 38031-2025, new approvals since 2026-07-01 | **A destroyed pack and 2 hours of observation with no fire and no explosion** | ⛔ **No. Nothing software can do substitutes for the burn** |
| 🇮🇳 **India** — AIS-156 Amd. 3/4, CMVR via ARAI / ICAT | Physical test **plus** an audio-visual occupant warning and a µP BMS with data logging | 🟡 **The warning and the log, yes** |

🥇🥇 **The honest sales line for this tier, and it is the clearest this KB has written.** The client
is not buying battery safety — their cell supplier and their pack integrator already own that, and
the standards bodies already fixed the numbers. **They are buying the ability to prove the same
physical pack is compliant in four jurisdictions that will not accept each other's proof.** ⚠️ **And
the asymmetry is the whole opportunity: the jurisdiction with the largest regulatory reach chose the
cheapest evidence form (a document), and the one with the largest EV market chose the most expensive
(a fire).** A studio should sell the first and budget for the second.

🔵 **One more platform-shaped absence, named rather than implied.** The **EU Battery Regulation
2023/1542** attaches a *data* duty to the same physical object: Article 14 has required the BMS of EV
batteries to hold **up-to-date state-of-health data** since **2024-08-18**, and the **battery
passport** becomes due on **2027-02-18** (Art. 77) carrying per-battery state of health — described
for EV batteries as *state of certified energy*. 📌 **`SOCE` appears 95 times in this KB because
`pase 38` built an entire Euro-7 checkpoint tool around it; nobody has joined it to R100's safety
duty on the same pack.** ⚠️ **Sources disagree on whether the SOH field must physically sit in the
BMS: one guide reads Art. 14(1) that way and another marks it as the guide's own reading, not the
regulation's text. The conflict is published, not resolved** (`G1089-3`).

## 🛣️ New on 2026-12-17 (thirty-fifth pass, pase 45 / `p1088`) — the **ALKS type-approval conformance** category: **the platform tier does not exist, and the thing that stands where it should be is a SIMULATOR OWNED BY THE TEST-TOOL VENDORS.** What a client needs is a grant-provenance ledger, and nobody sells one

**Measured, not assumed.** The search was for a customisable *platform* on this plane — an ALKS
conformance manager, the way Odoo is an ERP or OpenMRS is an EMR. **There is none.** What exists is
a **test-execution layer** (esmini, OpenSCENARIO tooling) and a **scenario corpus** (BMW, RWTH).
Neither can answer the question a type-approval file must answer: *who is accountable, under which
clause, on which build?*

### What to start from instead — a genuinely short list, and one of the four cannot be used

| Platform | Repo / product | Licence | Customisable into | 🔴 The catch |
|---|---|---|---|---|
| Scenario execution | [esmini/esmini](https://github.com/esmini/esmini) | MPL-2.0 | An Annex 3 regression runner with the ALKS controller already in-tree | Modified controller files must be published (file-level copyleft) |
| Standard validation | [RA-Consulting-GmbH/openscenario.api.test](https://github.com/RA-Consulting-GmbH/openscenario.api.test) | **Apache-2.0** | The schema gate in a conformance pipeline | Validates the *format*, never the *duty* |
| Lane/ODD topology | [fzi-forschungszentrum-informatik/Lanelet2](https://github.com/fzi-forschungszentrum-informatik/Lanelet2) | **BSD-3-Clause** | An ODD-boundary service: is this stretch a divided carriageway? | Says nothing about R157; the mapping is yours to build |
| Regulator reference | [ec-jrc/JRC-FSM](https://github.com/ec-jrc/JRC-FSM) | 🔴 **NONE** | *Nothing — it cannot be used* | **No grant. 8 licence paths probed, 8× HTTP 404** |

### 🥇 The product that is missing, and this plane names it precisely

Not a decoder (`pase 43`), not a zone manager (`pase 42`) — **a GRANT-PROVENANCE LEDGER.** On this
plane the conformance artefacts are reused across institutes, OEMs and simulators, and **the reuse is
declared in source comments rather than in licence metadata**. The deliverable is a service that,
for every file in a type-approval evidence bundle, records *where it came from, under what grant, and
whether that grant actually exists.* **This pass found a 958★ artefact reusing code from an
unlicensed regulator repository, by reading a comment.** No platform on the market does that read.

⚠️ **Declared on this section:** no platform vendor was contacted and no commercial ALKS conformance
suite (dSPACE, IPG, Vector) was priced or trialled — those are closed products and this session has
no access (`G1088-5`). The claim is *"no OPEN platform exists"*, not *"no platform exists"*.

## 🛞 New on 2026-12-17 (thirty-fourth pass, pase 44 / `p1087`) — the **driver-control-assistance conformance** category: the platform tier is **the richest this KB has measured on any mandated plane** — and it is a **TEST tier, not a CONFORMANCE tier.** Everything here proves a system behaves; nothing here can say who is accountable

**The pattern this plane breaks.** Previous mandated planes failed at the platform tier by being
*empty* (`pase 39` AVAS, `pase 40` brake PM), *proprietary* (`pase 43` crash records) or *pointed at
the wrong party* (`pase 41` ELKS). **This one is populated, permissive, consortium-backed and pushed
today** — and it still does not serve the duty, for a reason no amount of platform work fixes.

### The platform tier that exists, and is genuinely good

| Platform | ★ | Licence | Branch | What it manages | Customisable for a studio? |
|---|---|---|---|---|---|
| `github.com/carla-simulator/carla` | 14,846 | **MIT** | `ue58-dev` | Sensor-realistic closed-loop simulation | 🟢 Yes — the default base for ADAS validation |
| `github.com/esmini/esmini` | 958 | **MPL-2.0** | `master` | OpenSCENARIO/OpenDRIVE playback | 🟢 Yes — **lightest path to a clause-level test suite**; weak copyleft, so modifications to its own files stay open |
| `github.com/tier4/scenario_simulator_v2` | 158 | **Apache-2.0** | `master` | Scenario execution + metrics for Autoware | 🟢 Yes |
| `github.com/eclipse-score/score` | 117 | **Apache-2.0** | `main` | Safety-certified platform substrate | 🟢 Yes — **consortium governance is the asset, not the stars** |
| `github.com/eclipse-kuksa/kuksa-databroker` | 86 | **Apache-2.0** | `main` | In-vehicle signal brokering (VSS) | 🟢 Yes |
| `github.com/eclipse-cloe/cloe` | 48 | **Apache-2.0** | `master` | Simulation middleware / test harness glue | 🟡 Yes, but **last pushed 2026-04-16** |

### 🔴🔴 Why a rich platform tier still does not serve this duty

**R171 is addressed to the vehicle manufacturer, at the moment of type approval.** Every platform
above is a **tool for whoever runs it**. A studio can stand up the finest clause-level regression
suite in the industry and it produces **evidence**, never **approval** — because approval is an act
performed by a technical service on a named manufacturer's named vehicle type.

📌 **So the product here is not a test platform. It is a CUSTODY-AND-TRACEABILITY product**: the
thing that maps a clause of R171 to a requirement, a requirement to a scenario, a scenario to a run,
and a run back to the clause — **with the manufacturer's name on it.** The one artefact on this
plane that does exactly that round trip (`LUOaini1213/r171-dcas-highway-assist`, MIT) is a personal
project with **0 stars**, and it is the correct architectural reference anyway. 🟢 **That is the
genuinely short list this category has: a 2 MB MIT repository and six excellent tools it can sit on.**

### ⚠️ Declared on this section

`unece.org` and `eur-lex.europa.eu` are both refused by this session's network policy, so **no
clause text was read from a primary source** (`G1087-1`). The clause numbers quoted here reach this
KB through one MIT repository's `requirements.csv` and through law-firm and trade press. 🔴 **No
figure in this section may be placed in front of a client as the state of the law.**

## 📼 New on 2026-12-15 (thirty-third pass, pase 43 / `p1086`) — the **crash-record retrieval** category: **the platform tier is a PROPRIETARY MONOPOLY that regulation does not require and does not forbid.** The open tier does not exist, and the thing a studio would build is not a decoder but a CUSTODY SYSTEM

**The category a studio would expect** is a crash-record extraction and interpretation suite:
connect to a vehicle or a recovered module, pull the **UN R160 / UN R169 / 49 CFR 563** freeze
frame, decode it into engineering units, and emit a report an insurer, a regulator or a court will
accept. 🔴 **Open-source: it does not exist (`P1086-3`, sealed and confirmed). Commercial: it is
effectively one vendor.**

### What occupies the tier — verified 2026-12-15

| platform | home | licence / model | what it manages | relation to the duty |
|---|---|---|---|---|
| **Bosch CDR** | `cdr.boschdiagnostics.com` | 🔴 **proprietary, per-seat licence + hardware kit** | The de-facto crash-record extraction suite; Bosch states it *"works directly with the various automotive OEMs to obtain proprietary data translations"* | 🔴 **IS the decoder.** In a 2021 AAA arbitration filing Bosch asserted the software *"embodies Bosch's trade secrets, proprietary technology and processes"* |
| **Crash Data Group** | `crashdatagroup.com` | 🔴 proprietary reseller / training | Distribution, hardware kits, documentation and training for EDR tooling | 🔴 the channel, not an alternative |
| **Traccar** | `github.com/traccar/traccar` | ⏸ **Apache-2.0**, 8,312★ | GPS/telematics server, 200+ device protocols | 🟡 **where a crash EVENT lands** — knows nothing of freeze frames |
| **`jjongs2/ash-wiki`** 🆕 | `github.com/jjongs2/ash-wiki` | **CC-BY-4.0**, 0★, pushed 2026-12-10 | Korean automotive-embedded knowledge wiki with `content/un-r160.md` | 🟡 **documentation of the duty** — the closest open artefact to an authority on it |
| **`COVESA/commercial-vehicles`** 🆕 | `github.com/COVESA/commercial-vehicles` | **Apache-2.0**, 4★, pushed 2026-12-14 | COVESA commercial-vehicle working material; contains `"UNECE R160"` | 🟢 **a consortium with OEM members** — the realistic route to a shared decode vocabulary |

**Five rows. Two are proprietary and are listed BECAUSE they are proprietary: on this plane the
honest market map has a closed centre.**

### 🥇🥇 THE STRATEGIC READING, AND IT IS NOT "BUILD A DECODER"

A studio cannot build the decoder: the translation tables are not public, and reverse-engineering a
safety-critical restraint module per model year is neither legal-safe nor economic. **But the gate
has an exposed flank.** The regulation compels a **record**; it does not compel a **tool**, and it
does not compel **who may read it**. So the sellable product is **everything around the decode
step**:

1. 🟢 **Chain of custody.** `brakebox-qnx` already demonstrates the primitive that matters —
   **SHA-256 hash-chained, write-refusing (`EROFS`) freeze frames**. A court cares more about
   whether the record was tampered with than about who parsed it.
2. 🟢 **Triage before extraction.** A fleet does not need to decode 10,000 vehicles; it needs to know
   which 12 to send to a CDR-licensed analyst. That is a model over telematics
   (`traccar/traccar`, Apache-2.0) — **and it is a problem the open stack CAN solve today.**
3. 🟢 **Report assembly.** `pycrash` (GPL-3.0) supplies the physics; `manzar-ai` and `CrashScope-AI`
   supply the imagery pipeline; the decoded values arrive as a PDF from someone else's licensed
   seat. **Composing the report around a bought decode is a deliverable; replacing the decode is
   not.**

📌 **Say this first in any deck on this plane: WE DO NOT DECODE THE MODULE. We take custody of it,
we tell you which ones matter, and we build the report around the one number you had to buy.**
🔴 **A studio that promises OEM record decoding is promising a trade secret, and the client's own
forensic expert will know it within a sentence.**

### ⚠️ What this pass could NOT establish, recorded so silence is not read as coverage

- `G1086-4` — **the size of the EDR extraction market is unknown.** No figure, vendor or analyst,
  was obtained for CDR seats, kits or services. **Twentieth consecutive fleet pass with no figure
  for the duty.**
- `G1086-5` — **whether any OEM publishes its own translation tables under any terms** was not
  established. Absence of a public repo is not proof of absence of a licensing programme.
- `G1086-6` — **`huggingface.co` still does not resolve**, so no model-weight licence was verified
  first-hand on this plane.

## 🚛 New on 2026-12-13 (thirty-second pass, pase 42) — the **heavy-vehicle near-field detection** category: the platform tier is **populated, permissive and active** — and **none of it is about the regulated vehicle class.** What a studio would need here is a *zone-conformance* manager, and it does not exist

**The category a studio would expect** is a MOIS/BSIS homologation-evidence manager: define the
near-field detection zone for a given cab geometry, replay a test run, check it against UN R159 /
UN R158 criteria, emit the type-approval pack. 🔴 **It does not exist, open or closed, and this
pass found no commercial product either (`G1085-4`).** The nearest artefacts are a **non-commercial
dataset**, a **simulator**, and **fleet telematics** — three things that touch the duty and none
that discharges it.

### What DOES occupy the tier — verified 2026-12-13, every row resolved live, every licence byte-read

| platform | repo / home | ★ | licence | what it manages | relation to the duty |
|---|---|---|---|---|---|
| **Traccar** | `github.com/traccar/traccar` | 8,312 | **Apache-2.0** | GPS tracking server, **200+ device protocols**, pushed 2026-12-11 | 🟡 where a detection EVENT would land; knows nothing of zones |
| **Traccar web** | `github.com/traccar/traccar-web` | 1,213 | **Apache-2.0** | operator dashboard | 🟡 the HMI a fleet operator already runs |
| **MAN TruckScenes** | AWS Open Data, `eu-central-1` · `man.eu/truckscenes` | — | 🔴 **CC BY-NC-SA 4.0** | 747 scenes, **6 lidar + 6 radar + 4 camera** on a **heavy truck**, 27 classes | 🔴 **the only data of the regulated class — NON-COMMERCIAL** |
| **truckscenes-devkit** | `github.com/TUMFTM/truckscenes-devkit` | 75 | 🟢 **Apache-2.0** (© MAN Truck & Bus SE) | loaders, splits, evaluation | 🟢 **free tool for data you may not sell against** |
| **CARLA** | `github.com/carla-simulator/carla` | 14,806 | **MIT** | AV simulator, pushed 2026-12-12 | 🟢 **where an R159 zone test can actually be staged** |
| **Fleetbase** | `github.com/fleetbase/fleetbase` | 5,130 | 🔴 **AGPL-3.0** | modular logistics/fleet OS | 🔴 copyleft — declare before proposing |
| **OCA/fleet** | `github.com/OCA/fleet` | 63 | 🔴 **AGPL-3.0** | Odoo fleet-management modules | 🔴 the Odoo route, and it is AGPL |
| **torque-dms** | `github.com/AngeloHH/torque-dms` | 1 | **Apache-2.0** | dealer management (Go/React/Postgres) | ⚪ adjacent; permissive and tiny |
| **ad-standards-tracker** | `github.com/AutoZYX-Labs/ad-standards-tracker` | 1 | **Apache-2.0** | tracks AD standards; **names MOIS** | 🟢 the LAW layer, permissive |
| **legalize-eu** | `github.com/legalize-dev/legalize-eu` | 39 | code MIT (elsewhere) · text **CC BY 4.0** · metadata **CC0 1.0** | EU legislation as Markdown | 🟢 GSR2 scope, byte-verified this pass |

🥇🥇 **THE TIER'S SHAPE IS THE PASS'S COMMERCIAL FINDING: EVERYTHING NEEDED EXISTS AND IS
PERMISSIVE EXCEPT THE ONE THING THAT IS NOT CODE.** A studio can take Traccar (Apache-2.0) for
the fleet backbone, CARLA (MIT) to stage the zone test, the devkit (Apache-2.0) to read truck
sensor data, and `legalize-eu` + `ad-standards-tracker` for the clause scope. 🔴 **And then it
needs recordings from a real truck, and the only ones published are `CC BY-NC-SA 4.0`.** 📌 **The
engagement is therefore a DATA engagement wearing a software costume: whoever can record and
licence near-field truck data owns this market, and MAN has a two-year head start it gave away
non-commercially.**

🔴 **No platform was installed or run** (`G1085-3`). **Vehicle-class discipline:** every row above
is labelled by the ego class it actually serves, because the plane's whole lesson is that the
corpus silently substitutes a car for a truck.

### Regional note on this tier
- **EMEA** — the duty, the data (German roads, `eu-central-1`), the tool (TU Munich / MAN). **The
  only region where all three exist, and the data licence is the blocker.**
- **North America** — **no federal mandate for this function**, so the tier is sold as fleet-risk
  reduction rather than compliance. Traccar and CARLA carry the weight.
- **APAC** — drafts its own instruments (see `intel/market.md`); `pixmoving-moveit/kuaikai_perception`
  (BSD-3) is the region's permissive perception contribution on this plane. ⚠️ **`GB 15084` as a
  heavy-vehicle blind-spot mandate is VENDOR-SOURCED ONLY and is NOT published here as a
  requirement (`G1085-5`).**
- **LATAM** — 🔴 **no artefact, measured: 0 repos across 5 query shapes in Spanish and Portuguese.**
  The region's contribution is a **bill**, and a committee has downgraded its sensor to a sticker —
  see `intel/market.md`. **The platform tier here is Traccar on a Brazilian fleet, today.**
- **Global** — `G1081-6` (installed-base figures for the non-Moodle platform tier) is inherited
  from the fleet's `education` KB, is unrelated to this plane, and was **again not touched**
  (`G1085-6`).

## 🛣️ New on 2026-12-12 (thirty-first pass, pase 41) — the **lane-keeping conformance** category: the platform tier is **not empty, and what occupies it belongs to the VOLUNTARY scheme** — the assessing body ships its own rating model as Apache-2.0 while the mandatory type-approval test has no platform, no product and no open implementation

**The category a studio would expect here** is an ELKS homologation-evidence manager: load
a test run, check it against Reg. (EU) 2021/646's criteria, emit the type-approval pack.
**It does not exist, open or closed, and this pass could not find a commercial one
either** (`G1084-7`).

### What DOES occupy the tier — verified 2026-12-12, every row resolved live

| platform | repo / home | ★ | licence | what it manages | scheme |
|---|---|---|---|---|---|
| **Euro NCAP 2026 rating model** | `github.com/Euro-NCAP/euroncap_rating_2026` | 6 | **Apache-2.0** | the 2026 Lane Departure scoring matrices, verification-test-outcome → score mapping, lateral-velocity bands | **VOLUNTARY** (consumer rating) |
| **eu-law-lean** | `github.com/ValentinStrach/eu-law-lean` | 17 | **Apache-2.0** | GSR2 applicability: does row C3 bind this vehicle, from when | mandatory (**scope only, not performance**) |
| **Autoware ADAS dashboard** | `github.com/autowarefoundation/adas-dashboard` | 27 | **Apache-2.0** | ADAS recordings + review UI | neither — engineering tooling |
| **legalize-eu** | `github.com/legalize-dev/legalize-eu` | 39 | `NOASSERTION` | the regulation's text as versioned Markdown | mandatory (**text only**) |
| **air-gapped-legal-mind** | `github.com/automotive-ai/air-gapped-legal-mind` | 6 | **MIT** | offline legal-document corpus; holds `32021R0646R01` | mandatory (**text only**) |

🥇🥇🥇 **THE CATEGORY'S DEFINING FACT: THE OPEN PLATFORM TIER SERVES THE SCHEME THAT IS NOT
BINDING.** Euro NCAP is voluntary — a star rating on a poster, with real commercial force
and no legal force. Reg. (EU) 2021/646 decides **market access**. **The body that runs the
voluntary scheme publishes its scoring model, versioned, Apache-2.0, maintained
(2026-12-03). The mandatory scheme's conformance test is published by nobody.**
⇒ **For a studio this is the clearest platform-tier opportunity on any plane in this KB,
because the hard part is already open: the criteria, the matrices and the scoring shape all
exist — against the wrong scheme.** Recipe `P615` ports the shape; `P617` is the gate.

⚠️🔴 **AND DO NOT PORT THE NUMBERS.** Euro NCAP bands lateral **velocity** (`0.3 m/s`,
7 occurrences in `data_model.py`). 2021/646 gates lateral **excursion** (`0.3 m` past the
marking, at `72 km/h ± 1`, override `≤ 50 N`). **Same numeral `0.3`, different dimension.**
A port that carries the structure and keeps the constants produces a conformance tool that
is confidently wrong. `unit_conflation()` in `compose/code/p1084-layer-gate/` refuses the
comparison; 11 assertions cover it.

### What a studio can actually customise here, by region

- **EMEA** — the only region with the duty, the number and the method. Start from
  `eu-law-lean` for **scope** (who, when) and Euro NCAP's model for **shape** (how a test
  outcome becomes a verdict). Build the 2021/646 criteria layer; it is the missing piece.
- **North America** — **no federal lane-keeping mandate exists**, so there is no
  conformance product to build. The sellable work is the **licence-and-terms determination
  on `commaai/*`**: `MIT` in the field, binding conditions in `docs/SAFETY.md`, enforced by
  server ban and trademark. Any US fleet or supplier building on openpilot needs that
  written down, and `spdx_id` will not produce it.
- **APAC** — **`GB 47955-2026`, China's first mandatory national standard for L2 combined
  driving assistance, was released 2026-06-27 and takes effect 2027-01-01** for M and N
  categories, with a `basic single-lane assisted driving` class. ⇒ **A platform-tier
  category opens in APAC in nineteen days and has no open member.** ⚠️ Its clause-level
  requirements were **not** obtained (`G1084-4`).
- **LATAM** — no instrument found (`G1084-10`). The region's contribution here is
  **supply**: `LaneATT`, MIT, authored at UFES Brazil per its own README. **The LATAM
  argument on this plane is "you already build the perception layer", not "you inherit the
  duty".**

### ⚠️ Declared on this section

**No platform was installed or run** (`G1084-2`). **`G1081-6` — the installed-base figures
for the non-Moodle platforms inherited from `education` — remains open for a third
consecutive pass and was again not touched** (`G1084-11`); it is unrelated to this plane,
which is precisely why it keeps being skipped, and it should be scheduled on a pass that
does not pick a new plane.

## 🫧 New on 2026-12-12 (thirtieth pass, pase 40) — the **brake-particle compliance** category: the platform tier for this duty is **ZERO**, and the zero is not a gap in open source — **it is a gap in the market**, because the thing a platform would manage is a dynamometer booking and a PDF

**What a platform would have to do, and why none exists.** Euro 7's brake PM₁₀ duty produces exactly
one artefact per brake variant: **a test-house report**. There is no fleet of devices to manage, no
stream to ingest, no register to file to, no certificate to renew. 🔴 **Searched: `UN R179` **0**
repositories, `GTR 24 brake` **0**, `brake emission factor` **0**, `PM10 brake` **0**. No brake
dynamometer bench software exists in the open at all — proprietary, academic or otherwise
(`G1083-11`).** ⇒ **The platform tier is empty because the duty is too small to platform. Anyone
proposing "a brake-emissions compliance platform" is proposing a document store.**

🥇 **The honest commercial read: the platform opportunity on this plane is NOT the duty, it is the
EVIDENCE TRAIL AROUND the duty** — which brake variant, on which vehicle configuration, tested on
which cycle, under which of the two measurement regimes (GTR 24 before the substitution,
R179 after), yielding which number against which of the **four** limits. That is a data-model problem
on a platform a client already runs. The tier below is where it lands.

### Where a brake-PM evidence trail can actually live — verified 2026-12-12

| platform | repo | licence (API) | ★ | why it is the right host |
|---|---|---|---|---|
| Traccar | [traccar/traccar](https://github.com/traccar/traccar) | **Apache-2.0** | 8,305 | Mature self-hostable fleet/telematics platform, 200+ device protocols. **The one row here that is both permissive and production-grade.** Brake-variant and test-report metadata attach to the vehicle record it already owns |
| Odoo | [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ `NOASSERTION` | 56,445 | ERP with a Fleet app; the natural home for a supplier-side evidence register (type approval ↔ part number ↔ purchase order). 🔴 **The badge is unreadable — Odoo's split Community/Enterprise licensing is exactly what `NOASSERTION` hides. Resolve before quoting** |
| OpenRemote | [openremote/openremote](https://github.com/openremote/openremote) | — | — | Asset/IoT management platform, used for fleet and mobility deployments. ⚠️ **`search/repositories` returned **422** for it while `git ls-remote` confirms it LIVE (`N351c`) — so stars and licence are deliberately left blank here rather than guessed** |
| Eclipse Kuksa | [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **Apache-2.0** | 86 | In-vehicle VSS broker. Included to mark a boundary, not an opportunity: **there is no brake-particulate VSS signal to broker** |
| VEIN | [atmoschem/vein](https://github.com/atmoschem/vein) | ⚠️ `NOASSERTION` → **MIT** | 51 | The closest thing to a *domain* platform: a full vehicular emission-inventory system, LATAM-authored. **Use it for the city/fleet question, never for the type-approval question** |
| EPA MOVES | [USEPA/EPA_MOVES_Model](https://github.com/USEPA/EPA_MOVES_Model) | 🔴 `NOASSERTION` | 109 | The North American reference inventory model. 🔴 **Licence names "the GPL" with no version — unusable until the owner says which (`N343`)** |

**6 platforms. 1 permissive and production-grade (Traccar). 1 with a 56,445★ badge nobody can read.
1 the search API cannot even see. 2 that are the right tool for the wrong question. 1 legally stuck.**

📌 **Category conclusion, and it is a new shape for this file: this is the first category where the
right advice is "do not build a vertical platform". The deliverable is a data model and an evidence
pack on a platform the client already has — `P611` — and the reason that is worth money is in
`intel/market.md`: the duty went live thirteen days ago and its own limit ladder has a five-year hole
in it.**

## 🧠 New on 2026-12-08 (twenty-third pass, pase 33) — the **driver-state monitoring** category: the platform tier is **real, large and overwhelmingly AGPL**, and the one place a DMS event can lawfully land is **Apache-2.0 with 8.284★**

**Why this category looks the way it does.** A DDAW/ADDW warning is consumed in the cabin and then, for a fleet,
**somewhere else**: a telematics back end that records the event, scores the driver and triggers coaching. The
in-cabin half is type-approval work. **The back-end half is a platform-integration engagement, and that is the
part Globant can win this quarter.** The tier below is mature — these are running systems, not demos — but
**five of the eight most relevant platforms are AGPL-3.0 or GPL-3.0**, which for a client that wants to ship a
hosted service is the whole decision.

### The platform tier — **8 real platforms**, every licence byte-read this pass, every URL probed ALIVE

| Platform | Repo | Licence (byte-read, bytes · sha256-12) | ★ | Pushed | Role, and the catch |
|---|---|---|---|---|---|
| **Traccar** | [traccar/traccar](https://github.com/traccar/traccar) | 🥇 **Apache-2.0** 11.358 B · `cfc7749b96f6` | 8.284 | 2026-12-08 | **The one permissive landing zone for a DMS event.** Mature GPS/telematics server; add the driver-state event type and the scoring layer |
| **Autoware** | [autowarefoundation/autoware](https://github.com/autowarefoundation/autoware) | 🥇 **Apache-2.0** 11.357 B · `c71d239df917` | 12.304 | 2026-12-08 | The AD stack to host an in-cabin perception node permissively |
| **openpilot** | [commaai/openpilot](https://github.com/commaai/openpilot) | 🥇 **MIT** 1.059 B · `716ce815a046` | **64.342** | 2026-12-08 | The only platform here that **already ships driver monitoring in production vehicles** |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ 43.529 B · `abc09dad5f84` — GitHub **NOASSERTION**; file opens *"please see the COPYRIGHT file"* | **56.375** | 2026-12-08 | Fleet module = the vehicle/driver master data a DMS programme needs. **Resolve the licence before you quote** |
| **OpenRemote** | [openremote/openremote](https://github.com/openremote/openremote) | ⚠️ 172.958 B · `c6b373c3f20f` — composite, `GNU GENERAL PUBLIC LICENSE` heading + 4 `AFFERO` hits | n/a — **search 422, repo verified alive by `ls-remote`** | HEAD `752c4bded06e` | IoT/asset platform for fleet telemetry; **no channel yields an SPDX id** (see `N260`) |
| **Fleetbase** | [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | 🔴 **AGPL-3.0** 34.353 B · `cf968c541adc` | 5.105 | 2026-12-08 | Modular fleet/TMS. Strong fit, **copyleft reaches a hosted service** |
| **Frappe HR** | [frappe/hrms](https://github.com/frappe/hrms) | 🔴 **GPL-3.0** 34.916 B · `f333043685c8` — file is **lowercase `license.txt`** | 9.220 | 2026-12-08 | Driver rostering / hours — the HR side of a fatigue programme |
| **Ultralytics** | [Ultralytics/ultralytics](https://github.com/Ultralytics/ultralytics) | 🔴 **AGPL-3.0** 34.523 B · `0d96a4ff68ad` | **64.088** | 2026-12-08 | The detector the hobby tier reaches for by default. **AGPL on 64k★ is the single most common licence accident on this plane** |

🥇 **THE CATEGORY'S DECISION, IN ONE LINE.** **`traccar/traccar` (Apache-2.0) + `mediapipe` (Apache-2.0) is the
only pairing in this file that gets a fleet driver-state programme from camera to dashboard without copyleft and
without a non-commercial weight** — and it is the spine of `P562`. Every AGPL row above is a better product and a
worse engagement, and the difference is not technical.

⚠️ **TWO LICENCES IN THIS TABLE CANNOT BE REDUCED TO AN SPDX ID, AND I AM NOT GUESSING THEM.** `odoo/odoo`
(43.529 B, GitHub `NOASSERTION`, opens by deferring to a separate `COPYRIGHT` file) and `openremote/openremote`
(172.958 B composite). **Both are listed with the bytes and the hash and no SPDX claim.** Odoo is widely
described as LGPLv3 and OpenRemote as AGPLv3; **this pass did not verify either, so neither is written as fact.**

🔴 **`openalpr/openalpr` was considered and REJECTED, which is worth recording rather than omitting.**
**AGPL-3.0** (34.520 B · `57c8ff33c9c0`), **11.498★** — and **last pushed 2024-01-11**, i.e. **dormant for
23 months**. It is the reflex answer for "open-source vision in a vehicle" and on this plane it is both the
wrong licence and an unmaintained one.

## 🚦 New on 2026-12-08 (twenty-second pass, pase 32) — the **intelligent speed assistance** category: the platform tier is **large, mature and almost entirely COPYLEFT**, and the two biggest members cannot be read from their licence badge at all

**Why this category looks unlike the rest of the KB.** On a normal plane the platforms are vertical business
systems (an ERP, a DMS, a workshop tool) and the question is whether one can be customised. Here the duty's
input is a public database, so **the platforms that matter are the OpenStreetMap toolchain** — the editors
that collect speed limits, the engines that serve them, and the logistics platforms that would consume them.
**They are big, actively maintained, and the licence tier is the problem rather than the maturity tier.**

### The platform tier — eight real platforms, every licence byte-read, every URL verified ALIVE

| Platform | Repo | Licence (byte-read) | ★ | Pushed | Role, and the catch |
|---|---|---|---|---|---|
| **Valhalla** | [valhalla/valhalla](https://github.com/valhalla/valhalla) | 🥇 **MIT** — but see below: `LICENSE.md` is a **44-byte pointer**, the grant is in `COPYING` (1.135 B · `8bdb14aebb00`, **three copyright holders**) | **6.522** | 2026-12-07 | Routing engine over OSM. **GitHub reports `NOASSERTION` — and the cause is the pointer file** |
| **OSRM** | [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | 🥇 **BSD-2-Clause** — 1.297 B · `df207517bc08`, found **only at `LICENSE.TXT` (UPPERCASE extension)** | **8.276** | 2026-12-06 | Routing engine over OSM. **The most permissive large base in the category** |
| **StreetComplete** | [streetcomplete/StreetComplete](https://github.com/streetcomplete/StreetComplete) | **GPL-3.0** — 35.147 B · `8ceb4b9ee5ad` (**2 B under canonical; cause located below**) | **5.181** | 2026-12-07 | The Android/iOS editor through which speed limits are actually **collected**. Copyleft |
| **iD editor** | [openstreetmap/iD](https://github.com/openstreetmap/iD) | **ISC** — 744 B · `529e9838cff9` | **3.944** | 2026-12-07 | The browser editor where `maxspeed` is tagged. **Permissive, and the one WizoneDE extends** |
| **Overpass API** | [drolbr/Overpass-API](https://github.com/drolbr/Overpass-API) | **AGPL-3.0** — 34.520 B · `57c8ff33c9c0` at `COPYING` | 950 | 2026-02-19 | The query engine for live OSM. ⚠️ **AGPL *and* rate-limited — issue #395 rejects it for production for the second reason, and the first matters more** |
| **Fleetbase** | [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | **AGPL-3.0** — 34.353 B · `cf968c541adc`, **Markdown-reformatted** | **5.098** | 2026-12-07 | Logistics OS — the plausible host for a fleet speed-compliance programme. **AGPL: network copyleft** |
| **OSM Legal Default Speeds** | [westnordost/osm-legal-default-speeds](https://github.com/westnordost/osm-legal-default-speeds) | **BSD-3-Clause** 1.500 B · `e8af0c5c435b` — **data CC BY-SA 2.0** | 31 | 2026-02-04 | Not a platform but the **rule base every platform above lacks** |
| **NAPCORE tools catalogue** | [napcore-tools/web-awesome_napcore_tools](https://github.com/napcore-tools/web-awesome_napcore_tools) | **MIT** 1.130 B · `15b39ca85980` | 8 | 2026-12-03 | The institutional index of European mobility-data tools |

### 🥇🥇 TWO LICENCE MODES FOUND IN THE TOP TWO PLATFORMS, 14.798★ BETWEEN THEM, AND EACH WOULD HAVE BEEN PUBLISHED WRONG

**Mode A — the POINTER licence, and it explains `NOASSERTION`.** `valhalla/valhalla`'s `LICENSE.md` is
**44 bytes** and its entire content is *"For license information see [here](COPYING)"*. **GitHub's classifier
reads that file and reports `NOASSERTION`**; the actual grant — **MIT**, 1.135 B, with **three copyright
holders** (Valhalla contributors, Mapillary AB, Mapzen) — is in `COPYING`. ⇒ ***!!! **A `NOASSERTION` BADGE
ON A 6.522★ PLATFORM WAS CAUSED BY AN INDIRECTION FILE, NOT BY AN UNCLEAR LICENCE. This retires the KB's
standing `medusajs/medusa` NOASSERTION-vs-MIT question as a CLASS: before treating NOASSERTION as a risk,
check whether the licence file is a POINTER.** And it reproduces travel-45's law that MIT's byte size tracks
the length of the copyright line — three holders here, 1.135 B.*** !!!***

**Mode B — the CASE-SENSITIVE EXTENSION, and it is a correction to this fleet's own method.** The fleet rule
is "probe a **list** of licence filenames". My list had 11 stems including `LICENSE.txt`.
**`Project-OSRM/osrm-backend` stores its BSD-2-Clause at `LICENSE.TXT` — uppercase extension — and
`raw.githubusercontent.com` is case-sensitive, so all 22 of my probes returned 404 on an 8.276★ repository
with a perfectly ordinary licence.** ⇒ ***!!! **THE PATH LIST MUST VARY THE CASE OF THE EXTENSION, NOT ONLY
THE STEM. travel-45 measured that a single filename costs you two false absences over 10.171★; this pass
measures that a single CASE costs you one false absence over 8.276★. Add `LICENSE.TXT`, `LICENCE.TXT`,
`License.txt`, `COPYING.TXT` to the list.*** !!!***

### 🥇 And a third licence result: the SAME 2-byte deficit, a DIFFERENT cause

`StreetComplete`'s GPL-3.0 is **35.147 B** against the canonical **35.149 B · `3972dc9744f6`** that this pass
reproduced twice independently. Tested the same way as the Apache case: **word counts identical (5.644 =
5.644), but four words differ — and every one is a URL edit**: `http://fsf.org/` → `https://fsf.org/`,
two instances of `http://www.gnu.org/licenses/` → `https://`, and `gnu.org/philosophy/why-not-lgpl.html` →
`gnu.org/licenses/why-not-lgpl.html`. **All substantive clauses present and verified.** ⇒ ***!!! **THREE
DISTINCT CAUSES OF A LICENCE-SIZE DEFICIT MEASURED IN ONE PASS: pure layout (Apache, −2 B, word sequence
identical), URL modernisation (GPL, −2 B, four words differ), and removed list enumerators (travel-45's
Apache, four words). **TWO OF THEM ARE THE SAME −2 BYTES WITH DIFFERENT CAUSES, SO THE SIZE DOES NOT EVEN
IDENTIFY THE CAUSE.** Only reading the clause decides** (`N251`).*** !!!***

### What a Globant engagement should actually customise here

🔴 **Not Valhalla or OSRM, and the reason is the duty, not the licence.** Both are **routing** engines: they
consume speed limits to estimate travel time. **ISA needs the limit at the vehicle's current position, with
provenance — a different query and a different evidence requirement.** Pase 30 already overlays regional mass
limits on Valhalla (`P545`); **a speed-limit overlay is NOT the same job and should not be sold as one.**

🟢 **The permissive seam is `OSRM` (BSD-2) for serving, `iD` (ISC) for the tagging-gap workflow, and
`osm-legal-default-speeds` (BSD-3) for the legal fallback — three permissive licences covering the three
stages of the chain.** ⚠️ **`StreetComplete` (GPL-3.0), `Overpass-API` (AGPL-3.0) and `Fleetbase` (AGPL-3.0)
are the mature members, and all three are copyleft — AGPL twice, which for a hosted compliance service is
the licence that bites hardest.** 🔴 **And whatever the code licence, the speed-limit data stays `ODbL` and
the legal-default data stays `CC BY-SA 2.0`** (Gate 15, `P561`).

## 🛞 New on 2026-12-07 (twenty-first pass, pase 31) — the **tyre compliance** category: the platform tier is **neither a desert nor a minefield but a THIRD failure mode this file has not recorded before** — **54 real platforms across the shop, inventory and fleet layers, and NOT ONE OF THEM CARRIES A LICENCE FILE**; the category's star ceiling is a **7★ Python/TkInter till program**, and the only platform-grade artefact on the whole plane is a **1★ government research model**

**Why this category is structurally different from every other in this file.** The tyre is governed at
**eight separate moments by four different parties**. A vertical platform therefore cannot serve "the tyre
duty" — it has to pick a duty-bearer. This file has previously recorded two platform failure modes: the
**desert** (pase 27 — no platform exists) and the **minefield** (pase 30 — platforms exist and their licences
forbid use). **This plane is the third mode: the platforms exist, they are numerous, they are small, and they
are SILENT — no licence file at all, so there is nothing to accept and nothing to refuse.**

| Layer | Query | Platforms | Star ceiling | Licence state |
|---|---|---|---|---|
| Workshop / till | `tire shop management system` | **19** | 7★ — [2mohsen/Tire-Shop](https://github.com/2mohsen/Tire-Shop) (Python + TkInter) | 🔴 **NONE** |
| Distribution / stock | `tyre inventory management` | **29** | 2★ — [Manage4all/inv_man](https://github.com/Manage4all/inv_man) | 🔴 **NONE** |
| Fleet | `fleet tyre management` | **6** | 🔴 **0★ on all six** | 🔴 **NONE on all six** |
| Retread production | `retreading tyre` | **7** | 1★ | 🔴 **NONE** |
| End-of-life / recovery | `end of life tyre recycling` | **2** | 5★ — [Aliapur/Wiki](https://github.com/Aliapur/Wiki), push **2017** | 🔴 **NONE** |
| **Total** | — | **63** | **7★** | 🔴 **Zero licensed platforms on the entire plane** |

### 🥇 What this means for an engagement, stated as a decision rather than an observation

1. 🥇 **THERE IS NO "START FROM SOMETHING THAT ALREADY WORKS" OPTION ON THIS PLANE, AND THAT IS A FINDING, NOT
   A FAILURE OF SEARCHING.** 63 platforms, 0 licences, 7★ ceiling. **The model this file is built on — adopt a
   running open system and add the agentic layer above it — does not apply here.** ⇒ **Scope the tyre work as
   a module ON an existing platform from another layer of this KB, not as a tyre platform.** The realistic
   hosts are the ones this KB has already verified permissive: a **fleet/telematics** base for moments 4–5
   (pressure, tread) and an **ERP** base for moments 3 and 7 (label records, ELT tonnage).
2. 🥇 **THE ONLY PLATFORM-GRADE ARTEFACT ON THE PLANE IS A GOVERNMENT RESEARCH MODEL, AND IT IS EUPL.**
   [rivm-syso/tyre-friction-abrasion-emission](https://github.com/rivm-syso/tyre-friction-abrasion-emission) —
   **EUPL-1.2, 13,829 B / `2684098cbd75`, pushed 2026-08-31**, by **RIVM** (Netherlands). It is the only thing
   on the plane with institutional provenance. ⚠️ **EUPL-1.2 is copyleft: read it, cite it, re-derive against
   it — do not embed it in a client's closed product.**
3. 🟢 **THE LABEL GENERATORS ARE THE EXCEPTION AND THEY ARE GENUINELY ADOPTABLE.** Three, all permissive, all
   byte-read: **BSD-3-Clause 1,513 B / `bfe2fa047ce3` (7★)**, **MIT 1,061 B / `3881c4d9cdf1` (6★)**, **MIT
   1,073 B / `8442d2a29efc` (3★)**. ⚠️ **All three render the pre-2026 label.** `COM(2026) 565` replaces
   **Annex III**, makes the **QR code compulsory**, drops the supplier's EPREL label-image upload — **and
   proposes to REMOVE the labelling obligation from vehicle dealers altogether** (`N234`). ⇒ **Do not sell a
   dealer-facing label tool: the Commission has proposed to delete that duty.** Sell the supplier/EPREL side.
4. 🔴 **AND THE CATEGORY'S COMMERCIAL TIER IS INVISIBLE TO THIS METHOD, WHICH IS WORTH SAYING OUT LOUD.**
   Tyre-management software is sold (fleet TPMS/tread services, retread plant MES, ELT compliance reporting),
   but **no market-size figure for it was located** — see `intel/market.md`. **The open census measures the
   open tier only; the absence of open platforms is NOT evidence that the category is unserved.**

### 🔴 Declared gaps for this category

- 🔴 **Zero licensed platforms, proved by census not by sampling** — but **the 63 repositories were NOT each
  probed for a licence file individually**; the licence state is from `search/repositories` metadata
  (`license: NONE`) across the result sets, with **byte-level probes run only on the artefacts named in
  `agents/top.md` and `repos/foundations.md`.** ⚠️ **Published as a metadata-level result, not a byte-level
  one** (`1075-G7`).
- 🔴 **No platform anywhere models the tyre's lifecycle** — no approval record, no label record, no statutory
  tread minimum, no retread generation count, no disposal destination. **Inferred from descriptions and
  census, not from opening data models** (`1075-G6`).
- 🔴 **`tyre digital product passport` → 0 repositories**, against an ESPR preparatory study that (per a vendor
  reading) proposes **RAIN RFID** as the tyre DPP's data carrier. **The study itself was not read** (`1075-G8`).
- 🔴 **No APAC or LATAM platform.** The only APAC-facing artefact on the plane is a **3★ MIT** offline monitor
  for **Indian JK Tyre Treel** sensors. **Brazil's ELT system — which physically works at >95 % — has no open
  platform, no API and no schema; the duty's output is a tonnage declaration to IBAMA** (`N241`).

## 🏋️ New on 2026-12-07 (twentieth pass, pase 30) — the **heavy-vehicle mass & dimension compliance** category: the platform tier is **a licence minefield rather than a desert** — the two most-starred systems on the plane are **PolyForm Noncommercial (211★)** and **BUSL-1.1 (198★)**, the only permissively-licensed weighbridge application has **1★**, and the US federal agency's own 444★ flagship has **no licence file at all**

**What a platform would have to do here:** hold a fleet's vehicle configurations (axle counts, spacings,
tare), apply the **mass and dimension limits of the governing jurisdiction** (gross, combination, per-axle,
height/width/length), screen a planned load **before departure**, route it on a graph that respects posted
and bridge limits, raise a **special permit** application where the load exceeds them, and retain the
weighbridge or WIM evidence. **No single open-source system does more than two of those.**

| Tier | What exists | ★ | Licence (byte-read) | Verdict |
|---|---|---|---|---|
| **TMS, best-known** | [`emoss08/Trenova`](https://github.com/emoss08/Trenova) | 198 | 🔴 **BUSL-1.1** — 4,454 B / `145bf5f13a94`; Change Date **2026-11-16**, Change License **GPL-2.0-or-later** | **Usable, with a date-sensitive caveat that pase 29 half-stated.** Versions distributed up to 2026-11-16 are now GPLv2+; **commits after it are BUSL again** (`N219`). The file still reads *"not an Open Source license."* **Pin a commit, record its date, keep the licence text.** |
| **TMS, most-starred** | [`suxrobGM/logistics-app`](https://github.com/suxrobGM/logistics-app) | **211** | 🔴🔴 **PolyForm Noncommercial 1.0.0** — 5,022 B / `db87c204820e` | ⛔ **DO NOT BUILD ON IT.** GitHub serves `NOASSERTION`; it is **non-commercial only**. The most dangerous row on the plane: a complete, modern, actively-pushed TMS (2026-11-15) that cannot be used in a client engagement. |
| **TMS, permissive** | [`fossabot/open-tms`](https://github.com/fossabot/open-tms) | 27 | 🟢 **MIT** — 1,099 B / `81afb837724a` | **The only genuinely permissive TMS found.** ⚠️ Last push **2020-12-22** — six years stale. Useful as a data model, not as a running system. |
| **Weighbridge** | [`ImagicSolution123/Weighbridge-Software`](https://github.com/ImagicSolution123/Weighbridge-Software) | 1 | 🟢 **Apache-2.0** — 11,357 B / `c71d239df917` | 🥇 **The only permissively-licensed weighbridge application on GitHub** (`weighbridge software` → `total=27`, almost all unlicensed). 1★, last push 2022. **Tiny, but it is the plane's only open instrument-side artefact.** |
| **Fleet module on an ERP** | [`OCA/fleet`](https://github.com/OCA/fleet) | 63 | **AGPL-3.0** (metadata) | The Odoo Community Association fleet modules — pushed **2026-12-04**, genuinely maintained. **AGPL-3.0 is the constraint**: fine for an internal deployment, a real decision for a SaaS product. |
| **Fleet module on an ERP** | [`JayVora-SerpentCS/fleet_management`](https://github.com/JayVora-SerpentCS/fleet_management) | 24 | 🔴 **NO LICENCE** | Odoo fleet management, pushed 2026-11-19. Live and unusable. |
| **Institutional** | [`usdot-fhwa-stol/carma-platform`](https://github.com/usdot-fhwa-stol/carma-platform) | **444** | 🔴 **NO LICENCE** — 12 probes | FHWA's flagship. **97 repositories in the org, none on this plane, and the flagship is unlicensed** (`N225`). Reference only. |

### The customisable bases that are real systems, as this file is for

Because nothing above is both permissive and maintained, the realistic route is **an AI layer over a
general-purpose platform**, which is this file's model:

- **[Odoo](https://github.com/odoo/odoo)** — **GPL-3.0 / LGPL-3.0** (community edition). With `OCA/fleet`
  above it, the closest thing to a running fleet system with an ERP underneath. Copyleft; scope accordingly.
- **[ERPNext](https://github.com/frappe/erpnext)** — **GPL-3.0**, and Frappe publishes an **automotive
  manufacturing** positioning for it. Same copyleft caveat. ⚠️ Note education p1073's finding that a Frappe
  repository served a **19-byte** `license.txt` naming GPL v3 without its text — **byte-read Frappe licences
  in lowercase, both stem and extension** (and see `1074-R2`).
- **[Krayin CRM](https://github.com/krayin/laravel-crm)** — **MIT**, and **[Huly](https://github.com/hcengineering/platform)**
  — **Apache-2.0**: the two permissive general bases surfaced by the mandated vertical search. Neither is
  automotive, but both are permissive, which on this plane is the scarce property.
- ⛔ **No automotive-specific open-source ERP or CRM under MIT/Apache was found**, in either the mandated
  search or the repository sweeps. Stated as an absence rather than filled with a near-miss.

### 🔴 The category's structural verdict

**On this plane the platform question is not "which platform" but "which licence".** Four of the seven rows
above are unusable for a commercial engagement — two for having no licence, one for being non-commercial, one
for being copyleft-by-choice — and the two most-starred are the two most likely to be adopted by mistake.
⇒ **The first deliverable in any engagement on this plane is a licence audit of the candidate base, byte-read
at a pinned commit. `P549` is that audit as a billable artefact.**

## 🪪 New on 2026-12-07 (nineteenth pass, pase 29) — the **road transport operator licensing** category: for the **first time in this file the best platform on the plane is one whose licence changed by the calendar** — the obligee's own system is MIT and 215 MB, and the EU register that can revoke a licence has **no platform, no client and no schema**

**What a platform would have to do here:** hold an undertaking's **establishment**, **good repute**, **financial standing** and **professional competence** evidence (EU: Reg (EC) 1071/2009), or its **registration + continuous safety rating** (US: USDOT/MC, CSA), keep it current against a register that scores the firm, and survive an audit. **Three of the four tiers below exist. The one that decides the licence does not.**

| Tier | What exists | Licence | Verdict |
|---|---|---|---|
| **The TMS / operations platform** | [emoss08/Trenova](https://github.com/emoss08/Trenova) — *"AI-driven asset based Transportation Management System"*, **199★**, pushed 2026-12-03 | 🔴→⚠️ **BSL 1.1, 4,454 B / `145bf5f13a94`; `Change Date` 2026-11-16 PASSED ⇒ GPL-2.0-or-later** | ⚠️ **The functional base, and it is copyleft as of 21 days ago.** Fine for an internal platform; **not** for a proprietary client deliverable |
| **The obligee's own licensing system** | [dvsa/vol-app](https://github.com/dvsa/vol-app) — Vehicle Operator Licence application, **~215 MB PHP**, pushed **2026-12-06**, **3★** | 🟢 **MIT**, 1,090 B / `d45268efc3e9` | 🥇 **The only public example on Earth of what this system contains. Read it as the domain model, do not deploy it** |
| **The compliance-knowledge layer** | [x3allamerican/skills](https://github.com/x3allamerican/skills) — **100 Agent Skills**, 12 tiers, `v1.0.0`, **5★** | 🟢 **Apache-2.0, 11,357 B / `c71d239df917` — CANONICAL** | 🥇 **The customisable AI layer this file exists to find — already written, already permissive, US-only** |
| **The register integration** | [stoix-dev/antt-webservices-postman](https://github.com/stoix-dev/antt-webservices-postman) (ANTT CIOT + **RNTRC** + open data, 2026-09-13) · [arthurtyukayev/python-safer](https://github.com/arthurtyukayev/python-safer) (36★, 2025-01-04) | 🟢 **MIT** 1,079 B / `908e8a10ab15` · **MIT** 1,063 B / `cadc7ad1a941` | 🟢 **Brazil current, US 10 months stale.** Both are wrappers around a *lookup*, not clients of a register |
| **The EU register (ERRU)** | **NOTHING.** `ERRU road transport undertakings` **0**, `ERRU register` **0**, `operator licence self service` **0**, `OLBS operator licence` **0** | — | 🔴 **The tier that decides whether a European haulier may trade is EMPTY, and the formula behind it is PUBLISHED** (Implementing Reg (EU) 2022/695, Annex) |
| **Commercial** | DVSA/ERRU-facing compliance vendors; FMCSA filing agents; Samsara / Motive / Geotab on the safety-score side | — | ⚠️ Closed, real. `x3allamerican/skills` even ships a `samsara-vs-motive-vs-geotab-comparison` skill |
| **The adjacent ERP/TMS bases** (for the operations half, not the licence half) | Apache **OFBiz** (Apache-2.0) · **Odoo** Community (LGPL-3.0, has Fleet) · **Fleetbase** · **ERPNext** | ⚠️ mixed | ⚠️ **Licences NOT byte-read this pass — carried as a gap.** OFBiz is the only confirmed-Apache base of the four |

### 🥇 The platform finding: the best base on this plane is the one whose answer expires

Every other category in this file has a stable answer. This one does not. `Trenova` is **BSL 1.1 with a Change Date that has already fired**, which means:

- **Before 2026-11-16:** non-production use only. Unusable for a client engagement.
- **On and after 2026-11-16:** GPL-2.0-or-later for `main`. Usable, **copyleft**.
- ⚠️ **Per version, unknown** — `LICENSE` did not resolve at four probed tags, and the licence itself says the date *"may vary for each version."*

⇒ **OPERATIONAL RULE FOR THIS CATEGORY, AND IT IS NEW: re-read `Trenova`'s `LICENSE` on the day you commit to it, and record the bytes and sha256 in the engagement file. The correct answer to "is this open source?" changed once with no commit and may change again per version.**

### 🔴 The gap worth more than everything above

**The register is the licence.** In the EU, an undertaking's standing lives in a **national register interconnected through ERRU**, and its **risk rating** — the common formula is published in the Annex to **Commission Implementing Reg (EU) 2022/695** — targets the checks that can end in loss of good repute and withdrawal of the licence. **Commission Implementing Decision (EU) 2026/907 (27 Apr 2026)** sets the standard form for recording exactly those risk-triggered checks.

**And there is no open implementation of any of it.** Six independent zero-counts; six dead negative controls; the Annex itself **unread this pass because `eur-lex.europa.eu` returned HTTP 000**.

⇒ 🥇 **This is the clearest "published formula, no implementation" gap this file has recorded. The regulator did the hard part in public and nobody built it. It is a ~5-field data model plus an arithmetic formula, and it decides a licence.**

## 🎓 New on 2026-12-06 (eighteenth pass, pase 28) — the **driver training & testing** category: the platform tier is **enormous, unlicensed and worthless**, the state's tier is **MIT and production-grade**, and the register tier is **zero** — the widest three-way split this file has recorded

**The category's business objects:** the accredited provider, the instructor, the curriculum, the candidate's progress, the test slot, the result, and the register that proves any of it.

### 🥇 THE PLATFORM FINDING: THE CATEGORY'S OWN NOUN IS A CODING-COURSE EXERCISE, IN THREE LANGUAGES
| Platform query | Repos | Star ceiling | Licences | What it actually is |
|---|---|---|---|---|
| `auto-ecole` | **1,092** | **4★** | almost none | 🀄 French university coursework — *"Projet de Gestion de Projet Informatique de 3ème année"* — plus `GrandTheftAutoEcole`, an OpenGL graphics pun |
| `autoescola` | **724** | **4★** | almost none | 🀄 Brazilian course exercises — the top hit says *"Este projeto foi criado no curso React Profissional"* |
| `驾校` | **695** | — | — | 🀄 Contaminated at the top by `Dujltqzv/Some-Many-Books` (**26,973★**), fifth fleet confirmation; the on-plane remainder is Springboot/SSM student booking systems |
| `driving school management` | **563** | **32★** | GPL-3.0 or none | ⚠️ `Ayushx309/DrivePulse` (32★ GPL-3.0, 2026-06-25) is the best of them, then `驾校培训管理系统` at 25★ and a long tail of PHP/HTML term projects |
| `driving instructor` | **388** | **9★** | mostly none | ⚠️ Lesson-scheduling apps, one `esx_drivingschooljob` FiveM roleplay script, one `rag-driving-instructor` at 3★ |

⇒ 🔴 **There is no Odoo of this category, and the reason is structural: the private provider's software is a CRM with no regulatory surface, so it is the exercise a student writes in a weekend and nobody maintains. A four-figure repository count with a single-digit star ceiling is the signature — read the ceiling, not the count** (`N200`).

### 🥇 THE REAL PLATFORM IS THE REGULATOR'S, AND IT IS MIT
| What it covers | Platform | Licence | Verdict |
|---|---|---|---|
| **Conducting the test and recording the result** | [dvsa/des-mobile-app](https://github.com/dvsa/des-mobile-app) + the **19-repository MES family** (17 MIT) | **MIT**, 1,090 B (3 distinct texts, `N188`) | 🥇 **A production examining platform, published, actively developed, ~370 live branches, releases to 4.41.0, and under 30 stars across the whole stack** |
| **The data model of a regulated assessment** | `@dvsa/mes-test-schema` **3.56.0** (npm) | **MIT** metadata; 🔴 no `LICENSE` file, source repo not public | 🥇 **28 statutory categories incl. `CPC`, `ADI2`, `ADI3`. Conform to it; do not redesign it** (`P535`) |
| **Operator licensing** (the adjacent professional gate) | [dvsa/vol-app](https://github.com/dvsa/vol-app) | **MIT**, 1,090 B | 🟢 Pushed **2026-12-06**, the morning of this pass |
| **National question banks as data** | 8 repositories, 6 of them pushed in the last 5 months | MIT ×5, GPL-3.0 ×1, CC-summary ×1, none ×2 | ⚠️ **Permissive over content they do not own — except one** (`N190`, `N191`) |

### 🔴 What does not exist, stated so the silence is not read as coverage
- **No accreditation platform, in any region.** `driving instructor accreditation registry` **0**; `training provider registry FMCSA` **0**; `ELDT entry level driver training` **0**. The US duty turns on a federal register with **no open tooling of any kind** — and the `CDL training school` tier is **6 repositories, all 0★, all unlicensed, five pushed in 2026** with descriptions like *"using AI front desk"*.
- **No booking interface, anywhere.** `test centre booking API government` **0** — and in Great Britain third parties were **banned from booking or managing tests on a candidate's behalf from 2026-05-12**, which makes the measured 61★/40★/23★/16★ scraper tier unproductisable in its largest market (`N194`).
- **No statutory record-keeping platform for the accredited provider.** `driver training LMS compliance` **0**, against India's **Form 11A** five-year accreditation with biometric attendance and online records, and the US **49 CFR 380.719** 30-day reporting and audit duty.
- **No open artefact for the autonomous instructor** — the actor **Brazil's Resolução 1.020/25 created on 2025-12-01** by removing the mandatory school while keeping both exams (`P539`).
- **No verifier for the supervised-hours logbook**, in a regime covering most of Australia and much of North America — but **there is a published generator of fake ones**, unlicensed (`liamzebedee/logbookgen`).

## ☣️ New on 2026-12-06 (seventeenth pass, pase 27) — the **dangerous-goods compliance** category: for the **first time in this file the platform tier is NOT empty and NOT commercial-only** — the European Union publishes its own gate platform under Apache-2.0, and the thing missing is not a platform but **a licensed copy of the dangerous goods list**

**The Odoo-shaped question for this plane:** is there a running open-source system that can be customised with an AI layer to answer *"may this load travel, with which document, on which route?"* **Measured answer: yes for the TRANSPORT of the declaration, no for its CONTENT — and that split is the commercial opportunity.**

| Category | What was searched | Verdict |
|---|---|---|
| **National regulatory-information gate** | `eFTI`, and the EU's own project org | 🥇 **A REAL, INSTITUTIONAL, APACHE-2.0 PLATFORM:** [EFTI4EU/reference-implementation](https://github.com/EFTI4EU/reference-implementation) — 626 files, gate core + registry of identifiers + eDelivery connector + **a platform-and-gate simulator**, 40 live branches, pushed **2026-11-26**. Written by the member states who must operate it. ⚠️ **Explicitly not for production as-is; auth model explicitly minimal** |
| **Dangerous Goods Declaration standard** | `dangerous goods declaration`, `dangerous goods API` | 🥇 **[OpenDGD](https://github.com/NCB-Hazcheck/opendgd) v1.0 — CC BY 4.0 spec + Apache-2.0 reference code**, 29,700 B JSON Schema, 24 `$defs`, DOCX form template, renderer CLI, governance document. **A genuine open standard with a published conformance process** |
| **Roadside / authority query platform** | DATEX II, `dangerous goods` | ⚠️ **Exists and is unlicensed:** [dgtina/tp1](https://github.com/dgtina/tp1), DATEX II `dangerousGoodsTransport`, nine operations including `getTransportUnitByArea`. **The interface is public; the right to use it is not** |
| **Dangerous goods list / Table A** | 6 queries (see `N177`) | 🔴 **`total_count` 0 on all six.** No platform, no dataset, no reference publication. **The one asset every system on this plane needs** |
| **Hazmat routing** | `hazmat transport routing` | 🔴 **0**, against a commercial category sized at **US$2.8 Bn (2025)**. **The largest single platform hole on the plane** |
| **DGSA / training management** | `DGSA...`, `dangerous goods driver training` | 🔴 **0 and 1.** Statutory roles in every ADR party, nil platform tier |
| **ERP / TMS with ADR support** | `open source platform automotive ERP CRM MIT Apache` | ⚠️ **No MIT/Apache automotive-specific ERP exists** — re-measured this pass, unchanged. **ERPNext** is positioned for automotive manufacturing but is **GPL-3.0**; **Odoo** is **GPL-3.0**; the MIT/Apache options ([Krayin](https://github.com/krayin/laravel-crm) MIT, [Huly](https://github.com/hcengineering/platform) Apache-2.0) are general-purpose. **None ships ADR logic** |
| **Enforcement checklist** | `produtos perigosos` | 🟢 **The richest regional yield on the plane and it is all enforcement-side** — ~10 on-plane repos, **0★ and no licence on every one**. See `N180` |

### 🥇 THE PLATFORM FINDING: THE EU SHIPPED THE PLATFORM AND PUT THE HARD PART IN A 1.3 MB SCHEMA ANNOTATION

The eFTI gate is not the difficulty. **The difficulty is `schema/xsd/consignment-common.xsd` — 1,303,764 bytes — which carries, inside its own `<xsd:appinfo>` annotations, a per-Member-State conformance matrix: 22,573 `<subset>` tags across 184 distinct subset identifiers spanning 26 member-state prefixes** (AT, BE, BG, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK) **plus EU01–EU06**, over **410 eFTI business terms** mapped to **295 UN/CEFACT identifiers**, of which **99 of 557 field definitions (17.8%) concern dangerous goods**.

🔴 **"One EU regulation" is in fact 184 national subsets, and the differences are machine-readable — which is good news only if your parser survives them.** The `status` attribute takes **28 distinct values**, and it is **not a closed enumeration**: alongside `M` (4,681), `C` (5,858), `O` (3,499) and `SI` (6,028) sit positional compounds up to **16 segments long** (`C/O/O/C/C/C/C/C/C/O/C/C/C/C/C/C`, measured at line 9152 under `AT05`), and **three single-instance anomalies, each contributed by a different member state**: `status="c"` lowercase **once** against 5,858 uppercase (line 22051, `EL05`), `status="MS"` **once** (line 2436, `AT01`, on `eFTI673`), and `status="M/1"` **three times** (`DE01`). ==> **Every one was found by reading the line, not by counting.** A parser that treats `status` as an enum will crash or silently mis-handle exactly one field per defect, three years before the obligation bites (`N176`).

### 🔧 How to add the AI layer here, given that the platform exists and the data does not

1. **Start from `EFTI4EU/reference-implementation`** for anything EMEA and authority-facing. Do not rebuild a gate. **Do** replace its authentication, because its README tells you to.
2. **Generate the subset matrix from the XSD, do not hand-maintain it.** `EFTI4EU/efti-data-tools` already filters subsets and emits conformant random XML — that is your test corpus for all 184 subsets, free.
3. **Adopt `OpenDGD` as the internal canonical shape of a declaration**, and treat its **box-14 free-text problem as the AI task**: turning *"the safety-critical goods description, free text composed differently by every system"* into structured, schema-valid fields is the one job on this plane that genuinely needs a language model.
4. **Do not treat `ClarenceCheang/dangerous-goods-api` as a dependency you own.** Cloned and read: it is 6 files and a hosted brain. **Use it to validate your own implementation, then build the table** (`N183`, `P532`).
5. 🔴 **Never ship `dgtina/tp1`, `datasets/IMO-IMDG-Codes` or `kociembadamian/dangerous-goods-rest-api` into a client deliverable.** All three are unlicensed — proven, not assumed — and the IMDG one republishes a copyrighted IMO publication.

## 🛡️ New on 2026-12-05 (sixteenth pass, pase 26) — the **compulsory-insurance verification** category: there is **no verification platform**, and for the first time in this file the reason is **permission rather than code** — the one real base is the insurer's policy system, and it sits on the opposite side of the question

**The Odoo-shaped question for this plane:** is there a running open-source system that can be customised with an AI layer to answer *"is this vehicle insured?"* **Measured answer: no, and the platform tier splits cleanly in two, with the duty falling in the gap between them.**

| Category | What was searched | Verdict |
|---|---|---|
| **P&C policy administration** | `policy administration open source insurance` | 🟢 **ONE, and it is real and current:** [kishorjakkula/LatticePolicy](https://github.com/kishorjakkula/LatticePolicy) — **Apache-2.0** (11,358 B, `cfc7749b96f6`), 13★, pushed **2026-12-01**. *"Open-source P&C insurance policy underwriting and multi-tenant policy administration framework."* **Multi-tenant matters here: it is the one property an insurer-facing platform needs and rarely ships** |
| **Motor insurance core system** | `motor insurance core system open source` | 🔴 **`total_count` 0** |
| **Verification register platform** | `IICMVA`, `uninsured motorist database`, `insurance reporting DMV state` | 🔴 **0, 0 and 0.** No platform, no reference implementation, nothing |
| **Vehicle-lookup aggregation** | `SOAT placa`, `consulta vehicular API Colombia` | ⚠️ **The functioning platform on this plane is COMMERCIAL and Colombian: [placapi.com](https://placapi.com).** Its spec is CC0 and its service is metered — see the finding below |
| **Document/credential wallet** | `VAHAN insurance vehicle`, `car insurance check` | 🟢 Thin but real: [SAM0-0/AUTO-TRACK](https://github.com/SAM0-0/AUTO-TRACK) (**MIT**, 3★) tracks insurance and document expiry on the owner's side |
| **Claims platform** | *(held from the fifth pass)* | Already recorded; **out of plane** — this category is verification, not claims |
| **UBI / insurance telematics** | *(held declared gap)* | Still **no open anchor**; `insurance telematics claim FNOL agent` → **0**. **Unchanged, and re-measured rather than assumed** |

### 🥇 THE PLATFORM FINDING: A FOURTH INDEPENDENT SIGHTING OF **"PERMISSIVE TOOL, PAID REGISTER"**, AND THIS TIME THE VENDOR WRITES THE LAW DOWN IN ITS OWN README

[placapi/placapi-openapi](https://github.com/placapi/placapi-openapi) dedicates its **OpenAPI 3.1 spec and Postman collection to the public domain under CC0-1.0** — the most permissive grant available — for a service that charges **one credit per query returning data** (`consulta-full` costs two), authenticates with an **`x-api-key`** header, and rate-limits at **1,000 queries per minute per key**.

🔴 **And its first sentence states this KB's channel-gate law from the vendor's side:** the API *"resuelve en una llamada lo que hoy exige captchas y portales separados"* — **it solves in one call what today requires CAPTCHAs and separate portals.** ==> **The paid layer exists because the state's channel is not machine-addressable. The product IS the absence of an endpoint** (`N157`). This is the **fourth** independent sighting of permissive-tool-over-paid-register in this KB, now across four different planes, and it remains its most reliable prediction.

⚠️ **A real risk a client must be told about, and this pass will not resolve it:** one Colombian consumer guide states that **any portal charging for RUNT verification "operates outside the law"**, while PlacApi charges for exactly that. **The source is commercial, the Ministerio de Transporte was not read, and the two claims may both be partly right** (the free citizen lookup versus a commercial data service). ==> **Do not deploy a paid Colombian aggregator into a client's compliance path without a local legal opinion on the charging question. Flagged, not asserted.**

### 🔧 How to add the AI layer here, given that the base is on the wrong side

Because no verification platform exists, the honest pattern is **to build the gateway and buy nothing**:

1. **Start from `LatticePolicy`** if the client is an insurer — it already models policy, underwriting and tenancy, which is what an answer must be derived from.
2. **Do not start from `Kfshe.Soat.Certificados`** if the client needs verification. Cloned and read, its register is `DataMockHelper.cs`. **It is a certificate renderer, and on this plane the certificate is not what anyone checks** (`N166`).
3. **Treat `placapi-openapi` as the specification, not the supplier** — 85 operations of machine-readable LATAM register shape, free to copy, with a metered service behind it.
4. **Never ship the scraper.** `piscesfunny/askmid-scraper` has **no licence file at all**, and a scraper on this plane sends a third party's vehicle and policy identifiers to a consumer web form with no field encryption and no record of who asked.

## 🔁 New on 2026-12-04 (fourteenth pass, pase 24) — the **recall-completion** category: there is no recall platform, but for the first time in this file **the right base already exists in volume** — it is just filed under *fleet telematics*, and it is Apache-2.0

**The category as the market defines it** is "recall management", and it is held by closed warranty/claims
suites sold into OEM and dealer groups. No open equivalent exists. But this plane's real job is
**completion** — reach the keeper, book the workshop, record the fix — and *that* is a fleet-operations
problem, which open source serves very well. The move is to stop shopping for a recall platform.

### The usable bases, licences byte-read 2026-12-04

| Platform | ★ | Licence (bytes, sha256-12) | Push | Branch | Fit for this plane |
|---|--:|---|---|---|---|
| [traccar/traccar](https://github.com/traccar/traccar) | **8,271** | ✅ **Apache-2.0, canonical** (11,358 B, `cfc7749b96f6`; norm **9,129 B / `59d8f0ba87ad`**) | **2026-12-04** | `master` | **The pick.** Self-hostable GPS/telematics platform, **200+ device protocols**, permissive, pushed the day of this pass. It already holds the vehicle, the keeper and the event history — add the recall check and you have completion tracking |
| [traccar/traccar-web](https://github.com/traccar/traccar-web) | **1,209** | ✅ **Apache-2.0, canonical** (11,358 B, `cfc7749b96f6`) | 2026-12-03 | `master` | Its web dashboard, same licence. Where the "open recalls by fleet" view goes |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **1,176** | ✅ **Apache-2.0, canonical** (11,906 B, `cbac9a0fde05`; norm **9,129 B / `59d8f0ba87ad`**) | **2026-12-04** | **`trunk`** | The ERP leg: accounting, order, CRM, warehouse. Use it for the **workshop/parts and warranty-claim** side. **Default branch is `trunk`** — see N140 |
| [jmnda-dev/fleetms](https://github.com/jmnda-dev/fleetms) | 37 | ✅ **MIT** (1,069 B, `2947ada30c1c`) | 2026-10-17 | `main` | Small, honest fleet **maintenance** manager. Closest open thing to a work-order model; use as a pattern, not as a platform |
| [Defcon27/Autorizz-…-DMS](https://github.com/Defcon27/Autorizz-Car-Dealership-System-using-NodeJS-Express-MongoDB) | 89 | ✅ **MIT** (1,074 B, `ad5a319f0d0b`) | 2022-11-21 | `master` | The most-starred **MIT dealer management** codebase found. **Four years stale** — read it for the domain model, do not deploy it |

### Bases that exist but are licence-blocked or licence-mislabelled for this work

| Platform | ★ | Licence (byte-read) | Verdict |
|---|--:|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | **56,322** | **LGPL-3.0** family text, 43,529 B, `abc09dad5f84`, read at branch **`20.0`** | ⚠️ GitHub reports **`NOASSERTION`** — **wrong, not absent** (same defect class as `pymrio` in pase 20). LGPL at file level: a separate module calling it is fine, edits to its own files are not. Usable with care |
| [frappe/erpnext](https://github.com/frappe/erpnext) | **41,878** | **GPL-3.0**, 35,149 B, found only at lowercase **`license.txt`**, branch **`develop`** | ⚠️ Strong ERP, **GPL-3.0** — keep out of a proprietary hosted deliverable. **Its grant is invisible to a case-sensitive `LICENSE` probe**, which is a measurement defect, not a licensing one |
| [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | **5,070** | 🔴 **AGPL-3.0**, 34,353 B, `cf968c541adc` | ⛔ Modular logistics OS, genuinely capable, **AGPL** — and every deliverable on this plane is hosted. Excluded |

### 🔴 Declared, and it corrects a lead rather than repeating it

- **"Open DMS" (opendms.app) could not be confirmed to exist as open source.** The vendor page describes
  an "open-source (Apache-2.0), agent-native dealer management system". **No repository was locatable**
  by any query run this pass. Recorded as a **vendor marketing claim, unverified** — not as a platform.
  If a client raises it, ask for the repository URL before believing the licence.
- **No open recall-completion platform exists.** Nothing manages owner notification, workshop booking,
  parts allocation against a campaign, or completion-rate reporting to a regulator. This is the
  category's real gap and it is a **build**, on a Traccar/OFBiz base (`compose/patterns.md` **P516**).
- **No open implementation of Brazil's licensing-block workflow**, which is the one place in the world
  where the platform would have guaranteed demand (**P517**).

## 🪪 New on 2026-12-04 (thirteenth pass, pase 23) — the **digital driving licence** category: there is **no open platform, and this time it is not because the code is missing** — the platform layer is a national app plus a trust service, and only one of the two can be forked

**The measurement first.** Unlike every earlier platform sweep in this KB, the permissive components of this
plane are complete: an Apache-2.0 stack (`multipaz`) covers issuance, proximity presentation, online
presentation, biometrics and zero-knowledge proofs. What does **not** exist as an open platform is the thing
a jurisdiction actually operates: **an issuing authority's wallet + the trust service that lets anyone
verify it.**

| Platform | Who runs it | Licence / openness | What it is, and what you can actually do with it |
|---|---|---|---|
| **AAMVA Digital Trust Service (DTS)** | AAMVA (US/Canada jurisdictions) | ⛔ **not open, membership-gated** | The root of trust for US mDLs. AAMVA's own LE toolkit states a reader can be **ISO 18013-5 compliant and still fail to validate some credentials without DTS integration**. **This is the gate: not replaceable by code.** |
| **EUDI Wallet reference implementation** | European Commission | ⚠️ apps **EUPL-1.2**, libraries **Apache-2.0**, spec **CC-BY-4.0** | A genuinely forkable national-wallet base. Customise the **library** layer; treat the app layer as reference. The only open "platform" in the plane. |
| **German national wallet** | Germany (`german-national-wallet`) | ⚠️ app EUPL-1.2, backend Apache-2.0 | A **second, independent** worked example of a member-state build on the EU libraries. Backend is the permissive half. |
| **Italy — PagoPA / IO app** | PagoPA S.p.A. | ✅ **MIT** libraries (`iso18013-android`, `iso18013-ios`, `io-react-native-iso18013`) | The most permissive state-published 18013 code found. MIT, and still being pushed (2026-12-03). **Best starting point if the deliverable must stay proprietary.** |
| **Yivi (ex-IRMA)** | Privacy by Design Foundation (NL) | ⛔ **GPL-3.0 + logo/asset carve-out** | Mature (121★) and pushed 2026-12-04, with real selective-disclosure heritage. **Not embeddable in a proprietary deliverable**, and the carve-out also removes `assets/non-free` and all Yivi logo variants. |
| **CNH Digital / "CNH do Brasil"** | Brazil — Serpro / Senatran | ⛔ **closed, no open-source trace** | One of the world's largest digital-licence deployments; offline QR check at roadside. `CNH digital carteira habilitacao` returns **0 repos**. See the LATAM block in `intel/market.md`. |
| **DigiLocker / mParivahan** | India — MoRTH | ⛔ closed | Licence records presented electronically are recognised **at par with originals** per MoRTH guidance. **Not evidenced as ISO 18013-5 conformant** — see the APAC gap note. |
| **Procivis One** | Procivis (vendor) | ✅ Apache-2.0 open core | `one-core` (164★, Rust) + `one-wallet` (154★). The most-starred vendor open-core in the plane; the commercial product sits above it. |

### The honest conclusion for a platform engagement

There is **no Odoo of this plane** and there cannot be one, because the second half of the platform is a
**trust list**, not software. The buildable position is: fork the **permissive library layer** (EU
Apache-2.0 libs, or Italy's MIT libs, or `multipaz` for the full stack), and treat **trust-service
membership as a procurement dependency with a lead time**, priced separately — exactly as a paid register
was priced in the three earlier sightings of this pattern.

**Declared gaps in this sweep, not claimed absences:** Japan's licence digitisation was not located at all
(see APAC); Australia was found only through a dated secondary table; and no LATAM jurisdiction was found to
publish code or a schema for this plane, in contrast to the UK's DVLA and the EU.

## 🛣️ New on 2026-12-03 (twelfth pass, pase 22) — the **road-use-charging** category: there is **no open tolling platform**, the incumbents are named *inside the one open implementation's import list*, and the closest substitute shipped today

### The category, measured

| Tier | What exists | Licence | Verdict |
|---|---|---|---|
| Toll charger / concessionaire back office | **Nothing open.** Incumbents: **Kapsch TrafficCom, Q-Free, Emovis, Telepass, Toll4Europe, Eurotoll, Axxès** | Proprietary | No open platform at any maturity. |
| EETS provider (cross-border toll declaration) | **Nothing open.** EETS covers ~15% of total ETC transactions (see market intel) | Proprietary | The regulated role has no open implementation. |
| GNSS position pipeline | [traccar/traccar](https://github.com/traccar/traccar) — **8,263★**, **Apache-2.0** (`LICENSE.txt`, 11,358 B, `cfc7749b96f6`), pushed **2026-12-03**, Java, any major SQL DB, 200+ protocols | **Apache-2.0** | **The only viable open base.** Customisable, self-hostable, permissive. |
| Road-side DSRC equipment | [rmwesley/rse_dsrc_app](https://github.com/rmwesley/rse_dsrc_app) — EN 15509 ×18, ISO 14906, 102 files | **NONE**, and 3 of 6 deps 404 on PyPI | Unusable. Read it as documentation of the protocol, nothing more. |
| Conformance testing | [PT0140PT0141/Charging](https://github.com/PT0140PT0141/Charging), [PT0140PT0141/ContextData](https://github.com/PT0140PT0141/ContextData) — CEN TTCN-3 for ISO/TS 17575-1 / -3 | **NONE** | The official test suites exist and may not be used. |

### The evidence that names the incumbents is **inside the open code**

This is the sharpest platform finding of the pass, and it required reading the repo rather than the market:
`rse_dsrc_app`'s README reaches an **"HTTP Kapsch USET module"** for DSRC personalization, and its dependency list
names **`axxes_asn_compiles`** — *Axxès* being a French EETS provider — alongside `obu_dsrc_security` and
`custom_its_decoders`. All three **404 on PyPI**.

> **So the one substantial open implementation of European DSRC tolling is a client of two proprietary incumbents,
> and its security layer is a private package.** The platform tier is not merely absent — the open artefact that
> looks like an alternative is structurally dependent on the incumbents it appears to compete with. Check the
> import list before calling anything in this category an alternative.

### What `traccar` has and what it is missing — this list *is* the build

| Needed for a road-use charge | In `traccar` today | Gap |
|---|---|---|
| Vehicle position stream, 200+ device protocols | **Yes** | — |
| Self-hosted, SQL-backed, permissive licence | **Yes** (Apache-2.0) | — |
| Geofence / zone entry and exit events | **Yes** | — |
| **Charged-road network** (which links are tolled, at what rate) | No | Must be modelled. `geohacker/toll-plazas-india` has the Indian plaza set — **but no licence**. |
| **Tariff table keyed on CO2 class × axles × weight** | No | The Eurovignette rate formula. Must be built. |
| **CO2 emission class** (1–5) per vehicle | No | Comes from the **type-approval record** — i.e. from this KB's pass-11 conformity-certificate plane. |
| **Toll declaration** in ISO/TS 17575-1 form | No | The regulated output artefact. The only open model of it is CEN's unlicensed TTCN-3. |
| Interoperable settlement with other chargers | No | In NA this is bilateral agreements, not a format (see market intel). |

### The cross-plane join, and it is this KB's most valuable structural result to date

A Eurovignette per-kilometre rate is a function of **CO2 class × axle count × weight category**. The CO2 class is
not observable at the road side — **it is an attribute of the vehicle's type-approval record**, which is exactly
the artefact this KB mapped in pass 11 (the conformity-certificate / first-registration plane, where the only
eCoC repo on Earth was MIT with 0★).

> **The charging plane cannot be served without the conformity plane.** Two passes, two independently-chosen
> planes, one join: *first registration establishes the CO2 class; road charging prices it.* A studio that holds
> both can quote the whole chain, and nobody selling tolling software today reaches back into the type-approval
> record to do it.

### ERP / CRM tier for this category — measured, and it is the wrong tier anyway

No MIT or Apache **automotive-specific** ERP exists. Measured from this pass's platform search:

| Platform | Licence (as reported) | Automotive-specific? |
|---|---|---|
| **ERPNext** | **GPL-3.0** | Markets itself for automotive manufacturing; copyleft |
| **Apache OFBiz** | Apache-2.0 | No automotive module |
| **Odoo Community** | **LGPL-3.0** (not MIT) | No; rebate/tariff capability only via paid third-party add-ons |
| **opentaps** | GPLv2 | No |
| **NocoBase**, **Monica** | AGPL-3.0 | No |
| **Krayin CRM** | MIT | No — generic CRM |
| **Huly Platform** | Apache-2.0 | No — generic |
| **Tekion** (dealership) | Proprietary | Yes, closed |

**But note the counterparty.** In this plane the buyer is a **road concessionaire or a national toll charger**,
not a manufacturer or a dealer — so the automotive ERP tier is irrelevant here even where it is permissive. The
platform conversation for a tolling engagement is `traccar` + a tariff engine + a declaration formatter, not an
ERP.

### Gate analysis for this category — **Gate 5, and it is the only gate that suppresses licensing itself**

The entry barrier here is not accreditation, nationality, a device list, or a contingent fee. It is that
**ISO/TS 17575, EN 15509 and ISO 14906 are purchased documents that may not be redistributed**. The data
dictionary can never live in the repo, so the repo can never be self-contained — and an artefact that cannot be
complete does not attract the effort of licensing it properly. That is why the conformance tier scores **0 of 2
usable** while the substrate tier scores **4 of 7**.

**Commercial consequence, and it is favourable:** a gate made of document copyright is the cheapest of the five to
pass. Buy the standards once, build the dictionary once, and the resulting tariff-and-declaration layer is
defensible IP that no open competitor can assemble — because they cannot legally ship the part you bought.

## 🔎 New on 2026-12-02 (eleventh pass) — the **conformity-certificate** category: the incumbent platform is a **government exchange network with no public repository**, and the commercial tier is a **CoC resale industry** that the EU's own regulation just made redundant

**There is no open-source vertical platform on this plane.** There is no Odoo of vehicle conformity, no
OpenMRS of type approval. What exists instead is three tiers, and naming them correctly is most of the
value, because a client will say "our CoC system" and mean any of the three.

### Tier 1 — the state systems (the actual incumbents; none open source)

| System | Who runs it | What it is | Open source? |
|---|---|---|---|
| **EUCARIS** | Member State consortium (European Car and Driving Licence Information System) | The network over which Member States exchange vehicle and licence data; per its own knowledge base it hosts the **IVI 2.0 XML schema (2026-09-28)** and **message book v3.1** for the eCoC | **No.** No public repository found. `eucaris.net` HTTP 000 from this session |
| **KBA eCoC public retrieval** | Kraftfahrt-Bundesamt (Germany) | Public **retrieval of a vehicle's eCoC by VIN** at `kba-online.de/ivicoc_prod/public-access/webapp` — a Member State discharging the regulation's public-accessibility duty | **No.** HTTP 000 from this session |
| **VAHAN / Parivahan** | MoRTH (India) | National registration backbone; **Form 22** is a mandatory upload in the **dealer-point registration** flow | **No.** One unlicensed scraper exists (`RevTpark/vahan-scraper`, 11★) |
| **SISCAT** | SENATRAN (Brazil) | Online filing for the **CAT**; fully digital since **2022-08-28**. Assigns the **RENAVAM** brand/model/version code and issues the CAT within **up to 60 days** (Portaria SENATRAN 990/2022) | **No** |
| **REPUVE** | SESNSP (Mexico) | Public vehicle register; constancia carries an **8-character NCI** and a chip sticker | **No** |
| **合格证 information system** | MIIT + MPS (China) | Manufacturers transmit conformity-certificate electronic data within **48 h**; from **2026-06-15** police verify it online against the MIIT product Announcement at registration — **mismatch means no plate** | **No** |

### Tier 2 — the commercial CoC industry, and the regulation is dissolving it

A whole services layer exists to **obtain, translate and resell** paper certificates of conformity to
importers and private buyers — `eurococ.eu`, `coceurope.eu`, `321coc.eu`, `e-coc.eu`, `homologa.eu` and
others surfaced in this pass's searches. Their product is *getting you the document*. The 2018/858
electronic regime makes the document **retrievable by VIN from the authority**, free of charge — the KBA
portal above is exactly that. **This is a vertical whose moat is being removed by statute on a published
date, which is the most sellable situation in this entire KB**: the incumbent's function is
disintermediated, and nobody has built the replacement workflow. See `intel/market.md`, EMEA.

### Tier 3 — the open-source tier, which is one package

[dealerweb/ecoc](https://github.com/dealerweb/ecoc) — **MIT**, 0★, PHP, no network access. Not a
platform; a **reader**. It renders the IVI XML into something legible and says on every page that it is
not a certificate. See `agents/top.md` for the full reading of its disclaimer.

### What a platform on this plane would have to do, and why none does it

The business process is **reconciliation**, not rendering: take the manufacturer's structured certificate,
validate it against the published schema, verify the electronic seal against a trusted list, match it to
the physical vehicle's VIN, and hand the registration authority an answer with an audit trail. **Each of
those five steps has a permissive or near-permissive brick available** (`repos/foundations.md`, Layer W).
**Nothing assembles them.** That assembly is `compose/patterns.md` P504.

> ⚠️ **Carried-forward correction of scope.** Do **not** file this plane under the **Digital Product
> Passport** work in this KB (circularity plane, seventh pass; `DPP` 13 hits, `AAS` 44). A DPP describes a
> product's materials and lifecycle for circularity; a CoC attests **type-approval conformity at
> production** and is the precondition for **registration**. Different legal instrument, different
> counterparty, different deadline. They will converge eventually; they have not converged yet, and
> merging them in a client conversation will cost credibility.

## 🔎 New on 2026-12-01 (tenth pass) — the **crash-record** category: there is **no vertical platform at all**, and the incumbent is not a product but a *regulated commercial monopoly on the download tool*

**This is the first category in this file with no open base to customise.** Every other category here
had one: Odoo/OCA for fleet, a regulator's MIT estate for inspection, a for-sale simulation suite for
modelling. For the vehicle's crash record there is **nothing** — no platform, no community edition, no
AGPL-or-pay base. The honest entry is the absence, and the reason is in the regulation itself.

### The incumbent tier (proprietary, and one of them is proprietary *because the law says so*)

| Incumbent | Status | What it holds |
|---|---|---|
| **Bosch CDR** (Crash Data Retrieval) | Proprietary, commercial | The de-facto tool for reading light-vehicle EDR records; the reference implementation of the retrieval side |
| **Vetronix CDR** | Proprietary (historical) | Named in NHTSA-linked work as, at the time, **the only publicly available EDR download device** |
| **Vendor "Hexadecimal Translation Tools" (HTT)** | Proprietary, per-manufacturer | Manufacturer-specific decoding; the reason retrieval is fragmented by brand |

> **The mechanism, and it is the finding of this category.** US **49 CFR Part 563 (§563.12)** requires
> manufacturers to make a download tool **commercially available**. The duty does not publish a format
> — it *mandates the existence of a commercial product*. Compliance therefore flows through an
> accredited commercial artifact, and a correct open implementation is still not the thing the
> regulation points at. **There is currently no standardised method to download data from an EDR**;
> retrieval is proprietary by design, not by neglect.

### What can actually be customised instead — the substrate, used as a platform

Since no vertical exists, the buildable "platform" is an assembly of permissive substrate. All
URL-verified; licences byte-read (sizes and hashes in `repos/foundations.md`):

| Component | Licence | Role in a crash-record deliverable |
|---|---|---|
| [collin80/SavvyCAN](https://github.com/collin80/SavvyCAN) | **MIT** | The nearest thing to an off-the-shelf **bus-capture workbench** a client can be handed |
| [danielhrisca/asammdf](https://github.com/danielhrisca/asammdf) | **LGPL-3.0** (label said `NOASSERTION`) | The **container**: ASAM MDF/MF4 read + edit, where vehicle measurement data actually lives |
| [cantools/cantools](https://github.com/cantools/cantools) + [ebroecker/canmatrix](https://github.com/ebroecker/canmatrix) | **MIT** · **BSD-2-Clause** | Signal **definitions** — DBC/ARXML in, named elements out |
| [pylessard/python-udsoncan](https://github.com/pylessard/python-udsoncan) | **MIT** | **ISO 14229 (UDS)** retrieval transport |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) + [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **MPL-2.0** · **Apache-2.0** | One **vocabulary** for elements across four regions, with an in-vehicle server |
| [esmini/esmini](https://github.com/esmini/esmini) + [pyoscx/scenariogeneration](https://github.com/pyoscx/scenariogeneration) | **MPL-2.0** | Turn a recovered pre-crash window into a **replayable OpenSCENARIO** |

**Licence posture for a deliverable.** Five MIT/BSD/Apache components are safe to ship. The three
MPL-2.0 and two LGPL-3.0 components are **file-level and weak copyleft respectively** — link them,
ship modifications of *those files* back, and do not vendor their sources into a proprietary binary.
This is a materially easier posture than pase 19's fleet vertical, where the credible base
(`OCA/fleet`) was **AGPL-3.0** and Odoo's HTTP/RPC boundary did not save the integrator.

### What no vertical covers — and here it is *the entire billable half*

The substrate moves bytes. It does not answer any of the four questions a client is actually exposed on:

1. **Is this vehicle in scope, and under which instrument?** M1/N1 → UN R160; M2/M3/N2/N3 → **UN R169**.
   Different standard, different test procedure. Nothing open routes this.
2. **Does this vehicle even have an EDR?** In the US, Part 563 is an **"if equipped"** standard — it
   does not mandate fitment. The fleet inventory question is unanswered and unanswerable from the
   substrate.
3. **May this record be read, by whom, and on whose consent?** US access is governed by **state** law —
   owner consent or court order, with research/emergency exceptions. Nothing open models it.
4. **Is the retrieved record admissible?** `chain of custody` and `forensic` both returned **0** across
   this KB's 17,814 lines before today, and 0 repos exist for either.

**That is the engagement.** The bytes are free and permissive; the *duty determination, the scope
routing, the consent gate and the evidence posture* are unbuilt everywhere in the world.

## 🔎 New on 2026-12-01 (ninth pass) — the **driver-hours / fleet-compliance** vertical: a real vertical exists, it has the module, and the licence is the whole decision

Fourth time this KB has examined the fleet vertical, and the first time it is examined **for the
driver-hours duty specifically**. Verdict up front: **a credible vertical exists, it ships the
relevant module, and it is AGPL-3.0** — so the boundary, not the capability, is the engagement risk.

| Platform | Licence (byte-read) | ★ | Pushed | What it covers in this plane | Verdict |
|---|---|---|---|---|---|
| [OCA/fleet](https://github.com/OCA/fleet) (Odoo Community Association) | **AGPL-3.0** 34,523 B `0d96a4ff68ad` | 62 | 2026-11-28 | Vehicle, driver, cost and service records on Odoo — the master data a hours-of-service engine must attach to | ⚠️ **Usable with the boundary at the module.** AGPL's network clause is stronger than the LGPL-3 boundary this KB accepted for `openeducat`: Odoo's HTTP/RPC limit does **not** cleanly save you here. Integrate **over RPC from a separate service**; do not vendor the source into a proprietary deliverable |
| [openremote/fleet-management](https://github.com/openremote/fleet-management) | **AGPL-3.0**, declared in the first 14 lines of a **155,036 B / 2,384-line / 7-licence composite** `LICENSE.txt` (`f8487cf5436a`) | 51 | 2026-11-30 | Telematics/fleet implementation on the OpenRemote IoT platform — the ingest side | ⚠️ **Same gate, worse legibility.** Already present elsewhere in this KB; re-examined here only for the licence finding |
| [traccar/traccar](https://github.com/traccar/traccar) | **Apache-2.0** 11,358 B `cfc7749b96f6` | — | — | GPS/telematics ingest; already documented in 7 files of this KB | ✅ **Permissive — the clean ingest choice.** Not re-tabled as a new finding |
| [nadirnet/nadir-core](https://github.com/nadirnet/nadir-core) | **Apache-2.0** 11,358 B `cfc7749b96f6` | 15 | 2026-11-18 | Open-core ADAS drift scoring + a local dashcam mount-health agent | ✅ **Permissive**, and new to this KB. Open-**core**, so check which features are held back before sizing |

### 🔴 What no vertical covers — and it is the billable half

Every platform above manages the **operation**: vehicles, drivers, costs, positions, services. **None
of them determines the duty.** Specifically, none models:

- whether a given vehicle is **in scope** of a tachograph obligation at all (the EU >2.5 t
  international/cabotage test; Brazil's CMT ≥ 19 t / PBT > 4,536 kg / >60 km/h test);
- whether the **installed device is still a legal device** (an FMCSA-registered model that has not
  been revoked; an INMETRO verification that has not lapsed);
- whether the **record itself is admissible** — i.e. whether the `.DDD` **signature verifies**;
- the **infringement arithmetic** separating drivers' hours (561/2006) from working time (2002/15/EC).

This is the same split this KB found in the education vertical: the platform runs the **operation**,
and the **determination** — who is entitled, who is compliant, what is owed — is unbuilt. See
the **published-format lesson** and recipes **P58–P61** in `compose/patterns.md`.

### ❌ Explicitly not tabled

- **`sds_school_management`-style app-store modules**: several Odoo fleet/transport modules exist on
  `apps.odoo.com` without a verifiable git address. **This shelf only tables addresses that
  `git ls-remote` resolved.**
- **Proprietary fleet-compliance SaaS** (the tachograph-analysis market is large and almost entirely
  closed: VDO/Continental, Stoneridge, Frotcom, Tachogram and others). They are the incumbents to
  displace or integrate with, not platforms to build on, and none is open source.
- The **Odoo hackathon / student fleet modules** returned by the same probe (0★, no licence) — not a
  supply tier.


## 🔎 New on 2026-11-30 (eighth pass) — the **inspection-platform** category: the first base in this file published by a **regulator**, and the first whose restricted component is restricted by **legal authority rather than price**

**Window:** 2026-11-30 ~19:40–20:30Z. Plane: periodic technical inspection / roadworthiness. Virgin by
whole-word control grep (`PTI` 0, `MOT` 0, `ITV` 0, `roadworthiness` 0, `vehicle inspection` 0,
`verificación vehicular` 0). Licences **byte-read**; 26/26 URLs live.

### The base: DVSA's Commercial Vehicle Service + MOT estate (MIT)

This file's test for a vertical platform is "a real, running system that can be customised with an AI layer
on top — the Odoo model." **DVSA's estate passes that test**, and it is the first time the station side of
any plane in this KB has had a base at all.

| Property | Finding |
|---|---|
| **What it is** | A decomposed, running national vehicle-inspection back end: technical records, test results, defect taxonomy, test-station register, enquiry API, tester front end, document service, logging, authoriser |
| **Who publishes it** | **DVSA** — the UK regulator that operates the MOT. Not a vendor, not a foundation |
| **Licence** | **MIT** on 12 of 13 repos, byte-read from `raw.githubusercontent.com` |
| **Liveness** | `cvs-app-vtm` and `mot-application-logger` pushed **2026-11-27 / 2026-11-30**. Not an archive |
| **Stack** | TypeScript / Node 18+, Serverless framework, AWS Lambda + API Gateway, Angular front end |
| **Retired parts are labelled as retired** | `cvs-app-mobile-retired`, `cvs-auto-mobile-app-retired` — public deprecation is a maturity signal, not a defect |
| **⚠️ The hole** | [`cvs-svc-doc-gen`](https://github.com/dvsa/cvs-svc-doc-gen) — produces **test certificates and Ministry plates** — has **no licence** (15 probes: 3 branches × 5 filenames, all 404; `package.json` has no `license` field) |

**How to use it, concretely.** Adopt `cvs-svc-defects` (the defect taxonomy) and
`cvs-svc-technical-records` (the vehicle record model) as **reference data and domain model** — these are
the expensive parts and they are MIT. Adopt `cvs-svc-test-results` and `cvs-svc-enquiry` as the
persistence and read paths. **Rewrite the document generator**, because the regulator's one carries no
grant; this is a bounded, well-specified piece of work, not a blocker. Then put the AI layer where this
file always puts it: above the taxonomy, not inside the certificate.

**Caveat that must travel with the base.** It encodes **UK** regime semantics — MOT classes, Ministry
plates, DVSA defect categories. It is a *shape* to reuse and a taxonomy to learn from, not a
drop-in for ITV, verificación vehicular, ATS or shaken. Budget the regime mapping; do not assume it.

### The data platform: a national inspection history as bulk open data

**DVSA MOT History API** (`history.mot.api.gov.uk`) exposes `/v1/trade/vehicles/bulk-download` — a full
file plus deltas, all vehicle types, Northern Ireland included, behind client credentials + API key.
This is the closest thing on this plane to a *platform you can build a product on without owning stations*.
🔴 Two conditions before it reaches a client deliverable: the **OGL v3.0** claim comes from a third-party
listing and **was not confirmed on a DVSA page** by this pass; and **only DVSA/DVA-NI rows carry pass/fail
results** — DVLA rows carry none, so completeness assumptions will be wrong. The previous API version is
**deprecated as of 1 September 2025**. Permissive client SDK: `0xnu/mothistory` (**MIT**, ★3).

### 🔴 The honest negative: there is no independent inspection-station platform

This file has recorded the DMS gap across nine passes. **The inspection-station platform gap is the same
shape and is being recorded here for the first time.** All three candidates found:

| Candidate | ★ | Licence | Verdict |
|---|---|---|---|
| `thomstan/Auto-check-vehicle-inspection-system` | 0 | **none** | Rejected — ★0 and unlicensed |
| `salman-devX/AutoNova` | 0 | **none** | Rejected — service-centre scope, not statutory testing |
| `Mahrozr0amzan/autocheck-pakistan-pro` | 0 | **none** | Rejected — ★0 and unlicensed |

A live URL with zero adoption and no licence is not a base. **Conclusion: on this plane the only viable
customisable platform is a government one**, which is a genuinely new answer in this file — every previous
plane either had a vendor base (cockpit), a foundation base (data spaces) or nothing at all.

### 🔴 Also empty, and worth quoting to a client who assumes otherwise

- **Lane test equipment**: no open interface to roller brake testers, headlamp aim or emissions benches.
- **ADAS verification at inspection**: nothing — and per European aftermarket positions this is precisely
  what PTI is being asked to do (verify a mandated system is *present, calibrated and functional*, rather
  than re-run type approval). **The platform tier for the industry's own stated requirement does not
  exist.** That is a build engagement, and the requirement is public.

## 🆕 2026-11-28 (**fourth pass**) — the **model-and-simulation platform** category, and it is the first category in this file whose best base is **for sale rather than forbidden**

**Window:** 2026-11-28 ~22:30Z. Virgin by control grep (`Modelica` 0, `OpenModelica` 0, `Capella` 0,
`FMI` 0, `CAE` 0). The question this file always asks — *what is the Odoo of this category, the running
system we customise and put an AI layer on?* — has an unusually sharp answer here: **the complete tool
chain exists, is 1,505★, and a non-member may only have it under AGPL-3.0.**

### The customisable bases, ranked by what you can actually deliver

| Platform | Stars | Licence (byte-read) | Deliverable? | What you get |
|---|---|---|---|---|
| [gaphor/gaphor](https://github.com/gaphor/gaphor) | **2,294★** | ✅ **Apache-2.0** at `LICENSES/Apache-2.0.txt` (10,280 B, `074e6e32c86a`) | ✅ **Yes — the one unambiguous answer** | A complete UML/SysML desktop modelling application, permissively licensed. Fork it, brand it, embed it. Its grant is **invisible to every API-based census** (N63), which is likely why nobody has |
| [eclipse-capella/capella](https://github.com/eclipse-capella/capella) | 355★ | ⚠️ **EPL-2.0** (14,198 B, `0becf16567be`) | ⚠️ **Qualified** | Arcadia-method MBSE workbench with a real add-on SDK (`capella-studio`), requirements viewpoint (ReqIF) and a cybersecurity viewpoint. **EPL-2.0 is file-level weak copyleft: add-ons you write must be published; a separate agent process driving it over `py-capellambse` need not be.** That line is the engagement's architecture (P48) |
| [Systems-Modeling/SysML-v2-Pilot-Implementation](https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation) | 272★ | ⚠️ EPL-2.0 (same digest) | ⚠️ Qualified | The SysML v2 reference notation, visualization **and checker**. Not a product — but the checker is what makes an agent's model edits verifiable rather than plausible |
| [Hopsan/hopsan](https://github.com/Hopsan/hopsan) | 245★ | ⚠️ **SPLIT: core Apache-2.0 / GUI GPL-3.0** (README only, no licence file at 9 paths) | ⚠️ **Core only** | Multi-domain system simulation from Linköping. **Embed the core in a product; do not ship the GUI** (N62) |
| [open-simulation-platform/libcosim](https://github.com/open-simulation-platform/libcosim) | 76★ | ⚠️ MPL-2.0 (16,779 B, `16fe31eb05ab`) | ✅ Yes, with care | The co-simulation **orchestrator** to use in place of OMSimulator. File-level reciprocity: modified MPL files stay MPL, your own files do not |
| [OpenModelica](https://github.com/OpenModelica/OpenModelica) | 1,505★ | ⛔ **OSMC-PL v1.8** (13,296 B, `0839c8f6294b`) | ⛔ **Not without buying Level 2 membership** | The only complete open Modelica compiler + IDE + co-simulation chain. Non-members get **AGPL-3.0 only**; internal-use terms need Level 1 (fee scaled to organisation size), external redistribution needs **Level 2**. See N60 |

### 🔴 The honest negative that defines this category

**There is no permissive, complete, open Modelica tool chain.** The category's natural "Odoo" is
OpenModelica, and its licence makes it a procurement decision rather than a technical one. The nearest
permissive alternatives are **partial by construction**:
[CogniPilot/rumoca](https://github.com/CogniPilot/rumoca) (175★, Apache-2.0, pushed **2026-11-28 21:25Z**)
is a rust-native Modelica **compiler** — no IDE, no co-simulation environment, no standard-library
coverage guarantee — and `libcosim` is an orchestrator with no modelling front end. **So the realistic
platform answer for a client engagement is not "adopt an open Modelica stack". It is: keep the client's
existing commercial modelling tool, and own the FMI/SSP interchange layer around it** (P46). That is the
same conclusion the agent census reached independently (N68), from the other direction.

### Where the AI layer goes on top of these bases

- **On `gaphor` / `capella`**: model-authoring and review assistance via
  [dbinfrago/py-capellambse](https://github.com/dbinfrago/py-capellambse) (Apache-2.0) for headless
  read/write, gated by a SysML v2 checker in the loop — the pattern
  [masaki-kato-119/verifying_SysML_v2_agentic_rag](https://github.com/masaki-kato-119/verifying_SysML_v2_agentic_rag)
  (MIT) publishes, and skills from
  [jgsystemsconsulting/jgs-se-knowledge-packs](https://github.com/jgsystemsconsulting/jgs-se-knowledge-packs)
  (MIT, 83 skills).
- **On the simulation side**: the AI layer does **not** belong inside the solver. It belongs at
  scenario/parameter selection and at result triage, with the plant model exported as an FMU and driven by
  [CATIA-Systems/FMPy](https://github.com/CATIA-Systems/FMPy) (BSD-2) — so the model stays portable and
  the agent stays replaceable.

### 🔴 Not measurable from here, and therefore not scored

Commercial incumbents own most of this category's installed base — **MATLAB/Simulink, Dymola, Simcenter
Amesim, dSPACE, Ansys, CarMaker, MWORKS.Sysplorer**. None is open source and none is assessable with a
GitHub-only instrument, so this file **does not** rank them; it only records that the agent adapters
pointing *at* them are MIT and numerous (A-VE1), while adapters pointing at the open standards are not.
A category census built only from GitHub systematically understates this plane — the same shape as the
Crossref/GitLab finding (N57) and the AGL/Apertis gap.

## 🆕 2026-11-28 (**third pass**) — the **cockpit platform** category, and it is the first base in this file that a vendor is actively enlarging

**Window:** 2026-11-28 ~16:40Z. Virgin by control grep (`AGL` 0, `AAOS` 0, `android automotive` 0,
`apertis` 0, `genivi` 0, `zenoh` 0, `weston` 0, `chariott` 0, `instrument cluster` 0).

This file's model is "start from something that already works, add the agentic layer above it". The
cockpit is the clearest instance of that model in automotive — and unlike the DMS category, which this KB
has now measured as a gap nine times, **the cockpit has real, permissive, customisable bases.**

### The customisable bases, ranked by how much of a cockpit they actually give you

| Platform | Repo | Licence (byte-read) | ★ | Last push | What you customise |
|---|---|---|---|---|---|
| **Flutter cockpit shell** | [toyota-connected/ivi-homescreen](https://github.com/toyota-connected/ivi-homescreen) | **Apache-2.0** — 570 B appendix notice, sha `47f4d55b7333` | **405** | 2026-11-26 | The home screen itself. Wayland/DRM-KMS embedder; you write the cockpit in Dart/Flutter and ship AOT. Default branch **`v3.0`**. Add [`ihs_wl_server`](https://github.com/toyota-connected/ihs_wl_server) (Apache-2.0) to host third-party Wayland apps **inside** your shell — the OEM-shell-plus-partner-apps problem, solved. |
| **AAOS + Figma design pipeline** | [google/automotive-design-compose](https://github.com/google/automotive-design-compose) | **Apache-2.0** — 11,357 B, sha `58d1e17ffe51` | 211 | 2026-11-24 | Every non-safety screen, authored in **Figma** and rendered by Jetpack Compose on AAOS. The designer, not the Android engineer, owns the screen. See **P505**. |
| **SDV edge distro** | [eclipse-leda/leda-distro](https://github.com/eclipse-leda/leda-distro) | **Apache-2.0** — 11,357 B, sha `58d1e17ffe51` | 21 | 2026-10-21 | The Yocto image: Kuksa databroker, Velocitas apps and Ankaios orchestration assembled onto a board. The "whole dataspace in one Helm chart" idea, for an ECU. |
| **Flutter-on-Yocto build layer** | [meta-flutter/meta-flutter](https://github.com/meta-flutter/meta-flutter) | **MIT** — 1,074 B, sha `5ce286fd27db` | 207 | 2026-11-25 | How the above two meet: builds the Flutter SDK/engine inside a Yocto image. **MIT — the most permissive load-bearing piece of the stack.** |
| **Multi-app display control** | [COVESA/wayland-ivi-extension](https://github.com/COVESA/wayland-ivi-extension) | **Apache-2.0** — 10,831 B in C-comment form, sha `e48fdf2b38e5` | 97 | 2024-03-12 | Layer/surface control: which app owns which region of which display. The cockpit's window-manager contract. ⚠️ **Dormant ~20.5 months** — adopt the *protocol*, budget for maintaining the implementation. |
| **Transport backbone** | [eclipse-zenoh/zenoh](https://github.com/eclipse-zenoh/zenoh) | **Apache-2.0 OR EPL-2.0** — 24,369 B dual, sha `30f2154460bd` | **3,379** | 2026-11-27 | Pub/sub/query between cockpit, ECUs and cloud, with [`zenoh-plugin-ros2dds`](https://github.com/eclipse-zenoh/zenoh-plugin-ros2dds) bridging an existing ROS 2/DDS stack and `zenoh-pico` reaching microcontrollers. |
| **Logging/tracing plane** | [COVESA/dlt-daemon](https://github.com/COVESA/dlt-daemon) | **MPL-2.0** — 16,724 B, sha `4b89d4518bd1` | 466 | 2026-11-19 | AUTOSAR Diagnostic Log and Trace. ⚠️ **File-level copyleft** — modified DLT files go back. |

### The vendor move that changes this category's economics

Google announced on **2026-03-24** that it is **open-sourcing the Android Automotive OS SDV platform**,
scoped to the **non-safety parts** of the vehicle, landing in AOSP "later this year". Named corroboration:
**Renault** is building the **Trafic e-Tech** on it, production **late 2026**; **Qualcomm** announced at
**CES 2026** a turnkey, pre-integrated AAOS SDV stack on **Snapdragon Digital Chassis** with
**Snapdragon vSoC on Google Cloud**. Google also describes a **standard signal catalogue** meant to stop
OEMs and suppliers re-engineering the same signals.

⚠️ **Status: vendor announcement, corroborated only by the same vendor's channels.** The AOSP landing is
"later this year" and was **not independently verified here**; no OEM beyond Renault is named, and no
independent adoption figure was reachable. Quote the **dates and the named OEM**, never a market share.
This pairs with p943's measured datum that Qualcomm reports **>75 million vehicles** running Snapdragon
cockpit/edge AI by early 2026 — the silicon is already deployed; what is newly open is the OS layer above
it.

### ⛔ The honest negative, and it is the same one three categories in this KB now carry

**There is no adoptable open base for the safety-rated part of the cockpit.** The instrument cluster,
telltales and anything ASIL-rated have exactly **one** open artefact —
[Luxoft/Safe-Renderer](https://github.com/Luxoft/Safe-Renderer) (MPL-2.0, 29★) — and it has not been
pushed since **2020-08-25 (~75 months)**. Everything else in that category is either copyleft, ungranted
or a demo:

- [Omardigio/VoltaOS](https://github.com/Omardigio/VoltaOS) (**GPL-3.0**, 236★) is the most complete free
  cockpit OS and is excluded by licence.
- [fifthBro/mh2p-cluster](https://github.com/fifthBro/mh2p-cluster) (**CC BY-NC-SA 4.0**, 204★) is
  **non-commercial**.
- The Qt cluster shelf is **ungranted as a class**: `cjtejada/QtDigitalInstrumentCluster` 70★,
  `cppqtdev/Qt-HMI-Display-UI` 57★, `skrehanahamed/Apex_MidEnd_Cluster` 28★, `karthagokul/quto` 20★ —
  **no licence file on `main` or `master`** in any of them.

**So quote the safety cluster as build-from-scratch or commercial, never as "build on open source."** That
is now the **fourth** layer in this KB with that shape, after CAN intrusion detection (one permissive
repo), driver monitoring (no viable anchor, measured nine times) and insurance telematics (commercial-SDK
market).

### Not measurable from here, and therefore not scored

**AGL** and **Apertis** are named cockpit platforms that this file cannot rank. AGL's GitHub org is a
tombstone — a repo called `__MOVED__` pointing at gerrit, and `docs-agl` last pushed **2019-03-13** —
while the project itself lives on `gerrit.automotivelinux.org`. **Apertis is not on GitHub at all**
(searching the name returns an unrelated LLM project and an unrelated AI vendor). All four non-GitHub
hosts tested return **HTTP 000**, egress refused. Their absence from the table above is an **instrument
limit, not a verdict** (N57).

## 🆕 2026-11-28 (**second pass**) — the **update-server & SBOM-platform** category, and the first "Odoo-shaped" base this file has found for compliance evidence

Every licence byte-read today; every URL `ls-remote`-verified live.

### Update servers — a running campaign system you customise, not a library you link

| Platform | ★ | Licence (byte-read) | What you get out of the box | The AI layer to add |
|---|---|---|---|---|
| [eclipse-hawkbit/hawkbit](https://github.com/eclipse-hawkbit/hawkbit) | 618 | ⚠️ **EPL-2.0** (14,198 B) | The Eclipse **software-update server**: device registry, rollout/campaign management, staged deployment groups, and the **DDI** device API that has become the de-facto open update protocol. Pushed 2026-11-27 | Campaign *risk* reasoning: which rollout group next, which ECUs to hold back, which failures mean stop. **Note EPL-2.0** — fine to deploy and operate, a conversation if you want to redistribute a modified server |
| [UpstreamDataInc/goosebit](https://github.com/UpstreamDataInc/goosebit) | 42 | ✅ **Apache-2.0** (11,357 B) | *"Simplistic, opinionated"* update server **implementing hawkBit's DDI API** — i.e. the same device protocol under a **permissive** licence. Pushed 2026-11-23 | 🔴 **The pragmatic pick when the client needs to own and redistribute the server.** Speak DDI, avoid EPL. Smaller feature surface — verify campaign semantics against the client's rollout policy before committing |
| [mendersoftware/mender-server](https://github.com/mendersoftware/mender-server) | 45 | ⚠️ `NOASSERTION` — **not byte-read this pass** | Server side of the Mender fleet-update system (the **client** is confirmed Apache-2.0, 10,351 B) | ⚠️ **Do not quote the server's licence from this row.** The client/server split is a known commercial-open-source boundary; byte-read `mender-server`'s own LICENSE before proposing it |
| [uptane/ota-community-edition](https://github.com/uptane/ota-community-edition) | 13 | ⚠️ MPL-2.0 (16,725 B) | Deployment charts/config for the **Uptane** services (director + image repository) — the automotive-specific dual-root-of-trust design. Default branch **`v2`** | The reference deployment when the client's requirement names Uptane. MPL-2.0 is file-level copyleft — usually tolerable |

### SBOM / vulnerability platforms — the evidence side, and here the licence is finally on our side

| Platform | ★ | Licence (byte-read) | What you get out of the box | The AI layer to add |
|---|---|---|---|---|
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | 4543 | ✅ **Apache-2.0** (`LICENSE.txt`, 11,357 B) | 🔴 **The strongest Odoo-shaped base in this plane.** A *running* OWASP component-analysis platform: ingests CycloneDX BOMs continuously, tracks every component across every project version, matches vulnerabilities, applies policy, exposes a full REST API; Helm charts and a GitHub Action for BOM upload are first-party. Pushed 2026-11-28 | Exactly the P41 agent: triage the finding queue with **VEX output and a mandatory `needs_review`** on anything exploitable. The platform already holds the inventory and the API — you add judgement, not plumbing |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | 39848 | ✅ Apache-2.0 (11,357 B) | Scanner + SBOM generator across images, filesystems, repos, IaC | The generator feeding the platform above |
| [sigstore/rekor](https://github.com/sigstore/rekor) | 1238 | ✅ Apache-2.0 (11,358 B) | **Operable transparency log** — append-only, tamper-evident record of what was signed and when | The chronology half of an R156 evidence chain. Deploy as a service; agents read it, never write judgement into it |

### Compliance frameworks you can adapt and deliver — **CC-BY-4.0, so adaptation is licensed**

| Artefact | ★ | Licence (byte-read) | Why it belongs in this file |
|---|---|---|---|
| [OpenChain-Project/CRA-Compliance](https://github.com/OpenChain-Project/CRA-Compliance) | 28 | ✅ CC-BY-4.0 (18,657 B) | A **ready-made CRA self-certification checklist** mapped to **Regulation (EU) 2024/2847**, aligned to **ISO/IEC 18974**, **ISO/IEC 5230**, **BSI TR-03183**. CC-BY permits **adaptation with attribution** — a studio may brand and deliver a derived checklist. **The fastest credible start to a CRA engagement in this KB** |
| [OpenChain-Project/Automotive-SBOM](https://github.com/OpenChain-Project/Automotive-SBOM) | 17 | ✅ CC-BY-4.0 (207 B by-reference, © 2026) | The **Automotive SBOM Framework**: the data fields and practices OEMs and suppliers should exchange, deliberately above SPDX/CycloneDX. Use it as the **contract schedule** for a supply-chain SBOM programme. Default branch **`develop`** |
| [OpenChain-Project/SBOM-sg-SEPIA](https://github.com/OpenChain-Project/SBOM-sg-SEPIA) | 17 | ✅ CC-BY-4.0 (14,168 B) | **Bosch**-originated **SPDX ↔ CycloneDX** mapping at syntax *and* semantic level — the translation layer any multi-tier exchange hits in week two |

### 🔴 Honest negatives in this category, so nobody re-searches them

- **No open-source RXSWIN management system exists.** The term returns `ReactiveX/RxSwing` and relatives;
  one 0★ unlicensed repo names it. **Quote RXSWIN handling as build-from-scratch or commercial — never as
  "build on open source",** exactly as cycle 7 had to quote the CAN-IDS layer.
- **No open implementation of ISO/SAE 24089** (0 repos).
- **No automotive-specific SBOM/vulnerability platform.** The platforms above are generic; the automotive
  knowledge lives in the **CC-BY frameworks** and must be carried in configuration, not inherited from code.
- **`mender-server`'s licence is unresolved here** and is deliberately left unresolved rather than assumed
  from its client.

## 🆕 2026-11-28 — the **diagnostic-access platform** category, and an honest negative on workshop management

### 🆕 Category: vehicle diagnostic access — **Eclipse OpenSOVD** (the ASAM SOVD reference implementation)

**This is the strongest new "start from something that already works" base in this file since Tractus-X**,
and it is the one that applies to *every* vehicle a client already has in service rather than only to new
programmes.

| Property | Value |
|---|---|
| What it is | Open implementation of **ASAM SOVD** — the REST/HTTP successor to UDS for software-defined vehicles |
| Entry repo | [eclipse-opensovd/opensovd](https://github.com/eclipse-opensovd/opensovd) (50★) |
| Licence | **Apache-2.0**, byte-read on 12 of 17 repos (9,792–11,356 B). 5 repos carry **no licence file** — check per repo |
| Language | **Rust** (core, adapter, proxy, fault-lib), Kotlin (ODX converter, demos) |
| Governance | Eclipse Foundation project |
| Liveness | `classic-diagnostic-adapter` and `opensovd-core` both pushed **2026-11-28** |
| Standards path | ASAM reports transfer to **ISO** (cited **ISO 17978**); SOVD 1.2.0 kickoff Nov 2025, release **Mar 2028** *(secondary: ASAM conference material)* |
| Runnable today | [eclipse-opensovd/demo](https://github.com/eclipse-opensovd/demo) covers all subprojects |

**Why it is Odoo-shaped.** It is a *platform with a standard API that an AI layer sits on top of*, not an
application. The three customisation seams are explicit:

1. **`classic-diagnostic-adapter`** — front the client's **existing legacy UDS ECUs** with a SOVD
   interface. A mixed-age fleet becomes one API. This is where the integration revenue is.
2. **`odx-converter`** — convert the OEM's **existing ODX** diagnostic data to MDD. Decides project cost:
   reuse the diagnostic description the client already owns rather than re-authoring it.
3. **`mdd-ui`** — ships a **viewer *and MCP server*** for MDD. The agent layer is already anticipated by
   the platform, which is rare.

**The caveat that belongs in the proposal.** The whole stack is **Rust**. Staffing a Rust automotive
diagnostics engagement is a different hiring problem from staffing a Java/Python data-space one, and the
EMEA talent constraint this KB already records (*"the most underreported constraint"*) bites harder here.
Say so before the client discovers it.

### 🔴 The workshop-management question, asked directly — and the answer is a **qualified negative**

This file already answers the automotive ERP/CRM question with a clean negative. The workshop/garage
management question is **worse**, and it needs recording because the search results look encouraging and
are not.

| Candidate | ★ | Licence (byte-read) | Verdict |
|---|---|---|---|
| [dimitar-grigorov/GarageBuddy](https://github.com/dimitar-grigorov/GarageBuddy) | 52 | MIT | ⚠️ **Most-starred open garage system — last push 2024-01-10, ~2.9 years stale.** Already held by this KB; re-probed, still stale. |
| [ChanMeng666/automotive-repair-management-system](https://github.com/ChanMeng666/automotive-repair-management-system) | 33 | MIT | ⚠️ Already held. Web-based, maintained to 2026-06. Reads as a portfolio project, not a shop system. |
| [srmming/repairnote-open-source](https://github.com/srmming/repairnote-open-source) | 4 | ✅ MIT (1,079 B) | 🆕 Next.js + Prisma. **Smallest credible modern base.** |
| [aon082910/repair-hub](https://github.com/aon082910/repair-hub) | 3 | ✅ MIT (1,065 B) | 🆕 Self-hosted; DTC lookup + wiring diagrams. **Strongest *reference-data* shape.** |
| [winterautollc/OpenAutoCore](https://github.com/winterautollc/OpenAutoCore) | — | — | Already held. Python/PyQt6/MySQL **desktop** app. |

**The verdict, stated so it cannot be mistaken for coverage:**

> **There is no Odoo of the independent workshop.** The best-starred option is three years stale; the
> maintained ones are single-developer projects in the 3–4★ range. Unlike healthcare (OpenMRS), education
> (Moodle) or ERP (Odoo), **the automotive service bay has no mature open-source system of record.**
> A workshop engagement therefore starts from the client's incumbent commercial DMS and adds an
> agent layer **beside** it — it does not start from an open platform. Quote it that way.

**The adjacent commercial reality to name in the same breath:** parts-identification data is a
**commercial-licence market** — `tecdoc parts catalog` returns 4 repos, all 0★ and unlicensed, several of
them RapidAPI scrapers of a paid catalogue. **TecAlliance** owns that layer and is *acquiring* AI
diagnostics capability (Autotecnic, a Spanish AI-diagnostics and workshop-training provider). The data
layer under any parts agent is **bought, not adopted** — the same verdict shape as Damoov in telematics.

### 🔴 A platform-shaped trap to refuse by name: the **`databricks-industry-solutions` org** (fleet-wide)

It presents as a library of industry accelerators and ranks top for queries like `parts demand forecasting`.
Byte-read `LICENSE` (3,432 B): *"may not be used except in connection with the Licensee's use of the
Databricks Platform Services"*, *"Databricks Confidential Information"*, *"you may not make derivative
works"*, auto-terminating. **Not open source, platform-locked, and org-wide** (confirmed on a second repo,
`digital-twin`, 3,416 B). Refuse it in every industry, not just this one.

## 🆕 2026-11-24 (third pass) — the **data-space platform** category, and it is the strongest "Odoo-shaped" base this file has

This file's test is *"a real system that can be customised with AI on top."* **Eclipse Tractus-X is the
best fit in the whole automotive KB** — it is to automotive supply chains what Odoo is to ERP: a
production, standards-governed, permissively licensed platform with a release train, a Helm chart and a
named compliance surface. It was entirely absent from this KB before today (`Catena-X` = 0 mentions in
9 files).

### 🆕 Category: automotive data space — **Eclipse Tractus-X** (the Catena-X reference implementation)

| Property | Measured value |
|---|---|
| Repositories in `org:eclipse-tractusx` | **83** (`gh api search/repositories`, 2026-11-24) |
| Licence (code) | ✅ **Apache-2.0** — byte-read on 9 repos, 11,356–11,559 B |
| Licence (non-code) | 📄 **CC-BY-4.0** — byte-read, **no NonCommercial, no NoDerivatives** |
| Release train | `R26.06`-style quarterly releases (read from `puris`'s pinned dependency table) |
| Community (secondary, IDSA) | >330 active contributors; implements **DSP** + **DCP** |
| Install path | [`tractus-x-umbrella`](https://github.com/eclipse-tractusx/tractus-x-umbrella) — **the whole dataspace as one Helm chart** |

**The customisable components, ranked by how much client work sits on each:**

| Component | ★ | Licence | What a client actually buys |
|---|---|---|---|
| [industry-core-hub](https://github.com/eclipse-tractusx/industry-core-hub) | 26 | ✅ Apache-2.0 | Data provision/consumption orchestrator. Its own claim: **"onboarding to first data exchange in days, not months."** The supplier-onboarding engagement lives here. |
| [tractusx-edc](https://github.com/eclipse-tractusx/tractusx-edc) | 96 | ✅ Apache-2.0 | The connector, with Catena-X policy + identity extensions. **Start here, not at plain `eclipse-edc/Connector`.** |
| [digital-product-pass](https://github.com/eclipse-tractusx/digital-product-pass) | 50 | ✅ Apache-2.0 | DPP / **battery passport** viewer — the open answer to the 18 Feb 2027 duty. ⏸ last push 2025-09-18: **check currency before quoting a fixed scope.** |
| [traceability-foss](https://github.com/eclipse-tractusx/traceability-foss) | 17 | ✅ Apache-2.0 | Parts traceability + quality notifications — recall and defect propagation. |
| [puris](https://github.com/eclipse-tractusx/puris) | 21 | ✅ Apache-2.0 | Short-term demand & capacity. Declares compliance to **CX-0118 / 0120 / 0121 / 0122 / 0145 / 0146 / 0018** — a named, auditable surface. |
| [sldt-digital-twin-registry](https://github.com/eclipse-tractusx/sldt-digital-twin-registry) | 19 | ✅ Apache-2.0 | Twin discovery. |
| [tractusx-sdk](https://github.com/eclipse-tractusx/tractusx-sdk) | 15 | ✅ Apache-2.0 | Python SDK on PyPI — **the surface an agent calls.** |

> **Why the `puris` standards list matters commercially:** it converts "we integrated with Catena-X" into
> *"compliant with CX-0122 Item Stock Exchange 2.0.0."* That is a **testable acceptance criterion**, which
> is what lets this be fixed-price instead of time-and-materials.

### 🆕 Category: industrial digital twin — **Eclipse BaSyx / FA³ST** (Asset Administration Shell)

The AAS is the IDTA digital-twin metamodel that Catena-X twins are expressed in. **This sub-layer is
MIT-dominant**, which is unusually friendly:

| Platform | ★ | Licence (byte-read) | Note |
|---|---|---|---|
| [eclipse-basyx/basyx-java-server-sdk](https://github.com/eclipse-basyx/basyx-java-server-sdk) | 84 | ✅ **MIT** (1,024 B) | The AAS server most deployments run. Pushed 2026-11-23. |
| [eclipse-basyx/basyx-python-sdk](https://github.com/eclipse-basyx/basyx-python-sdk) | 108 | ✅ **MIT** (1,086 B) | Python SDK. Pushed 2026-11-23. |
| [FraunhoferIOSB/FAAAST-Service](https://github.com/FraunhoferIOSB/FAAAST-Service) | 94 | ✅ Apache-2.0 | FA³ST — the alternative runtime. Having **two** maintained permissive runtimes is real optionality. |
| [eclipse-basyx/basyx-aas-web-ui](https://github.com/eclipse-basyx/basyx-aas-web-ui) | 35 | ✅ **MIT** | Ready-made twin browser — skip building a UI. |
| [admin-shell-io/aas-test-engines](https://github.com/admin-shell-io/aas-test-engines) | 30 | ✅ Apache-2.0 | **Conformance test engines** — turns a claim into a report. |

### 🔴 A platform-shaped trap to refuse by name: **sovity EDC-CE**

`sovity/edc-ce` (96★) presents as the friendly, packaged "community edition" connector and is the top hit
for `topic:catena-x`. Its 439 B `LICENSE` makes **Elastic License 2.0 the repository default**, which
forbids offering the software to third parties as a managed service. **A Globant-hosted data-space
deployment on this base would breach the licence.** Use `eclipse-tractusx/tractusx-edc` (Apache-2.0)
instead — same protocol, same ecosystem, clean grant. Full detail at `agents/top.md` **T1**.

### 🔴 And one to refuse in the telematics category: **Damoov**

`Mobile-Telematics/TelematicsApp-Android` (76★) / `-iOS` (40★) are the top results for
`insurance telematics` and look like open-source reference apps. The `LICENSE` byte-reads as
**"Damoov Service Terms"** — a commercial agreement with Damoov Pte. Ltd (Singapore) covering a
proprietary SDK and SaaS "DATA HUB". **There is no open-source UBI/insurance-telematics platform**; that
category is a commercial-SDK market. Declared, with the reason.

## 🆕 2026-11-24 — two new customisable platform categories, and the automotive-specific ERP question is answered properly

### 🆕 Category: the battery platform — `foxBMS 2` is a real customisable base, and it is the first hardware-and-software one in this file

Every platform in this file until now has been software. **[foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2)**
is a **free, open and flexible battery-management-system platform — hardware *and* software — from
Fraunhofer IISB** (Erlangen, Germany). 512★, pushed 2026-10-08.

| Property | Value |
|---|---|
| **Software grant** | **BSD-3-Clause** — byte-read `LICENSE.md`, 1,185 B |
| **Hardware + documentation grant** | **CC-BY-4.0** — attribution required |
| **Trademark line** | *"We **kindly request**…"* — ⚠️ **a request, not a licence condition** |
| **Customisable with AI on top?** | **Yes, and this is the point** — SOC/SOH estimation, thermal prediction and fault classification are exactly the layers a BMS exposes |

**How to add the AI layer** (and this is the Odoo/OpenMRS/Moodle shape applied to batteries): take
foxBMS as the **embedded platform**, use **[PyBaMM](https://github.com/pybamm-team/PyBaMM)** (BSD-3,
1,742★) as the **physics-based simulator** to generate degradation and thermal training data, and fit
the estimator against it. **See P28** for the wiring. The protocol corpora in
`patman15/BMS_BLE-HA` (Apache-2.0, ~20 vendors) and `fl4p/batmon-ha` (MIT) cover the
read-from-an-existing-pack case where the client is not building the BMS.

⚠️ **The gap inside this category:** the **estimator** layer is 🟡 **unmaintained long tail** —
`battery state of health license:mit` returns **98 repositories and every one of the top ten has 0–2
stars.** The platform and the simulator are free and mature; **the model is the build.** Price it that
way (trend **N19**).

### 🆕 Category: plant-floor asset operations — a benchmark-and-framework base, not an application

**[IBM/AssetOpsBench](https://github.com/IBM/AssetOpsBench)** — **Apache-2.0** (byte-read 11,357 B),
**2,483★**, pushed 2026-11-21 — is an **Industry 4.0 benchmark *and* framework for building,
orchestrating and evaluating agents for asset operations.** It belongs in this file because it is the
*customisable base* for the plant-floor agent layer the way Odoo is for ERP: you bring the assets,
the failure modes and the work-order integration; it brings the orchestration and, critically, the
**evaluation**.

Pair it with **`open-edge-platform/anomalib`** (Apache-2.0, 6,414★, already held) for the vision half
and **`kokikwbt/predictive-maintenance`** (MIT, 177★) for datasets. **See P27.**

### 🆕 Fleet platform — the Traccar deployment is **two** repositories

| Repo | Licence (byte-read) | ★ | Role |
|---|---|--:|---|
| [traccar/traccar](https://github.com/traccar/traccar) *(held)* | Apache-2.0 | 8,179 | Server, 200+ device protocols |
| 🆕 [traccar/traccar-web](https://github.com/traccar/traccar-web) | **Apache-2.0** — `LICENSE.txt`, 11,358 B | **1,207** | Web dashboard |

**Recorded because a deployment plan that clones one repository is incomplete.** **P5** updated.

### 🔴 The automotive-specific ERP/CRM question — asked directly, and the answer is a clean negative

The leg `open source platform automotive ERP CRM MIT Apache` was run against the general market. Result:
**there is no automotive-specific ERP or CRM under MIT or Apache.** What exists:

| Candidate | Grant | Verdict for an automotive engagement |
|---|---|---|
| **ERPNext** — markets an *"automotive ERP"* page for automotive manufacturers | **GPLv3** | ⚠️ **The closest thing to an automotive-specific open ERP, and it is copyleft.** Its automotive positioning is marketing on a general ERP, not an automotive module set. Usable, but the grant drives the deployment model. |
| **Odoo** | GPL/LGPL (byte-confirmed earlier pass) | Held — viable, grant understood |
| **Huly Platform** | **Apache-2.0** | Held — moved to *viable* on 2026-11-21, still the best permissive base |
| **Krayin CRM** | **MIT** | Permissive CRM; general-purpose, no automotive model |
| **Apache OFBiz** | Apache-2.0 *(held)* | Permissive, general ERP |
| **Tekion, and the rest of the "open source automotive software" listicle entries** | **Proprietary** | ⛔ Aggregator pages label proprietary products "open source". **Verify, always.** |

**So the finding stands and is now properly evidenced: the automotive vertical has no permissive
vertical ERP, and the DMS gap (closed as ⚫ ABSENT on 2026-11-21 with a licence-filtered query) is the
sharpest instance of it.** The approach remains **P17** — a dealer/aftersales agent layer on a
permissive *general* ERP — and the permissive base to use is **Huly or OFBiz**, not an automotive one,
because there isn't one.

### 🔴 A platform-shaped trap to refuse by name: Serial Studio

**[Serial-Studio/Serial-Studio](https://github.com/Serial-Studio/Serial-Studio)** — **7,335★**,
telemetry dashboard supporting UART, BLE, MQTT, Modbus **and CAN**. It looks exactly like the
vehicle-bench dashboard a client wants, and at 7,335★ **they will propose it.**

**Its licensing is per-file and the SPDX header is authoritative:** files marked
`GPL-3.0-or-later OR LicenseRef-SerialStudio-Commercial` are dual; files marked
`LicenseRef-SerialStudio-Commercial` **alone are proprietary** ("Pro modules", source published for
transparency only); the default `BUILD_GPL3=ON` build is **GPLv3**; and the **official binaries ship
under an EULA, not the GPL**. ⛔ **Not usable as a permissive base. Per-file licence determination is
required before any use — budget it explicitly or decline.** *The general lesson for this file: a
repository can be "open source" and still require a file-by-file grant analysis before you can say what
you are allowed to ship.*

## 🆕 2026-11-21 (third pass, 13:40Z) — the manufacturing / plant-floor gap is CLOSED, and the DMS gap is confirmed an eighth time

### ✅ Gap closed — the plant-floor layer has a customisable base after all

This file declared **"Manufacturing / plant floor — a declared gap, stated with its query"** on
2026-11-19 (section below, preserved). **The query was the problem.** The base exists, it is mature, and
it is permissive — it simply does not describe itself as automotive.

| Platform | Repo | Licence (byte-read) | ★ | Stack | Why it belongs in this file |
|---|---|---|--:|---|---|
| 🆕 **Anomalib** | [open-edge-platform/anomalib](https://github.com/open-edge-platform/anomalib) | **Apache-2.0** — `LICENSE`, 11,357 b, canonical | **6,414** / 1,047f | Python / PyTorch / OpenVINO | **The customisable base for plant-floor visual inspection.** Intel-maintained, 20+ industrial anomaly-detection algorithms, edge export built in, **pushed 2026-11-20**. Paint, weld, panel-gap, battery-module inspection. **This is the Odoo of the plant floor for this KB** — a real system to customise with AI on top, not a research drop |
| ⏸ DEye | [sundyCoder/DEye](https://github.com/sundyCoder/DEye) | **Apache-2.0** — 11,357 b | 885 / 367f | C++ | Surface/semiconductor defect inspection. **Dormant since 2023-03-14 — prior art only** |
| ⏸ SageMaker Defect Detection | [awslabs/sagemaker-defect-detection](https://github.com/awslabs/sagemaker-defect-detection) | **Apache-2.0** — 10,142 b | 62 / 25f | Python / SageMaker | Supervised steel-surface detection (NEU dataset). **Dormant since 2022-12-21, AWS-coupled — architecture reference for an AWS client** |

**What makes it a *vertical platform* rather than a model:** the engagement is to customise it against
one plant's lines and then **qualify it as an inspection tool under VDA QMC Volume 5 Part 3** — the route
Audi took for AI spot-weld inspection (`intel/market.md` → EMEA). **The audit qualification is the
deliverable; the detector is the commodity.** Full recipe: `compose/patterns.md` **P22**.

🔴 **The one trap, and it is not in any `LICENSE` file.** `anomalib`'s code is Apache-2.0. **MVTec AD —
the benchmark this entire layer reports against — is CC BY-NC-SA 4.0, non-commercial.** Train on the
client's own line images; use MVTec AD only to shortlist an algorithm internally. **Never ship
MVTec-trained weights or quote an MVTec score in a commercial proposal** (`intel/trends.md` **N17**).

### 🔴 The DMS gap — eighth consecutive confirmation, now with the reason rather than the count

A leg aimed directly at open DMS (gaze + drowsiness, permissive, automotive-grade) returned **one**
framework-grade project and it fails twice over:

| Candidate | Measured | ★ | Pushed | Verdict |
|---|---|--:|---|---|
| [kiralygomba/nottired_guard](https://github.com/kiralygomba/nottired_guard) | 🔴 **GPL-3.0** — `LICENSE`, 35,149 b | **1** | ⚠️ **2024-03-08** | **Rejected: copyleft *and* abandoned 20 months.** Head pose + gaze + blink + yawn, with a 2025 peer-reviewed preprint behind it — the only one with a method paper |

Everything else is a **single-file eye-aspect-ratio demo** (MediaPipe/dlib, 0–3★, no temporal model, no
gaze, no standards claim). One listing advertised **"EU regulation C(2023)4523-compliant gaze-zone
detection"** without naming a repo — **unverifiable, not recorded.**

🟢 **Stop filing this as research debt and start selling it.** Driver monitoring is **regulatorily
mandated in the EU** and has **no adoptable open implementation.** Every other recommendation in this
file is "adopt the open base" — which a client can do without us. **DMS is the one place where build is
the honest answer**, and it is therefore the strongest build-versus-adopt case in this KB
(`intel/trends.md` **N18**).

---

## 🆕 2026-11-21 (second pass, verification 12:45Z) — the ERP/CRM shelf re-measured; the DMS gap survives a leg aimed straight at it

**Verification pass.** The dealership/ERP leg was re-run specifically to attack the DMS gap recorded
below. **It produced no new permissive platform — the eighth consecutive negative result on this
question** — but it did produce **fresh measurements** for the candidates, which is what the gap statement
needs to stay credible.

### 🔄 ERP/CRM candidates re-measured 2026-11-21

| Platform | Measured licence | ★ | Last push | Verdict for Globant |
|---|---|--:|---|---|
| [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | **GPL-3.0** | 7,889 | **2026-11-21** | ❌ **Strong copyleft.** Very much alive — pushed the same day as this pass — and still unusable as a base a client ships proprietary work on. Correctly held as copyleft in this file. |
| [open-mercato/open-mercato](https://github.com/open-mercato/open-mercato) | **MIT** | **1,953** | **2026-11-21** | ✅ **The only permissive option, and it is a framework — not a dealership product.** Pushed the same day; genuinely active. Building a dealer layer on it is **P17** below, and it remains a *build*, not a *configure*. |
| [YetiForceCompany/YetiForceCRM](https://github.com/YetiForceCompany/YetiForceCRM) | **`NOASSERTION`** | 1,788 | 🔴 **2024-09-13** | ❌ **Rejected on two counts:** no resolvable SPDX grant **and unpushed for over two years.** Named here because listicles still recommend it as an open ERP/CRM for dealerships. |
| SuiteCRM | **did not resolve** | — | — | ❌ Named by a comparison page; **the slug did not resolve to a repository.** Not a finding. |

**The gap statement, restated with this pass's evidence:** a search aimed directly at permissive
dealership ERP/CRM returns **general-purpose business software, one permissive framework, and one
abandoned CRM.** **There is still no open-source DMS**, and the two live candidates split exactly the
wrong way — **the mature one is copyleft and the permissive one is a framework.** That is a stable,
well-measured finding across eight passes, not an absence of searching.

⚠️ **Watch the "MIT" trap in this layer specifically.** The education KB recorded *licence-by-association*
(a platform described as "founded by Harvard and MIT" rendered elsewhere as "under Apache 2.0"). The same
shape is live here: comparison pages describe permissive licences generically as "commonly MIT or Apache
2.0" in the same breath as naming dealership products. **Measure the repo; never inherit a licence from a
sentence about licences.**

---


## 🆕 2026-11-21 — Huly moves from *rejected* to *viable*, and Odoo's LGPL grant is byte-confirmed

> **Verification this pass:** licences **byte-read** from `raw.githubusercontent.com` (HTTP 200 — it
> works), liveness via `git ls-remote`, metadata via `gh api -X GET search/repositories`. The
> rendered-page channel earlier passes relied on is no longer the best available. See
> `agents/top.md` → *"What changed on 2026-11-21"*.

### 🔄 Correction: Huly's *hosted service* is discontinued — its *repository* is not frozen

The rejection table below (2026-11-19) excludes
[hcengineering/platform](https://github.com/hcengineering/platform) partly because *"the page states it
is frozen and is no longer actively maintained."* **The licence call was right; the liveness call was
not.** The README banner actually says:

> *"The hosted Huly service is being discontinued because its hosting is no longer being funded. If you
> keep important data on the hosted platform, export and back it up, and migrate as soon as possible —
> we can help you move to either a self-hosted setup or a hosted option."*

That is a **SaaS wind-down with a vendor-recommended migration to self-hosting**, not an abandoned
codebase. First-hand repository state today:

| Field | Value (read 2026-11-21) |
|---|---|
| Stars | **28,161** |
| `pushed_at` | **2026-11-09** |
| `archived` | **false** |
| Last commits | `fix(github): do not persist the Octokit client in the user integration secret` (2026-11-05), `fix(gantt)` (2026-11-04), `fix(contact)` (2026-11-02) |
| Licence (byte-read) | **EPL-2.0** — weak, file-level copyleft |

**Revised verdict: viable for a self-hosted engagement.** EPL-2.0 does not reach proprietary modules kept
in separate files, the code is actively fixed, and self-hosting is the upstream's own recommended path.
The real risk is **commercial sustainability of the vendor**, which is a diligence question, not a
licence or liveness blocker. The **Apache-2.0 claim remains false** — it is EPL-2.0, and today's search
results repeated the Apache claim again, so the secondary-source error is upstream and persistent.

**Method note worth keeping:** *"hosted service shutting down"* and *"project dead"* are different
findings, and the first is routinely published in language that reads like the second. **Check
`pushed_at` and `archived` before converting a service notice into a project obituary.**

### ✅ Odoo — the LGPL-3.0 grant, byte-confirmed

The rotation brief names Odoo as the ERP exemplar, so this is worth settling first-hand rather than
citing. `odoo/odoo` `LICENSE`, read byte for byte today, opens:

> *"Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3), as included
> below. Since the LGPL is a set of additional permissions on top of the GPL, the text of the GPL is
> included at the bottom as well. Some external libraries and contributions bundled with Odoo may be
> published under other GPL-compatible licenses."*

**LGPL-3.0, confirmed.** This is exactly why proprietary Odoo modules are viable where they would not be
under GPL or AGPL — and why an automated classifier that sees the appended GPL text and reports "AGPL-3.0"
(as one did against this shelf today) would wrongly disqualify the single most useful ERP base in this file.

### 🆕 ERP bases — one dead, one live-but-copyleft

| Platform | Repo | Licence (byte-read) | ★ | Last push | Verdict |
|---|---|---|--:|---|---|
| **XTuple** | `xtuple/xtuple` | — | — | — | 🔴 **GONE** — 404 via `git ls-remote`. Still cited in current ERP roundups. **Any shortlist naming XTuple is stale.** |
| **iDempiere** | [idempiere/idempiere](https://github.com/idempiere/idempiere) | ⚠️ **GPL-2.0** (API says `NOASSERTION`; `LICENSE.md` is the GPL-2.0 text) | 678 | 2026-11-20 | ⚠️ **Live and genuinely maintained**, but strong copyleft. Usable only where the deliverable can be GPL — not for a proprietary dealer module. |

Both were returned by this pass's `open source platform automotive ERP CRM dealership MIT Apache` query.
Neither closes the DMS gap.

### 🔴 The DMS gap — seventh consecutive confirmation

Still **no open-source dealer management system** with inventory, F&I and deal-desk modules. Today's
query returned only general-purpose ERP/CRM: OFBiz (Apache-2.0), Huly (EPL-2.0), Krayin (MIT), iDURAR
(AGPL-3.0), Open Mercato (MIT core + commercial enterprise package), Dolibarr (GPL-3.0), iDempiere
(GPL-2.0), ERPNext (GPL-3.0). **The gap is structural, not a search failure** — a DMS is a regulated,
OEM-integrated product category, and no one has open-sourced one.

What *did* appear this pass is the first **MIT-licensed dealer-operations agent layer**:
[arielcoro/dealer-ai-skills](https://github.com/arielcoro/dealer-ai-skills) (MIT, 3★, pushed 2026-10-21)
— SEO/AEO/GEO, BDC, F&I, fixed ops, equity mining as installable agent skills. It is small and
single-author, but it is the first thing in this base that speaks **dealer retail** with a real grant.
See `compose/patterns.md` for how to pair it with a permissive ERP instead of waiting for a DMS.

---

## 🆕 2026-11-19 — the DMS gap re-measured, and the first *shop-management* contract appears

### The DMS gap, now with a number instead of an impression

Four previous passes recorded "there is no open dealer management system". This pass the claim was
turned into a measurement. Query run through the GitHub REST API:

```
gh api -X GET search/repositories -f q='car dealership management in:name,description,topics pushed:>2026-01-01' -f sort=stars
```

**Result: 408 repositories. The highest star count in the entire result set is 5.** The top twenty, read
row by row, are: `mohammadumar-dev/carventory` (MIT, 5★), `ArmanAmreliya/car-dealership-inventory-system`
(no licence, 3★), `Het10-Lb/Car-Dealership-Inventory-System` (no licence, 3★), then a long tail of
1–2★ MERN/Spring Boot/PHP coursework projects, **the overwhelming majority with no licence at all**.

**This is now a hard finding, not a soft one.** There is no open-source DMS, there is no candidate that
could become one, and the 408 results are a *student-project corpus*, not a market. Any engagement
touching dealer operations integrates a commercial DMS (CDK, Reynolds & Reynolds, Tekion, Dealertrack)
or builds on a general ERP/CRM base — it does not fork an open DMS, because none exists.

⚠️ **Procurement trap:** a search for "open source DMS" will return results with real-looking READMEs.
Every one of the 408 is a coursework project. **Star count and licence are the filter**; apply both.

### 🆕 But the *shop-management* layer just got an open contract

The aftersales side is where the first real integration surface appeared — not a platform, an **API
contract wrapped for agents**:

| Platform / contract | Repo | Licence | ★ | What it gives you |
|---|---|---|--:|---|
| **Shopmonkey** (commercial SaaS; the MCP wrapper is open) | [AbbottDevelopments/shopmonkey-mcp-server](https://github.com/AbbottDevelopments/shopmonkey-mcp-server) | **MIT** | 3★ / 8f | **69 tools over the Shopmonkey REST API v3**: work orders, customers, vehicles, inventory, appointments, labour. The first repair-shop management system reachable by an agent through a permissively licensed wrapper. |
| **TeslaMate** (self-hosted vehicle data logger) | [cobanov/teslamate-mcp](https://github.com/cobanov/teslamate-mcp) | **MIT** | **142★** / 25f | Queries the TeslaMate database — drive and charge history, analytics. **The largest automotive MCP server in this KB.** Pairs with a self-hosted TeslaMate instance to give an agent a real vehicle-history corpus. |
| **NHTSA public data** | [cyanheads/nhtsa-vehicle-safety-mcp-server](https://github.com/cyanheads/nhtsa-vehicle-safety-mcp-server) | **Apache-2.0** | 3★ | VIN decode, recalls, complaints, crash ratings, investigations. STDIO or Streamable HTTP. **Free, authoritative, US-scoped** — the cheapest trust anchor for any North America aftersales agent. |
| **OEM service documentation** | [bpawnzZ/lemonwrench](https://github.com/bpawnzZ/lemonwrench) | **MIT** | 21★ | Free OEM service manuals → procedure, torque table, labelled figures. **69 makes, 1960–2025.** Turns "what is the torque spec" into a tool call instead of a hallucination. |
| **Auto.dev** (commercial data API) | [auto-dot-dev/sdk](https://github.com/auto-dot-dev/sdk) | 🔴 **no licence** | 3★ | VIN decode, listings, specs, OEM build data, recalls, payments, taxes. **Licence blocks use** — recorded so it is not re-found. |
| **Vehicle reference data** | [vehiclesdb/vehicles](https://github.com/vehiclesdb/vehicles) | ⚠️ `NOASSERTION` (data **CC-BY-4.0**) | 5★ | Makes and models for Rails apps with a bundled MCP server, no API keys. Settle the code licence; the *data* licence is stated as CC-BY-4.0. |

**The pattern to take to a client:** the aftersales opportunity is not "replace the DMS". It is
**wrap the systems the shop already pays for in an MCP contract, add the free authoritative sources
(NHTSA recalls, OEM torque specs) as separate tools, and gate every write behind a named human**. That
is `compose/patterns.md` → **P10**, now with four real, licence-checked tool sources instead of two.

### Fleet and telematics — fifth pass, still two repos

```
gh api -X GET search/repositories -f q='fleet management telematics in:name,description pushed:>2026-08-01 stars:>5'
```
**Total: 2.**

| Repo | Licence | ★ | Note |
|---|---|--:|---|
| [openremote/fleet-management](https://github.com/openremote/fleet-management) | ⚠️ `NOASSERTION` | 51★ | Telematics on top of the OpenRemote IoT platform. **Licence still unclassified by GitHub** after five passes — settle it from the file before any deliverable. |
| [santoshiimind/fleet-management-system](https://github.com/santoshiimind/fleet-management-system) | **Apache-2.0** | 8★ | FastAPI + SQLAlchemy: **OBD-II diagnostics, GPS tracking, CAN bus decoding, DTC analysis, driver-behaviour monitoring, fuel analytics, live dashboard.** The only permissively licensed open fleet stack found — and it is a **one-person project**, so treat it as a reference implementation, not a base. |

[traccar/traccar](https://github.com/traccar/traccar) (Apache-2.0) remains the real answer for GPS
telematics and is unchanged. The *AI* layer on fleet data still has to be built; nobody has published it.

### 🆕 The customisable base nobody expected: assurance, not an ERP

For four passes this section has asked "what is automotive's Odoo?" — a real system a studio can
customise. The honest 2026-11-19 answer is that the best-adopted customisable automotive base is **not
an operations platform at all**. It is
[jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite)
(**MIT, 2,907★, 141 forks**): 76 builder+reviewer skill pairs that generate the ISO 26262 / ISO 21434 /
ISO 21448 / ASPICE / AIAG-VDA artefact pack as `.xlsx`.

Its **141 forks** are the signal — that is a customisation rate, which is exactly what "a base you can
customise" means in practice.

⚠️ **Two caveats before it goes near a client:**
1. The page carries **no statement that outputs are uncertified** and no requirement that a qualified
   engineer validate them, while advertising coverage of six standards and the word "compliance".
   Generated artefacts must be **owned by a named responsible engineer**, not shipped as found.
2. Installation is **"Save skill" in Cowork or Claude Desktop**; the page names **no Claude Code or
   non-Claude runtime**. If a client's agent platform is something else, the packaging is work.

The counterpart to customise *alongside* it is
[jherrodthomas/LionDriver](https://github.com/jherrodthomas/LionDriver) (MIT, 65★), which shows what an
honest assurance repository looks like: 36 claims, 50 evidence items, **42 open defeaters, 0 accepted**,
89 V-cycle work products, and an explicit statement that **no compliance is claimed because no
assessment has been performed**.

### 🆕 In-vehicle and SDV bases added this pass

| Base | Repo | Licence | ★ | Customisation story |
|---|---|---|--:|---|
| **Smart-cockpit agent framework** | [yancent-dao/cockpit-agent-sim](https://github.com/yancent-dao/cockpit-agent-sim) | **MIT** | 98★ | Zero-backend, **tiered permissions, confirmation flow, card orchestration, fast/slow dual layer**, real third-party integrations. Its own design rule is *"add a capability = add data, not code"* — i.e. built to be extended by configuration. The most reusable in-vehicle HMI agent base found. |
| **SDV reproducible image** | [eclipse-leda/leda-distro](https://github.com/eclipse-leda/leda-distro) | **Apache-2.0** | 21★ | Yocto build setup for Eclipse SDV.EDGE. This is what makes Kuksa / Velocitas / Ankaios boot on real target hardware. Low stars, high leverage. |
| **SDV systems engineering** | [de4sdv/DE4SDV](https://github.com/de4sdv/DE4SDV) | **Apache-2.0** | 13★ | **SysML v2**, MBSE, product-line engineering, digital continuity, continuous compliance. The only open SysML v2 automotive base found; pairs with the assurance layer above. |
| **Edge message bus** | [nanomq/nanomq](https://github.com/nanomq/nanomq) | **MIT** | 2,666★ | MQTT broker built for **Edge & SDV**. The transport under a connected-vehicle deployment. |
| **Zero-copy IPC** | [eclipse-iceoryx/iceoryx](https://github.com/eclipse-iceoryx/iceoryx) | **Apache-2.0** | 2,212★ | For hard latency budgets in AUTOSAR Adaptive / ROS 2 stacks. |

### 🆕 Manufacturing / plant floor — a declared gap, stated with its query

```
gh api -X GET search/repositories -f q='automotive manufacturing quality inspection AI in:name,description pushed:>2026-06-01 stars:>3'
```
**Total: 0 repositories.**

There is **no open-source automotive plant-floor quality/inspection AI** above 3★ pushed in the last six
months. The one adjacent asset is
[aws-samples/sample-manufacturing-automotive-ai-toolkit](https://github.com/aws-samples/sample-manufacturing-automotive-ai-toolkit)
(**MIT-0**, 19★/7f) — *"a collection of sample AI agents for Automotive and Manufacturing use cases"*,
the **first hyperscaler-published** automotive agent sample set in this KB. **MIT-0 requires no
attribution**, which makes it the most permissively licensed asset recorded here and the natural
starting point for a plant-floor proof of concept. It is samples, not a platform — size the work
accordingly.

### 🔴 Still rejected, carried forward

The 2026-11-13 rejections stand and were **not** re-probed this pass (no new information):
`idurar/idurar-erp-crm` (claims MIT, is **AGPL-3.0**, 9.0k★) and `hcengineering/platform` / Huly
(claims Apache-2.0, is **EPL-2.0**, 28.1k★, **and declared frozen / no longer actively maintained**).
New this pass, same category of error: [`aureuserp/aureuserp`](https://github.com/aureuserp/aureuserp)
and [`open-mercato/open-mercato`](https://github.com/open-mercato/open-mercato) are described in
secondary sources as fully open while **Open Mercato's own description states the core is MIT with
enterprise modules licensed separately** — a dual-licence structure, not a permissive one. Verify the
module you actually need, not the repository root.

## 🆕 2026-11-13 — a new customisable base appeared, and it is not an ERP: an open L2 ADAS stack

The premise of this file is *"start from something that already works, add the agentic layer above it."*
Until today every base here was a **business** system — fleet, ERP, CRM, telematics. This pass adds the
first credible base that is a **vehicle** system.

| Platform | Repo | Licence | ★ | What you customise |
|---|---|---|--:|---|
| 🆕 **Vision Pilot** | [autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot) | **Apache-2.0** | **927** | *"Free and fully open-source L2 ADAS stack powered by End-to-End AI technology"*; README: *"a productionizable and safety certifiable implementation."* Ships **ACC, FCW, AEB, LKAS, LDW, ISA and single-lane hands-free highway Autopilot**, **mapless**, from **one front monocular camera (52–55° HFOV, 1–2 MP)** on **ONNX Runtime, GPU or CPU**, with Docker, an optional ROS 2 interface and CARLA 0.9.16 closed-loop simulation. Three swappable models — **AutoSpeed**, **AutoSteer**, **AutoDrive**. 196 forks, 4,282 commits. Roadmap: radar fusion, 8 MP/120° camera, **ISO 26262 + ISO 8800**. |

**Why this belongs in *verticals* and not only in `repos/foundations.md`.** It is the "Odoo for ADAS" shape
this KB has never had: a running system a client already recognises, which you extend rather than invent.
The customisation surface is concrete — swap or retrain **AutoSpeed/AutoSteer/AutoDrive**, add the client's
own sensor set, retarget the hardware, keep the feature set. And because the camera requirement is a
**single 1–2 MP monocular camera on CPU-capable inference**, a proof of concept is affordable in a way an
Alpamayo-class engagement is not.

⚠️ **Two honest limits to state before a client hears "certifiable".** Certification is a **roadmap item,
not a status** — "safety certifiable" is the project's own aspirational wording. And the current input is
**one narrow-FOV camera**: no radar, no surround view, until the roadmap lands. It is a genuine L2 base,
not an L3 shortcut.

**Pair it with** [autoware-safety-island](https://github.com/autowarefoundation/autoware-safety-island)
(Apache-2.0 — licence read from `license.rst` after GitHub mislabelled it "Other"; 608 commits) and
**Eclipse S-CORE** below. Those three are the first open answer to *"how would we ever certify this"*.

---

## 🆕 2026-10-31 — the DMS gap now has an open *contract*, though still no open DMS

**This is the most consequential change to this file since it was written.** For four passes the conclusion
has been: the dealership layer is a closed oligopoly, there is no "Odoo for dealerships" to fork, and
engagement work is therefore bespoke integration against proprietary DMS APIs. **The first two still hold.
The third no longer does.**

| Project | Repo | Licence | Stars | What it specifies |
|---|---|---|--:|---|
| 🆕 **Auto Agent Protocol** | [auto-agent-protocol/auto-agent-protocol](https://github.com/auto-agent-protocol/auto-agent-protocol) | **Apache-2.0** (spec, schemas, code) · docs **CC BY 4.0** | 110 | *"The open automotive contract for MCP, A2A and Personal Agent Protocol: dealer discovery, inventory, evidence, pricing and consented inquiries."* **v3.1** per README, additive over the published **3.0** contract (AAP 2.x must migrate to 3.0 first). Dealer domains advertise capability by publishing an **Agent Card**, a **Poppy document** and **`llms.txt`** pointing at live **MCP**, **A2A** and **PAP** endpoints; the MCP tool catalogue and A2A OpenAPI are served from versioned **`/v3.0/`** paths. Independent project, built on Google's A2A (Apache-2.0, Linux Foundation). |

**What it changes for scoping an engagement.** The integration target becomes a **published, versioned
contract** rather than a per-vendor negotiation. A dealer-group client can be made agent-reachable —
discoverable inventory, verifiable vehicle facts, consented lead capture — **without replacing their DMS**,
which is the objection that has killed this conversation historically. The consent model is in the spec
("consented inquiries"), which is also the part a LATAM/LGPD or EU engagement will be asked about first.

🔴 **The honest caveat, and it is a big one: adoption is unverified.** The specification's existence,
licence and version are verified first-hand. **How many dealerships actually serve these endpoints today is
unknown** — nothing found this pass establishes it. Pitch it as *"an open contract exists and we can
implement both sides of it"*, **not** as *"the industry has standardised"*. Confirming real deployments is
the single highest-value question for the next pass.

## The DMS gap — the underlying finding, unchanged across four passes

The 2026-10-15 pass recorded *"no open-source Dealership Management System exists."* This pass searched
again (`open source dealership management system 2026 automotive aftersales repair shop GitHub`) and the
finding is **more precise, and more useful**:

**There is no open-source DMS. There *are* open-source independent-repair-shop managers — and they are
small, copyleft, or abandoned.** Named, so nobody re-searches this next pass:

| Project | Repo | Licence | Stars | State |
|---|---|---|---|---|
| 🆕🔄 OpenAuto | [winterautollc/OpenAutoCore](https://github.com/winterautollc/OpenAutoCore) | ⚠️ **GPL-3.0** | 9 | *"Automotive Shop management Software."* Python + PyQt6 + MySQL; customers, estimates/invoices, scheduling, custom pricing matrix. 71 commits, README screenshots dated Sep 2025. **Live, tiny, and GPL — unusable as a base for a proprietary deliverable.** |
| 🆕 RepairOS | [ChanMeng666/Automotive-Repair-Management-System](https://github.com/ChanMeng666/Automotive-Repair-Management-System) | not read | — | The most feature-complete hit (Flask + multi-tenant SaaS, RBAC, Stripe billing, work orders) — **archived by its owner on 2026-07-08**. Dead end; recorded so it is not rediscovered as a candidate. |
| 🆕 GarageBuddy | [dimitar-grigorov/GarageBuddy](https://github.com/dimitar-grigorov/GarageBuddy) | not read | — | ASP.NET Core MVC garage management, service history. README marks features "work in progress". |

**Conclusion unchanged, evidence stronger:** the automotive retail layer is a closed oligopoly — **CDK,
Reynolds & Reynolds, Tekion, DealerSocket** — and dealership AI vendors integrate *into* those systems
rather than replacing them. There is no "Odoo for dealerships" to fork, and the repair-shop projects above
do not scale into one.

Two consequences for pricing an engagement:
1. Dealership/aftersales work is **integration against proprietary DMS APIs**, not customisation of an
   open base. Scope the API-access negotiation as its own line item.
2. A generic ERP/CRM base (below) plus a VIN/parts/service-order domain model is the only open starting
   point — and that modelling work is the differentiator, not commodity.

## Fleet, telematics & connected-vehicle platforms

| Platform | Repo | Licence | Stars | Stack | Use case |
|---|---|---|---|---|---|
| 🔄 **Traccar** | [traccar/traccar](https://github.com/traccar/traccar) | Apache-2.0 | 7.9k | Java | *"Open source GPS tracking platform - self-hosted or managed, 200+ device protocols."* Multi-tenant user/permission management, so several client accounts run on one server. **The best permissive starting point in this KB for fleet work.** |
| 🆕🔄 **Eclipse SDV fleet-management blueprint** | [eclipse-sdv-blueprints/fleet-management](https://github.com/eclipse-sdv-blueprints/fleet-management) | Apache-2.0 | 27 | Rust/containers | Not a product — a **runnable reference fleet stack**: Kuksa CSV Provider → Kuksa Databroker → FMS Forwarder → Eclipse uProtocol → FMS Consumer → InfluxDB → Grafana, with an **FMS Server exposing the rFMS API**. Use it when the client is an OEM/truck maker who wants fleet data *from the vehicle's own SDV stack* rather than from an aftermarket tracker. |
| ⏸ **Fleetbase** | [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | ⚠️ **AGPL-3.0** | 4.3k | PHP/Laravel + Ember | Modular logistics operating system; fleet and transport management, extension-based. Far richer than Traccar — but AGPL, so a hosted client deliverable triggers source obligations. Legal sign-off required. |
| 🆕 **Fleet Management System** (Navari) | [navariltd/Fleet-Management-System](https://github.com/navariltd/Fleet-Management-System) | ⚠️ **GPL-3.0** | 12 | Python / **Frappe** | *"Open-source fleet management solution built on the Frappe framework, designed for transportation companies, logistics providers, and organizations managing vehicle fleets."* Interesting only because it rides **Frappe/ERPNext**, so a client already on that stack gets fleet inside their ERP. **GPL-3.0** (README + badge; the GitHub sidebar shows a License link but does not name it, so the README is the source) — copyleft, excluded as a base. 18 forks, default branch `develop`. |
| ⏸ **OpenRemote** | [openremote/openremote](https://github.com/openremote/openremote) | ⚠️ **AGPL-3.0** | 1.9k | Java | 100% open IoT platform — device integration, rules, custom apps; fits connected-vehicle/charging telemetry. Sidebar shows no licence name; `LICENSE.txt` read directly (2026-10-15) = **AGPL v3, © 2016 OpenRemote Inc.** |

## ERP / CRM bases for aftersales, parts and dealer operations

| Platform | Repo | Licence | Stars | Stack | Use case |
|---|---|---|---|---|---|
| ⏸ **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ **LGPL-3.0** | 55.0k | Python | Ships a **Fleet** module out of the box plus inventory, purchasing, maintenance and CRM — shortest path to a working parts/service/fleet back office. `LICENSE` read directly (2026-10-15) = **LGPL v3**. Community edition only; Enterprise is proprietary. |
| ⏸ **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | 1.1k | Java | ERP + CRM + e-commerce + supply-chain and manufacturing resource planning in one Apache-2.0 framework. **The most permissive full ERP base**; strongest fit for parts distribution and manufacturing-side work. Heavier to learn than Odoo. |
| 🆕 **Dolibarr** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | ⚠️ **GPL-3.0** | 7.8k | PHP | *"Dolibarr ERP CRM is a modern software package to manage your company or foundation's activity."* Surfaced this pass as an ERP/CRM base for aftersales. **GPL-3.0 read from the sidebar — ruled out**, and recorded so it is not rediscovered: Odoo (LGPL-3.0) is the softer-copyleft option and **OFBiz (Apache-2.0) is the permissive one**. Default branch `develop`. |
| ⏸ **Krayin CRM** | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | MIT | 24.0k | PHP/Laravel | Open-source CRM for customer, lead and sales management. MIT — cleanest licence of any CRM here. Good base for a dealer-lead / test-drive-booking front end. ⚠️ Some advanced features (e.g. multi-tenancy) are paywalled. |
| 🆕 **AureusERP** | [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | **MIT** | 12.2k | PHP/Laravel + **FilamentPHP** | *"Free and Open Source ERP software."* **The cleanest-licensed full ERP in this file** — MIT, where Odoo is LGPL-3.0 and OFBiz is Apache-2.0 but heavy. Modules for accounting, inventory, HR and CRM. For an aftersales/parts back office that must ship as a proprietary client deliverable, this is now the **first** base to evaluate: Laravel+Filament is fast to extend and the grant has no carve-out. 12.2k★ means real adoption, unlike most MIT ERP claims. |
| 🆕 **Open Mercato** | [open-mercato/open-mercato](https://github.com/open-mercato/open-mercato) | ⚠️ **MIT core + separate commercial licence for `packages/enterprise`** | 1.9k | TypeScript / Next.js / PostgreSQL | *"The AI-Engineering Foundation Framework for business apps."* Ships CRM and ERP modules with multi-tenancy, RBAC, events and domain modules decided as conventions — explicitly designed so coding agents extend it rather than re-deciding architecture, which is an unusual and genuinely useful fit for a Globant engagement. ⚠️ **Read the carve-out before scoping:** the repo badge says MIT, but `packages/enterprise` is **not** MIT. Verify which modules a client needs fall inside the MIT boundary. |

### 🔴 Rejected this pass — two "open source" ERP/CRM claims that failed verification

Both were returned by `open source platform automotive ERP CRM dealership MIT Apache` as permissively
licensed. **Neither is.** Recorded so no future pass re-admits them.

| Repo | Search summary claimed | **Repository page says (read 2026-11-13)** | Why excluded |
|---|---|---|---|
| [idurar/idurar-erp-crm](https://github.com/idurar/idurar-erp-crm) | *"fully open-source under the MIT license"* | 🔴 **AGPL-3.0**, 9.0k★ | **Strong network copyleft.** A hosted client deliverable triggers source obligations. The claim was simply false. |
| [hcengineering/platform](https://github.com/hcengineering/platform) (**Huly**) | *"licensed under Apache License 2.0"* | 🔴 **EPL-2.0**, 28.1k★ — **and the page states it is "frozen and is no longer actively maintained"** — 🔄 **see 2026-11-21 above: the licence call stands, the "frozen" call does not. Hosted *service* discontinued; repo pushed 2026-11-09, `archived: false`. Revised to VIABLE self-hosted.** | **Wrong on two counts**, and the second is worse: a 28.1k-star project that looks alive in every search result is **dead upstream**. Never base an engagement on it. |

**The lesson, stated plainly because it keeps recurring.** Four ERP/CRM licence claims were probed this
pass and **three were wrong or incomplete** — one false MIT, one false Apache-2.0 on an abandoned repo, one
MIT with an undisclosed commercial carve-out. Only AureusERP's claim held exactly as stated. **For this
layer in particular, a search summary is a lead and the repository page is the source.**

## In-vehicle platform — the base for OEM/Tier-1 SDV engagements

For OEM work the customisable base is **not** an ERP. It is, bottom to top:

**COVESA VSS** (signal vocabulary, MPL-2.0) → **Eclipse Kuksa Databroker** (in-vehicle data layer,
Apache-2.0) → **Eclipse Ankaios** (workload orchestration on automotive HPCs, Apache-2.0) →
🆕 **Eclipse S-CORE** (Apache-2.0, ASIL-B-targeted platform core, releasing ~monthly, latest `v0.7.3`
07 Oct 2026, dual C++/Rust with the Ferrocene toolchain).

The ready-made topologies are published, not hypothetical: the
[fleet-management blueprint](https://github.com/eclipse-sdv-blueprints/fleet-management) above, and the
wider [eclipse-sdv-blueprints](https://github.com/eclipse-sdv-blueprints) organisation (an **org** URL,
not a repo — `git ls-remote` cannot probe it and plain page fetches return HTTP 403 through this session's
proxy, so it is the one link here verified only indirectly, via its `fleet-management` repository above).
**Do not invent
this architecture for a client — adopt the blueprint and spend the budget on their domain.**

🆕 **Commercial-support answer for a risk-averse OEM:** founding member **Qorix** sells a commercial
middleware distribution built on S-CORE. That matters in a procurement conversation — the open project has
a paid-support path, so "unsupported open source" is not a valid objection.

## How to add the AI layer

1. **Pick the base by licence constraint first**, not by features. If the client needs a proprietary hosted
   product, the clean bases here are Traccar (Apache-2.0), OFBiz (Apache-2.0), Krayin (MIT),
   the SDV blueprint (Apache-2.0), 🆕 **AureusERP (MIT)** and 🆕 **Vision Pilot (Apache-2.0)** — with
   🆕 **Open Mercato (MIT)** usable only outside `packages/enterprise`. Odoo, Fleetbase, OpenRemote and
   OpenAutoCore all carry copyleft obligations, and 🆕 **idurar-erp-crm (AGPL-3.0)** and 🆕 **Huly
   (EPL-2.0, frozen)** are excluded outright.
2. **Expose the domain over MCP or a typed tool API** — vehicle, VIN, repair order, parts, telemetry signal.
   Use **VSS names** for anything vehicle-signal-shaped so the model's vocabulary matches the industry's.
   🆕 **And do not invent the outward-facing contract either:** for anything dealer-facing (discovery,
   inventory, pricing, consented inquiries) implement **Auto Agent Protocol v3.x** above rather than a
   bespoke schema. 🆕 For diagnostics, the MCP servers in [`../agents/top.md`](../agents/top.md) already
   define the tool shape — `obd2-mcp` (MIT) even **bundles a mock vehicle**, so the integration can be
   demonstrated to a client before any hardware exists.
3. **Wrap existing workflows with agents** rather than replacing them: eligibility checks, claim validation
   against repair orders, parts substitution, service scheduling.
4. **Put a human gate on anything that actuates a vehicle or commits money.** Still the one consistent
   design feature across every credible automotive agent reviewed in this KB — and it is what makes the
   EU AI Act's human-oversight duty demonstrable rather than asserted.
5. **Conversational UI / API last.** The value is in the domain model and the gate, not the chat box.

---
*Verified 2026-11-13 (previous passes 2026-10-31, 2026-10-26). 🆕 = new this pass. 🔄 = licence/stars read today. ⏸ = carried forward and
labelled. Where a licence is listed as "not read", the URL is confirmed live and the licence was deliberately left blank rather than guessed.
`curl` and `api.github.com` are both HTTP 403 in this session, so the rendered repository page is the verification channel.*

---

## 🆕 2026-11-21 (fourth pass) — the dealership-DMS question is now CLOSED, and with better evidence

This KB has recorded **seven consecutive negative results** on "is there a permissive open-source
dealership DMS / automotive ERP-CRM". Every one of those came from **web search and listicles**, which
can only ever support *"we did not find one."* This pass asked the **licence-filtered GitHub index**
directly, which supports a much stronger claim.

**Queries and the complete result sets — not a sample, the whole return:**

| Query | Every repository returned |
|---|---|
| `dealership management system DMS license:mit` | `Defcon27/Autorizz-…-NodeJS-Express-MongoDB` **88★, last push 2022-11-21**; `imtutul/dms` **0★, 2019-03-03**; `timsa-m/ebenezar-dms` **0★, 2026-11-20** |
| `car dealership inventory management license:apache-2.0` | `Casey-Jeremy/car_dealership` **0★, 2025-09-19** (a dealership *website*, not a DMS) |

**The finding, stated at the strength the evidence now supports: there is no maintained permissive
open-source Dealer Management System on GitHub.** Not "none found" — the licence-filtered index over
all of GitHub returns **nothing above 88★, and the 88★ entry is a student project abandoned in 2022.**
This is the **8th negative and the first authoritative one.** It is now safe to tell a client, in
writing, that a dealership build starts from a framework and not from a product.

**What that means for an engagement, unchanged but now defensible:**
- [open-mercato/open-mercato](https://github.com/open-mercato/open-mercato) (**MIT**, 1,953★) remains
  the only permissive option and is a **framework, not a dealership product** — budget the domain model.
- The copyleft suites are real but carry obligations: **ERPNext GPL-3.0**, **Dolibarr GPL-3.0**
  (7,889★), **Opentaps GPL-2.0**. `YetiForceCRM` is `NOASSERTION` and unpushed since 2024-09;
  `SuiteCRM` did not resolve.
- 🆕 **Say the quiet part in the proposal:** the DMS market (Tekion, CDK, Reynolds) is proprietary with
  no open flank. **The open opportunity is not replacing the DMS — it is the agent layer beside it**,
  which is why `agents/top.md`'s Auto Agent Protocol row matters more than any ERP fork would.

## 🆕 ECU development benches — a real vertical tool category, newly recorded

Not ERP, but the platform category a studio most often needs to sit beside: the **ECU development and
test bench**, where the commercial incumbents (Vector CANoe/CAPL, ETAS) run five figures per seat.

| Platform | Licence | ★ | What it replaces |
|---|---|--:|---|
| [ecubus/EcuBus-Pro](https://github.com/ecubus/EcuBus-Pro) | ⚠️ **Apache-2.0 in `package.json` only — no `LICENSE` file in the tree** | **914** | **CANoe/CAPL-class bench.** UDS, CAN-TP, DoIP, LIN, TypeScript scripting *"like CAPL"*, HIL test. Functionally the strongest open option; **get the licence file added before it carries a deliverable.** |
| [TOSUN-Shanghai/TSMaster](https://github.com/TOSUN-Shanghai/TSMaster) | **LGPL-2.1** (byte-read, 26,526 b) | 442 | *"A powerful open environment for automotive bus monitoring, simulation, testing."* **APAC-origin (Shanghai)** — relevant where a client's supply chain already runs TOSUN hardware. ⚠️ LGPL: link, don't absorb. |
| [COVESA/dlt-viewer](https://github.com/COVESA/dlt-viewer) | **MPL-2.0** (372 b short form) | 557 | AUTOSAR **Diagnostic Log and Trace** viewing — the log side of the same bench. |

⚠️ **Licence-classifier correction worth carrying:** the first read of `TSMaster` and `autoas/as`
reported plain "GPL". **LGPL's own text contains the string "GNU GENERAL PUBLIC LICENSE"**, so a naive
grep mislabels LGPL as GPL — and the difference decides whether a client can link against it. Match
`LESSER` first. Re-read: **TSMaster = LGPL-2.1**, **`autoas/as` = GPL-3.0** (*"Version 3, 29 June 2007"*).

---

## 🔌 New on 2026-11-24 (second pass) — CSMS: the charging platforms you can actually customise

> A **CSMS** (Charging Station Management System) is this plane's equivalent of Odoo or OpenMRS: a real,
> running system a studio starts from and puts an AI layer on. Three exist as credible open source.
> Licences **byte-read** from `raw.githubusercontent.com`; stars from `gh api search/repositories`,
> 2026-11-24.

| Platform | ★ | Licence (byte-read) | Served from | Verdict for a studio |
|---|---|---|---|---|
| [citrineos/citrineos-core](https://github.com/citrineos/citrineos-core) | 311 | ✅ **Apache-2.0** (11,338 B) | `main/LICENSE` | **The recommended starting point.** OCPP 2.0.1-native CSMS, **LF Energy** governed, OCPP 1.6 added in 1.6.0. Permissive, so a client fork can stay closed. |
| [citrineos/citrineos-ocpi](https://github.com/citrineos/citrineos-ocpi) | 23 | ✅ **Apache-2.0** (11,356 B) | `main/LICENSE` | The OCPI module on top of CitrineOS — i.e. the piece that discharges the **23 CFR 680.108** roaming duty. Small, but it is the one that maps to a regulation. |
| [EVerest/EVerest](https://github.com/EVerest/EVerest) | 299 | ✅ **Apache-2.0** (11,356 B) | `main/LICENSE` | **LF Energy**, station-side rather than back-office. Pionix reports EVerest is the first pre-certified stack for **Plug & Charge** on OCPP 1.6 *and* 2.0.1, AC and DC; the `2026.02.0` release moved the project to ~6-month stable releases and fixed 15 security issues across OCPP and ISO 15118 handling *(project/vendor-reported — not independently verified here)*. |
| [steve-community/steve](https://github.com/steve-community/steve) | **1,154** | ⚠️ **GPL-3.0** (35,146 B) | `master/LICENSE.txt` | **The most-starred dedicated CSMS — and the one you most likely cannot ship.** Java, OCPP 1.6, mature, widely deployed. GPL-3.0 means a distributed derivative must carry the same terms. Fine as an operated internal tool or a reference; a trap in a product SOW. |
| [dallmann-consulting/OCPP.Core](https://github.com/dallmann-consulting/OCPP.Core) | 304 | ⚠️ **GPL-3.0** (35,148 B) | `main/LICENSE` | .NET CSMS + management UI. Same copyleft constraint as SteVe. |
| [evcc-io/evcc](https://github.com/evcc-io/evcc) | **7,654** | ✅ **MIT** (1,089 B) | `master/LICENSE` | Not a CSMS — a **smart-charging daemon with the plane's broadest device abstraction** (wallboxes, inverters, meters, vehicles). For a site/depot engagement this is often the faster base than a CSMS, and MIT. |

### 🧭 The build-vs-buy line this plane actually draws

**Stars point the wrong way here.** Ranked by stars, the dedicated CSMS answer is SteVe (1,154★). Ranked
by *what a studio can put in a client product*, the answer is **CitrineOS (311★, Apache-2.0)** — a third
the stars, and the only governed, permissive, OCPP-2.0.1-native CSMS in the set. The two most-starred
CSMS projects (SteVe 1,154★, OCPP.Core 304★ — 1,458★ combined) are **both GPL-3.0**, against
**334★ of permissive CSMS** (CitrineOS core + OCPI). *Popularity in this plane is concentrated in the
licences a consultancy cannot ship* — the same shape the technology plane found in its COBOL layer,
and worth saying out loud before a client picks on GitHub stars.

### ⚠️ Correction to a claim this pass nearly published

An earlier draft of this section stated that **SteVe is AGPL-3.0**. It is **GPL-3.0** — confirmed by
byte-read (`master/LICENSE.txt`, 35,146 B, title line *"GNU GENERAL PUBLIC LICENSE Version 3"*), in
agreement with the API's SPDX field. The error was in this pass's own detector, not in the source; the
mechanism is recorded as **N26** in `intel/trends.md`. The distinction is not academic for a CSMS —
AGPL §13 would reach network operation of a hosted charging back-office, which is exactly how a CSMS is
used — so the wrong label would have changed a client's build-vs-buy answer. Caught before commit.

---

## ♻️ New on 2026-11-30 (seventh pass) — vehicle circularity: **the platform tier is empty for the third consecutive measurement, and the customisable base is in a different discipline**

This file's job is real, customisable platforms — Odoo-for-ERP, OpenMRS-for-health, Moodle-for-education.
**On the vehicle-circularity plane there is no such platform for the operations, and padding this section
would be the wrong answer for the third time running.** What is new is that this pass found where the
customisable base *does* live: not in a dismantling system, but in the **life-cycle and material-accounting
stack**, which is a genuine, governed, installable platform category.

### What was searched, and what came back

| Category searched | Result | Verdict |
|---|---|---|
| ELV / dismantling / depollution management | `end-of-life vehicle dismantling` → [timeandspacemedia160/Kw-Auto-Wreckers](https://github.com/timeandspacemedia160/Kw-Auto-Wreckers) | 🔴 **One hit, 0★, no licence — and it is a scrap-yard's marketing website, not software.** |
| Vehicle scrapping / scrappage workflow | `vehicle scrappage` → [AnushaaPV/ScrapNet](https://github.com/AnushaaPV/ScrapNet-A-Blockchain-Based-Vehicle-Scrappage-System), [Mahsa-NHH/WeightProject](https://github.com/Mahsa-NHH/WeightProject) | 🔴 **Both 0★, both unlicensed.** One is a student blockchain project. No CoD/RVSF workflow system exists. |
| ELV module on an existing ERP | `Saalamandras/odoo-vfu-manager` (carried from two earlier passes) | 🔴 **0★, no licence.** Independently re-confirmed: **the one Odoo ELV module remains the only one, and remains unusable.** |
| Recycled-content compliance platform | `recycled content compliance`, `topic:circular-economy` | 🔴 Nearest is `eu-ppwr-compliance-tracker` (Apache-2.0) — **packaging, not vehicles.** |
| Dismantling-information system | `IDIS` | ⚠️ **IDIS is proprietary** (the industry's standardised dismantling-information system). No open equivalent, and the regulation's formal tie to it **could not be established** — `.europa.eu` is unreachable from this session. |

**Three independent measurements, three empties.** This is now a settled property of the plane rather than
a thin search, and this file should not be re-probed for an ELV operations platform. Price it as new
development.

### 🆕 The category that *does* exist: the LCA platform, and it is Odoo-shaped

**openLCA is a genuine platform in this file's sense** — a governed, installable, extensible application
with a plugin model, an IPC API, a vendor (GreenDelta) actively enlarging it, and a documented data-exchange
format. It is the first base this plane has produced.

| Base | Licence (byte-read) | ★ | Why it qualifies as a customisable platform | The constraint that shapes the architecture |
|---|---|--:|---|---|
| [GreenDelta/olca-app](https://github.com/GreenDelta/olca-app) | ⚠️ **MPL-2.0** (16,726 B, `9744cedce099`) | 273 | Desktop LCA application, 13 years old, pushed 2026-11-26; modular (`olca-modules`, 58★) with a documented **IPC** API (`olca-ipc.py`, 45★, MPL-2.0) and a Python client ecosystem. Reads and writes the industry interchange formats. | **MPL-2.0 is file-level copyleft.** Changes to openLCA's own files must be published; a **separate module** calling it over IPC need not be. **Build across the IPC boundary, not inside the tree** — the same decision the sixth pass took for SUMO/EPL-2.0. |
| [LCA-ActivityBrowser/activity-browser](https://github.com/LCA-ActivityBrowser/activity-browser) | ⚠️ **LGPL-3.0** (7,651 B, `3b7f43ac63ac`) | 211 | The GUI over Brightway, with a **real plugin mechanism** (`ScenarioLink` is one). Pushed the day of this pass. | LGPL: link, don't absorb. If the client wants bespoke UI, build it on the **BSD-3 engine** and leave this one running alongside. |
| [ccomb/volca](https://github.com/ccomb/volca) | ✅ **Apache-2.0** (11,357 B, `7df059597099`) | 12 | **The permissive alternative to both**, and the only one that is an engine *and* an API *and* an MCP server. Young (created 2025-11) and small, so it is a base you adopt with eyes open — but its licence imposes nothing. | No copyleft constraint at all. The risk is maturity and bus factor, not terms. |

🔴 **The constraint that no licence choice removes, and it must be in the proposal, not discovered in
delivery:** every one of these platforms is an **empty engine without a life-cycle inventory database**, and
the dominant database — **ecoinvent** — is a **paid subscription**. openLCA's own documentation conditions
model sharing on *"provided the database licenses allow it."* **This is the third plane in this KB where the
tool is free and the reference data is rented** (N93: priced parts catalogue on the claims plane, a
commercial emission-factor API on the emissions plane). `IE_data_commons` (28★, MIT) is the open
counterweight and should be checked first, but **no permissive substitute for ecoinvent was found on this
pass.**

### Consequence for an engagement

The honest pitch on this plane is **not** "we customise the industry platform", because for ELV operations
there isn't one — and it is **not** "we build it all", because the accounting platform already exists and is
good. It is:

> **"We stand up openLCA or volca as the accounting platform, we build the vehicle-specific material model
> on the BSD-3/MIT engines (`premise`, `Regioinvent`, `RECC-ODYM`), we build the ELV operations layer from
> scratch because nothing exists to adopt, and the ecoinvent subscription is the client's line item from
> day one."**

That split — **adopt the accounting, build the operations, rent the data** — is the plane's architecture, and
it is recorded as **P55**.

## 🌍 New on 2026-11-30 (sixth pass) — emissions & energy compliance: **the certification platform tier does not exist, and the regulator's own tool is the closest thing to one**

Same finding shape as the repairer tier on the claims plane, but with a sharper twist: here a platform-grade
artefact **does** exist — it just belongs to the regulator and is licensed accordingly.

**What you can actually customise (two real bases):**

| Platform | Licence | ★ | What it gives you as a base | The catch |
|---|---|--:|---|---|
| [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | ⚠️ **EPL-2.0** (byte-read, 14,197 B) | 4,296 | A genuine platform: microscopic traffic simulation with **HBEFA / PHEMlight emission modules**, GUI, TraCI/libsumo APIs, Eclipse Foundation governance, pushed **2026-11-29**. The one place on this plane where "adopt the platform, build the agent" still applies. | **EPL-2.0 is file-level copyleft.** Changes to SUMO's own files must be published; a separate module that calls it need not be. **Architect the AI layer as a separate module from day one** — this is a design decision, not a licence footnote. |
| [NatLabRockies/fastsim](https://github.com/NatLabRockies/fastsim) | ✅ **Apache-2.0** (11,357 B) | 68 | The permissive vehicle-energy engine to build a product *around*: ICE→HEV→PHEV→BEV, light through heavy duty, built for large scenario sweeps. | A **library, not a platform** — no UI, no workflow, no multi-user state. The product surface is yours to build, which is the opportunity. |

**The regulator's tool, and why it is not a base:** [JRCSTU/CO2MPAS-TA](https://github.com/JRCSTU/CO2MPAS-TA)
(27★, **EUPL-1.1**) *is* the EU's type-approving CO2 simulator — the artefact a filing runs through. It is
**reciprocal-licensed and unmaintained since 2023-11-15**, while Euro 7 applied to new type approvals on
**2026-11-29**. You can run it; you cannot build a proprietary product on it, and you should not promise a
client a dependency whose upstream has been quiet for three years on a live deadline.

🔴 **The tier that is genuinely empty — stated rather than padded:**

- **No open homologation / type-approval dossier platform.** `vehicle certification compliance` returns
  **six repositories in total, every one 0★ and unlicensed.** There is no OpenMRS, no Odoo, no Moodle for
  vehicle certification. This is a declared absence, measured, not an unsearched gap.
- **No open fleet-CO2 compliance platform** for EU 2019/631, China CAFC, India CAFE-3 or Brazil PROCONVE L8.
- **No open test-cell / dynamometer management system** (`dynamometer` and `dyno` were both 0 in this KB and
  returned nothing tableable).
- **ELV/depollution confirmed empty again:** the one Odoo module that exists for end-of-life vehicle
  treatment (`Saalamandras/odoo-vfu-manager`) is **0★ and unlicensed** — independent confirmation of the
  previous pass's circularity verdict.

**Consequence for an engagement:** on this plane the honest pitch is **not** "we customise the industry
platform", because there isn't one. It is **"we build the compliance product on a permissive physics engine
(FASTSim + RouteE) and keep the copyleft simulator (SUMO) and the regulator's EUPL tool (CO2MPAS) behind a
process boundary."** That boundary is the architecture — see **P52**.

## 🧾 New on 2026-11-29 (fifth pass) — the claims & collision-repair vertical: **the repairer's platform tier does not exist in open source, and that is the finding**

This file's job is real, customisable platforms — Odoo-for-ERP, OpenMRS-for-health. **On the post-crash
claims plane there is no such platform, and padding this section would be the wrong answer.** What was
searched and what came back:

| Category searched | Result | Verdict |
|---|---|---|
| Body-shop / garage management | `garage management workshop auto repair` → `smart-garage-management`, `Bayflow`, `autofix_frontend`, `servicehub`, `zhuatech-autocare` | 🔴 **Every hit 0★.** No customisable repairer platform exists. |
| Repair estimating | `repair estimate parts pricing` → `AutoEstimateAI`, `VDIP`, `automobile-intelligence`, `BayOPS-AI`, `mobile-part-iq` | 🔴 **Every hit 0★.** The valuation tier is empty, not thin. |
| Claims administration | `topic:insurtech`, `topic:insurance claims` | 🔴 Top permissive hits are **health**-claims or generic CRM. `prolinkinfo/InsuranceProCRM` (77★) has **no licence**; `dariofinardi/CoveStudio` (31★) is **AGPL-3.0**. |
| Insurance messaging (ACORD) | `ACORD insurance data standard` | 🔴 **One repo exists** — [api-evangelist/acord](https://github.com/api-evangelist/acord), 5★, **no licence**, and a *catalogue of API specs*, not an implementation. |
| Microinsurance admin | `openIMIS` | ⚠️ **Real and substantial, but out of plane** — `openimis/*` is **health** microinsurance (GPL-3.0 backend modules), not motor. Recorded so the next pass does not re-probe it as a motor claims platform. |

### So what does a claims engagement customise?

**Not a vertical platform — a vendor estimate plus an open evidence layer around it.** The honest
architecture on this plane is three parts, and only two of them are Globant's:

1. **The estimate** — rented from **CCC**, **Solera/Qapter** or **Tractable** (the three-vendor oligopoly;
   see `intel/market.md` §Global). Not adoptable on open terms, because the moat is the **priced parts
   catalogue**, not the model.
2. **The identity and privacy layer** — fully open and permissive: `corgi` (ISC) or `vininfo` (BSD-3) for
   VIN, `nhtsa-api-wrapper` (MIT) for live vPIC, and **`dashcam_anonymizer` (MIT) as a mandatory
   pre-ingest face/plate blur** for any GDPR or LGPD pipeline. See `repos/foundations.md` §Q1.
3. **The evidence and reconciliation layer** — the billable gap. A model inventory for the NAIC
   supplement, a reconciliation trail between the vendor's estimate and the repairer's invoice, and the
   PLD-grade provenance record EMEA needs from 9 Dec 2026. See **P49** and **P51**.

> 🔴 **The procurement precondition, before any of the above.** The **ACES/PIES** reference databases
> (VCdb, Qdb, PCdb, PAdb) are a **paid, revocable, non-transferable** Auto Care Association subscription,
> and **passing that data to a third party requires the third party to hold its own "Authorized
> Contractor" Limited Use License Agreement. A systems integrator IS that third party.** A client's own
> subscription does **not** cover Globant. Resolve this before architecture, not during delivery —
> **P51**.

### Held, and still the right answer for the adjacent service lane

The **dealer/DMS and aftersales** question is already settled in this file (2026-11-21, fourth pass) and
the **diagnostic-access / SOVD** plane is held elsewhere in this KB. This section does not reopen either.
The bridge artefact between those planes and this one is
[`mickeyl/LTSupportAutomotive`](https://github.com/mickeyl/LTSupportAutomotive) (MIT, 257★) — **OBD2 *and*
VIN decoding in one permissive library**, which is why it appears in both `repos/foundations.md` §Q1 and
the diagnostics layer.

## 🧭 New on 2026-12-05 (fifteenth pass) — mileage integrity: **the platform tier is NOT empty for once, and the answer is a telematics platform that already has odometer as a first-class field**

**Eleven consecutive passes of this file have recorded an empty or absent platform tier on the plane of
the day.** This pass breaks that run, and the artefact is strong, permissive, enormous and shipping today.

### 🥇 The platform: Traccar — Apache-2.0, 8,270★, pushed **2026-12-05** (the day of this pass)

[**traccar/traccar**](https://github.com/traccar/traccar) — **Apache-2.0**, byte-read **11,358 B
`cfc7749b96f6`**, **8,270★**, pushed **2026-12-05**. Open-source GPS/telematics server with device
management, geofencing, reports and computed attributes.

🟢 **And odometer is not an afterthought in it — it is a named model attribute, read from the source, not
from the README** (which does not mention it at all): `src/main/java/org/traccar/model/Position.java`
declares **`KEY_ODOMETER = "odometer"`**, **`KEY_ODOMETER_SERVICE = "serviceOdometer"`** and
**`KEY_ODOMETER_TRIP = "tripOdometer"`** — **three distinct odometer concepts** (total, service-interval,
trip) plus a `ComputedAttributesHandler` for deriving values. ==> **This is the "adopt the platform, build
the agent above it" model that `P17`/`P43` already use in this KB, and for the first time on a compliance
plane the platform is permissive, huge, and already holds the exact field the mandate is about.**

**Why that matters commercially, precisely.** `N145`: the EU's 2 December 2026 agreement extends odometer
reporting to readings **between** periodic tests, **including from connected vehicles**. **Traccar is
already the open-source connected-vehicle reading collector.** The missing piece is not the collector; it
is the **register and its endpoint** (`P520`), plus the **plausibility logic** — and Traccar's computed
attributes are the natural seam to attach it to. ⚠️ **Boundary stated: Traccar collects from devices it
manages; it is not a register of record and has no notion of a statutory reading, a workshop
attestation or a jurisdiction's duty. Those are the build.**

### The adjacent business platforms that already hold an odometer field (verified by bytes, 2026-12-05)

| Platform | Licence (byte-read) | ★ | Fit, and the licence consequence |
|---|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ **LGPL-3.0** 43,529 B `abc09dad5f84` — **badge reads `NOASSERTION`** | 56,331 | Fleet module records odometer readings per vehicle. **Biggest customisable business platform here.** 🔴 **LGPL-3.0, so the SOW needs legal review on linking — and the badge is wrong** (`N`-register item 4 in `repos/foundations.md` §AA). |
| [frappe/erpnext](https://github.com/frappe/erpnext) | ⚠️ **GPL-3.0** 35,149 B `3972dc9744f6` at **`license.txt`** | 41,895 | Vehicle/fleet management with odometer logging. 🔴 **Copyleft.** **And a seven-name licence probe reports this project as unlicensed** — see the false-negative finding in `§AA`. |
| [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | ⚠️ **GPL-3.0** 35,151 B `e79e9c8a0c85` (`COPYING`) | 7,930 | ERP/CRM with fleet add-ons. 🔴 Copyleft, **and a third distinct GPL-3.0 byte size**. |
| [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | 🔴 **AGPL-3.0** 34,353 B `cf968c541adc` | 5,074 | Fleet/logistics platform. 🔴 **Network copyleft — the worst licence shape for a hosted register.** Excluded from `P520`–`P524` for that reason. |

==> **The licence gradient of this plane's platform tier is unusually clean and it points one way: the only
permissive option is Traccar, and the four large business platforms are all copyleft (LGPL/GPL/AGPL).**
**Planning input: a hosted mileage register built on Odoo, ERPNext, Dolibarr or Fleetbase carries a
copyleft obligation on the service; built on Traccar it does not. Quote accordingly.**

### 🔴 What does not exist, stated so the silence is not read as coverage

- 🔴 **There is no open-source mileage register platform.** Not one. The instrument that works — **Car-Pass,
  345,500,000 readings, fraud cut roughly 40-fold in twenty years** — is a **statutory non-profit running
  a closed database**, and it publishes **no code and no API** (`N149`).
- 🔴 **No vertical platform models a jurisdiction's mileage-recording duty.** None of the five above has a
  concept of a statutory reading, an authorised workshop attestation, or a register of record.
  ⚠️ **Established by vocabulary census and source/metadata reading — the five platforms' data models were
  not opened field by field. Strong inference, not a measurement.**
- 🔴 **No platform exists for the EU's new between-tests reporting leg** (`N145`), which is the part that
  needs workshops and connected vehicles to feed one register. **Traccar covers the vehicle side only.**
- 🔴 **carVertical, CARFAX, CARFAX Canada, AutoCheck and Car-Pass are all proprietary.** The plane's entire
  commercial category is closed; **`FrancoisChastel/OpenVIN` (MIT, 2★) is the only open artefact that even
  claims the category**, and it is one person's project.

## 🛢️ New on 2026-12-08 (twenty-fourth pass, pase 34) — OBFCM / real-world consumption: **the EU put the collection point at the PTI station, and the PTI station is the emptiest software category this KB has measured — `periodic technical inspection station software` returns ZERO repositories**

**The duty.** Member States collect the OBFCM counters **at periodic roadworthiness tests since
20 May 2023** (Implementing Regulation **(EU) 2021/392**) and report to the Commission **annually by
1 April**. So the regulated moment happens in a **workshop**, on **workshop diagnostic equipment**, in front
of a **vehicle owner who must be told they may refuse**.

| Query (`search/repositories`, 2026-12-08) | Repos |
|---|---|
| `periodic technical inspection station software` | 🔴 **0** |
| `workshop management vehicle` | 223 (generic, no duty awareness) |
| `garage management system` | 2,135 (generic; acronym-level noise) |

🔴 **There is no open platform for the place where the duty is performed.** Not thin — **zero**. Every
earlier plane in this KB found *something* at the point of performance; this one does not.

### The customisable bases that do exist — verified this pass

| Platform | Repo | Licence | ★ | Pushed | Fit for this plane |
|---|---|---|---|---|---|
| **Traccar** | https://github.com/traccar/traccar | ✅ **Apache-2.0** | **8,284** | **2026-12-08** | **The one permissive base.** Already models the duty's two quantities as first-class attributes. |
| **Odoo** (Fleet) | https://github.com/odoo/odoo | ⚠️ **NOASSERTION** from the API | 56,377 | **2026-12-08** | Ships a fleet module — `fleet_vehicle_odometer` returns **126** code hits. Workshop/ERP wrapper, **licence must be read before use**. |
| **ERPNext** | https://github.com/frappe/erpnext | 🔴 **GPL-3.0** | 41,987 | **2026-12-08** | Viable as a workshop back office; **copyleft, so it belongs behind a process boundary**, per this KB's standing rule. |

🥇 **THE FINDING THAT MAKES THIS BUILDABLE: Traccar already has the data model and none of the duty.**
Measured by `search/code` on 2026-12-08:

| Probe in `traccar/traccar` | Hits |
|---|---|
| `KEY_ODOMETER` | **137** |
| `KEY_FUEL_USED` | **29** |
| `fuelConsumption` | 7 |
| `OBFCM` | 🔴 **0** |

⇒ ***!!! **Traccar carries BOTH quantities OBFCM mandates — cumulative distance and cumulative fuel — as
first-class, named attributes, and has ZERO awareness of the regulation that makes them a legal record.
The gap is therefore NOT a data-model gap. It is a PROVENANCE gap: the platform cannot say where a number
came from, whether the owner consented to it, or that it must be deleted after forwarding. That is the
entire product, and it is the part no platform has.*** !!!

📌 **Consistent with the mileage-integrity plane (pase 25), which found Traccar already treats odometer as a
first-class field.** **The same base serves both planes, and for the same reason: Traccar models the
*reading* and nobody models the *duty around the reading*.**

### What the AI layer is actually for here — and what it is not

🔵 **It is not for reading the counter.** That is deterministic byte decoding, and
`Anush-aj/obfcm` (MIT, zero dependencies) does it. **Putting a model between the OBD connector and a legal
record would be a defect, not a feature.** The regulated value must be exact.

🟢 **It is for the three jobs around the reading, all of which are judgement under conflicting evidence:**

1. **Plausibility triage at the bay.** A counter can return an all-bits-set *"not available"* sentinel, a
   frozen value, or a value inconsistent with the vehicle's recorded mileage. `obfcmQualityChecker` (MIT)
   is the deterministic half; deciding **re-read / accept / flag** while the car is still on the ramp,
   in seconds, against the station's own history, is the agentic half.
2. **Consent and storage-limitation enforcement as code.** Norway's model: the workshop **must inform** the
   owner of the right to opt out; the workshop, its **diagnostic-equipment supplier**, the **data transfer
   agent** and the **road administration** may each hold the data **only until it has been passed on**.
   **That is four actors, four retention clocks and a refusal path — and it has zero open artefacts.**
3. **Explaining the gap to the fleet that pays for it.** `camilofdlr/LDV_OBFCM` (MIT, pushed 2026-11-13)
   is the published starting point: how much of the real-world gap is explained by observable technical and
   operational variables, by powertrain.

🔴 **Declared platform gaps.** No open PTI-station platform (0 repos). No open client for any Member-State
OBFCM ingestion endpoint, though **Norway, Slovakia and Germany all run the collection operationally**. No
platform anywhere implements the **opt-out** or the **cascading deletion** chain. **The entire commercial
category — workshop diagnostic equipment and the data-transfer agents between the bay and the
administration — is proprietary**, exactly as `carVertical`/`CARFAX` closed the mileage plane's commercial
category.

## 🛑 New on 2026-12-08 (twenty-fifth pass, pase 35) — mandated AEB: **the platform tier is the SIMULATOR tier, and a simulator is not admissible evidence** — while the category the duty actually creates (the homologation evidence platform) has **no open member this pass could measure**

**The platform question on this plane is different from every previous pass, because the duty has no data
product.** There is no counter to read, no register to query, no certificate to issue. There is a **vehicle
behaviour**, verified by **physical test**, and two completely different buyers of software around it.

### The platforms that exist, and what they are actually good for

| Platform | Repo | Licence | ★ | What a studio can build on it |
|---|---|---|---|---|
| **esmini** | https://github.com/esmini/esmini | **MPL-2.0** | 958 | **The closest thing to a regulation runner.** Plays OpenSCENARIO/OpenDRIVE; the plane's one regulation-first artefact targets it |
| **scenariogeneration** | https://github.com/pyoscx/scenariogeneration | **MPL-2.0** | 393 | Generates the scenario set **programmatically** — one regulation clause → a parameter sweep |
| **CARLA** | https://github.com/carla-simulator/carla | **MIT** | 14,788 | Sensor-realistic closed loop; where perception-level false-activation work is feasible |
| **Autoware** | https://github.com/autowarefoundation/autoware | **Apache-2.0** | 12,304 | A full stack to instrument when the client has no stack of their own |
| **Apollo** | https://github.com/ApolloAuto/apollo | **Apache-2.0** | 26,938 | As above, APAC-weighted; ⚠️ **no push since 2026-04-16** |
| **openpilot** | https://github.com/commaai/openpilot | **MIT** | 64,343 | A shipping ADAS stack — **customisable, and outside the duty's scope** |

🔴 **MPL-2.0 is the licence of the two most useful rows, and it is NOT MIT/Apache/BSD.** File-level
reciprocity: **modifications to esmini's and scenariogeneration's own files must be published**, while a
client's separate files may stay closed. 📌 **This is workable for a studio and must be said out loud in
the proposal — the composition that is most useful on this plane is the one with the strongest licence
condition on it.** `pyoscx/scenariogeneration` additionally appends its own copyright line to the licence
text (see `repos/foundations.md` Layer AC).

### 🔴 The category the duty creates, and nobody open has built

**A mandated performance test produces an evidence problem, and the evidence problem is where the two
regions diverge completely:**

| Region | Who signs off | The software the duty actually implies |
|---|---|---|
| **EMEA** | A **technical service / approval authority** issues the type approval | A **dossier builder**: test plans, witnessed-run records, instrumentation traceability, R152-clause coverage, variant/version families |
| **North America** | The **manufacturer self-certifies** — no third party signs | An **internal evidence file** that must survive a defect investigation years later: test configuration, software build identity, retest triggers |

🥇 **The same physical test implies two different products, and the North American one is the harder sell
and the larger liability.** Self-certification means **nobody external ever validates the file**, so its
only audience is a future NHTSA investigation or a plaintiff's expert. ⇒ ***!!! **No open platform in this
category was found. `PDGamerSG/warrant` (0★, 🔴 **no licence**) asks precisely the right question — *"which
braking tests still count after this software change?"* — and cannot be adopted. **The regression-scope
question for a mandated physical test is an unoccupied software category with a dated duty behind it in
four regions.*** !!!

### 🔴 What this pass could NOT measure, and will not pretend to

- 🔴🔴 **openPASS, the one open platform built specifically for prospective ADAS/AEB effectiveness
  assessment, is UNMEASURED.** Absent from GitHub under three probed names (`ls-remote` exit=128, control-
  equal) and its canonical Eclipse GitLab host returned **HTTP 000**. **This is the single most important
  gap in this section**, because it is the only candidate that may already occupy the category above.
  📌 **Next pass: reach `gitlab.eclipse.org` and measure openPASS's licence, activity and scope before
  proposing to build anything in this category.**
- 🔴 **Eclipse-hosted automotive platforms are invisible to this KB's method.** openMDM (measured-data
  management, the ASAM ODS world — the natural home of track-test evidence), Kuksa and the SDV projects are
  **all outside GitHub** and have therefore **never appeared in any census in this file**. **Declared as a
  method defect.**
- ⚠️ **No commercial homologation-management platform is named here.** Such products exist in the
  type-approval services market; **this pass did not verify any of them**, and names them as **absent from
  this measurement**, not absent from the world.

## 🆘 New on 2026-12-09 (twenty-sixth pass, pase 36) — mandated eCall: **the platform tier is NOT empty, but every member of it sits on the side of the duty the client is not** — and the one category the duty actually creates, the in-vehicle eCall stack, has no open member at all

**The platform question on this plane, stated precisely.** The duty (Regulation (EU) **2015/758**,
**UN R144**) binds the **vehicle manufacturer** to emit a **Minimum Set of Data** on crash. The
PSAP-side duty binds the **member state**. So "what platform does a client already run?" has two
completely different answers depending on which side of the duty they are on — and open source only
answers one of them.

### The platform tier that exists — the receiving side

These are real, running systems a client may already operate, customisable with AI on top in the
same way Odoo or OpenMRS are elsewhere in this file:

| platform | ★ | licence | pushed | what it is, and the licence TRIGGER |
|---|---|---|---|---|
| [signalwire/freeswitch](https://github.com/signalwire/freeswitch) | 5,358 | ⚠️ API `NOASSERTION` — **unresolved, do not quote** (`G1079-7`) | **2026-12-08** | Software-defined telecom stack. The media plane of a modern PSAP. |
| [kamailio/kamailio](https://github.com/kamailio/kamailio) | 3,019 | ✅ **GPL-2.0**, read from file | **2026-12-09 (today)** | The SIP server that routes the call. **Trigger: DISTRIBUTION** ⇒ a hosted deployment may carry a **private fork**. |
| [open5gs/open5gs](https://github.com/open5gs/open5gs) | 2,839 | ⚠️ API **AGPL-3.0** | **2026-12-09 (today)** | 5G core **+ IMS** — the packet-switched transport the **2026-01-01** duty requires. **Trigger: SERVING** ⇒ **no private fork; sidecar only.** |
| [dec112/viewer](https://github.com/dec112/viewer) + [dec112/ng112-js](https://github.com/dec112/ng112-js) | 1 / 6 | ✅ **GPL-3.0** / **AGPL-3.0**, read from file | 2026-11-19 / 2026-10-09 | The closest thing to a **PSAP control-centre application** plus its NG112 client library. **The only purpose-built NG112 platform pair measured.** |
| [ellanetworks/psap](https://github.com/ellanetworks/psap) | 1 | 🔴 **BUSL-1.1**, read from file (API: `NOASSERTION`) | **2026-12-08** | A PSAP for calls and texts. **Source-available, NOT open source** — it cannot be treated as a customisable base today. |

🟢 **So unlike the OBFCM plane (pase 34), where `periodic technical inspection station software`
returned ZERO repositories, this plane HAS a platform tier — and three of its members were pushed
within two days of this pass.** 🔵 **But read the trigger column before promising anything: the two
biggest members trigger OPPOSITELY, so "we will extend your existing stack" is a `fork` engagement
on Kamailio and a `sidecar` engagement on Open5GS. That is a different architecture, a different
estimate and a different SOW clause.**

### 🔴 The category the duty creates has no open member

**There is no open in-vehicle eCall platform.** Not a thin one — none.

- `"NG eCall"` → **0** repositories. `"UNECE R144"` → **0**. `"in-band modem"` → **0**.
- The three artefacts that *do* implement the MSD (`weltond/eCall-MSD-Decoder`,
  `jonesir/ecallmsdperencoder`, `weltond/AutomationWithCANalyzer`) carry **no licence file at all**
  — **123★ of supply that cannot lawfully be built on**, absence proved with 14 filenames on the
  real default branch and controls in both directions.
- The one permissively-licensed on-plane artefact, `rizwan3659/ecall-router` (**MIT**, 1,068 B), is
  a **0★ routing experiment in C**, not a platform.

📌 **And the cause is measured rather than guessed: `EN 15722:2020`, which defines the MSD, is
PAYWALLED — 1,385 SEK for the PDF at SIS, with BSI and ANSI previews showing front matter only.
`"EN 15722"` → 1 repo, `"EN 16072"` → 1, `"EN 16454"` / `"EN 17184"` / `"EN 17240"` → 0 each. Five
standard numbers, two repositories.** 🔵 **This is a commercially attractive emptiness, not a
discouraging one: the first line item is buying a standard, and the resulting position is defensible
precisely because the open-source world structurally has not read it.**

### What a studio can actually customise here, by region

- **EMEA** — the client is almost certainly on the **compliance** side and **late**: the
  packet-switched type-approval date was **2026-01-01** and has passed. The customisable base is the
  **bench**, not the product: `herlesupreeth/docker_open5gs` (**598★**, API BSD-2-Clause) stands up
  open5gs + IMS + RAN in Docker and is the cheapest standing NG-eCall test rig in existence.
- **North America** — **there is no duty**, so there is no compliance platform to extend. The real
  opening is the **subscription-lapse** problem: crash notification is commonly bundled into paid
  connected-vehicle services that expire, which the American College of Surgeons has publicly
  criticised. **That is a product opportunity requiring no regulation.**
- **APAC** — **China GB 45672-2025** (reported mandatory **2027-07-01**, status conflicted) and
  **India AIS-140** (VLTD + **panic button**, gated on the fitness certificate and permit) both
  create platform demand, and **`AIS-140` returns 72 repositories** — the largest on-plane
  population of any instrument name on this plane. **That is where a customisable base is most
  likely to already exist, and it was not enumerated this pass** (`G1079-13`).
- **LATAM** — **no eCall mandate was located for Brazil or Mexico**, so there is **no platform
  category here at all** today. ⚠️ **Declared, not inferred — and see `G1079-9`: a
  Portuguese-language item of 2026-06-17 about an SOS function possibly failing in ~6.4 M cars was
  returned as a headline only and not read. It could change this paragraph.**

### ⚠️ Declared on this section

- 🔴 **No commercial eCall certification or homologation platform is named here.** Such products
  exist (the vendor certification pages found this pass advertise exactly that service); **this pass
  verified none of them**, and names them as **absent from this measurement**, not absent from the
  world.
- 🔴 **Whether any platform above handles eCall/MSD specifically is UNMEASURED** (`G1079-8`):
  `search/code` reaches only this session's attached repositories and `repos/{owner}/{repo}` returns
  **HTTP 403** for unattached ones. **They are listed as SIP/IMS transport, which is established.**
- ⚠️ **Five licence labels in this section are the API's, unread** (`G1079-7`), including
  FreeSWITCH's `NOASSERTION` — and on this very plane `NOASSERTION` covered **PolyForm
  Noncommercial**, a **counterfeit MIT**, **BUSL-1.1** and plain **GPL-2.0**. **An unread
  `NOASSERTION` must not reach a client deliverable in either direction.**

## 🔧 New on 2026-12-10 (twenty-seventh pass, pase 37) — mandated RMI access: **the workshop-platform tier is the emptiest this KB has measured since the PTI station, and the platform that actually serves the plane is a TELEMATICS server that never mentions the regulation**

**The category the duty creates** is a *garage management system that can hold an accreditation* —
operator record, authorised-technician roster, token custody, audit trail of every security-related
lookup. **It has no open member.** Measured rather than assumed:
`garage management system vehicle repair` → **27 repositories**,
`workshop management automotive repair orders` → **5**. 🔴 **Read by name, the 27 are student and
portfolio projects: the most-starred is `Hazrat-Ali9/Car-Service-Frontend` at 87★ with NO LICENCE
OBJECT, and the rest sit at 0–1★ (`AutoFix-Garage`, `Abe-Garage`,
`Vehicle-Repairing-Garage-Management-System`, `smart-garage-management-system` at 5 KB). Of the 5,
one is GPL-3.0 at 71 KB and one is `NOASSERTION`.** 🟢 **Nothing in either set is customisable
infrastructure. This reproduces the result this KB has now published for the PTI station, the
homologation evidence platform and the in-vehicle eCall stack.**

🥇🥇 **But the platform tier is NOT empty — it is filed under another noun.** The member that
actually serves this plane is a **telematics server**:

| Platform | Repo | Licence | Stars | Size | Pushed | Why it is the one |
|---|---|---|---|---|---|---|
| **Traccar** | [traccar/traccar](https://github.com/traccar/traccar) | **Apache-2.0** | 8,292 | 28,808 KB | 2026-12-08 | Permissive, maintained this week, **and it already decodes India's AIS-140** (`ItsProtocolDecoder.java`, 11,928 B) |
| Fleetbase | [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | **AGPL-3.0** | 5,115 | 31,435 KB | 2026-12-10 | Modular fleet/logistics platform — **AGPL-3.0 fires on SERVING, so a hosted offering is the trigger case** |
| Odoo (Community) | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (byte-read; API says `NOASSERTION`) | 56,419 | 18,851,369 KB | 2026-12-10 | The ERP the client already runs; parts, labour, invoicing. **LGPL-3.0 fires on LINKING — a shipped module is the trigger case, a hosted instance is not** |
| Dolibarr | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | GPL-3.0 | 7,953 | 1,799,431 KB | 2026-12-10 | Lighter ERP/CRM alternative for an independent workshop chain |
| Eclipse Leda | [eclipse-leda/leda](https://github.com/eclipse-leda/leda) | Apache-2.0 | 22 | 98,314 KB | 2026-10-12 | In-vehicle Linux distribution for the SDV side of the engagement |
| Eclipse Velocitas | [eclipse-velocitas/vehicle-app-python-sdk](https://github.com/eclipse-velocitas/vehicle-app-python-sdk) | Apache-2.0 | 10 | 1,963 KB | 2026-12-09 | Vehicle-app SDK; permissive, low adoption, actively pushed |

🟢 **Six rows, six real repositories, six licences read this pass; all six probed live by
`git ls-remote` exit code on 2026-12-10.**

📌 **The Odoo row is the one to be careful with, and the scheduled prompt names Odoo by name.**
GitHub's API reports **`NOASSERTION`** for a repository whose `LICENSE` (43,529 B, HTTP 200,
byte-identical on `master` and `18.0`) says **in line 3**: *"Odoo is published under the GNU LESSER
GENERAL PUBLIC LICENSE, Version 3"*. **So the single most-named customisable platform in this whole
knowledge base is mislabelled by the instrument this KB uses most.** ⚠️ **And the naive check makes
it worse: `grep -c 'MIT'` on that file returns 4, every hit inside `PERMITTED` or `LIMITED` in the
LGPL warranty boilerplate (`§184`).**

🔵 **Recipe shape, so the table is actionable.** Put **Traccar (Apache-2.0)** at the data layer
because it is the only permissive member that already speaks a mandated telematics protocol; put
**Odoo (LGPL-3.0)** at the commercial layer for parts, labour and invoicing, and keep the studio's
own code **out of process** from Odoo (REST/XML-RPC, not a linked module) so the LINKING trigger
never fires; and **do not promise anything on the SERMI side of the boundary** — the operator still
has to be accredited by a national CAB, and no software substitutes for that. Full wiring in
`compose/patterns.md`, **P589–P595**.

## 🔋 New on 2026-12-11 (twenty-eighth pass, pase 38) — regulated battery health: **the platform tier exists, is permissive and live, and is one definition away from being the compliance product**

**The shape of this plane is the opposite of pase 37's.** The repair-information plane had an
**accreditation gate**: open supply was structurally zero because no fork can issue itself a legal
identity. Here there is **no gate at all** — no accreditation, no paid standard, no token, no register.
The artefact is a **number computed on board**, the method is published, and the substrate is
**Apache-2.0 and BSD-3-Clause**. 📌 **So the reason open supply is zero is not permission and not
money. It is that nobody has read the definition.** That makes this the **cheapest plane this KB has
measured** — and the one where first-mover advantage decays fastest, because the barrier is knowledge.

**Platforms that can carry an AI/analytics layer on top, in the sense this file means it:**

- **[foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2)** (BSD-3-Clause software, 525★, pushed
  2026-10-08) — the Odoo of this plane: a complete, documented, automotive-grade BMS platform that a
  client can deploy and that a studio can extend. It **already has two independent state-estimation
  tables** (`se_tableSocEstimation`, `se_tableSohEstimation`), so adding a third that emits **SOCE** to
  the regulated definition is an extension of an existing pattern, not new architecture (`§199`).
- **[LibreSolar/bms-firmware](https://github.com/LibreSolar/bms-firmware)** (Apache-2.0, 280★, pushed
  **2026-12-08**) — the lighter alternative, on Zephyr, with real battery front-ends. **Most recently
  pushed artefact on the whole plane.**
- **[TRI-AMDD/beep](https://github.com/TRI-AMDD/beep)** (Apache-2.0) + **[jepegit/cellpy](https://github.com/jepegit/cellpy)**
  (MIT) — the data layer: cycling-test ingestion and cell-data wrangling, which is what a **durability
  family** acceptance test consumes.
- **[pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM)** (BSD-style) — the physics layer, and
  the only principled way to obtain the **fade exponent** that decides which Euro 7 checkpoint actually
  binds (`§195`, `§197`, and the executable recipe `P598`).

⛔ **What NOT to start from, and the reason is licence, not quality:**
**[diyBMSv4](https://github.com/stuartpittaway/diyBMSv4)** is the most-starred open BMS (1 148★) and is
**Creative Commons Attribution-NonCommercial** (`§194`) — excluded from any paid engagement by the
licence's own words, and reported as `NOASSERTION` by the GitHub API, so a star-ranked shortlist puts it
first and a licence-aware shortlist removes it. **[vesc_bms_fw](https://github.com/vedderb/vesc_bms_fw)**
is live and mature but **GPL-3.0**, and firmware linked into a vehicle ECU is precisely the distribution
GPL-3.0 reaches.

🔵 **The honest sales line for this tier.** The client is not buying a battery model — they already have
one, or can have `PyBaMM` for nothing. **They are buying the mapping from the number their BMS computes
to the number the type-approval authority accepts**, plus the monitor-accuracy evidence
(`§197`: California's revoked-but-drafted rule tolerates an **8 pp** over-report for MY2026–28 and
**5 pp** from MY2029, and the UN draft fails a family below **90 %** of monitor values in spec). **That
mapping is a document and a test harness, not a research project** — and `§188` says nobody has
published one.

## 🔊 New on 2026-12-11 (twenty-ninth pass, pase 39) — the **minimum-sound compliance** category: the platform tier is **a fourth failure mode** — there is no platform at all, and the plane's *whole* population would fit in one repository

**What a platform would be here.** On every other plane in this KB the platform tier is a running
system an AI layer can sit on: a DMS, a workshop system, a fleet manager, a BMS. On this plane the
equivalent would be an **acoustic type-approval bench** — capture, band analysis, pass/fail against
the tables, a report an approval authority accepts. **It does not exist in open source, in any
licence, at any star count.**

📌 **Measured, not assumed:** `"ISO 16254"` **0** · `"minimum sound requirements"` **0** ·
`"UN R138"` **0** · `"GB/T 37153"` **0** · `"acoustic vehicle alerting"` **5** ·
`"FMVSS 141"` **2**, against controls `"zzqx octave band"` **0** and
`"invented sound pressure zzqx"` **0**. **The entire on-plane population is nine repositories, of
which the largest two are a 24.5 MB vendor project dump and a 17.7 MB 2021 repo, and the only one
that conforms is 57 KB.**

🔵 **The four failure modes this file has now recorded, in order of discovery.** Pase 31 (tyres):
**54 real platforms, not one with a licence file**. Pase 32 (ISA): **large, mature, almost entirely
copyleft**. Pase 37 (RMI): **the emptiest tier measured** — a handful of shop systems behind an
accreditation gate. Pase 39 (minimum sound): **no tier at all**, and the reason is different from
all three — **the artefact a platform would wrap is a 20-line pass/fail test, so nobody built a
platform around it.** ⇒ **Absence here is not a market signal about demand; it is a statement about
how small the deliverable is.**

### What to start from instead — and this is a genuinely short list

- 🥇 **[elecnix/ev-sound-synth](https://github.com/elecnix/ev-sound-synth)** — **MIT**
  (`1 075 B`, `e16acc951fb7`), **pushed 2026-12-04**. Not a platform, but it already contains the
  regulated tables (`evsound/fmvss141.py`, `2 940 B`, `0a48ab66e8f1`), the four-band decision
  procedure, the speed staircase and a `verify` entry point that re-measures rendered files. **It
  is the nearest thing to a bench that exists, and its licence lets a studio sell work built on
  it.**
- 🥇 **[pyfar/pyfar](https://github.com/pyfar/pyfar)** — **MIT**, fractional-octave filter banks
  from an acoustics institute, live (2026-12-04). **The analysis half of the bench.** ⚠️ Its
  `LICENSE` still carries the template's unfilled `[2020] [The pyfar developers]` placeholders
  (`§209`) — the grant is MIT and the copyright holder is a placeholder; worth a client's legal
  team knowing before it goes into a deliverable.
- 🥇 **[LCAV/pyroomacoustics](https://github.com/LCAV/pyroomacoustics)** — **MIT**, 2 027★, live.
  **The measurement geometry**: R138's 2 m and 7.5 m microphone positions are propagation
  problems, and this models them.
- 🔵 **[python-acoustics/python-acoustics](https://github.com/python-acoustics/python-acoustics)**
  — **BSD-3-Clause**, 566★, but **last pushed 2023-12-10** and **not indexable** by code search.
  Usable, and not maintained; `pyfar` is the live alternative.

⛔ **What NOT to start from, and the reason is licence, not quality.** **Six of the nine on-plane
artefacts carry no licence file at any of six candidate names** — including
[csteinmetz1/ev-sound-analysis](https://github.com/csteinmetz1/ev-sound-analysis), which is
*precisely* the FMVSS-141 compliance analyser a client would ask for, and
[AKNIN2001/FIAMM-AVAS---GEN2-S32K144-Project](https://github.com/AKNIN2001/FIAMM-AVAS---GEN2-S32K144-Project),
the only automotive-grade unit on the plane (`§219`). **All six are live — `git ls-remote` `rc=0` —
so this is a licence absence, not a dead-repo absence.** Without a licence grant neither can enter
a paid engagement, whatever their technical merit.

🔵 **The honest sales line for this tier.** The client is not buying sound design — their supplier
already has a tuned alert, and the standards body already fixed the numbers. **They are buying the
evidence that the sound they ship clears the table of the jurisdiction they are shipping into**,
and the awkward part is that **the jurisdictions disagree**: the only conforming open
implementation passes the US tables by using a **5 % total** pitch glide, which is **40.8 %** of a
one-third-octave half-band and **below** the rate UN R138 para 6.2.3 asks for (`§211`). **That
gap — one sound, two type approvals — is a document and a test harness, not a research project.**

## 🚶 New on 2026-12-24 (forty-fifth pass, pase 55) — pedestrian impact protection: **the platform tier is a 481★ AGPL SOLVER, which is a fifth failure mode — not "empty", but "too heavy to sit under an agent"**

This KB has now met four shapes of platform tier on a mandated plane: **empty** (PTI station,
`pase 34`), **present but on the wrong side of the duty** (eCall, `pase 36`), **the simulator tier
masquerading as the evidence tier** (AEB, `pase 35`), and **present, permissive and one definition
short of the product** (SOCE, `pase 38`). 🥇 **Pedestrian impact protection is a fifth: the platform
exists, is industrial-grade, is 481★ — and is an `AGPL-3.0` finite-element solver that no agent can
sit *inside*.**

| Platform | Repo | Licence (byte-read) | ★ | Customisable with AI on top? |
|---|---|---|---|---|
| **OpenCourant** (explicit crash solver) | [`OpenCourant/OpenCourant`](https://github.com/OpenCourant/OpenCourant) | **AGPL-3.0** (34,283 B, `ad858d53cae0`) | **481** | ⚠️ **only ACROSS a process + file boundary** |
| **OpenRadioss-WebGUI** (solver front end) | [`alekssadowski95/OpenRadioss-WebGUI`](https://github.com/alekssadowski95/OpenRadioss-WebGUI) | **AGPL-3.0** (34,523 B, `8486a10c4393`) | 33 | ⚠️ same constraint, and it is already a UI |
| **PhysicsNeMo** (physics-AI framework) | [`NVIDIA/physicsnemo`](https://github.com/NVIDIA/physicsnemo) | **Apache-2.0** (11,439 B, `f61860412788`) | **4,442** | 🟢 **yes — this is the permissive platform** |

📌 **The honest reading: the "platform" a studio should build on here is NOT the solver. It is
`PhysicsNeMo`** — Apache-2.0, 4,442★, pushed **yesterday (2026-12-23)**, and it already ships a
`structural_mechanics/crash` example. **The solver becomes a DATA GENERATOR that runs behind a
process boundary, and the Apache-2.0 framework is the thing the client's engineers actually touch.**

🥇 **The wiring already exists and is nine weeks old at most.**
[`HoussemMouradi/OpenRadioss2PhysicsNeMo`](https://github.com/HoussemMouradi/OpenRadioss2PhysicsNeMo)
(**MIT**, 1,072 B, `e5f773453034`, 28★, pushed **2026-12-22**) runs the solver across a design of
experiments — varying **shell thickness and rigid-pole impact position** on a bumper beam — converts
the results with `Vortex-Radioss` (**MPL-2.0**) and trains the PhysicsNeMo crash example on them. **A
pre-generated 131-run dataset is published on Hugging Face.** ⇒ **the reference implementation of
"AI on top of an open crash platform" is already written, permissively licensed, and two days old.**

### 🥇 The category the duty actually creates, and nobody occupies it

**The duty creates a "pedestrian protection homologation evidence platform": take a vehicle's
frontal surface, generate the R127 / GTR 9 test-point grid, run or predict HIC at each point, and
produce the dossier or the star forecast.** Measured: `pedestrian protection homologation` → **0**
repositories; `homologation compliance matrix` → **1**. 🔴 **No open member. No commercial open
member. No partial member.**

🔵 **And the buyer differs by region, which this KB had not distinguished before (`§651`).** In
**EMEA and APAC** the plane is a **binding type approval** (UN R127 04-series via Reg (EU) 2025/460;
GB 24550-2024; AIS-100), so the buyer is **homologation** and the deliverable is an **approval
dossier**. In **North America and LATAM** the plane is a **voluntary star rating** (NCAP from MY2026;
Latin NCAP 2026–2029 protocol from 2026-01-01), so the buyer is **marketing and product planning**
and the deliverable is a **rating forecast at concept stage**. 📌 **Same physics, same HIC, two
entirely different sales — and in LATAM the rating is `worst-box-wins`, so one bad pedestrian score
caps the whole star count and the value of fixing it is discontinuous.**

🔵 **The honest sales line for this tier.** The client is not buying a solver — they already own
LS-DYNA or Abaqus and a CAE team that outperforms anything open source at raw simulation. **They are
buying the thing that sits between the mesh and the decision: a surrogate that answers "what will
this hood score?" in minutes instead of the overnight run that a full headform matrix costs**, and a
grid generator that guarantees the points being evaluated are the points the regulation names.
⚠️ **Stated assumption, not a claim: that the client's bottleneck is cycle time at concept stage
rather than solver accuracy. Worth one discovery question before any proposal is written.**

## 🔔 New on 2026-12-24 (forty-sixth pass, pase 56) — seat-belt reminder: **the platform tier is a SIXTH failure mode — the platform exists, is permissive, and the category it would serve has not been invented**

`pase 39` (AVAS) recorded a fourth failure mode: no platform at all. `pase 55` (pedestrian impact)
recorded a fifth: a platform too heavy to sit under an agent. **This plane produces a sixth, and it is
the only optimistic one in the series.**

### The platform tier that exists

| Platform | ★ | Grant | Bytes | Pushed | What it already does |
|---|---|---|---|---|---|
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | 86 | **Apache-2.0** | 11 357 | 2026-12-22 | In-vehicle signal broker. Serves VSS signals over gRPC with per-signal access control. **Production-shaped, permissive, actively maintained** |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | 455 | MPL-2.0 | 16 725 | 2026-12-01 | The schema it serves, incl. `OccupancyStatus` + `IsBelted` per seat |

**This is a real platform in the sense this file means it** — a running open system that an AI layer can
sit on top of, like Odoo for ERP or OpenMRS for health records. It is not a research artefact and not a
solver. It is permissive, it was pushed two days ago, and it already carries the exact two signals the
duty consumes.

### 🥇 The sixth failure mode, stated precisely

> **The platform is ready. The PRODUCT CATEGORY does not exist.**

Nobody sells "restraint-use compliance and reporting" as a system. Search returns **0** rows for
`"occupant monitoring" vehicle` and **0** for `IsBelted`; the six repositories at the duty's own name are
coursework (`§664`). The previous five failure modes were all **supply-side** — missing, too heavy,
unlicensed, absent. **This one is demand-side**, and it is the first time this file has had to say so.

🔑 **Why that is the better problem.** A missing platform is a build. A missing category on a finished
permissive platform is a **positioning** problem: the engineering is a state machine over two
standardised booleans, and the work is in defining the deliverable, the buyer and the evidence. **Cheapest
entry this file has recorded.**

### What a studio can actually customise here, by region

| Region | What the platform layer must produce | Buyer |
|---|---|---|
| **EMEA** | Type-approval evidence against UN R16 07-series, **already binding since Sept 2021** — this is a *retrofit-the-evidence* job, not a readiness job | homologation |
| **North America** | FMVSS 208 front/rear warning conformance **against a compliance date that moved at least once in 2026** (`§672`) | homologation + regulatory affairs |
| **APAC** | GB 14166-2024 all-rear-seat conformance (in force **2025-07-01**) and the **M2/M3 carve-out** of §6.4.1.2–6.4.1.3 (`§673`) | certification |
| **LATAM** | **Latin NCAP Enhanced SBR bonus point, 2026–2027, with NO specified test method** (`§674`) | marketing / product planning |

### ⚠️ Declared on this section

- **No platform on this plane is purpose-built for the duty.** KUKSA is a general signal broker; calling
  it the SBR platform is a **positioning claim by this KB**, not a claim its maintainers make.
- The **86★** on the platform that matters most is small. It is Eclipse-governed and recently pushed,
  which is the argument for it — **but adoption is not evidence here and is not offered as such.**
