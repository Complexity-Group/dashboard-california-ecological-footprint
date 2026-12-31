# California's Ecological Footprint, 1961 to 2026

**Live dashboard:** https://www.complexitygroup.org/dashboard-california-ecological-footprint/

A dashboard of California's Ecological Footprint in three tabs:

- **By year**: any year from 1961 to 2026, marked as calculated, estimate or projection
- **1961–2026**: the trend, with 1997, 2002, 2008 and 2022 compared
- **California vs US**: California against the United States average, 2022

| Global hectares per person | 1997 | 2002 | 2008 | 2022 |
|---|---|---|---|---|
| Best estimate | 7.30 | 7.93 | 7.04 | 5.90 |
| Likely range | 6.63 to 7.98 | 7.26 to 8.61 | 6.36 to 7.71 | 5.23 to 6.57 |
| Separate estimate, from other data | 7.11 | 7.69 | 6.96 | 5.71 |

The Footprint per person fell 19% from 1997 to 2022. It has been about level since, at 5.8 to 5.9 a year through 2026. An estimate for earlier years suggests a peak of about 8.9 (8.1 to 9.7) in 1977. In 2022, California was 21% below the US average of 7.49.

## What changed in version 2.1.0

The new version shows every year from 1961 to 2026. It adds 1993 as a calculated year (6.96, likely 6.24 to 7.67) and estimates for 2003 to 2007 and 2009 to 2021. The estimate for 1961 to 1996 now passes through 1993, which lowers it by up to 0.2. The figures for 1997, 2002, 2008 and 2022 have not changed.

## What changed in version 2.0.0

Version 1.0.0 gave 8.23 for 2002, 7.45 for 2008 and 5.91 for 2022. Its figures should not be compared with the ones here. The new version:

- adds 1997, an estimate for 1961 to 2001, and figures for 2023 to 2026
- calculates carbon from complete freight data, and no longer adds a US average for government and investment spending, which would count many goods twice
- averages two sources for goods from abroad: freight tables and Census import weights
- takes cropland, grazing land, fishing grounds and forest products from Global Footprint Network's spending-based 2008 estimate for California, moved to each year with the change in the US accounts
- uses the share of CO2 absorbed by the ocean from the Global Carbon Budget 2025, as a five-year average for each year, in place of 27.9% in every year
- uses the 2026 Edition of the state emissions inventory
- adds almonds, walnuts and pistachios to 2008 biocapacity

## Files

| File | Contents |
|---|---|
| `index.html` | The dashboard. Data, styles and charts are all inside. |
| `data/footprint_by_year.csv` | Footprint, range, biocapacity and population for each year, 1961 to 2026, with the status of each figure |
| `data/footprint.csv` | Footprint, separate estimate and biocapacity by land type, 1997, 2002, 2008 and 2022, plus the 2022 US average |
| `data/land_types_by_year.csv` | Footprint by land type for each year, 1961 to 2026 |
| `data/carbon_components.csv` | What makes up the carbon Footprint in each year. Estimates have three parts, other years seven. |
| `data/co2_by_sector.csv` | California CO2 emissions by sector, 2000 to 2024, 2026 Edition |
| `workbook/` | The Excel workbooks, with their sources and assumptions |
| `source-files/` | Original input files, with their owners and terms |
| `CITATION.cff` | Citation details. GitHub shows these under "Cite this repository". |
| `LICENSE` | GNU General Public License v3.0 |

## Limits of the data

- These are Complexity Group's estimates.
- Each calculated year could be about 0.7 higher or lower. The range comes from the gaps between two estimates in four years, a small sample. The rise from 1997 to 2002 and the changes since 2022 are too small to be findings.
- Trade with other states has only one source, the Freight Analysis Framework. For 2008 it is from 2007, and for 2022 it is the average of 2017 and 2022.
- No figures were found for the food, wood and paper that Californians themselves consume.
- 1961 to 1992 are carried back from 1993 with state emissions and US accounts. California trade data were not used for those years, so the size and year of the peak are uncertain.
- About three quarters of the 1993 figure comes from 1993 data. The rest is moved from 1997.
- The years between calculated years are estimates that run from one to the other.
- 2025 is partly projected and 2026 is a projection.
- Forests are assumed to absorb 0.73 tonnes of carbon per hectare a year. The published range, 0.37 either way, would move the 2022 total anywhere from 4.7 to 9.7. It moves every year in the same direction.
- The US averages are official results from the 2026 Edition of the national accounts. The California figures use a different method, so gaps by land type are approximate.

## Research methods disclosure

Complexity Group used Claude (Opus 5.6, Anthropic) to create this dashboard.

## Citation

> Complexity Group. (2026). *California's Ecological Footprint, 1961 to 2026* (Version 2.1.0) [Data dashboard]. https://www.complexitygroup.org/dashboard-california-ecological-footprint/

To cite one year, or the comparison with the United States, use the citation at the foot of that tab.

Please also cite the original study and its method:

> Larson, J., Moore, D., & Gracey, K. (2013). [*The Ecological Footprint and Biocapacity of California*](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf). Global Footprint Network.
>
> Moore, D., Larson, J., Iha, K., Gracey, K., & Wackernagel, M. (2013). *Methodology for Calculating the Ecological Footprint of California*. Global Footprint Network.

Calculation factors come from the National Ecological Footprint and Biocapacity Accounts, 2023 Edition, and US figures from the 2026 Edition, both licensed CC BY-SA 4.0. Other sources are listed in `CITATION.cff` and at the foot of the dashboard.

## License

GNU General Public License v3.0 only (SPDX: `GPL-3.0-only`). See `LICENSE`. The license does not cover `source-files/`, `workbook/` or other source data, which remain under their owners' terms.

The dashboard embeds the Newsreader and Manrope typefaces, licensed under the [SIL Open Font License 1.1](https://openfontlicense.org).
