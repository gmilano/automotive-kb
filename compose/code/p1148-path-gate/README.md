# `p1148-path-gate` — the licence-path glob, and the disagreement rule

**Written and executed before the `pase 51` commit.** It is the previous pass's audit plus two new
gates, and the new ones exist because this pass measured a defect in the KB's own instrument.

## What was measured (`§608`)

`pase 49` established that the licence **adjudicator** was the weak link (a licence file's body names
its neighbours, so adjudicate by the **title line**) and adopted a byte-read from
`raw.githubusercontent.com` over six conventional paths. **`pase 51` found the next link down: the path
ENUMERATION.**

| Repository | `gh api search/repositories` | 6-path byte-read | Truth |
| --- | --- | --- | --- |
| `Beldugan/car2026-constanta-rde` | MIT | "no licence" | **MIT at `LICENSE-CODE.txt`** (1,084 B, `ca016f5be5b7`) — 15th path |
| `cedricp/ddt4all` | GPL-3.0 | "no licence" | **GPL-3.0 at `license.txt`** (35,147 B, `8ceb4b9ee5ad`) — lowercase *with* extension |
| `uholeschak/ediabaslib` | GPL-3.0 | "no licence" | **GPL-3.0 at `license.md`** (34,627 B, `f2f55d3c6f0c`) — found by THIS GATE after 16 hand-chosen paths failed |

**14 repositories probed · 3 disagreements (21.4 %) · 3 of 3 were real grants · 0 false API claims.** The errors run the same
direction as every licence error recorded in this KB since `§592.1`: **toward discarding a usable asset.**

## What happened when it ran (the pass's own evidence)

Gate 8 was executed **before** the commit, over the **26** GitHub slugs this pass added, and reported
**zero** API/file disagreements — including for the two repositories that had disagreed under the
six-path read, and including **`uholeschak/ediabaslib`, which the prose had already been written up as
"unresolved after 16 paths."** The gate found it at `license.md` (34,627 B, `f2f55d3c6f0c`, GPL-3.0) and
`intel/market.md`, `intel/trends.md`, `agents/top.md`, `compose/patterns.md` and this file were corrected
**because the gate contradicted the prose**. 📌 **A hand-built path list fails the same way twice; that is
the whole argument for the glob, and it was measured rather than argued.**

## The two rules this encodes

1. **Enumerate wide, not narrow.** `LICENSE*`, `licence*`, `COPYING*`, `*-LICENSE*` in both cases and
   with every extension. A repository that splits its grants (`LICENSE-CODE.txt` for code, CC BY for
   data) is a `P657` two-grant row, and the second grant is exactly the one a short list drops.
2. **A disagreement is a signal, not a contest.** When the API names a licence and the file read finds
   none, *probe harder*; when the file read finds one and the API says `NONE`, *trust the file*. Neither
   channel wins by default. **Gate 8 prints every disagreement and the pass must declare it.**

## Gates

1. frontmatter (3 keys, closed region vocabulary, today's date) · 2. final newline · 3. header-as-data
detector · 4. four regional splices inside the **live** `Opportunities by region` block · 5. the
`N`-identifier banner equals the measured count · 6. **append-only files really prepend** (the dates must
descend — a direct test of the one convention that is destroyed silently) · 7. liveness of every added
slug by `git ls-remote` plus an invented control · 8. **the licence-path glob and the disagreement
rule** · 9. the sealed envelope is byte-identical to its out-of-repo copy.

## Run

```bash
bash compose/code/p1148-path-gate/auditoria.sh /home/user/automotive-kb
```

Exit 0 = green. Gate 4 reports `G1147-10` (two `Opportunities by region` headings, inherited) as a
warning and asserts the weaker checkable property instead; merging ~2,100 lines of regional content is
destructive and remains a decision for the repository's owner, not for an unattended pass.
