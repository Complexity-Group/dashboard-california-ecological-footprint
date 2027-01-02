# SPDX-License-Identifier: GPL-3.0-only
"""Write the Footprint for every year, from the workbooks.

Run from the repository root after the workbooks change, before build_land_types.py:
    python scripts/build_years.py

Writes data/footprint_by_year.csv, data/biocapacity_by_land_type.csv,
data/us_biocapacity_by_land_type.csv, the biocapacity in data/footprint.csv, and the S
and D lines in index.html, which the charts read. Biocapacity comes from
workbook/California_Biocapacity_1961-2026.xlsx. Needs openpyxl.
"""
import csv
import json
import re

import openpyxl

CALCULATED = (1997, 2002, 2008, 2022)
# 1977 and 1993 have their own calculations, with food, wood and land adjusted from 1997
EARLY = {1977: "Calculated, partly adjusted from 1993 and 1997", 1993: "Calculated, partly adjusted from 1997"}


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
        out[y] = [EARLY.get(y, "Estimate"), r["Footprint per person, midpoint"], r["Footprint per person, low case"],
                  r["Footprint per person, high case"], None, None, people[y],
                  r["Footprint, five-year average (1961 to 1992)"] if y < 1993 else None,
                  r["Footprint with the ocean rate held at its 1997 level"]]

for r in by_head(book("California_Footprint_2003-2021")["Estimates"]):
    status = "Calculated, mostly published data" if r["Basis"] == "Freight data for the year" else "Estimate"
    out[r["Year"]] = [status, r["Footprint per person"], r["Low"], r["High"], None, None,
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
    out[y] = ["Calculated", total, low, high, s["G21"].value, None, people[y], None,
              total - carbon + carbon * factor[1997] / factor[y]]

assert sorted(out) == list(range(1961, 2027)), "a year is missing"

# Biocapacity by land type
LAND = {"Cropland": "cropland", "Forest": "forest_products", "Built-up land": "built_up_land",
        "Fishing grounds": "fishing_grounds", "Grazing land": "grazing_land"}
SAME = "Same supply every year"


def grazing(y):
    """Status of grazing land: a survey every five years, 1982 to 2017."""
    if y < 1982:
        return "Held at 1982"
    if y > 2017:
        return "Held at 2017"
    return "Calculated from a survey for the year" if (y - 1982) % 5 == 0 else "Estimate"

bio = {r["Year"]: r for r in by_head(book("California_Biocapacity_1961-2026")["Results"])}
assert sorted(bio) == sorted(out), "biocapacity and Footprint cover different years"
for y, v in out.items():
    assert abs(bio[y]["Population"] - v[6]) < 1, f"population differs in {y}"
    v[5] = bio[y]["Total, gha per person"]


def write(name, head, rows):
    with open(f"data/{name}.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


write("biocapacity_by_land_type",
      ["year", "status"] + [f"{k}_gha_per_person" for k in LAND.values()] + ["total_gha_per_person", "low", "high"]
      + [f"{k}_status" for k in LAND.values()] + ["total_with_measured_forest_growth_gha_per_person", "biocapacity_million_gha"],
      [[y, r["Basis"]] + [round(r[f"{k}, gha per person"], 4) for k in [*LAND, "Total", "Low", "High"]]
       + [r["Basis"], SAME, {"Calculated": "Calculated"}.get(out[y][0], "Estimate" if y < 2022 else "Held at 2022"), SAME, grazing(y)]
       + [round(r["Total with measured forest growth, gha per person"], 4), round(r["Total, million gha"], 3)]
       for y, r in sorted(bio.items())])

with open("source-files/extracts/us_accounts_2026.csv", newline="") as fh:
    us = list(csv.DictReader(fh))
short = {"Cropland": "crop", "Forest": "forest", "Built-up land": "built", "Fishing grounds": "fishing", "Grazing land": "grazing"}
write("us_biocapacity_by_land_type",
      ["year", "status"] + [f"{k}_gha_per_person" for k in LAND.values()] + ["total_gha_per_person"],
      [[r["year"], "Published" if r["biocap_crop_gha"] else "Published early estimate, total only"]
       + [round(float(r[f"biocap_{k}_gha"]) / float(r["pop_1000_persons"]) / 1000, 4) if r[f"biocap_{k}_gha"] else ""
          for k in [*short.values(), "total"]] for r in us])

with open("data/footprint.csv", newline="") as fh:
    table = list(csv.reader(fh))
for r in table[1:]:
    if r[0].isdigit() and r[2] != "Carbon":
        b, name = bio[int(r[0])], "Forest" if r[2] == "Forest products" else r[2]
        r[5] = round(b[f"{name}, gha per person"], 4) if r[1] == "gha per person" else round(
            b["Built-up land with hydropower, million gha" if name == "Built-up land" else f"{name}, million gha"], 3)
with open("data/footprint.csv", "w", newline="") as fh:
    csv.writer(fh, lineterminator="\n").writerows(table)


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
m = re.search(r"(?m)^const D=(.*);", page)
D = json.loads(m.group(1))
for y, d in D.items():
    for name, v in d["land"].items():
        if name != "Carbon":
            v[2] = round(bio[int(y)][f"{'Forest' if name == 'Forest products' else name}, gha per person"], 4)
page = page[:m.start(1)] + json.dumps(D, separators=(",", ":")) + page[m.end(1):]
with open("index.html", "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
print(f"{len(S)} years written")
