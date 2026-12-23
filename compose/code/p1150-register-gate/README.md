# `p1150-register-gate` — pre-commit structural audit (pase 53)

Run: `./auditoria.sh <BASE>` — **`BASE` is a parameter**, never hardcoded. Default `.`.
Exit 0 = VERDE only. **Idempotent**: verified over three consecutive runs this pass (relative BASE
twice, absolute BASE once), identical verdict each time — **VERDE 41 · ROJO 0**.

## What it asserts

1. The eight canonical files exist and carry frontmatter whose `---` delimiters sit on lines **1 and
   5**, with line 6 blank. *(MEASURED against the files, not assumed — the first version of this gate
   asserted 1 and 4 and produced eight false reds.)*
2. `region:` is one of the five values of the fleet's **closed vocabulary**.
3. `industry: automotive`.
4. All four of this pass's regional entries sit in the **first (live)** `## Opportunities by region`
   block, and none in the second. ⚠️ **The duplicate heading is INHERITED (`§604`) and is NOT repaired
   here**: the second block holds ~2,400 lines of per-plane regional content, and deleting or merging
   it is destructive and irreversible with no human watching. The gate asserts the weaker property it
   can actually check.
5. All four region `###` headings are present in the live block.
6. The `N`, `P`, `§` and noise `#` series are at their expected post-pass maxima.
7. **No header row or example row has compiled as data.** The gate walks the table STRUCTURE: after a
   separator row, everything up to the next blank line is BODY, and nothing in the body can be a
   header. A header-shaped *first cell* is **not** evidence of a header row — `§604` measured five
   such candidates and all five were legitimate key-value tables.
8. Every `github.com` URL in the corpus is well formed `owner/repo`.

## Controls — the gate and its controls share one implementation

`education`'s pase 110 established that a gate whose controls exercise a *different* implementation
controls nothing. Here gate 7 and all four of its controls run the **same** `hdr.awk`:

- **1 positive**: a header row planted in the table body → **must** flag.
- **3 negatives**: a legitimate header row; a data row whose value is `MIT`; a data row whose value is
  the filename `LICENSE` → **must not** flag.

## 🔴 The instrument finding this gate produced (`N486`)

With `set -o pipefail`, `producer | grep -q PATTERN` exits **non-zero when the pattern IS found**:
`grep -q` stops reading at the first match, the producer dies of `SIGPIPE`, and `pipefail` propagates
it. **Four gates reported their assertions as failed precisely because they held.**
**Remedy, applied: count with `grep -c` and test the number; never `grep -q` downstream of a producer
in a `pipefail` shell.**

🔵 **Twelve of twelve reds on first run were the gate's own defects, inspected before the gate was
changed. A RED is not self-evidently a data defect.**
