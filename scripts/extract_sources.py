"""Cut the California, US and world figures the workbooks use out of the publishers' files.

Usage: python scripts/extract_sources.py DOWNLOADS

DOWNLOADS is a folder with the files listed in source-files/README.md, saved
under the names given there. Results go to source-files/extracts/. Needs pandas and openpyxl.
"""
import csv
import html
import re
import sys
from pathlib import Path

import openpyxl
import pandas as pd

CA = 6  # state code for California
OUT = Path(__file__).resolve().parent.parent / "source-files" / "extracts"


def write(name, header, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def freight(src):
    """Thousand short tons by good, in the four directions of trade."""
    rows = []
    keys = ["dms_origst", "dms_destst", "sctg2", "trade_type"]
    for file, years in (("faf_1997-2012_state.csv", (1997, 2002, 2007)),
                        ("FAF5.7.1_State.csv", (2017, 2022, 2023, 2024))):
        d = pd.read_csv(src / file, usecols=keys + [f"tons_{y}" for y in years])
        to_ca, from_ca = d.dms_destst == CA, d.dms_origst == CA
        flows = {
            "From other states": (d.trade_type == 1) & to_ca & ~from_ca,
            "From abroad, used in California": (d.trade_type == 2) & to_ca,
            "To other states": (d.trade_type == 1) & from_ca & ~to_ca,
            "California goods sent abroad": (d.trade_type == 3) & from_ca,
        }
        for flow, keep in flows.items():
            t = d[keep].groupby("sctg2")[[f"tons_{y}" for y in years]].sum()
            for code in t.index:
                rows += [(y, flow, int(code), round(t.loc[code, f"tons_{y}"], 2)) for y in years]
    write("faf_california.csv", ["year", "flow", "sctg2", "thousand_short_tons"], sorted(rows))


def ocean(src):
    """World fossil CO2 and ocean sink, billion tonnes of carbon, from the published table."""
    rows = []
    for tr in re.findall(r"<tr.*?</tr>", (src / "gcb2025.html").read_text(), re.S):
        c = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<t[dh].*?</t[dh]>", tr, re.S)]
        if c and re.fullmatch(r"\d{4}", c[0]) and int(c[0]) >= 1959:
            rows.append((c[0], c[1], c[4]))
    write("ocean_uptake.csv", ["year", "fossil_co2_gtc", "ocean_sink_gtc"], rows)


def us_accounts(src):
    """US Footprint by land type and biocapacity, 2026 Edition."""
    it = openpyxl.load_workbook(src / "nefba2026.xlsx", read_only=True)["national_data"].iter_rows(values_only=True)
    head = next(it)
    cols = ["year", "pop_1000_persons"] + [h for h in head if h and (h.startswith("efc_") or h == "biocap_total_gha")]
    ix = [head.index(c) for c in cols]
    write("us_accounts_2026.csv", cols, [[r[i] for i in ix] for r in it if r[1] == "USA"])


def energy(src):
    """EIA state energy data for California: hydropower and fuel burned for electricity."""
    names = {"HYTCP": "hydropower_million_kwh", "PAEIP": "power_plant_oil_thousand_barrels",
             "NGEIP": "power_plant_gas_million_cubic_feet"}
    with open(src / "use_all_phy.csv") as f:
        got = {r["MSN"]: r for r in csv.DictReader(f) if r["State"] == "CA" and r["MSN"] in names}
    co2 = {r[0][:4]: r[1] for r in csv.reader(open(src / "EMISSCO2TOTVTTTOCAA.csv"))}
    years = [str(y) for y in range(1960, 2022)]
    write("eia_california.csv", ["year", "state_co2_mt"] + [names[m] for m in got],
          [[y, co2.get(y, "")] + [got[m][y] for m in got] for y in years])


def owid(src):
    """US and world CO2 figures from Our World in Data."""
    d = pd.read_csv(src / "owid-co2-data.csv")
    d = d[d.country.isin(["United States", "World"]) & (d.year >= 1960)]
    d[["country", "year", "co2_per_capita", "consumption_co2_per_capita", "co2_per_unit_energy"]].to_csv(
        OUT / "owid_co2.csv", index=False, lineterminator="\n")


def population(src):
    rows = [(r[0][:4], round(float(r[1]) * 1000)) for r in csv.reader(open(src / "CAPOP.csv")) if r[0][:2] in ("19", "20")]
    write("california_population.csv", ["year", "population"], [r for r in rows if int(r[0]) >= 1960])


if __name__ == "__main__":
    src = Path(sys.argv[1])
    OUT.mkdir(exist_ok=True)
    for step in (freight, ocean, us_accounts, energy, owid, population):
        step(src)
        print("done:", step.__name__)
