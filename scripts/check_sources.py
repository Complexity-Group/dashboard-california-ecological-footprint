"""Compare the figures typed into the workbooks with source-files/extracts/.

Usage: python scripts/check_sources.py
Prints, for each group, how many values were compared and how many differ beyond rounding.
"""
import collections
import csv
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent


def table(name):
    return list(csv.DictReader(open(ROOT / "source-files" / "extracts" / name)))


def book(name):
    return openpyxl.load_workbook(ROOT / "workbook" / name, data_only=True)


def report(label, pairs, share, rounding=0.0):
    """Count values further apart than a share of the source value, or than rounding, if larger."""
    bad = [(k, a, b) for k, a, b in pairs if abs(a - b) > max(share * abs(b), rounding) + 1e-9]
    print(f"{label}: {len(pairs)} compared, {len(bad)} differ")
    for k, a, b in bad[:12]:
        print(f"    {k}: workbook {a:g}, source {b:g}")
    return len(bad)


def main():
    bad = 0
    faf = {(int(r["year"]), r["flow"], int(r["sctg2"])): float(r["thousand_short_tons"]) for r in table("faf_california.csv")}
    flows = ["From other states", "From abroad, used in California", "To other states", "California goods sent abroad"]
    for year, years in ((1997, [1997]), (2002, [2002]), (2008, [2007]), (2022, [2017, 2022])):
        s = book(f"SFA_California_{year}.xlsx")["best_estimate"]
        pairs = [((s.cell(r, 1).value, f), s.cell(r, 3 + i).value or 0,
                  sum(faf.get((y, f, s.cell(r, 2).value), 0) for y in years) / len(years))
                 for r in range(46, 89) for i, f in enumerate(flows)]
        bad += report(f"Freight, {year} workbook", pairs, 0.0, rounding=0.0501)
    w = book("California_Footprint_2003-2021.xlsx")
    s = w["Freight"]
    heads = {s.cell(4, c).value: c for c in range(5, s.max_column + 1)}
    pairs = [((h, s.cell(r, 2).value), s.cell(r, c).value or 0, faf.get((int(h[-4:]), h[:-6], s.cell(r, 2).value), 0))
             for h, c in heads.items() for r in range(5, 48)]
    bad += report("Freight, 2003 to 2021 workbook", pairs, 0.0, rounding=0.0101)
    people = {int(r["year"]): float(r["population"]) for r in table("california_population.csv")}
    bad += report("Population, 2003 to 2021 workbook", [(r[0], r[1], people[r[0]]) for r in w["Inputs"].iter_rows(min_row=5, values_only=True)], 0.0)
    w = book("California_Footprint_1961-2002_estimate.xlsx")
    o = {int(r["year"]): r for r in table("ocean_uptake.csv")}
    pairs = [((r[0], "ocean"), r[k], float(o[r[0]][c])) for r in w["Ocean uptake"].iter_rows(min_row=5, values_only=True)
             if isinstance(r[0], int) for k, c in ((1, "fossil_co2_gtc"), (2, "ocean_sink_gtc"))]
    bad += report("Ocean uptake", pairs, 0.0001)
    rows = {r[0]: r for r in w["Inputs"].iter_rows(min_row=2, values_only=True) if isinstance(r[0], int)}
    pop = {int(r["year"]): float(r["population"]) for r in table("california_population.csv")}
    bad += report("Population", [(y, r[1], pop[y]) for y, r in rows.items()], 0.0001)
    eia = {int(r["year"]): r for r in table("eia_california.csv")}
    bad += report("State CO2", [(y, r[2], float(eia[y]["state_co2_mt"])) for y, r in rows.items()], 0.001)
    trade = {int(r["year"]): r for r in table("california_customs_trade.csv")}
    cols = ("imports_california_districts_usd_bn", "exports_california_districts_usd_bn", "imports_wider_region_usd_bn", "exports_wider_region_usd_bn")
    pairs = [((r[0], c), r[1 + i] or 0, float(trade[r[0]][c] or 0))
             for r in w["Foreign trade"].iter_rows(min_row=4, values_only=True) if isinstance(r[0], int) for i, c in enumerate(cols)]
    bad += report("Customs values", pairs, 0.0)
    power = {int(r["year"]): r for r in table("california_electricity_imports.csv")}
    pairs = [((r[0], c), r[1 + i], float(power[r[0]][c])) for r in w["Imported electricity"].iter_rows(min_row=4, values_only=True)
             if isinstance(r[0], int) and r[0] >= 1985 and r[2] and r[2] > 1000 for i, c in enumerate(("direct_coal_imports_gwh", "other_imports_gwh"))]
    bad += report("Imported electricity, 1985 to 1990", pairs, 0.0)
    west = {int(r["year"]): list(r.values()) for r in table("western_power_1970-1995.csv")}
    pairs = [((r[0], i), r[i], float(west[r[0]][i])) for r in w["Imported electricity"].iter_rows(min_row=18, values_only=True)
             if isinstance(r[0], int) and r[0] in west for i in range(1, 9)]
    bad += report("Power from the western states", pairs, 0.0)
    homes = {int(r["year"]): list(r.values()) for r in table("california_home_building.csv")}
    wood = {int(r["year"]): [float(x or 0) for x in r.values()] for r in table("us_wood_use.csv")}
    sheet = [r for r in w["Wood use"].iter_rows(min_row=5, max_row=44, values_only=True)]
    pairs = [((r[0], i), r[i] or 0, float(homes[r[0]][i] or 0)) for r in sheet for i in range(1, 6)]
    pairs += [((r[0], i), r[i] or 0, v) for r in sheet for x in [wood[r[0]]]
              for i, v in ((8, x[1] + x[2]), (9, x[4]), (10, x[5] + x[6]), (11, x[7] + x[8]))]
    bad += report("Home building and wood", pairs, 0.0)
    us = {int(r["year"]): r for r in table("us_accounts_2026.csv")}
    lands = ("crop", "grazing", "forest", "fishing", "built")
    pairs = [((y, l), r[5 + i], float(us[y][f"efc_{l}_gha"]) / float(us[y]["pop_1000_persons"]) / 1000)
             for y, r in rows.items() for i, l in enumerate(lands)]
    pairs += [((y, "biocapacity"), r[10], float(us[y]["biocap_total_gha"])) for y, r in rows.items()]
    bad += report("US accounts", pairs, 0.005)
    ow = {int(r["year"]): r for r in table("owid_co2.csv") if r["country"] == "United States"}
    bad += report("US CO2 per person, 1990 on", [(y, r[4], float(ow[y]["consumption_co2_per_capita"])) for y, r in rows.items() if y >= 1990], 0.005)
    n = book("California_Footprint_1993.xlsx")
    survey = {r["origin_state"]: r for r in table("freight_survey_1993_1997.csv")}
    cols = ("thousand_short_tons_1993", "standard_error_percent_1993", "thousand_short_tons_1997")
    pairs = [((r[0], c), r[1 + i], float(survey[r[0]][c])) for r in n["Freight survey"].iter_rows(min_row=5, max_row=49, values_only=True)
             for i, c in enumerate(cols)]
    totals = {int(r["year"]): r for r in table("freight_survey_totals.csv")}
    cols = ("shipped_to_california_from_other_states_thousand_short_tons", "shipped_from_california_to_other_states_thousand_short_tons")
    pairs += [((r[0], c), r[1 + i], float(totals[r[0]][c])) for r in n["Survey test"].iter_rows(min_row=5, max_row=8, values_only=True)
              for i, c in enumerate(cols)]
    pairs.append(((1993, "out"), n["Freight survey"]["B56"].value, float(totals[1993][cols[1]])))
    bad += report("Freight surveys, 1993 workbook", pairs, 0.0)
    goods = collections.Counter()
    for r in table("freight_survey_goods_1993.csv"):
        goods[r["direction"], r["group"]] += float(r["thousand_short_tons_used"])
    sheet = n["Mix of goods"]
    pairs = [((way, sheet[f"A{r}"].value), sheet[f"B{r}"].value, goods[way, sheet[f"A{r}"].value])
             for way, rows in (("into California", range(6, 19)), ("out of California", range(24, 37))) for r in rows]
    bad += report("Freight survey by kind of good, 1993", pairs, 0.2)
    made = {str(r["code"]): r for r in table("transport_survey_1977.csv")}
    cols = ("all_us_to_california_thousand_short_tons", "california_origin_total", "california_to_pacific_states_including_california", "california_to_unknown_destination")
    bad += report("1977 survey", [((r[0], c), r[2 + i], float(made[str(r[1])][c])) for r in n["1977 check"].iter_rows(min_row=5, max_row=24, values_only=True)
                                  for i, c in enumerate(cols)], 0.0)
    bad += report("1993 total, both workbooks", [("total", w["Estimates"]["M37"].value, n["Results"]["B18"].value),
                                                 ("range", w["Early range"]["B16"].value, n["Results"]["B27"].value)], 0.00001)
    n = book("California_Footprint_1977.xlsx")
    cols = cols[:4]
    bad += report("1977 survey, 1977 workbook", [((r[0], c), r[2 + i], float(made[str(r[1])][c])) for r in n["Factory goods"].iter_rows(min_row=5, max_row=24, values_only=True)
                                                 for i, c in enumerate(cols)], 0.0)
    cols = ("energy_1977_trillion_btu", "energy_1998_trillion_btu", "output_index_1977", "output_index_1998")
    energy = {r["code"]: r for r in table("manufacturing_energy_1977_1998.csv")}
    bad += report("Energy used by factories", [((r[0], c), r[2 + i], float(energy[str(r[1])][c])) for r in n["Energy to make goods"].iter_rows(min_row=5, max_row=12, values_only=True)
                                               for i, c in enumerate(cols)], 0.0)
    shippers = {int(r["year"]): list(r.values()) for r in table("freight_survey_factories_2012-2022.csv")}
    bad += report("Factories and other shippers", [((r[0], i), r[i], float(shippers[r[0]][i])) for r in n["Other shippers"].iter_rows(min_row=5, max_row=7, values_only=True)
                                                   for i in range(1, 5)], 0.0)
    trade = [r for r in table("state_trade_1977.csv") if r["state"] != "California"]
    bad += report("Trade by value, 1977", [(c, n["Checks"][a].value, sum(float(r[c]) for r in trade)) for a, c in (("B8", "to_california_million_dollars"), ("C8", "from_california_million_dollars"))], 0.001)
    bad += report("1977 total, both workbooks", [("total", w["Estimates"]["M21"].value, n["Results"]["B16"].value),
                                                 ("error", w["Base 1977"]["B6"].value, n["Results"]["B31"].value)], 0.00001)
    s = book("California_Biocapacity_1961-2026.xlsx")["Harvests"]
    crops = {c.value: c.column for c in s[4][1:] if c.value}
    got = {(r["crop"], int(r["year"])): float(r["tonnes"]) for r in table("california_crop_production.csv")}
    bad += report("Harvests", [((n, y), s.cell(y - 1961 + 6, c).value, got[n, y]) for n, c in crops.items() for y in range(1961, 2027)], 0.0)
    acres = {(r["crop"], int(r["year"])): float(r["acres"]) for r in table("california_crop_areas.csv")}
    pairs = []
    for y in (1997, 2002, 2008, 2022):
        for r in book(f"SFA_California_{y}.xlsx")["Crop yields"].iter_rows(min_row=6, max_row=80, values_only=True):
            if (r[0], y) in acres:
                pairs += [((r[0], y, "harvest"), r[1], got[r[0], y]), ((r[0], y, "area"), r[2], acres[r[0], y])]
    assert len(pairs) == 2 * len(acres), "a crop is missing from a Crop yields sheet"
    bad += report("Crop yields behind built-up land", pairs, 0.0)
    s = book("California_Biocapacity_1961-2026.xlsx")["Grazing land"]
    bad += report("Pasture and range", [((r["year"], k), s.cell(int(r["year"]) - 1961 + 5, c).value, float(r[k]))
                                        for r in table("california_land_survey.csv") for c, k in ((2, "pastureland"), (3, "rangeland"))], 0.0)
    return bad


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)
