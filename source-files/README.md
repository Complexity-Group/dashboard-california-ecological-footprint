# Source files

The original inputs behind the dashboard, unchanged, and extracts from larger ones. They belong to their respective owners. **The GPL v3 license of this repository does not apply to the files in this folder.**

| File | What it is | Owner and terms |
|---|---|---|
| `GEFN_-_2013_-_Methodology_for_Calculating_the_Ecological_Footprint_in_California.pdf` | *Methodology for Calculating the Ecological Footprint of California*, March 2013. Moore, D., Larson, J., Iha, K., Gracey, K., & Wackernagel, M. Produced for the U.S. Environmental Protection Agency. | © 2013 Global Footprint Network. All rights reserved. The publisher requires any reproduction to mention the title and credit it as the copyright owner. |
| `SFA_2011_California_3.zip` | The original 2008 State Footprint Account workbook that accompanies the report (Excel `.xls`, 7.7 MB, zipped) | Global Footprint Network. The workbook states no license; contact the owner before reusing it. |
| `NFBA_2023_Calculation_Factors_1.0.xlsx` | Yield, equivalence and intertemporal yield factors, National Footprint and Biocapacity Accounts, 2023 Edition | York University Ecological Footprint Initiative, FoDaFo and Global Footprint Network. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). |
| `nc-ghg_inventory_ipcc_all_00-24.xlsx` | California greenhouse gas inventory by IPCC category, 2000-2024, 2026 Edition. Used for the best estimates and emissions by sector. | California Air Resources Board. [Source page](https://ww2.arb.ca.gov/ghg-inventory-data). |
| `nc-ghg_inventory_ipcc_all_00-22.xlsx` | California greenhouse gas inventory by IPCC category, 2000-2022, 2024 Edition. Used only for the 2013-method figures in the workbooks. | California Air Resources Board. [Source page](https://ww2.arb.ca.gov/resources/documents/ab-32-ghg-emissions-inventory-2024-edition-documents). |

## Trade, energy, ocean and US account data

The files below are too large to keep here, or hold far more than the workbooks use. `extracts/` holds the California, US and world figures cut from them on 1 January 2027.

| Extract | Cut from | Owner and terms |
|---|---|---|
| `faf_california.csv` | Freight Analysis Framework 5.7.1, state files for 1997, 2002, 2007, 2012 and 2017 to 2024. [Download page](https://faf.ornl.gov/faf5/). | Oak Ridge National Laboratory and US Department of Transportation |
| `ocean_uptake.csv` | Global Carbon Budget 2025, [historical budget](https://openclimatedata.net/emissions/global-carbon-budget/2025/global-budget/historical-budget) | Global Carbon Project |
| `us_accounts_2026.csv` | National Ecological Footprint and Biocapacity Accounts, 2026 Edition. [Download page](https://footprint.info.yorku.ca/data/). | York University and FoDaFo. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). |
| `eia_california.csv` | State Energy Data System, [all states, physical units](https://www.eia.gov/state/seds/sep_use/total/csv/use_all_phy.csv), and state CO2 ([FRED series EMISSCO2TOTVTTTOCAA](https://fred.stlouisfed.org/series/EMISSCO2TOTVTTTOCAA); 1960 to 1969 from series TETCE in the complete State Energy Data System file) | US Energy Information Administration |
| `owid_co2.csv` | [CO2 and greenhouse gas data](https://github.com/owid/co2-data) | Our World in Data, CC BY 4.0 |
| `california_population.csv` | [FRED series CAPOP](https://fred.stlouisfed.org/series/CAPOP), with 1990 to 1999 from the file below | US Census Bureau |
| `california_population_1990-1999_revised.csv` | [Estimates for 1 July, revised after the 2000 census](https://www2.census.gov/programs-surveys/popest/tables/1990-2000/intercensal/st-co/co-est2001-12-06.pdf), copied from the PDF | US Census Bureau |
| `freight_survey_1993_1997.csv`, `freight_survey_totals.csv` | [Commodity Flow Survey](https://www2.census.gov/programs-surveys/cfs/tables/), state reports for 1993 and California tables for 1997, 2002, 2012 and 2017: goods shipped between California and other states, thousand short tons. Utah, Wyoming, Alaska and North Dakota are withheld for 1993 | US Census Bureau and US Bureau of Transportation Statistics |
| `freight_survey_goods_1993.csv` | [Commodity Flow Survey 1993](https://www.transtats.bts.gov/Tables.asp?QO_VQ=IED), tables 5 and 9: goods shipped into California by state and two-digit STCC code, and out of California, thousand short tons. The published column is blank where the survey withholds the figure. The used column then holds an estimate: the geometric mean of two figures, scaled so that each state adds up to its published total. The first is the published value of the goods times the weight per dollar of that good from the same state, or a typical share where the value is also withheld. The second is the weight of the same goods in the 1997 survey | US Census Bureau and US Bureau of Transportation Statistics; estimates by Complexity Group |
| `transport_survey_1977.csv` | [1977 Census of Transportation, Commodity Transportation Survey](https://archive.org/details/1977censusoftran03unse), shipments from factories, thousand short tons, copied from page images of tables 5 and 9. Used for the 1977 calculation | US Census Bureau |
| `state_trade_1977.csv` | Value of factory shipments between California and each state in 1977, million dollars, from the [same survey as digitized](https://www.nber.org/research/data/transportation-economics-21st-century-commodity-transportation-survey-data) at the National Bureau of Economic Research. Used as a check | US Census Bureau |
| `manufacturing_energy_1977_1998.csv` | Purchased energy used by factories: 1977 from the Census of Manufactures ([Statistical Abstract 1980](https://www2.census.gov/library/publications/1980/compendia/statab/101ed/), table 1453), 1998 from the [Manufacturing Energy Consumption Survey](https://www.eia.gov/consumption/manufacturing/data/1998/), table N4.2. Output indexes from the [Federal Reserve](https://fred.stlouisfed.org) | US Census Bureau, US Energy Information Administration and Federal Reserve |
| `western_power_1970-1995.csv` | Where California's imported electricity came from, billion kilowatt-hours: added up from [form 759](https://www.eia.gov/electricity/data/eia923/) plant records for 11 western states, less sales from the [State Energy Data System](https://www.eia.gov/state/seds/) and 9% losses | US Energy Information Administration |
| `california_home_building.csv` | Homes authorized in California and the United States, 1960 to 1999: [Statistical Abstract](https://www2.census.gov/library/publications/1979/compendia/statab/100ed/) editions 1963 to 1981, copied from page images, and the [Building Permits Survey](https://www2.census.gov/econ/bps/State/) from 1980. 1960 to 1964 are scaled up from metropolitan areas | US Census Bureau |
| `us_wood_use.csv` | Wood used in new homes and in all uses in the United States, from [FPL-GTR-199](https://research.fs.usda.gov/treesearch/39746), table 1, and roundwood by product from FPL-GTR-116, table 4a | USDA Forest Service |
| `freight_survey_factories_2012-2022.csv` | Energy in goods shipped between California and other states by factories and by all shippers, million global hectares, added up from the [Commodity Flow Survey public use files](https://www2.census.gov/programs-surveys/cfs/datasets/) | US Census Bureau and US Bureau of Transportation Statistics |
| `california_customs_trade.csv` | Imports and exports by customs district, billion dollars, copied from printed tables: [Statistical Abstract of the United States](https://www2.census.gov/library/publications/1997/compendia/statab/117ed/tables/), editions 1982 to 1998, and *Historical Statistics of the United States*, series U 264 to 273 | US Census Bureau |
| `california_electricity_imports.csv` | [California Electrical Energy Generation, 1985 to 2018](https://www.energy.ca.gov/media/11877) | California Energy Commission |
| `epa_state_model_california.csv` | CO2 from California's consumption, per person, worked out from the state input-output models, versions 1.1 and 1.3. Used only to compare. [Model page](https://www.epa.gov/land-research/us-environmentally-extended-input-output-useeio-models). | US Environmental Protection Agency |
| `epa_state_model_breakdown.csv` | The same models split into parts, beside the dashboard's figures, tonnes of CO2 per person. Goods, services and electricity carry the emissions of their whole supply chain. | US Environmental Protection Agency; dashboard figures by Complexity Group |
| `california_crops_1961-1983.csv` | California's harvest of 32 crops or groups of crops in years the other files do not cover, copied from printed tables: *Agricultural Statistics* [1979](https://archive.org/details/agriculturalstat00unab) and the editions of 1969, 1974, 1975, 1978 and 1981, and the Giannini Foundation's [California Field Crops](https://s.giannini.ucop.edu/uploads/giannini_public/83/d6/83d6a2a7-0a51-4aa5-83fe-0a3e7e64ffdf/941-field_crops.pdf) for safflower |
| `alfalfa_green_weight.csv` | California's alfalfa yield in crop maps and in hay records, to turn hay into green weight. Maps: Monfreda, Ramankutty and Foley (2008), [Farming the planet: 2](https://doi.org/10.1029/2007GB002947), from the [UC Davis copy](https://geodata.ucdavis.edu/geodata/crops/monfreda/). Hay: [Quick Stats](https://www.nass.usda.gov/datasets) | USDA National Agricultural Statistics Service; maps by the authors |
| `california_crop_areas.csv` | Area harvested of each crop in 1997, 2002, 2008 and 2022, acres, with the source of each. From [Quick Stats](https://www.nass.usda.gov/datasets), California annual statistical reviews, the farm census of 1997, and the county reports | USDA National Agricultural Statistics Service |
| `california_crop_production.csv` | California's harvest of each crop, tonnes, with the basis of each figure. Alfalfa is at green weight. From [Quick Stats](https://www.nass.usda.gov/datasets), California annual statistical reviews for 1993, 2002 and 2008, [Fruit and Tree Nut Data](https://www.ers.usda.gov/data-products/fruit-and-tree-nuts-data), *Agricultural Statistics* 1963 and 1974, and [FAOSTAT](https://bulks-faostat.fao.org/production/) for US harvests | USDA National Agricultural Statistics Service, USDA Economic Research Service, and FAO (CC BY 4.0) |
| `california_county_crop_reports.csv` | Crops and pasture in the [county agricultural commissioners' reports](https://www.nass.usda.gov/Statistics_by_State/California/Publications/AgComm/index.php), 1980 to 2020, added up for the state | USDA National Agricultural Statistics Service |
| `california_farm_census_crops.csv` | Safflower, sunflower and sorghum in the Census of Agriculture for California, [1992](https://www.nass.usda.gov/AgCensus/archive/files/1992-California-CHAPTER_2_County_Data-1570-Table-26.pdf) (with 1987) and [1997](https://agcensus.library.cornell.edu/wp-content/uploads/1997-California-CHAPTER_2_County_Data-1600-Table-27.pdf), copied by hand | US Census Bureau |
| `california_land_survey.csv` | California's land by use, thousand acres, 1982 to 2017, from tables 1 and 2 of the National Resources Inventory [2017 summary report](https://www.nrcs.usda.gov/sites/default/files/2022-10/2017NRISummary_Final.pdf), copied by hand. Each row adds up to the published total. Uses other than federal land and water leave out federal land | USDA Natural Resources Conservation Service |
| `california_forest_inventory.csv` | Forest area and growth, worked out from the [FIA DataMart](https://apps.fs.usda.gov/fia/datamart/) | USDA Forest Service |
| `california_shelf.csv` | Area of the ocean shelf by depth, measured from the [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) | Mapzen and its data providers |
| `IMPMANCA.csv`, `B187RA3A086NBEA.csv`, `B255RG3A086NBEA.csv`, `B253RG3A086NBEA.csv` | FRED series for manufactured imports into California, US real imports without petroleum, and US price indexes for imports and exports of goods, whole files | US Census Bureau, US Bureau of Economic Analysis |

### How to cut them again

1. Download the files into one folder and give them these names:
   - `FAF5.7.1_State.csv`, from `FAF5.7.1_State.zip`
   - `faf_1997-2012_state.csv`, from the Access file in `FAF5.7.1_Reprocessed_1997-2012_State_access.zip`: `mdb-export FILE.accdb FAF_571 > faf_1997-2012_state.csv`
   - `gcb2025.html`, the Global Carbon Budget page, saved as HTML
   - `nefba2026.xlsx`, the workbook from York University
   - `energy_commission.xlsx`, the Energy Commission workbook
   - `Complete_SEDS.csv`, `use_all_phy.csv`, `EMISSCO2TOTVTTTOCAA.csv`, `CAPOP.csv` and `owid-co2-data.csv`, as published
2. Run `python scripts/extract_sources.py FOLDER`.
   For harvests, forest and shelf, run `scripts/extract_counties.py`, `scripts/extract_crops.py`, `scripts/extract_crop_areas.py` and `scripts/extract_land.py`. Each lists the files it needs.
3. Run `python scripts/check_sources.py` to compare the workbooks with the extracts.

The freight tables are California's rows added up by good. Goods from other states are domestic shipments ending in California, goods from abroad are imports whose domestic leg ends there, and goods sent abroad are exports whose domestic leg starts there. The 2008 workbook uses 2007, and the 2022 workbook uses the average of 2017 and 2022.

### Not included

These inputs are typed into the workbooks without the original file here:

- **Census import and export weights by state.** The [Census trade API](https://api.census.gov/data/timeseries/intltrade/imports/statehs) now needs a key. The workbook totals could not be downloaded again.
- **Older state inventory, 1990 to 2004** (California Air Resources Board, 2007 edition, PDF), for imported electricity before 2000 and emissions in 1993 and 1997.
- **Net interstate electricity before 1985** (US Energy Information Administration). The source is named in the workbook, but the steps that turned it into CO2 were not recorded.
- **Jet fuel for flights to other states** in the 2003 to 2021 workbook, from the state inventory's fuel tables.
- **Container counts** (US Bureau of Transportation Statistics), for imports in 1997 and 2002.
- **Reported emissions and diesel volumes** (California Air Resources Board), and **fuel sales and gas deliveries** (US Energy Information Administration), for 2023 to 2026.
