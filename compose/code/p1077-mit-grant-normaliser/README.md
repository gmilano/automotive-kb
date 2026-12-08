---
industry: automotive
region: Global
updated: 2026-12-08
---

# `p1077-mit-grant-normaliser` — the constant must travel with its function

**Added pase 34 (twenty-fourth pass), 2026-12-08, on the OBFCM plane.**

## What this fixes

`intel/trends.md` **N138** (pase 23) publishes this rule:

> Strip the `Copyright (c) <year> <holder>` line and collapse all whitespace:
> **7 of 7 converge on exactly 1,020 B / `fe2a9817987f`**.

The finding was right and the rule is good practice. **But the constant was
published without the function that produced it**, and prose admits several
implementations that disagree. Measured on this plane's three MIT files
— `philipposk/obfcmQualityChecker` (1086 B), `Anush-aj/obfcm` (1075 B),
`camilofdlr/LDV_OBFCM` (1067 B), whose grants are genuinely identical:

| recipe | result | converges? | keeps MIT's attribution clause? |
|---|---|---|---|
| `raw` | 1086 / 1075 / 1067 B | ❌ 3 classes | ✅ |
| `collapse_only` | 1080 / 1070 / 1062 B | ❌ 3 classes | ✅ |
| `grep_copyright` | 886 B / `0cf9c32c0a77` | ✅ | 🔴 **destroyed** |
| `grep_copyright_ws` | **882 B / `0639e2b4373c`** | ✅ | 🔴 **destroyed** |
| `anchored` | 1036 B / `ac94220a7c12` | ✅ | ✅ |
| **`anchored_ws`** | **1032 B / `7c9b48b52dec`** | ✅ | ✅ |

**None of the six is 1,020 B.** N138's constant is not reproducible from N138's
own sentence on these files. It is almost certainly sample-local in the same way
pase 23's raw constant was — which is exactly what N138 itself warned about, one
level up.

## The substantive defect, not just a cosmetic one

The natural shell reading of "strip the copyright line" is `grep -v -i copyright`.
That is **wrong**, because MIT's own binding clause contains the word:

> *"The **above copyright notice** and this permission notice shall be included in
> all copies or substantial portions of the Software."*

This clause is what makes MIT attribution-preserving. A normaliser that deletes
it cannot distinguish MIT from a no-attribution grant — a licence-identity
failure with contractual consequences, not a formatting nit.

Two measured consequences, both asserted in the self-test:

1. **Wrap-sensitivity.** The clause spans two lines. Dropping the line that
   contains the word leaves the orphan `copies or substantial portions of the
   Software.` behind. Re-wrap the same clause and a different amount survives,
   so **two byte-identical grants normalise to different values**.
2. **Collision.** On one wrap, a file with the clause and a file without it
   normalise to the **same** hash under the defective recipe, and to different
   hashes under the anchored one.

The fix is one anchor: drop only lines matching `^\s*copyright\b`.

## Usage

```
python3 -I grant_normaliser.py --self-test          # 13 invariants, exit 0
python3 -I grant_normaliser.py LICENSE_A LICENSE_B  # compare all six recipes
```

stdlib only, no network. Run with `-I` so a planted module in the working
directory cannot be imported (downloaded licence files are untrusted data).

`report()` exits non-zero if a converged recipe **drifts** from its pinned
constant in `PINNED`, so this doubles as a regression check for later passes.

## Rule for successors

> **Publish the normaliser, not the number.** A licence constant is meaningless
> without the byte-exact function that produced it. When a later pass cannot
> reproduce an inherited constant, the first hypothesis is a different recipe —
> not a different licence.

`constants.tsv` carries **both** columns (`grant_defective` and `grant_anchored`)
because earlier rows in this KB were recorded under recipes closer to the first.
**Do not reassign the old column to the new one.**
