# Workbooks

| File | What it holds |
|---|---|
| `SFA_California_1997.xlsx`, `SFA_California_2002.xlsx`, `SFA_California_2008.xlsx`, `SFA_California_2022.xlsx` | One workbook per calculated year |
| `Comparison_1997-2022.xlsx` | The four years side by side, with ranges and the effect of each change |
| `California_Biocapacity_1961-2026.xlsx` | **Biocapacity for every year**, as live formulas, with harvests, factors, checks and sources |
| `California_Footprint_1993.xlsx` | The calculation for 1993, with the freight survey by state and by kind of good, its test against the freight tables, checks of the other inputs, the range, and the 1977 survey by kind of good |
| `California_Footprint_1977.xlsx` | The calculation for 1977, with the survey of factory shipments, the energy used to make goods in 1977, the allowance for other shippers, electricity by source, the range and checks. Emissions, goods traded abroad and land are copied from the workbook below |
| `California_Footprint_1961-2002_estimate.xlsx` | The estimate for 1961 to 2001, with its inputs, customs records, imported electricity by source, wood used in new homes, range and checks. It takes 1977 and 1993 from the workbooks above |
| `California_Footprint_2003-2021.xlsx` | 2003 to 2021, without 2008: seven years calculated from freight, the others filled in, with inputs, range and checks |
| `California_Footprint_2022-2026.xlsx` | 2022 to 2026, with its inputs, sources and projections |

In each year's workbook, start with these sheets:

| Sheet | What it shows |
|---|---|
| `best_estimate` | **The Footprint on the dashboard**, how it is built, the separate estimate and the range. Columns marked "Biocapacity, earlier method" are replaced by the biocapacity workbook |
| `Crop yields` | California's crop yields compared with the world's, with each harvest and area. They set built-up land |
| `data_update` | The newer data behind the best estimate |
| `Ocean uptake` | The share of CO2 absorbed by the ocean |
| `summary` | The Footprint and biocapacity by the 2013 method, which the dashboard does not use |
| `corrected_inputs` | Corrections to the 2013 method, each with a switch |
| `update_log` | Sources and status of the inputs |

"Published" in these workbooks means version 1.0.0 of the dashboard, which used the 2013 method. The columns by that method keep the older ocean uptake, so they are not on the same basis as the best estimate.

**These are Complexity Group's estimates.**

**Terms.** The workbooks are adapted from Global Footprint Network's State Footprint Account, which states no license. The GPL v3 license of this repository does not apply to them; contact Global Footprint Network before reusing them.
