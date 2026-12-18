# `p1089-border-gate`

**pase 46 / `p1089`** — the mandated REESS thermal-propagation plane.

**Inherits `p1088-grant-gate` by import, does not fork it** (automotive debt 13, carried from
`education` `p1086`). `grant_probe_paths()`, `classify_grant()`, `symbol_forms()`, `plan()`,
`require_referent()`, `attest_every()`, `mint()`, `rarity_risk()` and `census_plan()` all stay in
force and are re-loaded from the previous pass's file at runtime; `inherited_module_loaded` asserts
that the import succeeded.

## What this pass adds

| Function | Law | Measured fact behind it |
|---|---|---|
| `evidence_form(j)` | `§221` — **the eighteenth gate type is the FORM OF THE EVIDENCE, set by the jurisdiction** | 🇺🇸 FMVSS 305a wants a *document*; 🌍 GTR 20 Ph. 2 accepts a *model*; 🇨🇳 GB 38031-2025 wants a *destroyed pack*; 🇮🇳 AIS-156 wants a *test plus a warning*. `JP` returns `None` — **not measured this pass, and the gate refuses to infer it from a neighbour** |
| `publishable_count()` | `§225` — **a count is only more measurable than a boolean where it is DECLARED** | `foxbms-2 LCO=231` → `adc.c`, `ftask.c`, `fstartup.c`, `sps.c` — not a chemistry anywhere. `cellpy NCA` → `DEPRECATIONS.md`, `local/notes.md`. **1 of 7 on-plane rows declares its coverage** |
| `magnitude_queries()` | `N405` — **the fourth channel axis: search the MAGNITUDE** | Every name query returned zero (`GB 38031` → 0 repos *and* 0 code files). `thermal_runaway_probability` → 12 hits, and inside one, `horizons_s=(30.0, 300.0, 1800.0)` |
| `exit_code_statement()` | `§224` — **an exit code read through a pipe is not an exit code** | This pass's own known-false control reported `rc=0` because `$?` was `head`'s. No pipe: `rc=128` known-false, `rc=0` ×8 live |

## The new corpus check, and the proof that it fires

`count_without_declaration` — any `*_covered: N` claim in the corpus not accompanied by `DECLARED`
or by an explicit `undeclared`. Three autotest variants: fires on a bare count, stays silent when
`DECLARED` is in the window, stays silent when the honest `undeclared` is in the row.

```
$ python3 -I border_gate.py --autotest
autotest: 18 assertions, 18 PASS, 0 FAIL
```

## 🔴🔴 The instrument was wrong in BOTH directions before it was right

Run 1 of `header_row_as_data` flagged **6** rows. **All six were the instrument**: in a *transposed*
table the data row legitimately begins with a field label (`| Licence | **Apache-2.0** … |`,
`| Platform | eclipse-edc/Connector | 429 |`). Run 2, after requiring ≥ 2 label cells **and** a
following separator, flagged **91** rows — **all 91 legitimate table headers**, because the condition
had been inverted. The defect being hunted is an **orphan header**: ≥ 2 label cells and the next line
is **not** a separator, which is exactly the failure that compiled an entity literally named
`nombre` in another industry.

**Across both runs: 97 flags, 97 from the instrument, 0 from the corpus.** 🔧 `education` `p1086`
debt 9 — *fix the instrument before the corpus* — paid twice inside one pass, and the 100 % split it
observed reproduced exactly.

Three controls now pin the check: an **orphan header fires**, a **legitimate header is silent**, a
**transposed data row is silent**.

```
$ python3 -I border_gate.py agents/top.md agents/trending.md repos/foundations.md \
      repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md
total_defectos = 0
```

## Scope and limits, declared

- `evidence_form()` holds **four** jurisdictions because four were measured. Japan and South Korea
  returned nothing through any channel this pass (`G1089-4`) and are therefore `None`, not `False`.
- Every regulatory string in `EVIDENCE_FORMS` is **secondary**: `unece.org`, `eur-lex.europa.eu` and
  `www.federalregister.gov` are all blocked by this session's network policy (`§228`, `G1089-3`).
- `publishable_count()` cannot tell a *declared* count that is **wrong** from one that is right. It
  only separates declared from inferred.
