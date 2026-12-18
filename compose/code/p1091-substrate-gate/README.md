# `p1091` substrate-gate

Inherits `p1090`'s gate **unchanged** (C1 placeholder rows, C2/C3 frontmatter + closed region
vocabulary, C4 percentage granularity, C5 template addresses, C7 boolean-for-a-count) and adds **one**
new check.

## C8 — a licence verdict published without provenance (INFO, never a DEFECT)

This KB's oldest law is *read the blob, not the badge*. `pase 48` found its sharpest case:
`farzadnadiri/DriverStateNet` carries a **1,402 B** licence file whose MIT grant, conditions and warranty
are **all three canonical**, followed by an appendix naming what the grant does **not** cover — and
GitHub's API labels the repository **`NOASSERTION`**. The badge reports "unknown" about a file that is
*more* explicit than a bare MIT.

C8 therefore counts table rows that **assert a licence while carrying neither a byte count nor a 12-hex
digest**, i.e. rows whose verdict cannot be re-checked from the row alone. It is a **measurement of this
corpus's own notation**, not a defect, so it is reported as `INFO`: for 47 passes provenance was recorded
at **file scope** (each file's banner states the sweep date and the number of LICENSE files byte-read)
rather than at **row scope**. 945 fires is the size of that scope mismatch, not a count of errors.

## Instrument corrected before the corpus — three faults, all found by its own first runs

| Run | Fires | Fault found | Fix |
|---|---|---|---|
| 1 | **1,116** | `372 b (short form)` — a byte count written with a lowercase `b` | `BYTES_NEAR` accepts `[Bb]` |
| 2 | **1,068** | a tier summary (`2 × MIT, 1 × none`) counts licences, it does not assert one; and a prose row (*"DVSA publishing its national system as MIT"*) names no repository | `MULTIPLIER` and `SLUG` guards |
| 3 | **945** | — | final |

A separate C4 fault surfaced the same way: `of those 10` and `of the 10` are denominators, and the first
version missed them, reporting this pass's own *"10 of those 10 are MIT — 100 %"* as unprovenanced.
**171 of the 1,116 first-run fires (15.3 %) were the instrument's own.** 📌 That is the first time in three
passes the apportionment was **not** 100 % instrument — `pase 46` and `pase 47` both reported 100 % — and
the reason is worth recording: those checks asked for something the corpus already carried in a different
notation, while C8 asks for something the corpus never promised to carry at all.

## Run

```
python3 -I gate.p1091.py --root <corpus>     # measure
python3 -I gate.p1091.py --autotest          # 23 controls, 10 FIRE / 13 SILENT
```

Autotest includes **six** variants of C8 (fires on a verdict with no provenance; silent on bytes, on a
digest, on a lowercase-`b` byte count, on a tier summary, and on a prose row with no repository slug) and
asserts the corpus is non-empty before measuring anything.
