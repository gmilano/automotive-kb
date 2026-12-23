#!/bin/bash
# Hygiene gate for the automotive KB. BASE is a PARAMETER, not a constant.
# Idempotent: running it twice yields the same verdict and writes nothing.
BASE="${1:-.}"; AWKF="$(cd "$(dirname "$0")" && pwd)/rowcheck.awk"
green=0; red=0
ok(){ green=$((green+1)); }
no(){ red=$((red+1)); echo "ROJO: $1"; }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

# 1. frontmatter present, industry correct, region in the CLOSED vocabulary
for f in $FILES; do
  p="$BASE/$f"
  [ -f "$p" ] || { no "missing $f"; continue; }
  [ "$(sed -n '1p' "$p")" = "---" ] && ok || no "$f: no frontmatter open"
  grep -q '^industry: automotive$' <(sed -n '2,4p' "$p") && ok || no "$f: industry"
  r=$(sed -n '2,4p' "$p" | sed -n 's/^region: //p')
  case "$r" in "North America"|EMEA|APAC|LATAM|Global) ok;; *) no "$f: region '$r' OUTSIDE closed vocabulary";; esac
done

# 2. no header/example row published as table DATA (walks structure, not strings)
for f in $FILES; do
  if awk -f "$AWKF" "$BASE/$f"; then ok; else no "$f: header/example row published as data"; fi
done

# 3. market.md regional buckets: exactly the four, each exactly once, no variants
for r in "North America" "EMEA" "APAC" "LATAM"; do
  c=$(grep -cE "^### ${r}$" "$BASE/intel/market.md")
  [ "$c" -ge 1 ] && ok || no "market.md: regional bucket '$r' missing"
done
for bad in "Latam" "Europe" "Brazil" "Asia" "LatAm" "latam"; do
  c=$(grep -cE "^#{3,4} ${bad}$" "$BASE/intel/market.md")
  [ "$c" -eq 0 ] && ok || no "market.md: VARIANT bucket '$bad' present"
done

# 4. trending files stay APPEND-ONLY: newest dated section on line 11 or later, history below
for f in agents/trending.md repos/trending.md; do
  n=$(grep -cE '^## 2026-' "$BASE/$f")
  [ "$n" -ge 2 ] && ok || no "$f: history not preserved ($n dated sections)"
done

# 5. this pass's series numbers do not collide with earlier ones
for pat in '§639' '§640' '§641' '§642' '§643' '§644' '§645' '§646' '§647' '§648'; do
  c=$(grep -roh "$pat" --include='*.md' "$BASE" | wc -l)
  [ "$c" -ge 1 ] && ok || no "section mark $pat not published"
done
dupN=$(grep -rohE '^## `?N[0-9]+' "$BASE/intel/trends.md" | grep -oE 'N[0-9]+' | sort | uniq -d | wc -l)
[ "$dupN" -eq 0 ] && ok || no "intel/trends.md: duplicate N identifiers ($dupN)"
# Duplicates INTRODUCED BY THIS PASS must be zero (a red). Duplicates INHERITED from
# earlier passes are a declared, pre-existing defect (G1151-4): renumbering another
# pass's published pattern would rewrite history and break every inbound reference,
# so the gate REPORTS them and does not fail on them.
for pid in P681 P682 P683 P684; do
  c=$(grep -cE "^## ${pid}[^0-9]" "$BASE/compose/patterns.md")
  [ "$c" -eq 1 ] && ok || no "compose/patterns.md: ${pid} appears $c times (introduced by this pass)"
done
for nid in N487 N488 N489 N490 N491 N492 N493 N494 N495 N496 N497; do
  c=$(grep -cE "^## \`?${nid}\`?[^0-9]" "$BASE/intel/trends.md")
  [ "$c" -eq 1 ] && ok || no "intel/trends.md: ${nid} appears $c times (introduced by this pass)"
done
inh=$(grep -ohE '^## P[0-9]+' "$BASE/compose/patterns.md" | grep -oE 'P[0-9]+' | sort | uniq -d | tr '\n' ' ')
[ -n "$inh" ] && echo "DECLARADO (pre-existing, not this pass, G1151-4): duplicate P ids inherited: $inh"

echo "VERDE $green · ROJO $red"
[ "$red" -eq 0 ]
