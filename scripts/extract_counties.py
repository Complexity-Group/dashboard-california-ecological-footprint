# SPDX-License-Identifier: GPL-3.0-only
"""Add up the county agricultural commissioners' reports for crops the state statistics leave out.

    python scripts/extract_counties.py FOLDER

FOLDER holds the yearly CSV files, 1980 to 2020, from the USDA NASS page listed in
source-files/README.md. Writes source-files/extracts/california_county_crop_reports.csv.
Production is in short tons in the reports and in tonnes here.
"""
import csv
import sys
from pathlib import Path

CROPS = {
    "Safflower seed": ("SAFFLOWER", "SAFFLOWER SEED PLANTING"),
    "Sunflower seed": ("SUNFLOWER SEED", "SUNFLOWER SEED PLANTING"),
    "Sorghum": ("SORGHUM GRAIN",),
    "Pumpkins, squash and gourds": ("PUMPKINS", "SQUASH"),
    "Pasture, irrigated": ("PASTURE IRRIGATED",),
    "Pasture, range": ("PASTURE RANGE",),
}
TONNES = 0.90718474
HECTARES = 0.40468564


def number(text):
    try:
        return float(text.replace(",", ""))
    except ValueError:
        return 0.0


found = {}
for path in sorted(Path(sys.argv[1]).glob("*.csv")):
    with open(path, encoding="latin-1", newline="") as fh:
        for r in csv.reader(fh):
            r = [x.strip() for x in r]
            if len(r) < 11 or not r[0].isdigit():
                continue
            for crop, names in CROPS.items():
                if r[2] in names:
                    kind = "state" if "total" in r[4].lower() else "county"
                    t = found.setdefault((crop, int(r[0]), r[2]), {}).setdefault(kind, [0, 0])
                    t[0] += number(r[5])
                    t[1] += number(r[7])
rows = {}
for (crop, year, _), t in found.items():
    acres, tons = t.get("county") or t["state"]
    if t.get("state", [0, 0])[1] and abs(t["state"][1] - tons) > 0.02 * t["state"][1]:
        print("county rows and state total differ:", crop, year, t)
    r = rows.setdefault((crop, year), [0, 0])
    r[0] += acres
    r[1] += tons
with open("source-files/extracts/california_county_crop_reports.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["year", "crop", "hectares", "tonnes"])
    for (crop, year), (acres, tons) in sorted(rows.items()):
        w.writerow([year, crop, round(acres * HECTARES), "" if crop.startswith("Pasture") else round(tons * TONNES)])
print(len(rows), "rows")
