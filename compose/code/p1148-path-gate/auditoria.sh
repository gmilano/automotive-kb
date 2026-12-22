#!/usr/bin/env bash
# p1148 / pase 51 — pre-commit hygiene audit for the automotive KB.
# Written AND EXECUTED before the commit. Exit non-zero on any hard failure.
# Usage: bash compose/code/p1148-path-gate/auditoria.sh <repo-root>
#
# New in this pass: gate 8, the LICENCE-PATH GLOB. pase 49 fixed the licence
# ADJUDICATOR (title-line read) and left the path ENUMERATION broken; this pass
# measured a 21.4 % disagreement rate between the API and a six-path byte-read,
# of which two thirds were REAL grants at unconventional paths (§608).
set -uo pipefail
ROOT="${1:-.}"; cd "$ROOT" || exit 2
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md compose/predictions_pase51.md"
FAIL=0; note(){ printf '%s\n' "$*"; }; bad(){ printf '🔴 FAIL  %s\n' "$*"; FAIL=1; }; ok(){ printf '🟢 ok    %s\n' "$*"; }

note "== 1. frontmatter: 3 keys, closed region vocabulary, today's date =="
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
n=0; for f in $FILES; do [ -n "$(tail -c1 "$f")" ] && bad "$f: no trailing newline" || n=$((n+1)); done
ok "trailing newline $n/$(echo $FILES | wc -w)"

note "== 3. table gate: every header-shaped row is followed by a separator =="
susp=0
for f in $FILES; do
  while IFS= read -r ln; do
    nxt=$(sed -n "$((ln+1))p" "$f")
    case "$nxt" in \|*---*|\|*:--*) ;; *) echo "   ⚠️  $f:$ln header-shaped row NOT followed by separator"; susp=$((susp+1));; esac
  done < <(grep -nE '^\|[[:space:]]*(Nombre|Name|Repo|Repository|Licencia|License|Licence|Token|Agent|Instrument|Region|#|v|Question|Platform tier|Artefact|Claim)[[:space:]]*\|' "$f" | cut -d: -f1)
done
# Inherited false-positive classes, both already characterised: education's (real
# headers + separators) and pase 50's (ROW LABELS in key-value tables). Any
# candidate printed above must be inspected, not assumed.
[ "$susp" -eq 0 ] && ok "0 header-shaped rows compiled as data" || note "   ⚠️  $susp candidate(s) — inspect before commit"

note "== 4. the four regional splices, exactly once each, inside the LIVE Opportunities block =="
TAG='(pase 51 / `p1148`) — on-board emission monitoring (OBM) plane'
ob=$(grep -c '^## Opportunities by region$' intel/market.md)
if [ "$ob" -eq 1 ]; then ok "exactly 1 '## Opportunities by region'"
else
  note "   ⚠️  G1147-10 STILL OPEN: $ob 'Opportunities by region' headings (inherited: $(git show HEAD:intel/market.md | grep -c '^## Opportunities by region$') in HEAD). Not fixed — destructive, see §604/§613."
  b1=$(grep -n '^## Opportunities by region$' intel/market.md | head -1 | cut -d: -f1)
  b2=$(grep -n '^## Opportunities by region$' intel/market.md | sed -n 2p | cut -d: -f1)
  inlive=$(awk -v a="$b1" -v b="$b2" 'NR>a && NR<b' intel/market.md | grep -cF "$TAG")
  prior=$(awk -v a="$b1" -v b="$b2" 'NR>a && NR<b' intel/market.md | grep -c 'pase 50 / `p1147`\|pase 49 / `p1142`')
  if [ "$inlive" -eq 4 ] && [ "$prior" -gt 0 ]; then ok "all 4 pase-51 entries are in the LIVE block (which also holds $prior prior-pass entries)"
  else bad "pase-51 entries misplaced: $inlive of 4 in the live block"; fi
fi
c=$(grep -cF "$TAG" intel/market.md)
[ "$c" -eq 4 ] && ok "4 regional pase-51 entries present" || bad "expected 4 regional entries, found $c"
note "   NOTE: this KB has FOUR regions and deliberately no 'Global' block (measured, 41 passes)."

note "== 5. N-identifier count matches the banner =="
n=$(grep -ohE '`N[0-9]{2,4}`' intel/trends.md | sort -u | wc -l)
b=$(sed -n '9p' intel/trends.md | grep -oP '\*\*\K[0-9]+(?= distinct)')
[ "$n" = "$b" ] && ok "banner $b == measured $n" || bad "banner $b != measured $n"

note "== 6. append-only files really PREPEND (dates must descend) =="
for f in agents/trending.md repos/trending.md; do
  d=$(grep -oE '^## 20[0-9]{2}-[0-9]{2}-[0-9]{2}' "$f" | awk '{print $2}')
  s=$(printf '%s\n' "$d" | sort -r)
  [ "$d" = "$s" ] && ok "$f: dates descend (newest on top)" || bad "$f: date order broken — append-only violated"
done

note "== 7. liveness of every github slug on ADDED lines (git ls-remote, NOT curl -sI) =="
slugs=$(git diff -U0 -- $FILES | grep '^+' | grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's#github.com/##;s/[.),]*$//' | sort -u)
live=0; dead=0
for s in $slugs; do
  if git ls-remote "https://github.com/$s" HEAD >/dev/null 2>&1; then live=$((live+1)); else echo "   🔴 DEAD: $s"; dead=$((dead+1)); fi
done
[ "$dead" -eq 0 ] && ok "$live/$live added slugs live" || bad "$dead dead slug(s) of $((live+dead))"
if git ls-remote "https://github.com/gmilano/repo-inventado-control-p1148" HEAD >/dev/null 2>&1
  then bad "invented control RESOLVED — instrument is not discriminating"; else ok "invented control dead (instrument discriminates)"; fi

note "== 8. 🆕 LICENCE-PATH GLOB: API grant vs byte-read, disagreement is a SIGNAL not a verdict (§608) =="
PATHS="LICENSE LICENSE.md LICENSE.txt LICENSE.rst license license.md license.txt licence LICENCE LICENCE.md COPYING COPYING.md COPYING.txt LICENSE-CODE.txt LICENSE-MIT MIT-LICENSE LICENSE.GPL gpl-3.0.txt"
dis=0; chk=0
for s in $slugs; do
  case "$s" in */) continue;; esac
  api=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.items[0].license.spdx_id // "NONE"' 2>/dev/null)
  [ -z "$api" ] && continue
  br=$(git ls-remote --symref "https://github.com/$s" HEAD 2>/dev/null | grep -oE 'refs/heads/[A-Za-z0-9._/-]+' | head -1 | sed 's#refs/heads/##')
  [ -z "$br" ] && continue
  found=""
  for p in $PATHS; do
    if curl -sf -o /dev/null "https://raw.githubusercontent.com/$s/$br/$p"; then found="$p"; break; fi
  done
  chk=$((chk+1))
  if [ "$api" != "NONE" ] && [ -z "$found" ]; then echo "   ⚠️  DISAGREE $s: API=$api, no file on $(echo $PATHS | wc -w) paths — PROBE FURTHER before writing a licence"; dis=$((dis+1)); fi
  if [ "$api" = "NONE" ] && [ -n "$found" ]; then echo "   ⚠️  DISAGREE $s: API=NONE but a licence file EXISTS at $found"; dis=$((dis+1)); fi
done
note "   $chk slugs cross-checked, $dis disagreement(s)"
[ "$dis" -eq 0 ] && ok "API and byte-read agree on every added slug" || note "   ⚠️  disagreements are DECLARED in §608/§613, not silently resolved"

note "== 9. sealed envelope unchanged since it was sealed =="
SEAL=/tmp/claude-0/-home-user-globant-kb/304a0cb0-1cba-5d04-a020-ecb167888318/scratchpad/sealed_p1148.md
if [ -f "$SEAL" ]; then cmp -s "$SEAL" compose/predictions_pase51.md && ok "envelope byte-identical to the out-of-repo copy" || bad "ENVELOPE CHANGED after sealing"; else note "   ⚠️ seal copy absent — cannot verify"; fi

echo; [ "$FAIL" -eq 0 ] && echo "✅ AUDIT GREEN" || echo "🔴 AUDIT RED"; exit "$FAIL"
