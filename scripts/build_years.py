# SPDX-License-Identifier: GPL-3.0-only
"""Write the Footprint for every year, from the workbooks.

Run from the repository root after the workbooks change, before build_land_types.py:
    python scripts/build_years.py

Writes data/footprint_by_year.csv and the S line in index.html, which the trend
chart reads. Needs openpyxl.
"""
import csv
import json
import re

import openpyxl

CALCULATED = (1997, 2002, 2008, 2022)


def book(name):
    return openpyxl.load_workbook(f"workbook/{name}.xlsx", data_only=True)


def by_head(ws, row=4):
    """Rows of a yearly sheet as dictionaries, keyed by the headings."""
    heads = [c.value for c in ws[row]]
    return [dict(zip(heads, r)) for r in ws.iter_rows(min_row=row + 1, values_only=True) if isinstance(r[0], int)]


# year: [status, footprint, low, high, separate, biocapacity, population, five-year average, ocean rate held at 1997]
out = {}

early = book("California_Footprint_1961-2002_estimate")
people = {r[0]: r[1] for r in early["Inputs"].iter_rows(min_row=2, values_only=True) if isinstance(r[0], int)}
for r in by_head(early["Estimates"]):
    y = r["Year"]
    if y not in CALCULATED:
        out[y] = ["Estimate", r["Footprint per person, midpoint"], r["Footprint per person, low case"],
                  r["Footprint per person, high case"], None, r["Biocapacity per person"], people[y],
                  r["Footprint, five-year average (1961 to 1996)"] if y < 1997 else None,
                  r["Footprint with the ocean rate held at its 1997 level"]]

for r in by_head(book("California_Footprint_2003-2021")["Estimates"]):
    status = "Calculated, mostly published data" if r["Basis"] == "Freight data for the year" else "Estimate"
    out[r["Year"]] = [status, r["Footprint per person"], r["Low"], r["High"], None, r["Biocapacity per person"],
                      r["Population"], None, r["Footprint with the ocean rate held at its 1997 level"]]

late = book("California_Footprint_2022-2026")["Results"]
rows = {}
for r in late.iter_rows(min_row=1, values_only=True):
    if r[0]:
        rows.setdefault(r[0].split(",")[0].split(":")[0].split(" (")[0], r)
state = {"2023": "Calculated, mostly published data", "2024": "Calculated, mostly published data",
         "2025": "Partly projected", "2026": "Projection"}
for c in range(2, 6):
    total = rows["Total"][c]
    out[int(rows["Year"][c])] = [state[str(rows["Year"][c])], total, rows["Low"][c], rows["High"][c],
                                 rows["Separate estimate"][c], None, round(rows["Footprint"][c] / total * 1e6), None,
                                 rows["Total with the ocean rate held at its 1997 level"][c]]

# Total with the ocean rate of 1997: the share the ocean leaves, as a five-year average
with open("source-files/extracts/ocean_uptake.csv", newline="") as fh:
    share = {int(r["year"]): float(r["ocean_sink_gtc"]) / float(r["fossil_co2_gtc"]) for r in csv.DictReader(fh)}
factor = {}
for y in CALCULATED:
    factor[y] = 1 - sum(share[k] for k in range(y - 2, y + 3)) / 5
with open("source-files/extracts/california_population.csv", newline="") as fh:
    people = {int(r["year"]): int(r["population"]) for r in csv.DictReader(fh)}
for y in CALCULATED:
    s = book(f"SFA_California_{y}")["best_estimate"]
    total, carbon = s["B21"].value, s["B15"].value
    low, high = s["B37"].value, s["C37"].value
    out[y] = ["Calculated", total, low, high, s["G21"].value, s["H21"].value, people[y], None,
              total - carbon + carbon * factor[1997] / factor[y]]

assert sorted(out) == list(range(1961, 2027)), "a year is missing"


def num(v, d=4):
    return None if v is None else round(v, d)


S = [[y, v[0], num(v[1]), num(v[2]), num(v[3]), num(v[4]), num(v[5]), v[6], num(v[7]), num(v[8])] for y, v in sorted(out.items())]
with open("data/footprint_by_year.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["year", "status", "footprint_gha_per_person", "low", "high", "separate_estimate", "biocapacity_gha_per_person",
                "population", "footprint_million_gha", "five_year_average", "footprint_ocean_rate_held_at_1997"])
    w.writerows([r[:8] + [round(r[2] * r[7] / 1e6, 3)] + r[8:] for r in S])

with open("index.html", encoding="utf-8", newline="") as fh:
    page = fh.read()
page, n = re.subn(r"(?m)^const S=.*$", lambda _: "const S=" + json.dumps(S, separators=(",", ":")) + ";", page)
assert n == 1, "S line not found in index.html"
with open("index.html", "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
print(f"{len(S)} years written")
