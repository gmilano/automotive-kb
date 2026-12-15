---
industry: automotive
region: Global
updated: 2026-12-15
---

# `p1086-instrument-gate` — search the INSTRUMENT, not the FUNCTION

**Pass:** automotive `pase 43` / `p1086`, 2026-12-15.
**Trends it encodes:** `N379` (channel choice) and `N380` (token minting).
**Discharges:** `pase 42` nomination (b) — *"re-run this KB's inherited acronym audit through
`gh api -X GET search/code`"*.

## What it is for

On a **mandated** plane, the obvious search is the wrong search. This pass measured the gap:

| channel | query | total | **on-plane repos** |
|---|---|---|---|
| `search/repositories` | `crash data retrieval` — **the exact trade name of the regulated activity** | 10 | 🔴 **0** |
| `search/code` | `"UN R160"` — the instrument's designation | 112 | 🟢 **5**, three containing real EDR source files |
| `search/code` | `"UNECE R160"` — the same instrument, written out | **4** | 2 |

`search/repositories` on the function returned **nothing on-plane at all**. `search/code` on the
instrument returned `himanshu748/brakebox-qnx` (`qnx/edr_abi.h`, `qnx/edr_core.c`, `qnx/edrd.c`),
`Tradoooo/ambre` (`target/edr_ipc.h`) and `Mohamed-ahmed-shokry/nearfield360`
(`src/nearfield360/dssad/recorder.py`) — **none of which any repository-name search would surface.**

> **A function's name is a trade term, and trade terms collide. An instrument's designation is
> minted by a regulator, is unique, and appears only in code whose author knew about the duty.**

## The second law: who minted the word

| minted by | measured tokens (`in:name`) | head | verdict |
|---|---|---|---|
| **regulator** | `edr` 8,862 · `cdr` 8,128 · `blackbox` 11,861 · `freezeframe` 60 · `airbag` 455 · `dssad` 64 | EDR-evasion tooling · a Cassandra driver · storing secrets in git · **a GIF library** · Wii U homebrew · a keyboard mash | 🔴 **all six collide** |
| **engineer** | `obdii` 329 · `canbus` 1,673 · `telematics` 1,416 | a Pi OBD-II scanner · the CAN index · a telematics Kaggle entry | 🟢 **all three clean** |

**Why:** a regulator mints **short, abstract, English** words so they survive translation into 27
languages — exactly the words every other industry reaches for. An engineer mints a word bound to a
**connector, a bus or a protocol**, and nobody else wants it. `freezeframe` is the purest case: it
is the **exact UN R160 term for the recorded snapshot**, and its head pauses GIFs.

## Use

No network I/O. It classifies and emits a query plan; **you** run the measurement.

```
python3 -I instrument_gate.py --self-test            # 20 invariants, exit 0
python3 -I instrument_gate.py --plane fixtures/un-r160.json
```

Output is priority-ordered: `[1]` instrument designations on `search/code` (both spellings, always),
`[2]` engineer-minted tokens, `[4]` regulator-minted tokens flagged
**VERIFY HEAD PRECISION BEFORE USING THE COUNT**.

## 🔴 Declared limitations — read these before trusting it

1. **`crashdata` is misclassified.** The gate calls it regulator-minted (short, abstract, alphabetic)
   and it measured **thin but on-plane** (67 repos, head `crashDataAnalysisTools`). **The classifier
   is a heuristic over word shape, not a model of provenance.** It is tuned to *over*-flag, because
   a false "verify this" costs one API call and a false "count is usable" costs a wrong market size.
2. **Multi-word function names return `unknown`.** That is deliberate — the gate has nothing useful
   to say about them beyond "expect collisions", which it says.
3. **The designation recogniser covers the shapes this KB has actually met** (UN R-numbers, CFR
   parts, FMVSS, GB standards, EU regulation numbers, ISO, E/ECE/TRANS). **It will miss a national
   designation nobody here has seen yet.** Add the shape, add an invariant, keep the self-test green.
4. **`in:name` is not the only instrument.** `§217` still applies: the count never qualifies a
   token — only the precision of its head does, and that still has to be looked at by a person.

## Why this file exists rather than just the number

`p1077` wrote the rule this pass proved the expensive way: **publish the normaliser, not the
number.** `R1086-1` is what happens when you don't — five MIT files, five owners, a perfect 5/5
convergence at `1,037 B / c9b7c49cdeb4` using the obvious shell reading of *"strip the copyright
line"*, against this KB's anchor of **`1,032 B / 7c9b48b52dec`**. One paragraph from publishing
*"the anchor failed."* Running `p1077`'s **own** normaliser on the identical five files reproduced
`anchored_ws` exactly. **The error was a leftover blank line.**

> **When you check someone else's constant, run their code — never your own reading of their
> sentence.**
