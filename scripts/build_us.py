# SPDX-License-Identifier: GPL-3.0-only
"""Write the US average for every year from the US accounts extract.

Run from the repository root after source-files/extracts/us_accounts_2026.csv changes:
    python scripts/build_us.py

Writes data/us_by_year.csv and the USY line in index.html, which the comparisons
with the United States read. Land types end in 2023. 2024 and 2025 have totals only.
"""
import csv
import json
import re

LAND = {"Carbon": "carbon", "Cropland": "crop", "Forest products": "forest", "Built-up land": "built",
        "Fishing grounds": "fishing", "Grazing land": "grazing"}

out = []
with open("source-files/extracts/us_accounts_2026.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        pop = float(r["pop_1000_persons"]) * 1000
        per = lambda c: round(float(r[c]) / pop, 4) if r[c] else None
        row = [int(r["year"])] + [per(f"efc_{c}_gha") for c in LAND.values()] + [per("efc_total_gha"), per("biocap_total_gha")]
        assert abs(row[7] - float(r["efc_total_percapita"])) < 0.0151, row
        if row[1] is not None:
            assert abs(sum(row[1:7]) - row[7]) < 0.001, row
        out.append(row)

with open("data/us_by_year.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["year"] + [l.lower().replace(" ", "_").replace("-", "_") + "_gha_per_person" for l in LAND]
               + ["footprint_gha_per_person", "biocapacity_gha_per_person"])
    w.writerows([["" if v is None else v for v in r] for r in out])

with open("index.html", encoding="utf-8", newline="") as fh:
    page = fh.read()
page, n = re.subn(r"(?m)^const USY=.*$", lambda _: "const USY=" + json.dumps(out, separators=(",", ":")) + ";", page)
assert n == 1, "USY line not found in index.html"
with open("index.html", "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
print("US average written for", out[0][0], "to", out[-1][0])
