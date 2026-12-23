# `p1149-scalar-gate` — pase 52 pre-commit audit gate (automotive KB)

Run from the repo root, **before** committing:

```bash
bash compose/code/p1149-scalar-gate/auditoria.sh
```

**Result on the commit it gated: 24 passed, 0 failed.**

## Why it is named after a scalar

`52-L1`, this pass's law, is that **open supply tracks whatever a duty states as a measurable
scalar**. On the indirect-vision plane the four regional instruments regulate four different kinds
of object — a deadline (FMVSS 111: 2.0 s), an equivalence (UN R46: field of vision ≥ the mirror
replaced), a device class (GB 15084-2022: Classes I–VI) and a technology-neutral function
(CONTRAN 759/2018) — and **only the scalar drew a single on-function repository**, across eleven
query shapes in five languages.

## The gates

| Gate | Checks | Control |
| --- | --- | --- |
| `C1` | frontmatter in all 8 files: fences, `industry`, `region` in the **closed five-value vocabulary**, `updated: 2026-12-23` | `C1b` plants `region: Latam` and **must reject it** |
| `C2` | no table row whose cells are **all** generic placeholders (the `\| Nombre \| Repo \| Licencia \|` defect that has reached several industries' KBs as a literal entity) | `C2b` plants that exact row and **must catch it**; `C2c` feeds a legitimate key/value row and **must stay silent** |
| `C3` | all 13 tabled slugs live on **two independent channels** (`git ls-remote … HEAD` **and** `search/repositories?q=repo:`) | `C3b` probes `gmilano/repo-inventado-control-52` and **must fail both** |
| `C4` / `C4b` | the `intel/trends.md` banner count equals the file's own counting rule, run against the file as written; `N465`–`N474` all present | — (arithmetic is self-checking) |
| `C5` / `C5b` | the two append-only files still hold the **pase 51** section, and the pase 52 section sits **above** it | — |
| `C6` | every licence row **in this pass** carries a grant phrase, a digest, or an explicit statement of absence — **never a bare licence name** | `C6b` plants a bare-`MIT` row with a URL and **must catch it**; `C6c` and `C6d` must stay silent on a probe row and an anchored row |
| `C7` | `G1147-10` is still **declared**: `intel/market.md` still carries **two** `## Opportunities by region` headings, because merging ~2,100 lines is not an unattended pass's call | — |
| `C8` | exactly one pase-52 subsection per region, for all four regions | — |
| `C9` | `compose/predictions_pase52.md` still digests to the value sealed **before the first search** | `C9b` appends one byte and **must change the digest** |
| `C10` | informational count of bare `CMS` in prose (the acronym collides three ways — see `N472`) | not gated |

## 🔴 The finding about this gate, and it is the reason the file is worth keeping

**`C6` failed twice on its own first runs, and both failures were in the gate, not in the KB.**

1. **Wrong population.** The first version counted every licence row in **42 passes of history** —
   1,104 rows — and reported `58/1104`. The gate's subject is *this pass's* rows. Fixed by
   extracting the pase-52 section before counting.
2. **Wrong predicate.** The second version then flagged four rows of `§620`'s **evidence table**
   (`| grep -o 'MIT' | 4 | …`), which mention `MIT` without claiming anything about any
   repository. Fixed by requiring a `github.com/` URL before a row counts as a licence claim —
   which **does not weaken the gate**, because `C6b`'s planted bad row carries a URL and is still
   caught.

📌 `pase 51` shipped a gate that was green because it could not fail, and `education`'s `pase 109`
found `C10` passing on an empty regex alternative that matched everything. **This pass's `C6`
failed loudly instead, twice, and each failure named a real scope error.** A gate that has never
gone red has not been tested; the only thing that distinguishes the two is a **positive control**,
which is why every gate here that can pass silently has one.

## Standing caveats this gate does **not** cover

- ⛔ **No primary normative source was readable** — `unece.org`, `eur-lex.europa.eu`, `nhtsa.gov`,
  `govinfo.gov` and `iso.org` all return `connect_rejected` **HTTP 403**. Every regulatory figure
  is from a search summary with its instrument named (`G1149-1`).
- ⛔ **Gitee not censused** (6th consecutive pass): the APAC zero is a GitHub zero, not a world zero.
- ⛔ **Third-party code was not executed.** Licence bytes and READMEs were read; nothing was run.
