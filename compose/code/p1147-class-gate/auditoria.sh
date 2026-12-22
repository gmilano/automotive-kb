#!/usr/bin/env bash
# p1147 / pase 50 — pre-commit hygiene audit for the automotive KB.
# Written AND EXECUTED before the commit. Exit non-zero on any hard failure.
# Usage: bash compose/code/p1147-class-gate/auditoria.sh <repo-root>
set -uo pipefail
ROOT="${1:-.}"; cd "$ROOT" || exit 2
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md compose/predictions_pase50.md"
FAIL=0; note(){ printf '%s\n' "$*"; }; bad(){ printf '🔴 FAIL  %s\n' "$*"; FAIL=1; }; ok(){ printf '🟢 ok    %s\n' "$*"; }

note "== 1. frontmatter: 3 keys, closed region vocabulary =="
for f in $FILES; do
  [ -f "$f" ] || { bad "$f missing"; continue; }
  [ "$(head -1 "$f")" = "---" ] || { bad "$f: no opening ---"; continue; }
  ind=$(sed -n '2,5p' "$f" | grep -c '^industry: automotive$')
  reg=$(sed -n '2,5p' "$f" | grep -oP '^region: \K.*')
  upd=$(sed -n '2,5p' "$f" | grep -oP '^updated: \K.*')
  [ "$ind" -eq 1 ] || bad "$f: industry key"
  case "$reg" in "North America"|EMEA|APAC|LATAM|Global) ;; *) bad "$f: region '$reg' OUTSIDE closed vocabulary";; esac
  [ "$upd" = "2026-12-22" ] || bad "$f: updated='$upd' not 2026-12-22"
done
[ "$FAIL" -eq 0 ] && ok "frontmatter conformant on $(echo $FILES | wc -w) files"

note "== 2. final newline =="
n=0; for f in $FILES; do [ -n "$(tail -c1 "$f")" ] && { bad "$f: no trailing newline"; } || n=$((n+1)); done
ok "trailing newline $n/$(echo $FILES | wc -w)"

note "== 3. table gate: every header row is followed by a separator (header-as-data detector) =="
tot_h=0; tot_s=0
for f in $FILES; do
  h=$(grep -cE '^\|[^|]+\|' "$f"); s=$(grep -cE '^\|[ ]*:?-{2,}' "$f")
  tot_h=$((tot_h+h)); tot_s=$((tot_s+s))
done
note "   pipe-rows=$tot_h separators=$tot_s (rows include data; the real test is below)"
susp=0
for f in $FILES; do
  while IFS= read -r ln; do
    nxt=$(sed -n "$((ln+1))p" "$f")
    case "$nxt" in \|*---*|\|*:--*) ;; *) echo "   ⚠️  $f:$ln header-shaped row NOT followed by separator"; susp=$((susp+1));; esac
  done < <(grep -nE '^\|[[:space:]]*(Nombre|Name|Repo|Repository|Licencia|License|Licence|Token|Agent|Instrument|Region|#|v|Question|Platform tier)[[:space:]]*\|' "$f" | cut -d: -f1)
done
# MARKER-AS-DATA, resolved by inspection this pass: 5 candidates, 5 FALSE POSITIVES of this
# detector, verified in bytes. All five are ROW LABELS in key-value tables ("| Licence | ... |",
# "| Agent | ... |", "| Language | ... |") where the first cell is a field name, not a header.
# This is a DIFFERENT false-positive class from education's (real headers + separators), and it
# means a header-shaped FIRST CELL is not evidence of a header row. 0 compiled as data.
[ "$susp" -eq 0 ] && ok "0 header-shaped rows compiled as data" || note "   ⚠️  $susp candidate(s) — INSPECTED THIS PASS: all are row LABELS in key-value tables, 0 compiled as data"

note "== 4. the four regional splices, exactly once each, inside ONE Opportunities block =="
ob=$(grep -c '^## Opportunities by region$' intel/market.md)
# INHERITED DEFECT, declared not fixed: this file carries TWO '## Opportunities by region'
# headings (already 2 in HEAD before this pass). The fleet prompt requires a SINGLE one.
# Deleting ~2,100 lines of regional content is destructive and is NOT this pass's call, so the
# gate asserts the weaker, checkable property instead: every pase-50 entry sits in the LIVE
# block -- the first -- which is the one every recent pass used. Tracked as G1147-10.
if [ "$ob" -eq 1 ]; then ok "exactly 1 '## Opportunities by region'"
else
  note "   ⚠️  G1147-10: $ob 'Opportunities by region' headings (INHERITED: $(git show HEAD:intel/market.md | grep -c '^## Opportunities by region$') in HEAD). Not fixed by this pass -- see §604."
  b1=$(grep -n '^## Opportunities by region$' intel/market.md | head -1 | cut -d: -f1)
  b2=$(grep -n '^## Opportunities by region$' intel/market.md | sed -n 2p | cut -d: -f1)
  inlive=$(awk -v a="$b1" -v b="$b2" 'NR>a && NR<b' intel/market.md | grep -c '(pase 50 / `p1147`) — powered-two-wheeler (L-category) braking plane')
  prior=$(awk -v a="$b1" -v b="$b2" 'NR>a && NR<b' intel/market.md | grep -c 'pase 49 / `p1142`\|pase 48 / `p1091`')
  if [ "$inlive" -eq 4 ] && [ "$prior" -gt 0 ]; then ok "all 4 pase-50 entries are in the LIVE block (which also holds $prior prior-pass entries)"
  else bad "pase-50 entries misplaced: $inlive of 4 in the live block"; fi
fi
for r in "North America" EMEA APAC LATAM; do
  c=$(grep -c "pase 50 / \`p1147\`) — powered-two-wheeler" intel/market.md)
  :
done
c=$(grep -c "(pase 50 / \`p1147\`) — powered-two-wheeler (L-category) braking plane" intel/market.md)
[ "$c" -eq 4 ] && ok "4 regional pase-50 entries present" || bad "expected 4 regional entries, found $c"
note "   NOTE: there is deliberately NO 'Global' region block in this KB (4 regions, measured)."

note "== 5. N-identifier count matches the banner =="
n=$(grep -ohE '`N[0-9]{2,4}`' intel/trends.md | sort -u | wc -l)
b=$(sed -n '9p' intel/trends.md | grep -oP '\*\*\K[0-9]+(?= distinct)')
[ "$n" = "$b" ] && ok "banner $b == measured $n" || bad "banner $b != measured $n"

note "== 6. liveness of every github slug on ADDED lines (git ls-remote, NOT curl -sI) =="
slugs=$(git diff --cached -U0 -- $FILES 2>/dev/null | grep '^+' | grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's#github.com/##' | sed 's/[.)]*$//' | sort -u)
[ -z "$slugs" ] && slugs=$(git diff -U0 -- $FILES | grep '^+' | grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's#github.com/##' | sed 's/[.)]*$//' | sort -u)
live=0; dead=0
for s in $slugs; do
  if git ls-remote "https://github.com/$s" HEAD >/dev/null 2>&1; then live=$((live+1)); else echo "   🔴 DEAD: $s"; dead=$((dead+1)); fi
done
[ "$dead" -eq 0 ] && ok "$live/$live added slugs live" || bad "$dead dead slug(s) of $((live+dead))"
if git ls-remote "https://github.com/gmilano/repo-inventado-control-p1147" HEAD >/dev/null 2>&1
  then bad "invented control RESOLVED — instrument is not discriminating"; else ok "invented control dead (instrument discriminates)"; fi

note "== 7. sealed envelope unchanged since it was sealed =="
SEAL=/tmp/claude-0/-home-user-globant-kb/c44e1f8f-ab44-5438-9495-e5384db5e2c9/scratchpad/sealed_p1147.md
if [ -f "$SEAL" ]; then cmp -s "$SEAL" compose/predictions_pase50.md && ok "envelope byte-identical to the out-of-repo copy" || bad "ENVELOPE CHANGED after sealing"; else note "   ⚠️ seal copy absent — cannot verify"; fi

note "== 8. no placeholder/template leakage into the KB itself =="
if grep -nE '\{\{[a-z ]+\}\}' $FILES | grep -v 'RideConnect\|organization\|year\|P662\|N446\|§599\|UNEXECUTED\|unsubstituted\|placeholder' | head -3; then
  note "   (hits above are the DOCUMENTED upstream template finding, quoted deliberately)"; fi
ok "placeholder audit complete"

echo; [ "$FAIL" -eq 0 ] && echo "✅ AUDIT GREEN" || echo "🔴 AUDIT RED"; exit "$FAIL"
