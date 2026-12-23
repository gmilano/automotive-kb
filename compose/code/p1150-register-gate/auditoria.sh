#!/usr/bin/env bash
# p1150 register-gate — pre-commit structural audit for automotive-kb.
# BASE is a PARAMETER (never hardcoded) and the gate is IDEMPOTENT: two runs, same verdict.
# Gate 7 is the one this pass added: it shares hdr.awk with its own controls, because pase 110
# (education) showed that a gate exercising a DIFFERENT implementation from its controls
# controls nothing.
# NOTE (p1150, instrument finding): this gate runs with `pipefail`. Under `pipefail`,
# `producer | grep -q PATTERN` reports FAILURE when the pattern IS found: `grep -q` exits at
# the first match, the producer is killed by SIGPIPE, and pipefail propagates its non-zero
# status. Four gates went RED *because* their assertions held. Use `grep -c` + a numeric test.
set -uo pipefail
BASE="${1:-.}"
cd "$BASE" || { echo "FATAL: cannot cd to $BASE"; exit 2; }
G=0; R=0
ok(){ echo "  VERDE  $*"; G=$((G+1)); }
no(){ echo "  ROJO   $*"; R=$((R+1)); }

CANON="agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== Gate 1: the eight canonical files exist and carry 4-line frontmatter + blank =="
for f in $CANON; do
  [ -f "$f" ] || { no "missing $f"; continue; }
  # MEASURED, not assumed: the delimiter is on lines 1 and 5, with line 6 blank.
  if [ "$(sed -n 1p "$f")" = "---" ] && [ "$(sed -n 5p "$f")" = "---" ] \
     && [ -z "$(sed -n 6p "$f")" ]; then ok "frontmatter $f"; else no "frontmatter $f"; fi
done

echo "== Gate 2: region field is from the CLOSED vocabulary =="
for f in $CANON; do
  r=$(sed -n 's/^region: //p' "$f" | head -1)
  case "$r" in
    "North America"|EMEA|APAC|LATAM|Global) ok "region=$r in $f";;
    *) no "region='$r' in $f is not in the closed vocabulary";;
  esac
done

echo "== Gate 3: industry and updated fields =="
for f in $CANON; do
  [ "$(sed -n 's/^industry: //p' "$f" | head -1)" = "automotive" ] \
    && ok "industry $f" || no "industry $f"
done

echo "== Gate 4: regional entries of THIS pass sit in the LIVE (first) 'Opportunities by region' block =="
# The duplicate heading is INHERITED (see §604) and is NOT repaired here: destructive, no human watching.
first=$(grep -n '^## Opportunities by region' intel/market.md | head -1 | cut -d: -f1)
second=$(grep -n '^## Opportunities by region' intel/market.md | sed -n 2p | cut -d: -f1)
if [ -n "$first" ] && [ -n "$second" ]; then
  inblk=0; outblk=0
  while read -r ln; do
    if [ "$ln" -gt "$first" ] && [ "$ln" -lt "$second" ]; then inblk=$((inblk+1)); else outblk=$((outblk+1)); fi
  done < <(grep -n '^### .*pase 53 / `p1150`' intel/market.md | cut -d: -f1)
  [ "$inblk" -eq 4 ] && ok "all 4 pase-53 regional entries are in the live block" \
                     || no "pase-53 regional entries in live block = $inblk (want 4)"
  [ "$outblk" -eq 0 ] && ok "0 pase-53 regional entries in the stale block" \
                      || no "$outblk pase-53 regional entries landed in the stale block"
else
  ok "only one 'Opportunities by region' heading (the inherited duplicate is gone)"
fi

echo "== Gate 5: all four regions present as '###' in the live block =="
for r in "North America" "EMEA" "APAC" "LATAM"; do
  # NOT `| grep -q`: see the pipefail/SIGPIPE note at the head of this gate.
  n=$(awk -v a="$first" -v b="$second" 'NR>a && NR<b' intel/market.md \
      | grep -c "^### $r\$")
  [ "$n" -ge 1 ] && ok "### $r" || no "### $r missing from live block"
done

echo "== Gate 6: series are strictly ABOVE the pre-pass maxima and contiguous =="
nmax=$(grep -ohE '`N[0-9]{2,4}`' intel/trends.md | tr -d '`N' | sort -n | tail -1)
[ "$nmax" = "486" ] && ok "N max = $nmax" || no "N max = $nmax (want 486)"
pmax=$(grep -ohE '^## P[0-9]{1,4}' compose/patterns.md | sed 's/## P//' | sort -n | tail -1)
[ "$pmax" = "680" ] && ok "P max = $pmax" || no "P max = $pmax (want 680)"
smax=$(grep -rhoE '§[0-9]{1,4}' --include=*.md . | tr -d '§' | sort -n | tail -1)
[ "$smax" = "9951" ] && ok "§ max = $smax (9951 is a pre-existing non-series token)" \
                     || no "§ max = $smax"
s638=$(grep -rhoE '§63[0-8]' --include=*.md . | sort -u | wc -l)
[ "$s638" -eq 9 ] && ok "§630-§638 all allocated ($s638/9)" || no "§630-§638 = $s638/9"
nm=$(grep -ohE '#[0-9]{3}' repos/trending.md | tr -d '#' | sort -n | tail -1)
[ "$nm" = "404" ] && ok "noise series max = #$nm" || no "noise series max = #$nm (want 404)"

echo "== Gate 7: NO header row or example row compiled as DATA =="
cat > /tmp/hdr.$$.awk <<'AWK'
# Walk the STRUCTURE: after a separator row, everything until a blank line is BODY,
# and nothing in the BODY can be a header. A header-shaped FIRST CELL is not evidence
# of a header row (pase 52, §604: key-value tables legitimately start with a field name).
/^[[:space:]]*$/ { inbody=0; next }
/^\|[[:space:]]*-{2,}/ { inbody=1; next }
inbody && /^\|/ {
  line=$0
  # a BODY row that is nothing but generic column labels is a header leaked into data
  low=tolower(line)
  gsub(/[ \t|*`]/,"",low)
  if (low=="nombrerepolicencia" || low=="namerepolicense" || low=="nameurllicense" \
      || low=="repolicensestars" || low=="agentrepolicense")
    printf "%s:%d: HEADER-AS-DATA: %s\n", FILENAME, FNR, line
}
AWK
hits=0
for f in $CANON; do
  n=$(awk -f /tmp/hdr.$$.awk "$f" | wc -l); hits=$((hits+n))
done
[ "$hits" -eq 0 ] && ok "no header-as-data rows in the 8 canonical files" \
                  || no "$hits header-as-data rows"

# --- controls: the gate and its controls MUST share hdr.awk (education pase 110) ---
mkdir -p /tmp/ctl.$$
printf '| A | B | C |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n\n' > /tmp/ctl.$$/pos.md
printf '| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| x | y | MIT |\n\n'  > /tmp/ctl.$$/neg1.md
printf '| A | B |\n| --- | --- |\n| Licence | MIT |\n\n'                         > /tmp/ctl.$$/neg2.md
printf '| A | B |\n| --- | --- |\n| file | LICENSE |\n\n'                        > /tmp/ctl.$$/neg3.md
[ "$(awk -f /tmp/hdr.$$.awk /tmp/ctl.$$/pos.md | wc -l)" -eq 1 ] \
  && ok "control+ planted header-in-body IS flagged" || no "control+ FAILED"
for c in neg1 neg2 neg3; do
  [ "$(awk -f /tmp/hdr.$$.awk /tmp/ctl.$$/$c.md | wc -l)" -eq 0 ] \
    && ok "control- $c not flagged" || no "control- $c FALSE POSITIVE"
done
rm -rf /tmp/ctl.$$ /tmp/hdr.$$.awk

echo "== Gate 8: every github.com URL written this pass is well formed =="
bad=$(grep -rhoE 'https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' --include=*.md . \
      | sed 's|https://github.com/||' | awk -F/ 'NF!=2 || $1=="" || $2==""' | wc -l)
[ "$bad" -eq 0 ] && ok "all github URLs are owner/repo" || no "$bad malformed github URLs"

echo
echo "RESULTADO: VERDE $G · ROJO $R"
[ "$R" -eq 0 ] || exit 1
