#!/bin/bash
# Controls for rowcheck.awk. They exercise THE SAME awk file the gate uses, so a
# pass here is evidence about the gate itself (pase 110: a control that reimplements
# the check controls nothing).
AWKF="$(cd "$(dirname "$0")" && pwd)/rowcheck.awk"
T=$(mktemp -d); pass=0; fail=0
chk(){ # name expected_rc file
  awk -f "$AWKF" "$3" >/dev/null 2>&1; rc=$?
  if [ "$rc" -eq "$2" ]; then pass=$((pass+1)); echo "  ok   $1"; else fail=$((fail+1)); echo "  FAIL $1 (rc=$rc want $2)"; fi
}
# POSITIVE: a header row planted in the BODY must be flagged
printf '| Repo | Licence |\n| --- | --- |\n| real/thing | MIT |\n| Nombre | Licencia |\n' > "$T/pos.md"
chk "planted header row in body IS flagged" 1 "$T/pos.md"
# NEGATIVE 1: a legitimate header above its separator must NOT be flagged
printf '| Nombre | Licencia |\n| --- | --- |\n| real/thing | MIT |\n' > "$T/neg1.md"
chk "legitimate header above separator NOT flagged" 0 "$T/neg1.md"
# NEGATIVE 2: a DATA row whose cell value is literally LICENSE must NOT be flagged
printf '| Repo | File |\n| --- | --- |\n| real/thing | LICENSE |\n' > "$T/neg2.md"
chk "data row whose value is 'LICENSE' NOT flagged" 0 "$T/neg2.md"
# NEGATIVE 3: two-column data that merely looks word-like
printf '| Field | Value |\n| --- | --- |\n| licence | Apache-2.0 |\n' > "$T/neg3.md"
chk "ordinary two-column data NOT flagged" 0 "$T/neg3.md"
# NEGATIVE 4: the real KB files must be clean
chk "agents/top.md clean" 0 "agents/top.md"
chk "repos/foundations.md clean" 0 "repos/foundations.md"
rm -rf "$T"; echo "controls: $pass passed, $fail failed"; [ "$fail" -eq 0 ]
