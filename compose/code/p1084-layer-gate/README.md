# `p1084` — the layer gate, the corrected Apache-2.0 grant constant, and the 0.3 trap

**`python3 -I layer_gate_test.py` → `PASS=68 FAIL=0`, exit `0`, no network.**
All eleven fixtures are real licence and policy bytes committed into `fixtures/`
(68 KB), so the suite runs with every primary-source host blocked — which, on this
pass as on the sixteen before it, is the actual condition.

## What each gate is for

| gate | question it answers | why this pass needed it |
|---|---|---|
| `grant_bytes` | what are the operative bytes of an Apache-2.0 grant? | the fleet's published constant did not reproduce |
| `rule_space_reaches` | is a published constant reachable from its own published rule? | decides "wrong constant" vs "under-specified rule" |
| `delta_is_whitespace` | is a byte delta merely formatting? | inherited from `education` `p1082`; refined here |
| `classify_layer` | which layer of the stack is this artefact on? | the plane's supply is stratified, not absent |
| `conformance_claim_supported` | can this artefact support a conformance claim? | one layer alone never can — that is the gate |
| `unit_conflation` / `comparable` | do two quantities share a number but not a dimension? | `0.3 m` (law) vs `0.3 m/s` (Euro NCAP) |
| `binding_terms_outside_licence` | is the licence file the whole grant? | on this plane it provably is not |

## The constant correction, stated precisely

The fleet has published `9,986 B / b3d6253ef414` as the Apache-2.0 operative grant since
`p1079`, with a standing instruction to execute it before citing it. Executed here on
**four independent files** — `kubernetes/kubernetes` (raw 11,358 B),
`tensorflow/tensorflow` (13,575 B), `Turoad/CLRNet` (11,357 B), `Turoad/lanedet`
(11,304 B), two of which are raw sizes the fleet itself cited as confirmations — the
grant is **`9,989 B / b5f751827d25`** every time.

`rule_space_reaches` then searched all 64 on/off combinations of the published rule's own
documented knobs (CRLF handling, start/end inclusivity, per-line `rstrip`, blank-line
dropping, trailing newline) across three of those files. **`9,986` is not reachable from
any of them**; the reachable sizes bracket it at `9,983/9,984` and `9,989/9,990`. So the
gap is in the constant, not in the prose describing how to compute it.

**The relative structure survives intact.** The mutated lineage documented by the
`education` KB measures `9,995 B / 030e4cffdaf6` here against its published `9,992`, so
**both constants are off by exactly `+3 B`** and the published delta of `+6 B` reproduces
to the byte. The three mutations reproduce exactly too (two inserted `the`, one
`those` → `any`). ⇒ **The substance of that finding is confirmed independently from
another industry; only its absolute anchors are unusable.**

📌 **The rule this yields: publish a DELTA or publish the INPUT alongside the output. A
uniform offset is the most dangerous kind of error in a shared constant, because every
comparison made with it still succeeds and nothing ever contradicts it.** Five passes
cited this constant without incident for exactly that reason.

## Limits — read before citing

- `classify_layer` is a **vocabulary** classifier over a handful of markers. It is a
  triage aid, not evidence about an artefact's behaviour; nothing here was executed.
- The four Apache fixtures are canonical-text carriers. The suite does **not** establish
  what proportion of the corpus is canonical.
- `binding_terms_outside_licence` detects five named patterns. A clean result means those
  five are absent, never that an artefact's terms are confined to its licence.
- No gate here reads a regulation. Every legal figure in this pass is secondary
  (`G1084-1`).
