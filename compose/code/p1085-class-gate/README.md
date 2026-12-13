---
industry: automotive
region: Global
updated: 2026-12-13
---

# `p1085-class-gate` — the ego-class gate, the second wrap, and the control that was wrong

**Added pase 42 (thirty-second pass), 2026-12-13, on the mandated heavy-vehicle
vulnerable-road-user detection plane (UN R159 MOIS · UN R158 reversing · UN R151 BSIS).**

```
python3 -I test_p1085.py      # 35 assertions, offline, exit 0
```

stdlib only, no network, fixtures are byte-copies read 2026-12-13. Run with `-I` so a planted
module in the working directory cannot be imported — downloaded licence files are untrusted data.

## Three modules, three findings

### 1. `grant_norm.py` — `p1077`'s anchor fixes a wrapped CLAUSE, not a wrapped HOLDER

🟢 **The constant reproduces, and so does its byte size.** `p1077` publishes the MIT operative
grant as **1,032 B / `7c9b48b52dec`** via `anchored_ws` (drop lines matching `^\s*copyright\b`,
collapse whitespace). Executed here before citing it, as `pase 41` requires: **3 of 3** MIT files
with three distinct raw sizes (1,060 / 1,068 / 1,071 B) give **exactly 1,032 B / `7c9b48b52dec`**.
It also reproduces **across KBs** — `education` `p1083` publishes the same hash from a different
recipe, and the two recipes agree whenever the holder occupies one line. **Unlike the Apache
constant, which `pase 41` found wrong by a uniform +3 B, this one holds.**

🔴 **The residual defect.** `p1077` catalogued wrap-sensitivity for MIT's *attribution clause*
and fixed it with the `^\s*copyright\b` anchor. **The holder's NAME can wrap too, and then the
continuation line begins with a city.** `carla-simulator/carla` (14,806★, MIT):

```
Copyright (c) 2017 Computer Vision Center (CVC) at the Universitat Autonoma de
Barcelona (UAB).
```

`anchored_ws` → **1,049 B / `1353ed3fa3ae`**, a residual of **exactly 17 B** = `"Barcelona (UAB). "`,
while the grant text is word-for-word identical to the three that converge. `para_ws` (strip the
notice **paragraph**, to the first blank line) → `7c9b48b52dec`, **5 of 5**.

📌 **Same defect class, second instance. The notice is a PARAGRAPH, not a line.**
📌 **The failure direction is the dangerous one: a FALSE NEGATIVE.** It reports a usable
permissive licence as an unrecognised identity, so a studio discards a dependency it was
entitled to use — here a 14,806★ MIT one.

### 2. `class_gate.py` — three ego classes, and the top of the heavy-vehicle tier is a video game

`education` `p1083` established that a census must separate the **EXERCISE** from the **PRODUCT**
or it measures classrooms instead of markets, and nominated the automotive equivalent by name
("the final-year CAN-bus simulator or toy ADAS project"). **It reproduced.** This plane needed a
third class the fleet has not had to name: the **SIMULATED EGO**. The most-starred open artefact
that drives a truck (`Lyric0620/ETSAuto`, 184★, MIT) drives it inside **Euro Truck Simulator 2**.

`class_ratio()` returns a **string**, never a float, when the denominator is zero: a ratio against
zero is an **absence**, and `inf` has been read downstream as a measurement. This is `p1083`'s
unit-discipline rule applied to a quotient.

### 3. `token_floor.py` — written because THIS pass's own negative control was defective

The sealed control `vru xochimilco cabover` returned **1**, and the fleet's published rule
("any non-zero means the channel is noisy and every count is suspect") was **wrong twice over**:

1. **The CONTROL was defective, not the channel.** `xochimilco` is a borough of Mexico City
   (**33,088** code hits alone) and `cabover` is a truck cab configuration *and* half of
   "Cabo Verde" (**28,160** alone). **Two of three tokens were real words and one was on-plane
   automotive vocabulary.**
2. **The surviving hit was an ENUMERATION CORPUS** —
   `cirosantilli/expired-domain-names-by-day-2021`, path `03/20/11`, 36,373 B of 2,000 domain
   names. `vru` matched inside **Cha*vru*ta**; `cabover` inside **comes*cabover*de** (Cabo Verde).
   A wordlist matches any real token, so a hit inside one says nothing about the channel.

The channel floor itself is real: `zzqxwvjkbplmgh` → **0**; an invented repo → `rc=128`.

📌 **NEW PRE-SEAL RULE, and it is cheap: measure a control token ALONE and show it unattested
BEFORE sealing it.** `validate_control()` **raises** on an attested or short token rather than
warning. 📌 **And "non-zero ⇒ channel suspect" becomes "non-zero ⇒ INSPECT":**
`control_verdict()` returns `CORPUS-ARTEFACT` / `CHANNEL-SUSPECT` / `CLEAN`, never a boolean.

## Rule for successors

> **A negative control is an instrument and needs its own calibration.** The fleet has sealed
> "unpronounceable" strings for five passes without ever measuring one alone. Two of three
> failed that test the first time it was applied — and the one that leaked was on-plane
> vocabulary, which is the token a careless author is most likely to reach for.
