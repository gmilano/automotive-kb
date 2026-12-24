# `p1152-publication-gate` — pase 55

Enforces in code the three rules the standing brief states most emphatically.

## The rules

1. **No header or example row may survive as data.** The brief records that a row reading
   `| Nombre | Repo | Licencia |` has been compiled into a KB entity literally named `nombre`
   **more than once, across several industries**. This gate fails the pass if any table *body* row
   consists entirely of template words (EN + ES vocabulary).
2. **Every table row claiming a repo carries a real `github.com/<owner>/<name>` URL.** The gate
   extracts every slug it finds to `slugs.txt` so they can be probed with `git ls-remote`.
3. **`region:` frontmatter is one of the closed five** — `North America`, `EMEA`, `APAC`, `LATAM`,
   `Global`. Near-misses the brief calls out by name (`Latam`, `Europe`, `Brazil`) are rejected.

## Run

```
python3 -I publication_gate.py .        # exit 1 on any problem
python3 -I publication_gate_test.py     # 13 assertions
```

## Result at pase 55

```
table body rows scanned : 4507
distinct github slugs   : 1183
problems                : 0
```

All **12** slugs new to this pass probed with `git ls-remote`: **12 live (`rc=0`), 0 dead.**
The **4** deliberately-guessed `OpenRadioss` slugs all return `rc=128` — published only as controls.

## Design note: why it distinguishes header from body

The gate only inspects rows **after** a markdown separator row (`| --- | --- |`). A header row using
the words `Agent`, `Repo`, `Licence` is legitimate; a *body* row using them is a published template.
Assertions 3–5 pin that distinction with a real data row whose header uses the very same words.

## Known limit, declared

`curl -sI` is **not** used anywhere in this instrument. It is a **constant function** from this
session — byte-identical output for `torvalds/linux` and for a repo that cannot exist — as
`education`'s `111-L1` measured and this pass reproduced on the same control pair. Liveness is
`git ls-remote` only.
