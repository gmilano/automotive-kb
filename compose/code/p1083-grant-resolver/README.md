# `p1083-grant-resolver` — resolve a grant from the bytes, not from `license.spdx_id`

Recipe **`P608`** in `../../patterns.md`. Stdlib only, no network at run time.

```
python3 -I grant_resolver.py        # 11 repositories, verdict + reason each
python3 -I grant_resolver_test.py   # PASS=32 FAIL=0, incl. 9 mutation controls
```

## Why it exists

Measured on 2026-12-12 (pase 40), on the brake-particle plane, in the **two
repositories that carry brake-wear emission factors**:

| repo | `license.spdx_id` | what the bytes say | studio consequence |
|---|---|---|---|
| `atmoschem/vein` | `NOASSERTION` | MIT, split across `LICENSE` (62 B stanza) + `DESCRIPTION` | a **usable** artefact silently dropped |
| `USEPA/EPA_MOVES_Model` | `NOASSERTION` | "the GPL", **no version**, 183 B | **unusable**, and the API never says why |

One field, two opposite truths. The resolver separates them into four kinds
(`AUTHENTIC_FULL_TEXT`, `CRAN_SPLIT_GRANT`, `UNVERSIONED_REFERENCE`,
`INCOMPLETE_GRANT`, plus `NO_LICENCE_FILE`) and reports **why**, so the
`UNVERSIONED_REFERENCE` row reaches a human instead of a filter.

The CRAN result generalises beyond this plane: **5 of 5** R packages tested read
`NOASSERTION` while being genuinely MIT, `tidyverse/ggplot2` (7,034★) among them.

## Two bands, and they do not overlap

- **MIT full-text grant: 1,048–1,184 B** — held for a 14th consecutive fleet industry.
- **CRAN copyright stanza: 43–62 B measured** (`dplyr` 43, `testthat` 46, `ggplot2` 57,
  `eixport` 62, `vein` 62). A file this small is **not a short MIT** — it is not a grant at all.

## Guards worth keeping

- `mutate()` **asserts the mutation landed** before the verdict is read. A mutation
  that does not apply is indistinguishable from a resolver that ignores it.
- `M6` proves a version in a *URL* (`gpl-3.0.html`) is not a version in the *grant*.
- `M7` proves the band is **evidence, not the test**: an out-of-band real grant is
  still `AUTHENTIC`, and the reason string says `OUTSIDE`.
