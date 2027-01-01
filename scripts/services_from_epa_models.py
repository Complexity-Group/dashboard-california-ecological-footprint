# SPDX-License-Identifier: GPL-3.0-only
"""CO2 in services California buys from and sells to other states, from EPA state models.

Usage: python scripts/services_from_epa_models.py FOLDER

FOLDER holds CAEEIOv1.1-GHG-12.rds to -20.rds and CAEEIOv1.3-pecan-17.rds to -22.rds, from
https://dmap-data-commons-ord.s3.amazonaws.com/USEEIO-State/
Writes source-files/extracts/epa_services_trade.csv. Needs numpy and rdata.

Each item that crosses the state line is counted once, with the CO2 of its whole supply
chain. Version 1.3 gives California far more electricity from other states than it
imports, so its purchases are cut to the state inventory and replaced by its own power.
"""
import csv
import sys
import warnings
from pathlib import Path

import numpy as np
import rdata

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
# CO2 from imported electricity, Mt, state inventory, 2026 Edition
IMPORTED = {2017: 23.816, 2018: 24.461, 2019: 21.581, 2020: 18.509, 2021: 19.764, 2022: 17.454}


def is_service(code):
    """Not farm goods, mining, manufactures, utilities or transport."""
    return not (code[0] in "13" or code[:2] in ("21", "22", "48", "49"))


def services(path, year, people):
    m = rdata.conversion.convert(rdata.parser.parse_file(path))
    arr = lambda k: np.array(m[k], float)
    vectors = m["DemandVectors"]["vectors"]
    demand = lambda place: np.array([v for k, v in vectors.items() if f"{place}_Consumption_Domestic" in k][0], float).ravel()
    flows, goods = (m["B"].coords[d].values for d in m["B"].dims)
    co2 = np.array([1.0 if str(f).lower().startswith("carbon dioxide") else 0.0 for f in flows])
    codes = [str(g).split("/")[0] for g in goods]
    ca = np.array(["US-CA" in str(g) for g in goods])
    svc = np.array([is_service(c) for c in codes])
    a, q = arr("A_d").copy(), arr("q").ravel()
    home, other = demand("US-CA").copy(), demand("RoUS").copy()
    direct = co2 @ arr("B") + (co2 @ arr("M_m")) @ arr("A_m")

    def trade():
        chain = direct @ np.linalg.inv(np.eye(len(q)) - a)
        bought = (a[:, ca] @ q[ca] + home) * ~ca
        sold = (a[:, ~ca] @ q[~ca] + other) * ca
        return chain, bought, sold

    chain, bought, sold = trade()
    raw = (chain * (bought - sold))[svc].sum() / people
    if year in IMPORTED and "v1.3" in path.name:
        ca_power = [i for i, c in enumerate(codes) if c == "22" and ca[i]][0]
        us_power = [i for i, c in enumerate(codes) if c == "22" and not ca[i]][0]
        keep = IMPORTED[year] * 1e9 / (chain[us_power] * bought[us_power])
        for frm, to, cols, final, part in ((us_power, ca_power, ca, home, 1 - keep), (ca_power, us_power, ~ca, other, 0.99)):
            move = part * a[frm, cols]
            a[frm, cols] -= move
            a[to, cols] += move
            shift = part * final[frm]
            final[frm] -= shift
            final[to] += shift
        chain, bought, sold = trade()
    per = lambda x: x[svc].sum() / people
    return [per(chain * bought) / 1000, per(chain * sold) / 1000, per(bought) / 1000, per(sold) / 1000, raw / 1000]


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    with open(ROOT / "source-files/extracts/california_population.csv", newline="") as fh:
        people = {int(r["year"]): float(r["population"]) for r in csv.DictReader(fh)}
    rows = []
    for name, version, years in (("CAEEIOv1.1-GHG", "1.1", range(2012, 2021)), ("CAEEIOv1.3-pecan", "1.3", range(2017, 2023))):
        for y in years:
            rows.append([y, version] + [round(v, 2 if i not in (2, 3) else 1) for i, v in
                                        enumerate(services(folder / f"{name}-{y - 2000}.rds", y, people[y]))])
    with open(ROOT / "source-files/extracts/epa_services_trade.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["year", "model_version", "bought_t_co2_per_person", "sold_t_co2_per_person", "bought_thousand_usd_per_person",
                    "sold_thousand_usd_per_person", "net_before_electricity_correction_t_co2_per_person"])
        w.writerows(sorted(rows))
    print(len(rows), "rows written")
