#!/usr/bin/env python3
"""p1089-border-gate -- the gate is the FORM OF THE EVIDENCE, and a count is only
publishable where it is DECLARED.

INHERITS `p1088-grant-gate` BY IMPORT, DOES NOT REWRITE IT (automotive debt 13,
carried from `education` `p1086`).  Everything p1088 established stays in force:

    grant_probe_paths() / classify_grant()  -- a badge is not a grant
    symbol_forms() / plan()                 -- `N404` morphology, three query
                                               forms per repository
    require_referent() / attest_every()     -- `N396`, a zero against an
                                               unattested referent is worthless
    mint() / rarity_risk() / census_plan()  -- the noise census

WHAT THIS PASS MEASURED THAT p1088 CANNOT EXPRESS

  1. `N405` THE FOURTH CHANNEL AXIS -- MAGNITUDE.  Every name-based query for
     this plane returned zero: `REESS` -> 33 repos / 0 on-function, `ECE R100`
     -> 1 (a RAG benchmark), `GTR20` -> 6 (config repos + a Nissan model year),
     `GB 38031` -> 0 repositories AND 0 code files.  What found the duty-aware
     code was the identifier a programmer writes around the regulator's NUMBER:
     `thermal_runaway_probability` -> 12 hits, and inside one of them
     `horizons_s: tuple = (30.0, 300.0, 1800.0)` -- 300.0 s IS UN R100 Rev.3's
     five-minute window.  magnitude_queries() derives those forms.

  2. `S225` A COUNT IS NOT MORE MEASURABLE THAN A BOOLEAN.  `education` p1086
     ruled that a binary box cannot express a quantity, so this pass re-emitted
     "permissive?" as `chemistries_covered: N` and measured it by token search.
     INSPECTION DESTROYED 2 OF THE 3 CHECKED: foxbms-2 `LCO` resolves to
     adc.c / ftask.c / fstartup.c / sps.c -- not a chemistry anywhere; cellpy
     `NCA` resolves to DEPRECATIONS.md / local/notes.md.  publishable_count()
     refuses a count that the artefact does not DECLARE.

  3. `S221` THE EIGHTEENTH GATE TYPE.  One physical pack, four jurisdictions,
     four mutually unacceptable proofs.  evidence_form() is the classifier, and
     it is the only thing in this file that decides whether an engagement is
     sellable at all.

  4. `S224` AN EXIT CODE READ THROUGH A PIPE IS NOT AN EXIT CODE.  This pass's
     own known-false control reported rc=0 because `$?` was head's.  Re-measured
     with no pipe: rc=128 known-false, rc=0 for all eight live names.
     exit_code_statement() rejects the pipeline form.

THE NEW CHECK THIS FILE ADDS TO THE CORPUS GATE, AND IT MUST BE SHOWN TO FIRE
     count_without_declaration -- any `*_covered: N` / "N chemistries" style
     claim in the corpus that is not accompanied by the word DECLARED or by an
     explicit `undeclared`.  Three autotest variants, see _self_test().
"""

import re, sys, argparse, importlib.util, pathlib

# ------------------------------------------------------- inherit, don't fork
def _inherit():
    here = pathlib.Path(__file__).resolve().parent
    prev = here.parent / "p1088-grant-gate" / "grant_gate.py"
    if not prev.exists():
        return None
    spec = importlib.util.spec_from_file_location("grant_gate", prev)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P1088 = _inherit()

# ------------------------------------------------------------ S221 the gate
EVIDENCE_FORMS = {
    "CN": ("destroyed_article",
           "GB 38031-2025: no fire, no explosion for 2 h after a triggered "
           "single-cell runaway; SOC >= 95 %; <= 60 C at monitoring points. "
           "New type approvals since 2026-07-01."),
    "UN": ("model_or_test",
           "UN R100 Rev.3 / GTR 20 Ph.2 Amd.1 (GRSP/2026/3): physical test with "
           "five initiation options OR a risk-management approach."),
    "US": ("document",
           "FMVSS No. 305a, 89 FR 104318, effective 2025-02-18: documentation "
           "made available to NHTSA on request for charging, driving, parking."),
    "IN": ("test_plus_warning",
           "AIS-156 Amd.3/4 via CMVR (ARAI/ICAT): propagation test plus an "
           "audio-visual occupant warning, cell spacing, uP BMS with logging."),
}
SELLABLE = {"document": True, "model_or_test": True,
            "test_plus_warning": "partial", "destroyed_article": False}

def evidence_form(jurisdiction):
    """What the proof IS in this jurisdiction, and whether software can make it."""
    j = (jurisdiction or "").strip().upper()
    if j not in EVIDENCE_FORMS:
        return {"jurisdiction": j, "form": None, "sellable": None,
                "note": "NOT MEASURED THIS PASS -- do not infer from a neighbour"}
    form, why = EVIDENCE_FORMS[j]
    return {"jurisdiction": j, "form": form, "sellable": SELLABLE[form], "why": why}

# ------------------------------------------------- S225 counts vs booleans
def publishable_count(repo, token_hits, inspected_paths, declaration=None):
    """A count may be PUBLISHED only where the artefact declares it.

    token_hits       : what search/code returned (a count -- never evidence)
    inspected_paths  : the paths actually read behind those hits
    declaration      : the artefact's own declared value, if it declares one
    """
    out = {"repo": repo, "token_hits": token_hits,
           "inspected": len(inspected_paths or ())}
    if declaration is not None:
        out.update(value=int(declaration), basis="DECLARED", publishable=True)
        return out
    if not inspected_paths:
        out.update(value=None, basis="uninspected token count",
                   publishable=False,
                   note="inspect the matches, never the count")
        return out
    doc_like = sum(1 for p in inspected_paths
                   if re.search(r"\.(md|rst|txt|toml|cfg|ini|json|ya?ml)$", p, re.I)
                   or re.search(r"(changelog|deprecations|notes|fixtures)", p, re.I))
    out.update(value=None, basis="inspected and refuted" if doc_like else "inspected",
               publishable=False,
               note=f"{doc_like}/{len(inspected_paths)} matches are not declarations"
                    f" -- the honest cell is `undeclared`")
    return out

# ----------------------------------------------------- N405 magnitude axis
def magnitude_queries(magnitudes, symbols=()):
    """Query forms derived from the NUMBERS an instrument fixes, not its name."""
    qs = []
    for m in magnitudes:
        for s in (symbols or ("horizon", "threshold", "window", "limit")):
            qs.append({"axis": "magnitude", "query": f"{s} {m}",
                       "form": "AND-of-words",
                       "why": f"a programmer writes {m} where the regulator writes prose"})
    for s in symbols:
        qs.append({"axis": "symbol", "query": s, "form": "identifier",
                   "why": "the identifier a programmer would name the duty's quantity"})
    return qs

# ---------------------------------------------------- S224 exit-code hygiene
_PIPE = re.compile(r"\|\s*(head|tail|grep|cut|sort|uniq|wc|awk|sed|jq|tr)\b")

def exit_code_statement(command):
    """Refuse any command whose exit code will be read through a pipe."""
    piped = bool(_PIPE.search(command))
    return {"command": command, "exit_code_readable": not piped,
            "verdict": "REJECT" if piped else "OK",
            "why": ("$? reports the LAST stage of a pipeline, so rc=0 here means "
                    "the filter succeeded, not that the probe did (S224)")
            if piped else "no pipe: $? is the probe's own status"}

# --------------------------------------------------------- the corpus gate
HEADER_ROW = re.compile(
    r"^\|\s*(nombre|name|repo|repositorio|licencia|licence|license|descripci[oó]n|"
    r"description|stars?|platform|tool)\s*\|", re.I)
CLOSED_REGIONS = {"North America", "EMEA", "APAC", "LATAM", "Global"}
COUNT_CLAIM = re.compile(r"(chemistries_covered|instancias_servidas|\w+_covered)\s*[:=]\s*(\d+)")

def check_corpus(text, path="<buf>"):
    """Inherited checks + the ONE new check this file must demonstrate fires."""
    defects = []
    lines = text.split("\n")
    in_fence = False
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        # inherited: a header row published as data -- REPAIRED THIS PASS.
        # p1089's first run flagged 6 rows and ALL SIX WERE THE INSTRUMENT: a
        # TRANSPOSED table's data row begins with a field label ("| Licence |
        # **Apache-2.0** ... |", "| Platform | eclipse-edc/Connector | 429 |").
        # The defect is an ORPHAN header: a row in which at least TWO cells are
        # label words and the NEXT line is NOT the markdown separator -- i.e. a
        # header that was published as a DATA row, which is the failure
        # `education` compiled into an entity literally named "nombre".  The
        # first repair inverted that condition and flagged 91 LEGITIMATE
        # headers; the instrument was wrong in BOTH directions before it was
        # right, and 100 % of both flag sets were the instrument, 0 % the
        # corpus (`education` p1086 debt 9, paid twice in one pass).
        if HEADER_ROW.match(line.strip()):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            label_cells = sum(1 for c in cells if HEADER_ROW.match("| " + c + " |"))
            nxt = lines[n] if n < len(lines) else ""
            if label_cells >= 2 and not re.match(r"^\|[\s:\-|]+\|", nxt.strip()):
                defects.append((path, n, "header_row_as_data", line.strip()[:70]))
        # inherited: region vocabulary is CLOSED
        m = re.match(r"^region:\s*(.+)$", line.strip())
        if m:
            for part in [p.strip() for p in m.group(1).split("|")]:
                if part and part not in CLOSED_REGIONS:
                    defects.append((path, n, "region_outside_vocabulary", part))
        # NEW THIS PASS: a count published without a declaration
        cm = COUNT_CLAIM.search(line)
        if cm:
            window = " ".join(lines[max(0, n - 3):n + 2]).lower()
            if "declared" not in window and "undeclared" not in window:
                defects.append((path, n, "count_without_declaration",
                                cm.group(0)))
    return defects

# ------------------------------------------------------------------ autotest
def _self_test():
    fired, silent = [], []
    def chk(name, cond):
        (fired if cond else silent).append(name)

    # 0. the corpus must not be empty (p1086's first assertion, kept)
    chk("corpus_nonempty_guard", len(EVIDENCE_FORMS) == 4)

    # 1-4. S221 evidence_form
    chk("gate_us_document", evidence_form("US")["form"] == "document")
    chk("gate_cn_not_sellable", evidence_form("CN")["sellable"] is False)
    chk("gate_in_partial", evidence_form("IN")["sellable"] == "partial")
    chk("gate_unmeasured_is_none", evidence_form("JP")["form"] is None)

    # 5-7. S225 publishable_count -- THREE VARIANTS of the new rule
    a = publishable_count("digital-twin", None, [], declaration=7)
    chk("count_declared_publishable", a["publishable"] and a["value"] == 7)
    b = publishable_count("foxbms-2", 231,
                          ["src/app/driver/adc/adc.c", "src/app/task/ftask/ftask.c"])
    chk("count_inspected_not_publishable", b["publishable"] is False and b["value"] is None)
    c = publishable_count("cellpy", 102, ["DEPRECATIONS.md", "local/notes.md"])
    chk("count_refuted_by_doc_matches", c["basis"] == "inspected and refuted")
    d = publishable_count("pybamm", 266, [])
    chk("count_uninspected_rejected", d["basis"] == "uninspected token count")

    # 8-9. N405 magnitude
    q = magnitude_queries(["300", "7200"], symbols=["thermal_runaway_probability"])
    chk("magnitude_emits_number_queries", any("300" in x["query"] for x in q))
    chk("magnitude_emits_symbol_query",
        any(x["axis"] == "symbol" for x in q))

    # 10-11. S224 pipes
    chk("pipe_rejected",
        exit_code_statement("git ls-remote https://x | head -1")["verdict"] == "REJECT")
    chk("nopipe_ok",
        exit_code_statement("git ls-remote https://x >/dev/null 2>&1")["verdict"] == "OK")

    # 12-14. the NEW corpus check, three variants
    chk("new_check_fires_on_bare_count",
        any(d[2] == "count_without_declaration"
            for d in check_corpus("| x | chemistries_covered: 8 |")))
    chk("new_check_silent_when_declared",
        not any(d[2] == "count_without_declaration"
                for d in check_corpus("coverage is DECLARED\n| x | chemistries_covered: 7 |")))
    chk("new_check_silent_when_undeclared_word_present",
        not any(d[2] == "count_without_declaration"
                for d in check_corpus("| x | chemistries_covered: 0 | undeclared |")))
    chk("region_vocabulary_fires",
        any(d[2] == "region_outside_vocabulary"
            for d in check_corpus("region: Brazil")))
    chk("inherited_module_loaded", P1088 is not None and hasattr(P1088, "classify_grant"))

    print(f"autotest: {len(fired)+len(silent)} assertions, {len(fired)} PASS, {len(silent)} FAIL")
    for f in fired:
        print(f"  PASS {f}")
    for s in silent:
        print(f"  FAIL {s}")
    return 0 if not silent else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--autotest", action="store_true")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    if a.autotest:
        sys.exit(_self_test())
    total = 0
    for f in a.files:
        ds = check_corpus(open(f, encoding="utf-8").read(), f)
        for d in ds:
            print(f"{d[0]}:{d[1]}  {d[2]}  {d[3]}")
        total += len(ds)
    print(f"total_defectos = {total}")
    sys.exit(1 if total else 0)
