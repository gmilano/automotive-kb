# `p1152-altitude-gate` — pase 55

Encodes the **dual-altitude regulatory measurement** and tests `55-P4`.

## What it is for

`education`'s `111-L3` observed that a regional question returns a **false zero** when the region
does not legislate at the altitude the question assumes. This instrument converts that observation
into a falsifiable claim and tests it in a second industry.

The claim under test: **the productive legislative altitude is a property of the
(region × legal domain) PAIR, not of the region alone.**

## Run

```
python3 -I altitude_gate.py        # prints both counts per region + the verdict
python3 -I altitude_gate_test.py   # 8 assertions
```

⚠️ `-I` strips the script's own directory from `sys.path`, so the test reinserts it from
`__file__`. This bit `education`'s `p1149`; it is handled here rather than rediscovered.

## Result at pase 55 (automotive, pedestrian impact protection)

| Region | Brief's altitude | Actual altitude | Shift |
|---|---|---|---|
| North America | state → 0 | federal → 2 | **+2** |
| EMEA | national → 1 | supranational → 2 | **+1** |
| APAC | bloc → 0 | national → 2 | **+2** |
| LATAM | bloc → 1 | national → 1 | **+0** |

**Verdict `STRUCTURAL`** (moved in 3 of 4). **Negative control HELD**: asking North America at state
altitude did not manufacture a fake obligation — it returned `49 U.S.C. §30103(b)(1)`, the
preemption statute that explains why zero is the *correct* answer there.

## Why the test includes a fabricated dataset

Assertion 6 replaces `MEASUREMENTS` with a single-mover fixture and requires the verdict to degrade
to `LOCAL-PECULIARITY`. **Without it the verdict function could be hardcoded to the answer this pass
wanted.** The control is the point of the test, not decoration.

## Scope and limits

- Counts are **named, dated regulatory instruments located this pass**, not a census of all law.
- Consumer-rating programmes (NCAP, Latin NCAP) are counted as instruments **only** in the
  `binding_standard` field, never as binding standards.
- LATAM's national altitude was probed for **Brazil only** (`G66-8`).
