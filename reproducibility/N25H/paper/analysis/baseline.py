"""Split changes by the pre-existing N13T score and target status.

Run from the paper folder. The output is descriptive of these two submissions.
No inference about independent draws is implied. Uses only the Python stdlib.
"""

import csv
import io
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "tables" / "baseline.csv"
HEADER = [
    "group",
    "start",
    "n",
    "improved",
    "tied",
    "regressed",
    "n13t",
    "n25h",
    "change",
]


def classify(r):
    x = float(r["N13T"])
    return "full" if x == 1 else "zero" if x == 0 else "partial"


def recompute():
    with (ROOT / "tables/tasks.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if (
        len({(r["suite"], r["position"]) for r in rows}) != len(rows)
        or len(rows) != 210
    ):
        raise ValueError("Expected 210 unique tasks")
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(HEADER)
    changes = []
    counts = []
    for group in ("targeted", "retained"):
        for start in ("zero", "partial", "full"):
            sub = [
                r
                for r in rows
                if (r["plan"] == "retained") == (group == "retained")
                and classify(r) == start
            ]
            a, b = [[float(r[model]) for r in sub] for model in ("N13T", "N25H")]
            if any(not 0 <= y <= 1 for y in a + b):
                raise ValueError("Invalid fractional task score")
            diff = [v - u for u, v in zip(a, b)]
            da = math.fsum(diff)
            counts.append(len(sub))
            changes.append(da)
            result = [
                len(sub),
                sum(x > 0 for x in diff),
                diff.count(0),
                sum(x < 0 for x in diff),
            ]
            values = [f"{v:.4f}" for v in [math.fsum(a), math.fsum(b), da]]
            writer.writerow([group, start, *result, *values])
    if counts != [22, 6, 0, 31, 9, 142] or not math.isclose(sum(changes[:3]), 17.0):
        raise ValueError("Unexpected baseline composition")
    if round(sum(changes[3:]), 4) != -7.0417 or round(changes[-1], 4) != -8.3333:
        raise ValueError("Unexpected score movement")
    return output.getvalue()


if __name__ == "__main__":
    data = recompute()
    if sys.argv[1:] == ["--write"]:
        OUTPUT.write_bytes(data.encode())
    elif sys.argv[1:]:
        raise SystemExit("Only the optional --write flag is accepted")
    if OUTPUT.read_text(encoding="utf-8") != data:
        raise SystemExit("Baseline table disagrees with tasks.csv")
    print(data, end="")
