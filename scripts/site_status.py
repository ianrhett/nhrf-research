"""Report both snapshots without changing the historical workbook."""
import csv
import json
from collections import Counter
from pathlib import Path

data = Path(__file__).resolve().parents[1] / "data"
with (data / "recommendations.csv").open(newline="", encoding="utf8") as f:
    rows = list(csv.DictReader(f))
status = {r["promise_id"]: r["status"] for r in rows}
if len(rows) != len(status) or set(status) != {f"P{i:02d}" for i in range(1, 20)}:
    raise ValueError("Missing, duplicate or unexpected recommendation")
original = Counter(status.values())
with (data / "status_changes.csv").open(newline="", encoding="utf8") as f:
    changes = list(csv.DictReader(f))
for row in changes:
    key = row["promise_id"]
    if status[key] != row["previous_status"] or row["new_status"] not in original:
        raise ValueError(f"Review status change for {key} before applying")
    status[key] = row["new_status"]
print(json.dumps(dict(workbook=original, changes=changes, site=Counter(status.values()),
                      by_id=status), indent=2, sort_keys=True))
