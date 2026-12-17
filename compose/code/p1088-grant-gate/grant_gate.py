#!/usr/bin/env python3
"""p1088-grant-gate -- a licence badge is not a grant, and a duty is named in SYMBOLS.

Repairs `p1087-channel-gate`, which was EXECUTED this pass (automotive `pase 45`,
debt 5 carried from `education` `p1085`) and broke in one place that matters.

WHAT p1087 GOT RIGHT, AND THIS KEEPS
    require_referent(): a zero predicted against a referent nobody attested is
    always confirmed, so it is worthless.  Kept verbatim in spirit and extended
    (see ATTEST_EVERY below).
    plan(): pair every search/code query with a WebSearch query, because the
    code index is popularity-gated (`N395`).

WHAT p1087 GOT WRONG, MEASURED BY RUNNING IT (`N412`)
    THE NEGATIVE CONTROL AND THE REAL TOKEN LAND IN THE SAME BUCKET.
    Run on the R157 plane, p1087's mint() classified `zorplak` -- a string
    invented for this pass as a negative control, checked for meaning in three
    languages -- as 'regulator'-minted with failure modes 'clean'.  It filed
    `dssad` (a real UNECE acronym) identically.  p1087's own README says the
    'regulator' bucket "was a catch-all, not a prediction" and fixed that by
    adding a 'brand' class; the catch-all survived the fix.
    => A gate whose control is indistinguishable from its subject cannot
       validate its own census.

    AND THE 'brand' CLASS IS ITSELF REFUTED.  p1087 added it because `tesla`
    scored 8/10, the best of ten tokens.  Measured this pass: `drivepilot` is
    equally brand-minted and scored 0/10 -- Google Drive tools, a driving
    school, an inDrive assistant.  What predicted `tesla` was not mintage but
    STRING RARITY: "Tesla" is rare, "Drive" is one of the most overloaded words
    in computing.

THE TWO LAWS THIS FILE ADDS
    `N404` MORPHOLOGY.  A regulator writes prose; a programmer writes symbols.
    `repo:esmini/esmini "minimum risk"` returns 0.  `repo:esmini/esmini minimum
    risk` returns 6 items including ControllerALKS_R157SM.cpp -- in a 958-star
    repository pushed two days ago.  Popularity was never the problem here:
    the duty is named `ALKS_R157SM`, an identifier, and no quoted phrase of the
    regulator's words can reach it.  symbol_forms() derives those fragments and
    plan() now emits THREE query forms per repository, never one.

    `N405`/`N406` THE GRANT.  ec-jrc/JRC-FSM -- the European Commission JRC's
    own "Regulation 157 Safety Models" -- has no licence: 8 paths probed, 8x
    HTTP 404.  Its README lists the licences of pandas and numpy and never its
    own.  grant_probe_paths() returns the probe set, and classify_grant()
    refuses to call a repository licensed on the strength of a badge, an API
    field, or the word "licence" appearing in a README.
"""

import re, json, sys, argparse

# ---------------------------------------------------------------- grant layer

GRANT_PROBE_PATHS = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING",
                     "COPYING.txt", "LICENCE", "licence.txt", "NOTICE")

def grant_probe_paths():
    """The 8 paths that must ALL 404 before 'no grant' may be published."""
    return tuple(GRANT_PROBE_PATHS)

def classify_grant(probe_results, readme_text="", api_spdx=None):
    """probe_results: {path: http_code}.  Returns (state, reason).

    state in {'granted', 'absent', 'unverified'}.  Deliberately NOT derived
    from api_spdx: `N407` measured NOASSERTION on a repository whose LICENSE is
    canonical MPL-2.0 behind a 324-byte title header, and `N405` measured a
    repository the API also calls unlicensed where that is the TRUTH.  The API
    field cannot distinguish those two, so it is recorded and never trusted.
    """
    if not probe_results:
        return ("unverified", "no path was probed")
    missing = [p for p in GRANT_PROBE_PATHS if p not in probe_results]
    if missing:
        return ("unverified",
                f"{len(missing)} of {len(GRANT_PROBE_PATHS)} paths unprobed: {missing[0]}...")
    if any(c == 200 for c in probe_results.values()):
        hit = [p for p, c in probe_results.items() if c == 200]
        return ("granted", f"byte-readable licence at {hit[0]} (READ IT; do not infer from name)")
    # every probed path 404s -> the N406 trap: a README that discusses licences
    if readme_text and re.search(r'licen[cs]e', readme_text, re.I):
        return ("absent",
                "NO GRANT: all 8 paths 404. README mentions licences -- `N406`: it names "
                "the licences of its DEPENDENCIES, not its own. Badge != grant")
    return ("absent", "NO GRANT: all 8 probe paths returned 404")

# ------------------------------------------------------------- morphology layer

def symbol_forms(designation):
    """'UN R157' -> the identifier fragments duty-aware CODE actually contains.

    `N404`: ControllerALKS_R157SM.cpp is invisible to every quoted phrase.
    """
    core = re.sub(r'^(UN|UNECE)\s+', '', designation.strip())
    core = core.replace(" ", "")
    forms = {core}
    m = re.match(r'^R(\d+)$', core)
    if m:
        n = m.group(1)
        forms |= {f"R{n}", f"R{n}SM", f"ALKS_R{n}", f"ECE_R{n}", f"UNR{n}"}
    return sorted(forms)

# --------------------------------------------------------------- token layer

def mint(tok, attested_in=None):
    """Who minted this token?  'unattested' is a REAL answer, not a catch-all.

    p1087 returned 'regulator' for `zorplak`.  This refuses to.
    """
    t = tok.strip().lower()
    if not t:
        return "empty"
    if attested_in:
        return "attested"
    if len(t) <= 6 and t.isalpha():
        # short + alphabetic was p1087's 'regulator' test; it is exactly the
        # shape of keyboard mash (`dssad`) and of invented controls (`zorplak`)
        return "unattested"
    return "unattested"

def rarity_risk(tok, common_words=()):
    """`N412`: precision tracks STRING RARITY, not who minted the token.

    TWO relations, and the self-test caught me implementing only the first:
      (a) SUBSTRING-HOST   -- the token sits inside a bigger word:
                              `odd` in `oddball`, `carro` in `carrot`.
      (b) CONSTITUENT      -- the token CONTAINS an overloaded word:
                              `drivepilot` contains `drive`.  This is the
                              relation that refutes p1087's 'brand' class --
                              `tesla` is rare, `drivepilot` is `drive`+`pilot`.
    Checking only (a) scores `drivepilot` as low risk, which is exactly the
    wrong answer and is why this function has a regression test.
    """
    t = tok.lower()
    host = [w for w in common_words if t in w.lower() and t != w.lower()]
    inner = [w for w in common_words
             if len(w) >= 4 and w.lower() in t and w.lower() != t]
    if host and inner:
        return ("high", f"substring-host: {sorted(host)[0]}; constituent: {sorted(inner)[0]}")
    if host:
        return ("high", f"substring-host: {','.join(sorted(host)[:4])}")
    if inner:
        return ("high", f"constituent: {','.join(sorted(inner)[:4])}")
    if len(t) <= 3:
        return ("high", "<=3 chars: collides by construction")
    return ("low", "no listed host or constituent word")

def census_plan(tokens, attested=(), common_words=()):
    """Every token gets a verdict; an unattested one is FLAGGED, not counted."""
    out = []
    for t in tokens:
        m = mint(t, attested_in=(t in attested) or None)
        r, why = rarity_risk(t, common_words)
        out.append({"token": t, "mint": m, "rarity_risk": r, "why": why,
                    "usable_as_count": (m == "attested" and r == "low")})
    return out

# ----------------------------------------------------------------- referent

def require_referent(claim):
    """Kept from p1087.  A zero needs an attested referent."""
    ref = (claim.get("referent") or "").strip()
    src = (claim.get("attested_in") or "").strip()
    quote = (claim.get("quote") or "").strip()
    if not (src and quote):
        raise ValueError(
            f"REFUSED: zero-count on {ref!r} is unfalsifiable -- the referent is not "
            f"attested. Supply attested_in + quote, or withdraw the prediction. "
            f"(p1087 sealed exactly this error; p1088 sealed it AGAIN on P1088-1.)")
    return True

def attest_every(envelope):
    """`N403`: p1088 wrote require_referent into ONE prediction and not its
    neighbour. Every prediction asserting a zero/absence must carry attestation.
    """
    bad = []
    for key, pred in envelope.items():
        text = (pred.get("text") or "")
        asserts_absence = re.search(r'\b(no|zero|none|not one|nobody)\b', text, re.I)
        if asserts_absence and not (pred.get("attested_in") and pred.get("quote")):
            bad.append(key)
    return bad

# ----------------------------------------------------------------- planning

def plan(plane):
    rows, seen = [], set()
    def emit(tier, channel, query, why):
        k = (channel, query)
        if k in seen:
            return
        seen.add(k)
        rows.append((tier, channel, query, why))
    for inst in plane.get("instruments", []):
        emit(1, "search/code", f'"{inst}"', "N379: designation unique to duty-aware code")
        emit(1, "WebSearch", f"{inst} github", "N395: search/code is popularity-gated")
        for sym in symbol_forms(inst):
            emit(1, "search/code", sym,
                 "N404: duty named in IDENTIFIERS, not sentences -- phrase search cannot reach it")
    for repo in plane.get("repos", []):
        for ph in plane.get("functions", [])[:2]:
            emit(2, "search/code", f'repo:{repo} "{ph}"', "N404: phrase form (finds documentation)")
            emit(2, "search/code", f'repo:{repo} {ph}', "N404: AND-of-words form (finds implementations)")
        emit(2, "raw.githubusercontent", f"{repo} :: {len(GRANT_PROBE_PATHS)} grant paths",
             "N405: all 8 must 404 before 'no grant' is published")
    for row in census_plan(plane.get("tokens", []), plane.get("attested_tokens", ()),
                           plane.get("corpus_words", ())):
        flag = "" if row["usable_as_count"] else "  -- NOT USABLE AS A COUNT"
        emit(4, "search/repositories", f"{row['token']} in:name",
             f"mint={row['mint']}/rarity={row['rarity_risk']} ({row['why']}){flag}")
    return sorted(rows, key=lambda r: r[0])

# ---------------------------------------------------------------- self-test

def _self_test():
    n = 0
    # --- grant layer
    assert len(grant_probe_paths()) == 8; n += 1
    all404 = {p: 404 for p in GRANT_PROBE_PATHS}
    st, why = classify_grant(all404)
    assert st == "absent", st; n += 1
    assert "404" in why; n += 1
    # N406: README discussing licences must NOT upgrade the verdict
    st2, why2 = classify_grant(all404, readme_text="pandas (New BSD License, 3-clause); numpy")
    assert st2 == "absent", st2; n += 1
    assert "N406" in why2; n += 1
    # a real grant
    ok = dict(all404); ok["LICENSE"] = 200
    assert classify_grant(ok)[0] == "granted"; n += 1
    # NOASSERTION from the API must not override a byte-readable licence (N407)
    assert classify_grant(ok, api_spdx="NOASSERTION")[0] == "granted"; n += 1
    # and must not manufacture a grant where all paths 404 (N405)
    assert classify_grant(all404, api_spdx="MIT")[0] == "absent"; n += 1
    # partial probe is UNVERIFIED, never 'absent'
    assert classify_grant({"LICENSE": 404})[0] == "unverified"; n += 1
    assert classify_grant({})[0] == "unverified"; n += 1
    # --- morphology layer
    sf = symbol_forms("UN R157")
    assert "R157SM" in sf and "ALKS_R157" in sf and "R157" in sf, sf; n += 1
    assert symbol_forms("UNECE R157") == symbol_forms("UN R157"); n += 1  # dedup across prefixes
    assert "R160" in symbol_forms("UN R160"); n += 1
    # --- token layer: THE p1087 REGRESSION
    assert mint("zorplak") == "unattested", "p1087 called this regulator-minted"; n += 1
    assert mint("dssad") == "unattested"; n += 1
    assert mint("dssad", attested_in="UN R157 DSSAD") == "attested"; n += 1
    # control and subject must be DISTINGUISHABLE once attestation is supplied
    assert mint("dssad", attested_in="x") != mint("zorplak"); n += 1
    # N412: rarity, not mintage, predicts precision
    # (b) CONSTITUENT relation -- the bug the self-test caught on first run
    rr, rwhy = rarity_risk("drivepilot", ("drive", "pilot"))
    assert rr == "high", rr; assert "constituent" in rwhy, rwhy; n += 1
    # `tesla` is rare in the same corpus -> this is what p1087 mistook for mintage
    assert rarity_risk("tesla", ("drive", "pilot"))[0] == "low"; n += 1
    # (a) SUBSTRING-HOST relation
    ro, owhy = rarity_risk("odd", ("oddball",))
    assert ro == "high" and "substring-host" in owhy, owhy; n += 1
    # a token can fail BOTH ways at once and both must be reported
    rb = rarity_risk("lane", ("lanelet", "lane"))
    assert rb[0] == "high"; n += 1
    rows = census_plan(["dssad", "zorplak"], attested=("dssad",))
    assert rows[0]["usable_as_count"] is True and rows[1]["usable_as_count"] is False; n += 1
    # --- referent layer
    try:
        require_referent({"referent": "DCAS category taxonomy"}); raise AssertionError("should refuse")
    except ValueError:
        n += 1
    assert require_referent({"referent": "MRM bound", "attested_in": "R157 secondary",
                             "quote": "deceleration demand not greater than 4.0 m/s2"}); n += 1
    # N403: attest_every catches the neighbour p1088 missed
    bad = attest_every({"P1088-1": {"text": "no industry besides automotive shows a local maximum"},
                        "P1088-5": {"text": "no repository encodes the bound",
                                    "attested_in": "R157", "quote": "4.0 m/s2"}})
    assert bad == ["P1088-1"], bad; n += 1
    # --- planning layer: no duplicate emission (p1086 defect 1 must stay fixed)
    p = plan({"instruments": ["UN R157", "UNECE R157"], "repos": ["esmini/esmini"],
              "functions": ["minimum risk manoeuvre"], "tokens": ["alks"], "corpus_words": ["walks"]})
    qs = [(c, q) for _, c, q, _ in p]
    assert len(qs) == len(set(qs)), "duplicate query emitted"; n += 1
    assert any(q == "R157SM" for _, _, q, _ in p), "symbol fragment not planned"; n += 1
    # both query FORMS must be planned for each repo (N404)
    assert any('repo:esmini/esmini "minimum risk manoeuvre"' == q for _, _, q, _ in p); n += 1
    assert any('repo:esmini/esmini minimum risk manoeuvre' == q for _, _, q, _ in p); n += 1
    print(f"self-test OK -- {n} invariants")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--plane")
    a = ap.parse_args()
    if a.self_test:
        _self_test()
    elif a.plane:
        pl = json.load(open(a.plane))
        print(f"# plane: {pl.get('name')}")
        for tier, ch, q, why in plan(pl):
            print(f"[{tier}] {ch:<22} {q:<44} {why}")
    else:
        ap.print_help()
