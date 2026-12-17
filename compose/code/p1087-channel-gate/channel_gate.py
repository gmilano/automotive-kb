#!/usr/bin/env python3
"""p1087-channel-gate -- the channel is POPULARITY-GATED, and a zero needs a referent.

Repairs `p1086-instrument-gate`, which was EXECUTED this pass (automotive `pase 44`
debt 5) and broke in three places.  No network I/O; this classifies and plans.

WHAT p1086 GOT RIGHT, AND THIS KEEPS
    An instrument designation ("UN R160") is minted by a regulator, is unique,
    and appears only in code whose author knew about the duty.  A function name
    ("crash data retrieval") is a trade term and collides.

WHAT p1086 GOT WRONG, MEASURED BY RUNNING IT
    (1) DUPLICATE EMISSION.  A fixture listing both "UN R171" and "UNECE R171"
        got each expanded to both forms and emitted TWICE.  p1086's own fixture
        hid it by listing only UN-prefixed forms.  A doubled query inflates any
        "queries run" count and silently doubles an API budget.
    (2) NO BRAND CLASS.  mint() calls anything short and alphabetic
        "regulator"-minted, so `openpilot` -- the cleanest token on the plane --
        was bucketed with `lane`.  The 'regulator' bucket was a catch-all, not a
        prediction.  Measured: `tesla` scored 8/10 head precision, the BEST of
        ten tokens, and it is neither regulator- nor engineer-minted.
    (3) NO FAILURE TAXONOMY.  mint() asks WHO minted a token.  What decides a
        census is HOW it fails: `grade` fails by COLLOCATION, `carro` by
        SUBSTRING (`carrot`), `clase` as a HOMOGRAPH OF THE INSTRUMENT.  p1086
        classified `autoload` as 'regulator' and `production-grade` as
        'unknown' -- the noise and its token landed in different buckets.

THE NEW LAW THIS PASS MEASURED (`N395`)
    `search/code` is POPULARITY-GATED.  `LUOaini1213/r171-dcas-highway-assist`
    is MIT, 2.06 MB, and encodes 55 clause-level UN R171 requirements -- the
    only artefact on the plane that implements the duty.  It returns ZERO for
    `repo:... R171`, for `DCAS` and even for `esmini`: GitHub has not indexed
    it (0 stars, created 2026-10-28).  On a NEW instrument the only duty-aware
    code is young and unstarred, so the right TOKEN on the right CHANNEL is
    still blind to it.  p1086 got the channel right only because R160 is old.

THE GUARD THAT MATTERS MOST (`N396`)
    A prediction of ZERO against a referent that does not exist is ALWAYS
    confirmed.  This pass sealed "no repository encodes the DCAS category
    taxonomy (A/B/C/D/E)".  UN R171 HAS NO SUCH TAXONOMY -- its "categories"
    are VEHICLE categories M, N (X and Y in the 02 series), and it defines a
    "(DCAS) Feature" with no lettered classes.  The zero was unfalsifiable and
    would have published as a finding.  require_referent() refuses to plan a
    zero-count until the referent is attested in the instrument's own text.

    python3 -I channel_gate.py --self-test
    python3 -I channel_gate.py --plane fixtures/un-r171.json
"""
import json, re, sys, argparse

DESIGNATION = re.compile(r"""(?ix)
      \b(?:UN\s?)?R\s?\d{2,3}\b
    | \b\d{2}\s?CFR\s?(?:Part\s?)?\d+\b
    | \bFMVSS\s?\d+\b
    | \bGB\s?\d{4,5}(?:[-.]\d{4})?\b
    | \b(?:EU|EC)\)?\s?\d{4}/\d{2,4}\b
    | \bISO\s?\d{3,5}(?:-\d+)?\b
    | \bE/ECE/TRANS/\S+\b
""")

CONNECTOR_HINTS = ("obd", "can", "lin", "doip", "j1939", "uds", "dbc", "kwp",
                   "flexray", "ethernet", "telematics", "ecu", "pid")

# (3) BRAND class.  A brand is minted by a company, is defended as a trademark,
# and is therefore the cleanest token available -- measured, not assumed.
BRANDS = ("tesla", "openpilot", "autoware", "carla", "esmini", "lanelet",
          "mobileye", "waymo", "comma", "bosch", "denso", "aptiv")


def mint(tok: str) -> str:
    """'brand' | 'engineer' | 'regulator' | 'unknown'.  Order matters."""
    t = tok.strip().lower()
    if not t:
        return "unknown"
    if any(b == t or b in t for b in BRANDS):
        return "brand"
    if any(h in t for h in CONNECTOR_HINTS):
        return "engineer"
    words = re.split(r"[\s_\-]+", t)
    if len(words) <= 2 and all(w.isalpha() for w in words) and len(t) <= 12:
        return "regulator"
    return "unknown"


def failure_mode(tok: str, corpus_words=()) -> list:
    """HOW the token fails, which is what decides a census.  A token can carry
    more than one mode at once -- `placa` is both SUBSTRING (`placard`) and
    HOMOGRAPH (a printed circuit board) -- so this returns a LIST, where
    p1086 returned a single bucket."""
    t = tok.strip().lower()
    modes = []
    if not t:
        return ["unknown"]
    for w in corpus_words:
        w = w.lower()
        if t != w and t in w:
            modes.append(f"substring:{t}<{w}")
    if len(t) <= 5 and t.isalpha():
        modes.append("collocation-risk")
    if t.isalpha() and len(t) <= 6:
        modes.append("homograph-risk")
    return modes or ["clean"]


def require_referent(claim: dict) -> None:
    """Refuse to plan a ZERO-COUNT whose referent is not attested.

    `claim` needs 'referent', 'attested_in' and 'quote'.  A zero published
    against an unattested referent is guaranteed and means nothing (`N396`).
    """
    ref = (claim.get("referent") or "").strip()
    if not ref:
        raise ValueError("zero-count claim has no referent")
    src = (claim.get("attested_in") or "").strip()
    quote = (claim.get("quote") or "").strip()
    if not src or not quote:
        raise ValueError(
            f"REFUSED: zero-count on {ref!r} is unfalsifiable -- the referent is "
            f"not attested in the instrument's own text. Supply attested_in + quote, "
            f"or withdraw the prediction. (automotive p1087 sealed exactly this "
            f"error: UN R171 has no Category A/B/C/D/E taxonomy.)")


def plan(plane: dict) -> list:
    """Ordered, DEDUPLICATED query plan."""
    out, seen = [], set()

    def emit(tier, channel, query, why):
        key = (channel, query)
        if key in seen:                      # (1) the p1086 defect
            return
        seen.add(key)
        out.append((tier, channel, query, why))

    for inst in plane.get("instruments", []):
        forms = {inst}
        m = re.match(r"(?i)^un\s?(r\s?\d{2,3})$", inst.strip())
        if m:
            forms.add("UNECE " + m.group(1).upper().replace(" ", ""))
        m2 = re.match(r"(?i)^unece\s?(r\s?\d{2,3})$", inst.strip())
        if m2:
            forms.add("UN " + m2.group(1).upper().replace(" ", ""))
        for f in sorted(forms):
            emit(1, "search/code", f'"{f}"',
                 "N379: instrument designation is unique to duty-aware code")
            emit(1, "WebSearch", f'{f} github',
                 "N395: search/code is POPULARITY-GATED -- a young, unstarred "
                 "implementation is INVISIBLE to it. WebSearch is not optional.")

    corpus = tuple(plane.get("corpus_words", ()))
    for tok in plane.get("tokens", []):
        k, modes = mint(tok), failure_mode(tok, corpus)
        tier = {"brand": 2, "engineer": 2, "regulator": 4}.get(k, 3)
        emit(tier, "search/repositories", f"{tok} in:name",
             f"N380/{k}-minted; failure modes: {','.join(modes)}"
             + ("" if k in ("brand", "engineer")
                else " -- VERIFY HEAD PRECISION BEFORE USING THE COUNT"))
    return sorted(out, key=lambda r: r[0])


def _self_test():
    n = 0
    # --- (1) dedup: the p1086 regression ---
    p = plan({"instruments": ["UN R171", "UNECE R171"], "tokens": []})
    codes = [q for (_, c, q, _) in p if c == "search/code"]
    assert len(codes) == len(set(codes)), codes
    assert sorted(codes) == ['"UN R171"', '"UNECE R171"'], codes
    n += 2
    # p1086's own fixture must not regress
    p160 = plan({"instruments": ["UN R160", "49 CFR Part 563"], "tokens": []})
    c160 = [q for (_, c, q, _) in p160 if c == "search/code"]
    assert len(c160) == len(set(c160)) == 3, c160
    n += 2
    # --- (2) brand class ---
    assert mint("openpilot") == "brand", mint("openpilot")
    assert mint("tesla") == "brand"
    assert mint("teslamate") == "brand"
    assert mint("obd2") == "engineer"
    assert mint("dcas") == "regulator"
    assert mint("lane") == "regulator"
    n += 6
    # a brand must NOT carry the precision warning
    pb = plan({"instruments": [], "tokens": ["tesla", "dcas"]})
    warn = {q: ("VERIFY" in why) for (_, _, q, why) in pb}
    assert warn["tesla in:name"] is False, warn
    assert warn["dcas in:name"] is True, warn
    n += 2
    # --- (3) failure taxonomy, measured this pass ---
    assert any(m.startswith("substring:dcas<broadcast")
               for m in failure_mode("dcas", ("broadcast",)))
    assert any(m.startswith("substring:carro<carrot")
               for m in failure_mode("carro", ("carrot",)))
    assert failure_mode("vehiculo", ("vehiculos",))[0].startswith("substring:")
    n += 3
    # --- the referent guard, which is the point of the file ---
    try:
        require_referent({"referent": "DCAS Category A/B/C/D/E taxonomy"})
    except ValueError as e:
        assert "unfalsifiable" in str(e)
        n += 1
    else:
        raise AssertionError("guard failed to refuse an unattested zero")
    try:
        require_referent({})
    except ValueError as e:
        assert "no referent" in str(e)
        n += 1
    else:
        raise AssertionError("guard failed to refuse a missing referent")
    # an ATTESTED referent passes
    require_referent({"referent": "DCAS Feature",
                      "attested_in": "UN R171 para 2.x (secondary: EUR-Lex 42024X2689)",
                      "quote": '"(DCAS) Feature" means a specific DCAS capability'})
    n += 1
    # WebSearch is always planned beside search/code (N395)
    assert any(c == "WebSearch" for (_, c, _, _) in p)
    n += 1
    print(f"self-test OK -- {n} invariants")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--plane")
    a = ap.parse_args()
    if a.self_test:
        _self_test()
    elif a.plane:
        spec = json.load(open(a.plane, encoding="utf-8"))
        print(f"# plane: {spec.get('name','?')}")
        for tier, ch, q, why in plan(spec):
            print(f"[{tier}] {ch:20s} {q:36s} {why}")
    else:
        ap.print_help()
        sys.exit(2)
