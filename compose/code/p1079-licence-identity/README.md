---
industry: automotive
region: Global
updated: 2026-12-09
---

# `p1079-licence-identity` — identity is the NORMATIVE text, and the discriminator is never the name

**Added automotive pase 36 (twenty-sixth pass), 2026-12-09, on the mandated eCall plane.**

`python3 -I licence_identity.py --self-test` → **39 invariants, exit 0**, no network.
`python3 -I licence_identity.py FILE…` → classifies local licence files.

Validated against **13 real licence files** fetched this pass (see `constants.tsv`),
spanning **7 families**: Apache-2.0 (both appendix variants), GPL-2.0, GPL-3.0,
AGPL-3.0, MIT, PolyForm Noncommercial 1.0.0, Business Source License 1.1.

## Why it exists

| # | defect | the file that proved it |
|---|---|---|
| 1 | **Size is not an identity, even inside one family.** | Two authentic Apache-2.0 files, **both exactly 11,357 B, different sha256**. 4 bytes differ, on 2 lines, both inside the non-normative appendix. |
| 2 | **The MIT grant paragraph does not make a file MIT.** | `NhanLa13688/eCall`: canonical MIT grant + canonical MIT warranty, conditions sentence **deleted** and replaced with a **"No evil use"** field-of-use clause. |
| 3 | **Family names appear in sibling licences, and case varies.** | GPL-2.0 titles its §13 *"Use with the GNU Affero General Public License"*, so `grep Affero` finds GPL. And the canonical header is **CAPS**, so a lowercase probe returns **0** on a real GPL-2.0 file. |
| 4 | **`NOASSERTION` is not a licence state.** | One plane, one pass, four NOASSERTION files: **PolyForm Noncommercial** (forbidden), **counterfeit MIT** (not open source), **BUSL-1.1** (source-available, on a clock), **GPL-2.0** (ordinary copyleft). |

## What it does

- **Apache-2.0** → strips the `APPENDIX: How to apply…` section and reports the
  **appendix-invariant** identity, **10,174 B / `69849221bfb9`**. Both 11,357-byte
  variants resolve to that one identity, and it names which variant the file is.
- **MIT** → requires the **conditions sentence**, not the grant. Grant present +
  conditions absent ⇒ `MIT-LOOKALIKE`, and if a field-of-use or non-commercial
  marker is present ⇒ `FORBIDDEN`.
- **GPL / AGPL / LGPL** → case-insensitive, by **differential clause**:
  `Remote Network Interaction` ⇒ AGPL-3.0 (trigger: **serving**);
  otherwise the version line ⇒ GPL-2.0 / GPL-3.0 (trigger: **distributing**).
- **Non-OSI families the API hides under NOASSERTION** → PolyForm, BUSL, SSPL,
  Elastic, Commons Clause, each with a usability verdict rather than a label.
- Reports deviations from canonical (prepended bytes above a 100 B floor, missing
  appendix) **without claiming they explain the matcher's verdict** — see below.

## What it deliberately does NOT claim

**It does not explain *why* GitHub reports NOASSERTION.** The tempting story — "a
bespoke preamble defeats the matcher" — was **measured and refuted**:

- `dec112/ng112-js` carries **1,900 B** of prepended text and is **still reported AGPL-3.0**.
- `dec112/viewer` and `nemergent/NG112LIS` both **lack** the "How to Apply These
  Terms" appendix and are **still reported GPL-3.0**.
- `kamailio/kamailio` has **both** defects at once (1,283 B prepended **and**
  3,637 B shorter than the `git/git` reference copy) and is the one reported
  NOASSERTION.

Which factor is decisive is **UNMEASURED**. The tool prints both deviations and
asserts neither. A first draft of this README asserted the preamble mechanism; the
`ng112-js` measurement killed it.

## Known limits, stated

- **One licence per file.** A file carrying two licences is classified by the first
  family matched. This is the same limit `technology-pase32` documented, still open.
- **`usability` is an engineering triage label, not legal advice.** `COPYLEFT-ON-SERVE`
  vs `COPYLEFT-ON-DISTRIBUTE` is the `sidecar` vs `fork` question from education §174;
  it still needs counsel before it reaches a SOW.
- **Apache appendix detection is anchored on the English string.** A translated
  Apache-2.0 would fall through to the whole-file path. Education's EUPL finding
  (≥4 canonical byte sequences for one licence, all authentic in law) says that
  case exists; it is **not** covered here.
- **`MIT-LOOKALIKE/REVIEW`** (grant present, conditions substituted, no field-of-use
  marker) is a genuine "a human must read this" verdict, not a classification.

## Relationship to the earlier executables

Complementary, not a replacement:

- `p1077-mit-grant-normaliser` (pase 34) — the `anchored_ws` MIT grant recipe.
- `p1078-mit-grant-reconciler` (pase 35) — reconciles the MIT constant across
  structural classes. **Run on this plane's MIT-lookalike it returns 1,225 B
  instead of 1,020 B and says `DID NOT CONVERGE`** — which is the *only* signal it
  gives, because it has no family gate and will happily normalise an Apache or
  PolyForm file as if it were MIT. `p1079` adds the family gate it lacks.
