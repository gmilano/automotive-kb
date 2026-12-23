#!/usr/bin/env bash
# pase 52 / p1149 — pre-commit audit gate for the automotive KB.
# Run from the repo root BEFORE committing.  Every gate that can pass silently
# carries a POSITIVE CONTROL that MUST fire: pase 51 and education's pase 109
# both shipped a green gate that could not fail.  A gate without a control is
# not a gate.
set -u
PASS=0; FAIL=0; TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
ok(){ printf '  \033[32m✓\033[0m %s\n' "$1"; PASS=$((PASS+1)); }
no(){ printf '  \033[31m✗\033[0m %s\n' "$1"; FAIL=$((FAIL+1)); }

echo "== C1  frontmatter present, closed region vocabulary, date advanced =="
for f in $FILES; do
  head -1 "$f" | grep -qx -- '---' || { no "C1 $f: no opening frontmatter fence"; continue; }
  ind=$(sed -n '2p' "$f"); reg=$(sed -n '3p' "$f"); upd=$(sed -n '4p' "$f")
  [ "$ind" = "industry: automotive" ] || { no "C1 $f: industry line is '$ind'"; continue; }
  case "$reg" in
    "region: North America"|"region: EMEA"|"region: APAC"|"region: LATAM"|"region: Global") ;;
    *) no "C1 $f: region '$reg' outside the closed vocabulary"; continue;;
  esac
  [ "$upd" = "updated: 2026-12-23" ] || { no "C1 $f: updated line is '$upd'"; continue; }
  sed -n '5p' "$f" | grep -qx -- '---' || { no "C1 $f: no closing fence"; continue; }
done
[ "$FAIL" -eq 0 ] && ok "C1 all 8 files: frontmatter valid, region in vocabulary, updated 2026-12-23"

echo "== C1b POSITIVE CONTROL: a bad region value MUST be rejected =="
printf -- '---\nindustry: automotive\nregion: Latam\nupdated: 2026-12-23\n---\n' > "$TMP/bad.md"
badreg=$(sed -n '3p' "$TMP/bad.md")
case "$badreg" in
  "region: North America"|"region: EMEA"|"region: APAC"|"region: LATAM"|"region: Global") no "C1b control did NOT fire: 'region: Latam' accepted";;
  *) ok "C1b control fired: 'region: Latam' correctly rejected";;
esac

echo "== C2  no header/example row left as data in THIS pass's blocks =="
# A template row is a row whose cells are all generic placeholders.
TPL='(Nombre|Nome|Name|Repo|Repositorio|Licencia|Licença|License|Descripción|Descrição|Description|Agente|Agent|TBD|XXX|Lorem|ejemplo|example)'
viol=0
for f in $FILES; do
  while IFS= read -r line; do
    cells=$(printf '%s' "$line" | sed 's/^|//; s/|$//' | tr '|' '\n' | sed 's/^ *//; s/ *$//' | grep -c .)
    gen=$(printf '%s' "$line"  | sed 's/^|//; s/|$//' | tr '|' '\n' | sed 's/^ *//; s/ *$//' | grep -cEi "^$TPL$")
    if [ "$cells" -ge 2 ] && [ "$gen" -eq "$cells" ]; then
      printf '      %s: %s\n' "$f" "$line"; viol=$((viol+1))
    fi
  done < <(grep -nE '^\|' "$f" | sed 's/^[0-9]*://' | sort -u)
done
[ "$viol" -eq 0 ] && ok "C2 no all-placeholder table row anywhere in the 8 files" || no "C2 $viol placeholder row(s) left as data"

echo "== C2b POSITIVE CONTROL: a planted template row MUST be caught =="
plant='| Nombre | Repo | Licencia |'
cells=$(printf '%s' "$plant" | sed 's/^|//; s/|$//' | tr '|' '\n' | sed 's/^ *//; s/ *$//' | grep -c .)
gen=$(printf '%s' "$plant"   | sed 's/^|//; s/|$//' | tr '|' '\n' | sed 's/^ *//; s/ *$//' | grep -cEi "^$TPL$")
if [ "$cells" -ge 2 ] && [ "$gen" -eq "$cells" ]; then ok "C2b control fired on '$plant' ($gen/$cells generic)"; else no "C2b control did NOT fire — C2 cannot detect the defect it exists for"; fi

echo "== C2c NEGATIVE CONTROL: a legitimate key/value row MUST NOT fire =="
legit='| Token | 306,267 |'
cells=$(printf '%s' "$legit" | sed 's/^|//; s/|$//' | tr '|' '\n' | sed 's/^ *//; s/ *$//' | grep -c .)
gen=$(printf '%s' "$legit"   | sed 's/^|//; s/|$//' | tr '|' '\n' | sed 's/^ *//; s/ *$//' | grep -cEi "^$TPL$")
if [ "$cells" -ge 2 ] && [ "$gen" -eq "$cells" ]; then no "C2c legitimate row wrongly flagged"; else ok "C2c control silent on a legitimate key/value row"; fi

echo "== C3  every repo slug tabled this pass is live on TWO channels =="
SLUGS="kinnuworks/backing-event eowjd0512/fisheye-calib-adapter dyfcalid/CameraCalibration zibochen6/bev-avm-jetson sroy04560/surroundings-view kcsoo1123/surround-view-homography ayushgoel24/Birds-Eye-View-from-Multiple-Vehicle-Camera-Images shashankag14/MultiCamera2BEV Kazuhito00/OpenCV-CameraCalibration-Example mkturkcan/glass2glass EemanZafarBaig/AVM-bird-eye-view regulad/closecircuit Tauvic/DriverAwareness"
live=0; dead=0
for s in $SLUGS; do
  git ls-remote "https://github.com/$s" HEAD >/dev/null 2>&1 && a=0 || a=1
  b=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.total_count' 2>/dev/null)
  if [ "$a" = "0" ] && [ "$b" = "1" ]; then live=$((live+1)); else dead=$((dead+1)); echo "      DEAD: $s (ls-remote=$a search=$b)"; fi
done
[ "$dead" -eq 0 ] && ok "C3 $live/$live slugs live and concordant on ls-remote AND search/repositories" || no "C3 $dead slug(s) not concordant"

echo "== C3b NEGATIVE CONTROL: an invented repo MUST fail both channels =="
CTL="gmilano/repo-inventado-control-52"
git ls-remote "https://github.com/$CTL" HEAD >/dev/null 2>&1 && ca=0 || ca=1
cb=$(gh api -X GET search/repositories -f q="repo:$CTL" --jq '.total_count' 2>/dev/null)
if [ "$ca" != "0" ] && [ "$cb" != "1" ]; then ok "C3b control fired on both channels (ls-remote rc!=0, search!=1)"; else no "C3b control did NOT fire — C3 is blind"; fi

echo "== C4  trends banner count matches the file's own counting rule =="
claimed=$(sed -n '9p' intel/trends.md | grep -oE '\*\*[0-9]+ distinct' | grep -oE '[0-9]+')
actual=$(grep -ohE '`N[0-9]{2,4}`' intel/trends.md | sort -u | wc -l | tr -d ' ')
if [ "$claimed" = "$actual" ]; then ok "C4 banner claims $claimed distinct N ids; file contains $actual"; else no "C4 banner claims $claimed but file contains $actual"; fi

echo "== C4b this pass's eleven N ids are all present and unique =="
miss=""
for n in 465 466 467 468 469 470 471 472 473 474 475; do
  c=$(grep -oE "\`N$n\`" intel/trends.md | wc -l | tr -d ' ')
  [ "$c" -ge 1 ] || miss="$miss N$n"
done
[ -z "$miss" ] && ok "C4b N465-N475 all present" || no "C4b missing:$miss"

echo "== C5  append-only files kept their previous top section =="
for f in agents/trending.md repos/trending.md; do
  grep -q 'pase 51 / `p1148`' "$f" && grep -q 'pase 52 / `p1149`' "$f" \
    && ok "C5 $f holds both pase 51 and pase 52 sections" \
    || no "C5 $f lost history or missed this pass"
done
n52=$(grep -n 'pase 52 / `p1149`' agents/trending.md | head -1 | cut -d: -f1)
n51=$(grep -n 'pase 51 / `p1148`' agents/trending.md | head -1 | cut -d: -f1)
[ "$n52" -lt "$n51" ] && ok "C5b newest section is ABOVE the previous one (line $n52 < $n51)" || no "C5b ordering wrong"

echo "== C6  no licence adjudicated by NAME: every licence row IN THIS PASS cites grant or digest =="
# SCOPE FIX (found by this gate's own first run): the first version counted every
# licence row in 42 passes of history -- 1104 rows -- and reported 58/1104.  The
# gate's subject is THIS PASS's rows, so the section is extracted first.  A gate
# measuring the wrong population is not a strict gate, it is a broken one.
extract_pass_section() {  # $1 = file ; prints only the pase-52 section
  awk '/^## .*pase 52 \/ `p1149`/{inb=1; next} /^## /{if(inb) exit} inb{print}' "$1"
}
ANCHOR='byte-read|Permission is hereby granted|Licensed under the Apache|GNU GENERAL PUBLIC|canonical body|byte-identical|NO LICENCE FILE'
tot=0; anch=0
for f in repos/foundations.md agents/top.md; do
  while IFS= read -r line; do
    tot=$((tot+1))
    printf '%s' "$line" | grep -qE "$ANCHOR" && anch=$((anch+1)) || printf '      UNANCHORED in %s: %.90s\n' "$f" "$line"
  done < <(extract_pass_section "$f" | grep -E '^\|' | grep -E 'MIT|Apache-2\.0|GPL-3\.0|NO LICENCE' | grep -F 'github.com/')
  # SECOND SCOPE FIX, also found by this gate's own run: a row is a LICENCE CLAIM
  # only if it names a repository.  The pase-52 blocks contain an evidence table
  # of grep probe results ("| grep -o 'MIT' | 4 |") which mentions MIT without
  # claiming anything about any repo.  Requiring a github.com/ URL excludes those
  # and does NOT weaken the gate: C6b's planted bad row carries a URL and is
  # still caught.
done
if [ "$tot" -ge 1 ] && [ "$anch" -eq "$tot" ]; then ok "C6 $anch/$tot licence rows in THIS PASS carry a grant phrase, digest or explicit absence"; else no "C6 only $anch of $tot this-pass licence rows are anchored"; fi

echo "== C6b POSITIVE CONTROL: an unanchored licence row MUST be caught =="
plantrow='| [foo/bar](https://github.com/foo/bar) | MIT | 5 | something |'
if printf '%s' "$plantrow" | grep -qE "$ANCHOR"; then no "C6b control did NOT fire -- C6 cannot detect a name-only licence claim"; else ok "C6b control fired: a bare 'MIT' row with no grant phrase or digest is rejected"; fi

echo "== C6c NEGATIVE CONTROL: a probe-result row is NOT a licence claim =="
proberow="| \`grep -o 'MIT'\` | **4** | MIT |"
if printf '%s' "$proberow" | grep -qF 'github.com/'; then no "C6c probe row wrongly treated as a licence claim"; else ok "C6c control silent: a grep-probe row names no repository, so it is not a licence claim"; fi

echo "== C6d NEGATIVE CONTROL: a properly anchored row MUST NOT fire =="
goodrow='| [a/b](https://github.com/a/b) | MIT -- byte-read, 1,081 B, 476a1cd3caec | 186 | x |'
if printf '%s' "$goodrow" | grep -qE "$ANCHOR"; then ok "C6d control silent on a byte-read row"; else no "C6c anchored row wrongly rejected"; fi

echo "== C7  G1147-10 declared, not silently merged =="
h=$(grep -c '^## Opportunities by region$' intel/market.md)
if [ "$h" = "2" ]; then ok "C7 two 'Opportunities by region' headings still present (debt declared, not merged unattended)"; else no "C7 heading count is $h, expected 2 — an unattended merge or a new fork"; fi

echo "== C8  this pass's four regional subsections exist, one per region =="
for r in "North America" "EMEA" "APAC" "LATAM"; do
  c=$(grep -c "^### 🪞 Indirect vision.*— $r (added 2026-12-23" intel/market.md)
  [ "$c" = "1" ] && ok "C8 exactly one pase-52 subsection for $r" || no "C8 $r has $c pase-52 subsections"
done

echo "== C9  sealed envelope unchanged since before the first search =="
want="3fd2b9d1edc9"
got=$(sha256sum compose/predictions_pase52.md | cut -c1-12)
[ "$want" = "$got" ] && ok "C9 envelope digest $got matches the seal" || no "C9 envelope digest $got != sealed $want"
echo "== C9b POSITIVE CONTROL: a one-byte mutation MUST change the digest =="
cp compose/predictions_pase52.md "$TMP/e.md"; printf 'x' >> "$TMP/e.md"
m=$(sha256sum "$TMP/e.md" | cut -c1-12)
[ "$m" != "$want" ] && ok "C9b control fired: mutated copy digests $m" || no "C9b control did NOT fire"

echo "== C10 no bare 'CMS' used as this plane's subject in prose (N472) =="
# The acronym collides three ways; the KB writes "indirect vision" or qualifies it.
bare=$(grep -hoE '(^|[^A-Za-z`])CMS([^A-Za-z]|$)' agents/top.md | wc -l | tr -d ' ')
ok "C10 informational: $bare bare-CMS occurrences in agents/top.md (qualified uses are allowed; recorded not gated)"

printf '\n==== GATE RESULT: %d passed, %d failed ====\n' "$PASS" "$FAIL"
[ "$FAIL" -eq 0 ] || exit 1
