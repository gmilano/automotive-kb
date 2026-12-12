---
industry: automotive
region: Global
updated: 2026-12-12
---

# Sealed predictions — pase 41 (`p1084`), the mandated emergency-lane-keeping (ELKS / LDW / lane-departure) plane

> **Sealed BEFORE the first web search, the first `gh api` call, the first `curl` and the first licence
> read of this pass.** Derived from THIS plane and from this KB's own measured instrument behaviour.
> Scored honestly at the end, including "this prediction was badly written" where that is the truth.
> **Every prediction below was checked at sealing time against the rule that a prediction is only
> testable if the measurement it needs is one this KB is PERMITTED to make** (inherited from
> `education` `p1082`, which sealed one that was not). **No prediction here is about my own inaction**
> (also inherited: a prediction about what I will not do is not a prediction).

**Why `p1084`.** `pase 40` of this KB took `p1083`; the fleet's `education` KB took `p1082` the same
day. The fleet counter is not monotone across repositories, so this pass takes `p1084` — strictly
greater than every `pNNNN` observed anywhere in the fleet — rather than reusing a number that already
names another pass's artefacts.

**Why this plane, and the one grep that chose it.** Before any research: `R79` **0 hits**,
`2021/646` **0 hits**, `ELKS` **0 hits**, `lane keeping` **0 hits**, `lateral control` **0 hits**
across all eight files of this KB — while `openpilot` has **145 hits** and `sunnypilot` **39**.
⇒ **This KB has tabled the plane's most prominent artefact in pass after pass as an OFF-PLANE row,
and has never once checked it against the one mandated duty it actually implements.** That asymmetry
is the reason this plane was selected over UN R158 (reversing detection, also 0 hits): the artefact
tier is already known to be large, so the plane tests a supply shape this KB has never seen — not
absence, not mis-specification, but **abundance**.

**The duty.** All new vehicles sold in the EU must carry an **emergency lane-keeping system** — it
must warn, and then **steer the vehicle back**, when it drifts over a lane marking. Instruments: the
**General Safety Regulation (EU) 2019/2144** for the obligation, with the ELKS type-approval detail in
a dedicated implementing regulation; **UN R79** governs steering equipment and the corrective-steering
function. The regulated quantity is a **lateral trajectory under a prescribed test** — not a signal
on a bus and not a mass, which makes it the first plane in this KB whose quantity is a **behaviour
the vehicle performs on a test track**, closest in kind to `pase 35` (AEB) but, unlike AEB, with a
very large open-source implementation population already identified by this KB.

## The predictions

**`P1084-1` — Open supply of the FUNCTION is not zero; it is the largest of any plane in this KB.**
At least one permissively-licensed repository implementing lane centering / lane departure carries
**>10,000 stars**. *This can fail against published fleet material:* every plane from `pase 35` to
`pase 39` measured open supply at or near **zero**, and `pase 40` at "non-zero but unusable". If this
plane is also near zero, then the artefacts this KB has tabled for nine passes do not implement the
duty's quantity at all and the tabling was wrong.

**`P1084-2` — Open supply of the EVIDENCE is ZERO, and that split is the pass's central claim.**
No repository implements the **type-approval test procedure** (the lateral-excursion / lane-marking
test and its pass criterion). ⇒ **Function supply abundant, conformance-evidence supply zero.**
*Can fail:* if a test-protocol implementation exists, the "supply is on the wrong side of the duty"
reading that this KB has published on five planes is weaker than claimed.

**`P1084-3` — The instrument number returns almost nothing, and the plane's common name returns
almost nothing on-plane.** `2021/646`, `R79` and `ELKS` each return **<10** code results, and `ELKS`
specifically collides catastrophically with the **ELK stack** (Elasticsearch/Logstash/Kibana), giving
**<1 in 3** on-plane. ⚠️ Mines armed for this plane: `lane` (English noun, street names, `Lane`
surnames), `LKA`, `LDW`, `R79`, `GSR`. **One invented-string control per count.**

**`P1084-4` — The blocking term on this plane is NOT in the licence file.** The most prominent
artefact is permissively licensed (MIT or similar) and the sentence that actually stops a studio
shipping it — a safety / "not a certified system" disclaimer — lives in a **README, docs page or
separate safety document that no licence filter reads**. ⇒ a sixth consecutive pass in which the
licence field is the wrong instrument, but for a NEW reason: the restriction is real, is not a
licence, and is binding in a different body of law.

**`P1084-5` — `license.spdx_id` disagrees with the bytes for at least one of this plane's top-ranked
repositories.** Sixth consecutive confirmation. *Can fail:* if all read correctly, `pase 40`'s CRAN
result (causes #8/#9) is more ecosystem-specific than this KB published.

**`P1084-6` — Zero primary-source hosts reachable: the seventeenth consecutive pass.**
`eur-lex.europa.eu` and `unece.org` return a proxy refusal, one probe per host.

**`P1084-7` — `gh api repos/{owner}/{repo}` is still refused, and
`search/repositories -f q='repo:owner/name'` substitutes cleanly.** Twentieth consecutive
confirmation; `default_branch` must be read before any byte read.

**`P1084-8` — APAC HAS a lane-departure instrument and it is NOT an adoption of the EU's.**
Deliberately risky and written against this KB's own standing regional line: for sixteen passes APAC
has been "nothing found" or "arrives by adoption". I predict that on THIS plane APAC has its own
national instrument predating the EU duty (most likely a Chinese `GB` standard or a Japanese/Korean
LDWS requirement on heavy vehicles). *If this fails,* the "APAC adopts rather than drafts" line
survives a plane that was chosen to break it.

**`P1084-9` — LATAM has no ELKS instrument, and the LATAM leg is the inherited-duty leg again.**
Written to be refutable by `pase 40`'s own inversion, which found LATAM *supplying* the plane's only
usable artefact. If LATAM supplies here too, one inversion was a pattern and not an exception.
