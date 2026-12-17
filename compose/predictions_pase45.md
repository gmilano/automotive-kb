---
industry: automotive
region: Global
updated: 2026-12-17
---

# Sealed predictions — `pase 45` / `p1088`

**Sealed 2026-12-17, BEFORE the first WebSearch or `gh api` call of this pass** (discharges debt 3,
carried from `education` `p1085` through `automotive` `p1087`). Counters at seal time, read from
measurement and not from memory: trends `N401`→, recipes `P636`→, gaps `G1088-n`, layer `AR`,
pass ordinal **thirty-fifth**.

## 🔴🔴 The counter was wrong at seal time, in the direction the fleet's law does not cover

`education` `§246-6` ruled: *a shared counter is read from the shared field, not from the maximum of
the file you are holding.* Applied literally this pass, the shared field
(`globant-kb/rotation.json → noise_series_next`) read **`306`**. **It is wrong.**
`automotive/repos/trending.md` **already publishes `#306`–`#315`** — ten rows, written by `pase 44`
at **18:58 UTC today**, read one by one before this sentence was written (`auto`, `motor`, `placa`,
`carro`, `tesla`, `patente`, `dcas`, `lane`, `vehiculo`, `coche`). `pase 44` shipped its KB and
**never wrote the shared state back**: `rotation.json` was last touched at **17:57** by `education`
and still said `next: 9`, which is why **this pass was dispatched to automotive 34 minutes after
automotive was last processed**.

🔧 **The repaired law, sealed as `P1088-1` below:** the free point is
**`max(shared_field, local_max + 1)`** over **every** industry's file, because the two sources fail
in *opposite* directions and each catches the other's failure exactly:

- the **shared field** under-counts when a pass spends and dies before write-back (**this case**);
- the **local maximum** under-counts cross-industry spend (**`education` `§246-6`'s case**).

**This pass therefore takes `#316`–`#325`, not `#306`–`#315`.** The reservation was corrected before
any token was searched, and `rotation.json` was already advanced to `316` in commit `a12ceaa`.

## The plane

**UN R157 — Automated Lane Keeping Systems (ALKS)**, together with its in-service apparatus
(**DSSAD** — Data Storage System for Automated Driving — transition demand, and minimum risk
manoeuvre). Chosen on measured grounds: `R157` has **0** occurrences in `agents/top.md`,
`repos/foundations.md` and `intel/trends.md` and only **3** in `intel/market.md` — all three
incidental mentions of BMW/Mercedes type approvals, none of the instrument. It has never been a pass
plane. `compose/patterns.md:165` left DSSAD explicitly dangling from `pase 43` ("attached to the
ALKS regime rather than to R160"), so this plane closes a gap this KB declared itself.

**Why this plane and not the obvious neighbour:** `pase 44` took R171 (driver *assists*). R157 is
the adjacent instrument in the same WP.29 family where **the driver is removed from the control
loop**. That makes `pase 44`'s brand-new PARTY/MOMENT gate *falsifiable* rather than merely
repeatable: if the gate is a property of the duty, it must behave differently when the duty's
subject changes.

## Debt 4 — what class is NOT in the list?

Asked before sealing, because this question won `education` `p1085` and `automotive` `p1087`. My
candidate list was: OEM conformance tooling, scenario/simulation harnesses, aftermarket stacks,
DSSAD recorders. **Four classes were missing, and two of them I would not have searched for:**

1. 🥇🥇 **The map / ODD class.** ALKS is ODD-bound by construction (divided carriageway, no
   pedestrians or cyclists, a speed ceiling). The artefact that decides *whether the ODD holds* is a
   **geospatial** artefact — OpenDRIVE, Lanelet2, OSM — and that corpus shares **no vocabulary**
   with either the regulator's or the vehicle-dynamics corpus. Predicted to be where the real open
   supply is.
2. 🥇 **The insurer / liability-forensics class.** R157 moves liability to the manufacturer *for the
   period the system is engaged*. The commercially binding artefact is the one that reconstructs
   **who was driving at time T** — which is an insurance artefact. This KB has never once searched an
   **adjacent industry's** corpus for an automotive duty, and the fleet has eleven other KBs.
3. **The human-factors class** — driver-availability recognition and transition-demand timing, which
   lives in a computer-vision corpus (the `pase 44` DMS observation, one step further).
4. **The in-service monitoring / safety-case class** — R157 Annex 4's audit and the in-service
   reporting duty: a **process** artefact, not a software artefact.

## The predictions

Following `§242`: **seal shapes and orders, not figures.** `p1085` sealed one figure and that figure
was its only refutation; `p1087` sealed one figure deliberately. Exactly one figure is sealed here
and it is labelled as the bet.

Following `N396` / `require_referent()`: **a zero predicted against a referent I have not attested
is always confirmed and therefore worthless.** `P1088-5` is written as a conditional with its
attestation step stated, and **VOIDS rather than confirms** if the referent fails.

- **`P1088-1` (shape — the method bet, and the cheapest to test).** The `pase 44` write-back failure
  is **systemic, not a one-off**: comparing each industry's local noise maximum against the value
  recorded for it in `noise_series_by_industry`, **at least one industry besides `automotive`** will
  show a local maximum *above* its recorded value — i.e. another pass that shipped content and
  never wrote back. Falsifiable by reading twelve directories in `globant-kb`.
- **`P1088-2` (shape).** The duty-relevant open supply on this plane sits in the **map/ODD corpus**,
  not in anything naming `R157`: repositories implementing **OpenDRIVE / Lanelet2 / OSM lane
  topology** outnumber on-plane repositories naming the instrument, and are **better starred and
  better licensed**. Channel and vocabulary both point away from the regulator's word.
- **`P1088-3` (order).** Star counts run **inversely** to proximity to the duty — the **sixth**
  consecutive plane (`pase 41` `64,383→3,647→17→6`, then `42`, `43`, `44`).
- **`P1088-4` (shape — the gate).** The PARTY/MOMENT gate **survives** the removal of the driver, and
  a **second** property appears that R171 did not have: R157's duty does not end at type approval but
  continues through **in-service monitoring**, so the MOMENT becomes a **PERIOD**. Predicted
  seventeenth gate type: **PARTY / DURATION**. 🔴 Falsified if the in-service duty turns out to bind
  the same party at the same single moment.
- **`P1088-5` (zero, conditional and attestation-gated).** **Step 1, attestation:** establish from at
  least two concordant secondary sources that UN R157 specifies a **minimum risk manoeuvre** with a
  *numerically bounded* termination condition (a deceleration limit and/or a time bound) in a
  numbered clause. **Step 2, only if step 1 succeeds:** **no** open repository encodes that bound as
  a machine-checkable assertion. 🔴 **If step 1 fails, this prediction is VOID and is reported as
  void — not as confirmed.** (`primary` unreachable ⇒ attestation is secondary ⇒ labelled.)
- **`P1088-6` (region — a deliberate reversal of the fleet's standing law).** `pase 41`, `43` and
  `44` all found **APAC drafts rather than adopts**. On *this* plane I seal the **opposite**: APAC
  **adopted first and alone** — Japan type-approved the world's first R157 L3 system before any EU
  member state had one on the road. If confirmed, the fleet's regional law is **plane-dependent, not
  regional**, which is a correction to four passes. LATAM: **inherits rather than supplies**
  (`pase 40` stands as the counter-example, so this is not a safe bet).
- **`P1088-7` (noise — mechanism, not rate).** Tokens armed for this plane: **`alks`**, **`odd`**,
  **`mrm`**, **`dssad`**, **`handover`**, **`takeover`**. I seal the **mechanism**: `alks` fails as a
  **substring of common English** (`walks`, `talks`, `chalks`) — a class *worse* than `education`'s
  `grade` (collocation) and `automotive`'s `auto` (substring of domain words), because the host words
  belong to **no domain at all** and therefore **no domain stop-list can remove them**. `odd` is
  predicted to be the **worst token this KB has ever censused**, and `dssad` the cleanest.
- **`P1088-8` (the one figure, declared as the bet).** The on-plane population naming the instrument
  will be **smaller than `pase 44`'s** (which found its plane through WebSearch after `search/code`
  missed it), and specifically **fewer than 10 repositories** will name `R157` or `ALKS` in a way
  that survives a read. 🔴 Not imported from any other plane's floor (`§242`).

## Negative control, declared before use

One invented token is censused alongside the six real ones to prove the instrument can return a true
zero: **`zorplak`**. Taken from `pase 42`'s correction, which found two of three "invented" control
tokens were real words — so this one was checked for meaning in English, Spanish and Portuguese
before being written here, and is reported with its measured count whatever that count is.
