---
industry: automotive
region: Global
updated: 2026-12-24
---

# 🏗️ Foundational repos — Automotive

> The bases to build on. Open licence, active community. Grouped by layer, because "automotive open source"
> is four unrelated stacks that are routinely confused.
> **Verification (2026-11-21):** liveness via `git ls-remote`, licences **byte-read** from
> `raw.githubusercontent.com` (HTTP 200), metadata from `gh api -X GET search/repositories`. All 174 KB
> URLs probed; 152 LICENSE files read. `github.com` and `api.github.com` remain **403**, but they are no
> longer needed.
>
> *Superseded note —* **2026-11-13:** `curl -sI` on `github.com` returns **HTTP 403** through this session's
> proxy — re-tested today on three URLs including `api.github.com`, all 403 — so figures are read from
> rendered repository pages. Where the licence was the point, the file was fetched raw from
> `raw.githubusercontent.com`; that is how `autoware-safety-island` was reclassified from GitHub's
> **"Other"** label to **verbatim Apache-2.0** (its file is `license.rst`) and how
> `autoware_latent_drive` was confirmed to have **no licence at all**.
> 🔴 **`huggingface.co` still does not resolve from this session**, so no model-weight licence was verified.
> 🆕 = added 2026-11-13. 🔄 = licence/stars re-read today. ⏸ = URL re-probed, figures carried forward.
> ⚪ = URL live, licence/stars deliberately left blank rather than guessed.

## 💡 Added 2026-12-23 (**forty-fourth pass**, pase 54 / `p1151`) — **Layer BA: the photometric-distribution substrate** (IES LM-63 / EULUMDAT), the layer that holds the regulated quantity

> **This layer is the supply the regulatory vocabulary cannot see.** Searched in the words of type
> approval (`FMVSS 108`, `UN R149`, `ADB compliance`, `headlamp photometry compliance`) the plane looks
> almost empty. Searched in the words of **illumination engineering** — the file formats in which a
> luminous intensity distribution is actually exchanged — it has **six permissive, live bases**.
> **`IES LM-63`** (ANSI/IESNA, North American) and **`EULUMDAT` / `.ldt`** (European) are the two
> interchange formats for the candela distribution of a luminaire; a headlamp beam is one.

### The substrate — **10 bases, 6 of them permissive and live**

| Repo | Licence (bytes read) | Language | What it gives you | ★ | Pushed |
| --- | --- | --- | --- | --- | --- |
| 🆕 [richard-viney/iesna](https://github.com/richard-viney/iesna) | **MIT** (`MIT`=2, `-w`=1) | TypeScript | Parse, inspect, **sample** and render the IESNA LM-63 photometric format. **Pushed 7 days before this pass** — the freshest base on the layer. | **11** | 2026-12-16 |
| 🆕 [jvbelenky/photompy](https://github.com/jvbelenky/photompy) | **MIT** 🔴 (`MIT`=1, **`-w`=0**, grant ×1 — see `§642`) | Python | Read **and write** IES files; partial Dialux `.ldt` support. The only base that can **emit** a distribution. | 7 | 2026-10-08 |
| 🆕 [Taman-Skira/photometric-viewer](https://github.com/Taman-Skira/photometric-viewer) | **MIT** (`MIT`=2, `-w`=1) | TypeScript | Viewer for photometric files — the rendering half, usable as a verdict display | 5 | 2026-10-29 |
| 🆕 [sammorrell/lidrs](https://github.com/sammorrell/lidrs) | **MIT** (`MIT`=2, `-w`=1) | **Rust** | Read **and write** `.ies` across several LM-63 versions **and** EULUMDAT — the only base that spans both formats in a memory-safe language | 2 | 2026-01-20 |
| 🆕 [123VincentB/eulumdat-py](https://github.com/123VincentB/eulumdat-py) | **MIT** (`MIT`=2, `-w`=1) | Python | EULUMDAT parsing in Python | 1 | 2026-05-08 |
| 🆕 [lfaynshteyn/ies_rescale](https://github.com/lfaynshteyn/ies_rescale) | **MIT** (`MIT`=2, `-w`=1) | C++ | Rescale an IES distribution — the operation a beam-target study needs. ⚠️ **39 months stale** | 0 | 2023-09-14 |
| 🆕 [holg/eulumdat-rs](https://github.com/holg/eulumdat-rs) | 🔴 **AGPL-3.0** (`MIT`=**4**, `-w`=**0** — see `§642`) | Rust | The most-adopted base on the layer: IES **and** EULUMDAT, with LM-63-2019 / 2002 / older headers. **Pushed the day before this pass.** ⛔ **AGPL — network copyleft; cannot be linked into a client deliverable without legal review.** | **29** | 2026-12-22 |
| 🆕 [cagrin/QLumEdit](https://github.com/cagrin/QLumEdit) | 🔴 **GPL-2.0** (`MIT`=**4**, `-w`=**0**) | C++ | Qt EULUMDAT editor | 9 | 2026-10-16 |
| 🆕 [didv097/LDT-IES](https://github.com/didv097/LDT-IES) | 🔴 **no licence file on 10 paths** | Python | LDT ⇄ IES conversion — the exact bridge the layer wants, **and it cannot be used**. ⚠️ **86 months stale** | 10 | 2019-11-04 |
| 🆕 [dereksx/iesparser](https://github.com/dereksx/iesparser) | 🔴 **no licence file** | C++ | IES parser. ⚠️ **117 months stale — nearly ten years** | 6 | 2017-04-01 |

**Licence shape: 6 MIT, 1 AGPL-3.0, 1 GPL-2.0, 2 unlicensed.** 🟢 **A studio can build on this layer
today** — which is **not** true of the agent tier above it (4 permissive of 12).

### 🥇🥇🥇 `§642` — THE SUBSTRING TRAP HAS A **SECOND CARRIER**, AND THE CARRIER IS **FAMILY-SPECIFIC**

This KB held one carrier: **`MIT` ⊂ `LIMITED`**, from `INCLUDING BUT NOT LIMITED TO`, found in 16 of 16
MIT files by `education` `pase 110`. Reading ten licence files byte-for-byte on this layer produced a
**second**, and it changes the shape of the defect:

| File | Family | `grep -c 'MIT'` | `grep -cw 'MIT'` | Where the substring hits actually are |
| --- | --- | --- | --- | --- |
| `holg/eulumdat-rs` | **AGPL-3.0** | **4** | **0** | `LIMITED` ×2 **+ `PERMITTED` ×2** |
| `cagrin/QLumEdit` | **GPL-2.0** | **4** | **0** | `LIMITED` ×2 **+ `PERMITTED` ×2** |
| `sammorrell/lidrs` | MIT | 2 | 1 | `LIMITED` ×1 + **`MIT` ×1 (the true title)** |
| `jvbelenky/photompy` | MIT (by grant) | **1** | **0** | **`LIMITED` ×1 only — and NO true hit** |

🥇 **`PERMITTED` carries `MIT` too, and it lives in the GNU family's wording, not in MIT's.** The
consequence is the opposite of reassuring: **the naive name matcher's inflation is LARGER on copyleft
files (4 false hits) than on genuine MIT files (1 false, 1 true).** 📌 **The error is biggest exactly
where it is most expensive — an AGPL-3.0 network-copyleft licence scoring four hits for "MIT".** A
studio that greps for the licence name does not merely get noise; **it gets the most noise on the files
whose misreading would cost it the engagement.**

### 🥇🥇 `§643` — THE `crewAI` SHAPE REPRODUCES IN A SECOND INDUSTRY, AND IT SETTLES THE REMEDY

`education` `pase 110` found `crewAIInc/crewAI` giving `grep -cw 'MIT'` = **0** while granting MIT, and
concluded that the word-boundary remedy prescribed one pass earlier would have **expelled a genuine
grant**. **`jvbelenky/photompy` is the same shape, in automotive:** its `LICENSE.txt` begins
`Copyright 2023 J. Vivian Belenky`, contains the full MIT permission grant (`Permission is hereby
granted` ×1), and **never contains the token `MIT` as a word at all** — its single `MIT` substring is
inside `LIMITED`. 📌 **Two industries, two instances, one conclusion: the licence NAME is not evidence
of the licence. Without `-w` the matcher invents concessions (4 for an AGPL file); with `-w` it denies
real ones (photompy, crewAI). Only the GRANT PHRASE discriminates, and it is what `P682` gates on.**
⚠️ **`search/repositories` got photompy right** (`spdx_id: MIT`), so GitHub's own classifier is reading
the grant, not the title — **channel B corroborates here and the byte-read agrees with it.**

### 🔴 `§644` — DECLARED GAPS ON LAYER BA

- 🔴 **No base implements a REGULATORY TEST-POINT GRID.** All ten parse, convert, rescale or render a
  distribution; **none of them holds the angular test points and cd/lx ceilings of FMVSS 108 Table XIX,
  UN R149 or any other instrument.** The gap between this layer and the duty is **a table of numbers and
  a comparison**, which is why `P683` is a short build and not a research project.
- 🔴 **`ies_rescale` (39 mo), `LDT-IES` (86 mo) and `iesparser` (117 mo) are stale**, and `LDT-IES` —
  the one doing the LDT ⇄ IES bridge the layer most needs — **has no licence file.** The useful bridge
  and the usable licence are **in different repositories**, as on Layer AM.
- ⚠️ **Zero of the ten bases is attributable to LATAM**, read from code, documentation language and
  example domains — never from the absence of a named institution.

## 👶 Added 2026-12-23 (**forty-third pass**, pase 53 / `p1150`) — **Layer AZ: the injury-criterion substrate.** The layer is **the smallest this KB has ever measured — four repositories worldwide — and it is the first layer whose members were found by abandoning the regulator's vocabulary.** Its only permissive member is **nine weeks old**, and **six of the nine artefacts probed on this plane carry no licence file at all**

### 🥇🥇🥇 `§628` — THE LAYER EXISTS ONLY UNDER ITS PHYSICS NAME, AND THAT IS A SEARCHABILITY FINDING, NOT A SUPPLY FINDING

Eight queries, one channel (`gh api -X GET search/repositories`), all run this pass:

| Query | `total_count` | Vocabulary |
| --- | --- | --- |
| `UN R129 child restraint` | **0** | instrument |
| `FMVSS 213` | **0** | instrument |
| `GB 27887` | **0** | instrument |
| `child restraint system` | **0** | regulator's noun phrase |
| `ISOFIX anchorage vehicle` | **0** | engineering term + context |
| `Euro NCAP child occupant protection` | **0** | rating-scheme term |
| `child restraint approval type` | **0** | approval term |
| `anthropomorphic test device` | **0** | the dummy, formally |
| `head injury criterion HIC` | **4** | 🥇 **the physics** |
| `crash dummy injury criteria` | **1** | 🥇 **the physics** |

🔴 **Every term a lawyer, a regulator or a type-approval engineer would use returns ZERO. The two terms
a crash-CAE engineer would use return five repositories between them.**
📌 **`53-L2`: a layer's measured size is a function of which profession's vocabulary the query speaks.**
This KB has spent forty-two passes querying in the regulator's register, and has reported "the open tier
is empty" on several planes. **That claim is now known to be, in part, a claim about the query.** It is
`education`'s `G1142-4` — eleven passes of "APAC has no national instrument" that dissolved on the first
query phrased by ministry — reproduced here on the **supply** axis rather than the regulatory one.

### 🥇🥇 `§629` — THE LAYER'S FOUR MEMBERS, EVERY URL PROBED AND EVERY LICENCE BYTE-READ OR ITS ABSENCE VERIFIED

Liveness by `git ls-remote` (rc=0 = alive); metadata by `search/repositories` with `q=repo:`; licence
**bytes** from `raw.githubusercontent.com`. **Four rows, because four is what exists. Nothing padded.**

| Repo | Licence (from the file's title line) | ★ | `pushed_at` | `ls-remote` | Licence bytes | What it actually computes |
| --- | --- | --- | --- | --- | --- | --- |
| [`vsk1729/crashmetrics`](https://github.com/vsk1729/crashmetrics) | **MIT** | 5 | **2026-11-30** | rc=0 | **1,082 B**, `sha256_12 170531d4de44`, grant phrase ×1 | HIC, Nij, BrIC from LS-DYNA output; Euro NCAP + Bharat NCAP scoring |
| [`fboulnois/nhtsa-car-seat-safety`](https://github.com/fboulnois/nhtsa-car-seat-safety) | **BSD-4-Clause** 🔴 advertising clause at line 16 | 1 | 2022-06-27 | rc=0 | **1,676 B**, `sha256_12 7bf433ad8e6f` | R analysis of NHTSA infant/child car-seat data |
| [`Cluude/aaam-2024-predicting-hic`](https://github.com/Cluude/aaam-2024-predicting-hic) | **GPL-3.0** | 0 | 2024-11-12 | rc=0 | **35,149 B**, `sha256_12 3972dc9744f6` | HIC prediction, from an AAAM 2024 short communication |
| [`RafiKepecs/Injury-Biomechanics`](https://github.com/RafiKepecs/Injury-Biomechanics) | 🔴 **none on 9 paths × 2 branches** | 0 | 2022-01-07 | rc=0 | — | HIC calculations and graphs |

🔵 **Permissive share of the layer: 1 of 4 usable (MIT), 1 of 4 encumbered-but-BSD-named, 1 copyleft,
1 ungranted.** 🔴 **Regulatory share: 0 of 4.** Not one of them reads, writes or produces a document
that any of the four instruments would accept.

### 🥇🥇🥇 `§630` — `curl -sI` CARRIES **ZERO BITS**, AND THIS IS THE COUNTEREXAMPLE `education` ASKED FOR BY NAME

The fleet prompt mandates *"Verify every URL before writing it (`curl -sI`)"*. Measured this pass,
through this session's agent proxy:

| Target | `curl -sI … \| head -1` | `curl -s -o /dev/null -w '%{http_code}'` |
| --- | --- | --- |
| `github.com/commaai/openpilot` (**alive**, 59k★) | `HTTP/1.1 200 Connection Established` | **403** |
| `github.com/this-owner-cannot-exist-xyz99/nope` (**fabricated**) | `HTTP/1.1 200 Connection Established` | **403** |

🔴 **Identical on both readings. The channel does not distinguish a live repository from a name that was
invented thirty seconds ago.** The `200` is the proxy's `CONNECT` reply; the `403` is the proxy refusing
`github.com` for both.
🥇 **`education`'s `110-L3` concluded that an instrument must declare the DIRECTION in which it errs,
and its pass-111 nomination asked for a counterexample: an instrument whose two readings fail in the
SAME direction. This is it, and it is the instrument the prompt mandates.** Both readings are
**constant** across the thing being measured ⇒ there is no direction, because there is no signal.
📌 **`53-L3`, and it supersedes the remedy rather than the conclusion: an instrument is validated by
its DISCRIMINATION — run it on a known-true AND a known-false input and require the outputs to
differ — not by its output on one input.** A single green probe cannot distinguish "it works" from
"it always says that". ⇒ **`P1150-7` CONFIRMED; the criterion was written in the scorable direction
on purpose, because `education`'s `110-P10` was lost to one written backwards.**

### 🔴 `§631` — A DEFECT IN THIS PASS'S OWN HARNESS, FOUND BY A DIGEST COLLISION

The licence-fetch loop wrote `curl`'s response body to disk **before** testing the status code, so five
repositories with **no licence file** acquired a 14-byte "licence" containing the string
`404: Not Found`. **It was caught because all five shared one digest, `sha256_12 d5558cd419c8`.**
🔵 **No published row is affected** — the status-code test gated the `licfile` column, so all five are
correctly recorded as having no licence. 📌 **But the detection method is the transferable part:
identical digests across unrelated repositories mean the INSTRUMENT is speaking, not the data.** That
check costs one `sha256sum` and it is now this layer's standing control. 🔧 **Fixed: write to disk only
on HTTP 200.**

## 🪞 Added 2026-12-23 (**forty-second pass**, pase 52 / `p1149`) — **Layer AY: the indirect-vision substrate.** The layer is **large, permissive, actively pushed — and it builds the PICTURE while every one of the four instruments regulates the PICTURE'S PROPERTIES.** Its star leader is **GPL-3.0**, and the one tool that measures the quantity North America regulates **carries no licence at all**

**What this layer is.** Fisheye undistortion, camera-model conversion, homography, surround-view /
around-view-monitor (AVM) stitching and bird's-eye-view projection — the pipeline that turns four wide-angle
cameras into one image a driver looks at. **It is the substrate under every camera monitor system on Earth,
and not one member of it mentions a regulation.**

| Repo | Licence — **byte-read, grant-anchored** | ★ | Pushed | What it gives this plane |
| --- | --- | --- | --- | --- |
| [eowjd0512/fisheye-calib-adapter](https://github.com/eowjd0512/fisheye-calib-adapter) | 🟢 **MIT** — *"Permission is hereby granted"* ×1, `MIT` whole-word ×1; **1,081 B**, `476a1cd3caec`; **`Copyright (c) 2024 Sangjun Lee, STRADVISION`** | **186★** | 2025-08-26 | **The adoptable anchor of the layer.** Converts between fisheye camera models (the geometry R46 and GB 15084 both express their fields of view in). 🥇 **Its copyright line names a real commercial ADAS supplier, which is the strongest provenance on this layer.** |
| [dyfcalid/CameraCalibration](https://github.com/dyfcalid/CameraCalibration) | 🔴 **GPL-3.0** — `GNU GENERAL PUBLIC LICENSE` ×12, **zero** grant of the MIT form; **35,156 B**, `b989a5e64fd7` | **895★** | live | Fisheye + normal intrinsic/extrinsic calibration **and surround-view stitching**. **The star leader of the layer and the one row a paid engagement cannot build on.** See `§620`. |
| [Kazuhito00/OpenCV-CameraCalibration-Example](https://github.com/Kazuhito00/OpenCV-CameraCalibration-Example) | 🟢 **Apache-2.0** — canonical body, **11,357 B**, `c71d239df917` | **62★** | live | Three OpenCV calibration implementations incl. **fisheye**. Reference, not product. |
| [ayushgoel24/Birds-Eye-View-from-Multiple-Vehicle-Camera-Images](https://github.com/ayushgoel24/Birds-Eye-View-from-Multiple-Vehicle-Camera-Images) | 🟢 **MIT** — *"Permission is hereby granted"* ×1; **1,067 B**, `34c9403322ef`; `Copyright (c) 2023 Ayush Goel` | **8★** | live | Multi-camera → bird's-eye view. Small, clean, correctly attributed. |
| [zibochen6/bev-avm-jetson](https://github.com/zibochen6/bev-avm-jetson) | 🟡 **MIT in form** — *"Permission is hereby granted"* ×1; **1,062 B**, `97b1b1698e8e`; **`Copyright (c) 2025 Xi Xu`** | **5★** | 2026-07-17 | 4-fisheye AVM on **Jetson** — the only embedded-target member. ⚠️ **Grant names a third party.** See `§621`. |
| [sroy04560/surroundings-view](https://github.com/sroy04560/surroundings-view) | 🟡 **MIT in form** — **byte-identical** to the row above, `97b1b1698e8e`; **`Copyright (c) 2025 Xi Xu`** | **4★** | 2026-09-08 | C++ **OpenCV + OpenGL** AVM pipeline rendering the stitched view on a 3D ground plane. ⚠️ **Same third-party grant.** See `§621`. |
| [shashankag14/MultiCamera2BEV](https://github.com/shashankag14/MultiCamera2BEV) | 🟢 **Apache-2.0** — canonical body, **11,357 B**, `c71d239df917` (**byte-identical** to `Kazuhito00`'s) | **2★** | live | Classical-CV multi-camera → BEV. Useful as a readable baseline. |
| [kcsoo1123/surround-view-homography](https://github.com/kcsoo1123/surround-view-homography) | 🟢 **MIT** — *"Permission is hereby granted"* ×1; **1,077 B**, `d868b1cb8661`; `Copyright (c) 2026 강청수 (MIRA Lab)` | **0★** | live | Matrix/homography surround-view reconstruction. **The freshest copyright line on the layer (2026).** |
| [mkturkcan/glass2glass](https://github.com/mkturkcan/glass2glass) | ⛔ **NO LICENCE FILE** at **13** probed paths | **0★** | live | 🔴 **Glass-to-glass camera latency measurement — the ONLY tool found that measures the quantity FMVSS 111 regulates, and it cannot be adopted.** See `§622`. |
| [EemanZafarBaig/AVM-bird-eye-view](https://github.com/EemanZafarBaig/AVM-bird-eye-view) | ⛔ **NO LICENCE FILE** at **13** probed paths | **7★** | live | 360° AVM from four fisheye cameras, Python. On-theme, ungranted. |

🟢 **All ten rows are live and CONCORDANT on two independent channels** — `git ls-remote … HEAD` `rc=0`
**and** `gh api search/repositories?q=repo:<slug>` `total_count=1` — **13 of 13 probed slugs**, with the
invented control `gmilano/repo-inventado-control-52` firing on **both** (`rc=128`; search returns HTTP
**422** *"resources do not exist"*). **Neither channel was trusted alone.**

### 🥇🥇 `§619` — THE LAYER'S PERMISSIVE SHARE IS HIGH AND ITS REGULATORY SHARE IS ZERO

**7 of 10** rows carry a permissive grant (**5 MIT**, **2 Apache-2.0**), **1** is GPL-3.0 and **2** are
ungranted. 📌 **`P1149-7` CONFIRMED and then some** — the envelope asked for **≥ 3** permissive on-function-adjacent
rows and the layer supplied **seven**. 🔴 **But the regulatory share is `0/10`: not one of the ten names
`R46`, `FMVSS 111`, `GB 15084`, `ISO 16505` or any field-of-view class.** The layer builds the image; the
four instruments regulate the image's **properties** — field of view against a mirror class, latency against
a deadline, resolution/contrast/distortion against a device class. **Nothing here measures a property
against a threshold.** That gap is the whole commercial opportunity on this plane and it is one layer wide.

### 🥇🥇🥇 `§620` — THE SUBSTRING TRAP IS TWO-SIDED, AND BOTH SIDES ARE WRONG ON THE SAME FILE

`education`'s `pase 109` opened debt **`G1147-3`**: licences adjudicated by `grep` on the **NAME** can be
decided by a substring, because `grep -c 'MIT'` scored **4** on a `CC BY-NC-SA` file, all four inside
`LIMITATION`. **This pass reproduces the defect in automotive on a different licence family, and sharpens
it in both directions.** Read out of `dyfcalid/CameraCalibration`'s `LICENSE` (**35,156 B**, `b989a5e64fd7`),
a plain **GPL-3.0**:

| Probe | Result | What a name-based adjudicator would have concluded |
| --- | --- | --- |
| `grep -o 'MIT' \| wc -l` | **4** | 🔴 "MIT" |
| `grep -ow 'MIT' \| wc -l` | **0** | 🟢 nothing |
| `grep -oE '[A-Za-z]*MIT[A-Za-z]*'` | **`PERMITTED` ×2**, **`LIMITED` ×2** | — |
| `grep -ci 'NonCommercial'` | **1** (line 271: *"allowed only occasionally and noncommercially"*, GPL-3.0 §6) | 🔴 "non-commercial, unusable" |
| `grep -c 'Permission is hereby granted'` | **0** | 🟢 **not MIT** |
| `grep -ci 'GNU GENERAL PUBLIC LICENSE'` | **12** | 🟢 **GPL-3.0** |

🥇🥇🥇 **`52-L2` — THE CONTAMINATING TOKEN IS NOT ADJACENT VOCABULARY, IT IS THE VOCABULARY OF PERMISSION
ITSELF.** `education` found `MIT` hiding inside `LIMITATION`, a word about limits. **Here it hides inside
`PERMITTED` — a word that belongs to grant language.** Any screen naive enough to look for the licence's
name is therefore most likely to misfire **precisely on the files that grant something**. 🔴 **And the
non-commercial screen misfires on the SAME FILE IN THE OPPOSITE DIRECTION**, because GPL-3.0 §6 uses
"noncommercially" as an adverb about distribution frequency, not as a restriction. **One file; one screen
calls it MIT; the other calls it NonCommercial; it is neither.** 🟢 **Reproduced on a second GPL-3.0 file
the same day** — `regulad/closecircuit`, **35,149 B**, `3972dc9744f6`: `MIT` ×4, whole-word ×0,
`NonCommercial` ×1. **Two files, identical failure, so it is the licence TEXT and not the repository.**
📌 **Only the GRANT PHRASE resolves it, and `P1149-16` held: every licence in this pass was adjudicated on
the grant phrase with `-w`, and not one row was decided by a name.**

### 🥇🥇 `§621` — A FORMALLY PERFECT MIT GRANT CAN NAME SOMEONE WHO IS NOT THE PUBLISHER

[`zibochen6/bev-avm-jetson`](https://github.com/zibochen6/bev-avm-jetson) and
[`sroy04560/surroundings-view`](https://github.com/sroy04560/surroundings-view) ship **byte-identical**
`LICENSE` files — **1,062 B**, `97b1b1698e8e`, `cmp` clean — and **both read `Copyright (c) 2025 Xi Xu`**,
which matches **neither owner's handle**.

🔵 **What was checked before saying anything, because the obvious reading is wrong.** Both are
`fork=false`; both were **created and last pushed on a single day** (2026-07-17 and 2026-09-08); both are
≈ 18 MB. **That pattern looks like one project re-published twice — and the READMEs refute it:** 8,754 B
(`4deb41d4b1ad`, Python/Jetson, carrying a Chinese community banner that links to `file.xi-xu.me`) against
12,201 B (`efe1954585c5`, C++ with OpenCV **and OpenGL**). **Different implementations, different languages,
different targets.**

📌 **So the honest finding is narrower than the tempting one and more useful: this is not a cloned project,
it is a PASTED GRANT.** At least one of these repositories copied a licence file and left another party's
copyright line in place. **The grant is valid MIT in form; the party issuing it is not the party publishing
the code** — and `gh api` reports both, flatly, as `MIT`. 🥇 **For a studio this is a different risk from a
missing licence and it is invisible in every channel except the bytes: a missing licence stops you at the
door, whereas this one lets you in on someone else's signature.** ⚠️ **Tabled with the flag, not dropped:
the code is useful and the question — "who grants this?" — is answerable with one email.**

### 🔴 `§622` — THE MEASUREMENT METHOD IS MISSING AGAIN, AND THIS TIME IT EXISTS AND IS UNGRANTED

`pase 39` recorded that the AVAS plane had filtering but **no open implementation of the test procedure**
(ISO 16254 / SAE J2889-1). **The same hole is here, one notch worse.** FMVSS 111's duty is a **latency**, and
the only repository found that measures glass-to-glass camera latency —
[`mkturkcan/glass2glass`](https://github.com/mkturkcan/glass2glass) — **has no licence file at 13 probed
paths** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `LICENCE.md`, `license`, `license.md`,
`license.txt`, `LICENSE-CODE.txt`, `COPYING`, `COPYING.txt`, `LICENSE-APACHE`, `LICENSE-MIT`).
📌 **`P1149-15` CONFIRMED with a twist that is worth more than the prediction: the measurement tool is not
absent, it is UNADOPTABLE.** 🟢 **And `ISO 16505` — the CMS performance standard R46 leans on — returns
`TOTAL=0` repositories worldwide.** The standard itself is **priced in CHF** and `iso.org` answers
`connect_rejected 403` from here, so **the paid-standard gate recurs (pase 36: 1,385 SEK; pase 39: CHF) and
this pass could NOT quantify it.** ⚠️ **Declared gap `G1149-4`, and no new gate type: `P1149-4` holds on the
half it could test and is open on the half it could not.**

## 🏁 Added 2026-12-22 (**forty-first pass**, pase 51 / `p1148`) — **Layer AX: the emission-self-report substrate.** The layer **exists, is permissive and is actively pushed — and it is attached to the WRONG REGION's duty.** Every permissive member implements a **Chinese telemetry protocol**; nothing implements the European duty that came into force 23 days ago; and the layer's star order runs **opposite** to its usability for the third plane running

> **Verification (2026-12-22):** liveness and default branch via `git ls-remote --symref`; licences
> **byte-read** from `raw.githubusercontent.com` with size + `sha256_12` + title line; metadata from
> `gh api -X GET search/repositories`. 🔴 **`curl -sI` on `github.com` is 403 for real and invented names
> alike (`G1148-1`) and was substituted, not skipped.** 🔴 **The six-path licence probe used since
> `pase 49` MISSED 3 real grants across this pass** (`LICENSE-CODE.txt`, `license.txt`); the rows below were
> re-probed with **16** paths and `§608` records the defect.

### Tier 1 — the protocol tier (the only tier that implements a regulated quantity)

| Repo | Licence (byte-read) | ★ / f | Pushed | What it gives you |
| --- | --- | --- | --- | --- |
| [darkinno-tech/hj1239-go-sdk](https://github.com/darkinno-tech/hj1239-go-sdk) | **MIT**, 1,065 B, `266d4fce30c5` | 0 / 0 | 2026-08-28 | **HJ 1239.3-2021 encode/decode, terminal §4 + platform §5**, TCP/IP, big-endian, BCC checksum. **The base. `go get …@v1.0.0`** |
| [xiaowu-iot/iot-protocols](https://github.com/xiaowu-iot/iot-protocols) | **Apache-2.0**, 11,358 B, `cfc7749b96f6` | 2 / 0 | **2026-12-17** | Java + Netty codecs for `JT/T 808`, `JT/T 1078`, **`HJ 212`**, SLP, JDK 8. 🔴 **`HJ 212` is the stationary-source protocol — this library does NOT yet carry `HJ 1239`** |
| [xiaowu-iot/wusim](https://github.com/xiaowu-iot/wusim) | **Apache-2.0**, 11,358 B, `cfc7749b96f6` (byte-identical to the above) | 10 / 7 | **2026-12-17** | The bench: bulk simulated devices, auto-replies, a built-in platform on `--port 7808`. **`HJ 1239` at `v0.3` by the project's own table** |
| [gaochundong/gbprotocol](https://github.com/gaochundong/gbprotocol) | **MIT**, 1,067 B, `426d35ac4a5e` | **67 / 34** | 2022-11-16 | The **map**: GB 17691 Annex Q, GB 32960, JT/T 808/809/1078/905, GB 19056, five provincial standards, with version-compatibility notes. 🔴 **README disclaims fitness** |
| [lwp001/carmonitor](https://github.com/lwp001/carmonitor) | ⛔ **none, 16 paths** | 1 / 0 | 2023-06-14 | `gb17691` + `gb32960` + `jt808` in one monitor. **Ungranted: read it, do not ship it** |

### Tier 2 — the host tier (where an OBM reader would actually sit; permissive, large, and NOT emission-aware)

| Repo | Licence (byte-read) | ★ | Pushed | Note |
| --- | --- | --- | --- | --- |
| [PowerBroker2/ELMduino](https://github.com/PowerBroker2/ELMduino) | **MIT**, `LICENSE.md`, 1,060 B, `ea196b62b06c` | **961** | 2025-05-20 | Arduino ELM327 client. 🆕 **New to this KB** |
| [tronikos/elm327_obdii](https://github.com/tronikos/elm327_obdii) | **Apache-2.0**, 11,357 B, `c71d239df917` | 2 | **2026-12-19** | Python ELM327 reader. 🔵 **Digest `c71d239df917` is byte-identical to `santiquiroz/revscope`'s Apache-2.0 from `pase 50` — same-text confirmation across unrelated estates** |
| [Wal33D/OBD-Droid](https://github.com/Wal33D/OBD-Droid) | **MIT** (held) | 37 | **2026-12-22** | Android OBD-II with an **emissions-test readiness** view — the closest held artefact to the NA duty |
| [cedricp/ddt4all](https://github.com/cedricp/ddt4all) | ⚠️ **GPL-3.0**, `license.txt`, 35,147 B, `8ceb4b9ee5ad` | **2 005** | 2026-12-20 | Full ECU tooling. 🔴 **The grant was found only on the 9th path — this is the row that proved `§608`'s second case.** Reciprocal: keep behind a process boundary |

### Tier 3 — the model tier (held since `pase 34`, re-measured today)

[`JRCSTU/CO2MPAS-TA`](https://github.com/JRCSTU/CO2MPAS-TA) **EUPL-1.1** — **27★ → 25★**, unpushed since
2023-11-15. [`JRCSTU/gearshift_calculation_tool`](https://github.com/JRCSTU/gearshift_calculation_tool)
**EUPL-1.2**, 8★. [`ankostis/rdechecker`](https://github.com/ankostis/rdechecker) **EUPL-1.1**, 2★, 2017.
🆕 [`Beldugan/car2026-constanta-rde`](https://github.com/Beldugan/car2026-constanta-rde) — **MIT code +
CC BY 4.0 data**, the layer's **only permissive model row**, and the only one newer than three years.
🔴 **`COPERT` returns 135 repositories and every head row is Italian `copert*` noise; `HBEFA` returns 2.
The European emission-factor models remain off GitHub.**

### 🔴 What this layer does NOT contain, stated as a count

**Zero** implementations of Impl. Reg. (EU) **2025/1707**; **zero** OBM counter models; **zero** PEMS
toolchains; **zero** OBD Br2/Br3 artefacts. 📌 **Six permissive bases on this layer and not one of them
is pointed at the duty that is actually in force in Europe. The gap is not capability — `ELMduino` plus
`hj1239-go-sdk` is most of a telemetry path — it is that nobody has written the counter logic, because
the counter lives inside a type-approved ECU and there is nothing published to write against (`N456`).**

## 🏍️ Added 2026-12-22 (**fortieth pass**, pase 50 / `p1147`) — **Layer AW: the powered-two-wheeler (L-category) substrate.** The layer is **real, actively pushed and almost entirely hobbyist — and its TWO HIGHEST-STARRED MEMBERS CARRY NO LICENCE AT ALL.** Star rank and adoptability are **inversely** ordered on this layer, and the one library built for braking **test and validation** is archived, unlicensed and **thirteen years stale**

**The layer in one line: 16 live repositories, 12 with a licence file and 4 without, and the 4 without
hold 327 of the layer's 488 stars (67.0 %) and 419 of its 455 forks (92.1 %).**
⚠️ **Arithmetic-as-data, declared: this sentence was first drafted as "408 stars / 454 forks" and both
numbers were WRONG. They were recomputed in code before the file was written** (`488` and `455`
measured by summation over the 16 rows, not by eye). 📌 **Obligation, paid in the same breath it was
incurred: a layer total is a SUM, and a sum is measured, never estimated from a table you just typed.**

| Repo | Licence — byte-read from `raw.githubusercontent.com`, adjudicated by TITLE LINE | ★ / forks | Pushed | Lang | Role on the layer |
| --- | --- | --- | --- | --- | --- |
| [EBiCS/EBiCS_Firmware](https://github.com/EBiCS/EBiCS_Firmware) | ⛔ **NO LICENCE FILE on 8 paths** (`master`) | **232★** / **401f** | **2026-12-21** | C | 🔴 **The star AND fork leader of the whole layer, and there is no grant.** FOC firmware for Lishui e-bike controllers — **L1e-A**, the lowest L sub-class. **401 forks of code nobody is licensed to use** |
| [blalor/ktm-can](https://github.com/blalor/ktm-can) | ⛔ **NO LICENCE FILE on 8 paths** (`main`) | **78★** / 11f | 2021-02-28 | Python | 🔴 **The most-starred decoding library on the layer, unlicensed and 5 years cold.** Decodes KTM CAN-bus messages — i.e. **the substrate everything else on this layer would want to stand on** |
| [modelica-3rdparty/MotorcycleDynamics](https://github.com/modelica-3rdparty/MotorcycleDynamics) | ⛔ **NO LICENCE FILE on 8 paths** (`release`) | 17★ / 7f | **2013-04-16** · 🔴 **ARCHIVED** | Modelica | 🥇🔴 **The nearest artefact on Earth to the regulated quantity — its own description says it is *"tailored to test and validation of active control systems"* for a motorcycle — and it is archived, unlicensed and thirteen years stale.** See `N447` |
| [hardlinetek/OpenM3C](https://github.com/hardlinetek/OpenM3C) | ⛔ **NO LICENCE FILE on 8 paths** (`main`) | 0★ / 0f | **2026-12-13** | Rust | Continental **M3C** CAN ECU flasher & diagnostics for KTM, Husqvarna, GasGas TPI. Nine days old, in Rust, and ungranted |
| [ahardkore/GuzziOnBoard](https://github.com/ahardkore/GuzziOnBoard) | 🔶 **AGPL-3.0** 34,523 B `8486a10c4393` — title `GNU AFFERO GENERAL PUBLIC LICENSE` | 8★ / 0f | **2026-12-21** | Python | **The most capable workshop artefact on the layer**: multi-brand diagnostics, calibration research, checksum `verify`/`repair` over **22 ECU families**. 🔴 **AGPL — network copyleft; unusable as a hosted client deliverable without disclosure** |
| [MrAnnix/ecu-forge-app](https://github.com/MrAnnix/ecu-forge-app) | 🔶 **AGPL-3.0** 34,523 B `0d96a4ff68ad` — **same SIZE as the row above, different BYTES** | 4★ / 0f | 2026-03-19 | Kotlin | Android motorcycle ECU diagnostics and live data. See `N448` for what the equal-size/unequal-bytes pair proves |
| [xeno-hf/XenoBrex](https://github.com/xeno-hf/XenoBrex) | 🔶 **GPL-3.0** 35,946 B `65a7c4193540` | 3★ / 2f | 2026-12-02 | Kotlin | Tuning tool for aRacer ECUs (Taiwanese aftermarket). Sibling of the same author's telemetry dashboard `ReX` |
| [GranthikSom/sedo](https://github.com/GranthikSom/sedo) | 🔶 **GPL-3.0** 35,149 B `3972dc9744f6` | 3★ / 1f | 2026-09-09 | Dart | Flutter motorcycle dashboard, Android + iOS |
| [tuffahalaith/ABS-System](https://github.com/tuffahalaith/ABS-System) | 🔶 **GPL-3.0** 35,149 B `3972dc9744f6` — **byte-identical to `sedo` above** | 3★ / 0f | 2024-11-08 | MATLAB | 🔴 **The only repository in the whole census with "ABS" in its name that is actually an ABS** — a quarter-car Simulink model. **Quarter-CAR: it is not a motorcycle and it is not the R78 test** |

🔴 **Four of the nine rows above (44 %) have no licence file on any of 8 probed paths, and they are the
four with the most stars and forks.** The permissive members of the layer are in `agents/top.md` under
this same pass — and the ordering there is the mirror image: **the MIT and Apache rows top out at 57★.**
📌 **On this layer, adoptability and popularity point in opposite directions, and the correlation is not
weak — the top two rows by stars are both ungranted.** For a studio this inverts the usual shortlist
heuristic: **sorting the layer by stars sorts it by legal unusability.**

## 🧭 Added 2026-12-22 (**thirty-ninth pass**, pase 49 / `p1142`) — **Layer AV: the re-adjudicated permissive substrate** — every licence on this layer read from its file's TITLE LINE, because the body of a licence names its neighbours

**What this layer is.** Not a new duty plane: a **re-adjudication**. `pase` 21 established the two
working channels; this pass found that three of this shelf's long-standing substrate rows carry a
**weak-copyleft** grant that a body-grep reports as **strong copyleft** (`49-L1`). The rows below are the
substrate with the grant re-read correctly. 🟢 **Three repositories move from "avoid" to "usable with
file-level reciprocity"** — `esmini`, `vehicle_signal_specification`, `vsomeip`, all **MPL-2.0**.

| Repo | Licence (title-read) | HEAD | Layer role | Reciprocity in practice |
| --- | --- | --- | --- | --- |
| [commaai/opendbc](https://github.com/commaai/opendbc) | **MIT** | `ce427b0` | CAN message definitions for 300+ models | None |
| [commaai/panda](https://github.com/commaai/panda) | **MIT** | `2ac5253` | CAN interface firmware + safety model | None |
| [commaai/cereal](https://github.com/commaai/cereal) | **MIT** | `5ec72fd` | Messaging / logging schema for the openpilot family | None |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | **MPL-2.0** ⚠️ *v1 read this as AGPL* | `8967129` | The vehicle signal ontology the industry actually agrees on | **Per-file**: changed VSS files stay MPL; your code does not |
| [COVESA/vss-tools](https://github.com/COVESA/vss-tools) | **MPL-2.0** ⚠️ *v1 read this as AGPL* | `1bc0639` | Generators/exporters that turn VSS into code | Per-file |
| [COVESA/vsomeip](https://github.com/COVESA/vsomeip) | **MPL-2.0** ⚠️ *v1 read this as AGPL* | `ac38f68` | SOME/IP IPC — the in-vehicle service protocol | Per-file |
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **Apache-2.0** | `593565e` | In-vehicle VSS data broker | None |
| [eclipse-kuksa/kuksa-can-provider](https://github.com/eclipse-kuksa/kuksa-can-provider) | **Apache-2.0** | `23f81d0` | CAN → VSS feeder; the join between `opendbc` and KUKSA | None |
| [eclipse-velocitas/velocitas-docs](https://github.com/eclipse-velocitas/velocitas-docs) | **Apache-2.0** | `d14e718` | Vehicle-app development framework (containerised in-vehicle apps) | None |
| [eclipse-ecal/ecal](https://github.com/eclipse-ecal/ecal) | **Apache-2.0** | `78575d5` | High-throughput pub/sub middleware for recording + replay | None |
| [eclipse-zenoh/zenoh](https://github.com/eclipse-zenoh/zenoh) | **Apache-2.0** at `main/LICENSE` | `ad7fd91` | Zero-overhead pub/sub routing, vehicle↔edge↔cloud | ⚠️ Project declares a dual EPL-2.0 **OR** Apache-2.0 grant; **only the Apache half was found at the probed paths — the EPL file was NOT located, declared not denied** |
| [cantools/cantools](https://github.com/cantools/cantools) | **MIT** | `0110190` | DBC/ARXML parsing and CAN encode-decode | None |
| [carla-simulator/carla](https://github.com/carla-simulator/carla) | **MIT** | `8bc8bde` | The AV simulator with the widest scenario ecosystem | None (assets differ) |
| [esmini/esmini](https://github.com/esmini/esmini) | **MPL-2.0** ⚠️ *v1 read this as AGPL* | `28a7fbb` | ASAM OpenSCENARIO player — the scenario-conformance workhorse | Per-file |
| [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | **EPL-2.0** ⚠️ *v1 read this as GPL* | `5175ac1` | Large-scale traffic simulation | **Per-file**, with a GPL-2.0-or-later secondary option |
| [nutonomy/nuscenes-devkit](https://github.com/nutonomy/nuscenes-devkit) | **Apache-2.0** | `b40adc4` | nuScenes devkit — code permissive, **dataset terms separate** | None (code) |
| [waymo-research/waymo-open-dataset](https://github.com/waymo-research/waymo-open-dataset) | **Apache-2.0** | `99a4cb3` | Waymo devkit — same split: code permissive, **data non-commercial** | None (code) |
| [fundamentalvision/BEVFormer](https://github.com/fundamentalvision/BEVFormer) | **Apache-2.0** | `66b65f3` | BEV perception backbone most 2026 stacks still fork | None |
| [brendan-w/python-OBD](https://github.com/brendan-w/python-OBD) | **LGPL** | `a378bdd` | OBD-II in Python; the retrofit entry point | **Library-level**: dynamic linking keeps your code closed |
| [Ircama/ELM327-emulator](https://github.com/Ircama/ELM327-emulator) | 🔴 **Creative Commons** | `84cd1c5` | OBD/ELM327 emulator — test without a car | ⚠️ **A CC licence on SOFTWARE.** CC is not drafted for code (no patent grant, no source/object distinction). **Legal review before shipping.** |
| [iDoka/awesome-automotive-can-id](https://github.com/iDoka/awesome-automotive-can-id) | 🔴 **NO LICENCE FILE** | `07da73e` | CAN-ID reference collection (~1k★) | **No grant — not reusable.** Useful to read, not to vendor. |

📌 **`49-L3`: the dataset repositories are a two-grant object and the table must say so.** `nuscenes-devkit`
and `waymo-open-dataset` are **Apache-2.0 CODE wrapping NON-PERMISSIVE DATA**. A row that prints one
licence for such a repo is wrong no matter which licence it prints. **Both are listed with the split
spelled out**; every earlier single-licence row for a dataset repo on this shelf should be re-read.

🔴 **Declared limit of this layer.** `gh api repos/{owner}/{repo}` returns a **byte-identical HTTP 403
rejection with `exit 0`** for a real repository and an invented one (`§590`). **No star count, fork count,
topic list, `pushed_at` or `license.spdx_id` in this layer came from that endpoint**; stars and `pushed`
came from the search channel, and **blank cells are left blank rather than filled from memory.**


## 🍺 Added 2026-12-18 (**thirty-eighth pass**, pase 48 / `p1091`) — **Layer AU: the impaired-driving substrate.** The layer is **tiny, hobbyist and permissively licensed — and the one architecture that matches the duty has no licence at all.** The whole on-function population fits on one screen and its star ceiling is **2★**

**What Layer AU is, and why it is not Layer AT.** `pase 47` opened Layer AT (child presence / in-cabin
occupant sensing) and found a large, permissive, actively pushed radar substrate that was *almost never
automotive*. Layer AU is the opposite shape: **everything here is automotive-framed and almost none of it
is engineering.** The substrate is an **MQ-3 gas sensor on a hobby board**, and the duty it is supposed to
serve is served by nothing.

| Tier | Population | Star ceiling | Licence shape |
|---|---|---|---|
| **AU-1 · vehicle interlock** | `danielmarchis/AlcoLock` — the only one that locks an engine | **0★** | ✅ MIT 1,076 B `0e08257ea07c` |
| **AU-2 · passive detection** (the architecture § 24220 actually asks for) | `Candycran/passive-alcohol-drivetrain-control` — the only one | 1★ | 🔴 **none** |
| **AU-3 · impairment models & data** | `farzadnadiri/DriverStateNet`, `Akram-Safiyazov/gaze-dwi-detection`, `bdne/OpenDriver` | 2★ | 2 × MIT, 1 × none |
| **AU-4 · two-wheeler helmets** | `Shriraam15/smart-helmet-c`, `itsmeniranjankr/Smart-Helmet-System`, `shivammarkanday/IoT-Smart-Helmet` | 2★ | 2 × MIT, 1 × none |
| **AU-5 · bench breathalysers & coursework** | ≈ 300 repositories across `breathalyzer` (319) and `alcohol detection arduino` (177) | 20★ (**a game mod**) | mixed, mostly none |
| **AU-6 · the standard** | **nothing** — `EN 50436` returns 1 repository and it does not implement the standard | — | 💰 **paywalled, and the cited edition is withdrawn** |

🔴 **The inversion that defines the layer.** `AU-1` and `AU-2` are the only two tiers a vehicle programme
can use, they hold **one repository each**, and **the one with the better architecture is the one with no
grant**. `Candycran/passive-alcohol-drivetrain-control` monitors **two** signals in the driver's breathing
zone — alcohol vapour **plus a CO₂ exhaled-breath confirmation channel** — with *"the driver does not
perform a deliberate breath test"*, then *"progressively reduces drivetrain command until vehicle speed
reaches zero"* and holds an **EEPROM lockout**, keeping the vehicle's electrical system powered
throughout. That is a recognisable sketch of the passive, dual-channel approach the US programme is built
around. **Absence of licence proved, not assumed:** five filenames probed on `main`
(`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `license`), all non-200, and `README.md` names no
licence either. ⚠️ Simulation only: Arduino Uno + MATLAB/Simulink, with *"simulated sensing signals"* —
**no real sensor and no real vehicle**.

### 🔧 The usable base, and what it actually gives you

[`danielmarchis/AlcoLock`](https://github.com/danielmarchis/AlcoLock) — **MIT 1,076 B `0e08257ea07c`**,
C++, ESP32-S3, Arduino + FreeRTOS, 54 KB, pushed 2026-06-20, `main`, **0★**. A competition project at
**UTCN Cluj-Napoca** (the README names the university and links `utcluj.ro` — **that is the regional
evidence, and it is documentation, not an author's name**). What it implements, from its own README:
PIN login on a touchscreen → **MQ-3 breath test** → engine unlock over **ESP-NOW** → **continuous cabin
air sampling while driving**, which detects open containers or rising levels → on mid-drive detection, a
**two-minute countdown to pull over** before the engine locks.

🥇 **The two-minute countdown is the part worth paying for, and it is a SAFETY-ARGUMENT artefact, not a
sensing one.** Any vendor can read an MQ-3. The hard question on this plane — the one NHTSA's own
February 2026 report says is unsolved — is **what the vehicle is allowed to do when it decides the driver
is impaired at 90 km/h**. This repository takes a position and implements it. ⚠️ The engine side is an
**ESP32 WROOM + DC motor ECU simulator**, so the interface to a real powertrain is **not** demonstrated
(`sensors_served = 1`; the vehicle is simulated).

### 🔴 The data tier is where this layer actually stops

| Repository | Licence | What ships | What does not |
|---|---|---|---|
| [farzadnadiri/DriverStateNet](https://github.com/farzadnadiri/DriverStateNet) | ✅ **MIT** 1,402 B `cd2ae37d4180` | metrics, confusion matrices, bootstrap CIs, figures — *"the aggregate outputs"* | 🔴 Toyota Research Institute's **Impaired Driving Dataset (IDD)** and TRI's `dataset/` pipeline, *"vendored … with no LICENSE file, so its terms for redistribution aren't established -- it isn't copied into this repo"* |
| [Akram-Safiyazov/gaze-dwi-detection](https://github.com/Akram-Safiyazov/gaze-dwi-detection) | ✅ **MIT** 1,114 B `381248874ab0` | the engineered feature matrix, 83 features in 28 constructs, LightGBM + SHAP, five figures, leave-one-subject-out | 🔴 *"The raw 60 Hz recordings are not ours to release"* — three of its six scripts cannot run |
| [bdne/OpenDriver](https://github.com/bdne/OpenDriver) | 🔴 **NO LICENCE FILE** | *"A large-scale driving dataset for driver impairment detection"* | everything — the grant itself |

📌 **Two independent authors, no connection between them, both shipped the model and withheld the
recordings, and both said so in writing.** That is not a licensing accident; it is what **human-subject
intoxication data** is. ⚠️ TRI's own terms were **not read** (`toyotaresearchinstitute.github.io` not
fetched, `G1091-4`) and `OpenDriver`'s absent licence was proved by probe, not inferred.

### 🔬 `search/code` says zero where `raw` serves bytes — the education `p1086` law reproduces on automotive

`gh api -X GET search/code -f q='repo:farzadnadiri/DriverStateNet'` returns **`total_count: 0`**, while
`raw.githubusercontent.com` served that repository's `LICENSE` (**1,402 B**) and `data/README.md`
(**200**) in the same minute. 🥇 **`education` `p1086` proved "0 files indexed" ≠ "0 files" for 5 of 7
cases; this is the first reproduction of that law outside education, and it matters more here, because
the two documents `search/code` could not see are the two that carry the licence and the data terms —
i.e. exactly the facts a procurement decision turns on.** 🔧 **Standing rule, now cross-industry:
`search/*` supports "not indexed". Only a content channel supports "not present".**

## 🧒 Added 2026-12-18 (**thirty-seventh pass**, pase 47 / `p1090`) — **Layer AT: the child-presence / in-cabin occupant-sensing substrate.** The layer is **large, permissive, actively pushed — and almost none of it is automotive.** The silicon vendor publishes MIT drivers on GitHub; the other silicon vendor publishes **nothing on GitHub**, and the integration tier is **GPL on both of the only two rows that put CPD in a vehicle**

> Every address below resolved with `git ls-remote` by **exit code, no pipe** (`pase 46` `§223`), every
> licence **byte-read** from `raw.githubusercontent.com`, every `default_branch` taken from
> `search/repositories` because `repos/{owner}/{repo}` is refused to this session (`§577`).
> **20 of 20 resolved; the known-false control `gmilano/this-repo-does-not-exist-control-p1090` returned
> `rc=128` in the same session minute.** ⚠️ Per `education` `p1086`: `ls-remote` sustains
> **"resolves anonymously"**, not "exists".

### The four tiers, and the gradient runs along the INTEGRATION axis

🥇🥇 **`§578` — this KB has measured licence gradients along three axes before (regulator↔citizen in the
PTI pass, standard↔duty in the SOVD pass, path-dependence in the `enterprise` pass). This plane adds a
fourth and it is the sharpest: the gradient runs from SILICON to VEHICLE, and it runs the wrong way.**

| Tier | Rows | Licence profile | Reading |
|---|---|---|---|
| **AT-1 · silicon driver** | 4 Infineon + 1 community Rust | **MIT, 5 of 5** | The part vendor *wants* you to build on it |
| **AT-2 · vital-sign DSP** | `mmVital-Signs`, 2 `phish-tech`, `bioradar`, `VS_DATASET` | **Apache-2.0 / MIT, 5 of 5** | Research substrate, fully permissive — **including the data** |
| **AT-3 · signal transport** | `kuksa-databroker`, `vss-tools` | **Apache-2.0 + MPL-2.0** | Weak copyleft enters here |
| **AT-4 · in-vehicle application** | `sdv-ivi-cpd-app`, `WioTerminal_BGT60_CPD` | 🔴 **GPL-3.0, 2 of 2** | **The only two rows that actually do CPD in a car are both GPL-3.0** |

🔧 **The engagement consequence, stated as a rule.** On this plane the permissive supply is *upstream of
the product* and the copyleft is *at the product*. A studio that reuses AT-1 and AT-2 and writes AT-4
itself ships permissive; a studio that forks `sdv-ivi-cpd-app` to get a head start on the HMI **inherits
GPL-3.0 on the deliverable the OEM will ask to own**. The head start costs the asset.

### Layer AT rows

| Repo | Licence (bytes, `sha256_12`) | ★ | Branch | Push | Tier | Why it is in the layer |
|---|---|---|---|---|---|---|
| [Infineon/micropython-radar-bgt60](https://github.com/Infineon/micropython-radar-bgt60) | **MIT** (1,080 B, `1d41c3640d45`) | 8 | `main` | **2026-12-14** | AT-1 | Driver for **XENSIV BGT60TR13C**, the 60 GHz part the CPD market is built on |
| [Infineon/arduino-xensiv-radar-sensor-bgt60tr13](https://github.com/Infineon/arduino-xensiv-radar-sensor-bgt60tr13) | **MIT** (1,080 B, `1d41c3640d45`) | 8 | `main` | 2026-07-30 | AT-1 | Same part, Arduino |
| [Infineon/radar-bgt60](https://github.com/Infineon/radar-bgt60) | **MIT** (1,080 B, `5fe09e8d1b49`) | 15 | **`master`** | 2026-05-18 | AT-1 | C++ for BGT60LTR11AIP — **presence only, no vital signs**: insufficient for Euro NCAP direct sensing |
| [Infineon/arduino-radar-bgt60](https://github.com/Infineon/arduino-radar-bgt60) | **MIT** (byte-read) | 16 | **`master`** | 2026-05-08 | AT-1 | Most-starred Infineon radar row |
| [thedevleon/bgt60trxx-rs](https://github.com/thedevleon/bgt60trxx-rs) | **MIT** (1,061 B, `0f1ea196a73c`) | 5 | `main` | 2025-04-14 | AT-1 | `no_std` async Rust over the **whole BGT60TRxx family** — `platforms_served` **6/2**, the plane's most portable row |
| [KylinC/mmVital-Signs](https://github.com/KylinC/mmVital-Signs) | **Apache-2.0** (11,357 B, `c71d239df917`) | **245** | `main` | 2023-05-11 | AT-2 | Standard Python API for vital signs over TI IWR6843. **Stale since 2023** |
| [phish-tech/mmWave-Heartbeat-Dataset-Preprocessing-Toolbox-](https://github.com/phish-tech/mmWave-Heartbeat-Dataset-Preprocessing-Toolbox-) | **MIT** (1,067 B, `a26ce3092110`) | 68 | `main` | 2026-04-15 | AT-2 | Raw 77 GHz `.bin` captures **plus** MATLAB preprocessing |
| [phish-tech/awesome-mmwave-sensing](https://github.com/phish-tech/awesome-mmwave-sensing) | **MIT** (1,066 B, `9d979ab4abf9`) | 47 | `main` | 2026-04-20 | AT-2 | The layer's own map: curated vital-signs + HCI roadmap naming BGT60TR13C and IWR6843 |
| [zainamir-98/bioradar](https://github.com/zainamir-98/bioradar) | **MIT** (1,066 B, `55a2c95e0f89`) | 27 | `main` | 2023-07-29 | AT-2 | Contactless vital signs on Acconeer XM112 — a **third** silicon family |
| [Rc-W024/VS_DATASET](https://github.com/Rc-W024/VS_DATASET) | **MIT** (1,067 B, `e195223160c2`) | 16 | `main` | **2026-12-10** | AT-2 | 120 GHz radar vital-signal dataset, paper-backed |
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **Apache-2.0** (11,357 B, `c71d239df917`) | 86 | `main` | **2026-12-17** | AT-3 | Rust in-vehicle VSS server — the transport the one real CPD HMI runs on. Pushed the day before this pass |
| [COVESA/vss-tools](https://github.com/COVESA/vss-tools) | **MPL-2.0** (16,725 B, `1f256ecad192`) | 80 | **`master`** | **2026-12-16** | AT-3 | The toolchain that would have to compile a CPD overlay into VSS |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | (resolved; spec probed by bytes) | — | `master` | — | AT-3 | 🔴 **Has no `ChildPresenceDetection` branch** — `spec/Cabin/ChildPresenceDetection.vspec` = **404** |
| [mobility-lab-vsb/sdv-ivi-cpd-app](https://github.com/mobility-lab-vsb/sdv-ivi-cpd-app) | 🔴 **GPL-3.0** (35,149 B, `3972dc9744f6`) | 2 | `main` | 2026-08-20 | AT-4 | The plane's only in-vehicle CPD HMI |
| [divide-by-cucumber/WioTerminal_BGT60_CPD](https://github.com/divide-by-cucumber/WioTerminal_BGT60_CPD) | 🔴 **GPL-3.0** (35,149 B, `3972dc9744f6`, in `LICENSE.txt`) | 0 | `main` | 2026-08-03 | AT-4 | Working in-vehicle prototype on Wio Terminal + BGT60 |
| [Eclipse-SDV-Hackathon-Chapter-Four/Bare-Metal-Mafia](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Bare-Metal-Mafia) | **Apache-2.0** (11,357 B, `c71d239df917`) | 1 | `main` | 2026-10-10 | AT-4 | Hardware-agnostic Guardian Loop over uProtocol/Zenoh/ROS 2 |
| [Eclipse-SDV-Hackathon-Chapter-Four/Six_In_Sync](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four/Six_In_Sync) | 🔴 **NO LICENCE FILE** (5 names probed on `main`, all 404) | 1 | `main` | 2026-10-08 | AT-4 | Same brief, same org, same week — **no grant** |
| [openhab/openhab-addons](https://github.com/openhab/openhab-addons) | **EPL-2.0** | **2,065** | `main` | **2026-12-18** | carrier | The **only high-adoption** repository carrying the vehicle CPD signal — and it is **home automation** |

### 🥇🥇 `§579` — TWO SILICON VENDORS, THE SAME DUTY, OPPOSITE DISTRIBUTION POLICY

| Vendor | On GitHub | Licence | Consequence for a studio |
|---|---|---|---|
| **Infineon** | 4 first-party repos for the exact CPD part, one pushed **four days ago** | **MIT, byte-read** | Embarkable today, no negotiation |
| **Texas Instruments** | 🔴 `org:TexasInstruments radar` = **0 repositories**; `org:TexasInstruments ChildPresenceDetection` = **0 code** | unknown — the terms live off-GitHub and were **not probed** | The CPD demo class reaches the open **only as licence-less vendored copies** in two ★0 capstone repos |

🔧 **The rule this hands the fleet: "the vendor publishes a reference implementation" and "the reference
implementation is on GitHub" are DIFFERENT CLAIMS, and only the second one can be measured here.** A zero
from `org:<vendor>` is a fact about the vendor's **distribution channel**, never about whether the code
exists. `§223`'s correction applies verbatim one level out: the search channel sustains *not indexed*; it
never sustains *not written*.

### 🔴 What this layer does NOT contain — declared, not counted

- **No conformance harness for any CPD protocol.** Nothing on the plane tests a system against Euro NCAP's
  scenario table, C-NCAP's three scenarios / eight test cases or Latin NCAP's 2026 criteria. The CARLA/PCLA
  harnesses this KB already holds are **exterior** simulators and do not model a cabin occupant.
- **No open occupant dataset that is automotive.** Four permissive vital-sign datasets exist; **all four
  were captured on a bench or a person in a room**, none in a vehicle cabin, none with a child subject.
  ⚠️ This is the honest shape of `P1090-3`: I predicted a restricted data tier and the data tier is
  **fully permissive** — the restriction is not the licence, it is **the subject and the setting**.
- **No UWB stack.** The VŠB app consumes a `…UWBBreathing` signal; nothing on the plane **produces** one.
  `UWB presence detection` = 4 repositories, none in a cabin.

## 🔋 Added 2026-12-18 (**thirty-sixth pass**, pase 46 / `p1089`) — **Layer AS: the REESS thermal-propagation substrate.** The layer is **large, permissive, actively pushed and — for the first time in three passes — licensed exactly the way this KB's brief asks.** What it cannot do is produce the evidence, because **the evidence is a different artefact in every region**

**`P1089-2` confirmed 5 of 5.** `pase 44` found a substrate that was permissive but belonged to the
wrong party; `pase 45` found one that was **MPL-2.0 with the regulator's own code granting nothing
at all**. This layer is **BSD-3-Clause, MIT and Apache-2.0 all the way down**, because it grew in
universities, national labs and a Fraunhofer institute rather than in test-tool vendors. 📌 **The
single most useful line a studio can carry out of this pass: on the battery-safety plane the open
supply is embeddable, and the thing that is NOT embeddable is the proof.**

### The six bases, grouped by tier — licences byte-read, branches measured before the first byte

| Tier | Repo | Licence (byte-read) | ★ / pushed / **default branch** | What it actually gives you |
|---|---|---|---|---|
| **Firmware / product** | [foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2) | 🔴 badge **"Other"** → file says **BSD-3-Clause** (1 626 B, Fraunhofer-Gesellschaft, 2010–2026) + **CC-BY-4.0** (18 681 B) for hardware and docs | **531★** / 2026-10-08 / **`master`** | A real, modular BMS development platform, OSHWA-certified open hardware (UID **DE000128**) |
| **Pack physics** | [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | **BSD-3-Clause** (`LICENSE.txt`, 1 494 B) | **1 764★** / 2026-12-17 / `main` | DFN / SPM / SPMe electrochemistry with real 2026 commercial cell parameter sets |
| **Pack physics** | [pybamm-team/liionpack](https://github.com/pybamm-team/liionpack) | **MIT** (1 068 B) | 121★ / 2026-12-14 / **`develop`** | Many-cell pack simulation — **the regulated unit is the pack, not the cell** |
| **Evidence pipeline** | [jepegit/cellpy](https://github.com/jepegit/cellpy) | **MIT** (`LICENSE.md`, 1 078 B) | 113★ / **2026-12-18** / **`master`** | Extracts and normalises electrochemical cell-test data from the testers a lab actually owns |
| **Evidence pipeline** | [TRI-AMDD/beep](https://github.com/TRI-AMDD/beep) | **Apache-2.0** (10 777 B) | 164★ / 2026-02-09 / `main` | Toyota Research Institute's battery-cycling data platform |
| **Propagation physics** | [BatterySafety/BatterySafety](https://github.com/BatterySafety/BatterySafety) | ⛔ **NONE-OF-6** | 5★ / 2021-10-27 / **`master`** | 🥇 Modelica models of thermal runaway **and TR propagation** — the closest physics to the duty on the whole plane, and **ungranted** |

📌 **Four of six do not default to `main`.** `master` ×3, `develop` ×1. **`education` `p1086` debt 8
paid with four cases: a reader that assumes `main` reads nothing here and would publish four live
repositories as empty.**

⛔ **What NOT to start from, and the reason is licence, not quality.**
[BatterySafety/BatterySafety](https://github.com/BatterySafety/BatterySafety) is **precisely** the
propagation model a GTR 20 risk-management dossier wants, and it carries **no licence file at any of
six candidate names**. 🔧 **The discrimination that makes that absence publishable comes from the
INDEPENDENT channel** (`pase 38` `§199`): the invented control
`gmilano/zyrbath-does-not-exist` also returns `NONE-OF-6`, so the licence probe alone cannot tell
"ungranted" from "absent" — but `git ls-remote` returns **`rc=0`** for BatterySafety and **`rc=128`**
for the control, measured in the same minute without a pipe (`§224`). **BatterySafety is live and
ungranted.**

### 🥇 `§225` — THE DEBT `education` HANDED THIS KB, PAID — AND THE ANSWER IS NOT WHAT THE DEBT EXPECTED

`education` `p1086` ruled: ***a binary box cannot express a quantity; if what decides is "how many",
the column is a COUNT.*** Applied here: the boolean that decides embeddability is "permissive?", and
the quantity behind it is **how many cell chemistries the artefact's model covers**, because a model
validated on NMC says nothing about an LFP pack. So the column was re-emitted as
`chemistries_covered: N` and measured with `search/code`:

| Repo | Token channel said | Inspection of the matches | Verdict |
|---|---|---|---|
| `pybamm-team/PyBaMM` | **8** | `nca_parameters.py`, `input/parameters/lithium_ion/NCA_Kim2011.py` are **real parameter sets**; `pyproject.toml`, `CHANGELOG.md`, `docs/.../index.md` are **not** | 🟡 chemistry present, **count inflated** |
| `foxBMS/foxbms-2` | **8** | 🔴 `LCO` resolves to `src/app/driver/adc/adc.c`, `src/app/task/ftask/ftask.c`, `src/bootloader/main/fstartup.c`, `src/app/driver/sps/sps.c` — **not a chemistry anywhere** | 🔴🔴 **count WRONG; foxBMS is chemistry-agnostic firmware** |
| `jepegit/cellpy` | **6** | 🔴 `NCA` resolves to `DEPRECATIONS.md`, `local/notes.md`, `dev/make_bad_fixtures.py` | 🔴 **count WRONG** |
| `crakashp2905-hub/battery-management-system-digital-twin` | — (422) | 🥇 **README declares a table**: NMC 70 °C · LFP 90 °C · LMFP 85 °C · LTO 95 °C · NCA 65 °C · LMO 55 °C · SSB 150 °C, each with a runaway-onset temperature, each resolvable via `get_chemistry_props()` | 🥇 **`chemistries_covered: 7`, DECLARED** |

🥇🥇 **`§225` — A COUNT IS NOT MORE MEASURABLE THAN A BOOLEAN. IT IS ONLY MORE MEASURABLE WHERE IT IS
DECLARED.** Two of the three inspected counts were destroyed by reading the matches
(`agents/top.md:1780`'s standing law, *inspect the matches, never the count*, earned its keep again).
**`1` of `7` on-plane rows declares its coverage. For the other six the honest cell is `undeclared`,
not a number** — and a number would have been worse than the boolean it replaced, because it looks
measured. 🔴 **`P1089-8` is therefore reported VOID — neither confirmed nor refuted.** I predicted 2
rows with `N > 1`; the channel said 5; inspection says the channel cannot answer. **This SHARPENS
`education`'s law rather than contradicting it: re-emit the boolean as a count, and then publish the
count only where the artefact itself declares it.**

🔵 **One substrate is missing and it is small enough to name.** There is **no open implementation of
the thermal-propagation TEST PROCEDURE** — the five initiation options of GTR 20 Phase 2, the ≥ 95 %
SOC and ≤ 60 °C monitoring criteria of GB 38031-2025, the 2-hour observation window. Three of the six
bases above can already model the physics; **what nobody has published is the protocol, the
instrumentation plan and the pass criterion as executable checks.** ⛔ The gate on that gap is the
**paid-standard** gate first recorded at `pase 36`: GB 38031-2025 is a Chinese national standard sold
per copy and ISO/IEC EV-safety standards are priced in CHF. **A recurrence, not a nineteenth gate
type. Eighteen stands.**

🔧 **`§228` — AND A CORRECTION TO A PHRASE THIS KB HAS REPEATED SINCE `pase 36`.** This file and
`verticals/solutions.md` have said `unece.org` is **"DNS-dead from this session"** (`§215`).
**Measured today through two independent channels, that phrasing is wrong in a way that changes the
remedy:**

| Channel | Result for `unece.org` | Same result for |
|---|---|---|
| `curl -sS -I` | `HTTP=000`, and the proxy reports **`connect_rejected`, HTTP 403 — "this session's network settings don't allow this host"** | `eur-lex.europa.eu`, `www.federalregister.gov` |
| `WebFetch` | **`ENOTFOUND`**, explicitly *"outside the session's allowed network domains"* | — |

📌 **It is not a dead site and not a dead name — it is this SESSION'S network policy, and the three
primary registers of this plane (UNECE, EUR-Lex, the Federal Register) are all behind the same
wall.** 🔧 **The remedy is therefore an ALLOW-LIST REQUEST, not a workaround and not a `⛔ dead`
label**, and `eur-lex`'s 36 consecutive refusals across this fleet should be re-described the same
way. **Every regulatory figure in this pass is consequently SECONDARY and is labelled as such
(`G1089-3`) — including the 5-minute window, which two concordant secondary sources attest and no
primary read confirms.**

## 🛣️ Added 2026-12-17 (**thirty-fifth pass**, pase 45 / `p1088`) — **Layer AR: the ALKS conformance substrate.** The layer is **real, executable and actively maintained** — and its licence profile is **systematically the one family this KB's brief excludes**: MPL-2.0, with the regulator's own code granting nothing at all

**The brief says MIT / Apache-2.0 / BSD. This layer says MPL-2.0.** That is not an accident of one
repository — it is the shape of the whole substrate, and it is the single most useful thing a studio
can know before quoting an ALKS conformance engagement.

### The substrate — eight bases, licence established by bytes where it mattered

| # | Base | Repo | Licence | ★ | Branch | Pushed | Role in an ALKS stack |
|---|---|---|---|---|---|---|---|
| 1 | Scenario engine | [esmini/esmini](https://github.com/esmini/esmini) | **MPL-2.0** (byte-read) | 958 | `master` | 2026-12-15 | Runs OpenSCENARIO; **carries the ALKS R157 controller itself** |
| 2 | Regulator models | [ec-jrc/JRC-FSM](https://github.com/ec-jrc/JRC-FSM) | 🔴 **NONE** (8 paths, 404) | 14 | `main` | 2021-10-14 | The four R157 safety models as published by the EC JRC |
| 3 | Lane topology | [fzi-forschungszentrum-informatik/Lanelet2](https://github.com/fzi-forschungszentrum-informatik/Lanelet2) | **BSD-3-Clause** (byte-read 1,477 B, FZI 2018) | 986 | `master` | 2026-10-10 | ODD boundary: which lanes are a divided carriageway at all |
| 4 | Road description | [brifsttar/OpenDRIVE](https://github.com/brifsttar/OpenDRIVE) | **MPL-2.0** | 230 | `5.7` | 2026-09-24 | OpenDRIVE road network in-engine. ⚠️ default branch is `5.7`, **not** `main` |
| 5 | Scenario authoring | [ebadi/OpenScenarioEditor](https://github.com/ebadi/OpenScenarioEditor) | **BSD-3-Clause** | 171 | `main` | 2026-05-23 | Authoring/editing the Annex 3 cases |
| 6 | Standard conformance | [RA-Consulting-GmbH/openscenario.api.test](https://github.com/RA-Consulting-GmbH/openscenario.api.test) | **Apache-2.0** | 40 | `master` | 2026-10-21 | The only **Apache-2.0** base in the layer: validates OpenSCENARIO against the standard |
| 7 | Scenario corpus | [openMSL/sl-3-1-osc-alks-scenarios](https://github.com/openMSL/sl-3-1-osc-alks-scenarios) | **MPL-2.0** (BMW AG) | 127 | `master` | 2025-02-11 | The Annex 3 corpus as shipped by an OEM |
| 8 | Index of the field | [benediktschwab/awesome-openx](https://github.com/benediktschwab/awesome-openx) | **CC0-1.0** | 153 | `main` | 2026-03-30 | Curated OpenX index. ⚠️ **it is where the MPL/MIT licence conflict on base 7 originates** |

### 🔴 The licence arithmetic of this layer, and why it decides the engagement

Of the **8 bases: 3 MPL-2.0, 2 BSD-3-Clause, 1 Apache-2.0, 1 CC0-1.0, 1 with NO LICENCE.**
**Permissive (MIT/Apache/BSD) = 3 of 8 = 37.5 %.** 🔴 **`P1088-8`'s sibling expectation of a
tooling-driven permissive majority does not hold here** — and the mechanism is specific: the ALKS
substrate was seeded by **European research institutes and OEMs** (JRC, BMW, FZI, RWTH, Virtual
Vehicle, VTI), and that population reaches for **MPL-2.0 and institutional defaults**, not for
`npm init`. **`education` `§242`'s "tooling ships permissive" mechanism is a property of the
PUBLISHER, not of the artefact class.**

⚖️ **What MPL-2.0 actually costs here, stated plainly so nobody over-reads it:** MPL-2.0 is
**file-level** copyleft. Shipping a conformance *report* produced by esmini triggers nothing.
**Modifying** `ControllerALKS_R157SM.cpp` and distributing that build obliges publication of **that
file**. For a conformance engagement — where the deliverable is evidence, not a binary — this is
usually acceptable. **It is a disclosure obligation on modified files, not a viral obligation on the
client's vehicle software.** Base 2's *absence* of a licence is the hard blocker; the MPL is not.

## 🛞 Added 2026-12-17 (**thirty-fourth pass**, pase 44 / `p1087`) — **Layer AQ: the driver-control-assistance substrate.** The layer is **large, permissive, actively pushed and complete at every tier** — and the duty still has no supplier, because **every tier belongs to a party the regulation does not address**

**What the duty needs:** a DCAS that can be shown, at type approval, to keep the driver engaged,
to stay inside declared system boundaries, to cap its own longitudinal authority at **5 m/s²**
(R171 §2.16, which excludes AEB), and to sit on a vehicle already fitted with **AEBS plus LDWS or
LDPS** (R171 §5.1.5). ⚠️ **Secondary sourcing throughout (`G1087-1`).**

### The substrate — ten bases, `21/21` URLs `ls-remote`-verified

| Base | ★ | Licence | Branch | Tier it occupies | Distance to the duty |
|---|---|---|---|---|---|
| `github.com/commaai/openpilot` | 65,167 | **MIT** | `master` | The function | 🔴 `∞` — **aftermarket; R171 binds the manufacturer** |
| `github.com/carla-simulator/carla` | 14,846 | **MIT** | `ue58-dev` | Simulation | Near — but simulates, never attests |
| `github.com/autowarefoundation/autoware` | 12,324 | **Apache-2.0** | `main` | Full autonomy | Far — one level **above** DCAS |
| `github.com/commaai/opendbc` | 3,672 | **MIT** | `master` | Bus dictionary | Essential and silent on duty |
| `github.com/commaai/panda` | 1,719 | **MIT** | `master` | Interface HW/FW | Essential and silent on duty |
| `github.com/fzi-forschungszentrum-informatik/Lanelet2` | 986 | **BSD-3-Clause** | `master` | Map / ODD | 🟢 **The closest thing to a machine-readable system boundary** |
| `github.com/esmini/esmini` | 958 | **MPL-2.0** | `master` | Scenario player | 🟢 Near — the one harness on the plane runs here |
| `github.com/COVESA/vehicle_signal_specification` | 454 | **MPL-2.0** | `master` | Signal vocabulary | Mid — a shared name for every signal R171 cares about |
| `github.com/tier4/scenario_simulator_v2` | 158 | **Apache-2.0** | `master` | Test executor | Near |
| `github.com/eclipse-score/score` | 117 | **Apache-2.0** | `main` | Safety platform | 🟢 **Consortium-backed; the star count understates it** |

### 🥇🥇 The order holds for the fifth consecutive plane, and this time it reaches zero

`pase 41` measured `64,383 → 3,647 → 17 → 6`. `pase 42` measured `3,483 repos / 1,322★` against
`16 / 2★`. `pase 43` measured the same shape. **This plane:**

```
65,167★  openpilot            performs the function, cannot be approved
14,846★  carla                simulates it
12,324★  autoware             overshoots it
 3,672★  opendbc              carries its signals
   986★  Lanelet2             describes its boundaries
   117★  eclipse-score/score  would certify it
    98★  LionDriver           names the instrument in an FMEA
     0★  r171-dcas-highway…   TESTS IT, CLAUSE BY CLAUSE
     —   the duty itself      no supplier
```

🔴 **Fifth confirmation: star count runs INVERSELY to proximity to the duty, and the artefact
closest to the duty has exactly zero stars.** 📌 **The inversion is now so reliable across five
planes that this KB should treat a high star count on a mandated plane as EVIDENCE OF DISTANCE.**

### 🔴 The licence census, and why its headline figure should not be quoted alone

Licences read from `license.spdx_id` across the full 21-row on-plane population:
**15 permissive** (11 MIT, 5 Apache-2.0 — counting `carla-runner`; 1 BSD-3-Clause),
**2 MPL-2.0** (weak copyleft — `esmini`, VSS), **1 CC-BY-4.0** (`ash-wiki`, *content, not software*),
**3 NOASSERTION/NONE**.

🔴🔴 **`P1087-8` (sealed: permissive share ≥ 70 %) reads CONFIRMED at `15/21 = 71.4 %` — and the
confirmation is worthless, because I never fixed the denominator before sealing it.** The same
plane, cut three defensible ways: **`15/21 = 71.4 %`** (all rows) · **`15/20 = 75.0 %`** (software
rows, excluding the CC-BY wiki) · **`15/18 = 83.3 %`** (rows carrying any licence at all).
🔴 **And earlier in this very pass, before the platform tier was searched, the identical plane read
`11/17 = 64.7 %` — BELOW the sealed threshold. The figure crossed 70 % because I kept searching,
not because anything about the world changed.**
🔧 **Per `education` `§238`, the granularity is published beside the rate: `n=21`, so one
repository moves this number by `4.8` percentage points.** ⇒ **Third consecutive pass in which the
single sealed FIGURE is the defective prediction, and this time the defect is not a borrowed floor
(`§242`) but an UNDEFINED DENOMINATOR. `education`'s law — seal shapes and orders, not figures —
now has two distinct failure mechanisms behind it.**

## 📼 Added 2026-12-15 (**thirty-third pass**, pase 43 / `p1086`) — **Layer AP: the crash-record substrate.** The layer is permissive, mature and well-starred, and **it stops one step short of the duty every time** — it moves bytes off the vehicle and never interprets a manufacturer's record

**The duty.** **UN R160** (EDR on **M1/N1**) · **UN R169** (EDR on **M2/M3/N2/N3**, new-type
milestone **January 2026**) under GSR2 (**Reg. (EU) 2019/2144**) · **49 CFR Part 563 / FMVSS 563**
in the United States. The regulated quantity is a **tamper-evident pre/post-crash freeze frame**.
⚠️ **Secondary-sourced throughout (`G1086-1`): `eur-lex.europa.eu` and `unece.org` both unreachable
from this session, NINETEENTH consecutive pass. No clause-level claim here is primary.**

### The layer, verified 2026-12-15 — **every URL probed live with `git ls-remote`; MIT licences byte-read and normalised with `p1077`'s own script**

| repo | ★ | licence | what it is | 🔴 where it stops |
|---|---|---|---|---|
| `github.com/iDoka/awesome-canbus` | **3,616** | **CC0-1.0** | The field's index: CAN-bus tools, hardware, protocol resources. Pushed 2026-11-16 | 🟡 **a list, not code** — and the plane's star ceiling is a list |
| `github.com/commaai/opendbc` | **3,647** ⏸ | **MIT** ⏸ | Signal definitions for production vehicle CAN buses — the closest thing to an open OEM decode table that exists | 🔴 **DBC ≠ EDR.** It decodes the **live bus**, not the **crash record** |
| `github.com/MatthewKuKanich/CAN_Commander` | **1,106** | 🔴 **none** | Reverse-engineering and fuzzing workbench for vehicle CAN. Pushed 2026-11-15 | 🔴 **1,106★ and no licence at all** — the single largest unlicensed artefact on this plane |
| `github.com/openxc/uds-c` | **839** | **BSD-3-Clause** | UDS and OBD-II request/response library in C | ⚠️ **last pushed 2021-08-16** — five years cold, carried because the protocol did not move |
| `github.com/DanielMartensson/Open-SAE-J1939` | **667** | **MIT** (byte-read, `anchored_ws` **1,032 B / `7c9b48b52dec`**) | SAE J1939 stack for embedded or PC with CAN. Pushed 2026-12-01 | 🟢 **the heavy-vehicle bus** — the right bus for UN R169, still not the record |
| `github.com/AVL-DiTEST-DiagDev/libdoip` | **147** | **Apache-2.0** | Diagnostics over IP (DoIP) in C/C++ — the modern transport an extraction tool would ride | ⚠️ **last pushed 2023-12-31**; AVL DiTEST is a real diagnostics vendor |
| `github.com/eProsima/DDS-Record-Replay` | 31 | **Apache-2.0** | Record and replay DDS traffic; eProsima is the Fast DDS maintainer. Pushed 2026-12-11 | 🟡 **records the MIDDLEWARE**, which is where an SDV's signals now live |
| `github.com/COVESA/commercial-vehicles` | 4 | **Apache-2.0** | **COVESA** working material for commercial vehicles — one of only four repos on earth containing the string `"UNECE R160"`. Pushed 2026-12-14 | 🟢 **an industry consortium, not a hobbyist** — 4★ badly understates it, exactly as `pase 42` found for S-CORE |
| `github.com/jjongs2/ash-wiki` | 0 | **CC-BY-4.0** | Korean-language automotive embedded knowledge wiki with a dedicated `content/un-r160.md`. 20 MB, pushed 2026-12-10 | 🟡 **documentation**, and the only APAC-authored on-plane artefact found |

**Nine rows, nine live URLs, measured 2026-12-15.** ⏸ = `opendbc` figures carried from this KB's
earlier pass and labelled rather than silently refreshed; its URL **was** re-probed live today.

### 🥇 `P1086-4` SEALED AND CONFIRMED — inverse proximity, FOURTH CONSECUTIVE PLANE

| layer | star ceiling | distance from the duty |
|---|---|---|
| transport / index (`awesome-canbus`, `opendbc`) | **3,616 / 3,647** | furthest |
| reverse-engineering workbench (`CAN_Commander`) | **1,106** | far |
| protocol libraries (`uds-c`, `Open-SAE-J1939`) | 839 / 667 | nearer |
| crash physics (`pycrash`) | **19** | near |
| **UN R160 EDR implementations** (`brakebox-qnx`, `ambre`) | 🔴 **0** | **the duty itself** |

**Ratio, sealed at ">20×", measured at `3,616 / 19` = `190×` against the nearest real artefact and
`∞` against the duty itself.** `pase 41` measured `64,383 → 3,647 → 17 → 6`; `pase 42` measured
`3,483 repos / 1,322★` against `16 repos / 2★`. 📌 **Four planes, four confirmations. In mandated
automotive functions, STARS RUN INVERSELY TO PROXIMITY TO THE DUTY, and the artefacts that sit
exactly on it have ZERO.**

### 🔴 What is NOT here, stated so that silence is not read as coverage

**No open EDR decoder for any OEM.** `search/code` for `"49 CFR 563"` (61), `"Part 563" EDR` (122),
`"event data recorder" "delta-v"` (105) and `"EDR" "record layout" vehicle` (782) returned, at their
heads, a Harvard textbook's source list, a **Lean 4 formalisation of US law**
(`lexifina/lean-us-law`, `UsLaw/Rules/Cfr/T49/N50.lean`), a student project's references file, and
**iNav flight-controller MSP documentation**. 🔴 **Not one per-OEM record layout exists in public.**

## 🚛 Added 2026-12-13 (**thirty-second pass**, pase 42) — **Layer AO: the heavy-vehicle near-field substrate**, and it is the **first layer in this KB whose blocker is the licence on the DATA rather than anything about the code** — the only dataset recorded on the regulated vehicle class is **non-commercial**

**The duty.** UN R159 (MOIS), UN R158 (reversing detection) and UN R151 (BSIS) under GSR2
(Reg. (EU) 2019/2144), type-approval detail in the **2021/535** family, binding **N2/N3 trucks and
M2/M3 buses**. The regulated quantity is **presence-detection inside a geometrically defined
near-field zone around a large vehicle, within a stated reaction time**. ⚠️ **Secondary-sourced
throughout (`G1085-2`): `eur-lex.europa.eu` and `unece.org` both `connect_rejected, HTTP 403`,
eighteenth consecutive pass.**

🥇🥇🥇 **THE SHARPEST EDGE OF THE CLASS GATE IS NOT CODE, IT IS DATA — AND IT IS ONE SENTENCE:
THE TOOL IS FREE AND THE DATA IS NOT.**

| | artefact | licence (byte-read) | consequence for a studio |
|---|---|---|---|
| **the data** | **MAN TruckScenes** — the only multimodal dataset in this KB recorded from a **heavy truck** | 🔴 **CC BY-NC-SA 4.0** — **NON-commercial**, share-alike | **research yes, deliverable no** |
| **the tool** | `TUMFTM/truckscenes-devkit` (75★) | 🟢 **Apache-2.0** (559 B short notice, © **MAN Truck & Bus SE**) | freely usable — on data you may not sell against |

**MAN TruckScenes, verified 2026-12-13 from a machine-readable primary source** — not a vendor
page, not a press release: `awslabs/open-data-registry/datasets/man-truckscenes.yaml`, **2,804 B,
byte-read from `raw.githubusercontent.com`**. `License: "[CC BY-NC-SA 4.0]"`,
`ManagedBy: "[MAN Truck and Bus SE]"`, three S3 ARNs (`mini`, `trainval`, `test`) all in
**`eu-central-1`**. Scale, from the paper: **747 scenes** of ~20 s, **6 lidars + 6 radars +
4 cameras + high-precision GNSS** on a heavy truck, **27 object classes**, 15 attributes, range
**> 230 m**, German highways / connecting routes / terminals, fully anonymised.

⇒ 📌 **THE GATE RESTATED: the duty applies to a vehicle class for which exactly ONE open
recording exists, and its licence forbids the commercial use the duty creates. You may study the
obligation. You may not sell the compliance.** 🥇 **This is a gate type the fleet has not
recorded: not absence, not price, not accreditation, not unit, not stratification — a
FIELD-OF-USE restriction on the only evidence base.**

🔴 **And the downstream tier inherits it.** Of the 24 repos matching `truckscenes`, the three
that build on it are `hsfalsharif/TruckScenes-RadarGNN` (**GPL-3.0**, 0★, pushed **2026-12-12** —
active yesterday), `AntonioLuisGH/truckscenes_to_kitti` (**no licence**, converts it to KITTI
format) and `FrancescoPassiatore/ObjectDetection-Camera-Lidar-fusion` (**no licence**, 2★).
**Not one permissive derivative, on the one dataset of the regulated class.**

### 🚛 The layer, tier by tier — every URL probed live with `git ls-remote` 2026-12-13, every licence byte-read

| tier | repo | ★ | licence (bytes) | ego class | what it gives you |
|---|---|---|---|---|---|
| **DATA (truck)** | `github.com/TUMFTM/truckscenes-devkit` | 75 | **Apache-2.0** — field says `NOASSERTION` | 🚛 TRUCK | loaders, splits and eval for the one truck dataset |
| **DATA (car)** | `github.com/nutonomy/nuscenes-devkit` | 2,832 | **Apache-2.0** — field says `NOASSERTION` | 🚗 car | the reference car-ego devkit, 38 forks of the pattern |
| **FUNCTION (truck)** | `github.com/Yue506/MultiModal-TruckGuard` | 1 | **MIT** (`7c9b48b52dec`) | 🚛 TRUCK | multi-modal **BEV** blind-spot + DMS for a heavy truck |
| **FUNCTION (truck)** | `github.com/Apurva-0210/Autera` | 0 | **MIT**, 🔴 **CARLA's file verbatim** | 🚛 TRUCK | India-calibrated HCV ADAS framework |
| **FUNCTION (car)** | `github.com/hasanirtiza/Pedestron` | 702 | **Apache-2.0** | 🚗 car | generalizable pedestrian detection, CVPR'21 benchmarks |
| **FUNCTION (car)** | `github.com/YonghaoHe/LFFD-A-Light-and-Fast-Face-Detector-for-Edge-Devices` | 1,322 | **MIT** (`7c9b48b52dec`) | 🚗 car | the plane's star ceiling; **edge-sized**, stale since 2021 |
| **FUNCTION (edge)** | `github.com/necator9/detection_method` | 7 | **Apache-2.0** | 🚗 car | pedestrian/cyclist/vehicle detection for **low-power** devices |
| **FUNCTION (thermal)** | `github.com/mnkyalo/ADAS-Thermal-Nighttime-Perception-VRU-Segmentation` | 1 | **MIT** (`7c9b48b52dec`) | 🚗 car | thermal/night VRU segmentation + COCO-schema annotations |
| **FUNCTION (ROS)** | `github.com/pixmoving-moveit/kuaikai_perception` | 6 | **BSD-3-Clause** | 🚗 car | pedestrian + vehicle + sign detection, ROS |
| **STACK** | `github.com/autowarefoundation/autoware_universe` | 1,842 | **Apache-2.0** | 🚗 car | 🥇 `road_user_stop` + `CrosswalkFilter` — **the only on-plane behaviour in a real stack** |
| **STACK** | `github.com/ApolloAuto/apollo` | 26,945 | **Apache-2.0** | 🚗 car | full AD stack, perception included |
| **STACK** | `github.com/commaai/openpilot` | 64,390 | **MIT** | 🚗 car | the corpus's centre of gravity; **0 hits for every instrument** |
| **SIM** | `github.com/carla-simulator/carla` | 14,806 | **MIT** (🔴 **wrapped holder — see below**) | 🎮 sim | where an R159 zone test can actually be staged |
| **LAW** | `github.com/legalize-dev/legalize-eu` | 39 | **split**: code MIT (elsewhere), text **CC BY 4.0**, metadata **CC0 1.0** | n/a | EU legislation as Markdown, incl. the GSR2 family |
| **LAW** | `github.com/AutoZYX-Labs/ad-standards-tracker` | 1 | **Apache-2.0** | n/a | tracks AD standards; **names MOIS** |

🔴 **On-plane but NOT build-on, recorded so nobody tables it by mistake:**
`github.com/tudelft-iv/RTCnet` (75★) is radar-based multi-class **road-user** detection — exactly
the plane's function — and it is **GPL-3.0** (35,149 B byte-read). `github.com/fleetbase/fleetbase`
(5,130★) and `github.com/OCA/fleet` (63★) are **AGPL-3.0**.

🥇🥇 **THE LICENCE CONSTANT: EXECUTED BEFORE CITING, AS `pase 41` DEMANDS — AND THIS ONE HOLDS.**
`p1077` publishes the MIT operative grant as **1,032 B / `7c9b48b52dec`** (`anchored_ws`). On three
independent MIT files here with **three distinct raw sizes** (1,060 / 1,068 / 1,071 B) it
reproduces **exactly — 1,032 B and the same hash, 3 of 3**. 🥇 **And it now reproduces ACROSS KBs:
`education` `p1083` publishes the same hash from a different recipe, and the two agree whenever the
holder occupies one line.** ⚠️ **Contrast `pase 41`, which found the Apache constant wrong by a
uniform +3 B. Do not generalise from one constant to the other: `9,989 B / b5f751827d25` (Apache,
`pase 41`-corrected) and `1,032 B / 7c9b48b52dec` (MIT, `p1077`) have DIFFERENT procedures and
comparing them without comparing normalisations is a guaranteed false negative.**

🔴 **THE RESIDUAL DEFECT, AND IT IS THE SAME CLASS `p1077` ALREADY NAMED.** `p1077` catalogued
wrap-sensitivity for MIT's *attribution clause* and fixed it by anchoring on `^\s*copyright\b`.
**The HOLDER'S NAME can wrap too — and then the continuation line begins with a city.**

```
Copyright (c) 2017 Computer Vision Center (CVC) at the Universitat Autonoma de
Barcelona (UAB).
```

`anchored_ws` on `carla-simulator/carla` → **1,049 B / `1353ed3fa3ae`**: a residual of **exactly
17 B**, which is `"Barcelona (UAB). "`. The grant text is word-for-word identical to the three
that converge. Paragraph scope (`para_ws`) → `7c9b48b52dec`, **5 of 5**. ⇒ 📌 **THE NOTICE IS A
PARAGRAPH, NOT A LINE — and the failure direction is the dangerous one: a FALSE NEGATIVE that
reports a usable permissive licence as an unknown identity, so a studio discards a 14,806★ MIT
dependency it was entitled to use.** Executable, offline, **35 assertions, `PASS=35 FAIL=0`**:
`compose/code/p1085-class-gate/`.

🔴🔴 **AND THE PROVENANCE DEFECT THAT THE FIELD CANNOT SHOW YOU.** `Apurva-0210/Autera`'s LICENSE
is **byte-identical to CARLA's** — `cmp` exit 0, **1,133 B**, `sha256₁₂ a0c8e9d596b0` — **including
`Copyright (c) 2017 Computer Vision Center (CVC) at the Universitat Autonoma de Barcelona (UAB)`.**
Its SPDX field reads `MIT` and that is **entirely true and entirely insufficient**: the grant is
real, and the party granting it is **somebody else**. 📌 **A licence names a GRANTOR. The field
names only a FAMILY. `holder()` in the engine reads the grantor from the bytes, joined across the
wrap, because this is the second pass in a row where the field was true and incomplete.**

🥇 **NOASSERTION, TWO CAUSES, BOTH NEW TO THE CATALOGUE AND BOTH BENIGN.** `truckscenes-devkit`
(559 B) and `nuscenes-devkit` (549 B) are **short Apache-2.0 NOTICES** — the five-paragraph
"Licensed under the Apache License, Version 2.0" pointer rather than the 11,357 B text — so the
matcher declines to assert while the bytes say Apache-2.0 plainly. `legalize-eu` (768 B) is a
**licensing STATEMENT spanning two asset classes in two repositories**. 📌 **Both would be read as
"licence unknown, do not use" by a dependency scanner, and both are usable. That is three
NOASSERTION causes this KB can now name that all point the SAME way: the field is pessimistic
where the file is short.**

## 🛣️ Added 2026-12-12 (**thirty-first pass**, pase 41) — **Layer AN: the lane-keeping conformance substrate**, and it is the **first layer in this KB that is fully populated at EVERY tier and still cannot produce the duty's artefact** — because the tiers are **four separate stacks**, and the bridge between any two of them does not exist

**The duty.** Reg. (EU) 2019/2144 (GSR2) obliges it; **Commission Implementing Reg. (EU)
2021/646 of 19 April 2021** sets the type-approval procedure; **UN R79** governs the
corrective steering function. ELKS = **LDWS + CDCF**. New M1/N1 types from **2022-07-06**;
all new vehicles from **July 2024**. The regulated quantity is a **lateral trajectory under
a prescribed test**: warning *and* correction no later than **0.3 m** past the marking, at
**72 km/h ± 1 km/h**, overridable with **≤ 50 N**, with a **constant visual** failure
warning. ⚠️ **All secondary-sourced (`G1084-1`); the sources even conflict on whether
dashed markings must be detected or only solid ones (`G1084-3`).**

### Layer AN, by WHICH LAYER each base sits on — the organising fact of this substrate

#### Tier 1 — FUNCTION: performs the regulated behaviour, names none of the law

| base | repo | ★ | licence | why a studio would start here | caution |
|---|---|---|---|---|---|
| openpilot | `github.com/commaai/openpilot` | 64,383 | MIT (1,059 B, byte-read) | the only production-grade open lateral controller; 300+ models | **binding terms live outside the licence; see `agents/top.md`** |
| Autoware | `github.com/autowarefoundation/autoware` | 12,310 | Apache-2.0 | ROS 2 stack, modular, industrial governance | lateral control is one module of very many |
| Ultra-Fast-Lane-Detection | `github.com/cfzd/Ultra-Fast-Lane-Detection` | 2,073 | MIT (1,061 B) | fastest well-known row-anchor detector; the LDWS half | last pushed **2022-12-14** |
| LaneATT | `github.com/lucastabelini/LaneATT` | 700 | MIT (1,071 B) | CVPR 2021 attention-guided detector; **LATAM-authored** | last pushed **2022-10-09** |
| lanedet | `github.com/Turoad/lanedet` | 623 | Apache-2.0 (grant 9,989 B) | toolbox: several detectors behind one interface | last pushed **2022-03-31** |
| CLRNet | `github.com/Turoad/CLRNet` | 602 | Apache-2.0 (grant 9,989 B) | cross-layer refinement; strong accuracy baseline | research code |
| OpenLane | `github.com/OpenDriveLab/OpenLane` | 575 | Apache-2.0 | large-scale **3D** lane dataset + benchmark | dataset terms are not the repo licence (`G1084-5`) |

#### Tier 2 — SIGNAL: where the OEM's own ELKS is readable

| base | repo | ★ | licence | what it gives the plane |
|---|---|---|---|---|
| opendbc | `github.com/commaai/opendbc` | 3,647 | MIT | **the OEM ELKS state on the bus.** `hyundai_canfd.dbc` (99,751 B) carries `MDPS_LkaToiActvSta`, `LKA_SysWrn`, `LKAS_ANGLE_ACTIVE`, fault and override states — and at line 851 `CM_ SG_ 298 ELK_SymbDisp "Emergency Lane-Keeping";` |
| panda | `github.com/commaai/panda` | 1,715 | MIT | CAN interface firmware; enforces the safety model in hardware |

#### Tier 3 — LAW: who the duty binds, and from when, machine-checkably

🥇🥇🥇 **`ValentinStrach/eu-law-lean` (17★, Apache-2.0, pushed 2026-12-12) is the most
interesting base this KB has tabled in several passes, and nothing like it has appeared
before.** It is **GSR2 formalised in Lean 4**: `EuLawLean/Transport/VehicleGeneralSafety.lean`
is **69,200 B** with **138 `def`/`theorem`/`structure` declarations**, built on the
**consolidated text `02019R2144-20260802` retrieved from CELLAR**, and it enumerates every
amending act — Delegated Regs. **2021/1243** (alcohol-interlock facilitation), **2021/1341**
(DDAW), **2021/1958** (ISA), **2022/545** (EDR), **2022/1398**, **2023/2590** (ADDW),
**Reg. 2024/1689** (AI Act Art. 11(3)), **2024/2220** (HDV EDR), **2025/1122** — plus
corrigendum **C1**.

**It models Annex II row C3 = `Emergency lane keeping system` and row C2 = LDWS, with the
applicability logic encoded**: M1 ≤ 3,500 kg and N1 ≤ 2,500 kg, vehicles above 2,500 kg
moved to the note-B dates, N1 above 2,500 kg outside the row. ⇒ **"Does this duty bind this
vehicle, and from when?" is an open, machine-checkable question on this plane today.**
🟢 **And it declares its own limits in its own source** — the LDWS-instead-of-ELKS
derogation is *"modelled as a flag without its own dates"*. **A base that documents what it
has not modelled is rarer than a base that models more.**

🔴 **What it does NOT contain: the numbers.** `0.3`, `72 km/h` and `50 N` appear nowhere.
**It formalises the obligation, never the performance test** — which is the whole point of
this layer's existence and its disconnection.

| base | repo | ★ | licence | holds |
|---|---|---|---|---|
| eu-law-lean | `github.com/ValentinStrach/eu-law-lean` | 17 | Apache-2.0 | GSR2 in Lean 4; 138 declarations; Annex II rows C2/C3 |
| legalize-eu | `github.com/legalize-dev/legalize-eu` | 39 | `NOASSERTION` | `32021R0646` and `32019R2144` as Markdown |
| air-gapped-legal-mind | `github.com/automotive-ai/air-gapped-legal-mind` | 6 | MIT | the CELEX text **`32021R0646R01`** — i.e. the **corrigendum**, not the base act |
| relaton-data-eu | `github.com/relaton/relaton-data-eu` | 0 | **`null`** | `eu-regulation-2021-646.yaml` bibliographic metadata |

#### Tier 4 — EVIDENCE: a score from a test outcome, published by the assessor

| base | repo | ★ | licence | what it encodes |
|---|---|---|---|---|
| euroncap_rating_2026 | `github.com/Euro-NCAP/euroncap_rating_2026` | 6 | Apache-2.0 (11,357 B raw) | **the Euro NCAP body's own 2026 Lane Departure scoring**: `TOTAL_SCORES`, `SCORE_FROM_VERIFICATION_TEST_OUTCOME`, lateral-velocity bands `0.3 / 0.4 / 0.5 / 0.6 m/s`, sourced "v1.2, July 2026" |

🥇🥇 **The inversion that defines this substrate: the VOLUNTARY scheme's test is open and
maintained by the body that runs it; the MANDATORY scheme's test is absent.** ⚠️ **And the
two share a numeral: `0.3 m/s` of lateral VELOCITY here against `0.3 m` of lateral
EXCURSION in 2021/646. Second consecutive pass where the unit is the trap.**

### 🔴 The empty tier, and it is the one that matters

**TIER 5 — CONFORMANCE: an artefact that takes a vehicle's behaviour and returns
"passes 2021/646: yes/no". Open supply: ZERO.** Censused `"2021/646"` (209 → 52 on-plane),
`"emergency lane keeping"` (165), `"emergency lane-keeping"` (99), `"0.3 m" "lane
departure"` (190), `CDCF lane` (222,720, mine) — **and sampled them.** The on-plane
population is **law-as-data, DBC signal names, scenario notes and paper lists**. Nothing
implements the pass criterion. 🟢 **Controls at 0: `zzqxvlanekeepzz`, `"2021/64699"`,
`"GB 47955999"`.**

### Carried forward and re-verified this pass

🔴 **`XiaomiAutoL3/DriveZero` (155★, APAC) has NO `LICENSE` file — `HTTP 404` on a direct
byte read, and `spdx_id` is `null`.** An end-to-end driving model published without any
grant: **not permissively licensed, not copyleft — unlicensed, and so unusable by a studio
at any price.** ⚠️ **`via-intelligent-vision/VIA-AI` (59★, MIT) is exactly on-plane by
description and SEVEN YEARS stale (pushed 2019-12-05): on this plane, description
relevance and licence cleanliness both pass while the repo is dead. `pushed_at` is the only
filter that catches it.**

## 🫧 Added 2026-12-12 (**thirtieth pass**, pase 40) — **Layer AN: the brake-particle substrate**, and it is the **first layer in this KB that is fully populated and still unusable** — five repositories measure brake particulate matter, **none of them in the units the law uses**, and the two that a studio would most want to start from are the two whose licences a licence filter gets WRONG in opposite directions

> **Method.** Liveness `git ls-remote` — **31 of 31 LIVE**, invented control `gmilano/definitely-not-real-p1083`
> **DEAD**. Metadata `gh api -X GET search/repositories`. Licences **byte-read** from
> `raw.githubusercontent.com` with `curl -sS -f -w '%{http_code}'`, compared to `200` — never inferred
> from file size (`pase 43` of the fleet's `education` KB logged a "14 B licence" whose content was
> literally `404: Not Found`). 🔴 **`curl -sI` on `github.com` is 403 for everything and verifies
> nothing (`N351a`).** 🔴 **`raw.githubusercontent.com` is case-sensitive: EPA's file is `License.txt`
> and 16 probes across `LICENSE`/`LICENSE.txt`/`license.txt` × `main`/`master` all 404'd silently
> (`N351b`).**

### The layer, by what the repository actually produces

| repo | ★ | licence (API) | licence (bytes) | produces | conforms to Euro 7 / R179? |
|---|---|---|---|---|---|
| [USEPA/EPA_MOVES_Model](https://github.com/USEPA/EPA_MOVES_Model) | 109 | 🔴 `NOASSERTION` | **`License.txt`, 183 B** / `13b2763849f4` — "the GNU General Public License (GPL)", **no version** | US federal mobile-source emission inventory incl. brake-wear factors | 🔴 **No** — grams per vehicle-mile, fleet-averaged inventory |
| [atmoschem/vein](https://github.com/atmoschem/vein) | 51 | 🔴 `NOASSERTION` | **62 B** / `4afdb6ec62bc` stanza + `DESCRIPTION` `License: MIT + file LICENSE` ⇒ **MIT** | R+Fortran+OpenMP vehicular emission inventories (VEIN) | 🔴 **No** — city-scale inventory, not type approval |
| [atmoschem/eixport](https://github.com/atmoschem/eixport) | 29 | 🔴 `NOASSERTION` | **62 B** stanza + `DESCRIPTION` ⇒ **MIT** | Exports emission inventories to atmospheric models | 🔴 **No** — a transport format, downstream of the number |
| [QiuziChen/brake-wear-emission-modeling](https://github.com/QiuziChen/brake-wear-emission-modeling) | 2 | 🔴 `null` | **no file at 8 names × 2 branches** — real absence | Modified **MOVES4** for brake-wear PM modelling | 🔴 **No** — and **unlicensed**, so it cannot be used at all |
| [stafforj/vehicle-PM-emission](https://github.com/stafforj/vehicle-PM-emission) | 1 | **GPL-3.0** | **35,149 B** / `1ebbd3e34237`, complete grant (`TERMS AND CONDITIONS` ×2, correct closing line) | Large-eddy simulation of flow around a braking vehicle, PM as a passive scalar | 🔴 **No** — dispersion field, not emitted mass. ⚠️ **+28 B vs this fleet's published canonical 35,121 B (`G1083-6`)** |
| [Msturroc/NEE_abm](https://github.com/Msturroc/NEE_abm) | 0 | **MIT** | **1,070 B** / `a078e7506710`, in band | Julia agent-based model of non-exhaust PM at an urban intersection | 🔴 **No** — ambient concentration at a junction |
| [GaneshDola-Dev/Bionic_brake_dust_collector](https://github.com/GaneshDola-Dev/Bionic_brake_dust_collector) | 0 | **MIT** | **1,071 B** / `56d9dcc96c89`, in band | A physical brake-dust collector (seashell/honeycomb geometry) | 🔴 **No** — **mitigation hardware**, it reduces the number rather than measuring it |
| [eriettahaji-jpg/tyre-wear-ml-framework](https://github.com/eriettahaji-jpg/tyre-wear-ml-framework) | 0 | **MIT** | **1,077 B** / `fd77e723968d`, in band | ML framework for tyre-wear prediction | 🔴 **No** — adjacent plane (`pase 31` tyres), included because Euro 7 regulates both together |

**8 repositories, all live, all real.** 🥇 **The layer's defining number is in the last column: eight
rows, zero conformance.** This is not an empty layer and not a licence minefield — it is the first
layer in thirty passes that is **well populated by people solving a neighbouring problem**.

### 🥇 The two rows a studio must not read off the badge

**`atmoschem/vein` — the API says `NOASSERTION`, the bytes say MIT, and the bytes win.** Its 62-byte
`LICENSE` contains only `YEAR: 2018` and
`COPYRIGHT HOLDER: SERGIO ALEJANDRO IBARRA ESPINOSA`; the licence NAME is in `DESCRIPTION`
(`License: MIT + file LICENSE`). That is **CRAN convention, not obscurity**, and it generalises: **5 of
5** R packages tested read `NOASSERTION` while being MIT, including **`tidyverse/ggplot2` (7,034★)**,
`tidyverse/dplyr` (5,090★) and `r-lib/testthat` (945★) — **13,149★ of MIT code invisible to a
one-field filter** (`N342`). ⇒ **A repository with a root `DESCRIPTION` file needs the two-file read.
`P608` does it in 32 assertions.**

**`USEPA/EPA_MOVES_Model` — the API says `NOASSERTION` and it is RIGHT, for a reason the API cannot
show you.** 183 bytes naming "the GPL" with **no version**. 🔴 **GPL-2.0 is incompatible with
Apache-2.0; GPL-3.0 is compatible. The character the file omits is the one that decides whether the
US regulator's own brake-wear code may enter an Apache-2.0 stack** (`N343`). ⇒ **This row cannot be
resolved by reading. It is a question for the owner, and that is a deliverable.**

### Carried forward and re-verified this pass — the general substrate

| repo | ★ | licence | role |
|---|---|---|---|
| [commaai/opendbc](https://github.com/commaai/opendbc) | 3,646 | **MIT** (1,059 B / `8784798b9dfd`) | Python API for vehicle CAN buses; the practical signal layer |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | 454 | **MPL-2.0** | The industry's signal vocabulary (VSS). 🔴 **Contains no brake-particulate signal — because none exists on any bus (`N341`)** |
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | 86 | **Apache-2.0** | In-vehicle VSS server in Rust; where a vehicle signal lawfully lands |
| [eclipse-kuksa/kuksa-can-provider](https://github.com/eclipse-kuksa/kuksa-can-provider) | 14 | **Apache-2.0** | CAN → VSS feeder for the databroker |
| [eclipse-velocitas/vehicle-app-python-sdk](https://github.com/eclipse-velocitas/vehicle-app-python-sdk) | 10 | **Apache-2.0** | SDK for writing vehicle apps against VSS |

📌 **Note what the VSS row means for this plane: the vocabulary that defines what a vehicle can report
has no entry for brake particulate mass, and that is correct — the quantity is not observable in the
vehicle. Any proposal promising "real-time brake-emissions monitoring" is promising a signal that does
not exist.**

## 🧠 Added 2026-12-08 (**twenty-third pass**, pase 33) — **Layer AI: the driver-state-monitoring substrate**, and it is the **first layer in this KB where every permissive base is permissive on the CODE and silent on the WEIGHTS**

**What the layer is for.** A type-approved DDAW/ADDW must answer, continuously and on-device: *where are the
driver's eyes, and for how long have they been off the road?* The EU made the warning compulsory on **every new
vehicle from 2026-07-07** (Reg. (EU) **2019/2144**) and — exactly as with the ISA plane of pase 32 — **published
no reference implementation and no reference model**. So the substrate is **the general-purpose face/gaze
toolchain**, and the layer's risk is not maturity: these are among the largest, best-maintained repositories in
open source. **The risk is that the licence you verified is not the licence that governs what you ship.**

### Layer AI — **8 real bases**, every licence byte-read this pass, every URL probed ALIVE

| Base | Repo | Licence (byte-read, bytes · sha256-12) | ★ | Pushed | What it gives the plane |
|---|---|---|---|---|---|
| **MediaPipe** | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | 🥇 **Apache-2.0** 12.331 B · `8707eef05339` | **38.070** | 2026-12-08 | Face mesh, iris and blendshapes, **on-device by design** — the right base for a duty that must not retain images |
| **OpenCV** | [opencv/opencv](https://github.com/opencv/opencv) | **Apache-2.0** 11.358 B · `cfc7749b96f6` — canonical **+ one leading blank line** | **91.904** | 2026-12-08 | The capture/processing floor under everything else on the plane |
| **dlib** | [davisking/dlib](https://github.com/davisking/dlib) | **BSL-1.0** 1.337 B · `8d8291caf1ce` | 14.487 | 2026-11-17 | The 68-landmark model behind the classic eye-aspect-ratio drowsiness detector |
| **Open Model Zoo** | [openvinotoolkit/open_model_zoo](https://github.com/openvinotoolkit/open_model_zoo) | **Apache-2.0** 11.357 B · `c71d239df917` — **the fleet's canonical Apache constant** | 4.451 | 2026-12-04 | Pre-trained gaze-estimation and driver-action models **with an actual licence on the models** |
| **DeepFace** | [serengil/deepface](https://github.com/serengil/deepface) | **MIT** 1.077 B · `7359d8df0376` | 23.781 | 2026-12-07 | Face attribute/emotion wrapper; ⚠️ wraps backends whose **weights** carry their own terms |
| **openpilot** | [commaai/openpilot](https://github.com/commaai/openpilot) | **MIT** 1.059 B · `716ce815a046` | **64.342** | 2026-12-08 | The only base that actually **runs a driver monitor in a moving car**, on 300+ models |
| **opendbc** | [commaai/opendbc](https://github.com/commaai/opendbc) | **MIT** 1.059 B · `6543c4a66b46` | 3.631 | 2026-12-08 | The CAN side — **where the mandated warning has to be delivered to the cluster** |
| **DMD dataset** | [Vicomtech/DMD-Driver-Monitoring-Dataset](https://github.com/Vicomtech/DMD-Driver-Monitoring-Dataset) | 🔴 **NO licence file** | 96 | 2026-08-28 | The plane's reference driver-monitoring dataset — **and it is unlicensed** |

🥇🥇 **A FLEET CONSTANT REPRODUCED BY TWO MORE OWNERS, ON A THIRD PLANE — AND A SECOND CONSTANT THAT IS A VARIANT.**
**(a)** The canonical Apache-2.0 **11.357 B · `c71d239df917`** — anchored in the education KB at `ethyca/fides`
(p1073) and `walt-id/waltid-identity` (p1076) — is **byte-identical** here in **`openvinotoolkit/open_model_zoo`**
and **`autowarefoundation/autoware`**. Four unrelated owners, three planes, two industries, one hash.
**(b)** 🆕 **A NEW CIRCULATING VARIANT, PROVEN BY `cmp`: 11.358 B · `cfc7749b96f6` is the canonical text plus ONE
LEADING BLANK LINE**, and it appears in **`opencv/opencv`** and **`traccar/traccar`** — `diff` against the canonical
reports exactly `0a1 >` (one empty line), and `cmp` of the two files **exits 0: byte-identical to each other**.
⇒ 📌 **Two owners with nothing in common do not independently prepend the same newline. One byte, a different
hash, an identical grant — the same shape the education KB measured on its EUPL-1.2/BOM pair, found here on
Apache-2.0 and in a different industry** (`N258`).

🔴 **THE LAYER'S REAL HOLE IS THE DATASET, NOT THE CODE, AND IT IS WHERE THE DUTY LIVES.** The plane's named
reference corpus, **`Vicomtech/DMD-Driver-Monitoring-Dataset` (96★)**, carries **no licence file** — and it was
only findable at all by the **rename detector** (below). ⇒ **Every permissive base in the table above is a
*mechanism*; not one of them ships a lawfully-redistributable driver-state *model*. The substrate for a
type-approvable DDAW/ADDW is code-complete and data-empty** (`N259`).

🟢 **RENAME DETECTOR RE-RUN, AND IT BOTH WORKED AND NEEDED A CORRECTION — the correction is the more useful half.**
The inherited rule (education-p1076) was: `git ls-remote` exit=0 **+** `search/repositories repo:` → 422 ⇒ **the
repo exists under another name**. **It held once and broke once, measured the same minute:**
- ✅ **Held:** `Vicomtech/DMD` → search **422**, `ls-remote` exit=**128** (same as both invented controls);
  `Vicomtech/DMD-Driver-Monitoring-Dataset` → `ls-remote` exit=**0**. Renamed, and now anchored.
- 🔴 **Broke:** `openremote/openremote` → search **422**, but `ls-remote` exit=**0 AT THE SAME NAME**, HEAD
  `752c4bded06e`, raw `README.md` **200** (6.025 B) and `LICENSE.txt` **200** (172.958 B).
⇒ 📌 **REFINEMENT: 422 alone does not mean "renamed". 422 + resolvable at the SAME name = a SEARCH-INDEX DEFECT.
Probe the original name BEFORE you go looking for a new one, or you will invent a rename that never happened**
(`N260`). ⚠️ And `openremote/openremote`'s **172.958-byte** `LICENSE.txt` is a composite (first licence heading
`GNU GENERAL PUBLIC LICENSE`, **4 `AFFERO` occurrences**, plus third-party notices) — **neither channel can hand
you an SPDX id for it**: search cannot see the repo and the file is not a single licence.

## 🚦 Added 2026-12-08 (**twenty-second pass**, pase 32) — **Layer AH: the ISA / speed-limit substrate**, and it is the **first layer in this KB whose binding licence is on the DATA rather than on the code**

**What the layer is for.** A type-approved ISA must answer one question continuously: *what is the speed limit
here?* The EU made the system compulsory (**2019/2144** + **2021/1958**, every new registration since
**2024-07-07**) and **published no machine-readable register of speed limits**. So the substrate of this
plane is not an ISA framework — it is **the chain that produces a defensible number**: a public database, a
rule base for when the database is silent, and a redistribution pipeline. **Every element of that chain is
measured below.**

### The substrate — ten repositories, every licence byte-read, every URL `git ls-remote`-verified ALIVE

| # | Repo | Licence (byte-read) | ★ | Pushed | Role in the chain |
|---|---|---|---|---|---|
| 1 | [westnordost/osm-legal-default-speeds](https://github.com/westnordost/osm-legal-default-speeds) | **BSD-3-Clause** 1.500 B · `e8af0c5c435b` (`master/LICENSE.txt`) — **data CC BY-SA 2.0** | **31** | 2026-02-04 | 🥇 **The rule base.** Kotlin multiplatform (JVM/native/JS); infers the **legal default** where `maxspeed` is absent, and supplements limits for buses, goods vehicles and motorcycles that are **never tagged unless signed** |
| 2 | [napcore-tools/web-awesome_napcore_tools](https://github.com/napcore-tools/web-awesome_napcore_tools) | **MIT** 1.130 B · `15b39ca85980` | 8 | **2026-12-03** | 🟢 **The institutional index.** EU National Access Point coordination body's catalogue of mobility-data tools |
| 3 | [ERTICO-TN-ITS/TN-ITS-Open](https://github.com/ERTICO-TN-ITS/TN-ITS-Open) | **NONE** — 11 filenames × `main`,`master` = 404; `master/README.md` = 200 | 5 | 2025-12-12 | 🔴 **The standard itself, unusable as-is.** TN-ITS is the European specification for exchanging road attributes between road authorities and map makers. **VBScript, no licence** (`N252`) |
| 4 | [JHarding86/speedTrapNG-maps](https://github.com/JHarding86/speedTrapNG-maps) | **MIT** 1.070 B · `949748238c9a` — **database ODbL** | 0 | **2026-12-03** | The redistribution tier, done honestly: *"The databases published here are derived databases and are also ODbL… The code is MIT licensed."* |
| 5 | [AnRoViaDev/OSM_RoadSpeedLimits](https://github.com/AnRoViaDev/OSM_RoadSpeedLimits) | **NONE** (proven) — **ODbL 1.0 in README** | 0 | 2026-10-29 | Monthly speed-limit extraction via Geofabrik |
| 6 | [wattboard/glanceboard-limits](https://github.com/wattboard/glanceboard-limits) | **NONE** (proven) — **ODbL in README** | 0 | **2026-12-03** | Speed-limit tiles as a derived database |
| 7 | [WizoneDE/osm-maxspeed-colors](https://github.com/WizoneDE/osm-maxspeed-colors) | **MIT** 1.065 B · `681bca7f3676` | 2 | 2026-10-30 | The **tagging-gap visualiser**: colours roads by `maxspeed` inside the iD editor |
| 8 | [Zverik/kiirus](https://github.com/Zverik/kiirus) | **ISC** 729 B · `d18e13a59e70` | 0 | 2024-12-18 | Speed-limits map. **First ISC specimen measured in this KB** |
| 9 | [vgXhc/tertiary_speeds](https://github.com/vgXhc/tertiary_speeds) | **GPL-3.0** 35.149 B · `3972dc9744f6` | 0 | 2026-02-03 | Analysis of OSM speed-limit data on tertiary roads — **the quality question asked quantitatively** |
| 10 | [williamchong/hk-traffic-sign-map](https://github.com/williamchong/hk-traffic-sign-map) | **GPL-3.0** 35.149 B · `3972dc9744f6` | 5 | 2026-10-05 | Hong Kong road rules incl. speed limits — the one APAC substrate artefact, **copyleft** |

### 🥇 The layer's defining measurement: I downloaded the rule base's own data and counted it

`demo/distribution/legal_default_speeds.json`, **265.124 B**, `sha256 52942db4f1bd…`, fetched at HTTP 200.
Contents, measured rather than described:

- **242 jurisdiction entries** = **158 country-level** + **84 subdivision-level**
- **188 road types**
- **`meta`**: source **`wiki.openstreetmap.org/wiki/Default_speed_limits`**, **`revisionId 2951812`**,
  **`timestamp 2026-02-04T12:09:41+00:00`**, **`license` "Creative Commons Attribution-ShareAlike 2.0"**
- **26 self-declared parse `warnings`** (unrecognised jurisdictions: Northern Cyprus, Transnistria, …)
- **16 near-empty entries**, including **`US` (14 B, `[{"tags": {}}]`)**, **`US-HI`**, **`CA-SK`**, `AF`, `HT`,
  `MC`, `SD`, `SS`

⇒ ***!!! **THE SUBSTRATE OF A COMPULSORY EU SAFETY SYSTEM IS A PINNED REVISION OF A COMMUNITY WIKI PAGE UNDER
A SHARE-ALIKE CONTENT LICENCE, AND ITS AUTHOR SAYS SO IN THE FILE** (`N246`). **It is also, measurably, the
most carefully built thing on the plane — 242 jurisdictions, its own warnings, and an explicit empty entry
where a country has no federal default. The criticism belongs to the regulator, not the project.*** !!!***

### 🔴 The two structural defects of the layer, both found by MY OWN FAILING TESTS

1. **The jurisdiction key is not uniform.** **`BE` has no country-level entry** — Belgium exists only as
   `BE-BRU` / `BE-VLG` / `BE-WAL`, **the sole exception among the EU-27** — because Belgium devolved speed
   limits to its regions, which **disagree** (urban **30** / **50** / **50**). **A country-code lookup
   resolves to nothing in Belgium.**
2. **The road-type vocabulary is not closed.** `urban` appears in only **197 of 242** entries. **Japan carries
   two rows (`_other`, `motorway`)**; **Brazil's rows are Portuguese and country-prefixed**
   (`Brasil: Via urbana local` = **30**, plus `coletora`, `arterial`, `de trânsito rápido` and three rural
   classes) — **the finest urban taxonomy in the file, invisible to an English-keyed consumer, failing
   silently** (`N247`, `N248`).

**Both defects were discovered because two of my fourteen test cases failed.** I had asserted Japan and
Brazil would carry an `urban` default. **They do not.** ⇒ **Write the test with the expectation you believe,
then let the data correct you: that is how this layer's two real defects surfaced, and neither is visible
from a README.**

### What this layer is NOT

🔴 **It is not an ISA framework, and there isn't one.** `ISA type approval` → **0 repositories**. The
substrate produces a *number*; the system that consumes it under type approval is, in open source, three
unlicensed student projects and a config constant (`agents/top.md`, pase 32). ⚠️ **`osm-legal-default-speeds`
was read, not executed** — Kotlin/Maven; this pass ran **its dataset** against **my own** resolver
(`P556`, 14/14, exit 0) and **the library's inference engine remains unverified against mine** (`1076-G9`).

## 🛞 Added 2026-12-07 (**twenty-first pass**, pase 31) — **Layer AG: the tyre substrate**, and it is the **first layer in this KB that has to be declared ABSENT rather than described** — the plane's own standard (`UNECE R117`) returns **0 repositories**, its reference tyre (`SRTT`) returns **0**, its circularity carrier returns **0**, and the single institutional artefact across all **eight** regulated moments is a **1★ EUPL-1.2 model from a Dutch government institute**

**Layer AG is defined by a duty on ONE OBJECT at EIGHT MOMENTS, borne by FOUR DIFFERENT PARTIES.** The tyre is
the only component of a motor vehicle regulated simultaneously at **type approval** (manufacturer), at **point
of sale** (supplier and dealer), **in use** (driver and operator, twice over — pressure and tread depth), at
**re-manufacture** (the retreader) and at **end of life** (producer and importer). No other part of the
vehicle has this shape, which is why the substrate question has a different answer at each moment.

### The eight moments, measured — this is the layer

| # | Moment | Instrument | Substrate found | Licence (byte-read) |
|---|---|---|---|---|
| 1 | Rolling resistance / wet grip / noise | **UN R117** | 🔴 **NOTHING.** `UNECE R117` **0** · `SRTT standard reference test tyre` **0** | — |
| 2 | **Abrasion** (new duty) | **Reg (EU) 2024/1257** + the UN tyre-abrasion Regulation | 🟢 [rivm-syso/tyre-friction-abrasion-emission](https://github.com/rivm-syso/tyre-friction-abrasion-emission) **1★** · [sweetfamine/TireWay](https://github.com/sweetfamine/TireWay) 0★ | **EUPL-1.2** 13,829 B / `2684098cbd75` · **GPL-3.0** 35,149 B / `3972dc9744f6` |
| 3 | The label | **Reg (EU) 2020/740** | 🟢 [OdinsHat/tyre-label-generator](https://github.com/OdinsHat/tyre-label-generator) **7★** · [IliaIdakiev/eu-tyre-label-generator](https://github.com/IliaIdakiev/eu-tyre-label-generator) 6★ · [ViktorStiskala/tyre-energy-label](https://github.com/ViktorStiskala/tyre-energy-label) 3★ | **BSD-3-Clause** 1,513 B / `bfe2fa047ce3` · **MIT** 1,061 B / `3881c4d9cdf1` · **MIT** 1,073 B / `8442d2a29efc` |
| 4 | Pressure | **FMVSS 138** · EU GSR | ⚠️ [jboone/gr-tpms](https://github.com/jboone/gr-tpms) 189★ · [ra6070/BLE-TPMS](https://github.com/ra6070/BLE-TPMS) 132★ · [upiir/arduino_tpms_tire_pressure](https://github.com/upiir/arduino_tpms_tire_pressure) 140★ | **GPL-2.0** 18,026 B / `39db8f9acf03` · **MIT** 1,063 B / `ca4e93238901` · **MIT** 1,061 B / `85904faa2a34` |
| 4b | " (the plane's **ceiling**) | " | 🔴 [jboone/tpms](https://github.com/jboone/tpms) **372★, 73 forks** | 🔴 **NONE — and `archived: true` since 2020-12-02** |
| 5 | Tread depth | state law (US) · 1.6 mm (EU) | 🔴 ceiling **1★**, and `tyre tread image segmentation` **0** | 🔴 **CC BY-NC 4.0** 1,166 B / `40682457fc14` |
| 6 | Retreading | **UN R108 / R109** | 🔴 7 repos, ceiling **1★** | 🔴 **NONE on all seven** |
| 7 | End of life | EU waste law · **CONAMA 416/2009** (BR) | 🔴 **2 repos**, ceiling [Aliapur/Wiki](https://github.com/Aliapur/Wiki) **5★**, last push **2017-09-06** | 🔴 **NONE** |
| 8 | Digital Product Passport | **ESPR** | 🔴 **0 repositories** | — |

### 🥇 The three substrate facts that decide how an engagement on this layer is scoped

1. 🥇 **THE LAYER'S ONLY INSTITUTIONAL BASE IS DUTCH, AND IT SITS ON THE NEWEST DUTY (`N240`).**
   **RIVM** — the Netherlands' National Institute for Public Health and the Environment — publishes
   `tyre-friction-abrasion-emission` under **EUPL-1.2**, pushed **2026-08-31**, modelling **exactly** the
   quantity Euro 7 will limit from **2028-06-30**. It has **one star**. ⇒ **Fourth sighting of the same
   national pattern** (pase 26: RDW's CC0 register held eight of the nine non-scraper clients worldwide).
   ⚠️ **EUPL-1.2 is copyleft with a compatibility list — it is a reference implementation to read and
   re-derive against, not a base to embed in a client's proprietary stack.**
2. 🥇 **THE ONLY PERMISSIVE, REUSABLE TIER IS THE LABEL GENERATOR — AND IT IS ABOUT TO BE OBSOLETED BY THE
   COMMISSION.** Three generators, **BSD-3-Clause + MIT + MIT**, 16★ combined, all three rendering the **old**
   label. **`COM(2026) 565` of 2026-06-24 replaces Annex III, makes the QR compulsory and routes everything
   through EPREL.** ⇒ **Fork one, re-point it at the new Annex, and it is the cheapest deliverable on the
   plane (`P553`) — and the one with the shortest half-life.**
3. 🔴 **THE LAYER'S STAR CEILING IS LEGALLY UNUSABLE AND NOBODY WOULD NOTICE.** `jboone/tpms` is **372★ with
   73 forks**, it is the canonical TPMS decoder, it is **archived**, and it has **no licence file** — proved
   with **14 filenames in both cases** on `master`. GitHub's API reports `NONE`, which a dependency scanner
   reads as "no obligations". ⇒ **The most-forked artefact on this layer confers no rights whatsoever.
   73 forks is 73 parties who did not check.**

### 🔴 Declared gaps for this layer

- 🔴 **`1075-G5` — both primary registers are unreachable from this environment.** `unece.org` **and**
  `eur-lex.europa.eu` fail DNS resolution. **Article numbers for Reg (EU) 2024/1257 and the text of UN R117
  were NOT read.** Every date in this layer is secondary-sourced. **Extends `N143` from UNECE to EUR-Lex.**
- 🔴 **`1075-G2` — the abrasion limit's FORM is measured, its VALUE is not.** The limit is an **index against
  the SRTT (1.00 for normal and snow tyres, para 6.1.1)**. ⚠️ **The "0.22 → 0.12 g/km/tonne" trade-press
  figure is uncorroborated and must not be built against.** Build the structure; label the number `unmeasured`.
- 🔴 **No substrate models the tyre as an entity with a lifecycle.** Not one of the 29 inventory repos, 19 shop
  repos or 6 fleet repos has a concept of an approval, a label record, a statutory tread minimum or a
  disposal destination. ⚠️ **Established by census and description reading — the data models were not opened
  field by field. Strong inference, not a measurement** (`1075-G6`).
- 🔴 **Retreading is the oldest duty on the plane and it has no licensed artefact at all** — 7 repos, 1★
  ceiling, zero licences. **UN R108/R109 were not read** (`unece.org` unreachable).
- 🔴 **No APAC- or LATAM-origin substrate.** The one APAC-facing artefact anywhere on the layer is
  `AsahiConsultants/tpms-libre` (**MIT**, 1,083 B / `4292723c7464`, 3★), which reads **Indian JK Tyre Treel**
  sensors. **China and Japan returned nothing on this layer. Declared, not inferred.**

## 🏋️ Added 2026-12-07 (**twentieth pass**, pase 30) — **Layer AF: the heavy-vehicle mass & dimension substrate**, and it is the **first layer in this KB where the strongest base is not on the duty's own side of the duty** — the measurement half tops out at **5★ and proprietary**, while the avoidance half is **8,275★ BSD-2-Clause, 6,844★ Apache-2.0 and 6,520★ MIT**

**The duty:** a goods vehicle may not exceed the **mass** (gross, combination and per-axle) and **outer
dimensions** (height, width, length) set by statute, standard or posted sign; above them it needs a **special
permit** or must be **transhipped**. Instruments: **23 U.S.C. § 127 / 23 CFR 658** + 50 state permit regimes
(North America), **Directive 96/53/EC** as amended, revision `COM(2023) 445` still open (EMEA), **GB 1589**,
replaced by **GB 1589—2026** in force 2027-07-01 (China), **Lei 7.408/1985 + Lei 14.229/2021 + CONTRAN Res.
882** (Brazil), **National Highways Fee 4th Amendment Rules 2026** (India).

**Why the layer looks the way it does — Gate 13, the instrument gate (`N216`).** Proving the breach needs a
**legally calibrated sensor** that cannot be forked, so no open tier forms around measurement. The open tier
forms around the half of the duty that is pure computation over a public road graph: **deciding a mass and a
route that stay inside the limits**. That is why a routing engine, not a compliance tool, is the base of this layer.

### The substrate, in four tiers

| Tier | Repo | ★ | Licence (bytes / SHA-256 prefix) | Why it is here |
|---|---|---|---|---|
| **1 · Routing core (the real base)** | [`valhalla/valhalla`](https://github.com/valhalla/valhalla) | **6,520** | 🥇 **MIT** — `LICENSE.md` is a **44 B** pointer → `COPYING` **1,135 B / `8bdb14aebb00`** | 🥇 **The only engine with `axle_load` as a first-class truck-costing parameter** (16 code hits incl. `src/sif/truckcost.cc`; OSM tag `maxaxleload` ×10). Exposes `weight`, `axle_load`, `height`, `width`, `length`, `hazmat`. **This is the base. Start here.** |
| **1 · Routing core** | [`graphhopper/graphhopper`](https://github.com/graphhopper/graphhopper) | **6,844** | **Apache-2.0** — 11,359 B / `600cc67cc4cb` | Custom-model profiles over OSM; `maxaxleload` ×7. Apache-2.0 makes it the safer base where MIT-plus-pointer is a procurement problem. |
| **1 · Routing core** | [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | **8,275** | **BSD-2-Clause** — `LICENSE.TXT` **1,297 B / `df207517bc08`** | The star ceiling of the whole layer. ⚠️ **But it has no native truck profile with mass/dimension constraints** — fastest engine, wrong feature set for this plane. Listed so nobody picks it by star count. |
| **2 · Client / orchestration** | [`routingpy/routingpy`](https://github.com/routingpy/routingpy) | 351 | **Apache-2.0** — 11,357 B / `c71d239df917` | One Python client across Valhalla, GraphHopper, ORS and others. **The right place to put a regional-defaults overlay (`P545`) once, instead of per-engine.** |
| **2 · Deployment** | [`nilsnolde/docker-valhalla`](https://github.com/nilsnolde/docker-valhalla) | 318 | **MIT** (metadata; not byte-read) | Containerised Valhalla with tile building. Removes the only genuinely slow step in standing this layer up. |
| **2 · UI** | [`valhalla/web-app`](https://github.com/valhalla/web-app) | 275 | **MIT** (metadata; not byte-read) | Official Valhalla front end — gives a truck-routing demo with the constraint fields already wired, useful as an engagement artefact in week one. |
| **3 · Graph / analysis** | [`gboeing/osmnx`](https://github.com/gboeing/osmnx) | **5,922** | **MIT** (metadata; not byte-read) | Extracts and analyses OSM road graphs in Python. The tool for answering "which bridges and posted limits constrain this corridor" before any routing. |
| **3 · Load geometry** | [`hansehe/ContainerLoading`](https://github.com/hansehe/ContainerLoading) | 7 | **MIT** — 1,073 B / `34cb4111e5f4` | 3D load placement. Small but **permissive and byte-read**, and load *placement* is what determines **per-axle** distribution — the quantity the law actually limits. |
| **3 · Load geometry** | [`mahdims/3D-bin-packing`](https://github.com/mahdims/3D-bin-packing) | **70** | 🔴 **NO LICENCE** — 21 probes (`main`/`master`/`develop` × 7 filenames) | The ★ ceiling of `3d bin packing container loading` (`total=15`) and **unusable**: no licence, last push 2020-11-07. Named so the star count does not mislead. |
| **4 · The measurement half** | [`franckdura/Bwifsttar-library`](https://github.com/franckdura/Bwifsttar-library) | 5 | 🔴 **PROPRIETARY** — 289 B / `3ab61cc4dbc7`, *"Copyright IFSTTAR 2023. All rights reserved."* | **The ★ ceiling of the entire weigh-in-motion plane (`weigh-in-motion` → `total=24`) and it is closed.** Bridge-WIM from a French state institute. **This row is the layer's boundary: below it there is nothing to build on.** |

**Ten rows: seven permissive (four byte-read, three metadata-declared), two with no licence, one proprietary.**

### 🥇 The defect in the base, and it is the layer's highest-value fix

Valhalla's truck defaults, read from `src/sif/truckcost.cc` this pass, are **the United States statute**:
`kDefaultTruckAxleLoad = 9.07f` t = **20,000 lb exactly**, the single-axle maximum of 23 U.S.C. § 127;
`kDefaultTruckWeight = 21.77` t (48,000 lb); height 4.11 m (13′6″); width 2.6 m; length 21.64 m.

⇒ **A MIT engine the whole world routes trucks on defaults to a US Interstate truck.** Against EMEA's 40 t /
44 t GVW the default GVW is roughly **half the legal limit**, so it will reject lawful loads; against GB
1589—2026 and Brazil's PBT/PBTC it is simply a different regime. **Fixing this is a configuration overlay,
not a fork (`P545`), and it is the cheapest high-value deliverable this KB has identified on any plane.**

### 🔴 Declared absence in this layer, measured not assumed

- **`ASTM E1318`** (the WIM equipment performance standard) → **0 repositories** on GitHub.
- **`weigh in motion truck`** → **0**. **`superload escort route survey`** → **0**. **`bridge formula axle`** → **1**.
- **`usdot-fhwa-stol` (FHWA's own org) holds 97 repositories and none is on this plane**, and its 444★
  flagship `carma-platform` has **no licence file** (12 probes) — see `N225`.
- **No national road authority in any region publishes an open-source artefact on this plane.** Pase 27 found
  the EU publishing its own gate under Apache-2.0 and pase 28 found a national agency publishing 71 MIT
  repositories. **On this plane: zero, in all five regions.**

## 🪪 Added 2026-12-07 (**nineteenth pass**, pase 29) — **Layer AE: the operator-licensing substrate**, and it is the **first layer in this KB whose strongest base changed licence while nobody was looking** — plus the second consecutive layer whose institutional tier is **the obligee's own production code under MIT, with three stars**

**The duty:** before a firm may carry goods or passengers for hire, the **state must license the FIRM** — not the vehicle, not the driver. In the EU that is **Regulation (EC) No 1071/2009**, four cumulative conditions: *effective and stable establishment*, *good repute*, *appropriate financial standing*, *professional competence* (a qualified **transport manager**). In the United States there is no "good repute": the duty is **registration plus a continuous safety rating**. The substrate splits four ways and **only one tier is both permissive and maintained**.

### The substrate, in four tiers

**Tier 1 — the obligee's own stack (UK only, MIT, and almost unstarred).** [`dvsa/vol-app`](https://github.com/dvsa/vol-app) — *"Vehicle Operator Licence (VOL) application"* — **MIT, 1,090 B / `d45268efc3e9`**, **~215 MB (219,893 KB)** of **PHP**, pushed **2026-12-06**, **3★ / 2 forks**. This is the live application through which operators apply for and maintain a UK licence, published by the licensing authority itself. ⇒ **Second consecutive layer (after pase 28's `Layer AD`) where the institutional tier is the obligee's own production code under a permissive licence and nobody has starred it.** **That is now a PATTERN in this KB, not an anomaly: when a state does publish, it publishes properly and silently.**

**Tier 2 — the agent-native compliance layer (North America, Apache-2.0 canonical, and it is the layer's most reusable asset).** [`x3allamerican/skills`](https://github.com/x3allamerican/skills) — **Apache-2.0, 11,357 B / `c71d239df917`, byte-and-hash CANONICAL**; 803 KB; `v1.0.0`; **100 `SKILL.md` files across 12 tiers**; **5★**. Includes `operating-authority-and-registration` (read in full: **5,507 B** — USDOT via URS, MC/MX/FF at $300, BOC-3, MCS-90, BMC-91/91X at $750K–$5M), `dot-audit-readiness`, `csa-bsi-scoring`, `new-entrant-safety-audit-prep`, `fmcsa-portal-navigation`. ⚠️ **It is prose for an agent, not a library** — there is no API, no schema and no test suite. That is also why it composes with anything.

**Tier 3 — the register-access layer, and it is a field of scrapers (North America + LATAM).** Permissive and real but **stale**: [`arthurtyukayev/python-safer`](https://github.com/arthurtyukayev/python-safer) (**MIT, 1,063 B / `cadc7ad1a941`**, 36★, 2025-01-04) · [`brandenco/safer`](https://github.com/brandenco/safer) and [`brandenco/qcmobile`](https://github.com/brandenco/qcmobile) (**Apache-2.0, 11,343 B / `285d0076a1f7`** — a third Apache body) · [`williamhaley/dot-safer-fmcsa-api`](https://github.com/williamhaley/dot-safer-fmcsa-api) (**ISC, 724 B / `e2af7e79a1d2`**, 21★, **2018**) · [`mithereal/ex_fmcsa`](https://github.com/mithereal/ex_fmcsa) (**MIT, 1,068 B / `211fa2e16013`**). On the LATAM side: [`stoix-dev/antt-webservices-postman`](https://github.com/stoix-dev/antt-webservices-postman) (**MIT, 1,079 B / `908e8a10ab15`**, © 2026 Facilisys LTDA, **2026-09-13**) — ANTT's **CIOT**, **RNTRC** and open-data webservices as a runnable collection. ⇒ **Build on the Postman collection and `python-safer`; treat the 2018–2022 wrappers as documentation of an endpoint, not as a dependency.**

**Tier 4 — the TMS base, and it is the layer's trap and its opportunity at once.** [`emoss08/Trenova`](https://github.com/emoss08/Trenova) — **199★**, pushed **2026-12-03**, *"AI-driven asset based Transportation Management System"*. GitHub: `NOASSERTION`. Byte-read: **BSL 1.1, 4,454 B / `145bf5f13a94`**, `Change Date` **2026-11-16**, Change License **GPL v2 or later**. **The date passed 21 days before this pass, so `main` as read on 2026-12-07 is GPL-2.0-or-later.** ⇒ 🥇 **The strongest functional base on this layer became usable three weeks ago by the passage of time — and it is COPYLEFT, so it cannot sit inside a proprietary client deliverable.** ⚠️ Per-version Change Dates **not established** (`LICENSE` absent at four probed tags).

### 🔴 The hole in the layer, and it is the register itself

**`ERRU` — the European Registers of Road Transport Undertakings, interconnecting every Member State's register of licence holders and transport managers, carrying the penalty-point/risk rating that can cost an operator its licence — returns `total_count` 0.** Two independent queries, zero repositories. Six invented negative controls, **6 of 6 dead**. ⇒ **There is no open client, schema, mock or test fixture for the register that decides whether a European haulier may trade. It is the largest single hole this file has recorded at the register tier, and it sits beside a PUBLISHED, COMPUTABLE formula (Implementing Reg (EU) 2022/695, Annex) that nobody has implemented in the open.**

### What to build on, in order

1. **`x3allamerican/skills`** — Apache-2.0, canonical, agent-native, and the only thing here that is *about the duty* rather than *about a website*. **Fork it, keep the Apache notice, extend it to EMEA.** Its 100 skills are US-only.
2. **`dvsa/vol-app`** — MIT, and the only public example on Earth of what an operator-licensing system actually contains. **Read it as the domain model; do not deploy 215 MB of PHP.**
3. **`stoix-dev/antt-webservices-postman`** — MIT, current, and the cheapest route to a working LATAM integration.
4. **`emoss08/Trenova`** — only where the deliverable can be GPL, and only after re-reading its `LICENSE` on the day you commit.

### ⛔ Do not build on

- `AurocaAmaFarofa/Automacao-Antt`, `loadpartner/fmcsa-safer-api-php`, `Yibooo/black-number-app` — **no licence, each absence proved by probe** (18, 18 and 18 respectively). The Japanese one is squarely on-plane and still unusable.
- `duduluiss/geologistica-qgis` — **GPL stub whose header says v3 and whose grant says v2-or-later**, and which does not ship the licence body at all (750 B). Copyleft and ambiguous: a lawyer's question, not an engineer's.
- `emic/fmcsadmin` — **not on this plane.** Claris FileMaker Server admin CLI; substring collision.

## 🎓 Added 2026-12-06 (**eighteenth pass**, pase 28) — **Layer AD: the driver-testing substrate**, and it is the **second layer in this KB whose institutional tier is the obligee's own production code** — but unlike pase 27's EU gate, this one is **a single national agency publishing 71 MIT repositories that almost nobody has starred**

**The layer answers:** what can a studio build on when the duty is *"this person has been trained and tested, by someone authorised, and the record must survive challenge"*?

### The substrate, in four tiers

**Tier 1 — the obligee's own stack (EMEA/UK only, and it is MIT).** `org:dvsa` holds **258 repositories**; of the first 100 returned by the API, **71 are MIT**, 4 `NOASSERTION`, 1 LGPL-3.0. The **MES/DES family is 19 repositories, 17 of them MIT**, and eleven were pushed in the six days before this pass: [des-mobile-app](https://github.com/dvsa/des-mobile-app) (**MIT**, 1,090 B `d45268efc3e9`, 10★, 2026-12-04, **2,700 files cloned and read**, ~370 live branches, releases to 4.41.0), [mes-result-service](https://github.com/dvsa/mes-result-service) (**MIT**, 1,090 B `ee6178b38f65`), [mes-result-processing-service](https://github.com/dvsa/mes-result-processing-service), [mes-mi-export-service](https://github.com/dvsa/mes-mi-export-service) (the mapping into **RSIS** and **TARS**), [mes-journal-service](https://github.com/dvsa/mes-journal-service), [mes-driver-service](https://github.com/dvsa/mes-driver-service) (**MIT**, 1,090 B `a6d72c38ce28`), [mes-delegated-booking-service](https://github.com/dvsa/mes-delegated-booking-service), plus documents, configuration, logs, reference-data, data-migration, data-poller and user services, a common package and a starter template. Adjacent and pushed on the morning of this pass: [vol-app](https://github.com/dvsa/vol-app) (**MIT**, 1,090 B `d45268efc3e9`, operator licensing).

**Tier 2 — the data model (Global, and it is the layer's most reusable asset).** `@dvsa/mes-test-schema` **3.56.0**, read from the npm tarball: **234,985 B, 113 files, 144 published versions**, **28 statutory test categories** with a JSON Schema and TypeScript types each — `B`, `BE`, `C`, `C1`, `C1E`, `C1EM`, `C1M`, `CE`, `CEM`, `CM`, `D`, `D1`, `D1E`, `D1EM`, `D1M`, `DE`, `DEM`, `DM`, `AM1`, `AM2`, `F`, `G`, `H`, `K`, `CPC`, `ADI2`, `ADI3`, `common`. Shared core: **8,467 B / 11 definitions**. Category `B`: **53,862 B / 59 definitions**, including `eyesightTest`, `identification`, `trueLikeness`, **`D255`**, `ETA`/`ETAPhysicalType`, `code78Present`, `dualControls`, `controlledStop`, `independentDriving`, `manoeuvres`, `drivingFaults`/`seriousFaults`/`dangerousFaults`, `ipadIssue`. 🔴 **Ships no `LICENSE` file; the declared source repo [dvsa/mes-api-definitions](https://github.com/dvsa/mes-api-definitions) is not public.** **Vendor the tarball and hash it.**

**Tier 3 — national question banks as open data (EMEA and LATAM and one APAC).** [slaviboy/bulgarian-driving-exam-database](https://github.com/slaviboy/bulgarian-driving-exam-database) (**MIT 1,519 B** `ebaa14ce8341` — **MIT plus a 451 B carve-out**, with a `DATA_NOTICE.md` that is the layer's best legal artefact), [tsoukalasdennis/greek-kok-dataset](https://github.com/tsoukalasdennis/greek-kok-dataset) (**MIT** 1,073 B `b2737ac9e7b0`), [astrapi69/alc-traffic-knowledge](https://github.com/astrapi69/alc-traffic-knowledge) (**MIT** 1,072 B `ef804bd36b67`), [txsoft-opensource/simulador-detran-mg](https://github.com/txsoft-opensource/simulador-detran-mg) (**MIT** 1,077 B `35ff96a69d25`), [ViniciusDeep/Simulado-Detran](https://github.com/ViniciusDeep/Simulado-Detran) (**MIT** 1,075 B `7c8f9182bb1e`), [donmerendolo/anki-carnet-conducir](https://github.com/donmerendolo/anki-carnet-conducir) (**GPL-3.0** 34,916 B, 41★ — the tier's star leader), [celiarozalenm/taiwan-driving-test-dataset](https://github.com/celiarozalenm/taiwan-driving-test-dataset) (🔴 **740 B CC-BY summary over the agency's material**), [Roundeprigous/simulado-cnh](https://github.com/Roundeprigous/simulado-cnh) and [SkylineStudio12/Thai-Driving-Licence](https://github.com/SkylineStudio12/Thai-Driving-Licence) (🔴 **no licence, absence proven 10/10**). ⚠️ **The licence in this tier governs the code and not the questions — five of eight do not say so** (`N190`).

**Tier 4 — the candidate's queue tier, which is where the stars are and which is now partly unlawful.** [clarkdave/DSACancellationChecker](https://github.com/clarkdave/DSACancellationChecker) (**61★, no licence, proven**), [sbmkvp/rta_booking_information](https://github.com/sbmkvp/rta_booking_information) (**40★ GPL-3.0** 35,149 B `3972dc9744f6`, NSW), [jack828/dvsa-driving-test-cancellation-finder](https://github.com/jack828/dvsa-driving-test-cancellation-finder) (**MIT** 1,069 B `b6cc94ac1018`), and the learner-logbook pair [nchpmn/logbook](https://github.com/nchpmn/logbook) / [liamzebedee/logbookgen](https://github.com/liamzebedee/logbookgen) (**both unlicensed; the second generates fakes**).

### 🔬 Licence-byte register, extended — and one result changes the method for the whole fleet
🔴 **`N188`: five DVSA files at exactly 1,090 B with three distinct sha256, differing only in the copyright year (2018 / 2020 / 2022). A byte count classifies; only the hash identifies. Record both.** 🥇 **`N189`: the 1,519 B excursion above the MIT band is a 451 B scope clause, i.e. the count detected a legal distinction — read every excursion.** 🟢 Positive controls reproduce exactly: `rust-lang/rust` **1,068 B** `b71bd43a069c`, `apache/.github` **11,357 B** `c71d239df917`. 🟡 GPL-3.0 at **35,149 B** and **34,916 B** — a two-variant population, not averaged.

### 🔴 Declared gaps for this layer
- **The register tiers do not exist as substrate anywhere**: `ELDT entry level driver training` **0**, `training provider registry FMCSA` **0**, `driving instructor accreditation registry` **0**, `test centre booking API government` **0**, `driver training LMS compliance` **0**, `RTO driving licence India test` **0**.
- **No other national licensing authority was found publishing anything.** The UK tier is a sample of one, and whether DVSA is unique or merely the only one discoverable in English **was not established**.
- **No test was executed**; the 2,700 files and the 113-file tarball were read statically (`1066-G7`).
- **The 82 `自主学车` repositories were counted and never attributed** (`1066-G5`); **Japan and Korea were not reached** (`1066-G6`).

## ☣️ Added 2026-12-06 (**seventeenth pass**, pase 27) — **Layer AC: the dangerous-goods document substrate**, and it is the **first layer in this KB where the CODE is institutional-grade and permissive while the DATA it operates on does not exist in open form anywhere on Earth**

**What the layer has to do:** carry a legally sufficient description of a hazardous load — UN number, proper shipping name, class, packing group, quantity, packaging, segregation, tunnel restriction — from shipper to carrier to driver to the authority that stops the vehicle. **Measured across six jurisdictions in four regions, the code exists and is Apache-2.0; the dangerous goods list it must be filled from has no open publication at all.**

Verification method: `git ls-remote --heads` **before** any content probe (**21 LIVE, 1 negative control DEAD**, and the probe used each repo's **real** default branch — `master` for three of them); licences **byte-read** over **10 filename variants** with `sha256`; **two canonical positive controls in the same loop** (1,068 B and 11,357 B, both reproducing the fleet constants); **four repositories cloned and read**; one 1.3 MB XSD parsed.

### The substrate, in four tiers

| Tier | Repo | Licence (byte-read) | ★ | Pushed | What it really is |
|---|---|---|---|---|---|
| **Network / gate — EMEA** | [EFTI4EU/reference-implementation](https://github.com/EFTI4EU/reference-implementation) | **Apache-2.0**, 11,357 B, `c71d239df917` | 16 | 2026-11-26 | 🥇 **The base to build on, and it is built by the obligees themselves.** Cloned: **626 files**, modules for gate core, registry of identifiers, eDelivery AP connector, WS plugin, **platform-and-gate simulator** and test support; `schema/`, `deploy/local/` with Domibus, Postman collections. **40 live branches.** ⚠️ **Not production-ready by its own declaration, and its OpenID auth model is explicitly "very limited"** |
| **Network / schema — EMEA** | [EFTI4EU/efti-data-tools](https://github.com/EFTI4EU/efti-data-tools) | **Apache-2.0**, 11,357 B, `c71d239df917` | 3 | 2025-05-28 | 🟢 Subset filtering and conformant random XML generation. **The only tool anywhere that addresses the 184-subset problem** |
| **Network / discovery — EMEA** | [Rig14/eDelivery-SMP-SML](https://github.com/Rig14/eDelivery-SMP-SML) | **MIT**, 1,069 B, `73f64abd4ac4` | 4 | 2026-05-24 | 🟢 Worked example of eDelivery SMP/SML dynamic discovery **in the eFTI context**. Small, permissive, current — the piece everyone gets wrong |
| **Roadside / telematics — EMEA** | [dgtina/tp1](https://github.com/dgtina/tp1) | 🔴 **NO LICENCE** (proven, `master`, 10/10 404) | 3 | 2026-12-03 | 🔴 **DATEX II Schema 3 `dangerousGoodsTransport`, three WSDLs, nine operations.** This is the authority-side query — and it is legally unusable |
| **Document standard — Global** | [NCB-Hazcheck/opendgd](https://github.com/NCB-Hazcheck/opendgd) | 🔵 **CC-BY-4.0 AND Apache-2.0**, 1,503 B, `a3fa44800fea` (API: `NOASSERTION`) | 2 | 2026-09-17 | 🥇 **The cleanest licensing on the plane and the API hides it.** Spec/schema/OpenAPI/docs under CC BY 4.0; reference code, examples and conformance suite under Apache-2.0; trademarks explicitly reserved; `SPDX-License-Identifier: CC-BY-4.0 AND Apache-2.0` declared **in the file** |
| **Regulatory logic — Global** | [ClarenceCheang/dangerous-goods-api](https://github.com/ClarenceCheang/dangerous-goods-api) | **MIT**, 1,080 B, `70db3fa9f7bf` | 0 | 2026-11-26 | 🥇 **The only open artefact that computes an ADR answer** (packing instructions, 1.1.3.6 points, IBC inspection clocks). 🔴 **Cloned: 6 files — the grant covers the wrapper, the brain is hosted** |
| **Integration — Global** | [SoapyRED/n8n-nodes-freightutils](https://github.com/SoapyRED/n8n-nodes-freightutils) · [SoapyRED/make-freightutils](https://github.com/SoapyRED/make-freightutils) | **MIT**, 1,087 B, `62103725b7e4` (identical bytes) | 1 · 1 | 2026-11-06 | 🟢 Low-code reach into ADR lookups |
| **Carrier API client — EMEA** | [very-code-com/cargoboard-php](https://github.com/very-code-com/cargoboard-php) | **Apache-2.0**, **11,358 B**, `c95bae1d1ce0` | 0 | 2026-08-21 | 🟢 Permissive client for a commercial carrier's ADR-aware API |
| **Perception — Global** | [mrl-amrl/HAZMAT13](https://github.com/mrl-amrl/HAZMAT13) | **MIT**, 1,096 B, `972ffd60408c` | 14 | 2021-07-12 | 🟢 **13-class placard dataset, and the permissive star leader of the plane.** Dormant but reusable — a placard's design does not drift |
| **Outcome data — North America** | [data-liberation-project/phmsa-hazmat-incident-reports](https://github.com/data-liberation-project/phmsa-hazmat-incident-reports) | 🔴 **NO LICENCE** (proven, `main`, 10/10 404) | 12 | 2025-07-26 | 🟢 **Decades of PHMSA 5800.1 incident reports — the only open record of what actually fails.** Read it; do not redistribute it |
| **Reference data — Global** | [datasets/IMO-IMDG-Codes](https://github.com/datasets/IMO-IMDG-Codes) | 🔴 **NO LICENCE** (proven, `main`, 10/10 404) | 12 | 2026-07-27 | 🔴 **An unlicensed republication of the IMO's own IMDG Codes.** The underlying publication is a copyrighted IMO work; the repository adds no grant. **Do not build on this** |
| **Reference data — EMEA** | [kociembadamian/dangerous-goods-rest-api](https://github.com/kociembadamian/dangerous-goods-rest-api) | 🔴 **NO LICENCE** (proven, `main`, 10/10 404) | 0 | 2026-09-01 | 🔴 *"programmatic access to the full dangerous-goods database"* — **the closest thing to the asset the layer needs, and it carries no grant at all** |

**Twelve real rows.** Every slug `ls-remote`-resolved, every licence byte-read or proven absent on the branch `ls-remote` actually returned.

### 🔴 What the layer is MISSING, named precisely, because a named hole is worth more than a count

- 🔴 **THE DANGEROUS GOODS LIST ITSELF DOES NOT EXIST AS OPEN DATA.** Six independent queries at **`total_count` 0**: `ADR Table A dangerous goods`, `UN dangerous goods list dataset`, `UNECE dangerous goods`, `UN numbers dataset chemical`, `hazmat table 172.101`, `dangerous goods database open data`. **And all three partial routes are blocked by a licence defect, not by absence of effort:** the IMO codes are republished with no grant over a copyrighted original; the "full ADR database" API has no licence; the one computing artefact holds its 157-entry table on a vendor host outside the MIT grant. ==> **Every engagement on this plane begins by acquiring or licensing the list. Budget it as a line item, not an afternoon** (`N177`, `P532`).
- 🔴 **No open DGSA artefact.** `DGSA dangerous goods safety adviser` → **0**, against a safety adviser every undertaking in every ADR contracting party must appoint.
- 🔴 **No open driver-training artefact.** `dangerous goods driver training` → **1**, 0★, dormant since 2021, against a mandatory ADR certificate.
- 🔴 **No tunnel-restriction or Kemler-code artefact.** Both **0**. These are the two codes painted on the vehicle.
- 🔴 **No UN 3480/3481 lithium-battery transport artefact** — **0** on two queries — on a plane where **ADR 2027 adds battery provisions** and **PHMSA's HM-215R proposes extending the 30% state-of-charge limit**. ==> **The automotive industry's own dangerous good has nil open supply, three weeks before the EMEA rules change.**
- ⚠️ **Not a substrate, and this KB will not pretend otherwise:** `HAZMAT13` and `DeepHAZMAT` read the *outside* of the vehicle. They cannot tell you what the document says.

### 🧭 Why this layer looks the way it does, and it is a refinement of `N157` rather than a repeat

Pase 26 established **Gate 9**: supply tracks whether a third party may address the channel by machine. **This plane adds the complementary variable, and the two together explain all four regions** (`N170`, **Gate 10 — the addressee gate**): **supply tracks what the duty's output IS.**

- The duty's output is a **document exchanged between private parties** → **EMEA**, and you get 626 files of Apache-2.0 built by **26 member states**, because the parties must interoperate with *each other*, not with the state. **State permission is not the binding constraint when the obligation is mutual.**
- The duty's output is a **rulebook a human must obey** → **North America**, and you get datasets and a FOIA archive, because there is no exchange to implement.
- The duty's output is a **permission to move** → **China**, and you get **nothing**, because the state is the only counterparty.
- The duty's output is an **inspection event** → **Brazil**, and you get the **inspector's checklist**, because the enforcement manual is the only published spec.

==> **Before scoping Layer AC, answer one question: is the thing the law produces a document, a rule, a permission or an inspection? That answer, and not the region, predicts whether an open base exists** (`P534`).

## 🛡️ Added 2026-12-05 (**sixteenth pass**, pase 26) — **Layer AB: the compulsory-insurance verification substrate**, and it is the first layer in this KB with **no substrate at all at the layer the duty names** — the state register has no open client anywhere on Earth, and the only permissive base is the **insurer's** policy system

**What the layer has to do:** answer *"is this vehicle insured right now?"* to a party that is not the policyholder. **Measured across eight jurisdictions in five regions, the open substrate for that answer does not exist.** What *does* exist sits on either side of it: the insurer's policy book below, and the owner's document wallet above.

Verification method: existence by `git ls-remote` (**11 LIVE, 1 negative control DEAD**), licences **byte-read** from `raw.githubusercontent.com` with `sha256`, two repositories **cloned and file-counted**, one OpenAPI document **parsed**.

### The substrate, in three tiers

| Tier | Repo | Licence (byte-read) | ★ | Pushed | What it really is |
|---|---|---|---|---|---|
| **Insurer side — policy book** | [kishorjakkula/LatticePolicy](https://github.com/kishorjakkula/LatticePolicy) | **Apache-2.0**, 11,358 B, `cfc7749b96f6` | 13 | 2026-12-01 | 🟢 **The only permissive P&C policy underwriting + multi-tenant policy administration framework found.** Active four days before this pass. **This is the base to build on, and it is on the wrong side of the question** |
| **Register side — spec** | [placapi/placapi-openapi](https://github.com/placapi/placapi-openapi) | **CC0-1.0**, 7,048 B, `a2010f343487` — ⚠️ **scoped by `LICENSE.es`** | 0 | 2026-11-30 | 🥇 **Cloned: 5 files. `openapi.json` is OpenAPI 3.1.0, 85 paths / 85 operations, all `POST`**, covering RUNT, SIMIT, SOAT, tecnomecánica, FASECOLDA, pico y placa, licences, RUES, SISBEN, RUAF. **The richest machine-readable description of a LATAM vehicle register in existence — and it describes a PAID service** |
| **Register side — client** | [placapi/placapi-node](https://github.com/placapi/placapi-node) | **MIT**, 1,064 B, `505110881c19` | 0 | 2026-09-08 | 🟢 Node client for the above |
| **Register side — document renderer** | [jeyson-pereira/Kfshe.Soat.Certificados](https://github.com/jeyson-pereira/Kfshe.Soat.Certificados) | **MIT**, 1,071 B, `fade366a48c1` | 1 | 2026-06-01 | 🔴 **Cloned: 35 files, .NET 6, hexagonal, iText 9.5.0.** `PolizasRepository` / `VehiculosRepository` / `PropietariosRepository` / `CoberturasRepository` exist **and are backed by `DataMockHelper.cs` + `DatosColombiaHelper.cs`.** Ships `plantillaSoat.pdf`. **It renders the certificate and mocks the register** |
| **Owner side — wallet** | [SAM0-0/AUTO-TRACK](https://github.com/SAM0-0/AUTO-TRACK) | **MIT**, 1,063 B, `c6de92884144` | 3 | 2026-09-26 | 🟢 Vehicle record and document/insurance expiry tracking. **Lowers this KB's measured MIT floor to 1,063 B** |
| **Owner side — ledger** | [Priyanshuchaudhary-hub/vahan-ledger](https://github.com/Priyanshuchaudhary-hub/vahan-ledger) | **Apache-2.0**, 11,357 B, `c71d239df917` | 1 | 2025-10-24 | ⚠️ India-shaped, dormant 14 months |
| **Checker side — the whole global tier** | [piscesfunny/askmid-scraper](https://github.com/piscesfunny/askmid-scraper) | 🔴 **NO LICENCE FILE** on `main` or `master` | 0 | 2022-01-10 | 🔴 **The entire purpose-built checker tier on Earth is one unlicensed scraper of a consumer web form, dormant since 2022** |

**Seven real rows. There is no eighth** — and the KB's minimum of five is met honestly, with the shape of the shortfall stated rather than padded.

### 🔴 What the layer is MISSING, named precisely, because a named hole is worth more than a count

- 🔴 **No open client for ANY statutory motor-insurance register exists anywhere** — not the UK MID, not NMVTIS, not the Nigerian NIID, not RUNT, not 交管12123, not 自賠責.
- 🔴 **No open implementation of the IICMVA Model User Guide**, although several US states oblige **every insurer** to host a conforming web service. `IICMVA` → **`total_count` 0**. **This is the largest statutory-mandate-to-zero-supply gap on the plane**, and it is bigger than it looks: the mandate falls on hundreds of carriers individually, not on one agency.
- 🔴 **No open e-IMIC / Green Card artefact.** `green card insurance bureau vehicle` → **0**, while the Council of Bureaux has had **PDF Green Cards in force since 2025-01-01** and lists **e-IMIC digitalisation** as a live workstream with *"work started on Section II, other sections to follow in 2026"* (report to the UNECE Working Party on Road Transport, October 2025).
- 🔴 **No open USSD gateway for NIID.**
- ⚠️ **Not a substrate, and this KB will not pretend otherwise:** `LatticePolicy` is a policy system. It can hold the policy that answers the question; it cannot answer it to a third party.

### 🧭 Why this layer is empty, and it is not for want of effort

`N157`: the open substrate exists **only** where a third party is permitted to address the channel by machine. Of the eight jurisdictions measured, **exactly one — the Netherlands, held from pase 25 — grants that**, and it holds **eight of the plane's nine non-scraper clients worldwide.** ==> **Building Layer AB is not a coding problem. The first deliverable in any engagement here is the question "may we call it, and under what instrument?"** — and in the United States the honest answer is that **there is no centre to call**, because the register is federated across the carriers (`N159`).

## 🔁 Added 2026-12-04 (**fourteenth pass**, pase 24) — **Layer Z: the recall / vehicle-identity substrate**, and it is the **first layer in this KB where the base is strong, permissive, well-starred — and pointed at the wrong half of the problem**

**Window:** 2026-12-04 ~21:50Z. Every URL below resolved with `git ls-remote --symref HEAD`; every licence
**byte-read** from `raw.githubusercontent.com` (HTTP 200) at the resolved branch; stars/pushes from
`gh api -X GET search/repositories`. An invented slug returned **DEAD** (negative control). **Five of the
thirteen repositories probed this pass default to `master`, and three more to `trunk`, `20.0` and
`develop`** — a probe pinned to `main` would have produced eight false 404s. See **N140**.

### Z1 — The VIN / vehicle-identity base: this is the real foundation, and it is genuinely good

A recall is useless until you can turn 17 characters into a make/model/year/plant. That layer is mature,
permissive and maintained — unlike the recall layer sitting on top of it.

| Repo | ★ | Licence (bytes, sha256-12) | Push | Branch | Note |
|---|--:|---|---|---|---|
| [cardog-ai/corgi](https://github.com/cardog-ai/corgi) | **333** | ✅ **ISC** (743 B, `039f667487a3`) | 2026-04-25 | `master` | TypeScript VIN decode + validation with a **bundled offline database** — no network, no rate limit. The strongest base in this layer. ISC is permissive and Globant-safe |
| [idlesign/vininfo](https://github.com/idlesign/vininfo) | **154** | ✅ **BSD-3-Clause** (1,500 B, `4495c13ae2f8`) | 2026-11-15 | `master` | Python. Extracts WMI, region, year, plant and manufacturer from a VIN. Maintained three weeks before this pass |
| [sunrise-php/vin](https://github.com/sunrise-php/vin) | **88** | ✅ **MIT** (1,071 B, `2929c96ad95b`) | **2026-12-04** | `master` | PHP VIN decoder built to **ISO-3779**. **Pushed the day of this pass.** The only repo in the layer written against the named standard rather than against a vendor API |
| [opencars/vin-decoder-api](https://github.com/opencars/vin-decoder-api) | **44** | ✅ **MIT** (1,065 B, `0f33611bb7cb`) | 2026-11-30 | `master` | VIN decoding as a deployable HTTP service. The piece you actually put behind an agent |
| [ShaggyTech/nhtsa-api-wrapper](https://github.com/ShaggyTech/nhtsa-api-wrapper) | **40** | ✅ **MIT** (1,090 B, `b29ee688000f`, at **`LICENSE.txt`**) | 2026-02-24 | `main` | JS client for the **nhtsa.dot.gov vPIC** API. Note the filename: a probe that only tries `LICENSE` misses this grant |
| [adaptant-labs/vin-decoder-dart](https://github.com/adaptant-labs/vin-decoder-dart) | **37** | ✅ **Apache-2.0, canonical** (11,358 B, `cfc7749b96f6`; normalised **9,129 B / `59d8f0ba87ad`**) | 2024-06-09 | `master` | Dart/Flutter VIN decode, validate **and generate**. Stale by two years but the only mobile-native option, and the only generator |
| [Wal33D/nhtsa-vin-decoder](https://github.com/Wal33D/nhtsa-vin-decoder) | **25** | ✅ **MIT** (1,063 B, `e3d3e033267f`) | 2025-10-23 | `main` | vPIC wrapper with an **offline WMI fallback** — degrades instead of failing when the government API is down |

**Why this matters more than it looks.** Layer Z's identity half has **721★** across seven permissive
repos. Its *recall* half — nine MCP servers plus three REST wrappers — has **under 10★** between them.
The substrate is sound; what is missing is anything that acts on it.

### Z2 — The recall-register readers (carried forward from pase 18 and **re-measured**, not re-copied)

The eighth pass (2026-11-30) logged this tier as "all MIT, all unproven". Seven days later, measured again:

| Repo | ★ then → now | Licence (bytes, sha256-12) | Push | Branch |
|---|---|---|---|---|
| [CrispPointStudio/nhtsa-recalls-api](https://github.com/CrispPointStudio/nhtsa-recalls-api) | 0 → **0** | ✅ **MIT** (1,079 B, `a6b958327925`) | 2026-10-13 | `main` |
| [suncal/recall-radar](https://github.com/suncal/recall-radar) | 0 → **0** | ✅ **MIT** (1,078 B, `a88fbc372502`) | 2026-10-07 | `main` |
| [theluckystrike/nhtsa-vehicle-recalls-vin-mcp](https://github.com/theluckystrike/nhtsa-vehicle-recalls-vin-mcp) | 0 → **0** | ✅ **MIT** (1,071 B, `e98e0516b5f7`) | **2026-12-01** | `main` |
| [thartmannsgruber-ai/eu-product-safety-engine](https://github.com/thartmannsgruber-ai/eu-product-safety-engine) | 0 → **0** | ✅ **MIT** (1,079 B, `063f71c301fc`) | 2026-11-24 | `main` |

**Four of four still at zero, and one of them was pushed three days before this pass.** The tier is
*maintained* and *unadopted* — those are different things, and a KB that only records licences cannot tell
them apart. **N136.**

⚠️ **`recall-radar` is a three-way name collision**, the second such case this KB has logged after
`OpenOBD`: [suncal/recall-radar](https://github.com/suncal/recall-radar) (**MIT**, ★0),
[michaelcolenso/recall-radar](https://github.com/michaelcolenso/recall-radar) (**no licence file** —
probed, 404 on all eight filename variants, ★2, pushed 2026-11-30) and
`sm-coding-projects/recall-radar` (**no licence file**, ★0, 2026-07-31). **Two of the three cannot be
used at all.** A row that says only "recall-radar" is not a finding — pin owner *and* commit. **N142.**

### 🔴 Layer Z declared gaps — searched, measured, recorded rather than padded

1. **No Part 573 *producer*, anywhere.** Every repo in this layer reads published recall data. **None
   files a defect report, none implements the §573.7 eight-quarter status-report cycle, none computes a
   completion rate.** The regulated artefact has open consumers and no open producer.
2. **LATAM: measured zero.** `recall chassi veiculo in:name,description` → **TOTAL=0**. Brazil's duty is
   the strongest on this plane and its open supply does not exist.
3. **China: no live supply.** `召回 汽车` → **3** repos; two are RAG/retrieval projects (召回 is the Chinese
   ML term for *recall* in the retrieval sense), the third is an unlicensed 2018 NHTSA dataset.
4. **EMEA: one ★0 repo** is the whole purpose-built permissive supply. The EU **Safety Gate** feed has no
   maintained client in this layer, and no repo at all implements the roadworthiness recall-repair check
   that the 2026-12-02 provisional agreement introduced.
5. **No open NMVTIS / title-brand implementation found**, so the US *history* register (as distinct from
   the *recall* register) is unmeasured, not absent. `NMVTIS` was 0 in the control grep and remains
   unsearched beyond a single query. **Named as the next step on this plane.**
6. **Korea and India recall registers not searched** in their own languages this pass. Japanese and
   Chinese legs were run; Korean and Hindi were not. An informed gap, not coverage.

## 🪪 Added 2026-12-04 (**thirteenth pass**, pase 23) — **Layer Y: the driving-licence credential substrate**, where **the ISO working group that writes the standard publishes its working drafts on GitHub with no licence, and a 303★ production library builds its zero-knowledge module against them**

### ★★★ The upstream is the standards committee itself, and 4 of its 5 repos carry no licence

`ISOWG10` on GitHub is **ISO/IEC JTC 1/SC 17/WG 10** — the working group that standardised motor-vehicle
driver licences. Its own README states the purpose: to "allow the public to see the most current working
papers on ISO 18013-5 and ISO 18013-7 as it is aware the global community is now implementing products that
are used for significant identity and credential verification processes."

The same README states the constraint, and it is a policy, not an oversight: **"Commentary and identifying
issues will not be switched on in the GitHub to comply with ISO requirements."** Issues are **disabled by
design**. It is a one-way publication channel.

| Repo | ★ | Licence | Pushed | What it holds |
|---|---|---|---|---|
| [ISOWG10/ISO-18013](https://github.com/ISOWG10/ISO-18013) | 55 | ⛔ **no licence file** (6 filename probes, all 404) | 2025-12-24 | The current working papers for **18013-5 and 18013-7**, including the Second Edition draft. |
| [ISOWG10/18013-3](https://github.com/ISOWG10/18013-3) | 0 | ⛔ no licence | 2025-03-05 | Part 3 — access control, authentication, integrity validation. |
| [ISOWG10/18013-2](https://github.com/ISOWG10/18013-2) | 0 | ⛔ no licence | 2025-03-05 | Part 2 — machine-readable technologies. |
| [ISOWG10/reports](https://github.com/ISOWG10/reports) | 0 | ✅ MIT | 2025-12-01 | Meeting reports — **the only licensed repo in the whole working group's org.** |

**And the unlicensed draft is load-bearing, which is the part that matters.** `multipaz`'s
`multipaz-longfellow` module bundles Google Longfellow-ZK and implements zero-knowledge proofs
"according to latest available **ISO/IEC 18013-5 Second Edition draft**" — linking to
`github.com/ISOWG10/ISO-18013`. So a 303★ Apache-2.0 library in production shipping has a module whose
normative reference is **an unlicensed GitHub repo with issues switched off**. Read in the tree, not inferred
from a market report.

**This refines the 12th pass's gate 5 instead of merely repeating it.** The toll plane found the barrier *was*
the specification's copyright. Here the structure is **split-level**: the ratified ISO text is paid
(`ISO/IEC 18013-5`, and TS 18013-6:2025 test methods are a priced document), **while the working draft is
free, public and unlicensed** — and the regional profile on top (AAMVA's guidelines) is a **free PDF**.
Paid base, free draft, free profile. A plane can be paywalled and open at the same time, at different levels.

### Three standards bodies in this plane publish normative material without a software licence

| Repo | ★ | Licence | Pushed | Body |
|---|---|---|---|---|
| [openid/OpenID4VC-HAIP](https://github.com/openid/OpenID4VC-HAIP) | 59 | ⛔ no licence | 2026-09-24 | OpenID Foundation — High Assurance Interoperability Profile for OID4VP/OID4VCI. |
| [openid/dchp](https://github.com/openid/dchp) | 19 | ⛔ no licence | 2026-11-26 | OpenID Foundation — Digital Credentials Harmonized Presentation WG. |

Together with `ISOWG10`, that is **ISO WG10 and the OpenID Foundation both publishing the specifications this
plane depends on, unlicensed.** The 12th pass saw CEN's TTCN-3 suites unlicensed and nine years dead; this is
the **second independent sighting in this KB of the standards body as unlicensed upstream**, and this time the
material is *current* rather than abandoned.

### The national stacks — and the licence gradient runs **app vs library**, in two governments independently

| Repo | ★ | Licence | Pushed | Jurisdiction / role |
|---|---|---|---|---|
| [eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework) | 782 | ⚠️ **CC-BY-4.0**, GitHub reports `NOASSERTION` | 2026-12-01 | The **ARF** — the normative EU specification. Most-starred artefact in the plane. |
| [eu-digital-identity-wallet/eudi-lib-android-wallet-core](https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core) | 66 | ✅ Apache-2.0 | 2026-12-03 | EU wallet core **library**. |
| [eu-digital-identity-wallet/eudi-lib-ios-iso18013-data-model](https://github.com/eu-digital-identity-wallet/eudi-lib-ios-iso18013-data-model) | 14 | ✅ Apache-2.0 | 2026-12-01 | iOS 18013 data model. |
| [eu-digital-identity-wallet/eudi-lib-android-verifier-core](https://github.com/eu-digital-identity-wallet/eudi-lib-android-verifier-core) | 5 | ✅ Apache-2.0 | 2026-07-30 | **Verifier** core — the relying-party side. |
| [german-national-wallet/de-eudi-wallet-android](https://github.com/german-national-wallet/de-eudi-wallet-android) | 39 | ⚠️ EUPL-1.2 (13,961 B `7fe97aa18fcf`) | 2026-11-12 | Germany's national wallet **app**. |
| [german-national-wallet/de-eudi-wallet-backend](https://github.com/german-national-wallet/de-eudi-wallet-backend) | 33 | ✅ Apache-2.0 | 2026-11-13 | Germany's wallet **backend**. |
| [italia/eudi-wallet-it-python](https://github.com/italia/eudi-wallet-it-python) | 31 | ✅ Apache-2.0 | 2026-12-01 | Italy's national wallet implementation. |
| [pagopa/iso18013-android](https://github.com/pagopa/iso18013-android) | 3 | ✅ MIT | 2026-10-28 | Italy (PagoPA) — Android 18013 library. |
| [pagopa/iso18013-ios](https://github.com/pagopa/iso18013-ios) | 3 | ✅ MIT | 2026-10-27 | Italy (PagoPA) — iOS 18013 library. |
| [privacybydesign/irmamobile](https://github.com/privacybydesign/irmamobile) | 121 | ⛔ **GPL-3.0 with a carve-out written above the licence text** (34,718 B `9da411809989`) | 2026-12-04 | Netherlands — IRMA / Yivi. Pushed **the day of this pass**. |
| [usnistgov/nccoe-mdl-project-static-website](https://github.com/usnistgov/nccoe-mdl-project-static-website) | 5 | ⚠️ NIST Software Licensing Statement (1,866 B `777060f35baa`), not an SPDX licence | 2026-11-23 | US — NIST NCCoE mDL project. |

**The gradient, measured:** the EU ships its **apps** under **EUPL-1.2** and its **libraries** under
**Apache-2.0**; Germany does exactly the same — app EUPL-1.2, backend Apache-2.0. Both EUPL files are
**byte-identical** (`7fe97aa18fcf`), so this is the canonical text in both cases, not a local variant.
This KB already held "the licence gradient runs by component inside one ecosystem"; the **new axis is
application vs library**, and it was found in **two governments independently**. Operationally: the reusable
permissive material is the library layer; the app layer is a reference to read, not a base to fork into a
proprietary deliverable.

### ⚠️ Licence defect #14 for this KB: **the normative spec is under a document licence, so it grants nothing about code**

The EU ARF is the most-starred artefact in this plane (**782★**) and the document that *defines* the EUDI
wallet. Its `LICENCE` file is **249 bytes** and reads, in full: the ARF "© 2026 by European Commission is
licenced under **Attribution 4.0 International**", pointing at `creativecommons.org/licenses/by/4.0/`.

That is a **content licence, not a software licence**: CC-BY 4.0 **grants no patent licence** and makes no
statement about code, yet the repo carries schemas and snippets that implementers copy. GitHub's API reports
`NOASSERTION`, which a naive sweep records as "unknown licence" and a careless one as "no licence". Both are
wrong in different directions: the text is **freely reusable with attribution**, and the code position is
**unstated**.

### ⚠️ Licence defect #15: scope subtracted **inside the LICENSE file**, above the licence text

`privacybydesign/irmamobile`'s `LICENSE` opens *before* the GPL text with:

> "Except for: the files contained in the `assets/non-free` directory, all copies, variants and containing
> images of the Yivi logo (see e.g. `assets/non-free/logo.svg`) across this repository, the following license
> applies to all project files."

The enterprise pass found scope **subtracted by a `NOTICE`** (defect #13) and retail found scope **added** by
one (#11). This is the same manoeuvre executed **in the LICENSE file itself**, which is the one file a sweep
is guaranteed to fetch and the last place a carve-out is expected. Operationally it is doubly blocked: the
carve-out removes the logo and a whole directory from the grant, **and** GPL-3.0 rules the repo out of a
proprietary deliverable regardless. Confirms the standing rule and widens it: **read the first lines of the
LICENSE, not just its hash — a canonical licence body can sit under a non-canonical header.**

## 🛣️ Added 2026-12-03 (**twelfth pass**, pase 22) — **Layer X: the road-use-charging substrate**, where the *standards body itself* is the upstream publisher and the licence is missing at the top of the stack, not the bottom

Every prior layer in this KB has had a licensed substrate under an empty domain layer. **Layer X inverts the place
where the licence fails.** Here the substrate (plate reading, GNSS tracking) is well licensed and well starred, and
the licence vacuum sits in the layer closest to the regulation — including in the artefacts published by **CEN's
own project teams**.

### X-1 — The conformance layer: CEN published the test suite, not the grant

| Repo | Licence (measured) | Last commit | Files | Contents |
|---|---|---|---|---|
| [PT0140PT0141/Charging](https://github.com/PT0140PT0141/Charging) | **NONE** | 2017-11-23 | 7 | **TTCN-3 conformance test suite for ISO/TS 17575-1 (Charging)** — `Charging_TCs.ttcn` is authored `@author PT28/PT0141`, cites `[17575-1:2016] Annex A (normative) EFC data type specifications`, derives test purposes from **`[16407-1:2016]`**, and imports ASN.1:1997 modules `EfcAutonomousCharging` and `EfcDsrcApplication`. |
| [PT0140PT0141/ContextData](https://github.com/PT0140PT0141/ContextData) | **NONE** | 2016-08-16 | 8 | **TTCN-3 suite for ISO/TS 17575-3 (Context Data)** — `_TCs`, `_TE`, `_Templates`, `_TypesAndValues`, `_Functions`, `_Pixits`, and **two separate PICS modules (`_PICS_BE`, `_PICS_FE`)** for back-end and front-end. |

Reference density, measured across both trees: **`17575-3` × 540**, **`17575-1` × 301**, `17575` × 372,
`17575-2` × 3. These are not mentions — they are the suite's subject.

**Why this is the most important row in the layer.** ISO/TS 17575 is the *autonomous* (GNSS) EFC standard that
EETS is built on. The official means of proving conformance to it is sitting on GitHub, in the formal language
regulators use (TTCN-3), **with no licence and no commit for nine years**. The specification it tests is a paid
ISO/CEN document that may not be redistributed — which is exactly **Gate 5, the paid standard**: the repo cannot
contain the dictionary, so it was never worth licensing.

### X-2 — The plate-reading substrate: mature, well licensed, and trained on the wrong plates

| Repo | Licence (measured) | ★ | Last push | Note |
|---|---|---|---|---|
| [openalpr/openalpr](https://github.com/openalpr/openalpr) | **AGPL-3.0** (34,520 B, `57c8ff33c9c0`) | 11,495 | 2024-01-11 | The largest open plate reader. **AGPL means a hosted toll back office built on it must be released** — the single most consequential licence fact in the plane. |
| [liuruoze/EasyPR](https://github.com/liuruoze/EasyPR) | **Apache-2.0**, full grant (11,325 B, `cb5e8e7e5f4a`) | 6,433 | **2026-11-12** | CGCSTCD'2017. **Chinese plates.** Liveliest permissive reader in the set. |
| [szad670401/HyperLPR](https://github.com/szad670401/HyperLPR) | **Apache-2.0** (11,357 B, `b40930bbcf80`) | 6,297 | 2025-02-28 | High-performance **Chinese** plate recognition. |
| [detectRecog/CCPD](https://github.com/detectRecog/CCPD) | **MIT** (1,060 B, `13e97e902b40`) | 2,677 | 2024-02-15 | ECCV 2018 **dataset** — diverse, annotated, **Chinese** plates. The permissive training data of the plane. |
| [we0091234/Chinese_license_plate_detection_recognition](https://github.com/we0091234/Chinese_license_plate_detection_recognition) | **GPL-3.0** | 1,897 | 2026-06-05 | YOLOv5, 12 Chinese plate types incl. double-row. Copyleft. |
| [sergiomsilva/alpr-unconstrained](https://github.com/sergiomsilva/alpr-unconstrained) | **NOASSERTION** | 1,771 | 2022-07-01 | Unconstrained-scenario detection. Licence undetermined — do not ship. |

**The structural reading, and it is a commercial one.** The permissive, actively-maintained ALPR mass is
**Chinese-plate-trained**. Brazil's ANTT sets a **≥95% automatic plate-reading floor** (see `intel/market.md`) and
the EU plate set is different again, so the permissive licence buys you an architecture, **not a passing read
rate**. Retraining against a regional plate set is therefore the billable work — the same "regime mapping is the
billable work, the architecture is free" conclusion this KB reached for the inspection plane, arrived at
independently.

### X-3 — The GNSS/distance substrate

| Repo | Licence (measured) | ★ | Last push | Note |
|---|---|---|---|---|
| [traccar/traccar](https://github.com/traccar/traccar) | **Apache-2.0** — in **`LICENSE.txt`**, 11,358 B, sha256 `cfc7749b96f6` | 8,263 | **2026-12-03** | Java back end, any major SQL DB, 200+ device protocols (source counts vary: 200+/2,000 models, 170/1,500, and 100 also reported — verify against the project site). **Has the position pipeline; has no tariff table, no CO2 class, no declaration format.** |

**Cross-industry hash calibration.** That sha256 `cfc7749b96f6` / 11,358 B is **byte-identical** to the
Apache-2.0 recorded in the **retail** KB (`hzbarcea/x12-parser`, retail pass 23) and to this KB's own pass-16
record. **The same canonical bytes, reached independently in two industries and three unrelated planes.** Hash or
nothing — the method is now validated across the fleet, not just within a KB.

### X-4 — The reference-data layer: the liveliest artefacts, and the least usable

| Repo | Licence (measured) | ★ | Last commit | Files | Contents |
|---|---|---|---|---|---|
| [geohacker/toll-plazas-india](https://github.com/geohacker/toll-plazas-india) | **NONE** (7 names × 2 branches checked) | 51 | **2026-12-01** | 496 | NHAI toll-collection centres, **monthly snapshots from `data/01-01-2021/` onward**, maintained by GitHub Actions. Five years of longitudinal national coverage. |
| [ForceGT/india-toll-plazas](https://github.com/ForceGT/india-toll-plazas) | **NONE** | 27 | 2026-09-24 | 120 | NH + state-highway plazas with coordinates and FASTag attributes; workflows `monthly-update.yml`, `monthly-reminder.yml`, `claude-code-review.yml`. |
| [iChocko/Datos-Viales-SICT](https://github.com/iChocko/Datos-Viales-SICT) | **CC BY 4.0** (795 B, `8a63c39815cd`) | 24 | — (push 2026-11-03) | — | Mexico's federal road traffic counts (SICT / IMT), **78,863 km across all 32 states**. **The only properly-licensed road dataset in the plane.** |
| [yujinakayama/japan_etc](https://github.com/yujinakayama/japan_etc) | **MIT** (`LICENSE.txt`, 1,080 B, `5505be0e76d2`) | 3 | — (push 2021-09-17) | — | Japanese ETC tollbooth-number database. The lookup table a Japanese toll decoder needs. |

**Pattern worth naming: the maintenance is automated, the legal step is not.** Both Indian datasets are kept
current by CI and neither carries a licence. A bot will update your data monthly for five years; nobody will add
the eleven-line file that makes it usable.

### Layer X licence census — the whole plane in one count

| Tier | Repos measured | Permissive & usable | Copyleft | No licence / rider |
|---|---|---|---|---|
| Domain / purpose-built (toll) | 7 | **2** (`vehicle-classifier-and-toll-generator` MIT, `japan_etc` MIT) + 1 header-only MIT | 1 (GPL-2.0, in `COPYING`) | 3 unlicensed + 1 **Commons Clause** rider |
| Conformance (CEN TTCN-3) | 2 | **0** | 0 | **2** |
| Plate-reading substrate | 6 | 3 (Apache ×2, MIT ×1) | 2 (AGPL-3.0, GPL-3.0) | 1 NOASSERTION |
| GNSS substrate | 1 | **1** | 0 | 0 |
| Reference data | 4 | **2** (CC BY 4.0, MIT) | 0 | **2** |

**Read it top-down: the closer a tier sits to the regulation, the worse its licensing gets.** Substrate 4 of 7
usable; conformance layer 0 of 2. That is Gate 5 showing up as a gradient.

## 🆕 Added 2026-12-02 (**eleventh pass**) — **Layer W: the conformity-certificate substrate**, 11 repos, and the licence boundary runs **through one package, by output format**

This layer is the stack you would actually assemble to handle an **eCoC**: parse the XML, validate it
against its schema, verify the electronic seal, resolve the VIN, render something a human can read.
Every piece exists and most of it is permissive. **The duty layer above it is one repo with no stars**
(see `agents/top.md`). That is the shape of this plane: a well-provisioned substrate under an empty
obligation layer — the same asymmetry p988 measured in education, reproduced in automotive.

Licences marked ✅ were **byte-read** from `raw.githubusercontent.com` this pass (size + sha256 given);
the rest are as reported by `gh api -X GET search/repositories`. All 22 URLs introduced this pass were
re-resolved with `git ls-remote` **at publication time**: **0 dead**.

### Seal and schema — the half of the duty that is solved

| Repo | Licence | ★ | Pushed | Role on this plane |
|---|---|---|---|---|
| [esig/dss](https://github.com/esig/dss) | **LGPL-2.1** ✅ (26.530 B, sha `dc626520dcd5`) | 1.052 | 2026-11-04 | **The European Commission's own reference implementation** of advanced electronic signature creation, extension and validation. Everything on this plane that verifies an eCoC seal is this library or a wrapper around it. **Weak copyleft, not permissive — see the revision in `intel/trends.md` N105.** |
| [sissaschool/xmlschema](https://github.com/sissaschool/xmlschema) | **MIT** ✅ (1.131 B, sha `de71695b2db6`) | 475 | 2026-06-30 | XML Schema validator and data-conversion library for Python. The permissive way to validate an **IVI 2.0** document against the published XSD and get back *which field* failed. The single most useful permissive brick in this layer. |
| [MichaelHallik/robotframework-xmlvalidator](https://github.com/MichaelHallik/robotframework-xmlvalidator) | **Apache-2.0** | 6 | 2026-12-02 | Robot Framework library for validating XML against XSD. Pushed **the day of this pass**. Turns schema conformance into a test suite, which is the correct shape for an acceptance gate. |
| [OsirisRoman/sri-ecuador-go](https://github.com/OsirisRoman/sri-ecuador-go) | **Apache-2.0** | 12 | 2026-11-16 | 🔴 **The architectural find of this pass, and it is LATAM.** Go SDK for Ecuador's SRI e-invoicing: **typed XML + XSD validation + XAdES-BES digital signature**. That is *precisely* the eCoC architecture — typed structured document, schema-validated, electronically sealed — built for a tax invoice instead of a vehicle. Permissive, maintained, and transferable. See `compose/patterns.md` P507. |

### Vehicle identity — abundant, permissive, and the part nobody needs to build

| Repo | Licence | ★ | Pushed | Role on this plane |
|---|---|---|---|---|
| [cardog-ai/corgi](https://github.com/cardog-ai/corgi) | **ISC** ✅ (743 B, sha `039f667487a3`) | 332 | 2026-04-25 | TypeScript VIN decode + validation over a customised VPIC dataset. Highest-starred permissive VIN library found. **ISC is a new licence family for this KB** — permissive, BSD-equivalent. |
| [idlesign/vininfo](https://github.com/idlesign/vininfo) | **BSD-3-Clause** | 154 | 2026-11-15 | Extracts manufacturer, year and plant from a VIN. Python. |
| [sunrise-php/vin](https://github.com/sunrise-php/vin) | **MIT** | 88 | 2026-11-20 | **ISO-3779** VIN decoder for PHP — the same runtime as `dealerweb/ecoc`, so it drops straight into the one eCoC tool without adding a language. |
| [opencars/vin-decoder-api](https://github.com/opencars/vin-decoder-api) | **MIT** | 44 | 2026-11-30 | VIN decoding as a service. Pushed two days before this pass. |
| [ShaggyTech/nhtsa-api-wrapper](https://github.com/ShaggyTech/nhtsa-api-wrapper) | **MIT** | 40 | 2026-02-24 | JS client for NHTSA's **vPIC** API — decode and validate VINs against the US federal dataset. The NA-side identity anchor. |

### Rendering — ⚠️ and this is where the licence boundary actually runs

| Repo | Licence | ★ | Pushed | Role on this plane |
|---|---|---|---|---|
| [Setasign/FPDI](https://github.com/Setasign/FPDI) | **MIT** | 1.249 | — | PDF import/assembly. With `setasign/fpdf`, this is the **booklet** output path of `dealerweb/ecoc` — and it is **MIT-clean**. |
| [dompdf/dompdf](https://github.com/dompdf/dompdf) | **LGPL-2.1** | 11.223 | — | HTML-to-PDF renderer. This is the **PDF** output path of `dealerweb/ecoc`, and it drags in `dompdf/php-font-lib` (**LGPL-2.1-or-later**) and [`dompdf/php-svg-lib`](https://github.com/dompdf/php-svg-lib) (**LGPL-3.0-or-later**, 1.446★). |

> 🔴 **The thing no licence scanner will tell you.** `dealerweb/ecoc` is MIT. Its *metadata* is MIT. Its
> `composer.json` says MIT. The GitHub API says MIT. **And its PDF output path pulls LGPL-3.0-or-later.**
> The boundary is not between repos — it is between **output formats inside one MIT package**:
>
> | Output path | Dependencies | Effective licence of the deliverable |
> |---|---|---|
> | HTML | none beyond PHP extensions | **MIT — clean** |
> | A5 booklet (`Render\Booklet`) | `setasign/fpdi`, `setasign/fpdf` | **MIT — clean** |
> | PDF (`Render\PdfRenderer`) | `dompdf` + `php-font-lib` + `php-svg-lib` | **LGPL-2.1 / LGPL-3.0-or-later** |
>
> This is not inferred. The repo ships a **`NOTICE`** file that states it, dependency by dependency, and
> that NOTICE is itself the best licence-naming artefact in this KB — see `intel/trends.md` N106.
> **Operationally: render HTML or the booklet and your deliverable stays permissive. Render PDF through
> dompdf and you have taken a weak-copyleft dependency into a client engagement.**

### Not open source, but you cannot design this plane without naming them

- **EUCARIS** — the European Car and Driving Licence Information System. Per the EUCARIS knowledge base,
  it hosts the **IVI 2.0 XML schema (dated 2026-09-28)** and **message book v3.1** for the eCoC, and it
  is the mechanism through which Member States exchange certificates. **Not open source; no public
  repository found.** `eucaris.net` was **unreachable from this session** (see the network defect below).
- **EReg**, Association of European Vehicle and Driver Registration Authorities — **Topic Group XII**
  publishes the **IVI message book** (v1.11 of **2025-04-02**). Known only because `dealerweb/ecoc`
  attributes its field dictionary to it. No repository.
- **KBA** (Germany) — runs a **public eCoC retrieval by VIN** at `kba-online.de/ivicoc_prod/public-access/webapp`,
  which is a Member State implementing the regulation's public-accessibility requirement. **HTTP 000
  from this session.** First KBA artefact in this KB (`KBA` censused **0** before this pass).

> ⚠️ **Network defect, ninth consecutive pass, and this time it is total.** **Zero** primary legal or
> authority texts were readable. `eur-lex.europa.eu`, `www.eucaris.net`, `kba-online.de`,
> `miit-eidc.org.cn`, `mlit.go.jp` and `gov.br` **all returned HTTP 000 / ENOTFOUND**. Every regulatory
> claim in this pass therefore rests on **secondary sources, each attributed at the point of use**, and
> the two places where secondary sources *disagree* are recorded as conflicts rather than resolved. The
> single highest-value action for the next pass is a network allowance for `eur-lex.europa.eu` and
> `eucaris.net`. `raw.githubusercontent.com` and `gh api search/*` continued to work normally.

## 🔎 Added 2026-12-01 (**tenth pass**) — **Layer V: the crash-record substrate**, and it is the first layer in this KB where the **regulated artifact has no reader at all** — so the substrate is everything there is

**The shape of this layer is new.** Every previous layer had *some* repo that read the regulated
artifact: `.DDD` had eight (pase 19), the inspection certificate had a regulator's MIT estate
(pase 18). Here the artifact — the EDR record defined by UN R160, UN R169, 49 CFR Part 563 and
GB 39732-2020 — has **zero** open-source readers. What follows is therefore not "the substrate under
the domain layer". **It is the entire available supply, and the domain layer above it is empty.**

### The permissive tier — what Globant can build on

All twelve rows URL-verified with `git ls-remote` (0 dead). Every licence **byte-read** from
`raw.githubusercontent.com`: size in bytes plus `sha256` prefix, matched on the **title line and the
copyright-holder line** (`grep -i mit` is not a licence test — it matches PERMIT and TRANSMIT).

| Repo | Licence (byte-read) | ★ | Pushed | Why it matters on this plane |
|---|---|---|---|---|
| [commaai/opendbc](https://github.com/commaai/opendbc) | **MIT** 1,058 B `c85b7f2c55c5` | 3,612 | 2026-12-01 | Python API for the car; the largest open corpus of **production signal definitions**. Its LICENSE **opens with the copyright line, not a title line** — see the trap below |
| [linux-can/can-utils](https://github.com/linux-can/can-utils) | **`(GPL-2.0-only OR BSD-3-Clause)`** — per-file SPDX; **no licence file exists** | 2,979 | 2026-10-14 | SocketCAN userspace: `candump`, `cansend`. The permissive option is available, and **a root-file check throws this repo away** — see below |
| [cantools/cantools](https://github.com/cantools/cantools) | **MIT** 1,083 B `d1fb527fe17e` | 2,333 | 2026-12-01 | DBC/KCD/ARXML parsing and CAN frame encode/decode — the workhorse for naming EDR elements |
| [collin80/SavvyCAN](https://github.com/collin80/SavvyCAN) | **MIT** 1,079 B `13463b7c2d89` | 1,962 | 2026-12-01 | Qt cross-platform CAN workbench — the closest thing to a free bus-capture GUI (note: **its own grant is MIT; Qt linkage is a separate question**) |
| [hardbyte/python-can](https://github.com/hardbyte/python-can) | **LGPL-3.0** 7,650 B `ea8af5e789cb` | 1,628 | 2026-12-01 | CAN interface abstraction across hardware; weak copyleft, so link-don't-vendor |
| [ebroecker/canmatrix](https://github.com/ebroecker/canmatrix) | **BSD-2-Clause** 1,307 B `4e427265fd56` | 1,095 | 2026-11-24 | Converts `.arxml`/`.dbc`/`.dbf`/`.kcd` — **the only 2-clause BSD in this layer**, and the most permissive thing here |
| [esmini/esmini](https://github.com/esmini/esmini) | **MPL-2.0** 16,725 B `c76f740d1521` | 956 | 2026-12-01 | ASAM **OpenSCENARIO** player — replays a reconstructed pre-crash window |
| [danielhrisca/asammdf](https://github.com/danielhrisca/asammdf) | API says `NOASSERTION` → **LGPL-3.0** 8,954 B `b6826b07fb54` (Daniel Hrisca, 2017–2023) | 824 | 2026-11-30 | Fast reader/editor for **ASAM MDF / MF4** — the measurement container the industry actually stores vehicle data in |
| [pylessard/python-udsoncan](https://github.com/pylessard/python-udsoncan) | **MIT** 1,073 B `f853fde36524` | 749 | 2026-10-26 | **ISO 14229 (UDS)** in Python — the transport an on-board record is pulled over |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | **MPL-2.0** 16,724 B `4b89d4518bd1` | 455 | 2026-12-01 | **VSS** — a standard vocabulary for vehicle signals; the only credible way to name EDR elements once across four regions |
| [pyoscx/scenariogeneration](https://github.com/pyoscx/scenariogeneration) | **MPL-2.0** 16,776 B `0ed72e9a9ccd` | 393 | 2026-12-01 | Generates linked **OpenDRIVE + OpenSCENARIO** — turns a recorded window into a replayable scenario |
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | **Apache-2.0** 11,356 B `43070e2d4e53` | 84 | 2026-11-18 | In-vehicle VSS server in Rust — the on-board side of the same vocabulary |

**Twelve rows: 5 MIT, 1 BSD-2-Clause, 1 Apache-2.0, 3 MPL-2.0, 2 LGPL-3.0, 1 dual GPL-2.0-or-BSD-3.**
Nine of twelve were pushed within the last fortnight. **This is a live, healthy, permissive substrate
— sitting under an empty domain layer.** That is the whole commercial story of this plane.

### The MDF4 tail — small, new, and the only format tier that exists

| Repo | Licence (byte-read) | ★ | Pushed | Note |
|---|---|---|---|---|
| [sigmatactical-org/mdf4-rs](https://github.com/sigmatactical-org/mdf4-rs) | API says `NOASSERTION` → **MIT** 1,076 B `cb73c0858897`, found only as **`LICENSE-MIT`** | 2 | 2026-07-21 | Rust reader/writer for ASAM MDF 4 |
| [datenwissenschaften/spark-asammdf](https://github.com/datenwissenschaften/spark-asammdf) | **MIT** 1,075 B `7dfe92267bdd` | 1 | 2026-09-22 | Spark DataSource V2 for distributed MDF4 analysis |
| [PreetRanjan/spark-mf4](https://github.com/PreetRanjan/spark-mf4) | **MIT** (API label; not byte-read) | 0 | 2026-07-26 | Native Spark source for MDF4/MDF3 with CAN/LIN + DBC decode |

### 🔴 New absence form, and it is the costliest one yet: **the grant lives in the source headers**

`linux-can/can-utils` — **2,979 stars**, the standard SocketCAN toolset, in every automotive engineer's
muscle memory — has **no licence file**. Absence proved the hard way: 2 branches × 9 filenames
(`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `COPYING.txt`, `COPYING.LESSER`, `LICENCE`,
`license.txt`, `LICENSE-MIT`), and the search API reports no licence either. Its `README.md` exists
(HTTP 200) and contains **no grant** — so pase 19's fix, *read the README*, also fails.

The grant is in **per-file SPDX tags**:

```
/* SPDX-License-Identifier: (GPL-2.0-only OR BSD-3-Clause) */
/* candump.c  — Copyright (c) 2002-2009 Volkswagen Group Electronic Research */
```

Confirmed identical in `candump.c` and `cansend.c`; `Makefile` carries none. So the repo is **dual
licensed and the permissive branch is available** — BSD-3-Clause is a licence Globant can ship in a
proprietary deliverable. **A root-file check marks the single most useful repo in this layer as
unusable, and a README check agrees with it. Both are wrong.** The catalogue of failure forms now
reads: absence · abbreviation · metadata-only · outside-root · three-in-one · seven-in-one ·
damaged-body · template-without-holder · delegation-to-a-404 · README-grant-only (pase 19) · and now
**per-file-SPDX-only**.

### 🔴 The title-line trap, caught in the same batch

`commaai/opendbc`'s LICENSE **begins with** `Copyright (c) 2020, Comma.ai, Inc.` — there is no
`MIT License` title line at the top. A check that reads only the first non-blank line grades it
*unknown*. The body is verbatim MIT: "Permission is hereby granted, free of charge… included in all
copies or substantial portions of the Software." **Read the body, not the first line.**

### 🔴 Licence byte controls — the strongest set this KB has recorded

Twenty-one repos had licence status established by byte-read this pass (19 files read with `sha256`,
**2 absences proved** over 2 branches × 9 names). What the bytes say:

| Control | Finding |
|---|---|
| **MPL-2.0 ×3, three different sizes** | esmini **16,725 B** `c76f740d1521` · VSS **16,724 B** `4b89d4518bd1` · scenariogeneration **16,776 B** `0ed72e9a9ccd`. Same label, no two identical |
| **LGPL-3.0 ×2, 1,304 B apart** | python-can **7,650 B** `ea8af5e789cb` · asammdf **8,954 B** `b6826b07fb54`. Both read `Version 3, 29 June 2007` |
| **Apache-2.0 near-miss against this KB's own canonical** | kuksa-databroker **11,356 B** `43070e2d4e53` vs the canonical **11,358 B** `cfc7749b96f6` this KB records in seven files. **2 bytes, different hash, same SPDX label** |
| **GPL-3.0 ×2, 2,922 B apart** | ecu-explorer **32,226 B** `d1f8b716e612` · SocketSpy **35,148 B** `8b1ba204bb69`. And SocketSpy lands **1 byte** off the 35,149 B `3972dc9744f6` GPL-3.0 pase 19 recorded |
| **MIT ×11, eleven sizes, and a same-size/different-hash pair** | 1,058 · 1,062 · 1,064 · 1,065 · **1,068 ×2** (`d06dab238ba2` ≠ `3e0c0a295fcf`) · 1,072 · 1,073 · 1,075 · 1,076 · 1,079 · 1,083 |
| **`NOASSERTION` gave opposite answers inside one window** | asammdf → **LGPL-3.0** (usable with care) · autoxpress-agent → **explicitly proprietary**, "All rights reserved" · mdf4-rs → **MIT**, and only under the filename `LICENSE-MIT` |

**The conclusion pase 19 reached survives intact and is now over-determined: neither the SPDX label nor
the byte count identifies a grant.** The label gave MIT, LGPL and outright proprietary in a single
pass; the byte count gave two files 2 bytes apart under one label and two files 1 byte apart under
another. Only the byte-read of the title line *and* the holder line decides.

## 🔎 Added 2026-12-01 (**ninth pass**) — **Layer U: the driver-hours / tachograph record**

The regime that says how long a human may drive, and the file that proves it. Four regions, four
completely different instruments — and **only one of them publishes a file format**, which turns out
to predict the entire shape of open-source supply (see the **published-format lesson** at the end of `compose/patterns.md`).

**Verification:** 28/28 URLs live via `git ls-remote` (0 dead); **24 repos' licence state established by byte-read** (19 licence files read with `sha256`; 5 absences proved over 2 branches × 9 filename variants); metadata from `gh api -X GET search/repositories`.
**No primary regulatory text was read this pass** — every regulator domain was unreachable
(see the network-defect note in `intel/market.md`).

### U1 — `.DDD` decoding: the one layer that is both real and permissive

| Repo | Licence (byte-read) | ★ | Pushed | Role in the stack |
|---|---|---|---|---|
| [traconiq/tachoparser](https://github.com/traconiq/tachoparser) | **AGPL-3.0** 34,260 B `00352ab19865` | 62 | 2026-11-02 | Reference completeness: VU + driver card, **Gen1 / Gen2 / Gen2 v2**. Use it to *test against*, not to ship inside a proprietary deliverable |
| [way-platform/tachograph-go](https://github.com/way-platform/tachograph-go) | **MIT** 1,081 B `f3fe3e99f1c9` | 17 | 2026-10-14 | Go SDK — the best base for a service, and the only one with a company as copyright holder (Way Data Technologies Oy) |
| [Syax89/DDDTachograph_Reader](https://github.com/Syax89/DDDTachograph_Reader) | **MIT** 1,063 B `dd8709ad37f8` | 18 | 2026-11-13 | Full decode **+ signature verification** — the signature path is the part that matters for evidence |
| [assettrackhq/dddparser](https://github.com/assettrackhq/dddparser) | **MIT** 1,079 B `1c8834c1319e` | 1 | **2026-11-30** | Parse **and verify**, driver cards + vehicle units, Gen1/Gen2. Newest entrant in the plane |
| [jugglingcats/tachograph-reader](https://github.com/jugglingcats/tachograph-reader) | **MIT — in `README.md`, not in any LICENSE file** (`Copyright (C) 2014-2020 Alfie Kirkpatrick`) | **94** | 2020-12-07 | The plane's most-starred repo and its oldest lineage: C# tooling written against **EEC 3821/85**, the predecessor of 165/2014. Dormant, but the grant is real — see `agents/top.md` |
| [mbolaric/esm-parser](https://github.com/mbolaric/esm-parser) | **GPL-3.0** 35,149 B `3972dc9744f6` | 0 | 2026-10-23 | Copyleft alternative; pairs with `mbolaric/esm-viewer` |

### U2 — the rules engines (where the hours are actually judged)

| Repo | Licence (byte-read) | ★ | Pushed | Regimes implemented |
|---|---|---|---|---|
| [rucinpk/driver-hours](https://github.com/rucinpk/driver-hours) | **Apache-2.0** 11,358 B `cfc7749b96f6` | 0 | 2026-09-17 | **EU 561/2006 *and* Directive 2002/15/EC** — the only repo found that separates drivers' hours from *working time*, which are different duties with different arithmetic |
| [flespi-software/TachoBox](https://github.com/flespi-software/TachoBox) | **MIT** 1,063 B `6ec1796d8b0e` | 3 | 2026-11-10 | 561/2006 compliance engine behind a `.DDD` viewer |
| [CSOAI-ORG/meok-eu-mobility-package-mcp](https://github.com/CSOAI-ORG/meok-eu-mobility-package-mcp) | **MIT** 1,090 B `877954ab0553` | 0 | 2026-10-08 | 561/2006 hours + **the 4-week return-to-base obligation**, over MCP |
| [Cautus76/tachograph-card-downloader](https://github.com/Cautus76/tachograph-card-downloader) | **MIT** 1,065 B `b4122c0a67a7` | 0 | 2026-09-02 | Card *acquisition* (Gen1/Gen2) — the step upstream of every engine above |

### U3 — the fleet/vertical substrate it has to land in

| Repo | Licence (byte-read) | ★ | Pushed | Note |
|---|---|---|---|---|
| [OCA/fleet](https://github.com/OCA/fleet) | **AGPL-3.0** 34,523 B `0d96a4ff68ad` | 62 | 2026-11-28 | Odoo Community Association fleet modules — the credible vertical landing zone (see `verticals/solutions.md`) |
| [nadirnet/nadir-core](https://github.com/nadirnet/nadir-core) | **Apache-2.0** 11,358 B `cfc7749b96f6` | 15 | 2026-11-18 | Open-core ADAS drift scoring + local dashcam mount-health agent. New to this KB |

> **Already in this KB, deliberately not re-tabled:** `traccar/traccar` (Apache-2.0, 11,358 B
> `cfc7749b96f6`) and `openremote/fleet-management` appear in seven and in six files respectively.
> They are the telematics substrate this layer rides on; re-listing them would inflate the count
> without adding a repo.

### 🔬 Apache-2.0 cross-control holds **across two knowledge bases**

`rucinpk/driver-hours`, `traccar/traccar` and `nadirnet/nadir-core` are **byte-identical**: 11,358 B,
`sha256` prefix `cfc7749b96f6` — and that is **the same hash recorded for `traccar` and `timefold` in
the education KB's pass 19**. The canonical-control chain now spans two industries and five repos.

Three further control results from this window, all reinforcing *label ≠ bytes ≠ size*:

- **GPL-3.0 byte-identical pair across continents:** `mbolaric/esm-parser` (an Italian-authored `.DDD`
  library) and `lfeabreu/cronotacografoAPI` (a Brazilian INMETRO lookup) are both 35,149 B
  `3972dc9744f6`.
- **AGPL-3.0 pair that is *not* identical:** `tachoparser` 34,260 B `00352ab19865` vs `OCA/fleet`
  34,523 B `0d96a4ff68ad` — same label, 263 bytes apart.
- **MIT same-size / different-hash pair:** `Syax89` and `flespi-software` are both **1,063 B** with
  different hashes (`dd8709ad37f8` / `6ec1796d8b0e`), differing only in holder and year.

### 🔴 New licence-failure form: the **155 KB seven-in-one**, where the operative grant is the first 14 lines

[openremote/fleet-management](https://github.com/openremote/fleet-management) is labelled
`NOASSERTION` by the API. Its `LICENSE.txt` is **155,036 B / 2,384 lines** and contains **seven
distinct licence texts**: AGPL-3.0, Apache-2.0, LGPL (×3), Eclipse Distribution License v1.0,
GPL (×2) and Eclipse Public License v1.0.

**The project's own grant is AGPL-3.0 and it is stated in the first 14 lines**, before any licence
title line; everything after is bundled third-party dependency notices. Earlier passes logged a
"three-in-one" failure form — this is the same class taken to an extreme, and it adds a precise rule:
in a composite file the operative grant is the one **attached to the copyright holder at the top**,
not the longest body, not the last body, and not the first `^GNU|^Apache` title line.
Verdict for `openremote/fleet-management`: **AGPL-3.0, network copyleft — gate it.**


## 🔎 Added 2026-11-30 (**eighth pass**) — **Layer T: the periodic-inspection / roadworthiness substrate**, 26 repos, and the base is a **national regulator's MIT microservice estate**

**Window:** 2026-11-30 ~19:40–20:30Z. Virgin by whole-word control grep (`PTI` 0, `MOT` 0, `ITV` 0,
`roadworthiness` 0, `periodic technical inspection` 0, `vehicle inspection` 0, `verificación vehicular` 0,
`smog check` 0, `market surveillance` 0, `in-service conformity` 0 — against `OBD` 53, `NHTSA` 63).
**Verification:** 26/26 URLs live via `git ls-remote`; every licence **byte-read** from
`raw.githubusercontent.com`; metadata via `gh api -X GET search/repositories`.
**What this layer is for:** the in-service re-verification of a vehicle by a third party — the only point
in the vehicle lifecycle that is neither the OEM's (Layer P, SUMS/R156) nor the workshop's (Layer O, SOVD).

### T1 — The station-side base (the "Odoo-shaped" base of this plane, and it is governmental)

Start here. This is a complete, running, MIT-licensed national inspection back end, decomposed into
services you can adopt individually.

| Repo | Licence | ★ | Pushed | Why it is foundational |
|---|---|---|---|---|
| [dvsa/cvs-svc-defects](https://github.com/dvsa/cvs-svc-defects) | **MIT** (`master/LICENSE`) | 0 | 2025-02-21 | **The highest-value artefact on this plane.** The defect taxonomy — a national regime's machine-readable fail-reason catalogue. Reference data you cannot otherwise obtain without licensing it |
| [dvsa/cvs-svc-technical-records](https://github.com/dvsa/cvs-svc-technical-records) | **MIT** | 4 | 2025-07-18 | Vehicle technical record model — the entity the whole plane hangs off |
| [dvsa/cvs-svc-test-results](https://github.com/dvsa/cvs-svc-test-results) | **MIT** file / `ISC` metadata | 2 | 2025-09-11 | Test-result persistence and lifecycle |
| [dvsa/cvs-app-vtm](https://github.com/dvsa/cvs-app-vtm) | **MIT** | 9 | **2026-11-30** | Angular tester-facing app. Pushed the day of this measurement |
| [dvsa/cvs-svc-enquiry](https://github.com/dvsa/cvs-svc-enquiry) | **MIT** | 0 | 2025-10-13 | Vehicle/test enquiry read path |
| [dvsa/cvs-tsk-update-test-stations](https://github.com/dvsa/cvs-tsk-update-test-stations) | **MIT** | 2 | 2025-06-16 | Test-station register synchronisation |
| [dvsa/cvs-svc-authoriser](https://github.com/dvsa/cvs-svc-authoriser) | **MIT** file / `ISC` metadata | 0 | 2026-11-27 | Lambda custom authoriser for the API gateway |
| [dvsa/cvs-svc-app-logs](https://github.com/dvsa/cvs-svc-app-logs) | **MIT** | 0 | 2025-08-29 | Central diagnostic logging for the testing application |
| [dvsa/mot-public-api](https://github.com/dvsa/mot-public-api) | **MIT** (`master`) | 7 | 2026-03-27 | The MOT public API surface |
| [dvsa/hvt-assurance-acceptance-testsuite](https://github.com/dvsa/hvt-assurance-acceptance-testsuite) | **MIT** | 0 | 2026-05-07 | Assurance acceptance tests for Heavy Vehicle Testing |
| [dvsa/mot-document-module](https://github.com/dvsa/mot-document-module) | **MIT** | 0 | 2026-11-18 | Document service for the MOT testing application |
| [dvsa/mot-application-logger](https://github.com/dvsa/mot-application-logger) | **MIT** | 0 | 2026-11-27 | Logging service |

**⚠️ The one hole in the estate, and it is load-bearing.**
[dvsa/cvs-svc-doc-gen](https://github.com/dvsa/cvs-svc-doc-gen) — *"Produces various Test Certificates,
Ministry plates…"* — has **no licence grant of any kind**. Probed on `main`, `master` and `develop` for
`LICENSE`, `LICENSE.md`, `LICENCE`, `LICENSE.txt` and `COPYING`: **fifteen 404s**; `package.json` present
on `master` and `develop` with **no `license` field**. Treat it as all-rights-reserved. **Plan to rewrite
the certificate generator and keep the MIT taxonomy** — that is the correct shape of the engagement, and
it is cheap, because the hard part (the defect taxonomy and the record model) is the part that is MIT.

### T2 — The open-data layer (bulk national inspection history)

- **DVSA MOT History API** — `history.mot.api.gov.uk`, with `/v1/trade/vehicles/bulk-download` serving a
  bulk file plus deltas, all vehicle types in one API, Northern Ireland included. Access is
  client-credentials + API key. **The previous API version is deprecated as of 1 September 2025** — do not
  build on documentation that predates that.
  🔴 **Licence caution:** a third-party listing claims **OGL v3.0**; this pass **could not confirm that on
  a DVSA page**. Confirm before the data reaches a deliverable.
  🔴 **Content caution:** only DVSA and DVA-NI records carry pass/fail results; DVLA records carry none.
- [dvsa/mot-history-api-documentation](https://github.com/dvsa/mot-history-api-documentation) — **no
  licence**, ★3, and it documents the **deprecated** version. Historical reference only.
- [0xnu/mothistory](https://github.com/0xnu/mothistory) — **MIT**, ★3, 2025-07-19. Go SDK for the history
  API. Small and unproven; permissive and real. **Pin the owner**: two other `mothistory` repos exist
  (★0 no licence; ★0 `NOASSERTION`) and are unrelated.

### T3 — The citizen/workshop pre-inspection tier (read the car, predict the verdict)

**This tier is two-thirds copyleft, and the adoption sits on the copyleft side.** Verified licences:

| Repo | Licence | ★ | Pushed | Role |
|---|---|---|---|---|
| [barracuda-fsh/pyobd](https://github.com/barracuda-fsh/pyobd) | **GPL-2.0** | 1,291 | 2026-11-27 | The tier flagship; OBD-II diagnostics |
| [provrb/obdium](https://github.com/provrb/obdium) | **GPL-3.0** | 508 | **2026-11-30** | Rust/ELM327, readiness for compression **and** spark ignition, offline VIN decode |
| [speed785/open-mechanic](https://github.com/speed785/open-mechanic) | **MIT** | 61 | 2026-08-29 | OBD-II + LLM → plain-English diagnosis |
| [Foadsf/OpenOBD](https://github.com/Foadsf/OpenOBD) | **GPL-3.0** | 39 | 2026-11-01 | Android/ELM327, **no network permission** — a privacy-by-construction base |
| [SenseiIssei/Caruspex](https://github.com/SenseiIssei/Caruspex) | **MIT** | 10 | 2026-11-25 | C++20/Qt6; OBD-II **and OBD-on-UDS**; PDF workshop report |
| [Garcy99/OpenOBD](https://github.com/Garcy99/OpenOBD) | **MIT** | **0** | 2026-11-27 | **Models the regimes**: smog/ITV/MOT readiness verdict, Mode 06, odometer+VIN cross-module consistency |
| [alexfare/pyobd](https://github.com/alexfare/pyobd) | **GPL-2.0** | 0 | 2026-11-29 | Readiness + Mode 06, cross-platform |
| [jeffcaldwellca/elm327-obd](https://github.com/jeffcaldwellca/elm327-obd) | **GPL-2.0** | 1 | 2026-10-01 | Python TUI, Mode 22 PIDs |
| [liviu-hariton/obdaryn](https://github.com/liviu-hariton/obdaryn) | **GPL-3.0** | 0 | 2026-11-15 | Read-only; pass-likelihood estimate |

⚠️ **Name collision, three ways.** `OpenOBD` is `Garcy99` (**MIT**), `Foadsf` (**GPL-3.0**) and
`isaiahthiessen` (★70, **no licence**). `pyobd` is `barracuda-fsh` (★1,291, maintained),
`peterh` (★471, last push **2018**), `alexfare`, `AshBT`, `chethenry` (2014) — all GPL-2.0 but wildly
different liveness. **Pin owner and commit, never the bare name.**

### T4 — The recall-check substrate (new EU PTI requirement, all MIT, all unproven)

[theluckystrike/nhtsa-vehicle-recalls-vin-mcp](https://github.com/theluckystrike/nhtsa-vehicle-recalls-vin-mcp)
**MIT** ★0 2026-11-27 (**MCP server**, VIN → recalls/decode/ratings) ·
[thartmannsgruber-ai/eu-product-safety-engine](https://github.com/thartmannsgruber-ai/eu-product-safety-engine)
**MIT** ★0 2026-11-24 (EU **Safety Gate / RAPEX / GPSR**) ·
[CrispPointStudio/nhtsa-recalls-api](https://github.com/CrispPointStudio/nhtsa-recalls-api) **MIT** ★0 ·
[suncal/recall-radar](https://github.com/suncal/recall-radar) **MIT** ★0 (six free government APIs).
⛔ [amattu2/NHTSA-wrapper](https://github.com/amattu2/NHTSA-wrapper) — **AGPL-3.0**, ★2. Excluded from
hosted deliverables.

### T5 — Adjacent, non-statutory: lane/enforcement vision

[marvinraichur/ANPR](https://github.com/marvinraichur/ANPR) — **MIT**, ★0, 2026-10-15. YOLO plate
detection + Tesseract OCR, aimed at **vehicle-age and PUC compliance** verification (the India enforcement
workflow). Useful at the *gate*, not in the *lane*. No statutory lane-equipment repo exists.

### 🔴 Layer T declared gaps — searched, nothing usable, recorded rather than padded

1. **Independent inspection-station platform: empty.** All three candidates are ★0 **and** carry no
   licence (`thomstan/Auto-check-vehicle-inspection-system`, `salman-devX/AutoNova`,
   `Mahrozr0amzan/autocheck-pakistan-pro`). The regulator's estate is the only real base.
2. **Lane test equipment: nothing.** No roller brake tester, headlamp aim or emissions bench interface, and
   no national lane protocol implementation.
3. **ADAS present/calibrated/functional verification: nothing** — the exact check the EU revision and the
   European aftermarket are arguing about. **Build, don't buy.**
4. **No non-UK regulator estate found.** DVSA is published; this pass found **no equivalent public estate**
   for Germany (HU/TÜV), Spain (ITV), Mexico (verificación), Chile (revisión técnica), India (ATS) or
   Japan (shaken). Whether they exist unindexed is unmeasured — stated as unmeasured, not as absent.

## 🆕 Added 2026-11-28 (**fourth pass**) — **Layer R: the virtual-engineering / co-simulation plane**, 20 repos, and the usable substrate is **BSD, while the complete tool chain is AGPL-or-pay**

**Window:** 2026-11-28 ~22:30Z. Virgin by control grep (`FMI` 0, `Modelica` 0, `OpenModelica` 0, `FMPy` 0,
`Capella` 0, `Simulink` 0, `CAE` 0, `virtual validation` 0). Every licence below was **byte-read** from
`raw.githubusercontent.com`; every URL re-resolved with `git ls-remote --symref` after writing. Sizes and
`sha256[0:12]` are given because this plane produced **four** licence-detector findings (N59-N62).

### R1 — The FMI interchange substrate (**this is the layer to build on**)

| Repo | Stars | Licence — byte-read | HEAD | What it is |
|---|---|---|---|---|
| [CATIA-Systems/FMPy](https://github.com/CATIA-Systems/FMPy) | 602★ | ✅ **BSD-2-Clause** (7,701 B, `218ffc61af5c`) © **Dassault Systèmes** | 2026-11-02 | Simulate FMUs from Python. The reference Python FMU runtime. Long file because it appends third-party notices — **read the head** |
| [modelica/Reference-FMUs](https://github.com/modelica/Reference-FMUs) | 244★ | ✅ **BSD-2-Clause** (1,550 B, `a129f1c202ea`) | 2026-11-11 | The FMUs you test your master algorithm *against*. Turns "our co-simulation works" into a pass/fail |
| [modelica/fmi-standard](https://github.com/modelica/fmi-standard) | 386★ | ⚠️ **DUAL: BSD-2 (code/schema) + CC-BY-SA-4.0 (the spec document)** (21,943 B, `d898b99ae2c0`) — see **N61** | 2026-11-17 | FMI itself. C headers and XML schema are safe to vendor; **the prose is ShareAlike** |
| [NTNU-IHB/FMI4cpp](https://github.com/NTNU-IHB/FMI4cpp) | 110★ | ✅ **MIT** (1,148 B, `ae862a60dfa3`) © NTNU | 2026-08-24 | FMI 2.0 in modern C++ — the embedded/HIL-side runtime |
| [NTNU-IHB/PythonFMU](https://github.com/NTNU-IHB/PythonFMU) | 175★ | ✅ **MIT** (1,155 B, `db80b0fcc3e8`) | 2025-12-12 | Package Python code **as** an FMU. The route an agent's own model takes into a vendor tool chain |
| [JuliaFMI/FMI.jl](https://github.com/JuliaFMI/FMI.jl) | 97★ | ✅ **MIT** (1,107 B, `f137fdb88783`) | 2026-11-27 | FMI in Julia; pairs with SciML for differentiable/surrogate work |
| [modelica/ssp-standard](https://github.com/modelica/ssp-standard) | 34★ | ⚠️ same dual shape as `fmi-standard` (21,889 B, `fe66e9f3cb96`) | 2026-11-20 | **SSP** — System Structure & Parameterization: how you *describe* a multi-FMU assembly. The deliverable's manifest |
| [modelica/DCPLib](https://github.com/modelica/DCPLib) | 57★ | ✅ **BSD-3-Clause** (1,570 B, `c55e99e597c3`) © Leibniz Universität Hannover | 2026-11-12 | Distributed Co-Simulation Protocol reference implementation — FMI across a network/real-time boundary |
| [open-simulation-platform/libcosim](https://github.com/open-simulation-platform/libcosim) | 76★ | ⚠️ **MPL-2.0** (16,779 B, `16fe31eb05ab`) — weak copyleft, **file-level** | 2026-11-28 | C++ co-simulation master. Usable in a product; modified *files* must stay MPL |

### R2 — The automotive-specific model libraries (BSD, and the vocabulary find of the pass)

| Repo | Stars | Licence — byte-read | HEAD | Why it matters |
|---|---|---|---|---|
| [modelica/VehicleInterfaces](https://github.com/modelica/VehicleInterfaces) | 55★ | ✅ **BSD-3-Clause** (1,633 B, `9b354322e11f`) © Modelica Association | 2026-11-09 | 🔴 **The automotive artefact this KB had no name for.** Standard interface definitions + architectures for vehicle systems — the thing that makes powertrain/chassis models swappable between suppliers. 55★ and it is the plane's keystone |
| [modelica/ModelicaStandardLibrary](https://github.com/modelica/ModelicaStandardLibrary) | 635★ | ✅ **BSD-3-Clause** (1,542 B, `4f708e2d4bde`) | 2026-11-26 | Mechanical 1D/3D, electrical, magnetic, thermal, fluid, control. The physics under every vehicle model |
| [TUMFTM/Open-Car-Dynamics](https://github.com/TUMFTM/Open-Car-Dynamics) | 152★ | ✅ **Apache-2.0** canonical (11,357 B, `58d1e17ffe51`) © TU München | 2026-11-13 | C++ multibody vehicle-dynamics simulation. Permissive, current, and from a credible chair |
| [vectorgrp/sil-kit](https://github.com/vectorgrp/sil-kit) | 219★ | ✅ **MIT** (1,079 B, `525a4efdec31`) © **Vector Informatik GmbH** | 2026-11-27 | 🔴 **Vendor-maintained MIT.** Connects software-in-the-loop environments — bus-level SIL integration from the dominant automotive tooling vendor. The rarest licence/provenance combination in this KB |
| [CogniPilot/rumoca](https://github.com/CogniPilot/rumoca) | 175★ | ✅ **Apache-2.0** canonical (11,356 B, `a4ef2d32e824`) | **2026-11-28 21:25Z** | A **rust-native Modelica compiler**, 42 forks, pushed **within the hour** this pass ran. The first credible *permissive* answer to the OSMC-PL problem — a compiler, not yet a tool chain |

### R3 — The MBSE / requirements tier (EPL-2.0 and Apache, and the copyleft boundary that matters)

| Repo | Stars | Licence — byte-read | HEAD | Note |
|---|---|---|---|---|
| [eclipse-capella/capella](https://github.com/eclipse-capella/capella) | 355★ | ⚠️ **EPL-2.0** (14,198 B, `0becf16567be`) | 2026-11-27 | Arcadia-method MBSE workbench. Weak copyleft **at file level**: an *add-on* you write must be published; a separate process calling it over `py-capellambse` need not be. **That boundary is the architecture decision** (P48) |
| [dbinfrago/py-capellambse](https://github.com/dbinfrago/py-capellambse) | 78★ | ✅ **Apache-2.0** at `LICENSES/Apache-2.0.txt` (11,358 B, `cfc7749b96f6`) — API says **NONE**, see N63 | 2026-11-25 | Headless Python read/write of Capella models. **This is the agent's hands on an MBSE model** |
| [Systems-Modeling/SysML-v2-Pilot-Implementation](https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation) | 272★ | ⚠️ **EPL-2.0** (14,198 B, **`0becf16567be`** — byte-identical to Capella's, different org) | 2026-11-28 | SysML v2 textual notation + visualization. The checker an agent must pass its edits through |
| [Systems-Modeling/SysML-v2-Release](https://github.com/Systems-Modeling/SysML-v2-Release) | 988★ | ⚠️ EPL-2.0 (API) | 2026-10-30 | The SysML v2 release itself — start here for the language |
| [gaphor/gaphor](https://github.com/gaphor/gaphor) | **2,294★** | ✅ **Apache-2.0** at `LICENSES/Apache-2.0.txt` (10,280 B, `074e6e32c86a`) — API says **NONE**, see N63 | 2026-11-27 | 🔴 **The most-starred artefact in this layer and the only fully permissive modelling tool in it.** UML/SysML desktop modeller. Its grant is invisible to every API-based census |
| [ebroecker/pyreqif](https://github.com/ebroecker/pyreqif) | 33★ | ✅ **BSD-2-Clause** (1,320 B, `85880a15cbaf`) | 2026-11-16 | ReqIF import/export in Python — the requirements door into the tool chain. ⚠️ **default branch is `py3`**, not main/master (N65) |

### R4 — Adjacent physics bases worth knowing (and one already held)

| Repo | Stars | Licence — byte-read | Note |
|---|---|---|---|
| [Hopsan/hopsan](https://github.com/Hopsan/hopsan) | 245★ | ⚠️ **SPLIT: core + support libraries Apache-2.0 / GUI applications GPL-3.0** — **no licence file at 9 canonical paths**, the split is stated only in the README. See **N62** | Multi-domain system simulation, Linköping University. **The core is embeddable; the GUI is not** |
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | 1,746★ | ✅ BSD-3-Clause (1,494 B, `e32e218b9184`) | ⏸ **Already held** by this KB (8 prose hits) — re-verified, not newly claimed. Physics-based battery models; the plant model for a BMS co-simulation |

### ⛔ Rejected from Layer R, with the reason

| Repo | Stars | Why rejected |
|---|---|---|
| [OpenModelica/OpenModelica](https://github.com/OpenModelica/OpenModelica) | 1,505★ | **OSMC-PL v1.8** at non-canonical `OSMC-License.txt` (13,296 B, `0839c8f6294b`): non-members get **AGPL-3.0 only**; permissive-equivalent terms require **paid OSMC membership scaled to organisation size** (Level 2 for external redistribution). See **N60** |
| [OpenModelica/OMSimulator](https://github.com/OpenModelica/OMSimulator) | 99★ | Same licence, **byte-identical** (13,296 B, `0839c8f6294b`). Painful, because it is the plane's best FMI/SSP co-simulation environment |
| [OpenModelica/OMPython](https://github.com/OpenModelica/OMPython) | 156★ | Same estate, same licence family |
| [matlab/agentic-toolkit-installer](https://github.com/matlab/agentic-toolkit-installer) | 57★ | ⛔ **Not open source.** BSD-shaped text + **clause 3 field-of-use restriction** to "MathWorks products and service offerings" (1,761 B, `2eb513144e31`). See **N59** |
| [mathworks/EV-with-MATLAB-and-Simulink](https://github.com/mathworks/EV-with-MATLAB-and-Simulink) | 77★ | ✅ Genuine **BSD-3-Clause** (1,496 B, `d8725e115ef1`) © MathWorks — **but the code cannot run without a proprietary MATLAB/Simulink licence.** A permissive grant over a non-free runtime; see **N64**. Cite as reference, never as a base |
| [mathworks/Simscape-Battery-Electric-Vehicle-Model](https://github.com/mathworks/Simscape-Battery-Electric-Vehicle-Model) | 163★ | Same runtime problem (`NOASSERTION` at API) |
| [modelon-community/PyFMI](https://github.com/modelon-community/PyFMI) | 226★ | **LGPL-3.0** — the most-starred alternative to FMPy, and the copyleft one. FMPy (BSD-2) is the better default |
| [precice/precice](https://github.com/precice/precice) | 1,002★ | **LGPL-3.0**. Excellent multiphysics coupling; wrong licence tier for a delivered product |
| [lbl-srg/modelica-buildings](https://github.com/lbl-srg/modelica-buildings) | 368★ | **No licence file at 9 canonical paths** (branch `master`, live) — ungranted as reachable from here. Also buildings-domain, out of plane |
| [traversaro/awesome-fmi](https://github.com/traversaro/awesome-fmi) | 184★ | No licence, HEAD **2024-11-08** (~12 months stale). Useful as a reading list, not an address |
| [CATIA-Systems/FMIKit-Simulink](https://github.com/CATIA-Systems/FMIKit-Simulink) | 184★ | `NOASSERTION` **and** requires Simulink; HEAD 2024-12-12 |

## 🆕 Added 2026-11-28 (**third pass**) — **Layer Q: the cockpit / IVI platform plane**, 27 repos, and the open/closed line in it is drawn by **safety certification**, not by mandate

**Window:** 2026-11-28 ~16:40Z. Plane chosen by control grep against all nine live files: `Automotive Grade
Linux` **0**, `AGL` (word-boundary) **0**, `android automotive` **0**, `AAOS` **0**, `apertis` **0**,
`genivi` **0**, `zenoh` **0**, `weston` **0**, `Open1722` **0**, `capicxx` **0**, `CommonAPI` **0**,
`chariott` **0**, `Franca` **0**, `instrument cluster` **0**, `infotainment` **1** (and that one hit is an
unrelated GPL-3.0 malware-audit repo). Counts were **inspected, not trusted** — `IVI` returned 234
case-insensitive hits that are almost all the substring in "dr**ivi**ng", `ELD` matched "fi**eld**",
`ACES` matched "sp**aces**". The plane is **partially adjacent** to the 15:40Z pass, which had already
landed `vsomeip`, `dlt-viewer` and `ivi-homescreen`; those three are **not re-claimed as new** below.

**Method:** every licence below was **byte-read** from `raw.githubusercontent.com` with its byte count and
`sha256[0:12]` recorded; every URL was re-resolved with `git ls-remote --symref … HEAD` **after** writing,
which also yields the default branch and catches renames without the search API.

### Q1 — Transport and service middleware

| Repo | Licence (byte-read) | ★ | Default branch | Last push | Why it matters |
|---|---|---|---|---|---|
| [eclipse-zenoh/zenoh](https://github.com/eclipse-zenoh/zenoh) | **Apache-2.0 OR EPL-2.0** — dual, `LICENSE` 24,369 B, sha `30f2154460bd` | **3,379** | `main` | 2026-11-27 | Pub/sub/query transport unifying data in motion, at rest and computation. **The API reports `NOASSERTION`** — see N50. Apache-2.0 is electable, so it is usable. |
| [eclipse-zenoh/zenoh-plugin-ros2dds](https://github.com/eclipse-zenoh/zenoh-plugin-ros2dds) | **Apache-2.0 OR EPL-2.0** — byte-identical file, sha `30f2154460bd` | 312 | `main` | 2026-11-27 | Bridges ROS 2 / DDS onto zenoh — the path from an Autoware-shaped stack to a zenoh backbone. |
| [eclipse-zenoh/zenoh-pico](https://github.com/eclipse-zenoh/zenoh-pico) | `NOASSERTION` (same org convention; **not individually byte-read**) | 298 | — | 2026-11-27 | zenoh for microcontrollers — the ECU-side peer. Licence inferred from the org convention, so **treat as unverified** until read. |
| [COVESA/dlt-daemon](https://github.com/COVESA/dlt-daemon) | **MPL-2.0** — `LICENSE` 16,724 B, sha `4b89d4518bd1` | 466 | `master` | 2026-11-19 | The **daemon** under the `dlt-viewer` this KB already held. File-level copyleft. |
| [COVESA/capicxx-core-tools](https://github.com/COVESA/capicxx-core-tools) | **MPL-2.0** — `LICENSE` 16,725 B, sha `c76f740d1521` | 165 | `master` | 2024-10-09 | CommonAPI C++ IDL codegen (Franca → C++). ⚠️ **Dormant ~13.6 months**; the whole `capicxx-*` family stopped the same day. |
| [COVESA/Open1722](https://github.com/COVESA/Open1722) | **BSD-3-Clause** — `LICENSE` 1,499 B, sha `7a36db0cd971` | 86 | `main` | 2026-11-23 | IEEE 1722 (AVTP): A/V streaming and **CAN tunnelling over Ethernet**. Live, and the most permissive grant in Q1. |
| [COVESA/wayland-ivi-extension](https://github.com/COVESA/wayland-ivi-extension) | **Apache-2.0** — `LICENSE` 10,831 B in **C-comment form** (`/* * Apache License`), sha `e48fdf2b38e5` | 97 | `master` | 2024-03-12 | The Wayland layer/surface control protocol **for in-vehicle infotainment** — the compositor contract for multi-app cockpit displays. ⚠️ Dormant ~20.5 months. |

### Q2 — Cockpit app platform and embedder (the live, permissive centre of the plane)

| Repo | Licence (byte-read) | ★ | Default branch | Last push | Why it matters |
|---|---|---|---|---|---|
| [toyota-connected/ivi-homescreen](https://github.com/toyota-connected/ivi-homescreen) | **Apache-2.0** — appendix-notice form, `LICENSE` 570 B, sha `47f4d55b7333`, present on **both** `v3.0` and `main` | **405** | **`v3.0`** ⚠️ | 2026-11-26 | Flutter C++ embedder for embedded/automotive displays (Wayland, DRM/KMS). **Default branch is `v3.0`, not main/master.** The whole `toyota-connected` estate does this — `ivi-homescreen-plugins` and `tcna-packages` both default to `v2.0` — so a `{main,master}` ladder misreads this estate three times over. All three carry their grant anyway. |
| [toyota-connected/ivi-homescreen-plugins](https://github.com/toyota-connected/ivi-homescreen-plugins) | **Apache-2.0** — 570 B, sha `47f4d55b7333` (byte-identical to its parent) | 33 | **`v2.0`** ⚠️ | 2026-09-04 | The maintained plugin set — where platform channels to vehicle services land. |
| [toyota-connected/emb_cli](https://github.com/toyota-connected/emb_cli) | **Apache-2.0** — `LICENSE` 11,359 B, sha `f052c913ac54` | 15 | `main` | 2026-11-24 | Provisions a workspace and cross-compiles Flutter **AOT** bundles for embedded Linux — the build step that makes the embedder shippable. |
| [toyota-connected/ihs_wl_server](https://github.com/toyota-connected/ihs_wl_server) | **Apache-2.0** — 570 B, sha `6f79ae4e113e` (same length as its siblings, **different hash: holder year 2026 not 2020**) | 2 | `main` | 2026-11-13 | Embedded Wayland server (smithay/Rust) that runs Wayland clients **inside** the Flutter scene — third-party apps in an OEM shell. |
| [toyota-connected/ihs_carla_bridge](https://github.com/toyota-connected/ihs_carla_bridge) | **Apache-2.0** — `LICENSE` 11,359 B, sha `d1bf3c308325` (**same length, different hash, same estate** as `emb_cli`) | 0 | `main` | 2026-11-16 | Bridges the embedder's headless-Vulkan backend to **CARLA / UE5** — joins this plane to the simulation layer this KB already holds. |
| [toyota-connected/tcna-packages](https://github.com/toyota-connected/tcna-packages) | **BSD-3-Clause** — `LICENSE` 1,586 B, sha `d899847d2706` (Flutter Authors notice, dual copyright lines) | 33 | **`v2.0`** ⚠️ | 2026-06-18 | Toyota Connected's Flutter packages. |
| [meta-flutter/meta-flutter](https://github.com/meta-flutter/meta-flutter) | **MIT** — `LICENSE` 1,074 B, sha `5ce286fd27db` | 207 | `master` | 2026-11-25 | Yocto/OpenEmbedded layer that builds the Flutter SDK and engine for embedded Linux. **The most permissive load-bearing repo in the plane.** |
| [jwinarske/carlinkit-cxx](https://github.com/jwinarske/carlinkit-cxx) | **Apache-2.0** — `LICENSE` 11,342 B, sha `9d594ca1a03e` | 10 | `main` | 2026-07-12 | Zero-copy H.264 CarPlay / Android Auto head-unit path for Carlinkit dongles — **the only permissive artefact in a category that is otherwise entirely GPL** (see N55). |
| [jwinarske/emblema](https://github.com/jwinarske/emblema) | **BSD-3-Clause** — `LICENSE` 1,526 B, sha `62ab1ce887c2` | 2 | `main` | 2026-11-26 | Pure-Rust 2D vector renderer drawing the `dart:ui` surface on constrained devices — a no-GPU cockpit path. |
| [jwinarske/osgi_dart](https://github.com/jwinarske/osgi_dart) | **MIT** — `LICENSE` 1,069 B, sha `75188f6ea7f2` | 0 | `main` | 2026-09-12 | Dart-native OSGi service registry/event-admin for embedded IVI — the dynamic-service idea AUTOSAR Adaptive charges for. |

### Q3 — The AAOS tier (vendor-maintained, and newly enlarged by Google)

| Repo | Licence (byte-read) | ★ | Default branch | Last push | Why it matters |
|---|---|---|---|---|---|
| [android/car-samples](https://github.com/android/car-samples) | **Apache-2.0** — `LICENSE` 10,771 B, sha `55eac663738a` | **470** | `main` | 2026-06-03 | Google's own car-app samples for Android Auto **and** AAOS — the app contract, first-party. |
| [google/automotive-design-compose](https://github.com/google/automotive-design-compose) | **Apache-2.0** — `LICENSE` 11,357 B, sha `58d1e17ffe51` | 211 | `main` | 2026-11-24 | Jetpack Compose extension that renders **Figma** documents as live AAOS screens. The single most studio-shaped artefact in the plane — see **P505**. |
| [google/automotive-design-compose-protos](https://github.com/google/automotive-design-compose-protos) | **Apache-2.0** — 11,357 B, sha `58d1e17ffe51` | 2 | `main` | 2026-08-05 | The proto contract behind the above. |
| [android/car-codelabs](https://github.com/android/car-codelabs) | **Apache-2.0** (API field; **not byte-read**) | 49 | — | 2026-10-05 | First-party codelabs — onboarding material for an AAOS engagement. |
| [alexanderwolz/android_device_whaleshark_emulator](https://github.com/alexanderwolz/android_device_whaleshark_emulator) | **Apache-2.0** — `LICENSE` 11,347 B, sha `89dc89baaa0a` | 21 | **`android-15`** ⚠️ | 2025-04-22 | AAOS device config for **64-bit emulator hosts such as Apple Silicon** — lets designers iterate with no target hardware. ⚠️ ~19 months stale. |
| [danybony/automotive-dashboard](https://github.com/danybony/automotive-dashboard) | **Apache-2.0** — `LICENSE` 11,356 B, sha `43070e2d4e53` | 12 | `main` | 2026-04-23 | Compose Multiplatform morphing dial — a readable reference for cluster-style widgets **outside** the safety path. |
| [android-4-linux/a4l](https://github.com/android-4-linux/a4l) | **Apache-2.0** — `LICENSE` 11,356 B, sha `77dff60dc6fb` (**same length, different hash** from the row above) | 5 | `main` | 2026-11-28 | Runs unmodified APKs on regular Linux without an emulator or Android image — a bridge for Linux-based cockpits that still owe an Android app story. Very young. |
| [volvo-cars/automotive-media-sample](https://github.com/volvo-cars/automotive-media-sample) | **Apache-2.0** (API field; **not byte-read**) | 45 | — | 2023-11-26 | An **OEM-published** AAOS media app sample. ⚠️ Dormant ~3 years; kept for the rarity of an OEM-authored row. |

### Q4 — Yocto distro, orchestration, and the safety exception

| Repo | Licence (byte-read) | ★ | Default branch | Last push | Why it matters |
|---|---|---|---|---|---|
| [eclipse-leda/leda-distro](https://github.com/eclipse-leda/leda-distro) | **Apache-2.0** — `LICENSE` 11,357 B, sha `58d1e17ffe51` (**byte-identical to Google's**, unrelated estate) | 21 | `main` | 2026-10-21 | Yocto build setup for Eclipse SDV edge components — the distro that carries Kuksa/Velocitas/Ankaios onto a board. |
| [eclipse-leda/leda](https://github.com/eclipse-leda/leda) | **Apache-2.0** (API field; **not byte-read**) | 22 | — | 2026-10-12 | The documentation/umbrella repo for the above. |
| [eclipse-chariott/chariott](https://github.com/eclipse-chariott/chariott) | **MIT** — `LICENSE` 1,140 B, sha `d9a1b1e30d63`, holder **Microsoft Corporation** | 26 | `main` | 2025-04-13 | Eclipse SDV **service discovery / common access** for in-vehicle services. ⚠️ **Dormant ~19.5 months** — an SDV working-group component that stalled; do not design a critical path through it. |
| [Luxoft/Safe-Renderer](https://github.com/Luxoft/Safe-Renderer) | **MPL-2.0** — `LICENSE` 16,725 B, sha `c76f740d1521` (**byte-identical to COVESA's**, unrelated estate) | 29 | `master` | 2020-08-25 | **The only open safety-oriented HMI renderer in the plane** — telltales/cluster rendering, from a Tier-1 (Luxoft). ⛔ **Dormant ~75 months**, this KB's new plain-abandonment record. It is the evidence for N54, not a base to build on. |

### ⛔ Rejected, and why — the copyleft wall is where the stars are

Named because a plausible-looking table row is how this plane goes wrong:

| Repo | Licence (byte-read) | ★ | Verdict |
|---|---|---|---|
| [f-io/LIVI](https://github.com/f-io/LIVI) | **GPL-3.0** — 35,148 B, sha `8b1ba204bb69` | **1,244** | ⛔ The plane's most-starred head unit (CarPlay Ultra + Android Auto, Rust/Slint), pushed **today**. Unshippable in a proprietary cockpit. |
| [zombieCraig/ICSim](https://github.com/zombieCraig/ICSim) | **GPL-3.0** — 35,148 B, sha `8b1ba204bb69` | 1,011 | ⛔ Instrument-cluster simulator; the CAN-security teaching tool. Use as a **tool**, never as a component. |
| [r00li/CarCluster](https://github.com/r00li/CarCluster) | **GPL-3.0** (API field) | 290 | ⛔ Drives real clusters from a PC. Tool, not component. |
| [fython/wheelplay](https://github.com/fython/wheelplay) | **GPL-3.0** (API field) | 261 | ⛔ Android-hosted CarPlay server. |
| [Omardigio/VoltaOS](https://github.com/Omardigio/VoltaOS) | **GPL-3.0** — 35,148 B, sha `8b1ba204bb69` | 236 | ⛔ A full Qt6/QML Wayland-compositor cockpit — the closest thing to a free IVI OS, and the licence excludes it. |
| [mossyhub/openautolink](https://github.com/mossyhub/openautolink) | **GPL-3.0** (API field) | 208 | ⛔ Android Auto/CarPlay for GM EV AAOS head units with cluster/HUD. |
| [fifthBro/mh2p-cluster](https://github.com/fifthBro/mh2p-cluster) | **CC BY-NC-SA 4.0** — 20,848 B, sha `9e502ba75fd0` | 204 | ⛔ **Non-commercial** — unbillable at any price. `NOASSERTION` was **right** here. |
| [gautch29/linux-headunit](https://github.com/gautch29/linux-headunit) | **AGPL-3.0** (API field) | 0 | ⛔ Network copyleft. |

**Ungranted — verified absent, not assumed, and re-probed against N40's widened ladder** (19 filenames
including `COPYING.<SPDX-ID>`, `LICENCE`, `LICENSE-MIT` and lower-case variants, across `main`, `master`
and `develop` — the ladder this KB widened at 15:40Z the same day): [cjtejada/QtDigitalInstrumentCluster](https://github.com/cjtejada/QtDigitalInstrumentCluster)
(70★), [cppqtdev/Qt-HMI-Display-UI](https://github.com/cppqtdev/Qt-HMI-Display-UI) (57★),
[skrehanahamed/Apex_MidEnd_Cluster](https://github.com/skrehanahamed/Apex_MidEnd_Cluster) (28★),
[zunichky/chromium_aaos](https://github.com/zunichky/chromium_aaos) (28★),
[karthagokul/quto](https://github.com/karthagokul/quto) (20★),
[GENIVI/ionas-hmi](https://github.com/GENIVI/ionas-hmi) (8★). Four of the Qt ones come from one prolific
account. **An estate's habit is not a grant** — see N56. The same widened ladder also finds
`eclipse-zenoh/zenoh-demos` (73★) and `eclipse-leda/leda-contrib-vscode-extensions` **ungranted inside
otherwise permissive estates** — a sibling's grant is still not a grant, even when the sibling is an
Eclipse project.

**Truncated grant — a new failure mode.**
[NativoML/AAOSP](https://github.com/NativoML/AAOSP) (28★, archived) serves "Apache License Version 2.0" at
**6,311 B / 76 lines** against a canonical ~11.3 KB / 192 lines: §§1–7 and `"Derivative Works" shall mean`
are present, **§9 and the APPENDIX are absent**. It passes p943's "<2 KB names a licence = pointer" floor
and fails a canonical-range check. See **N52**.

**Not measurable from here — declared, not inferred.** `user:automotive-grade-linux` is a tombstone: a repo
literally named [`__MOVED__`](https://github.com/automotive-grade-linux/__MOVED__) (9★) pointing at
gerrit, `meta-agl`/`AGL-repo` as 1★ "dev mirror" stubs, and
[docs-agl](https://github.com/automotive-grade-linux/docs-agl) (60★, Apache-2.0) last pushed
**2019-03-13**. `meta-agl`'s 907 B LICENSE states the AGL layers are "a mix of MIT and GPLv2" — a pointer,
not a grant. **Apertis is not on GitHub at all.** gerrit.automotivelinux.org, git.automotivelinux.org,
automotivelinux.org and gitlab.apertis.org all return **HTTP 000** (egress refused). AGL and Apertis are
therefore **declared, not measured** — see N57.

## 🆕 Added 2026-11-28 (**second pass**) — **Layer P: the software-update & supply-chain-evidence plane**, 31 repos, and the licence line runs straight through the middle of it

**Virgin ground** (control grep 0 for `hawkBit`, `OSTree`, `TUF`, `in-toto`, `sigstore`, `CycloneDX`,
`RXSWIN`, `trivy`, `syft`, `grype`, `OpenChain`, `Cyber Resilience`). **46 slugs probed, 46 live, 0 dead,
control slug correctly dead. Every licence below was byte-read today** from `raw.githubusercontent.com`
with an 8-filename ladder against the `ls-remote`-resolved default branch.

> 🔴 **THE FINDING OF THIS PLANE, AND IT IS A LICENCE FINDING, NOT A CAPABILITY ONE.** The two halves of
> an R156 evidence chain are licensed **oppositely**, and the split is almost perfectly clean:
>
> | Tier | What it does | Licence character | Top repo |
> |---|---|---|---|
> | **Update transport** | gets a signed image onto an ECU and survives a failed install | **copyleft-dominant** — GPL-2.0, LGPL-2.1, LGPL-2.0, EPL-2.0, MPL-2.0 | `sbabic/swupdate` 1,910★ **GPL-2.0** |
> | **Supply-chain evidence** | SBOM, signing, transparency log, attestation, VEX | **Apache-2.0-dominant**, almost without exception | `aquasecurity/trivy` 39,848★ **Apache-2.0** |
>
> **Why this matters more than it looks.** The copyleft tier is the half that ships *inside the vehicle*,
> where linking and distribution obligations actually bite; the permissive tier is the half that runs *in
> CI*, where they barely do. So the licensing is almost exactly backwards from where a delivery
> organisation would want it. **The buildable differentiated work is in CI, not on the ECU** — and that is
> the same conclusion cycle 7 reached from the opposite direction ("adopt the platform, build the agent").
> The exceptions are the commercially important rows: **`mendersoftware/mender` is real Apache-2.0** and
> **`mender-mcu`, `goosebit` and `rauc-rs` are permissive**, which makes them the only on-device update
> paths a studio can build on without a copyleft conversation.

### 🆕 P-a. Update transport — on-device and server (11 repos)

| Repo | ★ | Licence (byte-read) | Why it's here |
|---|---|---|---|
| [sbabic/swupdate](https://github.com/sbabic/swupdate) | 1910 | ⚠️ **GPL-2.0** (18,007 B, canonical) | The most-starred embedded Linux updater. **Read `N43` before quoting this licence** — canonical GPL-2.0 §3(c) contains the word *"noncommercial"*, which is licence text, **not** a restriction. |
| [ostreedev/ostree](https://github.com/ostreedev/ostree) | 1712 | ⚠️ **LGPL-2.0** (`COPYING`, 25,383 B, titled "GNU **LIBRARY** General Public License, Version 2") | Atomic, bootable filesystem-tree deployment with rollback — the mechanism under Uptane's reference stack and most immutable automotive images. **API says `NOASSERTION`; see `N42` for why.** |
| [rauc/rauc](https://github.com/rauc/rauc) | 1291 | ⚠️ **LGPL-2.1** (`COPYING`, 26,419 B) | The A/B update framework most German Tier-1 work lands on. Bundle signing, slot handling, D-Bus service. |
| [mendersoftware/mender](https://github.com/mendersoftware/mender) | 1255 | ✅ **Apache-2.0** (10,351 B, canonical) | **The permissive exception on-device, and the single most useful row in this tier.** API reports `NOASSERTION`; the byte-read is unambiguous Apache-2.0. Full client with server-side fleet management. |
| [eclipse-hawkbit/hawkbit](https://github.com/eclipse-hawkbit/hawkbit) | 618 | ⚠️ **EPL-2.0** (14,198 B) | The Eclipse **update server** — campaign/rollout management, and its **DDI** device API is the de-facto open update protocol (see `goosebit`). Pushed 2026-11-27. |
| [rauc/rauc-hawkbit-updater](https://github.com/rauc/rauc-hawkbit-updater) | 78 | ⚠️ LGPL-2.1 (25,878 B) | The daemon that joins the two above. If you pick RAUC + hawkBit, this is the glue, and it is copyleft. |
| [UpstreamDataInc/goosebit](https://github.com/UpstreamDataInc/goosebit) | 42 | ✅ **Apache-2.0** (11,357 B) | *"A simplistic, opinionated remote update server implementing hawkBit's DDI API."* **A permissive reimplementation of the EPL server's protocol** — the cleanest way to speak DDI without taking EPL into your own codebase. Pushed 2026-11-23. |
| [uptane/aktualizr](https://github.com/uptane/aktualizr) | 35 | ⚠️ MPL-2.0 (16,726 B) | The C++ **Uptane** client — Uptane being the automotive-specific secure-update framework (dual-root-of-trust: director + image repo). |
| [mendersoftware/mender-mcu](https://github.com/mendersoftware/mender-mcu) | 25 | ✅ **Apache-2.0** (11,358 B) | Update client **for MCUs**, not Linux. Matters because most ECUs in a vehicle are not application processors, and this is the only permissive MCU-class client found. Pushed 2026-11-25. |
| [foundriesio/aktualizr-lite](https://github.com/foundriesio/aktualizr-lite) | 18 | ⚠️ MPL-2.0 (16,726 B — byte-identical to `uptane/aktualizr`) | The maintained, slimmed Uptane agent (`libaktualizr`-based). **Second maintained implementation = real optionality**, as cycle 7 said of FA³ST. |
| [Gessler-GmbH/rauc-rs](https://github.com/Gessler-GmbH/rauc-rs) | 4 | ✅ **MIT** (`LICENSE-MIT`, 1,069 B) | Rust reimplementation of the RAUC approach. Tiny, but it is a **permissive** on-device update path, which its LGPL namesake is not. |

### 🆕 P-b. Supply-chain evidence — SBOM, signing, attestation, VEX (13 repos, 12 of them Apache-2.0)

| Repo | ★ | Licence (byte-read) | Why it's here |
|---|---|---|---|
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | 39848 | ✅ Apache-2.0 (11,357 B) | Scanner + SBOM generator. The default first tool in any evidence pipeline. |
| [anchore/grype](https://github.com/anchore/grype) | 13363 | ✅ Apache-2.0 (11,357 B) | Vulnerability matching against an SBOM — the step that turns a component list into a finding list. |
| [anchore/syft](https://github.com/anchore/syft) | 9986 | ✅ Apache-2.0 (11,357 B) | SBOM generation from images and filesystems. Pairs with `grype`. |
| [sigstore/cosign](https://github.com/sigstore/cosign) | 6487 | ✅ Apache-2.0 (11,357 B) | **Artefact signing and verification.** The permissive answer to "prove this is the image we built". |
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | 4543 | ✅ Apache-2.0 (`LICENSE.txt`, 11,357 B) | **Continuous SBOM/component analysis platform** — the only one here that is a *running system* rather than a CLI, which is what makes it the vertical-platform candidate (see `verticals/solutions.md`). |
| [sigstore/rekor](https://github.com/sigstore/rekor) | 1238 | ✅ Apache-2.0 (11,358 B) | **Immutable transparency log.** For R156 the valuable property is not secrecy but *tamper-evident chronology*: what was signed, when, by whom. |
| [in-toto/in-toto](https://github.com/in-toto/in-toto) | 1058 | ✅ **Apache-2.0** (560 B, **by-reference form**) | Supply-chain integrity framework (NYU). API says `NOASSERTION`; the 560-byte file is the Apache-2.0 standard boilerplate notice — a **valid grant**. See `N41`. |
| [in-toto/witness](https://github.com/in-toto/witness) | 622 | ✅ Apache-2.0 (11,346 B) | Also in `agents/top.md` — attestation capture during a pipeline step. |
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | 588 | ✅ Apache-2.0 (11,341 B) | OWASP **CycloneDX** BOM standard — the format automotive SBOM exchange mostly actually uses, alongside SPDX. |
| [CycloneDX/cyclonedx-cli](https://github.com/CycloneDX/cyclonedx-cli) | 565 | ✅ Apache-2.0 (11,341 B) | Merge, diff and convert BOMs. **The `diff` is the automotive-relevant verb** — an update's evidence is a *delta*. |
| [in-toto/attestation](https://github.com/in-toto/attestation) | 399 | ✅ Apache-2.0 (559 B, by-reference) | The attestation format spec. API `NOASSERTION`; valid grant. |
| [spdx/tools-python](https://github.com/spdx/tools-python) | 261 | ✅ Apache-2.0 (11,356 B) | Parse/validate/create **SPDX** — the format the automotive SBOM frameworks below specify. ⚠️ last push 2026-03-13 (~8 months). |
| [in-toto/archivista](https://github.com/in-toto/archivista) | 122 | ✅ Apache-2.0 (11,357 B) | Storage + graph service for attestations: makes a chain of evidence *queryable*, which is what an auditor actually asks for. |

### 🆕 P-c. The automotive join — frameworks, Yocto layers, and the one region-authored repo (7 repos)

| Repo | ★ | Licence (byte-read) | Why it's here |
|---|---|---|---|
| [OpenChain-Project/Automotive-SBOM](https://github.com/OpenChain-Project/Automotive-SBOM) | 17 | ✅ **CC-BY-4.0** (207 B, **by-reference**, © **2026** OpenChain Project; no NC, no ND) | 🔴 **The most on-plane institutional artefact in this KB's software-update line.** An *Automotive SBOM Framework* defining the common data fields, practices and exchange expectations **across the automotive supply chain** — explicitly sitting *above* SPDX/CycloneDX to stop every OEM inventing its own SBOM requirement. Objectives name vulnerability management, licence compliance and lifecycle management. ⚠️ **Default branch is `develop`, not `main`.** |
| [OpenChain-Project/CRA-Compliance](https://github.com/OpenChain-Project/CRA-Compliance) | 28 | ✅ CC-BY-4.0 (18,657 B) | Community self-certification **checklist mapped to Regulation (EU) 2024/2847** (Cyber Resilience Act) and aligned to **ISO/IEC 18974**, **ISO/IEC 5230** and **BSI TR-03183**. Covers governance, SBOM quality, vulnerability handling, regulatory reporting, technical-file evidence and security updates. Pushed 2026-11-24. **This is a ready-made engagement checklist with an open licence.** |
| [OpenChain-Project/SBOM-sg-SEPIA](https://github.com/OpenChain-Project/SBOM-sg-SEPIA) | 17 | ✅ CC-BY-4.0 (14,168 B) | A **Bosch**-originated mapping of **SPDX ↔ CycloneDX at both syntax and semantic level**. The unglamorous translation layer every multi-tier SBOM exchange needs, from a Tier-1 that has to live it. |
| [uptane/uptane-standard](https://github.com/uptane/uptane-standard) | 44 | ✅ CC-BY-4.0 (16,129 B; no NC, no ND) | The **Uptane standard** itself — the automotive secure-update design. Spec under CC-BY is the house rule for non-code, as cycle 7 established for Tractus-X. |
| [uptane/meta-updater](https://github.com/uptane/meta-updater) | 27 | ✅ **MIT** (`COPYING.MIT`, 1,035 B) | Yocto layer wiring **aktualizr + OSTree** into an image build. **API says MIT and the standard ladder finds nothing — see `N40`.** Pushed 2026-11-27. |
| [rauc/meta-rauc](https://github.com/rauc/meta-rauc) | 230 | ✅ **MIT** (`COPYING.MIT`, 1,023 B) | The Yocto/OpenEmbedded layer for RAUC. **Note the licence inversion: the MIT layer integrates the LGPL tool.** Permissively licensed integration around a copyleft core is the normal shape here. |
| [bootlin/meta-sbom-cve-check](https://github.com/bootlin/meta-sbom-cve-check) | 10 | ✅ **MIT** (1,064 B) | 🔴 **The only EMEA-authored permissive repo located in this plane** (Bootlin, France). Yocto layer generating an **SBOM and running CVE checks as part of the image build** — i.e. evidence produced by the build rather than reconstructed afterwards, which is the only version of this that survives an audit. Pushed 2026-09-04. |

> **Also verified live and licensed, carried without full rows:** `rauc/meta-rauc-community` (80★, MIT via
> `COPYING.MIT`, 1,035 B — **byte-identical to `uptane/meta-updater`'s**, see `N40`),
> `mendersoftware/meta-mender-community` (78★, Apache-2.0, 11,358 B, default branch **`wrynose`**),
> `uptane/ota-community-edition` (13★, MPL-2.0, 16,725 B, default branch **`v2`**),
> `CycloneDX/bom-examples` (253★, CC0-1.0 — includes worked **VEX** examples),
> `eclipse-leda/leda-distro` (21★, Apache-2.0, 11,358 B).

## 🆕 Added 2026-11-28 — **Layer O: the diagnostic-access plane (SOVD)**, 20 repos, and it was the gap under this KB's own beachhead

**Why this layer.** Layers A–N cover the AV stack, the SDV core, charging, data spaces and digital twins.
None of them covers **how a service bay talks to a software-defined vehicle**. Control grep across all
nine files: `SOVD` 0, `ISO 17978` 0, `openxc` 0, `ros2_medkit` 0, `MDD` 0. Meanwhile `intel/trends.md`
`T7` has asserted three times that aftersales is the commercial beachhead. **This layer is the plumbing
that beachhead stands on**, and it was absent.

**All 20 slugs below: `git ls-remote` live, licence byte-read from `raw.githubusercontent.com`. 0 dead.**

### 🆕 Layer O1 — Eclipse OpenSOVD (the SOVD reference stack, Rust-dominant)

ASAM SOVD is the REST/HTTP successor to UDS for SDVs; ASAM reports it is **being transferred to ISO**
(cited as **ISO 17978**) and that **SOVD 1.2.0** kicked off Nov 2025 for a **March 2028** release
(secondary: ASAM conference material). Eclipse OpenSOVD is its open implementation.

| Repo | ★ | Licence (byte-read) | Lang | Role in the stack |
|---|---|---|---|---|
| [eclipse-opensovd/opensovd](https://github.com/eclipse-opensovd/opensovd) | 50 | ✅ Apache-2.0 (9,792 B) | — | Umbrella / entry point. Start reading here. |
| [eclipse-opensovd/classic-diagnostic-adapter](https://github.com/eclipse-opensovd/classic-diagnostic-adapter) | 31 | ✅ Apache-2.0 (10,279 B) | Rust | **The commercially important one.** Fronts *legacy UDS ECUs* with a SOVD interface — i.e. it makes a mixed-age fleet addressable by one API. Pushed **2026-11-28**. |
| [eclipse-opensovd/opensovd-core](https://github.com/eclipse-opensovd/opensovd-core) | 22 | ✅ Apache-2.0 (10,176 B) | Rust | Server, client and gateway. Pushed 2026-11-28. |
| [eclipse-opensovd/odx-converter](https://github.com/eclipse-opensovd/odx-converter) | 13 | ✅ Apache-2.0 (10,279 B) | Kotlin | **ODX → MDD converter.** Decides whether a project is affordable: it reuses the OEM's *existing* ODX diagnostic data instead of re-authoring it. |
| [eclipse-opensovd/fault-lib](https://github.com/eclipse-opensovd/fault-lib) | 9 | ✅ Apache-2.0 (9,792 B) | Rust | Fault library. |
| [eclipse-opensovd/uds2sovd-proxy](https://github.com/eclipse-opensovd/uds2sovd-proxy) | 5 | ✅ Apache-2.0 (11,356 B) | Rust | Maps UDS requests onto SOVD ones. The migration component. |
| [eclipse-opensovd/mdd-ui](https://github.com/eclipse-opensovd/mdd-ui) | 2 | ✅ Apache-2.0 (10,764 B) | Rust | Viewer **and MCP server** for MDD files. The agent-facing surface — see `agents/top.md` **A1**. |
| [eclipse-opensovd/dlt-tracing-lib](https://github.com/eclipse-opensovd/dlt-tracing-lib) | 2 | ✅ Apache-2.0 (10,279 B) | Rust | DLT (AUTOSAR diagnostic log & trace) appender. |
| [eclipse-opensovd/mbedtls-rs](https://github.com/eclipse-opensovd/mbedtls-rs) | 0 | ✅ Apache-2.0 (10,259 B) | Rust | Patched Mbed TLS + Rust bindings. The transport-security dependency. |
| [eclipse-opensovd/demo](https://github.com/eclipse-opensovd/demo) | 1 | ✅ Apache-2.0 (10,279 B) | Kotlin | Runnable demos for all subprojects. The fastest honest estimate of effort. |
| [eclipse-opensovd/cicd-workflows](https://github.com/eclipse-opensovd/cicd-workflows) | 0 | ✅ Apache-2.0 (10,279 B) | Python | Reusable GitHub Actions workflows. |

🔴 **Per-repo IP clearance caveat.** 5 of the org's 17 repos carry **no `LICENSE` file**:
`cpp-bindings`, `cand-relay` (both **code**, both pushed within three weeks), `cda-addons`, `.github`,
`.eclipsefdn`. Eclipse's house convention is Apache-2.0 but clearance is per-repo — **check the repo you
vendor, not the org you found it in.**

### 🆕 Layer O2 — the most-starred SOVD implementation is **not automotive**

| Repo | ★ | Licence (byte-read) | Why it is here |
|---|---|---|---|
| [selfpatch/ros2_medkit](https://github.com/selfpatch/ros2_medkit) | 291 | ✅ Apache-2.0 (11,356 B) | **SOVD diagnostics gateway for ROS 2 robots** — faults, live data, operations, scripts. Pushed 2026-11-28. At 291★ it is **~6× the stars of the automotive reference stack's umbrella repo**. |
| [selfpatch/ros2_medkit_web_ui](https://github.com/selfpatch/ros2_medkit_web_ui) | 9 | ✅ Apache-2.0 (11,356 B) | SOVD web UI: discovery and entity hierarchies as an SPA. |
| [selfpatch/ros2_medkit_mcp](https://github.com/selfpatch/ros2_medkit_mcp) | 6 | ✅ Apache-2.0 (11,356 B) | MCP server bridging LLM agents to the SOVD REST API. |
| [MauroCerrato/sovd-lab](https://github.com/MauroCerrato/sovd-lab) | 3 | ✅ Apache-2.0 **by reference** (810 B short-form header — see `agents/top.md` **A3**) | YAML/JSON capability descriptions, `/docs` endpoint, OpenAPI specs. Useful as a *conformance fixture*. GitHub reports `NOASSERTION`; the prose read says otherwise. |

**The transferable finding:** an automotive standard's best open implementation came out of **robotics**,
and it arrived with an MCP bridge already attached. When an automotive layer looks like it has no agent
tier, **search the standard's name outside the industry** before declaring the gap.

### 🆕 Layer O3 — the vehicle-data-interface layer: BSD-3, Ford-originated, and **half of it is stale**

| Repo | ★ | Licence (byte-read) | Last push | Note |
|---|---|---|---|---|
| [openxc/openxc-android](https://github.com/openxc/openxc-android) | 248 | ✅ BSD-3-Clause (1,503 B) | 2026-08-08 | Android library for reading vehicle data from an OpenXC interface. **Maintained.** |
| [openxc/vi-firmware](https://github.com/openxc/vi-firmware) | 211 | ✅ BSD-3-Clause (1,503 B) | 2026-03-27 | Vehicle-interface firmware (PIC32, LPC1768). **Maintained.** |
| [openxc/openxc-message-format](https://github.com/openxc/openxc-message-format) | 107 | ✅ BSD-3-Clause (1,503 B) | 2026-02-05 | The JSON message-format spec. The piece you actually depend on. |
| [openxc/openxc-python](https://github.com/openxc/openxc-python) | 119 | ✅ BSD-3-Clause (1,503 B) | **2022-03-24** | ⚠️ **~4.7 years stale.** Do not plan a Python integration on it without budgeting a fork. |
| [openxc/openxc-vehicle-simulator](https://github.com/openxc/openxc-vehicle-simulator) | 71 | ✅ BSD-3-Clause (1,503 B) | **2021-03-19** | ⚠️ **~5.7 years stale.** |

All five are `Copyright (c) 2012 Ford Motor Company`. **BSD-3-Clause is the most permissive licence family
in this KB's automotive shelf** — no copyleft, no patent clause to argue about, attribution only.
See `agents/top.md` **A3** for why a name-based licence detector cannot see any of them.

### 🆕 Layer O4 — workshop / repair-side bases (small, but real and permissive)

| Repo | ★ | Licence (byte-read) | Note |
|---|---|---|---|
| [aon082910/repair-hub](https://github.com/aon082910/repair-hub) | 3 | ✅ MIT (1,065 B) | Self-hosted repair reference: vehicles, DTC lookup, wiring diagrams, estimates. Pushed 2026-11-16. |
| [srmming/repairnote-open-source](https://github.com/srmming/repairnote-open-source) | 4 | ✅ MIT (1,079 B) | Repair-shop management on Next.js + Prisma + MySQL/MariaDB. Pushed 2026-09-18. |
| [LoganCarter08/Open_CAN_Bus_Hub](https://github.com/LoganCarter08/Open_CAN_Bus_Hub) | 13 | ✅ MIT (1,068 B) | Open-source CAN-bus hub — the aftermarket hardware interface. |
| [ETSoftwareStudio/obd-scanner-android](https://github.com/ETSoftwareStudio/obd-scanner-android) | 8 | ✅ Apache-2.0 (11,356 B) | Kotlin/Compose/Hilt OBD-II scanner sample. Pushed 2026-11-22. A clean modern starting point. |
| [tronikos/elm327_obdii](https://github.com/tronikos/elm327_obdii) | 2 | ✅ Apache-2.0 (11,356 B) | Python ELM327 BLE reader. Pushed 2026-11-12. |
| [Kukun7610/Vehicle_CAN_Diagnostic_tool](https://github.com/Kukun7610/Vehicle_CAN_Diagnostic_tool) | 3 | ✅ Apache-2.0 (11,356 B) | CAN-bus diagnostic + data-logging tool. Pushed 2026-11-27. |

🔴 **What is *not* here, measured.** No permissive anchor exists for: **warranty-claim processing**
(`warranty claim` = 830 repos, top hits are ToS text spam), **mileage/odometer integrity**
(`odometer fraud detection` = **0**), **SERMI** accreditation tooling (**0**), or **parts-catalogue data**
(`tecdoc parts catalog` = 4 repos, all 0★ and unlicensed). Full table in `agents/top.md` **A5**. The
workshop *application* layer above is genuine but thin — **nothing here is Odoo-shaped**, and
`verticals/solutions.md` says so plainly.

## 🆕 Added 2026-11-24 (third pass) — **Layer L: the data-space / digital-twin plane**, 30 repos, and it was a total blind spot

A control grep for `Catena-X`, `Tractus-X`, `dataspace`, `data space` and `battery passport` returned
**0 hits across all nine files** before this pass. This is the layer the EU's **battery passport
(18 Feb 2027)** and supply-chain due-diligence duties physically land on, and it is **overwhelmingly
Apache-2.0 / MIT** — the most permissive layer this KB has yet measured.

**All licences below byte-read from `raw.githubusercontent.com`; all addresses live via `git ls-remote`
(control: fabricated slug = DEAD).**

### 🆕 Layer L1 — Dataspace connectors (the Dataspace Protocol plane)

| Repo | ★ | Licence (byte-read) | Role |
|---|---|---|---|
| [eclipse-edc/Connector](https://github.com/eclipse-edc/Connector) | **429** | ✅ Apache-2.0 (10,172 B) | **The anchor.** Eclipse Dataspace Components — reference implementation of the Dataspace Protocol (DSP) and Decentralized Claims Protocol (DCP). Pushed 2026-11-23. |
| [FraunhoferISST/DataspaceConnector](https://github.com/FraunhoferISST/DataspaceConnector) | 106 | ✅ Apache-2.0 (10,796 B) | The original IDS connector. ⏸ **Stale — last push 2022-03-31.** Historically important, superseded by EDC. Do not start here. |
| [eclipse-tractusx/tractusx-edc](https://github.com/eclipse-tractusx/tractusx-edc) | 96 | ✅ Apache-2.0 (11,356 B) | **The automotive distribution of EDC** — EDC plus Catena-X policy/identity extensions. This, not plain EDC, is the automotive starting point. |
| [FIWARE/data-space-connector](https://github.com/FIWARE/data-space-connector) | 61 | ✅ Apache-2.0 (11,356 B) | FIWARE's connector; the alternative lineage. Pushed 2026-11-23. |
| [eclipse-edc/IdentityHub](https://github.com/eclipse-edc/IdentityHub) | 46 | ✅ Apache-2.0 (10,172 B) | Verifiable-credential wallet / DCP identity. |
| [eclipse-edc/Samples](https://github.com/eclipse-edc/Samples) | 86 | ✅ Apache-2.0 (10,172 B) | Runnable EDC samples — the actual on-ramp for an engineer. |
| [eclipse-edc/FederatedCatalog](https://github.com/eclipse-edc/FederatedCatalog) | 12 | ✅ Apache-2.0 (10,172 B) | Cross-participant catalogue crawling. |
| [Prometheus-X-association/dataspace-connector](https://github.com/Prometheus-X-association/dataspace-connector) | 17 | ✅ **MIT** (1,059 B) | Non-EDC lineage, MIT. Pushed 2026-11-23. |
| [Mobility-Data-Space/mds-edc](https://github.com/Mobility-Data-Space/mds-edc) | 8 | ✅ Apache-2.0 (11,356 B) | **Mobility Data Space** EDC build — the mobility-sector sibling of Catena-X. |
| [awslabs/dataspace-connector-on-aws](https://github.com/awslabs/dataspace-connector-on-aws) | 11 | ✅ Apache-2.0 (10,141 B) | AWS reference deployment. Pushed 2026-11-21. |
| [awslabs/minimum-viable-dataspace-on-aws](https://github.com/awslabs/minimum-viable-dataspace-on-aws) | 11 | ✅ **MIT-0** (945 B) | **Minimum viable dataspace** on AWS — MIT-0 means *no attribution condition at all*. The cheapest legitimate way to stand up a demo. |

### 🆕 Layer L2 — Catena-X / Tractus-X business applications (Eclipse Tractus-X)

**Measured today: `org:eclipse-tractusx` = 83 repositories.** Secondary (IDSA): >330 active contributors,
quarterly releases. Release train naming is `R26.06`-style (read from `puris`'s dependency table).

| Repo | ★ | Licence (byte-read) | Role |
|---|---|---|---|
| [eclipse-tractusx/sldt-semantic-models](https://github.com/eclipse-tractusx/sldt-semantic-models) | 58 | 📄 CC-BY-4.0 (16,677 B, **no NC/ND**) | The Catena-X semantic models. Non-code → CC-BY is the **house convention**, not a risk. |
| [eclipse-tractusx/digital-product-pass](https://github.com/eclipse-tractusx/digital-product-pass) | 50 | ✅ Apache-2.0 (11,504 B) | **Digital Product Passport / battery passport viewer.** The direct open-source answer to the 2027 duty. ⏸ last push 2025-09-18 — verify currency before quoting. |
| [eclipse-tractusx/tractus-x-umbrella](https://github.com/eclipse-tractusx/tractus-x-umbrella) | 27 | ✅ Apache-2.0 (11,357 B) | **Umbrella Helm chart — the whole dataspace in one `helm install`.** Start demos here. Pushed 2026-11-20. |
| [eclipse-tractusx/industry-core-hub](https://github.com/eclipse-tractusx/industry-core-hub) | 26 | ✅ Apache-2.0 (11,559 B) | Data provision/consumption orchestrator; its own pitch is **"onboarding to first data exchange in days, not months"**. The highest-leverage repo for a supplier-onboarding engagement. |
| [eclipse-tractusx/puris](https://github.com/eclipse-tractusx/puris) | 21 | ✅ Apache-2.0 (11,532 B) | **PURIS** — short-term demand & capacity management. Declares compliance against named standards: **CX-0118, CX-0120, CX-0121, CX-0122, CX-0145, CX-0146, CX-0018**. Pushed 2026-11-23. |
| [eclipse-tractusx/sldt-digital-twin-registry](https://github.com/eclipse-tractusx/sldt-digital-twin-registry) | 19 | ✅ Apache-2.0 (11,357 B) | Digital Twin Registry (AAS discovery). |
| [eclipse-tractusx/traceability-foss](https://github.com/eclipse-tractusx/traceability-foss) | 17 | ✅ Apache-2.0 (11,356 B) | **Parts traceability / quality notifications** — the recall-and-defect use case. |
| [eclipse-tractusx/tractusx-sdk](https://github.com/eclipse-tractusx/tractusx-sdk) | 15 | ✅ Apache-2.0 (11,559 B) | Python SDK, published on PyPI. **The integration surface an agent should call.** Pushed 2026-11-20. |
| [SAP/ssi-dim-middle-layer](https://github.com/SAP/ssi-dim-middle-layer) | 5 | ✅ Apache-2.0 (11,356 B) | SAP's self-sovereign-identity middle layer for the Catena-X onboarding flow. |

### 🆕 Layer L3 — Asset Administration Shell (the digital-twin standard, IDTA)

The AAS is **the** industrial digital-twin metamodel, and this sub-layer is **MIT-dominant**:

| Repo | ★ | Licence (byte-read) | Role |
|---|---|---|---|
| [admin-shell-io/aasx-package-explorer](https://github.com/admin-shell-io/aasx-package-explorer) | **139** | ✅ Apache-2.0 (**75,733 B**) | The reference AAS authoring tool. API said `NOASSERTION`; the file is a 75 KB **bundled-dependency notice** — a *long* file is the mirror image of the `sovity` trap. ⏸ last push 2024-04-16. |
| [eclipse-basyx/basyx-python-sdk](https://github.com/eclipse-basyx/basyx-python-sdk) | 108 | ✅ **MIT** (1,086 B) | Eclipse BaSyx Python SDK. Pushed 2026-11-23. |
| [admin-shell-io/submodel-templates](https://github.com/admin-shell-io/submodel-templates) | 95 | 📄 CC-BY-4.0 (18,649 B, no NC/ND) | The official submodel templates. Pushed 2026-11-20. |
| [FraunhoferIOSB/FAAAST-Service](https://github.com/FraunhoferIOSB/FAAAST-Service) | 94 | ✅ Apache-2.0 (11,356 B) | **FA³ST** AAS runtime — the Java server alternative to BaSyx. Pushed 2026-11-23. |
| [eclipse-basyx/basyx-java-server-sdk](https://github.com/eclipse-basyx/basyx-java-server-sdk) | 84 | ✅ **MIT** (1,024 B) | The AAS server most deployments actually run. Pushed 2026-11-23. |
| [admin-shell-io/aas-specs-metamodel](https://github.com/admin-shell-io/aas-specs-metamodel) | 78 | 📄 CC-BY-4.0 (18,650 B, no NC/ND) | The metamodel specification itself. |
| [eclipse-basyx/basyx-aas-web-ui](https://github.com/eclipse-basyx/basyx-aas-web-ui) | 35 | ✅ **MIT** (1,081 B) | Web UI for browsing twins. Pushed 2026-11-23. |
| [admin-shell-io/aas-test-engines](https://github.com/admin-shell-io/aas-test-engines) | 30 | ✅ Apache-2.0 (11,356 B) | **Conformance test engines** — turns "we support AAS" into a test report. |
| [admin-shell-io/aas-specs-api](https://github.com/admin-shell-io/aas-specs-api) | — | 📄 CC-BY-4.0 (18,650 B, no NC/ND) | The IDTA **Part 2 API** specs; the required input for `SAP/aas-mcp-server` (tag `v3.2.0`). |

### 🆕 Layer M — one genuine foundational gap closed: the **map format**

| Repo | ★ | Licence (byte-read) | Role |
|---|---|---|---|
| [fzi-forschungszentrum-informatik/Lanelet2](https://github.com/fzi-forschungszentrum-informatik/Lanelet2) | **979** | ✅ **BSD-3-Clause** (1,476 B) | **Lanelet2** — the HD-map library and format that **Autoware consumes**. This KB has carried Autoware since cycle 2 and `HD map` appeared in 11 lines of prose, yet **`Lanelet2` had 0 mentions**: the map layer under the AV stack was never named. BSD-3 (default branch `master`). |

> **Method note on how this was missed for 9 passes:** the gap was not a supply gap, it was a
> **vocabulary** gap. The KB searched for `HD map` (a *description*) and never for `Lanelet2` (the
> *artefact name*). Same failure shape as the `automotive`-word finding (**N16**) and the `CarDash`
> finding — **search the name of the thing, not the category it belongs to.**

### 🔴 Layer N — the CAN **intrusion-detection** layer: measured, and it has essentially no permissive anchor

`automotive intrusion detection` → 114 repos; the **entire** top tier by stars is 12★ and below, and
licence-bearing rows are almost absent:

| Repo | ★ | Licence (byte-read) | Verdict |
|---|---|---|---|
| [lorenzo9uerra/CAN-IDSs-on-the-ROAD](https://github.com/lorenzo9uerra/CAN-IDSs-on-the-ROAD) | 12 | ✅ **MIT** (1,070 B) | **The only permissive, licensed CAN-IDS repo found.** Benchmarks CAN IDSs on the ROAD dataset. Pushed 2026-09-30. |
| `sececter/CAN-control` | 6 | ⚠️ GPL-3.0 | Copyleft, and stale since 2017. |
| 4 further CAN-IDS repos at 3–6★ | — | 🔴 **no licence** | `dankimh/…LSTM`, `Mostafa-Noshy/CAN_intrusion`, `Zhou-CyberSecurity-AI/CAN-BERTtoDNN`, `AlCodes808/CAN-Bus-Sentinel-IDS`. |

**This extends this KB's layered-licence-risk finding to a third layer.** Diagnostics = permissive
throughout; V2X/C-ITS = no permissive anchor (later corrected, see `agents/top.md` W1); **intrusion
detection = one MIT repo at 12★ and nothing else.** R155 requires a CSMS and detection capability, so
**the IDS layer must be quoted as build-from-scratch or commercial-licensed — never as "build on open source."**

### 🔴 The insurance-telematics / UBI layer: **no open-source anchor exists**

`usage based insurance` and `insurance telematics` both return **Damoov's commercial SDK wrappers** as the
top results (`Mobile-Telematics/TelematicsApp-Android` 76★, iOS 40★, Flutter 25★) — byte-read as
**"Damoov Service Terms"**, a commercial agreement, not a licence. Everything else in the top tier is
Kaggle-competition code (2016) or unlicensed student work. **Declared gap, with the reason: the UBI layer
is a commercial-SDK market, not an open-source one.**

### ✅ Fairness re-probe — and the short-query rule holds for a **third** time

Per the standing rule that *"a 0-repos cell is a claim about the instrument until a short query has been
tried"*, this pass deliberately re-probed its own negative:

| Query | Terms | Result |
|---|---|---|
| `manufacturing quality inspection license:apache-2.0` | 4 | **2 repos**, both 1★ |
| `defect detection license:apache-2.0` | 3 | **210 repos** |
| `visual inspection license:mit` | 3 | **398 repos** |
| `anomaly detection license:apache-2.0` | 3 | **1,525 repos** — top row [open-edge-platform/anomalib](https://github.com/open-edge-platform/anomalib) at **6,420★**, Apache-2.0, pushed 2026-11-21 |

**Had this pass written its 4-term result down, it would have published a fabricated gap** over a layer
whose anchor has 6,420 stars and was already in this KB (Layer G). Third confirmation; the rule is now
load-bearing and should be applied to every `0-repos` cell in this fleet.

## 🆕 Added 2026-11-24 — the EV/battery gap is CLOSED, and it was the **industry word** again (third instance)

**This KB has carried `EV / battery AI = 0 repos` since 2026-11-19.** It is not a gap. The anchors are
mature, permissive, maintained — and **neither of them says "automotive" anywhere in its pitch**, which
is exactly the failure mode trend **N16** named for the plant floor. *That makes three: plant-floor
inspection (N16), EV/battery (here), and the assurance tool tier (Layer I below). The industry word is
this KB's single biggest discovery defect.*

### 🆕 Layer H — EV / battery modelling and management

| Repo | Licence (byte-read) | ★ | Pushed | Why it is here |
|---|---|--:|---|---|
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | **BSD-3-Clause** — `LICENSE.txt`, 1,494 B, *"Copyright (c) 2018, the PyBaMM team"* | **1,742** | **2026-11-23** | **The anchor of this layer.** Fast, flexible **physics-based** battery models (DFN/P2D, SPM, SPMe) in Python. Permissive, actively maintained, the de-facto standard in battery simulation. For range, degradation, thermal and fast-charge work this is the base — **do not start from a dissertation notebook.** |
| [foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2) | **BSD-3-Clause (software)** + **CC-BY-4.0 (hardware & docs)** — split grant, byte-read `LICENSE.md`, 1,185 B | **512** | 2026-10-08 | **The only automotive-grade open BMS platform found.** From **Fraunhofer IISB (Erlangen, Germany)** — free, open, flexible BMS *hardware and software* platform. EMEA-origin. See the split-grant note below before quoting it. |
| [patman15/BMS_BLE-HA](https://github.com/patman15/BMS_BLE-HA) | **Apache-2.0** — index-reported | 380 | 2026-11-22 | Monitors BLE battery-management systems from ~20 vendors. **Not automotive-grade** — a Home Assistant integration — but it is the broadest open **BMS protocol corpus** in existence, which is the expensive part of any pack-diagnostics build. |
| [fl4p/batmon-ha](https://github.com/fl4p/batmon-ha) | **MIT** — index-reported | 536 | 2026-11-23 | Same shape: JK, JBD, Daly, ANT, SOK, Supervolt BMS over Bluetooth. Pair with the row above as a **protocol reference**, not a product base. |
| [FrankSuperG/electrochemical-battery-model-atlas](https://github.com/FrankSuperG/electrochemical-battery-model-atlas) | **CC-BY-4.0** — index-reported ⚠️ *docs licence, not a software grant* | 51 | 2026-09-23 | Curated index of open electrochemical battery models with reproducibility notes. Use it to **choose** a model; it is not code you ship. |

#### 🔴 foxBMS is a **split grant**, and one line in it is a *request*, not a condition

Its `LICENSE.md` is three distinct things and a client diligence report must separate them:

1. **Software → BSD-3-Clause.** Permissive. Ship it.
2. **Hardware & documentation → CC-BY-4.0.** Attribution required; fine for schematics and docs.
3. **A trademark courtesy:** *"We kindly request you to use one or more of the following phrases…
   'This product uses parts of foxBMS®'."* **This is a request, not a licence condition** — it sits
   under *"Further Information"*, outside both grants, and uses "kindly request".

**New rule for this KB: distinguish an obligation from a request when reading a grant file.** Writing
foxBMS up as "BSD-3 with an attribution requirement" would over-constrain a client for no legal reason.
Writing it up as plain BSD-3 would miss that the docs are CC-BY. Both halves have to be said.

### 🆕 Layer I — The assurance / V-cycle tool tier (what **P14** was missing)

**P14 (the assurance artefact factory) has until now rested entirely on agent skill suites.** Skills
generate documents; they do not *check* code against a standard. These four do, they are all permissive,
and none of them markets itself as automotive:

| Repo | Licence (byte-read) | ★ | Pushed | Why it is here |
|---|---|--:|---|---|
| [github/codeql-coding-standards](https://github.com/github/codeql-coding-standards) | **MIT** — `LICENSE.md`, 1,062 B, *"Copyright (c) 2022 GitHub"* | **235** | 2026-11-20 | **The highest-value row in this section.** CodeQL queries and libraries implementing **MISRA C/C++ and AUTOSAR C++14** coding standards — maintained by **GitHub itself**. This turns "we comply with MISRA" from a consultant's assertion into **CI output**. Drops straight into **P14** as the automated-evidence leg. |
| [useblocks/sphinx-needs](https://github.com/useblocks/sphinx-needs) | **MIT** — `LICENSE`, 1,076 B, *"useblocks GmbH"* | **329** | 2026-11-23 | Requirements, specifications and **traceability links** as Sphinx objects — docs-as-code for the ISO 26262 work-product chain. The traceability matrix an auditor asks for, generated from the repo. EMEA-origin (Germany). |
| [QuantumLeaps/spexygen](https://github.com/QuantumLeaps/spexygen) | **MIT** — `LICENSE`, 1,160 B | 43 | 2026-11-19 | Traceable specifications via Doxygen — bidirectional requirement↔code↔test links. The lighter-weight alternative to the row above when the codebase is C/C++ and already Doxygen'd. |
| [WinterLabsHQ/maisha](https://github.com/WinterLabsHQ/maisha) | **MIT** — `LICENSE`, 1,392 B | 8 | 2026-11-20 | **MISRA C / CERT C / BARR-C compliance for embedded C — explicitly "the vendor-neutral alternative."** ⚠️ **8★ and a month old.** Recorded because the *category* (open MISRA checking) was previously empty except for the GitHub row; watch it. |

**Why this tier is strategically interesting:** the automotive assurance-tool market is dominated by
paid static analysers. A **permissive MISRA/AUTOSAR checker maintained by GitHub** changes the quote for
every ISO 26262 engagement — the evidence pipeline becomes a configuration deliverable rather than a
licence resale.

### 🆕 Layer J additions — AUTOSAR/ARXML and diagnostics, and a Tier-1 tool vendor shipping MIT

| Repo | Licence (byte-read) | ★ | Pushed | Why it is here |
|---|---|--:|---|---|
| [vectorgrp/XCPlite](https://github.com/vectorgrp/XCPlite) | **MIT** — `LICENSE`, 1,082 B, *"Copyright (c) 2026 **Vector Informatik GmbH**"* | **271** | 2026-11-21 | **The notable one.** ASAM **XCP** on Ethernet, published under MIT by **Vector Informatik** — the Tier-1 measurement/calibration tool vendor. The calibration layer was assumed vendor-locked (`TSMaster` is LGPL-2.1 and gated). It is not: the protocol implementation is MIT from the incumbent itself. |
| [mdabrowski1990/uds](https://github.com/mdabrowski1990/uds) | **MIT** — `LICENSE`, 1,074 B | 154 | 2026-11-23 | **UDS (ISO 14229)** in Python with a common API across transports. Joins `python-udsoncan` as a second permissive UDS implementation — **P23**'s fully-permissive diagnostics bench now has a choice, which matters for a client that must avoid a single-maintainer dependency. |
| [girishchandranc/autosarfactory](https://github.com/girishchandranc/autosarfactory) | **MIT** — `LICENSE`, 1,097 B | 132 | 2026-11-12 | Python package to **read/create/modify AUTOSAR ARXML** as objects. Direct input to **P25** (ARXML as data). |
| [DanielT/autosar-data](https://github.com/DanielT/autosar-data) | **MIT** — `LICENSE-MIT`, 1,080 B ⚠️ *filename is `LICENSE-MIT`, Rust dual-licence convention — check for a parallel `LICENSE-APACHE`* | 70 | 2026-11-15 | Rust crate for ARXML. The performant option for **P25** when the ARXML set is large enough that Python object graphs stop being viable. |
| [I-CAN-hack/automotive](https://github.com/I-CAN-hack/automotive) | **MIT** — `LICENSE`, 1,067 B | 109 | 2026-11-17 | Rust crate with **Python bindings** — CAN communication, UDS, diagnostics. The bridge row: Rust performance with a Python surface for the agent layer. |
| [AKJ7/CANExplorer](https://github.com/AKJ7/CANExplorer) | **MIT** — `LICENSE.md`, 1,060 B | 223 | 2026-11-22 | CAN bus GUI and toolkit, actively maintained. |
| [CANnectivity/cannectivity](https://github.com/CANnectivity/cannectivity) | **Apache-2.0** — `LICENSE`, 11,357 B | 206 | **2026-11-23** | Hardware-agnostic **USB-to-CAN adapter firmware** (Zephyr-based). Closes the last proprietary link in **P23**: the interface *hardware firmware* is now permissive too, so the bench is open end to end — host library, protocol, and dongle. |
| [nickn17/evDash](https://github.com/nickn17/evDash) | **MIT** — `LICENSE`, 1,065 B | 186 | 2026-11-17 | **EV** dashboard for dev boards over OBD2-BLE4 or CAN — Hyundai/Kia/Renault EV PIDs. The EV-specific counterpart to Layer J's ICE-oriented tools, and a rare source of **real pack-level PID maps**. |
| [nopnop2002/Arduino-STM32-CAN](https://github.com/nopnop2002/Arduino-STM32-CAN) | **MIT** — index-reported | 282 | 2026-11-23 | CAN examples for Arduino STM32 cores. Bench-rig plumbing. |

### 🆕 Layer K — Plant-floor asset operations (extends Layer G)

| Repo | Licence (byte-read) | ★ | Pushed | Why it is here |
|---|---|--:|---|---|
| [IBM/AssetOpsBench](https://github.com/IBM/AssetOpsBench) | **Apache-2.0** — `LICENSE`, 11,357 B | **2,483** | 2026-11-21 | **Industry 4.0 benchmark *and* framework for building, orchestrating and evaluating agents for asset operations** — IBM-maintained, 2,483★. This is **P15**'s "buy the harness, not the model" argument applied to the plant floor instead of the vehicle. Pairs with `anomalib` (Layer G) as the evaluation half. |
| [kokikwbt/predictive-maintenance](https://github.com/kokikwbt/predictive-maintenance) | **MIT** — index-reported | 177 | 2026-11-10 | Curated **datasets** for predictive maintenance. The data half of the above — and see **N17**'s warning: a dataset grant is a separate axis from the code grant. |
| [BaronTrump/AutoPartVision](https://github.com/BaronTrump/AutoPartVision) | **Apache-2.0** — index-reported | **1** | ⏸ 2026-06-17 | ⚠️ **1★.** Real-time defect inspection for **auto-parts lines** (RF-DETR/YOLOX + instance segmentation + ByteTrack). Listed **only** to document that it is the *entire* purpose-built population — see the licence-filtered measurement in `repos/trending.md`. **The finding is the count, not the repo.** |

### 🆕 Fleet — one addition

| Repo | Licence (byte-read) | ★ | Pushed | Why it is here |
|---|---|--:|---|---|
| [traccar/traccar-web](https://github.com/traccar/traccar-web) | **Apache-2.0** — `LICENSE.txt`, 11,358 B | **1,207** | **2026-11-23** | The web dashboard for Traccar (8,179★, Apache-2.0, 200+ device protocols — already held). Recorded separately because **the server and the UI are different repositories with different clone targets**, and **P5** deploys both. Takes the fleet-telematics layer from 2 repos to 3. |

### 🔴 Licence rejections this pass — five, and the biggest one is the most dangerous

| Repo | ★ | Licence (byte-read) | Verdict |
|---|--:|---|---|
| [Serial-Studio/Serial-Studio](https://github.com/Serial-Studio/Serial-Studio) | **7,335** | **Dual: `GPL-3.0-or-later` OR `LicenseRef-SerialStudio-Commercial`**, `LICENSE.md` 2,332 B | ⛔ **Not permissive, and the trap is the structure.** Telemetry dashboard (UART/BLE/MQTT/Modbus/**CAN**) — exactly what a vehicle-bench dashboard needs, and 7,335★ means clients *will* raise it. **The SPDX header of each individual file is authoritative**, declared per-file or via `REUSE.toml`. Default build (`BUILD_GPL3=ON`) is **GPLv3**. "Pro module" files are **proprietary-only** and the published binaries ship under an EULA, not the GPL. **Per-file licence determination required — budget it or decline it.** |
| [stuartpittaway/diyBMSv4](https://github.com/stuartpittaway/diyBMSv4) | **1,145** | **CC-BY-NC-SA-2.0-UK**, `LICENSE` 1,431 B | ⛔ **Non-commercial.** The most-starred DIY BMS. 1,145★ makes it a likely client suggestion for Layer H; it cannot be used commercially at all. |
| [openremote/core](https://github.com/openremote/core) | **2,185** | **AGPL-3.0**, `LICENSE.txt` **172,958 B** | ⛔ IoT platform pitched as "100% open-source"; the grant is **AGPL** — network copyleft. Excluded from the fleet layer. *(Note the 172 KB file: it is the licence plus a bundled third-party notices appendix — size alone does not identify a grant, read the opening lines.)* |
| [iUnreallx/ReDrive](https://github.com/iUnreallx/ReDrive) | 158 | **GPL-3.0**, `LICENSE` 682 B | ⛔ Open-source OBD2 dashboard, actively pushed. Copyleft — excluded from **P23**/**P24**. |
| [Lularible/from-sand-to-ruts](https://github.com/Lularible/from-sand-to-ruts) | 96 | **CC-BY-NC-ND-4.0**, `LICENSE` 19,121 B | ⛔ **The worst grant shape in this KB: non-commercial *and* no-derivatives.** A 33-chapter panorama of automotive embedded computing — genuinely good onboarding material that **cannot be excerpted, adapted or used commercially**. Link to it; never copy from it. |

#### 🔴 Two licence-detector facts learned this pass

1. **A grant file may be spelled `LICENCE`.** [Lyric0620/ETSAuto](https://github.com/Lyric0620/ETSAuto)
   (184★) is **MIT** — byte-read from `LICENCE`, 1,067 B, British spelling. A probe list of
   `LICENSE / LICENSE.md / LICENSE.txt / COPYING` reports **"no licence"** on an MIT repo. **`LICENCE`
   is now in this KB's probe list** (as is `LICENSE-MIT`, per `autosar-data` above).
2. **Licence is per-repository, not per-author.** `christoph2/pyxcp` is **LGPL-3.0** (283★) while
   `christoph2/pyA2L` is **GPL-2.0** (179★) — same maintainer, same ASAM domain, two different
   copyleft grants, neither usable. Never infer one repo's licence from a sibling's.

#### ⏸ Two MIT repos that are live, permissive and **stale** — stars are not maintenance

[vietanhdev/open-adas](https://github.com/vietanhdev/open-adas) — **MIT** (`LICENSE`, 1,073 B), **509★**,
pushed **2023-10-24**. [Lyric0620/ETSAuto](https://github.com/Lyric0620/ETSAuto) — **MIT**, 184★, pushed
**2024-03-12**. Both are live and permissively licensed; both have been untouched for 2–3 years. They
belong in a KB as *reference architectures* and nowhere near a proposal as a base. **This is the same
freshness trap recorded on 2026-11-21 for VIA-AI, arriving through a different door: there the listicle's
year misled, here the star count does.**

## 🆕 Added 2026-11-21 (third pass, 13:40Z) — Layer G: the plant floor, a gap this KB has carried at **zero repos for five passes**

**This closes the longest-standing supply gap in this KB.** Every prior pass measured
`plant-floor / manufacturing quality AI = 0 repos` and moved on. The gap was an artefact of **where we
were looking**: five passes searched `automotive` + `AI` + `agent`, and the plant-floor stack does not
describe itself as automotive at all — it is **industrial anomaly detection**, and it is mature,
permissive and maintained.

This matters disproportionately for this industry because **manufacturing is where the non-AV automotive
money is**, and it is the one automotive layer with a serious installed base in **every** region
including LATAM (see `intel/market.md` → Opportunities by region).

### 🆕 Layer G — Industrial visual inspection / anomaly detection (the plant-floor layer)

| Repo | Licence (byte-read) | ★ | Pushed | Why it is here |
|---|---|--:|---|---|
| [open-edge-platform/anomalib](https://github.com/open-edge-platform/anomalib) | **Apache-2.0** — `LICENSE`, 11,357 bytes, canonical | **6,414** / 1,047f | **2026-11-20** | **The anchor of this layer, and the only production-grade one.** Intel-maintained library of 20+ industrial anomaly-detection algorithms (PatchCore, PaDiM, EfficientAD…) with OpenVINO export. **Pushed yesterday**, 1,047 forks. For paint, weld, panel-gap and battery-module inspection this is the base to start from rather than build. ⚠️ **Read the dataset warning below before quoting a benchmark number.** |
| [sundyCoder/DEye](https://github.com/sundyCoder/DEye) | **Apache-2.0** — `LICENSE`, 11,357 bytes, canonical | 885 / 367f | ⚠️ **2023-03-14** | Surface-defect inspection, semiconductor-oriented. **Dormant 3.5 years — reference only, do not propose it as a base.** Listed because 885★/367f means client teams will have heard of it and will ask. |
| [awslabs/sagemaker-defect-detection](https://github.com/awslabs/sagemaker-defect-detection) | **Apache-2.0** — `LICENSE`, 10,142 bytes, canonical | 62 / 25f | ⚠️ **2022-12-21** | Supervised bounding-box defect detection on steel surfaces (NEU dataset). **Dormant 4 years and AWS-coupled** — useful as an architecture reference for a SageMaker-hosted client, not as a starting point. Default branch is `mainline`, not `main`. |

**The honest shape of this layer: one live anchor and two dormant references.** That is a finding, not a
shortfall — it means an engagement standardises on `anomalib` and treats everything else as prior art.

### 🔴 The dataset-licence trap, and it is the new error class from this pass

**`anomalib` is Apache-2.0. Its benchmark dataset is not.** **MVTec AD** — the dataset essentially every
industrial-anomaly-detection paper and tutorial reports against — is **CC BY-NC-SA 4.0: non-commercial.**

The code licence and the data licence are **independent axes**, and for an AI repo **the data licence is
usually the binding one**:

- ✅ Using `anomalib`'s **code** in a client deliverable: permitted by Apache-2.0.
- 🔴 Shipping **weights trained on MVTec AD** to a paying client: **commercial use of an NC dataset.**
- 🔴 Quoting an **MVTec AD benchmark number** in a commercial proposal: the same problem, and it is the
  form the mistake actually takes, because the benchmark table is the first thing a proposal copies.
- ✅ The clean path: train on **the client's own line images**, which is what the engagement should be
  doing anyway. The NC dataset is for *method selection*, never for the delivered model.

**Generalise this across every KB in this fleet:** a permissive SPDX on the repo says **nothing** about
the corpus the model was fitted to. Byte-reading `LICENSE` — the discipline this KB already enforces —
**does not catch this at all**, because the trap is not in `LICENSE`.

### 🔄 Two NOASSERTION rows resolved — and the resolution was already in `compose/patterns.md` P19

An internal inconsistency found by cross-reading this file against P19: **P19 records the byte-read answer
for both of these, while the rows below still tell the reader to "settle before any use."** A reader of
`foundations.md` was getting worse advice than a reader of `patterns.md`. Both rows are corrected in
place in Layer A / Layer 2 below, and the answers are:

| Repo | GitHub SPDX | Byte-read grant | What it means |
|---|---|---|---|
| [AtsushiSakai/PythonRobotics](https://github.com/AtsushiSakai/PythonRobotics) | `NOASSERTION` | **MIT** — `LICENSE`, 1,170 bytes, *"The MIT License (MIT)"* | ✅ **Usable. Settled, not pending.** The largest repo in this file (**30,951★**) is cleanly permissive. |
| [autoas/as](https://github.com/autoas/as) | `NOASSERTION` | **Dual: GPL-3.0 OR Commercial** — `LICENSE`, 1,299 bytes, *"Dual License: GPLv3 and Commercial"*, © 2025 Parai Wang | 🔴 **Not usable under GPLv3 for proprietary client work — but a commercial grant exists and is offered by the author.** The "settle it" step is a **procurement conversation**, not a licence investigation. For the only substantial open AUTOSAR BSW, that is worth knowing before it is written off. |

### 🆕 The mechanism behind `NOASSERTION`, measured twice this pass — and it inverts the signal

Both NOASSERTION cases above are **verbatim licence text made non-matching by appending honest
information**. GitHub's classifier is near-exact-match, so *any* insertion drops the file to
`NOASSERTION`:

- `PythonRobotics` inserts a **contributors URL** after the copyright line.
- `MayankGangwal-code/ev-battery-soc-estimation` (probed this pass) appends a **dataset attribution**:
  *"The processed data in `data/` is derived from 'LG 18650HG2 Li-ion Battery Data' … Mendeley Data,
  doi:10.17632/cp3473x7xv.3, licensed CC BY 4.0."* Its MIT text is otherwise byte-identical to a
  canonical MIT file that GitHub classifies correctly.

**So `NOASSERTION` correlates with conscientious authorship, not with licence risk** — the careless
repos in this KB have **no licence file at all** and classify as `NONE`, not `NOASSERTION`. Sharpen the
standing rule: **`NOASSERTION` is not merely "a pointer" — it is frequently a pointer to a
*dataset* attribution**, which is exactly the axis the section above shows `LICENSE` cannot cover.

---

## 🆕 Added 2026-11-21 (second pass, verification 12:45Z) — one new reference repo, and the shelf re-measured

**This pass verified the 09:55Z base rather than rewriting it.** All 188 repo URLs across the eight files
were re-probed; **185 live, 3 dead — the same 3 already recorded as dead, none of them a recommendation.**
Every licence cell that disagreed with GitHub's measured SPDX was byte-read: **20 disagreements, 0 real
errors.** Details in `agents/top.md` §V1.

### 🆕 New reference repo — the survey layer gains a university-authored index

| Repo | Licence | ★ / forks | What it is |
|---|---|--:|---|
| 🆕 [TUM-AVS/FM-AD-Survey](https://github.com/TUM-AVS/FM-AD-Survey) | **Apache-2.0** — `LICENSE` byte-read 2026-11-21, **11,337 bytes, full canonical text** | **249★** | **Foundation-models-for-autonomous-driving survey from TU Munich's Autonomous Vehicle Systems chair (TUM-AVS).** Pushed **2026-11-19**, so it is tracking the layer in near-real time. **Prefer it over the anonymous `awesome-*` lists in "Index repos to track" below for anything client-facing**: it is attributable to a named academic group, which matters when a survey is the citation under a recommendation. Pair with `Thinklab-SJTU/Awesome-LLM4AD` (Apache-2.0, 1,906★) for breadth. |

### 🔴 This pass strengthens the standing warning about LICENSE-file-only probes — with a third example

The note below already records that `TrampolineRTOS/trampoline` and `navariltd/Fleet-Management-System`
state their grants outside a `LICENSE` file. **A third and sharper case was found this pass:**
**`autowarefoundation/autoware-safety-island` carries a full 10,894-byte Apache-2.0 text in
`license.rst`** — invisible to a probe of `LICENSE*`/`LICENCE`/`COPYING`/`NOTICE` across `main`,
`master` and `develop` (**18/18 404s**), and invisible to GitHub's matcher (`NOASSERTION`) because it is
reStructuredText. **Add `license.rst` and `LICENSE.rst` to every future probe list.** The existing row
for that repo already named `license.rst` as its evidence — **the base was right and the probe was wrong.**

### 🔴 Negative results settled 2026-11-21 (verification pass) — do not re-search these

- **No permissive dealership ERP/CRM exists — 7th consecutive negative.** Re-measured this pass:
  `Dolibarr/dolibarr` **GPL-3.0** (7,889★), `YetiForceCompany/YetiForceCRM` **`NOASSERTION`, unpushed
  since 2024-09-13**, `SuiteCRM` did not resolve. **`open-mercato/open-mercato` (MIT, 1,953★, pushed
  2026-11-21) is the only permissive option and it is a framework, not a dealership product.**
- **Two aggregator-sourced candidates evaporated under verification:** `SpaceDrive` (named as a CVPR 2026
  driving project) **resolves to no repository at all**, and the `carlover` slug cited by an ecosystems
  aggregator **does not exist** — the only matches are 0–3★ unlicensed projects. **Aggregator listings
  name papers and dead slugs as if they were repos; resolve the slug before writing the row.**
- **`huggingface.co`, `eur-lex.europa.eu`, `unece.org` and `www.federalregister.gov` are all DNS-dead from
  this environment — re-probed and re-confirmed this pass (6th consecutive).** Model **weights** licences
  therefore remain unverifiable here by construction. This is a channel limit, not a research gap.

---


## 🆕 Added 2026-11-21 — the canonical perception/benchmark layer, with honest dormancy labels

> **Verification:** `git ls-remote` for liveness, `raw.githubusercontent.com` for the byte-read licence,
> `gh api -X GET search/repositories` for stars/forks/`pushed_at`/`archived`. All first-hand.
> See `agents/top.md` → *"What changed on 2026-11-21"* for the channel table.

This base was strong on **stacks** (Autoware, Apollo, openpilot), **SDV middleware** (Eclipse) and
**bus tooling**, and thin on the **perception and benchmark repos that every ADAS engagement actually
reads**. Those are added here — **with the dormancy stated, because most of them are dormant, and that
is the finding.**

### 🆕 Layer F — Canonical perception, benchmark and dataset repos

| Repo | Licence (byte-read) | ★ | Last push | Liveness | What it is |
|---|---|--:|---|---|---|
| [waymo-research/waymo-open-dataset](https://github.com/waymo-research/waymo-open-dataset) | **Apache-2.0 *except* `src/waymo_open_dataset/wdl_limited`** (API: `NOASSERTION`) | 3,438 | 2026-01-08 | ⚠️ Slow | The reference AV dataset devkit. **Use the code, avoid that one directory**, treat the dataset as separately licensed. |
| [fundamentalvision/BEVFormer](https://github.com/fundamentalvision/BEVFormer) | **Apache-2.0** | 4,652 | 2024-08-15 | 🔴 **Dormant 2+ yrs** | Camera-only BEV perception (ECCV 2022). Still the most-cited BEV baseline — **read it, do not depend on it.** |
| [PJLab-ADG/SensorsCalibration](https://github.com/PJLab-ADG/SensorsCalibration) | **Apache-2.0** | 3,261 | 2024-06-17 | 🔴 **Dormant** | OpenCalib multi-sensor calibration toolbox. Calibration maths does not rot as fast as frameworks — **highest-value dormant repo here.** |
| [OpenDriveLab/End-to-end-Autonomous-Driving](https://github.com/OpenDriveLab/End-to-end-Autonomous-Driving) | **MIT** | 3,730 | 2025-07-02 | ⚠️ Slow | The E2E survey + curated paper list (IEEE T-PAMI 2024). MIT, so quotable in client material. |
| [hustvl/YOLOP](https://github.com/hustvl/YOLOP) | **MIT** | 2,258 | 2023-10-20 | 🔴 **Dormant 3 yrs** | Panoptic driving perception — detection + drivable area + lane in one head. Small, MIT, easy to port. |
| [daohu527/dig-into-apollo](https://github.com/daohu527/dig-into-apollo) | **MIT** | 2,457 | 2026-02-03 | ✅ Live-ish | Apollo architecture notes. **The fastest way to onboard an engineer onto Apollo** without reading 27k★ of C++. |
| [zhulf0804/3D-PointCloud](https://github.com/zhulf0804/3D-PointCloud) | 🔴 **No licence file** (API: `NONE`) | 2,949 | 2024-08-30 | 🔴 Dormant | Point-cloud papers/datasets index. **No grant — read-only reference, do not vendor it.** |
| [Ly0n/awesome-robotic-tooling](https://github.com/Ly0n/awesome-robotic-tooling) | **CC0-1.0** | 3,924 | 2023-11-20 | 🔴 Dormant | Robotics/AD tooling list. CC0 means **reusable verbatim** in internal docs. |
| [microsoft/AutonomousDrivingCookbook](https://github.com/microsoft/AutonomousDrivingCookbook) | **MIT** | 2,440 | 2025-08-25 | 🔴 **ARCHIVED** | Archived by Microsoft (`archived: true`). Tutorials only. **Listed so nobody proposes it as a base.** |

**Read this layer as a warning, not a shopping list.** Seven of the nine have not been pushed in over a
year; one is formally archived. The automotive perception commons is **largely frozen research code**,
while the *live* investment has moved to end-to-end/VLA models and the Autoware/Apollo stacks already in
this base. For an engagement that means: **take algorithms and calibration maths from Layer F; take
runnable infrastructure from Layers A–E and the stacks.** Proposing BEVFormer as a 2026 production base
would be a mistake this table exists to prevent.

### 🔄 Licence cells filled by byte-read this pass

| Repo | ★ | API `license.spdx_id` | **Byte-read grant** |
|---|--:|---|---|
| [AtsushiSakai/PythonRobotics](https://github.com/AtsushiSakai/PythonRobotics) | 30,954 | `NOASSERTION` | **MIT** — *"The MIT License (MIT)"* |
| [COVESA/vss-tools](https://github.com/COVESA/vss-tools) | 81 | `MPL-2.0` | **MPL-2.0** (was *"not read this pass"* here) |
| [autoas/as](https://github.com/autoas/as) | 965 | `NOASSERTION` | **GPL-3.0 OR Commercial (dual)** |
| [openremote/fleet-management](https://github.com/openremote/fleet-management) | 51 | `NOASSERTION` | **AGPL-3.0** |

**`PythonRobotics` at 30,954★ is plain MIT and the API could not say so.** That single row is the
argument for byte-reading licences in this base rather than trusting an SPDX field.

### 🔴 Negative results settled 2026-11-21 — do not re-search these

- **`xtuple/xtuple` is gone** (404 via `git ls-remote`). Any ERP shortlist citing XTuple is stale.
- **No open-source dealership DMS exists.** See `verticals/solutions.md` and `agents/top.md` §7.
- **No LATAM-origin automotive foundation repo** surfaced across four region-scoped searches.
- **18 of 170 live repos serve no LICENSE file.** All already labelled correctly in this base; two
  (`TrampolineRTOS/trampoline`, `navariltd/Fleet-Management-System`) carry grants stated only in the
  README/source headers, so **a LICENSE-file-only probe would wrongly downgrade them.**

---

## 🆕 Added 2026-11-19 — four layers this KB did not have: SDV middleware, bus tooling, the openpilot ecosystem, and assurance

> **Verification:** every row below was re-queried by exact `repo:owner/name` through
> `gh api -X GET search/repositories` (the GitHub REST API), so licence SPDX IDs, stars, forks and push
> dates are **first-hand API fields**. 39 of 39 resolved. `curl` to `github.com`/`api.github.com` is
> **HTTP 403** (host policy); LICENSE files were settled via `raw.githubusercontent.com`.

### 🆕 Layer A — SDV middleware and in-vehicle plumbing (Apache-2.0 / MIT / BSD, all battle-tested)

This KB had Eclipse S-CORE, Kuksa, Velocitas and Ankaios. It was **missing the transport and build
layers underneath them**, which is where most SDV integration hours actually go.

| Repo | Licence | ★ / forks | Why it is foundational |
|---|---|--:|---|
| [nanomq/nanomq](https://github.com/nanomq/nanomq) | **MIT** | **2,666★** / 325f | *"Ultra-lightweight and blazing-fast Messaging Bus/MQTT Broker for Edge & SDV."* Pushed 2026-11-19. The in-vehicle/edge broker that sits under a Kuksa or Velocitas deployment. 59 open issues. |
| [eclipse-iceoryx/iceoryx](https://github.com/eclipse-iceoryx/iceoryx) | **Apache-2.0** | **2,212★** / 491f | *"True zero-copy inter-process communication."* The IPC layer AUTOSAR Adaptive and ROS 2 automotive stacks use when latency budgets are hard. 259 open issues (large, active project). |
| [eclipse-ecal/ecal](https://github.com/eclipse-ecal/ecal) | **Apache-2.0** | 1,060★ | High-performance pub/sub + client-server middleware, cross-platform. Pushed 2026-11-19. The recording/replay companion to iceoryx in AV data pipelines. |
| [eclipse-leda/leda-distro](https://github.com/eclipse-leda/leda-distro) | **Apache-2.0** | 21★ / 12f | **Yocto-based build setup for Eclipse SDV.EDGE components.** Low stars, high leverage: this is the reproducible in-vehicle Linux image that makes Kuksa/Velocitas/Ankaios actually boot on target. Siblings: [`leda`](https://github.com/eclipse-leda/leda) (docs), [`meta-leda`](https://github.com/eclipse-leda/meta-leda) (Yocto meta-layers), [`leda-utils`](https://github.com/eclipse-leda/leda-utils), [`leda-example-applications`](https://github.com/eclipse-leda/leda-example-applications). |
| [de4sdv/DE4SDV](https://github.com/de4sdv/DE4SDV) | **Apache-2.0** | 13★ / 4f | *"Open-source systems engineering for Software-Defined Vehicle — **SysML v2**, MBSE, product-line engineering, digital continuity, continuous compliance."* Pushed 2026-11-19, 11 open issues. The only open **SysML v2** automotive systems-engineering base found. Pairs directly with the assurance layer below. |
| [xronos-inc/xronos](https://github.com/xronos-inc/xronos) | **BSD-3-Clause** | 41★ | Deterministic timing + built-in observability for robotics/vehicle software — reproducible behaviour and root-cause analysis. Relevant where non-determinism is the actual defect. |
| [eclipse-sdv-landscape/sdv-landscape](https://github.com/eclipse-sdv-landscape/sdv-landscape) | **Apache-2.0** | 1★ | The Eclipse SDV landscape map itself. A navigation artefact, not code — use it to check this KB's own coverage. |

⚠️ **`vxedge/*`** (Apache-2.0, ~10 repos, all **1★ or 0★**, all pushed 2026-11-19) is a complete
manifest-driven SDV testbed — control plane, OTA server, SysML v2 models, telemetry, an **MCP server
(`vxmcp`, targeting MCP spec 2026-07-28)** and an OCI/ORAS part registry with ARINC-665-shaped part
numbers. Recorded as a **watch item, not a recommendation**: single-contributor, no community, six
weeks old. The *architecture* is worth reading before designing an SDV testbed engagement.

### 🆕 Layer B — Bus, DBC and diagnostics tooling (the unglamorous layer that every engagement touches)

| Repo | Licence | ★ / forks | Why it is foundational |
|---|---|--:|---|
| [ebroecker/canmatrix](https://github.com/ebroecker/canmatrix) | **BSD-2-Clause** | **1,093★** / 441f | Converts CAN database formats: **`.arxml` ⇄ `.dbc` ⇄ `.dbf` ⇄ `.kcd`**. Pushed 2026-11-18. **This is the ARXML bridge** — the piece that lets an agent read an OEM's AUTOSAR communication matrix. BSD-2 is the cleanest licence in this KB. |
| [iDoka/awesome-canbus](https://github.com/iDoka/awesome-canbus) | **CC0-1.0** | **3,571★** / 426f | CAN bus tools, hardware and resources, security/reverse-engineering oriented. CC0 = public domain. The index to consult before building any bus tool. |
| [Sherin-SEF-AI/CanLab](https://github.com/Sherin-SEF-AI/CanLab) | **MIT** | 94★ / 9f | PyQt6 app for reverse-engineering CAN captures: finds counters, checksums and signal boundaries; DBC builder **verified against real frames**; exports **DBC, openpilot and Wireshark dissectors**; UDS + OBD-II. **Injection is bench-only and disarmed until armed.** |
| [autoas/as](https://github.com/autoas/as) | 🔄 🔴 **GPL-3.0 OR Commercial** (byte-read 2026-11-21, 1,299 bytes, *"Dual License: GPLv3 and Commercial"*) | 965★ | *"Simple AUTOSAR Basic Software."* Pushed 2026-11-18. The only substantial open AUTOSAR BSW found. **Resolved this pass — GitHub's `NOASSERTION` was it failing to express a dual grant.** Unusable under GPLv3 for proprietary work, **but the author offers a commercial licence**, so this is a procurement conversation, not a dead end. |
| [TrampolineRTOS/trampoline](https://github.com/TrampolineRTOS/trampoline) | 🔴 **GPL-2.0** | 759★ | Static RTOS aligned to OSEK/VDX and **AUTOSAR OS 4.2**. GPL-2.0 — reference and bench only for a client deliverable. |
| [TOSUN-Shanghai/TSMaster](https://github.com/TOSUN-Shanghai/TSMaster) | ⚠️ **LGPL-2.1** + feature gating | 442★ | Bus monitoring, simulation, testing, diagnostics and calibration across TOSUN, Vector, IXXAT, PEAK, Kvaser, Intrepid, ZLG and more. Page states *"free for research and education purpose for some features"*. **Tool, never a shipped component.** |

### 🆕 Layer C — The openpilot ecosystem as a foundation layer

Previously a single row. It is a supply chain, and the hardware bundle came apart this quarter.

| Repo | Licence | ★ / forks | Role |
|---|---|--:|---|
| [commaai/openpilot](https://github.com/commaai/openpilot) | **MIT** | **64,177★** / 11,410f | Anchor. 300+ cars. Pushed 2026-11-19, 141 open issues. |
| [sunnypilot/sunnypilot](https://github.com/sunnypilot/sunnypilot) | **MIT** | 2,178★ | 350+ makes/models — **broader vehicle coverage than upstream** |
| [zoompilot/jetlink](https://github.com/zoompilot/jetlink) | **MIT** | 57★ / **40f** | Runs openpilot's large driving model on **Jetson Orin Nano, macOS, iOS, Android, CUDA laptops** with a comma device + USB3 |
| [zoompilot/zoompilot](https://github.com/zoompilot/zoompilot) | **MIT** | 37★ / 31f | ADAS for **Mazda** and others; pushed 2026-11-19 |
| [YassineYousfi/openpilot.distill](https://github.com/YassineYousfi/openpilot.distill) | **MIT** | 38★ | Distil openpilot on your own drives |
| [StarPilotHQ/StarPilot](https://github.com/StarPilotHQ/StarPilot) | **MIT** | 163★ | Tuning-focused fork |
| [commaai/connect](https://github.com/commaai/connect) | **MIT** | 153★ | openpilot fleet/experience management |
| [commaai/opendbc](https://github.com/commaai/opendbc) | **MIT** | **3,571★** / 2,408f | *"a Python API for your car"* — the DBC corpus underneath all of the above. Pushed 2026-11-19, 378 open issues. |
| [Sherin-SEF-AI/Lyne-ADAS](https://github.com/Sherin-SEF-AI/Lyne-ADAS) | **MIT** | 22★ / 7f | **100% on-device ADAS for Android**; self-tunes from budget phones to flagships |
| [eFiniLan/openpilot-ext-radar-addon](https://github.com/eFiniLan/openpilot-ext-radar-addon) | ⚠️ `NOASSERTION` | 33★ | External radar for longitudinal control — settle licence first |

**`jetlink`'s 40 forks on 57 stars** is the signal: people are porting, not bookmarking.

### 🆕 Layer D — Assurance and standards as code

| Repo | Licence | ★ / forks | Role |
|---|---|--:|---|
| [jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite) | **MIT** | **2,907★** / 141f | 76 builder+reviewer skill pairs → `.xlsx` artefacts across **ISO 26262 / ISO 21434 / ISO 21448 / ASPICE / AIAG-VDA**, plus CAN-LIN-FlexRay-Ethernet, UDS/ODX/DEM, AUTOSAR Classic+Adaptive, A2L/DCM, MBSE/SysML, V&V traceability. ⚠️ **No "not certified" disclaimer on the page.** |
| [jherrodthomas/LionDriver](https://github.com/jherrodthomas/LionDriver) | **MIT** | 65★ / 3f | openpilot derivative carrying a **living safety case (36 claims, 50 evidence, 42 open defeaters, 0 accepted)** and 89 V-cycle work products; cites ISO 26262/21448/21434, **ISO/PAS 8800**, **UL 4600**, ASPICE; **explicitly claims no compliance**. Use as the **template** for an assurance repository. |
| [Lieubk/automotive-safety-security-assurance-kit](https://github.com/Lieubk/automotive-safety-security-assurance-kit) | **MIT** | 2★ | ASPICE 3.1/4.0 + ISO 26262 + ISO/SAE 21434 skills, agents and a **trace engine**. Created 2026-11-19. |

### 🆕 Layer E — Simulation, benchmarking and datasets added this pass

| Repo | Licence | ★ / forks | Role |
|---|---|--:|---|
| [Farama-Foundation/HighwayEnv](https://github.com/Farama-Foundation/HighwayEnv) | **MIT** | **3,342★** / 906f | Driving and tactical decision-making environments. Farama (the Gymnasium maintainers) — stable governance. The cheapest place to prototype a planning policy. |
| [hanruihua/ir-sim](https://github.com/hanruihua/ir-sim) | **MIT** | 1,239★ | Lightweight Python simulator for navigation, control and learning |
| [ShisatoYano/AutonomousVehicleControlBeginnersGuide](https://github.com/ShisatoYano/AutonomousVehicleControlBeginnersGuide) | **MIT** | 1,963★ | Python simulations + open textbook; swap and compare localisation/planning/control in one system. **The best onboarding asset found for a studio ramp-up.** |
| [AtsushiSakai/PythonRobotics](https://github.com/AtsushiSakai/PythonRobotics) | 🔄 ✅ **MIT** (byte-read 2026-11-21, 1,170 bytes, *"The MIT License (MIT)"*) | **30,951★** | Robotics algorithm reference implementations. **Resolved this pass — cleanly permissive, nothing to settle.** GitHub reported `NOASSERTION` only because the file inserts a contributors URL after the copyright line, which breaks its exact-match classifier. |
| [MRPT/mrpt](https://github.com/MRPT/mrpt) | **BSD-3-Clause** | 2,175★ | Mobile Robot Programming Toolkit — SLAM, localisation, point clouds |
| [aditya-ramabadran/drivingbench_harness_code](https://github.com/aditya-ramabadran/drivingbench_harness_code) | **MIT** | 63★ / 8f | **Agents drive real cars over MCP** (comma four, Toyota TSS2, Tesla M3 HW3) with a 3 m/s ceiling and a 6 m/s hard cutoff; Gaussian-splat simulator; full trace replay |
| [radar-lab/OpenCDA-MARL](https://github.com/radar-lab/OpenCDA-MARL) | **Apache-2.0** | 16★ | Cooperative-driving MARL benchmark on **CARLA + SUMO co-simulation** |
| [thi-ad/UrbanIng-V2X](https://github.com/thi-ad/UrbanIng-V2X) | **MIT** | 88★ / 14f | **NeurIPS 2025** multi-vehicle, multi-infrastructure cooperative-perception dataset across multiple intersections (TH Ingolstadt, **EMEA**) |
| [nv-tlabs/omni-dreams](https://github.com/nv-tlabs/omni-dreams) | **Apache-2.0** | 367★ | **NVIDIA OmniDreams** — real-time photorealistic AV-sim video world model |
| [visionpilot-project/VisionPilot](https://github.com/visionpilot-project/VisionPilot) | **MIT** | 43★ | Modular AD simulation on **BeamNG.tech** with Foxglove visualisation. ⚠️ **Not** `autowarefoundation/vision_pilot` — see the collision note below. |
| [autowarefoundation/AWSIM](https://github.com/autowarefoundation/AWSIM) | 🔴 **bespoke "AWSIM License"** | 765★ / 163f | Autoware digital-twin simulator. **Not Apache-2.0** — LICENSE read raw. Read the terms before any deliverable depends on it. |

### 🆕 Index repos to track instead of re-searching

[Thinklab-SJTU/Awesome-LLM4AD](https://github.com/Thinklab-SJTU/Awesome-LLM4AD) (**Apache-2.0,
1,906★**) is the best single map of LLM/VLM/VLA/world-model work for autonomous driving.
[worldbench/awesome-3d-4d-world-models](https://github.com/worldbench/awesome-3d-4d-world-models)
(Apache-2.0, 1,031★, TPAMI 2026) and
[leofan90/Awesome-World-Models](https://github.com/leofan90/Awesome-World-Models) (BSD-3-Clause,
2,059★) cover the world-model tier.
[szenergy/awesome-lidar](https://github.com/szenergy/awesome-lidar) (CC0-1.0, 1,373★) covers sensors.
🔴 [LMD0311/Awesome-World-Model](https://github.com/LMD0311/Awesome-World-Model) (2,304★) and
🔴 [Little-Podi/Collaborative_Perception](https://github.com/Little-Podi/Collaborative_Perception)
(639★) carry **no licence** — read, do not vendor.

### ⚠️ Name collision recorded as a procurement hazard

`visionpilot-project/VisionPilot` (**MIT, 43★**, BeamNG simulation) vs
`autowarefoundation/vision_pilot` (**Apache-2.0, 928★/197f**, productionizable L2 ADAS stack). Different
owners, licences and purposes; near-identical names; both appear for the query "VisionPilot". **Always
write the full `owner/name` in a statement of work or an architecture decision record.**

### 🔴 Negative results settled 2026-11-19 — do not re-search these

| Query (`gh api search/repositories`) | Result |
|---|---|
| `EV battery charging AI in:name,description pushed:>2026-08-01 stars:>15` | **0 repos** |
| `automotive manufacturing quality inspection AI in:name,description pushed:>2026-06-01 stars:>3` | **0 repos** — plant-floor vision is proprietary |
| `fleet management telematics in:name,description pushed:>2026-08-01 stars:>5` | **2 repos** only: `openremote/fleet-management` (51★, `NOASSERTION`), `santoshiimind/fleet-management-system` (**Apache-2.0**, 8★ — FastAPI + SQLAlchemy, OBD-II + GPS + CAN decode + DTC + driver behaviour + fuel analytics; the only permissive open fleet stack found, and it is a one-person project) |
| `car dealership management in:name,description,topics pushed:>2026-01-01` | 408 repos, **top star count 5**, nearly all unlicensed |
| `V2X cooperative perception in:name,description pushed:>2026-08-01 stars:>30` | **3 repos**; only `thi-ad/UrbanIng-V2X` is permissively licensed |
| Generic agent searches (`top open source AI agents automotive 2026 github MIT`, `github trending automotive AI 2026`) | **Still a dead end** — returns OpenHands, OpenCode, CrewAI, OpenClaw, browser-use with no automotive content. Sixth pass with this result. **Search the standard and the protocol, not the buzzword.** |

## 🆕 Added 2026-11-13 — the Autoware Foundation published a stack, not a model

Between **10 and 12 November 2026** the Autoware Foundation org pushed an entire vertical slice of ADAS:
a production L2 stack, two perception models, a trucking charter, a latent-space planner, a fork of
NVIDIA's Alpamayo, and zero-copy ROS 2 middleware. **Eight repositories, verified individually below.**
The practical consequence for this file is that **Layer 2 is no longer the interesting layer** — the new
material spans Layers 2, 3 and a new Layer 0, because a usable ADAS stack is now open.

**The single most important row added to this KB this pass** is `vision_pilot`: **Apache-2.0, 927★,
196 forks, 4,282 commits**, a *"productionizable and safety certifiable"* **L2 ADAS stack** with ACC, FCW,
AEB, LKAS, LDW, ISA and hands-free highway autopilot, running **mapless** on **a single monocular camera**
via ONNX Runtime on GPU **or CPU**. Until today the only large permissive automotive codebase in this file
was openpilot (MIT). There are now two, and the new one is Apache-2.0 under foundation governance with an
**ISO 26262 / ISO 8800** roadmap.

🔴 **One of the eight has no licence.** `autoware_latent_drive` (42★) has no sidebar licence field, no
licence statement in its README, and `LICENSE`, `LICENSE.md`, `LICENSE.txt` and `license.rst` **all 404 on
`main`**. It is excluded from every shelf in this KB and recorded in
[`../agents/top.md`](../agents/top.md) under exclusions. **A major foundation's org is not a grant.**

🟢 **And one was rescued from a wrong label.** `autoware-safety-island` reads as **"Other"** in GitHub's
org listing because its licence lives in `license.rst`. Fetched raw, it is verbatim **Apache License 2.0**.
Shelved in Layer 3. **Treat "Other" as an instruction to fetch the file, never as a verdict.**

## 🆕 Layer 0 — Production ADAS stacks (new layer 2026-11-13)

A new layer, because these are neither simulation nor research models nor in-vehicle middleware: they are
**shippable driver-assistance systems**. This is the layer a client means when they say "we want ADAS".

| Repo | Licence | Stars | Description |
|---|---|---|---|
| 🆕 [autowarefoundation/vision_pilot](https://github.com/autowarefoundation/vision_pilot) | **Apache-2.0** | **927** | *"Free and fully open-source L2 ADAS stack powered by End-to-End AI technology"*; README: *"a productionizable and safety certifiable implementation of an open-source L2 ADAS system called Vision Pilot."* **ACC, FCW, AEB, LKAS, LDW, ISA + single-lane hands-free highway Autopilot**, **mapless** (no 3D HD maps). *"Hybrid End-to-End AI Architecture"* — perception models in parallel with E2E models, *"processed in parallel by perception AI models for safety, and End-to-End AI models for performance."* Three models: **AutoSpeed** (closest in-path object), **AutoSteer** (ego path waypoints), **AutoDrive** (E2E distance + in-path presence + curvature). Input: **one front monocular camera, 52–55° HFOV, 1–2 MP**. **ONNX Runtime**, CUDA **or CPU**, Docker, optional ROS 2, CARLA 0.9.16 closed loop. v1.0 `.deb`. Roadmap: radar fusion, 8 MP/120° camera, **ISO 26262 + ISO 8800**. 196 forks, 4,282 commits. ⚠️ "Certifiable" is a roadmap item, not a status. ⚠️ README's clone URL says `autoware_vision_pilot.git`; the repo is `vision_pilot`. |
| 🆕 [commaai/openpilot](https://github.com/commaai/openpilot) | MIT | **64.1k** | *"An operating system for robotics … upgrades the driver assistance system on 300+ supported cars."* 64.0k → 64.1k this pass. Previously recorded only in `agents/top.md`; it belongs in foundations too, since it is the largest permissive automotive codebase in existence. |
| 🆕 [sunnypilot/sunnypilot](https://github.com/sunnypilot/sunnypilot) | MIT | 2.2k | The significant openpilot fork, **same MIT grant**, advertising *"over 350 supported car makes and models"* — **more vehicle coverage than upstream's 300+**. 19,012 commits. Check here when a client's specific vehicle is unsupported upstream. |
| 🆕 [autowarefoundation/autoware.trucks](https://github.com/autowarefoundation/autoware.trucks) | Apache-2.0 | 2 | *"Everything specific to trucking autonomy."* README: open-source **highway trucking autonomy, from SAE L2+ highway piloting toward L4**. 9 commits — a charter, not yet a codebase. Watch item: North American autonomy capital is visibly moving to freight (Kodiak, see `intel/market.md`), and `Peykan` in `agents/top.md` is the only diagnostics agent covering the **J1939** truck bus. |

## 🆕 Added 2026-10-31 — the open E2E model layer doubled

Two Apache-2.0 end-to-end driving models that this file had no row for are now verified and added to
Layer 2 below: **AutoE2E** (Autoware Foundation, tagged **29 Oct 2026**) and **Qwen-Drive-1.0** (Alibaba).
On AutoE2E's own published eight-model comparison **both sit ahead of Alpamayo 1.5**, which is the stack
this KB has recommended as the reference since July — stated here because a foundations file that only
tracks one vendor's line stops being a foundations file. The comparison is **not like-for-like** (inputs
differ by model); the full table and caveats are in
[`../agents/top.md`](../agents/top.md).

A third addition sits outside every existing layer and gets its own one below: **Auto Agent Protocol**, the
open contract for reaching a dealership over MCP/A2A/PAP.

## 🆕 The biggest addition this pass: Eclipse S-CORE

The 2026-10-15 pass covered Kuksa, Ankaios and VSS but **missed the project the German OEM bloc is actually
consolidating on**. Eclipse S-CORE (*Safe Open Vehicle Core*) is the first open-source-based SDV platform
initiative designed against **ASIL-B** functional-safety requirements — a design target, **not** a
certification, and worth stating that way to a client.

| Repo | Licence | Stars | Description |
|---|---|---|---|
| 🆕🔄 [eclipse-score/score](https://github.com/eclipse-score/score) | Apache-2.0 | 111 | *"Score project main repository."* The platform root. **Release history read from the GitHub releases page today: `v0.7.3` (07 Oct), `v0.7.2` (02 Sep), `v0.7.1` and `v0.7.0` (24 Aug), `v0.6.4` (07 Aug), `v0.6.3` (31 Jul), `v0.6.2` (14 Jul), `v0.6.1` (13 Jul), `v0.6.0` (26 Jun), `v0.5.5` (26 Apr)** — the page shows dates without a year; all ten fall inside the last 12 months, so they are 2026. Cadence is roughly monthly, and it is shipping. |
| 🆕🔄 [eclipse-score/inc_feo](https://github.com/eclipse-score/inc_feo) | Apache-2.0 | 7 | *"Incubation repository for the fixed execution order framework."* Deterministic execution order — the piece that makes a safety argument tractable. Rust (inferred from `Cargo.toml`, not stated on the page). |
| 🆕 [eclipse-score/baselibs](https://github.com/eclipse-score/baselibs) | ⚪ not read this pass | — | Base libraries. Press reporting says a **Baselibs Rust** module arrived with 0.6.0. URL live 2026-10-26; licence not re-read. |
| 🆕 [eclipse-score/communication](https://github.com/eclipse-score/communication) | ⚪ not read this pass | — | Communication layer. URL live 2026-10-26. |
| 🆕 [eclipse-score/itf](https://github.com/eclipse-score/itf) | ⚪ not read this pass | — | Integration test framework — relevant to any ASIL evidence pipeline. URL live 2026-10-26. |
| 🆕 [eclipse-score/process_description](https://github.com/eclipse-score/process_description) | ⚪ not read this pass | — | The project's development process as a repository. For a client building a safety argument, **this is the artefact that matters as much as the code**. URL live 2026-10-26. |
| 🆕 [eclipse-score/module_template](https://github.com/eclipse-score/module_template) | ⚪ not read this pass | — | Template for a conforming S-CORE module — the entry point for contributing a client's own component. URL live 2026-10-26. |

**Project facts worth carrying into a conversation** (secondary sources, see the conflict note below):
Eclipse project page lists **Apache License 2.0** with the standard caveat that some sources/binaries may
carry different terms; **v0.5-alpha was the first public release (Nov 2025)**; **0.6.0 introduced full
dual-language C++ **and** Rust support, including the Ferrocene safety-critical Rust toolchain**; the
Eclipse SDV ↔ **VDA** memorandum expanded to **32 companies (Jan 2026)**; **Hyundai Mobis joined the SDV
Working Group (May 2026)**; and founding member **Qorix** sells a commercial middleware distribution built
on S-CORE — meaning the open project already has a paid-support path a risk-averse OEM can point at.

🔴 **Stated conflict, not resolved:** trade press puts 0.6.0 in **February 2026** and 0.7.0 in **May 2026**;
the **GitHub releases page read today** puts 0.6.0 at **26 Jun** and 0.7.0 at **24 Aug**. The releases page
is the primary source and is preferred here. The Eclipse project page also lists a **v1.0.0 dated
2026-12-14**, which is in the future and should be treated as a plan, not a shipped release — an ETAS
presentation separately says a complete solution is on track for **2028**. Do not quote a single 1.0 date.

## Layer 1 — Simulation & scenarios

| Repo | Licence | Stars | Description |
|---|---|---|---|
| 🔄 [carla-simulator/carla](https://github.com/carla-simulator/carla) | MIT | 14.5k | *"Open-source simulator for autonomous driving research."* The de facto standard; largest ecosystem. |
| ⏸ [carla-simulator/scenario_runner](https://github.com/carla-simulator/scenario_runner) | MIT | 683 | Traffic-scenario definition and execution engine for CARLA. |
| 🔄 [NVlabs/alpasim](https://github.com/NVlabs/alpasim) | Apache-2.0 | 1.3k | NVIDIA's open AV simulation platform for end-to-end policy development and testing. |
| ⏸ [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | EPL-2.0 | 4.2k | Microscopic, continuous traffic simulation — city/fleet scale rather than single-vehicle. |
| ⏸ [esmini/esmini](https://github.com/esmini/esmini) | MPL-2.0 | 949 | A basic OpenSCENARIO player — the lightweight way to execute ASAM OpenSCENARIO files in CI. |
| ⏸ [erdos-project/pylot](https://github.com/erdos-project/pylot) | Apache-2.0 | 535 | Modular AD platform running on CARLA and real vehicles. |

## Layer 2 — Perception, datasets & models

| Repo | Licence | Stars | Description |
|---|---|---|---|
| 🔄 [open-mmlab/mmdetection3d](https://github.com/open-mmlab/mmdetection3d) | Apache-2.0 | 6.6k | Next-generation platform for general 3D object detection. |
| ⏸ [open-mmlab/OpenPCDet](https://github.com/open-mmlab/OpenPCDet) | Apache-2.0 | 5.7k | Toolbox for LiDAR-based 3D object detection. |
| ⏸ [nutonomy/nuscenes-devkit](https://github.com/nutonomy/nuscenes-devkit) | Apache-2.0 | 2.8k | Devkit for the nuScenes dataset. ⚠️ GitHub's sidebar shows no licence name; `LICENSE.txt` was read directly (2026-10-15) and is **Apache-2.0, © 2021 Motional**, no non-commercial clause. The *dataset* carries separate terms. |
| 🔄 [OpenDriveLab/UniAD](https://github.com/OpenDriveLab/UniAD) | Apache-2.0 | 4.8k | Planning-oriented end-to-end AD (CVPR 2023 Best Paper). |
| 🆕🔄 [DriveVLA/OpenDriveVLA](https://github.com/DriveVLA/OpenDriveVLA) | Apache-2.0 | 824 | AAAI 2026 end-to-end VLA, **0.5B checkpoint on Hugging Face** — the small-model option. |
| 🆕 [autowarefoundation/auto_e2e](https://github.com/autowarefoundation/auto_e2e) | **Apache-2.0** (`LICENSE` fetched raw and read 2026-10-31) | 184 | **AutoE2E v1.0, tagged 29 Oct 2026.** Camera-first E2E driving model, **no HD maps required**: 79.9M params, six surround cameras @10 Hz → BEV grid → GRU planner → **6.4 s of acceleration and curvature**. 1 Hz World Action and Reasoning models still in development. ~76 FPS (SwinV2-Tiny, RTX 5080, batch 1 — project figure). 38 forks. **Vendor-neutral governance** (Autoware Foundation Robotaxi WG) is the reason to prefer it as a teaching/reference base over a vendor line. ⚠️ Secondary source (TIER IV exec LinkedIn) claims **OpenMDW-1.1** for the weights; the repo `LICENSE` is Apache-2.0 and the **weights licence is unresolved** — see the channel gap. |
| 🆕 [QwenLM/Qwen-Drive-1.0](https://github.com/QwenLM/Qwen-Drive-1.0) | Apache-2.0 | 537 | Alibaba's open AV vision-language foundation model: **Qwen3.5-4B** VLM + **BEV perception head** (3D detection, occupancy, map segmentation) + **flow-matching Planning Expert**. **4B fills the gap between OpenDriveVLA (0.5B) and Alpamayo 1.5 (10B)** — the practical size for a single-GPU client experiment. 56 forks. Weights advertised as `Qwen/Qwen-Drive-1.0-4B` on Hugging Face and ModelScope; repo states Apache-2.0 without separately naming the weights. |
| 🆕 [autowarefoundation/scene_3d](https://github.com/autowarefoundation/scene_3d) | Apache-2.0 | 2 | *"Open-source AI model for monocular depth estimation."* Per-pixel **relative** depth (nearer/farther) at high resolution from one camera. README states it is **part of the AutoSeg Foundation Model, the core of the vision pipeline for the Autoware Autonomous Highway Pilot System** — so this is a published component of a named foundation model, not a standalone experiment. Ships **Scene3DLite, distilled from DepthAnythingV2**; the distilled variant is the deployable one. 3 commits. Early, but it is the depth input Vision Pilot's perception half needs. |
| 🆕 [autowarefoundation/ego_lanes](https://github.com/autowarefoundation/ego_lanes) | Apache-2.0 | 1 | *"Semantic segmentation and classification of lane lines."* README: a *"legacy semantic end-to-end lane boundary segmentation network"* segmenting driving lanes from monocular frames **without HD maps**. 30 commits. ⚠️ **"Legacy" is the maintainers' own word** — use it as the baseline to beat in an LKAS/LDW engagement, not as the target architecture. |
| 🆕 [hustvl/Senna](https://github.com/hustvl/Senna) | Apache-2.0 | 559 | *"[IJCV 2026] Senna: Bridging Large Vision-Language Models and End-to-End Autonomous Driving."* **Peer-reviewed (IJCV 2026)** VLM↔E2E bridge from HUST's vision lab. The academic counterweight to the vendor lines, and a second opinion on attaching a language model to a planner without replacing it. 16 commits. Surfaced via the `DatariusAI/AI-in-Automotive` feed, which is the first time that unlicensed reading-feed has paid for itself. |
| 🆕 [autowarefoundation/alpamayo-autoware](https://github.com/autowarefoundation/alpamayo-autoware) | Apache-2.0 | 161 | **The Autoware Foundation's own fork of `NVlabs/alpamayo`**, updated 11 Nov 2026, default branch **`alpamayo2.0-edge`**, 42 commits, no description set. Matters as **governance, not science**: the vendor-neutral foundation now carries an edge branch rather than consuming NVIDIA releases. For a client who cares about vendor neutrality, track this fork rather than upstream. |

## Layer 3 — Software-defined vehicle (SDV) in-vehicle platform

The layer most relevant to OEM/Tier-1 engagements and the least known outside them. **Read the S-CORE
section above first** — it sits above this stack rather than beside it.

| Repo | Licence | Stars | Description |
|---|---|---|---|
| 🔄 [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | MPL-2.0 | 451 | *"Vehicle Signal Specification - standardized way to describe automotive data."* The common vocabulary every project below maps onto. **Start here.** COVESA hosts 100+ companies around it. |
| 🆕 [COVESA/vss-tools](https://github.com/COVESA/vss-tools) | ⚪ not read this pass | — | The tooling that turns a VSS model into generated artefacts. Needed in practice as soon as VSS is adopted; URL live 2026-10-26. |
| 🔄 [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | Apache-2.0 | 82 | *"A modern in-vehicle VSS server written in RUST."* gRPC, containerisable. Release 0.6.1 (Apr 2026) and a Quarkslab security audit. Low stars ≠ low importance. |
| 🆕 [eclipse-kuksa/kuksa-python-sdk](https://github.com/eclipse-kuksa/kuksa-python-sdk) | ⚪ not read this pass | — | Python client for the Databroker — the fastest way to prototype against VSS signals. URL live 2026-10-26. |
| 🔄 [eclipse-ankaios/ankaios](https://github.com/eclipse-ankaios/ankaios) | Apache-2.0 | 125 | *"Workload and container orchestration for embedded devices like automotive HPCs"* — the "Kubernetes of the car", where real Kubernetes does not fit. |
| 🆕🔄 [eclipse-sdv-blueprints/fleet-management](https://github.com/eclipse-sdv-blueprints/fleet-management) | Apache-2.0 | 27 | **The single most useful new find for engagement work.** A runnable truck-fleet reference wiring **Kuksa CSV Provider → Kuksa Databroker → FMS Forwarder → Eclipse uProtocol → FMS Consumer → InfluxDB → Grafana**, plus an **FMS Server exposing the rFMS API**. A published end-to-end topology instead of an architecture diagram. |
| ⏸ [eclipse-velocitas/cli](https://github.com/eclipse-velocitas/cli) | Apache-2.0 | 6 | CLI for the Velocitas toolchain for containerised in-vehicle apps. Very early; listed for stack completeness. |
| 🆕 [autowarefoundation/agnocast](https://github.com/autowarefoundation/agnocast) | Apache-2.0 | 212 | *"A rclcpp-compatible true zero-copy IPC middleware that supports all ROS message types."* **The most reusable piece of infrastructure added this pass.** Keeps the rclcpp API while removing message copies between ROS 2 processes — including for unsized message types, which is the case normal zero-copy approaches cannot handle. Implemented as a **kernel module (`agnocast_kmod`) plus a heaphook library**, integrates `CallbackIsolatedExecutor`, targets **ROS 2 Humble and Jazzy on Ubuntu 22.04/24.04**. 1,258 commits, and the README grounds it in the authors' published papers. Relevant far beyond ADAS: any ROS 2 perception pipeline under latency pressure. |
| 🆕 [autowarefoundation/autoware-safety-island](https://github.com/autowarefoundation/autoware-safety-island) | **Apache-2.0** (`license.rst` fetched raw and read 2026-11-13; GitHub's org listing mislabels it **"Other"**) | 8 | *"Autoware Safety Island Implementation based on ARM SoCs."* **608 commits** — by commit count the most substantial safety-relevant repo in this layer, and it was nearly lost to a bad licence label. A safety island is the independent monitoring element a functional-safety argument is built around, so this sits directly alongside **Eclipse S-CORE** above: S-CORE is the ASIL-B-targeted platform, this is a concrete ARM-SoC implementation. Pair them in any safety engagement. |
| 🆕 [autowarefoundation/autoware-index](https://github.com/autowarefoundation/autoware-index) | Apache-2.0 | 1 | *"Federated registry of community Autoware packages (`distribution.yaml` + sweep-driven validation history)."* A federated package registry **with recorded validation history** is how this ecosystem will be navigated from here — and the validation-history part is what makes it more than a list. 1★: brand new. Track it. |
| 🆕 [autowarefoundation/openadkit-rcar-x5h](https://github.com/autowarefoundation/openadkit-rcar-x5h) | Apache-2.0 | 0 | *"Board support for Open AD Kit on the Renesas R-Car X5H: AutoSD image, kernel, CR52 dual boot and demos."* **Silicon-specific board support is the step most open AV stacks never publish** — and this one includes an **AutoSD image, a kernel and CR52 dual boot**, which is what turns "runs on automotive hardware" from a claim into something a client can reproduce on a mainstream Renesas SoC. 0★ and it is still one of the most engagement-relevant repos in the org. |

## Layer 4 — Vehicle bus / diagnostics (unglamorous, highly reusable)

| Repo | Licence | Stars | Description |
|---|---|---|---|
| 🔄 [commaai/opendbc](https://github.com/commaai/opendbc) | MIT | 3.5k | *"a Python API for your car"* — CAN message definitions for production vehicles. Fastest route to real vehicle signals. |
| ⏸ [cantools/cantools](https://github.com/cantools/cantools) | MIT | 2.3k | CAN bus tools: DBC/KCD parsing, encode/decode, diagnostics. |
| ⏸ [hardbyte/python-can](https://github.com/hardbyte/python-can) | **LGPL-3.0** | 1.6k | CAN support for Python. ⚠️ LGPL — dynamic linking is fine, but flag it in any shipped client deliverable. |

## 🆕 Layer 5 — The agent-facing contract layer (new 2026-10-31)

New layer, because it belongs to none of the four above: it is neither simulation, perception, in-vehicle
platform nor vehicle bus. It is how an **external** agent is supposed to talk to an automotive *business*.

| Repo | Licence | Stars | Description |
|---|---|---|---|
| 🆕 [auto-agent-protocol/auto-agent-protocol](https://github.com/auto-agent-protocol/auto-agent-protocol) | **Apache-2.0** (specification, schemas, code) · documentation **CC BY 4.0** | 110 | *"The open automotive contract for MCP, A2A and Personal Agent Protocol: dealer discovery, inventory, evidence, pricing and consented inquiries."* README describes **v3.1** as an additive minor release that preserves the published **3.0** contract's meanings; AAP **2.x implementations must complete the 3.0 migration first**. Discovery works by the dealer domain publishing an **Agent Card**, a **Poppy document** and **`llms.txt`** that link live MCP, A2A and PAP endpoints, with the MCP tool catalogue and A2A OpenAPI served from versioned **`/v3.0/`** paths. Independent of — and built on — Google's A2A, which is Apache-2.0 under the Linux Foundation. No release tag shown on the repo page. |

**Why this earns a layer rather than a footnote.** Three passes of this KB concluded the automotive *retail*
layer is a closed oligopoly with nothing to fork, and that remains true of the **systems of record**
(CDK, Reynolds & Reynolds, Tekion, DealerSocket). But the **interface** to that layer is now specified in
the open, versioned, and separately licensed for docs. For an engagement that means a dealer-group client
can be given an agent-reachable surface **without** replacing their DMS — the integration target is a
published contract instead of a bespoke negotiation per vendor. 🔴 **Unknown, and worth saying to a client:
how many dealerships actually serve these endpoints today.** The spec's existence is verified; its
deployment is not.

## Licence flags for this industry

- **Permissive, safe to build on:** CARLA, openpilot, Autoware, Apollo, Alpamayo code / Alpamayo 2 /
  AlpaSim / AlpaGym, OpenDriveVLA, WorldEngine, OpenPCDet, mmdetection3d, opendbc, cantools,
  nuscenes-devkit, Kuksa, Ankaios, **Eclipse S-CORE**, the SDV fleet-management blueprint,
  AutoE2E, Qwen-Drive-1.0 and Auto Agent Protocol (all Apache-2.0); 🆕 **Vision Pilot**,
  🆕 **agnocast**, 🆕 **autoware-safety-island**, 🆕 **Scene3D**, 🆕 **EgoLanes**,
  🆕 **alpamayo-autoware**, 🆕 **autoware.trucks**, 🆕 **Senna** (Apache-2.0); 🆕 **sunnypilot** (MIT).
- 🆕 **A licence label is not a licence, in both directions.** `autoware-safety-island` reads as
  **"Other"** and is really **Apache-2.0** (file: `license.rst`) — a false negative that would have cost
  this KB a 608-commit safety repo. `autoware_latent_drive` sits in the **same org** with **no licence at
  all**, and `petrpatek/obd2-mcp-server` and `j2534-mcp-server` both claim MIT in a README with no file —
  false positives. **Fetch the file. Every time. The org's reputation is not a grant.**
- **Weak-copyleft / file-level — usable with care:** VSS and esmini (MPL-2.0), SUMO (EPL-2.0),
  python-can (LGPL-3.0).
- **Strong copyleft — do not put client proprietary code on top without legal sign-off:** Fleetbase and
  OpenRemote (AGPL-3.0), Odoo (LGPL-3.0 core), **OpenAutoCore (GPL-3.0)**. See `verticals/solutions.md`.
- 🆕 **Model weights are licensed separately from code.** Alpamayo 1.5: repo Apache-2.0, **weights
  OpenMDW-1.1**. Never infer the checkpoint's terms from the repository badge.
- **Non-commercial data traps:** DriveLM's language data (CC BY-NC-SA 4.0) and most AV *datasets*.

## 🆕 Negative results settled 2026-10-31 — do not re-search these

- **`Dolibarr/dolibarr`** (7.8k★, PHP, default branch `develop`) — **GPL-3.0**, read from the sidebar.
  Surfaced as an ERP/CRM base for aftersales. Ruled out on licence; **Odoo (LGPL-3.0) and Apache OFBiz
  (Apache-2.0) already cover this slot** and OFBiz is the permissive one.
- **`navariltd/Fleet-Management-System`** (12★, 18 forks, default branch `develop`) — **GPL-3.0** per README
  and badge; the GitHub sidebar shows a License link but **does not name the licence**, so the README is the
  source. Frappe-framework fleet solution. Copyleft, so not a base for a proprietary deliverable.
- **No open-source Dealership Management System exists.** Re-searched 2026-11-13 with
  `open source platform automotive ERP CRM dealership MIT Apache`; **unchanged across five passes.** The
  search returns general-purpose ERP/CRM only, and explicitly confirms the gap: none of the candidates
  carry dealership primitives — **no inventory-by-VIN, no deal jacket, no DMS integration**. A dealer
  engagement still means building those modules on a general ERP, against the Auto Agent Protocol contract
  in Layer 5.
- **No LATAM-origin automotive repository found**, in this or any previous pass. **Five passes, zero.**
  This is now a durable finding rather than a miss: see `intel/market.md` → LATAM for what it implies.
- 🆕 **Generic "AI agent" searches remain a dead end for this industry.** `top open source AI agents
  automotive 2026 github MIT` returned only general-purpose frameworks (OpenClaw, OpenCode, OpenHands,
  CrewAI, Hermes Agent) with **no automotive content**, plus the note that **AutoGPT is archived as of
  28 Jan 2026**. The productive query shape is the **protocol**, not the category — `automotive MCP server
  vehicle diagnostics` returned eight real projects. Recorded so the next pass spends its searches better.
- 🆕 **Three "MIT" ERP/CRM claims from search summaries failed verification** — `idurar-erp-crm` is
  **AGPL-3.0**, Huly is **EPL-2.0 and frozen**, `open-mercato` is MIT with a **commercial
  `packages/enterprise` carve-out**. Details in `verticals/solutions.md`. Do not re-trust secondary
  licence claims for this layer.

## Declared channel gap

🔴 **New this pass: `huggingface.co` does not resolve from this session** (DNS failure, consistent with the
proxy's allowed-domain policy). Every model-weight repository referenced in this file — AutoE2E's
`AutowareFoundation/auto_e2e` checkpoints, `Qwen/Qwen-Drive-1.0-4B`, OpenDriveVLA's 0.5B checkpoint — is
therefore **unverified as to its licence**. This is not a cosmetic gap: this KB has already caught
**Alpamayo 1.5 shipping Apache-2.0 code with OpenMDW-1.1 weights**, and a secondary source makes the same
claim about AutoE2E. **Do not ship a fine-tuned derivative of any of these to a client until the model card
is read.** Next pass: request `huggingface.co` in the session's allowed domains.

🔴 **`eclipsesdv.org` could not be fetched on 2026-10-26** (DNS resolution failure through the available
fetch channel), so S-CORE release notes were read from the **GitHub releases page** plus trade press
instead of the project's own announcements. The GitHub dates above are primary and reliable; the module
contents attributed to 0.6.0 are press-sourced and should be confirmed against the project site when it
is reachable. **`api.github.com` returns HTTP 403 for repositories not attached to this session**, which is
why licences and stars are read from rendered repository pages rather than the API — the same constraint
the 2026-10-15 pass recorded.

---
*Verified 2026-11-13 (previous passes 2026-10-31, 2026-10-26). Figures marked 🆕/🔄 were read from the rendered repository page today;
⏸ carried from an earlier pass and labelled; ⚪ URL present in the org listing but licence/stars deliberately left blank rather than guessed.
`curl` and `api.github.com` are both 403 in this session, so the rendered page and `raw.githubusercontent.com` are the verification channels.
See `verticals/solutions.md` for full customisable platforms and `agents/top.md` for the exclusion list.*

---

## 🆕 Layer H — the permissive diagnostics & ECU-tooling stack (added 2026-11-21, fourth pass)

**Why this layer did not exist until now, and it is the same cause as Layer G:** it was never absent
from the world, only from the queries. Layer G was missed because five passes said *automotive* to a
layer that calls itself *industrial anomaly detection*. Layer H was missed because the `gh` queries were
**too long** — `search/repositories` matches name/description/topics and ANDs every term, so a
five-word phrase returns a literal zero. Eight short queries returned 27 unheld repos. **Full defect
write-up: `agents/trending.md` → 2026-11-21 fourth pass.**

This is the layer a studio actually bills against: **UDS/OBD diagnostics, ECU bench tooling and
AUTOSAR data plumbing**, and unlike the AV-stack layers it is **permissively licensed nearly throughout.**

| Repo | Licence (byte-read 2026-11-21) | ★ | Pushed | Why it is here |
|---|---|--:|---|---|
| [pylessard/python-udsoncan](https://github.com/pylessard/python-udsoncan) | **MIT** — `master/LICENSE.txt`, 1,074 b | **746** | 2026-10-26 | **The anchor of this layer.** A Python implementation of **UDS (ISO-14229)**, the diagnostic protocol every ECU on a modern vehicle speaks. Clean permissive grant, actively pushed. Any diagnostics agent that needs to *do* something rather than describe it starts here. |
| [oxibus/automotive_diag](https://github.com/oxibus/automotive_diag) | **MIT** — `main/LICENSE-MIT`, 1,139 b | 105 | 2026-11-09 | **UDS (ISO-14229-1), KWP2000 (ISO-14230), OBD-II (ISO-9141) and DoIP (ISO-13400) definitions** as a Rust crate. The constants/enums layer — pairs with `python-udsoncan` rather than competing: Rust for on-vehicle/edge, Python for the bench and the agent. Dual-licensed (`LICENSE-MIT` present; Apache variant typical of Rust crates). |
| [ecubus/EcuBus-Pro](https://github.com/ecubus/EcuBus-Pro) | ⚠️ **Apache-2.0 *declared in `package.json` v0.8.68*; NO `LICENSE` FILE IN THE TREE** | **914** | 2026-11-05 | An open **CANoe/CAPL-class ECU development bench**: **UDS, CAN-TP, DoIP, LIN, TypeScript scripting "like CAPL", HIL test**. Functionally the most valuable single tool in this layer — commercial equivalents are five-figure seats. ⚠️ **Probed `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license`, `COPYING` on `main` and `master`: all 404.** The grant is a metadata field with no licence text in the repo. **Fine to evaluate; get a `LICENSE` file added before it sits under a client deliverable.** |
| [cogu/autosar](https://github.com/cogu/autosar) | **MIT** — `master/LICENSE`, 1,088 b | 503 | 2026-10-16 | Python modules for reading/writing **AUTOSAR XML (ARXML)**. ARXML is the interchange format for AUTOSAR ECU configuration, and this is the permissive way to generate and diff it programmatically. Direct pair for `automotive-skills-suite`'s ARXML skill. |
| [COVESA/vsomeip](https://github.com/COVESA/vsomeip) | **MPL-2.0** — `master/LICENSE`, 16,725 b | **1,471** | 2026-11-13 | An implementation of **SOME/IP** (Scalable service-Oriented MiddlewarE over IP), the service protocol of automotive Ethernet. **COVESA-governed**, i.e. an actual industry consortium rather than a lone maintainer. ⚠️ **MPL-2.0 is file-level weak copyleft:** modified MPL files must stay MPL, but linking proprietary code alongside is permitted. Usable — with the file boundary respected. |
| [COVESA/dlt-viewer](https://github.com/COVESA/dlt-viewer) | **MPL-2.0** — `master/LICENSE.txt`, 372 b (short-form pointer) | 557 | 2026-11-19 | **Diagnostic Log and Trace (DLT)** viewer — AUTOSAR's standard logging transport. The companion to `vsomeip` for anything that has to read vehicle logs at scale. Same MPL file-boundary caveat. |
| [toyota-connected/ivi-homescreen](https://github.com/toyota-connected/ivi-homescreen) | **Apache-2.0** — `main/LICENSE`, 571 b | 404 | **2026-11-21** | A **Flutter embedder for automotive/embedded displays** — Wayland, DRM/KMS, EGL, Vulkan incl. zero-copy. Maintained by **Toyota Connected North America**, pushed today. The permissive route to an IVI/cluster UI without licensing a HMI stack. ⚠️ 571 bytes is the **short-form Apache notice**, not the full text — read and confirmed to grant Apache-2.0 unambiguously (*"Licensed under the Apache License, Version 2.0"*, Copyright 2020 Toyota Connected North America). |
| [OpenSparX/MasterAgent](https://github.com/OpenSparX/MasterAgent) | **Apache-2.0** — `main/LICENSE`, 11,259 b | **966** | 2026-09-28 | *"Build AI agents that run 100% on-device. Sub-100 ms latency on Qualcomm NPU. Zero cloud dependency."* **Not automotive-labelled, which is why no pass saw it** — but Qualcomm NPUs are the dominant in-cabin compute, and "no cloud" is the in-vehicle constraint. The permissive base for a cabin agent that must work in a tunnel. |
| [Chanchaldhiman/CANviz](https://github.com/Chanchaldhiman/CANviz) | **MIT** — `main/LICENSE`, 1,076 b | 299 | 2026-08-08 | Browser-based **CAN bus analyzer** working off low-cost USB hardware. The zero-install triage tool for a workshop or a demo. |
| [kkonteh97/SwiftOBD2](https://github.com/kkonteh97/SwiftOBD2) | **MIT** (API; not byte-read this pass) | 163 | 2026-01-26 | Swift **OBD-II** library — live data, DTC clearing. The iOS half of a diagnostics product; `CarDash` is the Android half. |
| [the-can-opener/simple-elm](https://github.com/the-can-opener/simple-elm) | **MIT** (API; not byte-read this pass) | 19 | 2026-04-20 | Small **ELM327** helper for serial OBD/CAN adapters. Listed for one specific reason: it is the **permissive replacement for `Ircama/ELM327-emulator`, which is CC-BY-NC** and therefore unusable in a commercial engagement. |
| [sw-mobility/open-sdv](https://github.com/sw-mobility/open-sdv) | **Apache-2.0** — `main/LICENSE`, 11,357 b, canonical | 12 | 2026-11-16 | *"Open Software Defined Vehicle Framework."* **12★ — a seed, not a platform**, recorded as a watch item because a canonical Apache grant on an SDV framework is rare (compare `de4sdv/DE4SDV` at 13★ in Layer D). |

### Perception/AV additions found by the same sweep

| Repo | Licence (byte-read) | ★ | Pushed | Note |
|---|---|--:|---|---|
| [autonomousvision/transfuser](https://github.com/autonomousvision/transfuser) | **MIT**, 1,073 b | **1,616** | 2026-09-21 | **[PAMI'23] TransFuser** — transformer-based multi-modal sensor fusion for autonomous driving (+ [CVPR'21]). One of the standard CARLA leaderboard baselines, and **MIT**, so a client prototype can start from a published baseline rather than a blank repo. |
| [sjtuyinjie/Ultra-Fusion](https://github.com/sjtuyinjie/Ultra-Fusion) | **MIT**, 1,074 b | 930 | 2026-08-29 | Tightly-coupled **multi-sensor fusion SLAM under sensor degradation** and spatiotemporal misalignment. The failure-mode case — degraded/misaligned sensors — is the one that matters in production and is usually the one no baseline handles. |
| [YuruiAI/DistillDrive](https://github.com/YuruiAI/DistillDrive) | **MIT**, 1,063 b | 127 | 2026-08-30 | **[ICCV 2025]** end-to-end multi-mode driving **distillation**. Distillation is the deployability lever: it is how an E2E planner gets small enough for vehicle compute (same role `Scene3DLite` plays in Layer F). |
| [jiachenli94/Awesome-Interaction-Aware-Trajectory-Prediction](https://github.com/jiachenli94/Awesome-Interaction-Aware-Trajectory-Prediction) | **MIT** (API) | **1,696** | 2026-08-24 | A curated state-of-the-art index for **trajectory prediction**. A reading list, not a dependency — the fastest way to brief an engagement team on the prediction literature. |

### 🔴 What this sweep refused — read before reusing any V2X or cooperative-driving code

Three grants were refused on byte-read, and **all three arrived as `NOASSERTION` from the API**:

- **[ucla-mobility/OpenCDA](https://github.com/ucla-mobility/OpenCDA)** (1,174★) — **Academic
  Software License, not open source.** Grant runs only to *"academic or nonprofit researchers"*;
  *"you are prohibited from further transferring the Software — including any derivatives you make
  thereof"*; *"Commercial entities: please contact the UCLA Mobility Lab … for licensing
  opportunities."* **Hard exclusion** — a cooperative-driving prototype built on it is undeliverable.
- **[riebl/vanetza](https://github.com/riebl/vanetza)** (231★) — **CC-BY-NC, 43,043 b.** The open
  implementation of the **ETSI C-ITS protocol stack**: non-commercial.
- **[Ircama/ELM327-emulator](https://github.com/Ircama/ELM327-emulator)** (708★) — **CC-BY-NC,
  20,849 b**, and it is what MIT-licensed `Automotive-AI` tells you to install to test without a car.

⚠️ **The V2X/C-ITS neighbourhood has no permissive anchor.** `vanetza` CC-BY-NC, `riebl/artery`
GPL-2.0, `eclipse-mosaic/mosaic` EPL-2.0, `sommer/veins` GPL-2.0, `DriveX-devs/VaN3Twin` GPL-2.0.
Permissive options exist only on the *research dataset/model* side —
[DerrickXuNu/v2x-vit](https://github.com/DerrickXuNu/v2x-vit) MIT (348★, stale 2024-09),
[DerrickXuNu/CoBEVT](https://github.com/DerrickXuNu/CoBEVT) Apache-2.0 (263★, stale 2024-08),
[ai4ce/V2X-Sim](https://github.com/ai4ce/V2X-Sim) Apache-2.0 (147★, stale 2025-01). **So a V2X
engagement in EMEA is a copyleft-compliance conversation from day one, not a licence-shopping exercise.**
The one permissive, current, policy-side asset is
[openmobilityfoundation/mobility-data-specification](https://github.com/openmobilityfoundation/mobility-data-specification)
— **CC-BY-4.0** (14,527 b), a *data specification* for right-of-way regulation and geofencing, 754★.

---

## 🔌 New on 2026-11-24 (second pass) — the charging stack, in five layers

> Opened as a virgin plane (0 prior mentions of `OCPP`/`OCPI`/`EVerest`/`SteVe`/`charging station` in
> this KB). **Every licence below is byte-read** from `raw.githubusercontent.com`; the branch each grant
> was actually served from is named, because in this plane **three repos do not default to `main` or
> `master`**. Stars from `gh api -X GET search/repositories`, 2026-11-24, one instrument throughout.

### Layer 1 — The station-side stack (what runs on or beside the charger)

| Repo | ★ | Licence (byte-read) | Served from | Role |
|---|---|---|---|---|
| [EVerest/EVerest](https://github.com/EVerest/EVerest) | 299 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | LF Energy's **EV charging software stack**. Umbrella/meta repo. The permissive anchor of the whole plane. |
| [EVerest/everest-core](https://github.com/EVerest/everest-core) | *n/a* | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | The actual modular runtime. **★ deliberately blank: `search/repositories` returns HTTP 422 on this slug** while `ls-remote` and `raw` both serve it — a false-absence, and cross-writing a star count from another instrument is forbidden here. |
| [SmartEVSE/SmartEVSE-3](https://github.com/SmartEVSE/SmartEVSE-3) | 240 | ✅ MIT (1,065 B) | `master/LICENSE` | Open charging-station hardware + firmware, load balancing. |
| [pazzk-labs/evse](https://github.com/pazzk-labs/evse) | 22 | ⚠️ **GPL-3.0 declared, not byte-read** | *no file on 36 paths* | README states a **dual-licence model** (GPLv3 OSS + paid commercial firmware licence) and the line `License: GNU GPLv3` — but there is no LICENSE file in 12 filenames × 3 branches. A metadata-only grant: record as *declared*. |

### Layer 2 — OCPP: the charger↔back-office protocol (the mandated layer)

| Repo | ★ | Licence (byte-read) | Served from | Role |
|---|---|---|---|---|
| [evcc-io/evcc](https://github.com/evcc-io/evcc) | **7,654** | ✅ MIT (1,089 B) | `master/LICENSE` | The largest repo in this plane by an order of magnitude. Smart charging + an enormous **vendor/device abstraction** across wallboxes, inverters and meters. Its real value to a studio is that abstraction layer. |
| [mobilityhouse/ocpp](https://github.com/mobilityhouse/ocpp) | 1,052 | ✅ MIT (1,074 B) | `master/LICENSE` | Reference **Python** OCPP 1.6 / 2.0.1 implementation. |
| [matth-x/MicroOcpp](https://github.com/matth-x/MicroOcpp) | 547 | ✅ MIT (1,081 B) | `main/LICENSE` | OCPP 1.6 / 2.0.1 client **for microcontrollers** — the embedded path. |
| [ChargeTimeEU/Java-OCA-OCPP](https://github.com/ChargeTimeEU/Java-OCA-OCPP) | 380 | ✅ MIT (1,074 B) | `master/LICENSE` | Java client **and** server library. |
| [lorenzodonini/ocpp-go](https://github.com/lorenzodonini/ocpp-go) | 376 | ✅ MIT (1,056 B) | `master/LICENSE` | Go implementation. |
| [c-jimenez/open-ocpp](https://github.com/c-jimenez/open-ocpp) | 174 | ⚠️ LGPL-2.1 (26,529 B) | **`develop`**`/LICENSE` | C++ OCPP 1.6/2.0.1. **Defaults to `develop`, not `main`/`master`** — and LGPL-2.1, so dynamic linking only. |

### Layer 3 — ISO 15118 / V2G: the vehicle↔charger protocol (Plug & Charge)

| Repo | ★ | Licence (byte-read) | Served from | Role |
|---|---|---|---|---|
| [SwitchEV/RISE-V2G](https://github.com/SwitchEV/RISE-V2G) | 260 | ✅ MIT (1,096 B) | `master/LICENSE.txt` | The long-standing **V2G reference implementation** (ISO 15118-2). |
| [ecog-io/iso15118](https://github.com/ecog-io/iso15118) | 250 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | ISO 15118 **-2, -20 and -8**. The -20 coverage is what the EMEA 2027 duty turns on. |
| [ecog-io/josev](https://github.com/ecog-io/josev) | 164 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | Josev community edition — "an operating system for the V2G charging stack". |
| [ecog-io/pyslac](https://github.com/ecog-io/pyslac) | 56 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | **SLAC** (ISO 15118-3) — the PLC link-layer pairing step. |
| [EVerest/libslac](https://github.com/EVerest/libslac) | 19 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | EVerest's own SLAC implementation. |
| [tux-evse/iso15118-encoders](https://github.com/tux-evse/iso15118-encoders) | 11 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | EXI encoders/decoders for the V2G message set. |
| [Ecognize/openv2g](https://github.com/Ecognize/openv2g) | 26 | ⚠️ LGPL-3.0 (7,650 B) | **`trunk`**`/LICENSE.txt` | Dormant, but **load-bearing**: another repo's grant resolves *to this file* (see Layer 5). **Defaults to `trunk`.** |

### Layer 4 — OCPI: roaming between networks (the layer US federal law names)

| Repo | ★ | Licence (byte-read) | Served from | Role |
|---|---|---|---|---|
| [ocpi/ocpi](https://github.com/ocpi/ocpi) | 602 | 🔴 **NO LICENCE FILE** | *none on 36 paths* | **The OCPI specification itself** — and see the warning below. Defaults to **`2.3.0/release/core`**. |
| [TECHS-Technological-Solutions/ocpi](https://github.com/TECHS-Technological-Solutions/ocpi) | 64 | ✅ MIT (1,085 B) | `master/LICENSE` | Python OCPI implementation. |
| [IZIVIA/ocpi-toolkit](https://github.com/IZIVIA/ocpi-toolkit) | 39 | ✅ MIT (1,049 B) | `main/LICENSE` | Kotlin OCPI library. Self-declares *not* affiliated with the EVRoaming Foundation. |
| [ocpi/ocpi-tool](https://github.com/ocpi/ocpi-tool) | 33 | ✅ MIT (1,060 B) | `main/LICENSE` | Data export from OCPI platforms. |
| [BitzArt/OCPI.Net](https://github.com/BitzArt/OCPI.Net) | 27 | ✅ MIT (1,063 B) | `main/LICENSE` | .NET OCPI implementation. |
| [solidstudiosh/ocpi-schema](https://github.com/solidstudiosh/ocpi-schema) | 20 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | JSON-Schema generator for OCPI 2.1.1+. Useful as a **conformance gate in CI**. |
| [tandemdrive/ocpi-tariffs](https://github.com/tandemdrive/ocpi-tariffs) | 40 | 🔴 **UNRESOLVED** | *none* | OCPI tariff calculation — i.e. *the money*. No LICENSE on 36 paths, no licence line in README, root `Cargo.toml` **404**. Repo is live; the grant is not establishable from the served bytes. **Do not use pending clarification.** |
| [OpenChargingCloud/WWCP_OCPI](https://github.com/OpenChargingCloud/WWCP_OCPI) | 29 | ⚠️ AGPL-3.0 (34,519 B) | `master/LICENSE` | WWCP↔OCPI bridge. **Genuine AGPL** (34,519 B) — contrast with the GPL-3.0 repos at 35,148 B. |

> ### 🔴 The mandated specification has no open grant
> `ocpi/ocpi` carries **no LICENSE file in 12 filenames × 3 branches (36 paths)**, and its README states
> that development of the next version lives in `ocpi/ocpi-3`, *"only accessible to Contributors of the
> EV Roaming Foundation"* — i.e. **membership-gated**. Meanwhile **23 CFR 680.108 requires US charging
> networks to interoperate in accordance with OCPI 2.2.1.** A specification that federal law compels you
> to conform to, published without an open licence, with a membership-gated successor. This is a
> procurement and legal-review line item, not a footnote — and it is the strongest argument in this plane
> for buying the *conformance evidence* as a deliverable.

### Layer 5 — Test, simulation and wire analysis (where the billable evidence is produced)

| Repo | ★ | Licence (byte-read) | Served from | Role |
|---|---|---|---|---|
| [SAP/e-mobility-charging-stations-simulator](https://github.com/SAP/e-mobility-charging-stations-simulator) | 231 | ✅ Apache-2.0 (11,369 B) | `main/LICENSE` | OCPP-J charging-station simulator, **SAP-maintained**. Load-generates the fleet you do not own. |
| [monta-app/ocpp-emulator](https://github.com/monta-app/ocpp-emulator) | 182 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | Kotlin Multiplatform charge-point emulator, vendor-backed. |
| [shiv3/ocpp-cp-simulator](https://github.com/shiv3/ocpp-cp-simulator) | 48 | ✅ Apache-2.0 (11,356 B) | `main/LICENSE` | Simulator written **for AI-agent testing** + CSMS development. |
| [aws-solutions-library-samples/guidance-for-modernizing-electric-vehicle-charging-on-aws](https://github.com/aws-solutions-library-samples/guidance-for-modernizing-electric-vehicle-charging-on-aws) | 94 | ✅ **MIT-0** (945 B) | `main/LICENSE` | OCPP gateway as a proxy, reference architecture. MIT-0 = no attribution duty. |
| [Sevenstax/FreeV2G](https://github.com/Sevenstax/FreeV2G) | 71 | ✅ **MIT (1,181 B)** — *API said `NOASSERTION`* | `master/LICENSE.txt` | Host application for WHITE-BEET V2G modules. **A permissive grant the API hid** — a rescue, not a trap. |
| [uhi22/pyPLC](https://github.com/uhi22/pyPLC) | 242 | ⚠️ GPL-3.0 (35,148 B) | `master/LICENSE.md` | CCS charging investigation in Python. Excellent for lab work, copyleft for product. |
| [uhi22/ccs32clara](https://github.com/uhi22/ccs32clara) | 118 | ⚠️ GPL-3.0 (35,148 B) | `main/LICENSE` | STM32 + QCA7005 CCS charge controller. |
| [dspace-group/dsV2Gshark](https://github.com/dspace-group/dsV2Gshark) | 115 | 🔴 **MIT *and* GPL-2.0, split by directory** (19,512 B) | `main/LICENSE` | See the trap note below. |
| [ChargePoint/wireshark-v2g](https://github.com/ChargePoint/wireshark-v2g) | 65 | 🔴 **Licence by reference** (18,308 B) | `main/LICENSE` | See the trap note below. |

> ### 🔴 Two licence traps new to this KB, both in the wire-analysis layer, both `NOASSERTION` in the API
>
> **1. The directory-scoped licence map — `dsV2Gshark` (115★).** A single 19,512 B LICENSE file opens:
> *"The project is licensed under the MIT licence. Files that involve the Wireshark API are licensed
> under the GPL-2.0. This applies to all files in `Wireshark/`. Files in
> `V2G_Libraries/Third_Party/` have their own licenses, as described therein."* So the repo is MIT **and**
> GPL-2.0 **and** an unenumerated third-party set — **partitioned by directory**. The sting: the
> *deliverable* is the Wireshark dissector, which is the **GPL-2.0** part. "dsV2Gshark is MIT" is true of
> the repo and false of the thing you would ship. Stronger than the concatenated-licences trap
> (`InvoicePlane`, travel plane): here the answer depends on **which directory you copy from**.
>
> **2. Licence by reference to another project — `ChargePoint/wireshark-v2g` (65★).** Its LICENSE reads,
> in full at the top: *"This license consists of two parts / Part I: Distribution of this wireshark
> dissector / Part II: Reference the openv2g license."* The grant is **not self-contained**: resolving it
> means opening `Ecognize/openv2g` → **LGPL-3.0, 7,650 B, on the `trunk` branch**. A licence whose terms
> live in a third repository, on a non-default branch name, in a dormant project. **New rule: a LICENSE
> file that cites another project's licence is unresolved until that other file has been byte-read too.**

---

## ♻️ Layer S — the **vehicle circularity & material-accounting** substrate (added 2026-11-30, seventh pass)

The seventh pass's plane: **end-of-life vehicles, recycled content and life-cycle material accounting.**
Virgin by control grep over the eight cloned files (`remanufactur` 0, `dismantl` 0, `recycl` 0,
`recycled content` 0, `circular economy` 0, `scrappage` 0, `CRMA` 0, `LCA` 0, `brightway` 0, `openLCA` 0,
`ecoinvent` 0, `material flow` 0, `ELV Regulation` 0).

🔴 **Layer letter note.** This file already uses **`Layer R` twice** — the fourth pass's virtual-engineering
layer and the sixth pass's energy-and-emissions layer. That collision is recorded rather than fixed:
renumbering would rewrite history in a file whose value *is* its history. This layer is **S**.

**The structural fact that decides how to use this layer:** the **operations** tier of this plane
(dismantling, depollution, scrapping) is **empty for the third consecutive measurement**, while the
**accounting** tier below is substantial and permissive. There is nothing here to customise and a great
deal here to compute — see **N92**.

### S.1 — The engine tier: build freely

| Repo | Licence (byte-read) | ★ | HEAD | Branch | Why it is a base |
|---|---|--:|---|---|---|
| [polca/premise](https://github.com/polca/premise) | ✅ **BSD-3-Clause** (1,569 B, `9fb8038707c9`) | 193 | **2026-11-30** | `master` | Builds **prospective** LCA databases by coupling integrated-assessment-model output to an LCI database. The artefact that turns "today's impact" into "impact under a 2032 scenario" — which is the shape every recycled-content target needs. |
| [brightway-lca/brightway2](https://github.com/brightway-lca/brightway2) | ✅ **BSD-3-Clause** (1,514 B, `00983cefb3f5`) | 147 | **2026-11-30** | `master` | The framework metapackage. Copyright now reads **Brightway Labs GmbH** — a commercial entity behind the stack, which is a maintenance signal and a diligence item. |
| [brightway-lca/brightway2-calc](https://github.com/brightway-lca/brightway2-calc) | ✅ **BSD-3-Clause** (1,499 B, `6f712099f23b`) | 28 | **2026-11-30** | `main` | The calculation engine proper. |
| [brightway-lca/brightway2-io](https://github.com/brightway-lca/brightway2-io) | ✅ **BSD-3-Clause** (1,498 B, `76dfe4956b91`) | 44 | 2026-11-18 | `main` | Import/export — **the component that touches the licensed databases**, so the one whose terms matter most in a delivery. |
| [brightway-lca/bw_timex](https://github.com/brightway-lca/bw_timex) | ✅ **BSD-3-Clause** (1,674 B, `012dc70db4fc`) | 56 | 2026-10-29 | `main` | Time-explicit LCA. A dated target is a time-explicit claim; this is the component that makes it one. |
| [polca/pathways](https://github.com/polca/pathways) | ✅ **BSD-3-Clause** (1,521 B, `688048c8c34d`) | 24 | 2026-10-15 | `main` | Scenario-wide LCA across a whole pathway rather than one product. |
| [flechtenberg/pulpo](https://github.com/flechtenberg/pulpo) | ✅ **BSD-3-Clause** (1,530 B, `8a3e554357f0`) | 37 | 2026-10-06 | `master` | Life-cycle **optimisation**: picks a configuration rather than scoring one. The nearest thing on this plane to a decision engine. |
| [CIRAIG/Regioinvent](https://github.com/CIRAIG/Regioinvent) | ✅ **BSD-3-Clause** (1,529 B, `1383731a1232`) | 28 | 2026-11-03 | `master` | Regionalises LCI processes using trade data — **the mechanism that makes a global dataset answer a regional question**, which is exactly the NA/EMEA/APAC/LATAM problem this KB is organised around. |
| [IndEcol/ODYM](https://github.com/IndEcol/ODYM) | ✅ **MIT** (1,117 B, `e3eb94374b2a`) | 106 | ⏸ 2025-09-26 | `master` | Open Dynamic Material Systems Model — the dynamic material stock-and-flow framework. **No push in 14 months**; the method and the MIT grant are the value. |
| [IndEcol/RECC-ODYM](https://github.com/IndEcol/RECC-ODYM) | ✅ **MIT** (1,071 B, `f928c3957e2e`) | 32 | 2026-11-13 | `master` | The Resource-Efficiency / Climate-Change model on ODYM. **The closest existing artefact to a vehicle-fleet material model** — start here rather than from nothing. |
| [matthieu-str/mescal](https://github.com/matthieu-str/mescal) | ✅ **MIT** (1,072 B, `6c57d56c383b`) | 13 | 2026-11-20 | `master` | Couples energy-system models to LCA. |
| [IndEcol/IE_data_commons](https://github.com/IndEcol/IE_data_commons) | ✅ **MIT** (1,075 B, `73ae71edc744`) | 28 | 2026-11-25 | `master` | A commons of structured industrial-ecology data — the open counterweight to the paid register, and the right place to look before buying. |
| [ccomb/volca](https://github.com/ccomb/volca) | ✅ **Apache-2.0** (11,357 B, `7df059597099`) | 12 | **2026-11-30** | `main` | Listed here as well as in the agent tier because it is **both**: an engine and an MCP surface. Reads six LCA interchange formats. |

### S.2 — The tier to architect around, not to embed

| Repo | Licence (byte-read) | ★ | HEAD | The constraint, stated plainly |
|---|---|--:|---|---|
| [GreenDelta/olca-app](https://github.com/GreenDelta/olca-app) | ⚠️ **MPL-2.0** (16,726 B, `9744cedce099`) | 273 | 2026-11-26 | **File-level copyleft.** Modify openLCA's own files and those files must be published; a separate module that calls it need not be. Mirrors the SUMO/EPL-2.0 decision the sixth pass already made — **separate module from day one**. |
| [LCA-ActivityBrowser/activity-browser](https://github.com/LCA-ActivityBrowser/activity-browser) | ⚠️ **LGPL-3.0** (7,651 B, `3b7f43ac63ac`) | 211 | **2026-11-30** | The GUI over a BSD-3 engine. **Link against it; do not fold it into a closed product.** If the client needs a bespoke UI, build it on the BSD-3 engine and leave this one alongside. |
| [IndEcol/pymrio](https://github.com/IndEcol/pymrio) | ⚠️ **LGPL-3.0** (7,375 B, `a2e428d7a0b0`) — GitHub says `NOASSERTION` | 227 | 2026-10-22 | Multi-regional input-output analysis. **The licence field is wrong, not missing** (N95) — diligence must cite the byte-read, because a client's own scanner will flag this repo as unlicensed. |
| [polca/unfold](https://github.com/polca/unfold) | 🔴 **AGPL-3.0** (34,523 B, `a2f9ffbf32ee`) | 15 | 2025-11-19 | Packs and unpacks scenario LCA databases. 🔴 **The strongest copyleft in the stack sits on the data-distribution step.** A hosted service that distributes databases through `unfold` triggers AGPL §13. **This is the single highest-risk line in Layer S.** |
| [polca/ScenarioLink](https://github.com/polca/ScenarioLink) | ⚠️ **LGPL-3.0** (7,651 B, `3b7f43ac63ac`) | 13 | 2025-05-23 | Activity Browser plugin with a **byte-identical** LICENSE to its host. Inherits the host's terms. |
| [MaximeAgez/pylcaio](https://github.com/MaximeAgez/pylcaio) | 🔴 **GPL-2.0** (18,046 B, `3127907a7623`) | 47 | 2025-07-28 | Hybridises process LCA with input-output. **Strong copyleft on the method**, and the only GPL-2.0 byte-read in this KB. CIRAIG, Montréal. |
| [IndEcol/country_converter](https://github.com/IndEcol/country_converter) | 🔴 **GPL-3.0** (32,463 B, `9429abc603c8`) | 262 | 2026-10-13 | A trivial utility with a non-trivial licence. **2,685 B shorter than this KB's canonical GPL-3.0** because the "How to Apply" appendix is omitted — a digest whitelist would miss it. The kind of dependency that enters a build through a transitive requirement and is never reviewed. |

### S.3 — The counter-example that proves the gap is supply, not feasibility

| Repo | Licence (byte-read) | ★ | HEAD | Why it is in an automotive KB |
|---|---|--:|---|---|
| [NatLabRockies/PV_ICE](https://github.com/NatLabRockies/PV_ICE) | ✅ **BSD-3-Clause** (1,670 B, `11f3b75b65d1`) — GitHub says `NOASSERTION` | 45 | 2026-11-23 | Energy **and mass** flows for solar-PV circularity: installed stock, retirement, material recovery. **This is precisely the artefact the vehicle plane lacks**, built and maintained for another sector by a national lab. It is the proof that the shape is feasible and that nobody has built it for vehicles — and it is a usable template, since the stock-and-flow mathematics is not PV-specific. |
| [HyVoid/eu-ppwr-compliance-tracker](https://github.com/HyVoid/eu-ppwr-compliance-tracker) | ✅ **Apache-2.0** (11,346 B, `96456d5a3f6f`) | 0 | 2026-11-22 | A per-regulation compliance tracker for the EU **packaging** regulation, stood up within weeks of it. Tabled at 0★ purely as a shape finding: **for Reg. (EU) 2026/1738, in force since 13-Aug-2026, no equivalent exists.** |
| [artiso-ai/dppvalidator](https://github.com/artiso-ai/dppvalidator) | ✅ **MIT** (1,066 B, `ea20056fb4a7`) | 10 | 2026-05-10 | Validator for product-passport payloads — a bridge to the held DPP plane and a plausible component for an Art. 11 payload check, but **not a vehicle artefact**. |

**The Layer S verdict in one line:** *compute on BSD-3 (Brightway + premise + Regioinvent), expose through
Apache-2.0 (volca/MCP), keep MPL/LGPL tools alongside as separate processes, never ship `unfold`, and budget
for ecoinvent because no permissive substitute was found.*

## 🌍 Layer R — the **vehicle energy & emissions** substrate (added 2026-11-30, sixth pass)

The sixth pass's plane: **real-world energy/fuel consumption, tailpipe and non-exhaust emissions, and
fleet-CO2 regulatory accounting.** Control-grepped virgin before searching — `CO2` 0, `WLTP` 0, `RDE` 0,
`pollut*` 0, `NOx` 0, `particulate*` 0, `tailpipe` 0, `fuel economy` 0, `driving cycle` 0, `Euro 7` 0.
The 7 pre-existing `emission*` hits were **one** Scope-3 supply-chain carbon repo plus one line on
Mexico's NOM — i.e. corporate carbon accounting, never the vehicle. `homologat*` 13 and `type-approval` 35
were **held, but entirely on the safety/ADAS/AI-Act axis**: this layer is the *environmental* axis of the
same word. Per the rule established on the claims plane, **a prior presence on one axis is not coverage of
the other.**

🔴 **The structural finding of this layer (N82): the licence is predicted by WHICH ARM OF THE STATE
published the artefact, not by the domain.** The regulator's own certified model is copyleft, or
copyleft-by-reference, or absent. The national research lab's model is permissive. The academic's model is
permissive but hides its grant in a package manifest. **The artefact you most need — the one that *is* the
regulation — is the least usable.**

### R1 — Permissive & usable (byte-read, `ls-remote` re-resolved, default branch resolved by symref)

| Repo | Licence (byte-read) | ★ | HEAD | Branch | Notes |
|---|---|--:|---|---|---|
| [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | ⚠️ **EPL-2.0** (14,197 B, `8c349f80764d`) | 4,296 | **2026-11-29** | `main` | Microscopic traffic simulation carrying the **HBEFA / PHEMlight emission modules** — the only high-activity artefact on this plane. **EPL-2.0 is file-level copyleft**: modifications to SUMO's own files must be released, a separate module calling it need not be. Pushed the day before this pass. |
| [gsoh/VED](https://github.com/gsoh/VED) | ✅ **Apache-2.0** (11,346 B, `9856fba48097`) | 145 | 2022-01-26 | `master` | **Vehicle Energy Dataset** (IEEE T-ITS) — large-scale real-world fuel/energy traces. A **dataset, not a library**: cite it and train on it, do not expect maintenance. Its 11,346 B Apache differs from the two canonical lengths this KB holds — see N84. |
| [NatLabRockies/fastsim](https://github.com/NatLabRockies/fastsim) | ✅ **Apache-2.0** (11,357 B, `c71d239df917`) | 68 | 2026-11-17 | **`fastsim-3`** | **FASTSim** — powertrain energy & efficiency simulation across ICE / HEV / PHEV / BEV, light-duty through heavy-duty. The best-maintained permissive consumption model on the plane. ⚠️ Default branch is **neither `main` nor `master`** (N90). Digest **cleared by this KB's whitelist without a prose read** — identical on `fastsim-3` and `master`. |
| [atmoschem/vein](https://github.com/atmoschem/vein) | ✅ **MIT** — *declared in `DESCRIPTION`, **not** in `LICENSE`* | 51 | **2026-11-27** | `master` | **VEIN — Vehicular Emissions INventories** (R + Fortran + OpenMP). 🔴 Its `LICENSE` is a **62-byte copyright stub**; the grant is `License: MIT + file LICENSE` in `DESCRIPTION` — see **N83**. **Brazilian-authored and actively maintained** — the LATAM-origin permissive artefact this KB recorded as missing on the previous plane. |
| [atmoschem/EmissV](https://github.com/atmoschem/EmissV) | ✅ **MIT** — *declared in `DESCRIPTION`* | 46 | 2026-04-08 | `master` | Builds emissions inputs for air-quality models; the companion to VEIN. `LICENSE` is a **51-byte stub** (N83). Brazilian-authored. |
| [NatLabRockies/routee-compass](https://github.com/NatLabRockies/routee-compass) | ✅ **BSD-3-Clause** (1,483 B, `e0fa93332ba6`) | 31 | **2026-11-26** | `main` | **Energy-aware vehicle routing engine** — routes on energy cost, not time or distance. ⚠️ Licence file has **no family title line**, opening straight at `Copyright 2023`; verified BSD-3 by prose (3 numbered clauses, no-endorsement present). Generalises N73(b) from MIT to BSD-3. |
| [NatLabRockies/routee-powertrain](https://github.com/NatLabRockies/routee-powertrain) | ✅ **BSD-3-Clause** (1,528 B, `0fc1a605eed2`) | 18 | 2026-09-11 | `main` | Predicts energy use **per road link** — the layer that turns a FASTSim vehicle model into a network-scale estimate. Pairs directly with `routee-compass`. |
| [IdahoLabResearch/PyEmission](https://github.com/IdahoLabResearch/PyEmission) | ✅ **Apache-2.0** (11,357 B, `c71d239df917`) | 7 | 2026-06-18 | `main` | Python estimation of **vehicular emissions and fuel consumption**. Low stars, but a **second national lab publishing permissive on the same digest as FASTSim** — the evidence for N82. |
| [mit-wu-lab/IntersectionZoo](https://github.com/mit-wu-lab/IntersectionZoo) | ✅ **MIT** (1,141 B, `f71b6a6f8e49`) | 76 | 2025-05-11 | `main` | **Eco-driving benchmark** for multi-agent contextual RL at signalised intersections. The only artefact on this plane shaped as an *agent* benchmark rather than a physics model. |

### R2 — ⚠️ The artefacts that **are** the regulation, and why none of them is a dependency

These are the tools a type-approval or compliance filing actually runs through. **Not one is permissive.**

| Repo | Licence (byte-read) | ★ | HEAD | Branch | Why it is not a dependency |
|---|---|--:|---|---|---|
| [USEPA/EPA_MOVES_Model](https://github.com/USEPA/EPA_MOVES_Model) | 🔴 **GPL — by unversioned reference** (183 B, `26da4aa53fb7`) | 109 | 2026-11-17 | `master` | EPA's official mobile-source emissions model. Its `License.txt` is a **183-byte pointer**: *"Licensed for use pursuant to the GNU General Public License (GPL)"* + a gnu.org URL. **No version, no licence body** — and GPL-2 and GPL-3 are mutually incompatible, so the downstream obligation is **undetermined**. Copyleft, not public domain. See **N89**. |
| [JRCSTU/CO2MPAS-TA](https://github.com/JRCSTU/CO2MPAS-TA) | ⚠️ **EUPL-1.1** (13,141 B, `ea41d0dab8c7`) | 27 | 2023-11-15 | `master` | **The EU's own type-approving simulator** — predicts NEDC CO2 from WLTP. Reciprocal (copyleft) licence, and **stale since 2023** while Euro 7 went live on 2026-11-29. The single clearest instance of N82. |
| [JRCSTU/gearshift_calculation_tool](https://github.com/JRCSTU/gearshift_calculation_tool) | ⚠️ **EUPL-1.2** (13,827 B, `6fc9e709ccbf`) | 8 | 2022-07-15 | `main` | JRC's **JR-Shift** gearshift calculation for WLTP. Different EUPL version *and* digest from CO2MPAS — see N85. |
| [ankostis/rdechecker](https://github.com/ankostis/rdechecker) | ⚠️ **EUPL-1.1** (13,141 B, `ea41d0dab8c7`) | 2 | 2017-12-24 | `master` | Validates & archives **Real-Driving-Emissions** files. Tiny and stale, but **byte-identical EUPL to CO2MPAS across an unrelated estate** — which is what makes `ea41d0dab8c7` a usable whitelist entry. |
| [USEPA/EPA_OMEGA_Model](https://github.com/USEPA/EPA_OMEGA_Model) | ❌ **No licence, and no README** | 22 | 2025-11-07 | **`developer`** | EPA's light-duty GHG policy model. Probed at every common path **and every case variant** on its default branch: nothing. Unusable. ⚠️ Default branch is `developer` (N90). |
| [JRCSTU/wltp](https://github.com/JRCSTU/wltp) | ⚠️ EUPL (14,837 B, `ee72a7de63b9`) | 15 | 2021-10-08 | `master` | **Author-declared dead**: the description reads *"UNFINISHED: use this instead: …/gearshift_calculation_tool"*. Recorded so no later pass tables it as the WLTP artefact. |

### R3 — ❌ Rejected on this plane, with the evidence so nobody re-probes

| Artefact | Verdict |
|---|---|
| [GIScience/openfuelservice](https://github.com/GIScience/openfuelservice) · 19★ | ❌ **GPL-3.0** (35,149 B, `3972dc9744f6`). Note: **one byte off** this KB's held GPL-3.0 length of 35,148 B — a trailing-newline difference, and further proof that length is not identity (N84). |
| [ziranw/MOVESTAR-Fuel-and-Emission-Model](https://github.com/ziranw/MOVESTAR-Fuel-and-Emission-Model) · 17★ | ❌ **No licence** at any probed path or case variant. A MOVES-derived simplified model — so it would inherit MOVES' unresolved GPL anyway. |
| `mlco2/codecarbon` · 1,956★ · `hubblo-org/scaphandre` · 2,018★ · `cloud-carbon-footprint` · 1,053★ | ❌ **Vocabulary collision, and it dominates the plane** — all three are **software/datacentre** carbon, not vehicles. `topic:carbon-footprint` is led by compute tooling by ~20× the stars of the real work. See **N87**. |
| [TUMFTM/laptime-simulation](https://github.com/TUMFTM/laptime-simulation) · 170★ | ⚠️ **LGPL-3.0** and **motorsport lap-time**, not emissions. Noted because `motorsport` was virgin ground (1 hit) — it has real supply, but it is copyleft and a different plane. |
| `Saalamandras/odoo-vfu-manager` · 0★ | ❌ No licence, 0★ — an **Odoo ELV/depollution module**. Independently **confirms the previous pass's ELV verdict**: the circularity plane's supply really is empty. Do not re-probe. |

### R4 — 🔴 Measured absences on this plane (recorded so they are not re-run)

- **No open artefact for Euro 7's new legs.** Brake particulates, tyre abrasion and battery durability are
  now in scope as of 2026-11-29, and there is **no open measurement or estimation artefact for any of the
  three**. This is the largest single gap this KB has recorded on a *live* regulatory deadline.
- **No open fleet-CO2 compliance engine** for any regime — EU 2019/631, China CAFC, India CAFE-3 or Brazil
  PROCONVE L8. The accounting is spreadsheet-and-consultant work everywhere.
- **No open type-approval dossier or homologation workflow tool.** `vehicle certification compliance`
  returns six repositories in total, **every one at 0★ and unlicensed**.
- **No LATAM or APAC artefact in R2** — the regulator tier is EU and US only. R1's LATAM presence
  (`atmoschem/*`, Brazil) is **academic**, not regulatory.

## 🧾 Layer Q — the permissive **vehicle-identity & claims-privacy** substrate (added 2026-11-29, fifth pass)

The post-crash claims plane's one genuinely strong open layer. **Every row byte-read and re-resolved by
`ls-remote`.** The reason this layer is rich while the valuation layer is empty is a single structural
fact: **NHTSA vPIC is a free public register, and parts/labour prices are not.**

### Q1 — VIN identity resolution (seven permissive artefacts)

| Repo | Licence (byte-read) | ★ | HEAD | Branch | Notes |
|---|---|--:|---|---|---|
| [cardog-ai/corgi](https://github.com/cardog-ai/corgi) | **ISC** (743 B, `039f667487a3`) | 332 | 2026-04-25 | `master` | *"TypeScript library for decoding and validating VINs using a customized **VPIC** database."* Highest-starred permissive VIN artefact. **ISC is the rarest permissive licence in this KB** — functionally MIT-equivalent, shorter. |
| [mickeyl/LTSupportAutomotive](https://github.com/mickeyl/LTSupportAutomotive) | **MIT** (1,070 B, `cfe2fa5e02b3`) | 257 | 2024-07-05 | `master` | iOS/watchOS/macOS library for **OBD2 + VIN decoding**. ⚠️ Licence file carries **no title line** — see N73. Bridges this plane to the KB's held diagnostic-access plane. |
| [idlesign/vininfo](https://github.com/idlesign/vininfo) | **BSD-3-Clause** (1,500 B, `4495c13ae2f8`) | 155 | **2026-11-15** | `master` | Extracts year/plant/manufacturer/WMI from a VIN, offline. **Pushed 14 days before this pass.** ⚠️ Its three BSD conditions are **bullets, not numbers** — see N73. |
| [varungupta31/dashcam_anonymizer](https://github.com/varungupta31/dashcam_anonymizer) | **MIT** (1,068 B, `d9d7d8793262`) | 102 | 2025-09-18 | `master` | **Blurs human faces and vehicle licence plates** in video and images (YOLOv8). Not a VIN tool — **the GDPR/LGPD pre-ingest gate for any claims photo pipeline.** The single most useful artefact on this plane for an EMEA or LATAM engagement. |
| [sunrise-php/vin](https://github.com/sunrise-php/vin) | **MIT** (1,071 B, `2929c96ad95b`) | 88 | **2026-11-20** | `master` | VIN decoder for PHP 7.1+ **based on ISO-3779** — the only artefact here that names the ISO standard. **Pushed 9 days before this pass.** |
| [frankely/vin-decoder](https://github.com/frankely/vin-decoder) | **MIT** (1,069 B, `f12d9c8dd0ec`) | 58 | 2024-04-01 | `main` | Plain VIN decoder. Thin, but a clean permissive reference. |
| [ShaggyTech/nhtsa-api-wrapper](https://github.com/ShaggyTech/nhtsa-api-wrapper) | **MIT** (1,090 B, `b29ee688000f`) | 40 | 2026-02-24 | `main` | *"Decode and Validate Vehicle VINs — JS client wrapper for the **nhtsa.dot.gov vPIC** Vehicles API."* **This repo is the mechanism made visible**: a maintained client for a free government register. |
| [adaptant-labs/vin-decoder-dart](https://github.com/adaptant-labs/vin-decoder-dart) | **Apache-2.0** (11,358 B, `cfc7749b96f6`) | 37 | 2024-06-09 | `master` | VIN decode/validate/generate for Dart. 🟢 **Grant cleared by DIGEST WHITELIST without a prose read — see N74.** |

### Q2 — what is *not* here, measured

- 🔴 **No open valuation artefact.** `repair estimate parts pricing` → every hit **0★** (`AutoEstimateAI`,
  `VDIP`, `automobile-intelligence`, `BayOPS-AI`, `mobile-part-iq`). `vehicle valuation pricing used car`
  → max 5★, all student projects. **The tier is empty, not merely thin.**
- 🔴 **No open total-loss or salvage artefact.** `total loss salvage vehicle` returns VIN-check SEO spam
  (`VINCheckup2026`, `vehicle-plainly`) and two unlicensed auction scrapers
  ([rebrowser/copart-dataset](https://github.com/rebrowser/copart-dataset) 9★, `SalvageAlert-auctions-dataset`).
- 🔴 **No open body-shop / garage management system.** `garage management workshop auto repair` → **every
  hit 0★.** The repairer's vertical-software tier does not exist in open source. Recorded honestly rather
  than padded — see `verticals/solutions.md`.
- 🔴 **No ACORD implementation.** The only ACORD-shaped repo is
  [api-evangelist/acord](https://github.com/api-evangelist/acord) (5★, **no licence**), and it is a
  catalogue of API specs. The insurance *messaging* standard has no open implementation on this plane.
- ⚠️ **openIMIS exists but is out of plane** — `openimis/*` is health **microinsurance** (GPL-3.0
  backend modules), not motor. Recorded so the next pass does not re-probe it as a motor claims platform.
- 🔴 **No regional origin at any tier.** Every artefact above originates from a North American or
  European individual or org. The one non-NA/EU artefact the plane produced,
  [SoySauceNZ/tf-crash-severity](https://github.com/SoySauceNZ/tf-crash-severity) (MIT, 8★, NZ, road-crash
  severity from satellite road features), is **stale at 2021-04-28**. **There is no APAC-, LATAM- or
  EMEA-origin permissive claims artefact to adopt** — which matters because LATAM is this plane's adoption
  leader (see `intel/market.md`).

## 🧭 Layer AA — the **mileage-register client** substrate (added 2026-12-05, fifteenth pass)

**The layer exists only where a register publishes an endpoint.** That is the whole shape of this layer and
it is `N144`: fourteen clients exist for the two national registers that expose a channel, and **zero**
exist for the two that do not — including Belgium's, which is the best register on Earth. **Licences
byte-read 2026-12-05** from `raw.githubusercontent.com/<slug>/HEAD/<file>`; liveness by `git ls-remote`
(**15 LIVE, 2 negative controls DEAD**); positive control `apache/.github` 11,357 B `c71d239df917`.

### AA1 — UK / DVSA MOT History API (per-test odometer reading of every test on record; data under **OGL v3.0**)

| Repo | Licence (byte-read) | ★ | Pushed | Note |
|---|---|---|---|---|
| 🎯 [tigattack/dvsa-mot-history-api-py](https://github.com/tigattack/dvsa-mot-history-api-py) | **MIT** 1,066 B `d6f926704263` | 5 | 2026-11-19 | **Best-maintained client on the plane.** Python SDK. The adoption anchor for any UK leg. |
| [0xnu/mothistory](https://github.com/0xnu/mothistory) | **MIT** 1,107 B `f1f5b0929262` | 3 | 2025-07-19 | SDK. |
| [0xnu/mot-py-sdk](https://github.com/0xnu/mot-py-sdk) | **MIT** 1,107 B `f1f5b0929262` | 1 | 2025-01-14 | ⚠️ Same author, **byte- and sha-identical** licence to the above — **two repos, one source.** |
| [chasemystatus/mot-history-checker](https://github.com/chasemystatus/mot-history-checker) | **MIT** 1,069 B `0177fe80cb63` | 1 | **2026-11-29** | Netlify function + server-side DVSA call. Six days before this pass. |
| [djam90/check-mot](https://github.com/djam90/check-mot) | **MIT** 1,112 B `ccf66b57399b` (`LICENSE.md`) | 4 | 2018-04-10 | 🔴 PHP, **stale by eight years**. |
| [johnhazellautorepairs/MOT.NET](https://github.com/johnhazellautorepairs/MOT.NET) | ⚠️ **LGPL-3.0** | 1 | 2023-04-08 | Only .NET client, only copyleft one. |
| [dvsa/mot-history-api-documentation](https://github.com/dvsa/mot-history-api-documentation) | ❌ **No licence file** (17 names) | 3 | 2025-09-24 | 🔴 **The regulator's own repo, unlicensed** (`N155`). **The data is OGL v3.0; the docs cannot be vendored.** Read the field list, write your own client — which is what all six above did. |

🔴 **The access caveat that decides a design:** the API is free but **gated** — you register, state your
intended use, and receive an API key plus OAuth client credentials. **And the DVSA bulk open-data product
is anonymised with registrations removed, so it cannot trace one vehicle.** ==> **Per-vehicle traceability
is deliberately absent from the open channel and present only behind the gate. Budget for the approval
step; it is a lead time, not a line of code.**

### AA2 — Netherlands / RDW open data (CC0; publishes the odometer **judgement**, not the readings)

| Repo | Licence (byte-read) | ★ | Pushed | Note |
|---|---|---|---|---|
| 🎯 [friedt/kenteken-check-NL-RDW](https://github.com/friedt/kenteken-check-NL-RDW) | **MIT** 1,082 B `b0f5fd8d17f2` | **7** | **2026-12-02** | **Most-starred and freshest client on the plane — three days before this pass.** |
| 🎯 [j3lte/rdw-data](https://github.com/j3lte/rdw-data) | **MIT** 1,096 B `3ee97c3395dd` | 5 | 2026-06-18 | Deno/Node. Wraps the dataset family that **includes `jqs4-4kvw`, the odometer-judgement code table**. |
| [LJFloor/RdwApi](https://github.com/LJFloor/RdwApi) | **MIT** 1,064 B `1484b225df00` | 3 | 2025-07-12 | **Smallest MIT file measured this pass.** |
| [deBrandSoftware/rdw-opendata](https://github.com/deBrandSoftware/rdw-opendata) | **MIT** 1,084 B `28f626061df5` | 2 | 2023-06-22 | Composer/PHP. |
| [dovereem/rdw-api-client](https://github.com/dovereem/rdw-api-client) | **MIT** 1,460 B `1090e16630df` | 1 | 2026-01-13 | ⚠️ **Largest MIT file measured this pass — 394 B more than `LJFloor`'s, identical grant.** |
| [jdkweb/rdw-api](https://github.com/jdkweb/rdw-api) | ⚠️ **GPL-3.0** | 1 | 2026-01-14 | Laravel; `jdkweb/rdw-api-filament` is its GPL-3.0 extension. |
| [maximnl/RDW_OPENDATA](https://github.com/maximnl/RDW_OPENDATA) | **CC0-1.0** | 1 | 2023-11-08 | Data, not code — **and CC0 matches RDW's own dataset licence.** |

🔴 **The structural defect to design around: RDW publishes `tellerstandoordeel` — a verdict code — under
CC0, and the readings behind it are not in the open channel.** A register that ships only the verdict
**cannot be audited and cannot support a dispute.** ==> **If you build the register in `P520`, ship the
series and derive the verdict from it. Do not copy this half of the Dutch design.**

### AA3 — vehicle identity and reading, cross-plane (the half that does exist)

| Repo | Licence (byte-read) | ★ | Note |
|---|---|---|---|
| 🎯 [mickeyl/LTSupportAutomotive](https://github.com/mickeyl/LTSupportAutomotive) | **MIT** 1,070 B `cfe2fa5e02b3` | **257** | **OBD2 *and* VIN decoding in one permissive library** — the strongest permissive anchor reachable from this plane, and already load-bearing in `§Q1` and the diagnostics layer. |
| 🎯 [navyansh1/CAR-OBD-Dashboard-AI](https://github.com/navyansh1/CAR-OBD-Dashboard-AI) | **MIT** 1,073 B `d09c59e60f35` | 29 | Live OBD-II read over ELM327. ⚠️ **Do not fork `go4vik/CAR-OBD-Dashboard-AI` instead — it is a byte-identical clone.** |
| 🎯 [Garcy99/OpenOBD](https://github.com/Garcy99/OpenOBD) | **MIT** 1,077 B `c3bbc4dc6b63` | 0 | **Odometer-and-VIN cross-module consistency** — the detection primitive. |
| [The-Osint-Toolbox/Vehicle-OSINT](https://github.com/The-Osint-Toolbox/Vehicle-OSINT) | ❌ **No licence file** | 37 | Highest-starred vehicle-lookup **index**. A link list, not an implementation — do not quote it as supply. |

### 🔬 Licence-byte register, extended — and three results are new constants for the whole fleet

1. 🆕 ***!!! THE APACHE-2.0 CANONICAL FILE HAS A ONE-BYTE SIBLING, AND THE DIFFERENCE IS A SINGLE LEADING
   BLANK LINE.*** `traccar/traccar` serves **Apache-2.0 at 11,358 B `cfc7749b96f6`** against the canonical
   **11,357 B `c71d239df917`**. Diffed directly: `0a1 > ` — **one empty line prepended, nothing else.**
   **The purest demonstration this KB has produced that a one-byte delta changes the sha and tells you
   nothing about the grant.**
2. 🆕 **GPL-3.0 now has THREE measured sizes, each two bytes apart:** **35,147 B `8ceb4b9ee5ad`** (openemr,
   travel 40) · **35,149 B `3972dc9744f6`** (yosis2003/education 25, retail 26, `WorkDapp/OdometerFraud`,
   **`frappe/erpnext`** — **four sightings across four industries**) · 🆕 **35,151 B `e79e9c8a0c85`**
   (`Dolibarr/dolibarr`). **One SPDX identifier, three canonical artefacts, 4 bytes of total spread.**
3. 🆕 ***!!! THE 17-NAME PROBE LIST JUST EARNED ITS KEEP ON A 41,895★ PROJECT.*** `frappe/erpnext` carries a
   GPL-3.0 badge and returns **404 on `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `COPYING.LESSER`,
   `licence` and `LICENCE`** — a seven-name probe reports it as **unlicensed**. The grant is at
   **`license.txt`**, lowercase. ==> **A short probe list does not produce "no licence"; it produces a
   FALSE NEGATIVE on a top-50 open-source project. Use all seventeen names, always.**
4. 🆕 **Seventh sighting of `NOASSERTION`, and the seventh time it means something else.** `odoo/odoo`
   (56,331★) shows **NOASSERTION** and its `LICENSE` is **43,529 B of clean LGPL-3.0** — confirmed by
   reading it: *"Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3"*, 11 `lesser`
   markers, with a two-line pointer header to `COPYRIGHT`. **`NOASSERTION` is an absence of parsing, not a
   signal about the licence. Read the file.**
5. **AGPL-3.0 second size:** `fleetbase/fleetbase` **34,353 B `cf968c541adc`** against education 25's
   **34,522 B `20b067f86de3`** (`philipptrenz/covidpass.eu`). **169 bytes apart, same identifier.**

### 🔴 Declared gaps for this layer

- 🔴 **Belgium: zero clients, and there is nothing to write one against.** Car-Pass holds **345,500,000
  readings** and publishes **no API**. **Not a supply gap — a channel gap, and no amount of open source
  fixes it.**
- 🔴 **United States: zero clients for NMVTIS** (9 repos, 0 at ≥10★). The sole implementation is a junkyard
  management system with **no licence file**.
- 🔴 **No client exists for any LATAM or APAC mileage register**, because none of them publishes a channel.
  **`quilometragem` 163/0, `odometro` 89/0, `kilometraje adulterado` 0/0.**
- ⚠️ **RDW field names were not verified against the live API** — the dataset id `jqs4-4kvw` and its CC0
  status are from the dataset's catalogue metadata, not from a response this pass read.

## 🛢️ Layer AB — the **OBFCM counter-readout** substrate (added 2026-12-08, twenty-fourth pass, pase 34)

**What this layer is.** Everything needed to get the EU-mandated **on-board fuel and energy consumption
monitoring (OBFCM)** counters out of a vehicle, check them, forward them and analyse them. The duty:
**Regulation (EU) 2018/1832** inserted **Annex XXII** into **Regulation (EU) 2017/1151**; devices required on
new M1/N1 from **1 January 2021**; collection and reporting under **Implementing Regulation (EU) 2021/392**;
Member States collecting **at roadworthiness tests since 20 May 2023**; reporting to the Commission
**annually by 1 April**.

**Verification this pass (2026-12-08).** Liveness by `git ls-remote` **exit code** (never piped to
`wc -l`, which nullifies `$?`), two invented controls at `exit=128`. Metadata from
`gh api -X GET search/repositories` with `repo:`. Licences **byte-read** from `raw.githubusercontent.com`
via `curl -s -o FILE -w '%{http_code}'`. 🔴 **`curl -sI` is still dead — eighth consecutive pass of this
KB, and the scheduled prompt still prescribes it.**

### AB.1 — The duty-specific tier (**4 real artefacts; this is the entire world supply**)

| Repo | Licence (byte-read) | ★ | Pushed | Role on the duty |
|---|---|---|---|---|
| https://github.com/Anush-aj/obfcm | **MIT** 1,075 B / `47a371dfed86` | **1** | 2026-08-28 | **The reader.** Service 09 / InfoType `0x17`, ISO-TP reassembly (8/8 tests), plausibility (70/70), layout solver. |
| https://github.com/camilofdlr/LDV_OBFCM | **MIT** 1,067 B / `368a1dfb492a` | 0 | **2026-11-13** | ML on the determinants of the real-world gap by powertrain. Freshest on the plane. |
| https://github.com/philipposk/obfcmQualityChecker | **MIT** 1,086 B / `1634c0caeb96` | 0 | 2025-12-24 | Record quality checking — the step before a Member State forwards anything. |
| https://github.com/crautenberg/VID-115747-OBFCM-Standardwerte-automatisch-auslesen-und-an-FSD-bertragen | 🔴 **NONE** (5 filenames probed) | 0 | **2020-07-30** | The German **FSD forwarding leg**. Only artefact for the Member-State transmission step; untouched for six years. |

**Four rows, because four exist.** The five-row minimum is **not met on the duty-specific tier and is not
padded** — AB.2 below carries the transport substrate it must sit on, which is where the row count comes from.

### AB.2 — The transport substrate, and 🥇 **the licence news is the headline**

| Repo | Licence (byte-read / SPDX) | ★ | Forks | Pushed | Note |
|---|---|---|---|---|---|
| https://github.com/pylessard/python-udsoncan | **MIT** | **752** | 236 | 2026-10-26 | UDS (ISO 14229). **The permissive anchor of this layer.** Already recorded in Layer H. |
| https://github.com/brendan-w/python-OBD | 🔴 **GPL-2.0** — 18,027 B / `a45d0bb572ed`, byte-read | — | — | — | **The most-cited open OBD library in Python is COPYLEFT.** See the identity note below. |
| https://github.com/fr3ts0n/AndrOBD | 🔴 **GPL-3.0** | **2,222** | 432 | **2026-12-04** | The reference open Android OBD app. Copyleft, and **returns 0 for `OBFCM`**. |
| https://github.com/hardbyte/python-can | ⚠️ **LGPL-3.0** | 1,632 | 728 | **2026-12-07** | CAN transport. Weak copyleft — linkable, but the terms must reach the SOW. |
| https://github.com/linux-can/can-utils | 🔴 **NONE** (no SPDX from the API) | **2,985** | 799 | **2026-12-08** | The SocketCAN userland tools. Most-starred artefact in the layer and **the API asserts no licence**. |
| https://github.com/OBDb/.github | ⚠️ **CC-BY-SA-4.0** | 3 | 3 | 2026-11-30 | The community PID database org. **A content licence, not a software licence** — and per the reader project, OBDb **lacks OBFCM**. |

🥇🥇 **THE DECISION-RELEVANT FINDING OF THIS LAYER: the 1★ artefact is the only licence-clean path, and
it has NO DEPENDENCIES.** `Anush-aj/obfcm`'s `pyproject.toml` declares **`dependencies = []`** —
pure stdlib, `requires-python >=3.9`, `license = {text = "MIT"}`. ⇒ ***!!! **The instinct to "build on the
big library" is wrong on this plane. `python-OBD` is GPL-2.0 and `AndrOBD` is GPL-3.0, so the popular
route contaminates a proprietary deliverable; the unpopular route is MIT with an EMPTY dependency list and
therefore nothing to audit. On this layer, 1★ with zero dependencies outranks 2,222★ with copyleft, and
star count is actively misleading as a selection signal.*** !!!

🔵 **Identity mode #5 — a repo that git serves under TWO names and the search index serves under NEITHER.**
`brendan-w/python-OBD` and `brendanwhitfield/python-OBD` both answer `git ls-remote` with the **same HEAD
`a378bdd81d58c67d08050e4244173a9a7dbda73d`** and `raw.githubusercontent.com` serves a **byte-identical**
18,027 B licence from both — yet `search/repositories` with `repo:` returns **HTTP 422** for *both* slugs,
and a name search returns nothing. **So stars, forks and `pushed_at` are unobtainable for the layer's most
cited library.** 🟢 **And note the channel disagreement: `search/code` ACCEPTED `repo:brendan-w/python-OBD`
and answered `0`, while `search/repositories` rejected the identical slug with 422.**
📌 **§172 — the two search indices do not agree on what a repository is. A 422 from one channel is not
evidence of non-existence; confirm with `git ls-remote` exit code before writing "does not exist," and
never report a star count you could not retrieve.**

📌 **Refines the identity rule a fourth time.** travel-46 saw **one repo with two names**; technology-31 saw
**two repos with one name**; education-p1076 saw **`owner/name` itself change** under a transfer. **Here
both names are live simultaneously and the metadata channel knows neither.** ⇒ **cite `owner/name` + HEAD +
measurement date, and say which channel answered.**

### 🔴 Negative results settled this pass — do not re-search these

| Query (`search/repositories`, 2026-12-08) | Repos |
|---|---|
| `OBD fuel consumption PID` | **0** |
| `utility factor plug-in hybrid` | **0** |
| `WLTP CO2` | **1** |
| `on-board fuel consumption monitoring` | **2** |
| `OBFCM` | **6** → really **4 real + 1 noise artefact in 2 byte-identical copies** |
| `2021/392` | **15** (instrument-number precision, far better than the acronym) |
| `real-world fuel consumption` | **43** (mostly unrelated) |

🟢 **Censusing by instrument number beats censusing by acronym again** — `2021/392` → 15 with usable
precision, while the acronym `OBFCM` drags in VR game mod menus. **Consistent with education-p1076's
"census by instrument number, not programme acronym."**

### 🔴 Declared channel gaps

- 🔴 **No artefact exists for the forwarding or consent legs** outside the single unlicensed German repo,
  dead since 2020. The duty is **conjunctive** and open source covers **one conjunct of four**.
- 🔴 **No Member-State OBFCM ingestion endpoint is published anywhere** as an open client. Norway, Slovakia
  and Germany all run the collection operationally; **zero of the three publishes a client.**
- ⚠️ **`www.mdpi.com` failed DNS resolution**, so the Slovak field-test paper (Tapák et al., *Energies*
  2023, 16(19):6861) could not be read directly. Its figures below are from secondary summaries and are
  **attributed, not verified**.

## 🛑 Layer AC — the **AEB scenario-and-evidence** substrate (added 2026-12-08, twenty-fifth pass, pase 35)

**The inversion of every previous layer in this file.** Layers AA and AB were *empty at the top* — a
mileage-register client tier of twelve repositories with zero stars between them, an OBFCM reader tier of
one MIT repository at 1★. **Layer AC is the opposite: the substrate is enormous, permissive, and pushed
today — and none of it is admissible as compliance evidence.**

| Repo | Licence (byte-read) | ★ | Last push | Role on this layer |
|---|---|---|---|---|
| https://github.com/commaai/openpilot | **MIT** — 1,059 B / `716ce815a046` | **64,343** | 2026-12-08 | A real ADAS stack in real cars. **Aftermarket: outside the duty's scope, which binds manufacturers** |
| https://github.com/ApolloAuto/apollo | **Apache-2.0** | **26,938** | 2026-04-16 | Full AD stack with planning/control. **Only layer member not pushed within the week** |
| https://github.com/carla-simulator/carla | **MIT** — 1,133 B / `41dfdc66f64b` | **14,788** | 2026-12-08 | The simulator the AEB research tier actually builds on |
| https://github.com/autowarefoundation/autoware | **Apache-2.0** — 11,357 B / `c71d239df917` | **12,304** | 2026-12-08 | Reference AD stack; **reproduces the fleet's canonical Apache constant from a third owner** |
| https://github.com/commaai/opendbc | **MIT** — 1,059 B / `6543c4a66b46` | **3,631** | 2026-12-08 | The CAN signal layer — **the bus half of any AEB evidence chain** |
| https://github.com/esmini/esmini | **MPL-2.0** — 16,726 B / `fab3dd6bdab2` | **958** | 2026-12-08 | **The OpenSCENARIO/OpenDRIVE player the plane's one regulation-first artefact runs on** |
| https://github.com/pyoscx/scenariogeneration | **MPL-2.0** — 16,776 B / `0ed72e9a9ccd` | **393** | 2026-12-02 | Generates OpenSCENARIO/OpenDRIVE programmatically — **how you sweep a regulation's parameter grid** |
| https://github.com/nutonomy/nuscenes-devkit | 🔴 **NOASSERTION** from the API | **2,826** | 2026-08-06 | Perception datasets. **Licence unreadable by the API: audit before any deliverable** |

🥇 **The usable composition is the bottom two rows, not the top two.** `esmini` + `scenariogeneration`
together give a **programmatically generated, standards-formatted scenario set with a player**, which is
exactly what a regulation's test matrix is. **The 64,343★ row cannot be used for the duty at all** —
`openpilot` is aftermarket software and the duty binds the **vehicle manufacturer** at type approval or
self-certification. 📌 **The star ranking of this layer is inversely related to its regulatory usefulness.**

### 🟢 Licence metrology this pass — **a new family, and an exact decomposition**

🟢 **MPL-2.0 is NEW to this KB: the first file-level-reciprocal family anchored here.** Two copies, one
grant, **50 bytes apart**, and the gap decomposes **exactly**:

| component | bytes |
|---|---|
| appended `\n\nCopyright (c) 2022 The scenariogeneration Authors.` | **+52** |
| trailing space on **line 38** of esmini's copy, absent in pyoscx's | **−1** |
| pyoscx's file has **no final newline** | **−1** |
| **net** | **+50** |

**Both normalise to 15,565 B / `a7fae6cb34ec`.** 📌 **Two of the three bytes of difference outside the
appended block are INVISIBLE in every diff viewer and every code review** — a trailing space and an absent
final newline. **This is the same lesson education-p1076 learned from a UTF-8 BOM, in a different disguise.**

🔴 **And an identity trap measured directly: `commaai/openpilot` and `commaai/opendbc` have licence files of
IDENTICAL length — 1,059 B — and DIFFERENT hashes** (`716ce815a046` vs `6543c4a66b46`). The whole difference
is the year, **2018 vs 2020, which has the same width**. 📌 **Byte count is not an identity. Always carry
the hash.**

### 🥇🥇 The constant this layer settles — **an inherited refutation, itself refuted**

Pase 34 shipped `compose/code/p1077-mit-grant-normaliser/` and concluded that **N138's MIT constant
(1,020 B / `fe2a9817987f`) was not reproducible**. **On this layer's corpus the inherited recipe reproduces
it exactly** — for the two files that carry **no title line**. The three structural classes:

| class | inherited `anchored_ws` | the difference, measured |
|---|---|---|
| **untitled** (`openpilot`, `opendbc`) | **1,020 B / `fe2a9817987f`** | **N138's constant, reproduced** |
| **titled** (4 repos) | 1,032 B / `7c9b48b52dec` | **+12 B = exactly `MIT License\n`** |
| **wrapped notice** (`carla`) | 1,049 B / `1353ed3fa3ae` | **+17 B of the HOLDER's name** (`Barcelona (UAB).`) |

**Shipped as `compose/code/p1078-mit-grant-reconciler/` — stdlib only, `python3 -I`, 34 invariants, exit 0,
and it IMPORTS the pase 34 module instead of copying it.** With the title line and the **whole wrapped
notice block** removed, **all seven files from seven unrelated owners on three continents converge on
1,020 B / `fe2a9817987f`.** `constants.tsv` carries **both** the v1077 and v1078 columns — **do not reassign
the old column.** 📌 **§175 — before declaring an inherited constant unreproducible, classify the SAMPLE.
A constant that holds on 2 of 7 files is not broken, it is scoped.** 📌 **§176 — a line-oriented anchor
cannot see a wrapped field, and the holder names that wrap are precisely the institutional ones.**

### 🔴 Declared channel gaps — Layer AC

- 🔴🔴 **`openPASS` IS NOT ON GITHUB, AND A GITHUB-ONLY CENSUS STRUCTURALLY MISSES IT.** The one open
  platform purpose-built for **prospective ADAS/AEB effectiveness assessment** was probed at
  `eclipse-openpass/opSimulation`, `eclipse/openpass` and `openPASS-Project/openPASS` — **all three
  `git ls-remote` exit=128, identical to an invented control**. Its canonical Eclipse GitLab host returned
  **HTTP 000**, so **its licence, activity and scope are UNMEASURED and declared as a gap, not reported.**
  📌 **Every census in this KB is GitHub-only. Eclipse-hosted automotive software — openPASS, openMDM,
  Kuksa, SDV — is therefore systematically invisible to it. This is a method defect, not a supply finding.**
- 🔴 **`eclipse-openpass/opSimulation` also returned 422 from `search/repositories`.** Per pase 34's §172 a
  422 is not evidence of non-existence — **and here the `ls-remote` exit code agrees with the 422**, which
  is the first time in this KB the two channels have **concurred on absence** rather than conflicted.
- ⚠️ **`nutonomy/nuscenes-devkit` reports NOASSERTION.** Its 2,826★ are real; its licence is not machine-
  readable. **Not usable in a client deliverable until read by hand.**
- ⚠️ **`ApolloAuto/apollo` has not been pushed since 2026-04-16** — nearly eight months, while every other
  permissive row on the layer was pushed within the week. **Reported as measured; no cause asserted.**

## 🆘 Layer AJ — the **emergency-call transport & PSAP** substrate (added 2026-12-09, twenty-sixth pass, pase 36)

**What this layer is, and what it is not.** The mandated eCall duty has two halves, and open source
sits almost entirely on the half the duty does **not** bind. Regulation (EU) **2015/758** puts the
in-vehicle obligation on the **manufacturer** and the Public Safety Answering Point obligation on
the **member state**. This layer is the **receiving and transport** substrate — SIP, IMS, location
and PSAP software. 🔴 **There is no in-vehicle substrate to list.** The in-vehicle side is five
repositories, **123★ of them with no licence file at all**, and is catalogued in `agents/top.md`
rather than here, because a substrate you cannot license is not a foundation.

### The substrate, licences read from the file where marked ✅

| repo | ★ | licence | pushed | role, and the licence TRIGGER |
|---|---|---|---|---|
| [signalwire/freeswitch](https://github.com/signalwire/freeswitch) | 5,358 | ⚠️ API `NOASSERTION` — **not read** (`G1079-7`) | **2026-12-08** | Software-defined telecom stack; the media layer an NG eCall PSAP terminates on. **Licence UNRESOLVED — do not quote it.** |
| [kamailio/kamailio](https://github.com/kamailio/kamailio) | 3,019 | ✅ **GPL-2.0** — 16,405 B / `baabeacd7179` (API says `NOASSERTION`) | **2026-12-09 (today)** | The SIP server. **Trigger: DISTRIBUTION.** ⇒ a **hosted** PSAP may carry private modifications without publishing them. |
| [open5gs/open5gs](https://github.com/open5gs/open5gs) | 2,839 | ⚠️ API **AGPL-3.0** — not read (`G1079-7`) | **2026-12-09 (today)** | 5G core **and IMS** — the packet-switched transport the **2026-01-01** duty requires. **Trigger: SERVING (AGPL §13).** ⇒ the **opposite** architecture to Kamailio. |
| [herlesupreeth/docker_open5gs](https://github.com/herlesupreeth/docker_open5gs) | 598 | ⚠️ API **BSD-2-Clause** — not read (`G1079-7`) | 2026-11-14 | open5gs + IMS + eNB/gNB/NR-UE in Docker. **The cheapest standing NG-eCall bench that exists.** |
| [freeswitch/sofia-sip](https://github.com/freeswitch/sofia-sip) | 360 | ⚠️ API **LGPL-2.1** — not read (`G1079-7`) | **2026-12-09 (today)** | SIP user-agent library — the plausible vehicle-side SIP stack in an NG eCall client. |
| [dec112/ng112-js](https://github.com/dec112/ng112-js) | 6 | ✅ **AGPL-3.0** — 34,520 B / `57c8ff33c9c0` | 2026-10-09 | **The only purpose-built NG112 client library measured anywhere.** **Trigger: SERVING.** |
| [nadsat/ecall_audio](https://github.com/nadsat/ecall_audio) | 6 | ✅ **Apache-2.0** — normative 10,174 B / `69849221bfb9` | 2019-06-30 | Audio over a serial device: the in-band audio path. **The only Apache-2.0 artefact on the plane.** |
| [nemergent/NG112LIS](https://github.com/nemergent/NG112LIS) | 5 | ✅ **GPL-3.0** — 35,141 B / `589ed823e9a8` | 2016-06-30 | NG112 **Location Information Server**. ⚠️ **Ten years without a push.** |
| [IETF-Hackathon/webrtc-e911-psap](https://github.com/IETF-Hackathon/webrtc-e911-psap) | 2 | ✅ **Apache-2.0** (`{}` variant) — normative 10,174 B / `69849221bfb9` | 2017-03-30 | WebRTC emergency services with indoor location. |
| [dec112/pidf-lo-javascript](https://github.com/dec112/pidf-lo-javascript) | 1 | ✅ **MIT** — 1,075 B / `5be5aa380eef` | 2026-08-20 | **PIDF-LO / GEOPRIV**: the location format an emergency call carries. |
| [dec112/vcard-xml-javascript](https://github.com/dec112/vcard-xml-javascript) | 1 | ✅ **MIT** — 1,075 B / `5be5aa380eef` | **2026-12-07** | vCard-XML handling. **Byte-identical MIT file to the row above** (same owner). |
| [dec112/viewer](https://github.com/dec112/viewer) | 1 | ✅ **GPL-3.0** — 32,472 B / `5220a7ab700b` | 2026-11-19 | Lightweight control-centre client — the PSAP operator's screen. |
| [dec112/app](https://github.com/dec112/app) | 1 | ✅ **MIT** — 1,082 B / `e14f396c7e75` | 2022-12-08 | The mobile client. |
| [ellanetworks/psap](https://github.com/ellanetworks/psap) | 1 | 🔴 **BUSL-1.1** — 2,724 B / `316d2fbdb28a` (API: `NOASSERTION`) | **2026-12-08** | A PSAP for calls and texts. **Source-available, NOT open source.** |

**Fourteen real rows; nine had their licence file fetched and hashed this pass.** All fourteen URLs
resolve by `git ls-remote` **exit code**, with **two invented controls at exit=128**.

### 🟢 The layer's one coherent institution, and its deliberate licence split

**`dec112` — 15 repositories, Austrian NG112 work, three pushed in the last three months — is the
only institutional org on this plane.** Its licensing is split by **artefact kind, not by accident**:

- **libraries → MIT**: `pidf-lo-javascript`, `vcard-xml-javascript`, `app`
- **systems → copyleft**: `ng112-js` **AGPL-3.0**, `viewer` **GPL-3.0**

🔵 **This is the same `libraries = permissive / applications = reciprocal` rule education `p1076`
found in the EU identity-wallet org and `p1077` reproduced in a second holder — now a THIRD
independent sighting, by an unrelated owner in an unrelated industry.** 📌 **Planning consequence:
on this layer you can take the data-format libraries into a client's proprietary build, and you
cannot take the systems. The split is predictable before you read a single licence file.**

### 🥇🥇 The licence trigger selects the architecture, and this layer puts the two triggers side by side

Education `§174` established that the trigger verb — **distribute** vs **serve** — decides `fork`
vs `sidecar`. This layer is the cleanest demonstration the fleet has, because the two leading
components trigger **oppositely** on the same deliverable:

| component | family | trigger | what a studio may do |
|---|---|---|---|
| `kamailio/kamailio` (3,019★) | **GPL-2.0** | **DISTRIBUTION** | A **hosted** PSAP may run a private fork. Nothing is distributed, so nothing must be published. **`fork` is available.** |
| `open5gs/open5gs` (2,839★) | **AGPL-3.0** (API) | **SERVING** | Operating it over a network **is** the triggering act. **`fork` is NOT available; `sidecar` only.** |
| `dec112/ng112-js` (6★) | **AGPL-3.0** (read) | **SERVING** | Same: `sidecar`. |

📌 **Decidable with one command before any estimate is written:
`grep -c "Remote Network Interaction" LICENSE` — 2/2 on the AGPL files read this pass, 0/3 on the
GPL files. And never `grep Affero`: GPL-2.0 titles its own §13 "Use with the GNU Affero General
Public License", so the NAME appears in both families. Confirmed on real files here.**

### 🔴 Two licence-metrology corrections this layer forced

1. **Size is not an identity, even inside one family.** `nadsat/ecall_audio` and
   `IETF-Hackathon/webrtc-e911-psap` are **both exactly 11,357 B** Apache-2.0 files with
   **different sha256**. The whole difference is **4 bytes on 2 lines** (`"[]"` vs `"{}"`), **both
   inside the non-normative `APPENDIX: How to apply the Apache License to your work.`** Strip it and
   both are **10,174 B / `69849221bfb9`**, byte-identical. ⇒ **New appendix-invariant constant, and
   the inherited `11357 / c71d239df917` is now known to be one of ≥2 equal-length variants. Both are
   recorded in `compose/code/p1079-licence-identity/constants.tsv`.**
2. **Name the hash function or the constant is a trap.** The inherited column `raw_sha12` is
   **sha256[:12]** — settled by reproducing `c71d239df917` exactly. An **md5** comparison against it
   reads as "same size, different file" and **was nearly published this pass**.

### ⚠️ Declared gaps on Layer AJ

- 🔴 **`G1079-8` — whether ANY of Kamailio, FreeSWITCH or Open5GS implements eCall/MSD-specific
  handling is UNMEASURED.** `gh api search/code` reaches only the repositories attached to this
  session, so **no `repo:`-scoped code search against them is possible**, and
  `gh api repos/{owner}/{repo}` returns **HTTP 403** for unattached repositories. **They are listed
  as SIP/IMS transport — which is established — and no eCall capability is claimed for them.**
  📌 **This is a method defect of the same class as pase 35's "every census here is GitHub-only":
  this KB can count repositories it cannot read inside.**
- ⚠️ **`G1079-7` — five rows carry the API's licence label unread**, including the two largest
  (FreeSWITCH 5,358★, Open5GS 2,839★). Marked, not promoted. **Reading them is four `curl` calls
  and is the cheapest item nominated for pase 37.**
- 🔴 **The entire in-vehicle substrate is missing, not thin.** `"in-band modem"` → **0**
  repositories, `"NG eCall"` → **0**, `"EN 16454"` / `"EN 17184"` / `"EN 17240"` → **0 each**,
  `"EN 15722"` → **1**, `"EN 16072"` → **1**. **Five standard numbers, two repositories between
  them** — and the cause is measured: **EN 15722:2020 is paywalled** (1,385 SEK, SIS).
- ⚠️ **`nemergent/NG112LIS` has not been pushed since 2016-06-30** — ten years — while the DEC112
  rows were pushed this quarter. **Reported as measured; no cause asserted.**
- 🔴 **Eclipse-hosted automotive software remains invisible to this KB** (pase 35's standing
  defect): `gitlab.eclipse.org` is **outside this session's egress allowlist**, so **openPASS is
  still UNMEASURED for a second consecutive pass**, and the reason is now correctly attributed.
- 🔴 **THE LAYER-LETTER NAMESPACE IN THIS FILE IS CORRUPT, AND IT WAS CORRUPT BEFORE THIS PASS.**
  Measured over **all** `## … Layer X` headings rather than the file's tail: **`Layer Q`, `Layer R`,
  `Layer AB` and `Layer AC` each appear TWICE**, assigned by different earlier passes. **`Layer AD`
  was already taken** by pase 28 (the driver-testing substrate). ⚠️ **I appended as `AD` first and
  had to correct it to `AJ`** — the first genuinely free label, measured across the whole namespace.
  📌 **The structural cause is the same one that collided the fleet-wide noise-series counter: the
  sections in this file are NOT in letter order, so a pass that greps the last few headings sees
  `AA, AB, AC` and concludes `AD` is free. ALWAYS enumerate the full namespace:
  `grep -oE '^## .*Layer [A-Z]+' repos/foundations.md | grep -oE 'Layer [A-Z]+$' | sort | uniq -c`.**
  🔵 **The four pre-existing duplicates are left as published — renaming another pass's section
  would break every cross-reference pointing at it — but they are now recorded rather than silent.**

## 🔧 Layer AK — the **repair-information access & pass-thru diagnostics** substrate (added 2026-12-10, twenty-seventh pass, pase 37)

**What this layer is for.** Everything a studio needs on the **independent-operator side** of the
RMI duty (**Regulation (EU) 2018/858 Annex X**, and the **SERMI** scheme for the security-related
subset). **The layer splits cleanly in two, and the split is the planning input:** the *credential*
half has **no open member at all** (the accreditation gate — see `agents/top.md`, pase 37), while the
*transport* half is well populated and **copyleft at the top**.

🔴 **Read the licence column before the star column. On this layer the gradient runs against the
studio:** the four most-starred pass-thru artefacts are **GPL-3.0**, and the permissive members are
the small tail. **GPL-3.0 triggers on DISTRIBUTION — a hosted diagnostic service is clean, a tool
shipped to a workshop is not, and on this plane the client's product is usually the shipped tool.**

| Repo | Licence | Stars | Size | Pushed | Role on the layer |
|---|---|---|---|---|---|
| [traccar/traccar](https://github.com/traccar/traccar) | **Apache-2.0** | 8,292 | 28,808 KB | 2026-12-08 | **The layer's anchor.** Telematics server; implements India's AIS-140 under the class name `Its` (`ItsProtocolDecoder.java`, 11,928 B, HTTP 200) |
| [iDoka/awesome-canbus](https://github.com/iDoka/awesome-canbus) | CC0-1.0 | 3,609 | 300 KB | 2026-11-16 | Index, **not software** — treat as a reading list, never as a dependency |
| [rnd-ash/OpenVehicleDiag](https://github.com/rnd-ash/OpenVehicleDiag) | **GPL-3.0** | 1,047 | 2,799 KB | 2025-07-25 | Reverse-engineered diagnostic suite; most-starred real artefact, copyleft |
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | MPL-2.0 | 456 | 25,698 KB | 2026-12-01 | The signal vocabulary; file-level copyleft, safe to depend on |
| [jakka351/OpenJ2534](https://github.com/jakka351/OpenJ2534) | **GPL-3.0** | 447 | 3,327 KB | 2026-05-19 | SAE J2534 pass-thru implementation |
| [jeremyhahn/ecutools](https://github.com/jeremyhahn/ecutools) | **GPL-3.0** | 371 | 17,549 KB | 2024-09-28 | ECU tooling / J2534; stale by two years |
| [LibreTuner/LibreTuner](https://github.com/LibreTuner/LibreTuner) | **GPL-3.0** | 125 | 4,816 KB | 2020-11-01 | Tuning / flashing; stale by six years |
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | Apache-2.0 | 86 | 7,384 KB | 2026-12-03 | In-vehicle signal broker; the permissive integration point |
| [NikolaKozina/j2534](https://github.com/NikolaKozina/j2534) | **BSD-3-Clause** | 84 | 61 KB | 2025-10-03 | **Smallest permissive J2534 binding — 61 KB.** The honest permissive starting point |
| [keenanlaws/Python-J2534-Interface](https://github.com/keenanlaws/Python-J2534-Interface) | **MIT** | 61 | 177 KB | 2026-02-09 | Python J2534 wrapper, maintained this year |
| [bad-antics/blackflag-ecu](https://github.com/bad-antics/blackflag-ecu) | **MIT** | 53 | 74 KB | 2026-02-27 | ECU work, permissive, maintained this year |
| [Divyansh71421/AIS140-Telematics-Backend](https://github.com/Divyansh71421/AIS140-Telematics-Backend) | Apache-2.0 | 0 | 310 KB | 2026-07-21 | The **only** permissive AIS-140-named backend of real size |
| [cB-Sigma/trackers](https://github.com/cB-Sigma/trackers) | Apache-2.0 | 0 | 390 KB | 2026-10-11 | AIS-140 tracker code |
| [cB-Sigma/trackers-sim](https://github.com/cB-Sigma/trackers-sim) | Apache-2.0 | 0 | 142 KB | 2026-10-11 | AIS-140 device simulator — useful for bench work |
| [QuecPython/AIS-140](https://github.com/QuecPython/AIS-140) | `NOASSERTION` | 3 | 1,014 KB | 2025-04-30 | Vendor (Quectel) AIS-140 firmware sample; **licence unread, do not assume** |

🟢 **All fifteen URLs above were probed live on 2026-12-10 by `git ls-remote --exit-code` (exit 0),
with two invented repositories as negative controls (`rc=128`).** `curl -sI` remains **inadmissible
in this KB for the tenth consecutive pass** even though the scheduled prompt prescribes it; file
existence is measured with `curl -s -o FILE -w '%{http_code}'`.

📌 **The AIS-140 correction, in one line, because it changes how this layer should be read.**
`pase 36` nominated the **72** `AIS-140` repositories as "the largest on-plane population … very
likely containing a customisable base". **The 72 reproduces exactly, 34 of them are one
training-course repo farm (`LevelUp-Applied-AI`), the honest on-plane population is 12, all 12 have
ZERO stars, and two of the 12 are `0 KB` — empty.** **The customisable base does exist, and it is
`traccar/traccar` at the top of this table — which the census could never have found, because
Traccar files the implementation under the protocol noun `Its` and names the standard only inside a
test file** (`§182`).

🔵 **What is NOT here, stated so the silence is not mistaken for coverage.** There is **no open
member** for: SERMI operator onboarding, CAB submission packaging, Trust-Centre token handling,
certificate lifecycle, or technician authorisation records. **Measured, not assumed:**
`"security-related repair and maintenance"` → **0**, `"independent operator" vehicle repair` → **0**,
`"vehiclesermi"` → **0**, `"RMI portal"` → **0**, `"Regulation (EU) 2018/858"` → **0**. **That is a
real zero, and it is a zero with a positive control in the same session (`topic:automotive` →
3,755).**

## 🔋 Layer AL — the **regulated battery-health monitoring (SOCE / SOCR)** substrate (added 2026-12-11, twenty-eighth pass, pase 38)

**What this layer is.** Everything that could carry a **UN GTR No. 22 / Euro 7** battery-durability
monitor: the BMS firmware that would host it, the data pipelines that would feed it, and the research
estimators that already compute *a* health number — just not **the** health number. The layer splits
cleanly in two, and the split is the whole commercial point: **the firmware tier is small, permissive
and live; the estimator tier is large, MIT and mostly abandoned; and neither names the regulated
quantity** (`§188`).

### Tier 1 — firmware that could host the monitor (the small, usable half)

| Repo | Licence (byte-read) | ★ / size | Last push | Why it is the substrate |
|---|---|---|---|---|
| [LibreSolar/bms-firmware](https://github.com/LibreSolar/bms-firmware) | **Apache-2.0** | 280★ / 6 275 KB | **2026-12-08** | Zephyr RTOS, real BMS front-ends (bq769x0/bq769x2/ISL94202); permissive, tiny, and pushed three days before this pass |
| [foxBMS/foxbms-2](https://github.com/foxBMS/foxbms-2) | **BSD-3-Clause** software (CC-BY-4.0 hardware/docs) — `1 185 B`, `0a8714c7c7eb` | 525★ / 22 874 KB | 2026-10-08 | automotive-grade, Fraunhofer IISB, OSHWA-certified hardware; already carries **separate SoC and SoH estimation tables** (`§199`) |
| [vedderb/vesc_bms_fw](https://github.com/vedderb/vesc_bms_fw) | **GPL-3.0** | 344★ / 6 695 KB | 2026-06-23 | mature and live, but copyleft — **grade the payload, not the wrapper** (pase 37 `§185`): firmware linked into a vehicle ECU is the exact case GPL-3.0 is written to reach |
| [stuartpittaway/diyBMSv4](https://github.com/stuartpittaway/diyBMSv4) | ⛔ **CC Attribution-NonCommercial** — `1 431 B`, `3fc4ad60cf3a` | **1 148★** / 177 638 KB | 2026-10-25 | the most-starred open BMS in existence and **the least usable**: a non-commercial licence excludes the studio's business model outright |
| [Green-bms/SmartBMS](https://github.com/Green-bms/SmartBMS) | `NOASSERTION` (unread this pass) | 758★ / 30 542 KB | **2024-05-22** | second by stars, **19 months without a push** |
| [DieBieEngineering/DieBieMS](https://github.com/DieBieEngineering/DieBieMS) | `NOASSERTION` (unread this pass) | 380★ / 73 639 KB | **2019-01-07** | **abandoned for seven years**; stars do not decay |

### Tier 2 — the MIT estimator tier (the large, misaligned half)

Drawn from the `battery state of health license:mit` population (**112** repositories today) sorted
explicitly by stars. All six live by `git ls-remote`.

| Repo | Licence | ★ / size | Last push | Note |
|---|---|---|---|---|
| [standing-o/SoH_estimation_of_Lithium-ion_battery](https://github.com/standing-o/SoH_estimation_of_Lithium-ion_battery) | MIT | **320★** / 18 098 KB | 2025-01-12 | the top of the population, and **23 months without a push** |
| [HoraceLiu1010/Multi-modal-SOH-estimation-framework](https://github.com/HoraceLiu1010/Multi-modal-SOH-estimation-framework) | MIT | 87★ / 313 403 KB | 2026-03-09 | peer-review companion repo; **306 MB** — dimension in bytes, not stars (pase 37 nomination (d)) |
| [DariusRoman/Machine-learning-pipeline-for-battery-state-of-health-estimation](https://github.com/DariusRoman/Machine-learning-pipeline-for-battery-state-of-health-estimation) | MIT | 78★ / 105 KB | **2021-11-19** | five years stale, 105 KB |
| [QinganZhao/Cycle-life-model-for-graphite-LiFePO4-cells](https://github.com/QinganZhao/Cycle-life-model-for-graphite-LiFePO4-cells) | MIT | 43★ / 14 885 KB | **2018-05-07** | **eight years stale** |
| [BEEMB/Battery-Health-Monitor](https://github.com/BEEMB/Battery-Health-Monitor) | MIT | 36★ / 17 462 KB | 2025-04-01 | device-oriented monitor |
| [ROVI-org/auto-soh](https://github.com/ROVI-org/auto-soh) | MIT | 6★ / 120 161 KB | 2025-09-10 | the only one whose *name* is the task; 6★ |

🔴🔴 **`§198` · A PUBLISHED CLAIM OF THIS KB IS WRONG, AND I TESTED TWO EXPLANATIONS AND REFUTED BOTH.**
`repos/trending.md`, `verticals/solutions.md` and `intel/trends.md` all carry
*"`battery state of health license:mit` → **98 repos**, and **every one of the top ten is 0–2★**"*.
Measured today: **112 repositories, and the top ten are 320 / 87 / 78 / 43 / 36 / 18 / 16 / 10 / 9 / 9
stars.** 🟢 **Hypothesis 1 — the earlier pass omitted `sort=stars` and read GitHub's best-match order:
REFUTED, the unsorted first ten are 320 / 78 / 43 / 36 / 87 / 6 / 5 / 16 / 18 / 6.** 🟢 **Hypothesis 2 —
it used the quoted phrase: REFUTED, `"battery state of health" license:mit` gives 62 repositories
topping out at 87★.** 📌 **Three query shapes, none reproduces "all 0–2★". I record the correction and
I do NOT invent a cause. What survives of the original claim is its JUDGEMENT, not its numbers: four of
the top six were last pushed in 2025 or earlier, two of them five and eight years ago.** ⚠️ **And note
the asymmetry of effort: refuting a number of my own KB cost two API calls; it had stood for three
passes because nobody spent them.**

🥇🥇 **`§193` · `NOASSERTION` CAUSE #6: THE LICENCE *INDEX*.** `foxBMS/foxbms-2` is reported
`NOASSERTION` at 525★. Its `LICENSE.md` (`1 185 B`, `0a8714c7c7eb`) contains **no licence text at
all** — it is a dispatcher: hardware and documentation under **CC-BY-4.0**, software under
**BSD-3-Clause**, each named by **SPDX short identifier** and each deferred to a sibling file
(`CC-BY-4.0.txt`, `BSD-3-Clause.txt`). 📌 **pase 37's cause #5 was a Debian DEP-5 *declaration*; this
is a human-readable *table of contents*. Both are MORE rigorous than a pasted blob and both are
punished by the classifier.** 🔵 **Practical consequence, and it is favourable: the software half is
BSD-3-Clause, so the usable payload here is permissive — the API's `NOASSERTION` understates it.**
⚠️ The file also carries a **trademark/attribution *request*** ("We kindly request you to use one or
more of the following phrases"), with a registered mark `foxBMS®`. **A request is not a condition** —
it does not restrict use — but it is the sentence a legal department will ask about, so it is recorded
here verbatim rather than paraphrased.

🔴🔴🔴 **`§194` · THE MOST-STARRED ARTEFACT ON THE PLANE IS LICENSED SO THE STUDIO CANNOT SELL IT, AND
THE API HIDES IT.** `stuartpittaway/diyBMSv4`, **1 148★**, reports `NOASSERTION`. Byte-read, its
`LICENSE` (`1 431 B`, `3fc4ad60cf3a`) is a **Creative Commons Attribution-NonCommercial** licence.
**CC-BY-NC is not an open-source licence and the non-commercial term excludes a paid engagement by its
own words.** 📌 **In this tier star rank runs almost exactly opposite to usability: 1 148★
non-commercial, 758★ unread and 19 months stale, 525★ BSD-3 behind a licence index, 380★ abandoned
seven years, and the ONLY live permissive artefact is FIFTH at 280★.** 🔵 **Education's `p1079` found a
BUSL that named the studio's service as a prohibition; this is the same shape with a blunter
instrument, and it is the third consecutive industry in which the plane's most popular artefact is its
least usable. Sort by licence, then by push date, and only then by stars.**

🔵 **`§200` — AND ONE SUBSTRATE IS MISSING ENTIRELY, WHICH IS WHY THIS LAYER IS AN OPPORTUNITY RATHER
THAN A SHELF.** There is no open implementation of the **monitor verification** procedure either: the
UN working draft states that *a battery durability family shall fail if **less than 90 per cent of
monitor values** meet the criteria* (`EVE-97-09e`, **draft**, so the wording is not final). That is a
statistical acceptance test over a vehicle family — ordinary software, fully specified, and nobody's
repository contains it.

## 🔊 Layer AM — the **minimum-sound / one-third-octave** substrate (added 2026-12-11, twenty-ninth pass, pase 39)

**What this layer is for.** Nothing on this plane needs new DSP. The duty asks for a
**sound-pressure level in thirteen named one-third-octave bands**, measured at four forward
conditions and in reverse — which is a filter bank, an A-weighting curve and an energy sum. All
three have been commodity Python for a decade under permissive licences. **The layer is a shelf,
not a research problem, and that is exactly why the gap is a gap.**

### The substrate — six bases, all permissive, 14 877★ between them

| Repo | Licence (byte-read) | ★ / size / last push | What it gives this plane | Regulated vocabulary |
|---|---|---|---|---|
| [librosa/librosa](https://github.com/librosa/librosa) | **ISC**, `LICENSE.md` `766 B`, `79aa4a8086d5` | **9 939★** / 46 045 KB / **2026-12-11** | STFT, spectral analysis, the general audio-feature layer | **0** (control `librosa` = 200, invented `zzqxnotatoken` = 0) |
| [LCAV/pyroomacoustics](https://github.com/LCAV/pyroomacoustics) | **MIT**, `1 131 B`, `fd188d0c8d60` | **2 027★** / 184 504 KB / 2026-12-10 | the **test environment**: room/outdoor propagation, mic arrays, the 2 m and 7.5 m measurement geometries | **0** (control = 254) |
| [spatialaudio/python-sounddevice](https://github.com/spatialaudio/python-sounddevice) | **MIT**, `1 063 B`, `b6eea21bbafb` | 1 292★ / 864 KB / 2026-11-14 | real-time playback/capture — the bench harness | **0** (control = 32) |
| [bastibe/python-soundfile](https://github.com/bastibe/python-soundfile) | **BSD-3-Clause**, `1 512 B`, `0dd2e411fed5` | 877★ / 5 462 KB / 2026-10-24 | WAV I/O at defined bit depth — where a rendered alert is written and read back | **0** (control = 14) |
| [python-acoustics/python-acoustics](https://github.com/python-acoustics/python-acoustics) | **BSD-3-Clause**, `1 492 B`, `a02eec89fc74` | 566★ / 6 466 KB / **2023-12-10** | the closest thing to a ready-made third-octave band implementation — **and three years stale** | ⚠️ **UNMEASURED** — positive control returned **0**, so the repo is not indexable; I decline to call it empty |
| [pyfar/pyfar](https://github.com/pyfar/pyfar) | **MIT**, `1 068 B`, `55a096b21e7f` — **unfilled template placeholders** (`§209`) | 142★ / 51 999 KB / **2026-12-04** | fractional-octave filter banks and signal classes from an acoustics institute; **the live successor to the stale one above** | **0** (control = 180) |

📌 **6/6 live by `git ls-remote --exit-code --symref`; 6/6 permissive (ISC · MIT ×3 ·
BSD-3-Clause ×2); five measured at zero regulated vocabulary and one declared UNMEASURED rather
than zero.**

🥇🥇 **`§213` — THE SUBSTRATE IS RIGHT AND THE OBVIOUS WAY TO USE IT IS WRONG, AND THIS IS THE
LAYER'S MOST SELLABLE SENTENCE.** The FMVSS 141 minima are **A-weighted**. A-weighting spans
**7.91 dB** across the mandated 315–5000 Hz range (`A(315) = −6.60 dB`, `A(1000) = 0` by
construction, `A(5000) = +0.55 dB` from the closed form against **+0.5 dB** in the published IEC
61672-1 nominal table — a 0.05 dB rounding difference, both reported). So the band the published
table makes look hardest is **not** the band that costs the most acoustic energy:

| Condition | Looks hardest in dB(A) | Is hardest acoustically |
|---|---|---|
| stationary | 1250 Hz at 42 dB(A) | **315 Hz at 45.6 dB SPL** |
| 10 km/h | 1250 Hz at 48 dB(A) | **315 Hz at 51.6 dB SPL** |
| 20 km/h | **1000 Hz** at 54 dB(A) | **315 Hz at 58.6 dB SPL** |
| 30 km/h | 1250 Hz at 59 dB(A) | **315 Hz at 62.6 dB SPL** |
| reverse | 1250 Hz at 45 dB(A) | **315 Hz at 48.6 dB SPL** |

📌 **315 Hz is the hardest band acoustically at all five conditions and never once looks it. At
stationary it hides 4.2 dB — and the band that *appears* to bind even changes identity between
conditions (1250 Hz, except 1000 Hz at 20 km/h), which a designer reading the table would take as
a real signal.** 🟢 **Computed by executed code, A-weighting anchored so `A(1000) = 0` to within
1e-6, in `compose/code/p1082-avas-band-retention/`.**

🔵 **`§214` — AND THE BAND GRID IS NOT EXACTLY GEOMETRIC, WHICH MATTERS AS SOON AS A PITCH
GLIDES.** The IEC **preferred** centre frequencies are rounded, so the thirteen regulated bands
depart from a true `2**(1/3)` series by up to **2.01 %**, with the **1250 → 1600 Hz** step
**1.594 %** wider than a true third octave. 📌 **A glide mapped onto preferred centres is therefore
not a whole number of bands, and the widest step sits in the middle of the range the four-band
option is obliged to cross.**

🥇 **ONE SUBSTRATE IS MISSING, AND IT IS SMALL ENOUGH TO NAME.** There is no permissive
implementation of **ISO 16254 / SAE J2889-1** — the *measurement method* the duty points at. Two
of the six bases above can already do the filtering; what nobody has published is the **test
procedure**: the microphone geometry, the run-up, the window, the pass criterion. ⛔ **ISO 16254
itself is priced in CHF and `unece.org` is DNS-dead from here (`§215`), so the gate on this layer
is the **paid-standard** gate recorded at pase 36 (1 385 SEK for the eCall encoding) — a
**recurrence**, not a seventeenth gate type. **Sixteen types stands.**

## 🚶 Layer AN — the **explicit crash-solver & injury-evidence** substrate (added 2026-12-24, forty-fifth pass, pase 55)

The substrate under the pedestrian impact-protection plane (`agents/top.md` `§660`–`§662`). Unlike
most layers in this file, **this one is not thin — it is large, industrial and almost entirely
copyleft.** Every licence below was **byte-read** from `raw.githubusercontent.com` and adjudicated
on **operative grant text**; every URL probed with **`git ls-remote`** (`rc=0` = live).

| Repo | Licence (byte-read) | Bytes | `sha256_12` | ★ | Pushed | `rc` | Role in the layer |
|---|---|---|---|---|---|---|---|
| [`OpenCourant/OpenCourant`](https://github.com/OpenCourant/OpenCourant) | **AGPL-3.0** | 34,283 | `ad858d53cae0` | **481** | 2026-11-19 | 0 | 🥇 **the solver.** Explicit FE for crash, impact and explosion. Material laws, element formulations, contact interfaces, ALE and SPH, SMP + MPI, Linux x86-64/arm64 + Windows, regression-gated releases, SIF and multi-arch containers |
| [`gabrielrussell/OpenRadioss`](https://github.com/gabrielrussell/OpenRadioss) | **AGPL-3.0** | 34,283 | `ad858d53cae0` | 58 | 2026-10-01 | 0 | the same code base under its **discontinued** name — **byte-identical licence digest** to the row above |
| [`alekssadowski95/OpenRadioss-WebGUI`](https://github.com/alekssadowski95/OpenRadioss-WebGUI) | **AGPL-3.0** | 34,523 | `8486a10c4393` | 33 | 2025-07-23 | 0 | browser front end + interactive 3D viewer over the solver |
| [`Vortex-CAE/Vortex-Radioss`](https://github.com/Vortex-CAE/Vortex-Radioss) | **MPL-2.0** | 16,725 | `1f256ecad192` | 40 | 2026-06-12 | 0 | 🥇 **the format bridge.** Python library for Radioss/OpenCourant result files; converts **ANIM → `d3plot`** |
| [`NVIDIA/physicsnemo`](https://github.com/NVIDIA/physicsnemo) | **Apache-2.0** | 11,439 | `f61860412788` | **4,442** | **2026-12-23** | 0 | 🥇 **the physics-AI framework**, and it ships a `structural_mechanics/crash` example — the surrogate-model layer |
| [`HoussemMouradi/OpenRadioss2PhysicsNeMo`](https://github.com/HoussemMouradi/OpenRadioss2PhysicsNeMo) | **MIT** | 1,072 | `e5f773453034` | 28 | **2026-12-22** | 0 | the wiring between the two rows above, with a **131-run** dataset published on Hugging Face |
| [`vsk1729/crashmetrics`](https://github.com/vsk1729/crashmetrics) | **MIT** | 1,082 | `170531d4de44` | 5 | 2026-11-30 | 0 | **Euro NCAP + Bharat NCAP** scoring, HIC/Nij/BrIC, `*MAT_024` readers |
| [`awoimbee/d3plot-reader`](https://github.com/awoimbee/d3plot-reader) | **MIT** | 837 | `450dbcf64df8` | 0 | 2025-11-16 | 0 | `d3plot` reader in Rust with Python bindings |
| [`Mohamedelrefaie/CarCrashNet`](https://github.com/Mohamedelrefaie/CarCrashNet) | 🔴 **none**, verified absent on **8 paths** (`main`+`master` × 4 filenames) | — | — | 41 | 2026-08-03 | 0 | large-scale dataset + hierarchical neural solver for data-driven structural crash simulation. ⛔ **41★ and no licence — unusable as a base** |
| [`pmquang87/vtk_to_d3plot_converter`](https://github.com/pmquang87/vtk_to_d3plot_converter) | 🔴 **none** on 8 paths | — | — | 0 | 2026-10-11 | 0 | VTK time series → `d3plot`, built on `lasso-python` |
| [`XinWang-HNU/lsdyna_Keywords_parser`](https://github.com/XinWang-HNU/lsdyna_Keywords_parser) | 🔴 **API claims `CC0-1.0`; NO licence file on 8 paths** | — | — | 0 | 2023-04-10 | 0 | Python parser for 3D objects in LS-DYNA key files. **See `§659`** |

**Eleven rows, every one a real repository, nine with a licence established in bytes and two
(plus one disputed) with the absence established on eight paths each.**

### 🥇 The layer's shape, and the one law it confirms for the third industry running

📌 **Every AGPL row in the table is an ENGINE and every MIT row is a WRAPPER.** The solver, its GUI
and the data-driven solver are copyleft or unlicensed; the bridges, readers and scoring libraries are
MIT. 🥇 **`education` published this as `111-L4` (permissive = horizontal, copyleft = vertical) and
this KB's `intel/trends.md` already held it for diagnostics-vs-V2X. Third industry, same shape.**

🔑 **And on this layer the escape hatch is already built, which is what makes it buildable:** the
boundary between the copyleft engine and the permissive layer is a **published file format** — ANIM
and `d3plot`. The AGPL solver runs as a **separate process**, writes a result file, and the MIT layer
**reads the file**. ⇒ **no linking, no derived work, no AGPL network clause on the client's product.**
📌 **This is the cleanest copyleft boundary in this KB**, and it beats education's recommendation
(LTI 1.3 / xAPI out of a GPL tree) because here the format is the solver's *native output*, not an
interoperability bolt-on.

### 🔴 `§663` — the substrate that is missing, and it is a geometry problem

**There is no open implementation of the R127 / GTR 9 bonnet TEST-POINT GRID.** Measured:
`pedestrian impact test points` → **0**; `bonnet leading edge reference line` → **0**;
`WAD1000 WAD2100` → **0**; `vehicle hood surface mesh grid` → **0**; `wrap around distance` → **6,
and 0 of 6 on-function** (see `repos/trending.md` `#414`).

📌 **This is the most tractable absence this KB has recorded.** The grid is **pure computational
geometry on a surface mesh** — wrap-around-distance contours at 1000/1500/1700/2100 mm, the bonnet
leading-edge and side reference lines, the 100 mm cell layout, child/adult zone assignment. It needs
**no proprietary data, no solver licence, no human body model and no paid standard to build** — only
the regulation's text, which is public. ⚠️ **Caveat stated rather than buried: the regulation text
itself could not be byte-read from this session (`unece.org` refused), so the exact figures above
are `[MEMORY]` + secondary and MUST be read off R127 before any implementation.**
🔑 **Everything else on this plane is either a 23 MB copyleft model or a 4,442★ framework. The grid
is a few hundred lines of permissive Python that nobody has written.**

## 🔔 Layer AO — the **occupant-state / restraint-use** substrate (added 2026-12-24, forty-sixth pass, pase 56)

> The substrate for the mandated seat-belt reminder plane. Liveness `git ls-remote` **rc=0**, default
> branch resolved with `--symref`, licences **byte-read** from `raw.githubusercontent.com`, grants
> adjudicated from operative text by `compose/code/p1153-dependency-gate/`.
> **This layer is not shaped like the previous fourteen**: the substrate is complete and permissive, and
> the gap is one layer *above* it.

### Tier 1 — the signal substrate, and it is already finished

| Repo | ★ | Grant | Bytes | Branch | Why it is the base |
|---|---|---|---|---|---|
| [COVESA/vehicle_signal_specification](https://github.com/COVESA/vehicle_signal_specification) | 455 | **MPL-2.0** | 16 725 | `master` | Defines `OccupancyStatus` (`UNKNOWN`/`OCCUPIED`/`EMPTY`) and `IsBelted` (boolean) **per seat**. The duty's whole input vector |
| [eclipse-kuksa/kuksa-databroker](https://github.com/eclipse-kuksa/kuksa-databroker) | 86 | **Apache-2.0** | 11 357 | `main` | The VSS runtime — gRPC broker that serves those signals live. **Permissive, pushed 2026-12-22.** This is where the timing logic belongs |

📌 **Two repos, and between them the plane's entire precondition is solved.** `MPL-2.0` is file-level
copyleft: a timing layer built *alongside* VSS modifies none of its files and triggers nothing. The
**runtime** — the part a studio actually ships and extends — is **Apache-2.0**.

### Tier 2 — the permissive detector tier, which exists and is not the one anybody uses

The plane's vision supply is built on `ultralytics` (**AGPL-3.0**, 64 519★). Permissive substitutes of
comparable standing exist and are **not** what the seat-belt repositories import:

| Repo | ★ | Grant | Bytes | Pushed | Note |
|---|---|---|---|---|---|
| [open-mmlab/mmdetection](https://github.com/open-mmlab/mmdetection) | 33 072 | **Apache-2.0** | 11 398 | 2024-08-21 | Largest permissive detection framework. **Last push Aug 2024 — maintenance is the trade** |
| [Megvii-BaseDetection/YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) | 10 762 | **Apache-2.0** | 11 371 | 2025-06-08 | Anchor-free YOLO, genuinely Apache-2.0, no Ultralytics lineage |
| [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 64 519 | 🔴 **AGPL-3.0** | 34 523 | 2026-12-24 | Listed **as the hazard**, not as a base. `sha256-12 0d96a4ff68ad` |

🔑 **The adoption gradient and the licence gradient run in opposite directions, and the gap is 6×.** The
most-used detector is AGPL-3.0 at 64 519★; the most-used permissive one is 33 072★ and **28 months
without a push**. The commercially live choice (`YOLOX`, pushed 2025-06) sits at **one sixth** of
Ultralytics' adoption. **A studio on this plane pays for its licence hygiene in model currency**, and
that price is now measured rather than asserted.

### Tier 3 — the duty itself, and it is coursework

| Repo | ★ | Grant | Bytes | What it is |
|---|---|---|---|---|
| [maimpilly/Virtual-AUTOSAR-Software-Component](https://github.com/maimpilly/Virtual-AUTOSAR-Software-Component) | 0 | **MIT** | 1 082 | Complete virtual AUTOSAR application SWC **for seat-belt reminder** |
| [Jashan-ux/Seat-belt-reminder-system](https://github.com/Jashan-ux/Seat-belt-reminder-system) | 0 | **MIT** | 1 069 | Simplified reminder, explicitly modelled on the in-car system |
| [robertopalos/ACU_AEP-PSS](https://github.com/robertopalos/ACU_AEP-PSS) | 0 | GPL-2.0 | 18 047 | **Requirements** for an SBR software component (ACU AEP course) |
| [vinayagamoorthy05/STM32-Automotive-Seat-Belt-Reminder](https://github.com/vinayagamoorthy05/STM32-Automotive-Seat-Belt-Reminder) | 0 | 🔴 **UNRESOLVED** | 0 | STM32 exercise, no LICENSE |
| [buiTannn/SeatBelt_AUTOSAR](https://github.com/buiTannn/SeatBelt_AUTOSAR) | 4 | 🔴 **UNRESOLVED** | 0 | Simulink + AUTOSAR Blockset model, no LICENSE |

**Six rows at the function name, five of them 0★, two with no grant at all, and two of the six are the
same course project under different owners.** See `§664`.

### 🥇 `§669` — THE LAYER'S SHAPE, AND IT IS THE INVERSE OF EVERY LAYER SINCE AJ

Layers AJ through AN each recorded a **missing substrate**: the duty's quantity had no open base, or the
base was too heavy, or it was unlicensed. **Layer AO records the opposite.** The substrate is present,
permissive, actively pushed, and standardised by an industry consortium — and the plane is *still* not
served, because the missing artefact is **above** the substrate and is about four hundred lines of state
machine.

📌 **This matters for how the KB reads its own history.** "No open base" and "a finished open base with
nothing built on it" produce the same *symptom* — zero conforming implementations — and demand opposite
engagements. The first is a platform build; the second is a **component build on someone else's
platform**, which is cheaper, faster and the easiest commercial case this KB has recorded in fifteen
layers.

### 🔴 `§670` — WHAT IS MISSING, AND IT IS NOT CODE

No open artefact anywhere on this plane encodes the **regulatory timing thresholds themselves** — the
escalation interval, minimum audible duration, speed/door/ignition preconditions and suppression rules,
**per jurisdiction**. VSS holds the state and no timings (`grep` for `chime|duration|audible|second`
over `Seat.vspec` returns **0**). The AUTOSAR coursework hard-codes one unsourced set.

🔑 **The missing artefact is a licensed, citable THRESHOLD TABLE** — R16 Annex 17 / FMVSS 208 /
GB 14166-2024 §6.4.1.2–6.4.1.3 / AIS-145 / Latin NCAP, one row per jurisdiction, machine-readable. It is
the smallest deliverable in Layer AO and the only one that cannot be produced from open sources alone,
**because every primary register that holds the numbers is refused by this session** (`G1153-1`). ⚠️ **It
therefore cannot be built from this seat, and that is stated rather than worked around.**
