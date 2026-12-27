# California's Ecological Footprint, 2002, 2008 and 2022

**Live dashboard:** https://complexity-group.github.io/dashboard-california-ecological-footprint/

A dashboard of California's Ecological Footprint in five tabs:

- **2002**, **2008** and **2022**: one tab for each year, with only that year's results
- **2002–2022**: the three years compared, measured the same way, with the US trend for context
- **California vs US**: California against the United States average, 2022

Measured the same way in all three years, the Footprint per person was 8.23 global hectares in 2002, 7.45 in 2008 and 5.91 in 2022. That is a drop of 28% since 2002 and 21% since 2008. The original study, published in 2013, reported 5.92 for 2008, using older assumptions. In 2022, California was 21% below the US average of 7.49.

## Files

| File | Contents |
|---|---|
| `index.html` | The dashboard. Data, styles and charts are all inside; nothing else is loaded. |
| `data/footprint.csv` | Footprint and biocapacity by land type, for 2002, both 2008 versions and 2022, plus the 2022 US average |
| `data/us_footprint_2002_2022.csv` | US Footprint and biocapacity per person by year, 2002 to 2022. Extracted from York University and FoDaFo, [National Ecological Footprint and Biocapacity Accounts, 2026 Edition](https://footprint.info.yorku.ca/data/), CC BY-SA 4.0. |
| `data/co2_by_sector.csv` | California CO2 emissions by sector, 2002, 2008 and 2022 |
| `workbook/` | The 2002 and 2022 Excel workbooks, with their input logs and assumptions |
| `source-files/` | The original input files, with their owners and terms |
| `CITATION.cff` | Citation details. GitHub shows these under "Cite this repository". |
| `LICENSE` | GNU General Public License v3.0 |

## Limits of the data

- The 2002 and 2022 results are an independent update. Global Footprint Network has not reviewed them.
- Some 2002 inputs are estimated, mainly US government and investment spending, forest product imports and ten freight groups withheld by the Census. Changing them one at a time puts the 2002 Footprint between 8.03 and 8.34.
- For 2008 and 2022, freight in and out of California is from 2007. For 2022, rail crop imports, seafood trade, forest product imports and world crop yields are from 2008.
- The carbon sequestration rate is 0.73 t C per hectare per year. At the original 0.97, the 2022 Footprint would be 4.82 and the fall since 2008 would be 19%.
- Some freight figures were withheld by the Census and are estimated. Other reasonable settings put the 2022 Footprint between about 5.89 and 5.94.
- Almonds, walnuts and pistachios are missing from the 2008 account, so 2008 cropland is too low. Without them, the 2002 Footprint would be 8.14.
- The US averages are official results from the 2026 Edition of the national accounts. The California figures use 2023 Edition factors and a different method, so gaps by land type are approximate.

## How the 2008 figures differ from the original

The original 2013 study reported 5.92 global hectares per person for 2008. The workbook that accompanies it gives 6.00; the two differ mainly in grazing land and built-up land. `data/footprint.csv` lists the workbook's figures as "2008 as filed" and the recalculated figures used here, 7.45, as "2008 same method".

The recalculation uses the 2023 Edition factors, a carbon sequestration rate of 0.73 t C per hectare per year, revised 2008 emissions, and five corrections to the original workbook:

- Some areas in acres had been used as hectares.
- Grazing land had not been capped at the land available, as the published method requires.
- Freight and rail weights in short tons had been used as metric tonnes, overstating them by about 10%.
- Freight figures withheld by the Census had counted as zero, understating trade in both directions.
- Cotton exports had been priced as cottonseed, overstating their weight.

The 2002 and 2022 results use the same method.

## Research methods disclosure

During the preparation of this dashboard, Complexity Group used Claude (Claude Opus 5.6, Anthropic) to assist with locating and compiling 2002, 2008 and 2022 source data, updating and correcting the Ecological Footprint workbook, estimating inputs for which no 2002, 2008 or 2022 data were available, writing the Python and JavaScript code, designing the charts and page layout, and drafting the explanatory text. After using this tool, Complexity Group reviewed, edited, and validated all code and outputs and takes full responsibility for the final product.

## Citation

> Complexity Group. (2026). *California's Ecological Footprint, 2002, 2008 and 2022* (Version 1.0.0) [Data dashboard]. https://complexity-group.github.io/dashboard-california-ecological-footprint/

To cite one year, or the comparison with the United States, use the citation at the foot of that tab.

Please also cite the original study and its method:

> Larson, J., Moore, D., & Gracey, K. (2013). [*The Ecological Footprint and Biocapacity of California*](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf). Global Footprint Network.
>
> Moore, D., Larson, J., Iha, K., Gracey, K., & Wackernagel, M. (2013). *Methodology for Calculating the Ecological Footprint of California*. Global Footprint Network.

Calculation factors come from the National Ecological Footprint and Biocapacity Accounts, 2023 Edition, licensed CC BY-SA 4.0. Other sources are listed in `CITATION.cff` and at the foot of the dashboard.

## License

GNU General Public License v3.0 only (SPDX: `GPL-3.0-only`). See `LICENSE`. The license does not cover `source-files/`, `workbook/` or other source data, which remain under their owners' terms.

The dashboard embeds the Newsreader and Manrope typefaces, licensed under the [SIL Open Font License 1.1](https://openfontlicense.org).
