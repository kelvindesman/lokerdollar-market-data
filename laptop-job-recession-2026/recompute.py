"""Recompute the three versions of the headline from the CSV. Standard library only.

Run: python3 recompute.py
"""

import csv
from pathlib import Path

CSV = Path(__file__).with_name("laptop-job-recession-indonesia-2026.csv")

with CSV.open(newline="") as f:
    rows = [r for r in csv.DictReader(f) if r["table"] == "software_share_by_site"]


def by_site(first, last):
    """{site: (software share of ads in %, number of ads)} for the years given."""
    totals = {}
    for r in rows:
        if first <= int(r["period"]) <= last:
            share, ads = totals.get(r["series"], (0.0, 0))
            n = int(r["ads"])
            totals[r["series"]] = (share + float(r["value"]) * n, ads + n)
    return {site: (s / n, n) for site, (s, n) in totals.items()}


before = by_site(2019, 2022)
after = by_site(2024, 2026)


def weighted(shares, weights):
    return sum(shares[s][0] * weights[s] for s in shares) / sum(weights.values())


equal = {s: 1 for s in before}
early = {s: n for s, (_, n) in before.items()}
late = {s: n for s, (_, n) in after.items()}

versions = [
    ("Each site counts equally", equal, equal),
    ("Each ad counts equally", early, late),
    ("Sites weighted by 2019-22 ads", early, early),
]

for site in before:
    print(f"{site:<30} {before[site][0]:5.1f}% -> {after[site][0]:4.1f}%")
print()
for name, w1, w2 in versions:
    a, b = weighted(before, w1), weighted(after, w2)
    print(f"{name:<30} {a:5.1f}% -> {b:4.1f}%   fall of {100 * (1 - b / a):.0f}%")
print(f"\nAds compared: {sum(early.values()) + sum(late.values()):,}")
