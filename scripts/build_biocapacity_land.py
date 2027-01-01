# SPDX-License-Identifier: GPL-3.0-only
"""Write biocapacity by land type for every year into the page.

Run from the repository root after build_years.py, which writes the two data files:
    python scripts/build_biocapacity_land.py

Writes the BL (California) and USB (US average, 1961 to 2023) lines in index.html,
which the "Each land type over time" charts and the US comparisons read.
"""
import csv
import json
import re

LAND = ["cropland", "forest_products", "built_up_land", "fishing_grounds", "grazing_land"]



def read(name):
    out = []
    with open(f"data/{name}.csv", newline="") as fh:
        for r in csv.DictReader(fh):
            v = [float(r[c + "_gha_per_person"]) if r[c + "_gha_per_person"] else None for c in LAND]
            if None in v:
                continue
            assert abs(sum(v) - float(r["total_gha_per_person"])) < 0.001, r
            out.append([int(r["year"]), None] + [round(x, 4) for x in v])
    return out


lines = {"BL": read("biocapacity_by_land_type"), "USB": read("us_biocapacity_by_land_type")}
assert [r[0] for r in lines["BL"]] == list(range(1961, 2027)), "one row per year, 1961 to 2026"
assert [r[0] for r in lines["USB"]] == list(range(1961, 2024)), "one row per year, 1961 to 2023"

with open("index.html", encoding="utf-8", newline="") as fh:
    page = fh.read()
for name, rows in lines.items():
    page, n = re.subn(rf"(?m)^const {name}=.*$", lambda _: f"const {name}=" + json.dumps(rows, separators=(",", ":")) + ";", page)
    assert n == 1, f"{name} line not found in index.html"
with open("index.html", "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
print("Biocapacity by land type written")
