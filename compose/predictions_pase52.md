---
industry: automotive
region: Global
updated: 2026-12-23
---

# Sealed envelope — pase 52 / `p1149`

> **SEALED BEFORE** the first `WebSearch`, the first `gh api search/*` query and the first
> `git ls-remote` or `curl` against any third-party name. Only two things were read before sealing:
> (a) the versioned corpus of this repo (`agents/`, `repos/`, `verticals/`, `intel/`, `compose/`),
> and (b) `globant-kb/rotation.json` + `globant-kb/CLAUDE.md`.
> Re-compute the digest at close and publish both. If it differs, say so.
> 🔴 **Provenance rule, inherited from `pase 50`/`51` (`§605`) and kept because it has now predicted
> its own failures twice: every number below is labelled `[MEASURED]` (read out of this corpus
> before sealing) or `[MEMORY]` (recalled, not measured). This envelope again predicts, in advance,
> that its `[MEMORY]` lines are the ones that will fail.**

## Fleet number, declared before use

`[MEASURED]` The maximum `pNNNN` anywhere in this repo is **`p1148`** (pase 51). Next free is
therefore **`p1149`**, taken here. Local pase number: the last `## ... pase NN` in `agents/top.md`
is **51**, so this is **pase 52**, the **forty-second pass**.

## Rotation, declared before the work

`[MEASURED]` At open, **both** `origin/main` (`6f6c19b`) and the session branch of `globant-kb`
read **`next: 9`** = `automotive`, written by `education`'s pase 109. This pass works the industry
the pointer names — no deviation — and advanced the pointer to **`10`** (`energy`) **before the
first search**, committed as `9b2bd5a`.

🔴 **DECLARED BRANCH DIVERGENCE, AND IT IS THE OPPOSITE OF THE LAST TWO PASSES.** `pase 50` and
`pase 51` pushed this pointer to `origin/main` and each wrote down that doing so was an
**unauthorised deviation** from the session's branch restriction (`claude/ecstatic-mccarthy-9j9s3f`
only). **This pass does NOT repeat it.** The pointer is pushed to the session branch alone.
**Consequence, stated before the work rather than discovered after it: if the fleet reads
`rotation.json` from `origin/main`, `main` still says `next: 9` and may dispatch `automotive` a
second time.** That is a duplicate-work cost, not a destructive one, and it is preferred to an
unauthorised write to a protected branch by an unattended run that nobody is watching.

## Plane

**The mandated INDIRECT VISION plane** — camera monitor systems (CMS) as mirror replacements and
rear-visibility (backover) cameras: **UN R46** (EMEA), **FMVSS No. 111** (NA), the **GB 15084**
family (APAC), **CONTRAN/PROCONVE-adjacent** instruments (LATAM).

**Why this plane, and it is not a free choice — the KB nominated it.** `[MEASURED]` whole-corpus
`grep -oiF` over the eight content files, run before sealing:

| Token | Hits | Token | Hits |
|---|---|---|---|
| `camera monitor system` | **0** | `mirror replacement` | **0** |
| `rear visibility` | **0** | `FMVSS 111` | **0** |
| `ISO 16505` | **0** | `rearview` / `rear-view` | **0** / **0** |
| `backover` | **0** | `fisheye` | **0** |
| `AVM` | **0** | `luminance` | **0** |
| `bird's eye` / `birds-eye` | **0** / **0** | `indirect vision` | **1** |
| `field of view` | **1** | `surround view` | **2** |
| `GB 15084` | **5** | `mirror` | **54** |

📌 **The five `GB 15084` hits are the reason this plane is worked now.** `pase 45` recorded that
market reports call `GB 15084` a Chinese blind-spot-detection mandate, published it as
**UNVERIFIED**, noted in passing that it *"is in fact the Chinese standard family for INDIRECT
VISION DEVICES (mirrors) rather than an electronic-detection mandate"* — and then left a standing
instruction in `repos/trending.md`: **"VERIFY OR DROP `GB 15084`"** (`G1085-5`). **This pass pays
`G1085-5` in one direction or the other.** The plane around it is virgin on twelve tokens.

⚠️ `[MEASURED]` **`CMS` returns 23 hits and the sampled ones are a LAW FIRM** (CMS's 2026
automotive outlook, cited as a secondary regional source), **not camera monitor systems.** The
acronym is already contaminated inside this KB's own corpus, before any search is run.

**`G1087-8` is NOT paid here either, and the reason is re-read rather than re-asserted.** The
anti-theft / immobiliser plane (`UN R161` / `UN R162`) stays excluded because, in the words the
exclusion itself uses, *"a market map of open artefacts against the immobiliser duty reads, from the
other side, as a parts list for stealing cars"*. **Reaffirmed, held, not paid.** 📌 The adjacent
`jgamblin/CarHackingTools` row in `agents/top.md` is the nearest this corpus comes to it and stays
recorded-not-tabled.

## The predictions

| # | Claim | How it will be judged |
|---|---|---|
| `P1149-0` | `[MEASURED]` The four mandated generic prose legs return **no new adoptable artefact** — **53rd** consecutive | Name every artefact they return; if all are already in the corpus, accurate |
| `P1149-1` | `[MEMORY]` **FMVSS No. 111** mandates a **rear-visibility camera** on US vehicles under **10,000 lb GVWR**, fully phased in **1 May 2018**, with a **numeric field of view** (a zone ≈ **10 ft × 20 ft** behind the vehicle) and a **display response time ≤ 2.0 s** | Name the instrument and both numbers, or declare the gap |
| `P1149-2` | `[MEMORY]` 🥇 **THE SHAPE INVERTS.** **UN R46 PERMITS** camera monitor systems as mirror replacements (device Classes I–VI) rather than mandating them, while **FMVSS 111 MANDATES** a camera. So on this plane the **EMEA instrument is a PERMISSION and the NA instrument is a MANDATE** — the inverse of every plane since pase 22, where the EU wrote the duty first | Name both and state the shape of each |
| `P1149-3` | `[MEASURED]` **`G1085-5` is PAID**: `GB 15084` is the Chinese **indirect-vision (mirror/CMS) device standard**, **NOT** a blind-spot-detection fitment mandate | Verify or drop, and say which, naming the standard's actual subject |
| `P1149-4` | `[MEMORY]` **ISO 16505** is the CMS performance standard R46 points at, and it is **PRICED** — a recurrence of the paid-standard gate (pase 36, 1,385 SEK; pase 39, ISO 16254 in CHF), **not a new gate type** | Find a price or declare the gap; adding a gate type refutes it |
| `P1149-5` | `[MEASURED-BY-ANALOGY]` **Zero** repositories implement the **regulated quantity** — a conformance check of a camera-monitor field of view against an **R46 device class** or the **FMVSS 111 zone**. Same result as `SOCE` (pase 38) and `R78` (pase 50) | A single conforming implementation refutes it |
| `P1149-6` | `[MEASURED-BY-ANALOGY]` Star ceiling for anything **on-function AND permissive**: **< 1,000★** (held on every regulated plane since pase 30) | `gh api search/repositories` |
| `P1149-7` | `[MEMORY]` 🥇 **The supply on this plane is LARGE and PERMISSIVE and almost none of it is regulatory**: it is generic **fisheye / surround-view / BEV-stitching / camera-calibration** computer vision (OpenCV-family, MIT / Apache-2.0 / BSD). **≥ 3** on-function-adjacent rows are permissive | Byte-read every licence |
| `P1149-8` | `[MEASURED]` The bare token **`CMS`** is an acronym collision and **≥ 4 of 6** head rows are off-function (content-management systems), consistent with this corpus already holding 23 `CMS` hits that are a law firm | Read all head rows |
| `P1149-9` | `[MEASURED]` The **platform tier** produces a **RECURRENCE** of an existing failure mode, not a **ninth** new one (`verticals/solutions.md` currently records eight) | Adding a ninth mode refutes it |
| `P1149-10` | `[MEASURED]` **`G1147-10` still open at close** — `intel/market.md` still carries **two** `## Opportunities by region` headings (lines 618 and 2808), because merging ~2,100 lines is destructive and is still not an unattended pass's call | `grep -c` at close |
| `P1149-11` | `[MEASURED]` **No primary normative source is readable** — `unece.org`, `eur-lex.europa.eu` and `nhtsa.gov` all fail at the proxy (403 on CONNECT / DNS), so every regulatory number is labelled as coming from a search summary | Run them and publish the failure mode |
| `P1149-12` | `[MEASURED]` All **four** regions close with at least one **named instrument** each, or an explicitly declared gap. **No region is left silent** | Four named instruments or four declared gaps |
| `P1149-13` | `[MEASURED]` 🥇 **INVERTS `P1148-14` DELIBERATELY.** At close, `globant-kb`'s `origin/main` **still reads `next: 9`** and the session branch reads **`next: 10`**, because this pass declines the push to `main` that the last two passes made and declared unauthorised | Read both refs back with `git ls-remote` |
| `P1149-14` | `[MEASURED]` **≥ 1 disagreement** between the search API's `license` field and the **bytes** of the licence file (held every pass that has looked) | Byte-read; publish each disagreement |
| `P1149-15` | `[MEMORY]` There is **no permissive implementation of the MEASUREMENT METHOD** — the ISO 16505 test procedure (chart, luminance, contrast, latency rig). Same shape as ISO 16254 / SAE J2889-1 at pase 39: the filtering exists, the **test** does not | Search by name; name what is missing |
| `P1149-16` | `[MEASURED]` Licence adjudication uses **`grep -w` on the GRANT PHRASE, never the licence NAME** (`education`'s `G1147-3`: `grep -c 'MIT'` scored 4 on a CC-BY-NC-SA file, all four inside `LIMITATION`). **Zero** rows in this pass are adjudicated by name | Every tabled licence cites its grant phrase and a digest |

## What would make this pass a failure rather than a thin result

Writing a table row whose licence was not byte-read; inventing a regional instrument to fill a
region; "discovering" `G1087-8`; rewriting an append-only file; leaving a header or example row as
data; closing with a count in a banner that the file does not actually contain; or **merging the two
`Opportunities by region` headings unattended**.
