"""Cut California's crop areas for the four calculated years from the publishers' files.

Usage: python3 scripts/extract_crop_areas.py FOLDER
FOLDER holds nass_california.tsv: USDA Quick Stats, crops, rows for California.
Writes source-files/extracts/california_crop_areas.csv. The harvests are in california_crop_production.csv.
"""
import csv, sys
from pathlib import Path

import openpyxl

YEARS = (1997, 2002, 2008, 2022)
AC = 0.40468564
ROOT = Path(__file__).resolve().parent.parent
EX = ROOT / "source-files" / "extracts"
csv.field_size_limit(10**9)
Q = {}
with open(Path(sys.argv[1]) / "nass_california.tsv", encoding="latin-1") as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        if (r["SOURCE_DESC"] == "SURVEY" and r["AGG_LEVEL_DESC"] == "STATE" and r["DOMAIN_DESC"] == "TOTAL"
                and r["REFERENCE_PERIOD_DESC"] == "YEAR" and r["SHORT_DESC"].endswith(("ACRES HARVESTED", "ACRES BEARING"))):
            v = r["VALUE"].replace(",", "").strip()
            if v.isdigit() and int(r["YEAR"]) in YEARS:
                Q.setdefault(r["SHORT_DESC"].rsplit(" - ", 1)[0], {})[int(r["YEAR"])] = int(v)
# crop: Quick Stats items, added together
ITEM = {"Alfalfa for forage and silage": ["HAY, ALFALFA"], "Almonds, with shell": ["ALMONDS"], "Apples": ["APPLES"],
        "Apricots": ["APRICOTS"], "Artichokes": ["ARTICHOKES"], "Asparagus": ["ASPARAGUS"], "Avocados": ["AVOCADOS"],
        "Barley": ["BARLEY"], "Blueberries": ["BLUEBERRIES, TAME"], "Cauliflowers and broccoli": ["BROCCOLI", "CAULIFLOWER"],
        "Cherries": ["CHERRIES, SWEET"], "Chillies and peppers, green": ["PEPPERS, BELL", "PEPPERS, CHILE"], "Dates": ["DATES"],
        "Garlic": ["GARLIC"], "Grapefruit (inc. pomelos)": ["GRAPEFRUIT"], "Grapes": ["GRAPES"], "Kiwi fruit": ["KIWIFRUIT"],
        "Lemons and limes": ["LEMONS"], "Maize": ["CORN, GRAIN"], "Maize for forage and silage": ["CORN, SILAGE"],
        "Oats": ["OATS"], "Olives": ["OLIVES"], "Oranges": ["ORANGES"], "Peaches and nectarines": ["PEACHES", "NECTARINES"],
        "Pears": ["PEARS"], "Pistachios": ["PISTACHIOS"], "Plums and sloes": ["PLUMS", "PRUNES"], "Potatoes": ["POTATOES"],
        "Pumpkins, squash and gourds": ["PUMPKINS", "SQUASH"], "Raspberries": ["RASPBERRIES"], "Rice, paddy": ["RICE"],
        "Safflower seed": ["SAFFLOWER"], "Seed cotton": ["COTTON"], "Sorghum": ["SORGHUM, GRAIN"], "Strawberries": ["STRAWBERRIES"],
        "Sunflower seed": ["SUNFLOWER"], "Sugar beet": ["SUGARBEETS"], "Sweet potatoes": ["SWEET POTATOES"],
        "Tangerines, mandarins, clem.": ["TANGERINES"], "Vegetables fresh nes": ["CELERY"], "Walnuts, with shell": ["WALNUTS, ENGLISH"],
        "Wheat": ["WHEAT"], "Beans, green": ["BEANS, SNAP"], "Cabbages and other brassicas": ["CABBAGE"], "Carrots and turnips": ["CARROTS"],
        "Cucumbers and gherkins": ["CUCUMBERS"], "Lettuce and chicory": ["LETTUCE"], "Maize, green": ["SWEET CORN"],
        "Onions, dry": ["ONIONS, DRY"], "Spinach": ["SPINACH"], "Tomatoes": ["TOMATOES, IN THE OPEN"],
        "Beans, dry": ["BEANS, DRY EDIBLE, INCL CHICKPEAS"], "Other melons (inc.cantaloupes)": ["MELONS, CANTALOUPE", "MELONS, HONEYDEW"],
        "Watermelons": ["MELONS, WATERMELON"]}
prod = {}
for r in csv.DictReader(open(EX / "california_crop_production.csv")):
    prod[int(r["year"]), r["crop"]] = float(r["tonnes"])
county = {(int(r["year"]), r["crop"]): r for r in csv.DictReader(open(EX / "california_county_crop_reports.csv")) if r["tonnes"]}
census = {(int(r["year"]), r["crop"]): float(r["acres"]) for r in csv.DictReader(open(EX / "california_farm_census_crops.csv"))}
rows = []
for y in YEARS:
    wb = openpyxl.load_workbook(ROOT / "workbook" / f"SFA_California_{y}.xlsx", data_only=True)
    sfa = {r[0]: r[3] for r in wb["prodstat_crop_n"].iter_rows(min_row=10, values_only=True) if r[1] and isinstance(r[3], (int, float))}
    for crop in sorted({c for yy, c in prod if yy == y}):
        if not prod[y, crop]:
            continue
        q = [Q.get(i, {}).get(y) for i in ITEM.get(crop, ["-"])]
        if all(q):
            a, s = sum(q), "record"
        elif (y, crop) in census:
            a, s = census[y, crop], "farm census"
        elif (y, crop) in county:
            k = county[y, crop]
            a, s = prod[y, crop] / (float(k["tonnes"]) / float(k["hectares"])) / AC, "county yield"
        elif y == 2022 and crop == "Sorghum":
            a, s = prod[y, crop] / prod[2008, crop] * Q["SORGHUM, GRAIN"][2008], "yield of 2008"
        else:
            a, s = sfa.get(crop) or 0, "annual review"
        rows.append([y, crop, round(a), s])
with open(EX / "california_crop_areas.csv", "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["year", "crop", "acres", "source"])
    w.writerows(rows)
