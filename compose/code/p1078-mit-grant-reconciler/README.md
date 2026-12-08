---
industry: automotive
region: Global
updated: 2026-12-08
---

# `p1078-mit-grant-reconciler` — the sample's structure, not the recipe, broke the constant

**Added automotive pase 35 (twenty-fifth pass), 2026-12-08, on the mandated-AEB plane.**

`python3 -I reconciler.py --self-test` → **34 invariants, exit 0**, no network.

## What this settles

Two inherited claims contradicted each other:

| source | claim |
|---|---|
| `intel/trends.md` **N138** (pase 23) | the MIT grant normalises to **1,020 B / `fe2a9817987f`** |
| `compose/code/p1077-mit-grant-normaliser/` (pase 34) | "**None of the six** is 1,020 B. N138's constant is **not reproducible** from N138's own sentence." |

**Both were partly right, and the mechanism is structural.** Run pase 34's own
`anchored_ws` recipe on this pass's seven-file corpus and it returns **exactly
1,020 B / `fe2a9817987f`** — for two of the seven. The classes separate cleanly:

| structural class | `anchored_ws` result | what the difference is |
|---|---|---|
| **untitled** (`commaai/openpilot`, `commaai/opendbc`) | **1,020 B / `fe2a9817987f`** | — this *is* N138's constant |
| **titled** (4 repos) | 1,032 B / `7c9b48b52dec` | **+12 B, exactly `MIT License\n`** |
| **wrapped notice** (`carla-simulator/carla`) | 1,049 B / `1353ed3fa3ae` | **+17 B of the HOLDER's name** (`Barcelona (UAB).`) |

Pase 34's three files were **all in the titled class**, so its refutation was
**sample-local** — the same failure mode N138 itself had warned about, one level up.

## The one real defect, and the fix

The inherited copyright anchor is **line-oriented**. CARLA's notice **wraps onto a
second line**, so the anchor strips line one and `Barcelona (UAB).` survives into
what the tool calls "the grant" — the normalised constant silently carries the
copyright holder, which is precisely what normalising is supposed to remove.

Encoding two structural facts fixes it:

1. the `MIT License` title line is **optional** and is not part of the grant;
2. the copyright notice is a **block** and may wrap onto further lines.

Result — **seven files, seven unrelated owners, three continents, three structural
classes, ONE normalised class:**

```
commaai/openpilot                      untitled         1020  fe2a9817987f  kept
commaai/opendbc                        untitled         1020  fe2a9817987f  kept
carla-simulator/carla                  wrapped-notice   1020  fe2a9817987f  kept
LUOaini1213/r152-aeb-scenario-tests    titled           1020  fe2a9817987f  kept
kpandey008/carla-aebs                  titled           1020  fe2a9817987f  kept
ChipsICU/Dual-AEB                      titled           1020  fe2a9817987f  kept
qianyi0206/evidence-trail              titled           1020  fe2a9817987f  kept
7 file(s) -> 1 normalised class(es)
converged on 1020 B / fe2a9817987f  (== N138 1020 B / fe2a9817987f)
```

`attribution: kept` is checked on every row: a recipe that converges by deleting
MIT's operative *"The above copyright notice … shall be included"* clause is wrong
even when it converges. Four of this tool's invariants assert the inherited
module's behaviour directly, including that it leaks the holder on a wrapped
notice and that this recipe does not.

## Fleet lessons

- 📌 **§175 — suspect the SAMPLE's structure.** Pase 34's §171 said *"suspect the
  RECIPE before the licence."* The missing third option is the sample. Before
  declaring an inherited constant unreproducible, **classify the inputs**: a
  constant that fails on 3 files and holds on 2 of 7 is not broken, it is **scoped**.
- 📌 **§176 — a line-oriented anchor cannot see a wrapped field.** Any
  normaliser that strips "the copyright line" is wrong on every licence whose
  holder name is long enough to wrap, and long holder names are exactly the
  institutional ones (universities, research centres, agencies).
- 🔵 **Third industry, same defect class.** education-p1076's oracle found the
  title line worth **10 bytes** (`The MIT License (MIT)` vs `MIT License`); here it
  is worth **12** (`MIT License\n` present vs absent). The title line has now
  broken licence identity in **three** industries. Treat it as a known class, not
  a discovery.

## Files

- `reconciler.py` — stdlib only, `python3 -I`, 34 invariants. **Imports** the pase 34
  module via `importlib` instead of copying it, so a correction there propagates here.
- `constants.tsv` — per-repo raw bytes/hash, structural class, **both** the v1077 and
  v1078 grant columns, plus the MPL-2.0 and Apache-2.0 constants anchored this pass.

## Re-run it

```
python3 -I reconciler.py --self-test        # offline, 34 invariants
python3 -I reconciler.py path/to/LICENSE …  # classify + normalise real files
```

**Extend it, do not restart it.** The obvious next targets: a notice block separated
by no blank line at all, `SPDX-License-Identifier:` headers in place of a notice,
and the MPL-2.0 path (which converges here at **15,565 B / `a7fae6cb34ec`** but is
not yet invariant-covered).
