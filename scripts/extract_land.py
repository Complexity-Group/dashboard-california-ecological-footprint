# SPDX-License-Identifier: GPL-3.0-only
"""Measure California's forest growth and continental shelf from public data.

    python scripts/extract_land.py forest FOLDER    FOLDER holds CA_POP_STRATUM.csv, CA_POP_PLOT_STRATUM_ASSGN.csv,
                                                    CA_COND.csv and CA_TREE_GRM_COMPONENT.csv, from the USDA Forest
                                                    Service FIA DataMart
    python scripts/extract_land.py shelf            downloads seafloor depths from the AWS Terrain Tiles

Writes source-files/extracts/california_forest_inventory.csv or california_shelf.csv.
Needs pandas; the shelf also needs numpy, pillow and scipy.
"""
import csv
import io
import math
import sys
import urllib.request
from pathlib import Path

OUT = Path("source-files/extracts")


def write(name, head, rows):
    with open(OUT / name, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    print(name, len(rows), "rows")


def forest(folder):
    import pandas as pd

    def read(table, cols):
        return pd.read_csv(Path(folder) / f"CA_{table}.csv", usecols=cols, low_memory=False)

    strata = read("POP_STRATUM", ["CN", "EVALID", "EXPNS", "ADJ_FACTOR_MACR", "ADJ_FACTOR_SUBP", "ADJ_FACTOR_MICR"])
    plots = read("POP_PLOT_STRATUM_ASSGN", ["STRATUM_CN", "PLT_CN", "EVALID"])
    cond = read("COND", ["PLT_CN", "COND_STATUS_CD", "SITECLCD", "RESERVCD", "CONDPROP_UNADJ", "PROP_BASIS"])
    parts = {"net_growth": ("TPAGROW", "GROWCFGS"), "mortality": ("TPAMORT", "MORTCFGS"), "removals": ("TPAREMV", "REMVCFGS")}
    size = "SUBP_SUBPTYP_GRM_GS_FOREST"
    trees = read("TREE_GRM_COMPONENT", ["PLT_CN", size] + [c for t, v in parts.values() for c in (f"SUBP_{t}_UNADJ_GS_FOREST", f"{v}_FOREST")])

    def joined(evalid, table):
        s = strata[strata.EVALID == evalid]
        return plots[plots.EVALID == evalid].merge(s, left_on="STRATUM_CN", right_on="CN").merge(table, on="PLT_CN")

    rows = []
    for e in sorted(strata.EVALID.unique()):
        year = 2000 + e // 100 % 100
        if e % 100 != 1 or year > 2050:
            continue
        m = joined(e, cond)
        acres = m.CONDPROP_UNADJ * m.ADJ_FACTOR_SUBP.where(m.PROP_BASIS != "MACR", m.ADJ_FACTOR_MACR) * m.EXPNS / 1e6
        wood = m.COND_STATUS_CD == 1
        row = [year, round(acres[wood].sum(), 2), round(acres[wood & m.SITECLCD.between(1, 6) & (m.RESERVCD == 0)].sum(), 2)]
        m = joined(e + 2, trees)
        if len(m):
            adj = m.ADJ_FACTOR_SUBP.where(m[size] == 1, m.ADJ_FACTOR_MICR.where(m[size] == 2, m.ADJ_FACTOR_MACR.where(m[size] == 3, 0)))
            row += [round((m[f"SUBP_{t}_UNADJ_GS_FOREST"] * m[f"{v}_FOREST"] * adj * m.EXPNS).sum() / 1e6) for t, v in parts.values()]
        else:
            row += [""] * 3
        rows.append(row)
    write("california_forest_inventory.csv", ["inventory_year", "forest_million_acres", "timberland_million_acres",
          "net_growth_million_cubic_feet", "mortality_million_cubic_feet", "removals_million_cubic_feet"], rows)


def shelf():
    import numpy as np
    from PIL import Image
    from scipy import ndimage

    z, n = 8, 2 ** 8
    col = lambda lon: int((lon + 180) / 360 * n)
    row = lambda lat: int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n)
    x0, x1, y0, y1 = col(-126), col(-116.5), row(42.5), row(32)
    depth = np.zeros(((y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256))
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            url = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
            i = np.asarray(Image.open(io.BytesIO(urllib.request.urlopen(url, timeout=30).read())).convert("RGB")).astype(float)
            depth[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256] = i[..., 0] * 256 + i[..., 1] + i[..., 2] / 256 - 32768
    h, w = depth.shape
    lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * (y0 + (np.arange(h) + .5) / 256) / n))))
    cell = np.repeat(((40075.017 / n / 256 * np.cos(np.radians(lat))) ** 2)[:, None], w, 1)
    sea, _ = ndimage.label(depth < 0)
    sea = sea == sea[h // 2, 0]  # the open ocean, not low-lying land
    rows = []
    for name, low, high in (("Mexico to Point Conception", 32.53, 34.45), ("Point Conception to Cape Mendocino", 34.45, 40.44),
                            ("Cape Mendocino to Oregon", 40.44, 42), ("California", 32.53, 42)):
        inside = sea & (lat[:, None] > low) & (lat[:, None] <= high)
        rows += [(name, d, round(cell[inside & (depth >= -d)].sum())) for d in (100, 150, 200, 300)]
    write("california_shelf.csv", ["coast", "to_depth_m", "km2"], rows)


if __name__ == "__main__":
    forest(sys.argv[2]) if sys.argv[1] == "forest" else shelf()
