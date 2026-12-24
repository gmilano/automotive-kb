# `p1153-dependency-gate` — pase 56 / automotive

## What it adjudicates

For a list of GitHub slugs it emits, per repository: **liveness**, the **resolved
default branch**, the **declared grant read from operative licence text**, the
**licence size in bytes**, any **copyleft-bearing dependency** found in a
manifest, and a **verdict that names the conflict between the two**.

```
python3 -I dependency_gate.py                 # reads slugs.txt
python3 -I dependency_gate.py owner/repo ...  # explicit slugs
python3 -I dependency_gate_test.py            # 10 assertions
```

## Why it exists

`p1088-grant-gate` adjudicates a LICENSE file's operative text. It is correct and
it is **not enough**: a correct reading of a correct MIT LICENSE still reports
**MIT** for a repository whose entire runtime is **AGPL-3.0**.

On the seat-belt-reminder plane that is not hypothetical. **Four of the plane's
vision repositories declare MIT — canonical template, 1 067–1 070 B — and import
`ultralytics`, which is AGPL-3.0 at 34 523 B.** The declared grant is on the
wrapper; the obligation is on the model. Every licence field in this fleet's
toolchain reports those four as permissive.

## The bug this gate had, and the law it produced

The first run reported `ultralytics/ultralytics` as **GPL-3.0**. It is
**AGPL-3.0** — header verbatim `GNU AFFERO GENERAL PUBLIC LICENSE / Version 3,
19 November 2007`, 34 523 B, `sha256-12 0d96a4ff68ad`.

Cause: **AGPL-3.0's phrase set is a SUPERSET of GPL-3.0's.** The AGPL-3.0 text
contains the bare phrase `GNU General Public License` **5 times** (preamble plus
the §13 interoperability clause) alongside `GNU Affero General Public License`
**10 times**. Any adjudicator that tests GPL before AGPL therefore reports AGPL
code as GPL — and that error runs toward the **more permissive** answer, which is
the dangerous direction.

Two defences, both required and both tested:

1. `AGPL-3.0` is tested **first**.
2. The GPL signatures carry an explicit **exclusion** on `affero`.

Re-running after the fix changed **exactly 1 row of 19** — and it was the
dependency that the other four findings stand on.

## Rules it will not break

| Rule | Why |
|---|---|
| Liveness is `git ls-remote` **only** | `curl -sI` is a **constant function** through this proxy — byte-identical output for `commaai/openpilot` and an invented slug (`education` `111-L1`, replicated here) |
| Default branch is **resolved**, never guessed | `COVESA/vehicle_signal_specification` is `master`; `tahir48/...` is `development`. Guessing `main` 404s on both |
| Grant from **operative text**, never the token | `education` `110-L1` (`grep MIT`) and `110-A2` (`grep -w MIT`) |
| Absent LICENSE ⇒ `UNRESOLVED` | never "permissive by omission" |
| Dependency copyleft reported **separately** | the gate never overwrites the declared grant with it; it emits both and names the conflict |
| Dependency match is **token-bounded** | `myultralytics` and `ultralyticsfork` must not trip it (asserted) |

## Test fixtures

- `fixtures/agpl3_ultralytics.txt` — the real 34 523 B AGPL-3.0 text. The test
  **asserts the byte count** and **asserts the bare GPL phrase is present**, so
  the regression cannot be silently defeated by a fixture swap.
- An MIT grant that **does not contain the token `MIT`** (asserted absent).
- A 32-byte verse that must return `UNRESOLVED`.

## Result on this pass's slug list

19 slugs: **18 live, 1 dead and the dead one is the intended control.**
Verdicts: `CLEAN` 9 · `GRANT_ON_WRONG_ARTEFACT` 4 · `UNRESOLVED` 4 ·
`CONSISTENT_COPYLEFT` 1 · `DEAD` 1.

## Declared limits

- It reads **declared manifests only**. A vendored model, a `pip install` inside
  a README, or a notebook `!pip` line is **not** seen. The four hits are a
  **floor, not a census**.
- `AGPL_DEPS` is a hand-list of three packages. It is not a dependency resolver
  and does not walk transitive dependencies.
- It says nothing about whether AGPL-3.0 §13 is actually **triggered** — that
  depends on network interaction, which is a deployment question, not a file
  question.
