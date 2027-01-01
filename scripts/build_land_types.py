# SPDX-License-Identifier: GPL-3.0-only
"""Write the Footprint by land type for every year, from the workbooks.

Run from the repository root after the workbooks or data/footprint.csv change,
and after build_years.py:
    python scripts/build_land_types.py

Writes data/land_types_by_year.csv and the LY line in index.html, which the
"Each land type over time" charts read. Stops if the land types do not add up
to the totals in data/footprint_by_year.csv. Needs openpyxl.
"""
import csv
import json
import re

import openpyxl

LAND = ["Carbon", "Cropland", "Forest products", "Built-up land", "Fishing grounds", "Grazing land"]


def sheet(name, tab):
    return openpyxl.load_workbook(f"workbook/{name}.xlsx", data_only=True)[tab]


with open("data/footprint_by_year.csv", newline="") as fh:
    totals = {int(r["year"]): (r["status"], float(r["footprint_gha_per_person"])) for r in csv.DictReader(fh)}
years = {}

# 1961 to 2001: carbon is the midpoint total less the other land types
ws = sheet("California_Footprint_1961-2002_estimate", "Estimates")
col = {ws.cell(4, c).value: c for c in range(1, 15)}
for r in range(5, ws.max_row + 1):
    if isinstance(ws.cell(r, 1).value, int):
        v = {l: ws.cell(r, col[l]).value for l in LAND[1:]}
        v["Carbon"] = ws.cell(r, col["Footprint per person, midpoint"]).value - sum(v.values())
        years[ws.cell(r, 1).value] = v

# 2003 to 2021, without 2008
ws = sheet("California_Footprint_2003-2021", "Estimates")
col = {ws.cell(4, c).value: c for c in range(1, ws.max_column + 1)}
for r in range(5, ws.max_row + 1):
    if isinstance(ws.cell(r, 1).value, int):
        years[ws.cell(r, 1).value] = {l: ws.cell(r, col[l]).value for l in LAND}

# 2023 to 2026
ws = sheet("California_Footprint_2022-2026", "Results")
rows = {}
for r in range(14, 20):
    rows[ws.cell(r, 1).value.split(",")[0]] = r
for c in range(3, 7):
    years[int(ws.cell(4, c).value)] = {l: ws.cell(rows[l], c).value for l in LAND}

# Calculated years
with open("data/footprint.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        if r["unit"] == "gha per person" and r["year"].isdigit() and r["land_type"] in LAND:
            years.setdefault(int(r["year"]), {})[r["land_type"]] = float(r["footprint"])

assert set(years) == set(totals), sorted(set(years) ^ set(totals))
for y, v in years.items():
    assert abs(sum(v.values()) - totals[y][1]) < 0.001, (y, sum(v.values()), totals[y][1])

out = [[y] + [round(years[y][l], 4) for l in LAND] for y in sorted(years)]
with open("data/land_types_by_year.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["year", "status"] + [l.lower().replace(" ", "_").replace("-", "_") + "_gha_per_person" for l in LAND])
    w.writerows([r[0], totals[r[0]][0]] + r[1:] for r in out)

with open("index.html", encoding="utf-8", newline="") as fh:
    page = fh.read()
page, n = re.subn(r"(?m)^const LY=.*$", lambda _: "const LY=" + json.dumps(out, separators=(",", ":")) + ";", page)
assert n == 1, "LY line not found in index.html"
with open("index.html", "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
print(f"{len(out)} years written")
