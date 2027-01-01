"""Write California's CO2 by sector for every year of the state inventory into the page.

Run from the repository root after the inventory file changes:
    python scripts/build_co2.py

Reads source-files/nc-ghg_inventory_ipcc_all_00-24.xlsx (2026 Edition, CO2 rows of the
included emissions). Writes data/co2_by_sector.csv and the CO2 line in index.html.
"""
import csv
import json
import re

import openpyxl

SECTORS = ["Transportation", "Industry", "Imported electricity", "In-state electricity", "Homes", "Commercial", "Farm fuel use"]
YEARS = list(range(2000, 2025))


def sector(level3, detail):
    """The sector of one row of the inventory, from its IPCC group and its description."""
    if level3.startswith("1A3 "):
        return "Transportation"
    if detail.startswith("Imported Electricity"):
        return "Imported electricity"
    if detail.startswith("In State Generation"):
        return "In-state electricity"
    if detail.startswith("Household Use"):
        return "Homes"
    if detail.startswith("Ag Energy Use") or level3.startswith("3C2"):
        return "Farm fuel use"
    if level3.startswith("1A4 ") or detail.startswith("CHP: Commercial"):
        return "Commercial"
    return "Industry"


sheet = openpyxl.load_workbook("source-files/nc-ghg_inventory_ipcc_all_00-24.xlsx", read_only=True, data_only=True)["Included emissions"]
rows = list(sheet.iter_rows(values_only=True))
col = {str(h): i for i, h in enumerate(rows[3]) if h}
out = {s: [0.0] * len(YEARS) for s in SECTORS}
for r in rows[4:]:
    if r[col["GHG"]] == "CO2":
        s = sector(str(r[col["IPCC Level 3"]]), str(r[col["Sector & Activity Details"]]))
        for i, y in enumerate(YEARS):
            v = r[col[str(y)]]
            out[s][i] += v if isinstance(v, (int, float)) else 0

with open("data/co2_by_sector.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["sector"] + [f"{y}_mt_co2" for y in YEARS])
    for s in SECTORS:
        w.writerow([s] + [round(v, 2) for v in out[s]])

with open("index.html", encoding="utf-8", newline="") as fh:
    page = fh.read()
line = "const CO2=" + json.dumps([[s] + [round(v, 2) for v in out[s]] for s in SECTORS], separators=(",", ":")) + ";"
page, n = re.subn(r"(?m)^const CO2=.*$", lambda _: line, page)
assert n == 1, "CO2 line not found in index.html"
with open("index.html", "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
print("CO2 by sector written,", YEARS[0], "to", YEARS[-1])
