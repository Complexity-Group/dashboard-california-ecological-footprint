# California's Ecological Footprint, 2008 and 2022

A one-page dashboard comparing California's original 2008 Ecological Footprint with an update to data year 2022.

Measured the same way in both years, the Footprint per person fell from 7.40 to 5.83 global hectares, a drop of 21%. The original 2008 account reported 6.00, using older assumptions.

## Files

| File | Contents |
|---|---|
| `index.html` | The dashboard. Data, styles and charts are all inside; nothing else is loaded. |
| `data/footprint.csv` | Footprint and biocapacity by land type, for all three versions |
| `data/co2_by_sector.csv` | California CO2 emissions by sector, 2008 and 2022 |
| `CITATION.cff` | Citation details. GitHub shows these under "Cite this repository". |

## Publish with GitHub Pages

Settings > Pages > Deploy from a branch > `main`, `/ (root)` > Save.

## Limits of the data

- The 2022 results are an independent update. Global Footprint Network has not reviewed them.
- Freight in and out of California is from 2007. Rail crop imports, seafood trade, forest product imports and world crop yields are from 2008.
- The carbon sequestration rate is 0.73 t C per hectare per year. At the original 0.97, the 2022 Footprint would be 4.77 and the fall since 2008 would be 20%.
- Almonds, walnuts and pistachios are missing from the 2008 account, so 2008 cropland is too low.

## Research methods disclosure

During the preparation of this dashboard, the author used Claude (Claude Opus 5.6, Anthropic) on December 26, 2026 to assist with locating and compiling 2022 source data, updating and correcting the Ecological Footprint workbook, estimating inputs for which no 2022 data were available, writing the Python and JavaScript code, designing the charts and page layout, and drafting the explanatory text. After using this tool, the author reviewed, edited, and validated all code and outputs and takes full responsibility for the final product.

## Citation

> *California's Ecological Footprint, 2008 and 2022* (Version 1.0.0) [Data dashboard]. 2026.

Please also cite the original study:

> Moore, D., Larson, J., Iha, K., Gracey, K., & Wackernagel, M. (2013). *Methodology for Calculating the Ecological Footprint of California*. Global Footprint Network.

Calculation factors come from the National Ecological Footprint and Biocapacity Accounts, 2023 Edition, licensed CC BY-SA 4.0. Other sources are listed in `CITATION.cff` and at the foot of the dashboard.
