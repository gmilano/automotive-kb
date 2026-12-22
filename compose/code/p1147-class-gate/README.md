# `p1147-class-gate` — pase 50 pre-commit hygiene audit

**Run before the commit, not after.** `bash compose/code/p1147-class-gate/auditoria.sh .`

## What it gates

| # | Gate | Why it exists |
| --- | --- | --- |
| 1 | Frontmatter: `industry`, `region` in the **closed** 5-value vocabulary, `updated` | A region variant becomes its own bucket and the filter stops working |
| 2 | Trailing newline on every touched file | — |
| 3 | **Header-as-data detector** | The fleet prompt's standing failure: a `\| Name \| Repo \| License \|` row compiled as an entity |
| 4 | **One** `## Opportunities by region`, and pase-50 entries inside the **live** block | Found the inherited duplicate — see `§604`, `G1147-10` |
| 5 | `N`-identifier count matches the banner, by the file's own stated rule | Twelve recorded recount drifts |
| 6 | **Liveness of every added `github.com` slug via `git ls-remote`**, plus an **invented control** | See below |
| 7 | Sealed envelope byte-identical to its out-of-repo copy | The envelope must not be edited after sealing |
| 8 | No template placeholder leaked into the KB itself | `N446` |

## The instrument note that matters

🔴 **`curl -sI https://github.com/...` is BLIND in this session.** It returned **HTTP 403 for all 11 real
names probed *and* for the invented control `gmilano/repo-inventado-control-p1147`. A check that answers
identically for a real name and a fabricated one is not a check.** Gate 6 therefore uses
`git ls-remote`, which discriminated **16/16 live, control dead**, and it **re-probes the invented
control every run** — if that control ever resolves, the instrument has stopped discriminating and the
gate fails loudly instead of passing quietly.

`gh api repos/{owner}/{repo}` is refused to this session (repository scope), so default branches come
from `git ls-remote --symref` and metadata from `gh api search/repositories`. Licences are byte-read
from `raw.githubusercontent.com` and adjudicated by the file's **TITLE LINE** (`P656`, pase 49), with
`P662`'s template test layered on top (`N446`).

## Known non-failures, resolved by inspection this pass

- **Gate 3 reports 5 candidates; all 5 are FALSE POSITIVES**, verified in bytes. They are **row LABELS
  in key-value tables** (`| Licence | … |`, `| Agent | … |`, `| Language | … |`) — the first cell is a
  field name, not a header. **A header-shaped first cell is not evidence of a header row.**
- **Gate 4 reports the inherited duplicate heading.** Declared, not fixed: merging ~2,100 lines of
  regional content is destructive. The gate asserts placement in the live block instead.

**Nothing in this directory was executed against third-party code.** No repository on this plane was
cloned or run — 32nd consecutive pass (`G1147-6`). Licence files and READMEs were fetched and read;
reading data is not executing code, and the difference is stated rather than assumed.
