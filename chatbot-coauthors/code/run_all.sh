set -e
cd "$(dirname "$0")"
for r in "2018-01-01 2024-06-30 early" "2024-07-01 2024-12-31 24h2" "2025-01-01 2025-06-30 25h1" "2025-07-01 2025-12-31 25h2" "2026-01-01 2026-06-30 26h1" "2026-07-01 2026-12-31 26h2"; do
  set -- $r
  python3 fetch.py "resource_type.type:publication AND consciousness AND quantum AND created:[$1 TO $2]" "cq_$3.jsonl" 2>&1 | tail -1
done
wc -l cq_*.jsonl
