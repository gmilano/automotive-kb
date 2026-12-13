---
industry: automotive
region: Global
updated: 2026-12-13
---

# Sealed predictions — pase 42 (`p1085`), the mandated **heavy-vehicle vulnerable-road-user detection** plane (UN R159 MOIS + UN R158 reversing detection)

> **Sealed BEFORE the first web search, the first `gh api` call, the first `curl` and the first licence
> read of this pass.** Derived from THIS plane and from this KB's own measured instrument behaviour.
> Scored honestly at the end, including "this prediction was badly written" where that is the truth.
> **Every prediction below was checked at sealing time against the rule that a prediction is only
> testable if the measurement it needs is one this KB is PERMITTED to make** (inherited from
> `education` `p1082`). **No prediction here is about my own inaction** (also inherited: a prediction
> about what I will not do is not a prediction). **One count prediction is sealed DELIBERATELY as the
> control for the fleet's standing law that every failure lands in a count, never in a shape**
> (`p1083`, `p1084`: four consecutive passes).

**Why `p1085`.** `pase 41` of this KB took `p1084`; the fleet's `education` KB took `p1083` on
`2026-12-13`. The fleet counter is not monotone across repositories, so this pass takes `p1085` —
strictly greater than every `pNNNN` observed anywhere in the fleet.

**Why this plane, and the grep that chose it (run before any research).** Across all eight files of
this KB: `MOIS` **0** · `moving off information` **0** · `blind spot information system` **0** ·
`BSIS` **0** · `2021/535` **0** · `vulnerable road user` **0** · `VRU` **0** · `R158` **1** ·
`R159` **1** · `reversing detection` **1** — while the supply side is tabled heavily:
`autoware` **406** · `openpilot` **213** · `yolo` **36** · `pedestrian` **24** · `nuscenes` **16** ·
`mmdetection` **11**. ⇒ **This KB has tabled the perception corpus for thirty-one passes and has
never checked it against the two mandated detection duties that actually name a detection zone.**
Selected over Euro 7 on-board monitoring (`OBM` 0) and alcohol-interlock facilitation (0) because
only this plane has a KNOWN-LARGE artefact tier, which lets it test a supply shape this KB has not
seen: not absence (`pase 36`–`39`), not mis-specification (`pase 40`), not stratification across
layers (`pase 41`), but **supply addressed to the WRONG VEHICLE CLASS**.

⚠️ **Mine found AT SELECTION TIME, declared here rather than discovered later: `N3` returns 276
in-KB hits and `M3` returns 5, and they are not vehicle classes — `N3` collides with this KB's own
trend identifiers (`N353`, `N364`, …). An in-KB grep for the regulated vehicle class is worthless
without a boundary. This is the fleet's sub-six-character law (`p1082` nomination 5) reproducing on
a TWO-character token inside the KB's own namespace.**

**The duty.** Reg. (EU) 2019/2144 (GSR2) obliges, for heavy vehicles (**N2/N3 trucks, M2/M3 buses**),
systems that detect vulnerable road users close to the vehicle: **UN R159** for the *moving-off
information system* (MOIS — detection of a pedestrian or cyclist directly ahead at start-off) and
**UN R158** for *reversing detection*. The type-approval detail sits in a Commission regulation of
the **2021/535** family. The regulated quantity is **presence-detection inside a geometrically
defined near-field zone around a large vehicle, within a stated reaction time** — not a lateral
trajectory (`pase 41`), not a mass (`pase 40`), not an audio band (`pase 39`).

## The predictions

**`P1085-1` — The duty side returns almost nothing in code, and `MOIS` collides with a natural
language rather than with a technology.** `MOIS`, `R159` and `2021/535` each return **< 10** on-plane
code results, and **`MOIS` specifically collides with French `mois` ("month")**, giving **< 1 in 3**
on-plane. *Distinct from every collision mechanism this KB has catalogued*: `AVAS` collided with
products, `ELKS` with a log stack, `ILIAS` (fleet, `education`) with a given name. **A collision with
a common word of another human language is mechanism #7.** One invented-string control per count.

**`P1085-2` — Open supply of the FUNCTION is abundant.** At least one permissively-licensed
(MIT/Apache-2.0/BSD) repository performing pedestrian/cyclist detection carries **> 10,000 stars**.
*Can fail:* if the perception corpus this KB has tabled 406 + 213 times does not actually contain a
permissive >10k★ VRU detector, the tabling was decorative.

**`P1085-3` — Open supply of the EVIDENCE is ZERO.** No repository implements the **R159 or R158
type-approval test procedure**, nor the duty's **detection-zone geometry** as a checkable artefact.
⇒ Function supply abundant, conformance-evidence supply zero — the sixth plane in a row on which
supply sits on the wrong side of the duty.

**`P1085-4` — THE CLASS GATE, this pass's central claim.** The abundant supply is addressed to the
**passenger-car ego-geometry** and not to the regulated classes. Concretely: of the permissive
VRU-detection repositories I can table, **≥ 4 in 5** benchmark on car-mounted datasets
(KITTI / nuScenes / Waymo / BDD100K / Cityscapes), and the count of open datasets or repos whose
sensor rig is mounted on an **N2/N3 truck or M2/M3 bus near-field** is **≤ 2**. ⇒ **The gate is not
abundance, not licence, not price, not unit: it is that the ego vehicle in the corpus is the wrong
vehicle.** *Can fail loudly:* if truck-mounted near-field perception is well represented, this pass's
headline is wrong and the plane is a `pase 41` repeat.

**`P1085-5` and `P1085-6` are MUTUALLY EXCLUSIVE — one of them WILL be scored a failure.**
The pair is retained deliberately; it has guaranteed a declared failure for eight consecutive
industries and is the cheapest honesty device in the fleet.
- **`P1085-5`** — The most-starred permissive artefact on this plane is a **general object detector**
  (a YOLO-family or equivalent repo) rather than anything automotive-specific.
- **`P1085-6`** — The most-starred permissive artefact on this plane is an **automotive/AD stack**
  (`openpilot`, `autoware` or equivalent) rather than a general detector.

**`P1085-7` — A repo-scoped census of the two artefacts this KB has tabled most will return ZERO for
the duty.** `R159`, `MOIS`, `2021/535` and `R158` inside `commaai/openpilot` and inside the Autoware
organisation: **0 hits each, 8 of 8 cells zero.** ⇒ The corpus this KB has cited 619 times does not
know the duty's name. *Can fail:* a single `CM_` comment record would break it, exactly as `pase 41`
found the ELKS pictogram comment.

**`P1085-8` — DELIBERATE COUNT CONTROL (sealed to be scored, not to be right).** The number of
permissively-licensed repositories I will be able to table on this plane with a live URL and a
verified licence lands in **12–30**. *Sealed knowing that `p1083`'s equivalent missed by 31×–94×
and that four consecutive passes put every failure in a count and none in a shape.* **If this lands,
the fleet's standing law is weakened; if it misses, the law gains its fifth confirmation.**

**`P1085-9` — The licence field will disagree with the bytes at least once.** Of the licences I
settle, **≥ 1** will have `license.spdx_id` either `NOASSERTION` or wrong against a byte-read of the
file from `raw.githubusercontent.com`. *Priors:* `pase 40` found it systematically wrong for an
entire language ecosystem; `pase 41` found it right **9/9** for the first time in six passes.
**So this is a genuine coin, not a safe bet.**

**`P1085-10` — Primary law stays unreachable, eighteenth consecutive pass.** `eur-lex.europa.eu` and
`unece.org` fail from this session, so every clause figure on this plane is secondary-sourced and
must be labelled. *Can fail:* the egress allowlist nominated for sixteen passes may have been
granted.

**`P1085-11` — REGIONAL: LATAM supplies for a THIRD consecutive pass, and it is structural rather
than coincidental.** Brazil builds buses and truck cabs at scale (Marcopolo, Randon, and the
assembly of N3 tractors), so I predict **≥ 1** tabled artefact or dataset on this plane with a
LATAM institutional author read from the BYTES (README/paper), not inferred from a username.
*Can fail:* `pase 41` warned that two planes make a pattern and not a law (`G1084-12`) — this is the
test of that warning.

**`P1085-12` — APAC has an instrument of its own on this plane.** China or Japan has a national
standard for heavy-vehicle blind-spot/VRU detection (`GB` / `JIS` / `MLIT` family). *Priors split:*
sixteen passes of this KB read APAC as "adopts late", `pase 41` found `GB 47955-2026` drafted
domestically and broke that line. **This tests whether `pase 41`'s correction generalises.**

## Negative controls (sealed)

Three unpronounceable strings, each expected to return **0** code results. Any non-zero means the
search channel is returning noise and every count in this pass is suspect:
`mois quetzalcoatl nearfield obsidian` · `r159 tapirape zone basalt` · `vru xochimilco cabover`.
Plus one invented repository (`gmilano/nearfield-mois-phantom`) expected to fail `git ls-remote`
with `rc != 0`.

## Scored at the end of the pass

Scores are written into `intel/trends.md` and `repos/trending.md` beside the measurements, with the
sha256 of this file recorded before the first search so the seal is checkable.
