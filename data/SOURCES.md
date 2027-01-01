# Sources and credits for the files in this folder

Compiled by Complexity Group for [California's Ecological Footprint, 1961 to 2026](https://www.complexitygroup.org/dashboard-california-ecological-footprint/), version 2.14.0.

The tables are under the GNU General Public License v3.0, like the dashboard. The source data remain under their own terms.

gha stands for global hectares: hectares of land or water with world-average productivity.

The figures for California are Complexity Group’s estimates.

Complexity Group’s estimates for 1961 to 1992, apart from 1977, are a rough reconstruction tied to the figures calculated for 1977 and 1993. Read them as five-year averages.

## `footprint_by_year.csv`

California’s Ecological Footprint, its range, biocapacity and population for every year, 1961 to 2026.

| Used for | Source | License or terms |
|---|---|---|
| Method. The 2008 estimate by land type that the other years start from | Global Footprint Network, [The Ecological Footprint and Biocapacity of California (2013), its methodology report and its 2008 workbook](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf) | © 2013 Global Footprint Network, all rights reserved. The workbook states no license |
| Yield and equivalence factors | York University Ecological Footprint Initiative, FoDaFo and Global Footprint Network, [National Footprint and Biocapacity Accounts, 2023 Edition, Calculation Factors 1.0](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| US change over time, used to move the land types from year to year. US Footprint, which the separate estimate follows from 2023 | York University and FoDaFo, [National Footprint and Biocapacity Accounts, 2026 Edition](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| CO2 released in California, and from imported electricity. Years before 2000 are scaled to it | California Air Resources Board, [California Greenhouse Gas Emission Inventory, 2000-2024, 2026 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 from imported electricity, 1990 to 1999, and CO2 released in California in 1993 | California Air Resources Board, [California Greenhouse Gas Inventory, 1990-2004, 2007 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| Imported electricity, 1985 to 1989 | California Energy Commission, [California Electrical Energy Generation, 1985 to 2018](https://www.energy.ca.gov/media/11877) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 released in California, 1961 to 2001. Imported electricity before 1985 | US Energy Information Administration, [State Energy Data System, and state CO2 emissions](https://www.eia.gov/state/seds/) | US government data, public domain in the United States |
| Change in emissions, 2025 | California Air Resources Board, [Mandatory greenhouse gas reporting](https://ww2.arb.ca.gov/mrr-data) | State of California data. No open license stated; see the publisher's conditions of use |
| Change in emissions, 2026 | US Energy Information Administration, [Natural gas deliveries in California and West Coast fuel sales](https://www.eia.gov/dnav/ng/hist/n3045ca2m.htm) | US government data, public domain in the United States |
| Goods traded with other states and countries. Years before 1997 start from the 1997 figures. Food, wood and paper traded | Oak Ridge National Laboratory and US Department of Transportation, [Freight Analysis Framework 5.7.1, state files](https://faf.ornl.gov/faf5/) | US government data. No license stated |
| Goods traded with other states in 1993, by weight and kind of good, from the surveys of 1993 and 1997. The years from 1978 to 1992 are tied to 1977 and 1993, and 1994 to 1996 are filled in. Effect of shippers other than factories, from the surveys of 2012, 2017 and 2022, used for 1977. Freight of crops and livestock | US Census Bureau and US Bureau of Transportation Statistics, [Commodity Flow Survey](https://www2.census.gov/programs-surveys/cfs/tables/) | US government data, public domain in the United States |
| Goods traded with other states in 1977, by weight and kind of good. Earlier years are carried back from 1977 | US Census Bureau; state-to-state values digitized by the National Bureau of Economic Research, [1977 Census of Transportation, Commodity Transportation Survey](https://www.nber.org/research/data/transportation-economics-21st-century-commodity-transportation-survey-data) | US government data, public domain in the United States. No license stated for the digitized file |
| Energy used to make goods in 1977 | US Census Bureau, [Census of Manufactures 1977, in the Statistical Abstract of the United States 1980, table 1453](https://www2.census.gov/library/publications/1980/compendia/statab/101ed/) | US government data, public domain in the United States |
| Energy used to make goods in 1998, to compare with 1977 | US Energy Information Administration, [Manufacturing Energy Consumption Survey 1998, table N4.2](https://www.eia.gov/consumption/manufacturing/data/1998/) | US government data, public domain in the United States |
| Factory output in 1977 and 1998 | Federal Reserve, [Industrial production indexes (FRED)](https://fred.stlouisfed.org/series/IPG325S) | US government data, public domain in the United States |
| Output of the coal plants outside California that its utilities partly owned, 1977 | US Energy Information Administration, [Power plant output, form 759](https://www.eia.gov/electricity/data/eia923/) | US government data, public domain in the United States |
| Goods traded with other countries. Years before 2010 are carried back | US Census Bureau, [International trade by state, import and export weights](https://api.census.gov/data/timeseries/intltrade/imports/statehs) | US government data, public domain in the United States |
| Trade through California customs districts, 1961 to 1996 | US Census Bureau, [Statistical Abstract of the United States, editions 1982 to 1998, and Historical Statistics of the United States](https://www2.census.gov/library/publications/1997/compendia/statab/117ed/tables/) | US government data, public domain in the United States |
| Prices used to turn customs values into amounts | US Bureau of Economic Analysis, [Price indexes of imported and exported goods (FRED series B255RG3A086NBEA and B253RG3A086NBEA)](https://fred.stlouisfed.org/series/B255RG3A086NBEA) | US government data, public domain in the United States |
| Share of CO2 taken up by the ocean | Global Carbon Project (Friedlingstein and others), [Global Carbon Budget 2025](https://doi.org/10.18160/gcp-2025) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| CO2 per unit of energy, and US CO2 per person for years without trade data. US CO2 per person | Our World in Data, [CO2 and greenhouse gas emissions dataset](https://github.com/owid/co2-data) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| World trade by sea, for the share of international ship and aircraft fuel | UN Trade and Development (UNCTAD), [Review of Maritime Transport](https://unctad.org) | © United Nations. No open license stated |
| US imports by sea, for the share of international ship and aircraft fuel | US Army Corps of Engineers, [Waterborne commerce of the United States](https://www.iwr.usace.army.mil) | US government data, public domain in the United States |
| Diesel made from soybean and canola oil used in California | California Air Resources Board, [Low Carbon Fuel Standard quarterly summaries](https://ww2.arb.ca.gov/resources/documents/low-carbon-fuel-standard-reporting-tool-quarterly-summaries) | State of California data. No open license stated; see the publisher's conditions of use |
| Soybean and canola oil used for fuel in the US | US Energy Information Administration, [Monthly Biofuels Capacity and Feedstocks Update](https://www.eia.gov/biofuels/update/) | US government data, public domain in the United States |
| Population | US Census Bureau, [Population estimates (FRED series CAPOP), with 1990 to 1999 as revised after the 2000 census](https://fred.stlouisfed.org/series/CAPOP) | US government data, public domain in the United States |
| Harvests and livestock, for the separate estimate. Harvests, for biocapacity | USDA National Agricultural Statistics Service, [Quick Stats and California annual statistical reviews](https://www.nass.usda.gov/datasets) | US government data, public domain in the United States |
| Harvests and livestock in 2022, for the separate estimate | California Department of Food and Agriculture, [California Agricultural Statistics Review 2022-2023](https://www.cdfa.ca.gov/Statistics/PDFs/2022-2023_california_agricultural_statistics_review.pdf) | State of California data. No open license stated; see the publisher's conditions of use |
| Rail freight of crops | Surface Transportation Board, [Public Use Waybill Sample](https://www.stb.gov/reports-data/waybill) | US government data, public domain in the United States |
| Fish landed and traded | NOAA Fisheries, [Commercial landings and foreign trade in fishery products](https://apps-st.fisheries.noaa.gov/ods/foss/trade_data/) | US government data, public domain in the United States |
| Timber harvest, 2002 | University of Montana, Bureau of Business and Economic Research, [California timber harvest, 2002](https://bber.umt.edu/FIR/HarvestCA.aspx) | No open license stated |
| Harvests of safflower, sunflower, sorghum, squash and pumpkins in years from 1980 without a state figure | USDA National Agricultural Statistics Service, [California county agricultural commissioners’ reports, 1980 to 2020](https://www.nass.usda.gov/Statistics_by_State/California/Publications/AgComm/index.php) | US government data, public domain in the United States |
| Level of the harvests in the county reports | US Census Bureau, [Census of Agriculture 1992 and 1997, California](https://www.nass.usda.gov/AgCensus/) | US government data, public domain in the United States |
| Area of pasture and range | USDA Natural Resources Conservation Service, [National Resources Inventory, 2017 summary report](https://www.nrcs.usda.gov/sites/default/files/2022-10/2017NRISummary_Final.pdf) | US government data, public domain in the United States |
| Forest growth in the 1991 to 1994 inventory, for the range | University of California Agriculture and Natural Resources, [Forestry, Forest Industry, and Forest Products Consumption in California, publication 8070](https://ucanr.edu/sites/forestry/files/326949.pdf) | Copyright University of California. One published figure is used |
| Harvests of fruit and nuts, for biocapacity | USDA Economic Research Service, [Fruit and Tree Nut Data](https://www.ers.usda.gov/data-products/fruit-and-tree-nuts-data) | US government data, public domain in the United States |
| California’s harvests in 1964 to 1979, and its share of US harvests in 1961 to 1979 | USDA, [Agricultural Statistics, editions of 1963, 1969, 1974, 1975, 1978, 1979 and 1981](https://archive.org/details/agriculturalstat00unab) | US government data, public domain in the United States |
| Harvest of safflower, 1961 to 1983 | Giannini Foundation of Agricultural Economics, University of California, [California Field Crops: Location and Trends in Acreage, Yields, and Production, 1945-1991](https://s.giannini.ucop.edu/uploads/giannini_public/83/d6/83d6a2a7-0a51-4aa5-83fe-0a3e7e64ffdf/941-field_crops.pdf) | Copyright University of California. One table of harvests is used |
| US harvests, for biocapacity | Food and Agriculture Organization of the United Nations, [FAOSTAT, crops and livestock products](https://www.fao.org/faostat/en/#data/QCL) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| Forest area and growth | USDA Forest Service, [Forest Inventory and Analysis, Forest Statistics of the U.S. 1977, Forest Resources of the United States 1992, and report PNW-GTR-983](https://apps.fs.usda.gov/fia/datamart/) | US government data, public domain in the United States |
| Depth of the ocean shelf | Mapzen and its data providers, hosted by AWS, [Terrain Tiles (ETOPO1 from the US National Oceanic and Atmospheric Administration; 3DEP, GMTED2010 and SRTM courtesy of the US Geological Survey)](https://registry.opendata.aws/terrain-tiles/) | Open data, credit required: https://github.com/tilezen/joerd/blob/master/docs/attribution.md |
| Area of inland water | US Census Bureau, [Statistical Abstract of the United States 2012, table 358](https://www2.census.gov/library/publications/2011/compendia/statab/131ed/tables/) | US government data, public domain in the United States |

## `land_types_by_year.csv`

California’s Ecological Footprint by land type for every year, 1961 to 2026.

| Used for | Source | License or terms |
|---|---|---|
| Method. The 2008 estimate by land type that the other years start from | Global Footprint Network, [The Ecological Footprint and Biocapacity of California (2013), its methodology report and its 2008 workbook](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf) | © 2013 Global Footprint Network, all rights reserved. The workbook states no license |
| Yield and equivalence factors | York University Ecological Footprint Initiative, FoDaFo and Global Footprint Network, [National Footprint and Biocapacity Accounts, 2023 Edition, Calculation Factors 1.0](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| US change over time, used to move the land types from year to year | York University and FoDaFo, [National Footprint and Biocapacity Accounts, 2026 Edition](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| CO2 released in California, and from imported electricity. Years before 2000 are scaled to it | California Air Resources Board, [California Greenhouse Gas Emission Inventory, 2000-2024, 2026 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 from imported electricity, 1990 to 1999, and CO2 released in California in 1993 | California Air Resources Board, [California Greenhouse Gas Inventory, 1990-2004, 2007 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| Imported electricity, 1985 to 1989 | California Energy Commission, [California Electrical Energy Generation, 1985 to 2018](https://www.energy.ca.gov/media/11877) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 released in California, 1961 to 2001. Imported electricity before 1985 | US Energy Information Administration, [State Energy Data System, and state CO2 emissions](https://www.eia.gov/state/seds/) | US government data, public domain in the United States |
| Change in emissions, 2025 | California Air Resources Board, [Mandatory greenhouse gas reporting](https://ww2.arb.ca.gov/mrr-data) | State of California data. No open license stated; see the publisher's conditions of use |
| Change in emissions, 2026 | US Energy Information Administration, [Natural gas deliveries in California and West Coast fuel sales](https://www.eia.gov/dnav/ng/hist/n3045ca2m.htm) | US government data, public domain in the United States |
| Goods traded with other states and countries. Years before 1997 start from the 1997 figures | Oak Ridge National Laboratory and US Department of Transportation, [Freight Analysis Framework 5.7.1, state files](https://faf.ornl.gov/faf5/) | US government data. No license stated |
| Goods traded with other states in 1993, by weight and kind of good, from the surveys of 1993 and 1997. The years from 1978 to 1992 are tied to 1977 and 1993, and 1994 to 1996 are filled in. Effect of shippers other than factories, from the surveys of 2012, 2017 and 2022, used for 1977 | US Census Bureau and US Bureau of Transportation Statistics, [Commodity Flow Survey](https://www2.census.gov/programs-surveys/cfs/tables/) | US government data, public domain in the United States |
| Goods traded with other states in 1977, by weight and kind of good. Earlier years are carried back from 1977 | US Census Bureau; state-to-state values digitized by the National Bureau of Economic Research, [1977 Census of Transportation, Commodity Transportation Survey](https://www.nber.org/research/data/transportation-economics-21st-century-commodity-transportation-survey-data) | US government data, public domain in the United States. No license stated for the digitized file |
| Energy used to make goods in 1977 | US Census Bureau, [Census of Manufactures 1977, in the Statistical Abstract of the United States 1980, table 1453](https://www2.census.gov/library/publications/1980/compendia/statab/101ed/) | US government data, public domain in the United States |
| Energy used to make goods in 1998, to compare with 1977 | US Energy Information Administration, [Manufacturing Energy Consumption Survey 1998, table N4.2](https://www.eia.gov/consumption/manufacturing/data/1998/) | US government data, public domain in the United States |
| Factory output in 1977 and 1998 | Federal Reserve, [Industrial production indexes (FRED)](https://fred.stlouisfed.org/series/IPG325S) | US government data, public domain in the United States |
| Output of the coal plants outside California that its utilities partly owned, 1977 | US Energy Information Administration, [Power plant output, form 759](https://www.eia.gov/electricity/data/eia923/) | US government data, public domain in the United States |
| Goods traded with other countries. Years before 2010 are carried back | US Census Bureau, [International trade by state, import and export weights](https://api.census.gov/data/timeseries/intltrade/imports/statehs) | US government data, public domain in the United States |
| Trade through California customs districts, 1961 to 1996 | US Census Bureau, [Statistical Abstract of the United States, editions 1982 to 1998, and Historical Statistics of the United States](https://www2.census.gov/library/publications/1997/compendia/statab/117ed/tables/) | US government data, public domain in the United States |
| Prices used to turn customs values into amounts | US Bureau of Economic Analysis, [Price indexes of imported and exported goods (FRED series B255RG3A086NBEA and B253RG3A086NBEA)](https://fred.stlouisfed.org/series/B255RG3A086NBEA) | US government data, public domain in the United States |
| Share of CO2 taken up by the ocean | Global Carbon Project (Friedlingstein and others), [Global Carbon Budget 2025](https://doi.org/10.18160/gcp-2025) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| CO2 per unit of energy, and US CO2 per person for years without trade data | Our World in Data, [CO2 and greenhouse gas emissions dataset](https://github.com/owid/co2-data) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| World trade by sea, for the share of international ship and aircraft fuel | UN Trade and Development (UNCTAD), [Review of Maritime Transport](https://unctad.org) | © United Nations. No open license stated |
| US imports by sea, for the share of international ship and aircraft fuel | US Army Corps of Engineers, [Waterborne commerce of the United States](https://www.iwr.usace.army.mil) | US government data, public domain in the United States |
| Diesel made from soybean and canola oil used in California | California Air Resources Board, [Low Carbon Fuel Standard quarterly summaries](https://ww2.arb.ca.gov/resources/documents/low-carbon-fuel-standard-reporting-tool-quarterly-summaries) | State of California data. No open license stated; see the publisher's conditions of use |
| Soybean and canola oil used for fuel in the US | US Energy Information Administration, [Monthly Biofuels Capacity and Feedstocks Update](https://www.eia.gov/biofuels/update/) | US government data, public domain in the United States |
| Population | US Census Bureau, [Population estimates (FRED series CAPOP), with 1990 to 1999 as revised after the 2000 census](https://fred.stlouisfed.org/series/CAPOP) | US government data, public domain in the United States |

## `footprint.csv`

California’s Ecological Footprint and biocapacity by land type in the four years calculated in full, with the US average for 2022, 1997 to 2022.

| Used for | Source | License or terms |
|---|---|---|
| Method. The 2008 estimate by land type that the other years start from | Global Footprint Network, [The Ecological Footprint and Biocapacity of California (2013), its methodology report and its 2008 workbook](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf) | © 2013 Global Footprint Network, all rights reserved. The workbook states no license |
| Yield and equivalence factors | York University Ecological Footprint Initiative, FoDaFo and Global Footprint Network, [National Footprint and Biocapacity Accounts, 2023 Edition, Calculation Factors 1.0](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| US change over time, used to move the land types from year to year. US averages, worked out per person from the published totals and rounded | York University and FoDaFo, [National Footprint and Biocapacity Accounts, 2026 Edition](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| CO2 released in California, and from imported electricity. Years before 2000 are scaled to it | California Air Resources Board, [California Greenhouse Gas Emission Inventory, 2000-2024, 2026 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 from imported electricity, 1990 to 1999, and CO2 released in California in 1993 | California Air Resources Board, [California Greenhouse Gas Inventory, 1990-2004, 2007 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 released in California, 1961 to 2001 | US Energy Information Administration, [State Energy Data System, and state CO2 emissions](https://www.eia.gov/state/seds/) | US government data, public domain in the United States |
| Goods traded with other states and countries. Years before 1997 start from the 1997 figures. Food, wood and paper traded | Oak Ridge National Laboratory and US Department of Transportation, [Freight Analysis Framework 5.7.1, state files](https://faf.ornl.gov/faf5/) | US government data. No license stated |
| Goods traded with other countries. Years before 2010 are carried back | US Census Bureau, [International trade by state, import and export weights](https://api.census.gov/data/timeseries/intltrade/imports/statehs) | US government data, public domain in the United States |
| Share of CO2 taken up by the ocean | Global Carbon Project (Friedlingstein and others), [Global Carbon Budget 2025](https://doi.org/10.18160/gcp-2025) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| CO2 per unit of energy, and US CO2 per person for years without trade data. US CO2 per person | Our World in Data, [CO2 and greenhouse gas emissions dataset](https://github.com/owid/co2-data) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| World trade by sea, for the share of international ship and aircraft fuel | UN Trade and Development (UNCTAD), [Review of Maritime Transport](https://unctad.org) | © United Nations. No open license stated |
| US imports by sea, for the share of international ship and aircraft fuel | US Army Corps of Engineers, [Waterborne commerce of the United States](https://www.iwr.usace.army.mil) | US government data, public domain in the United States |
| Diesel made from soybean and canola oil used in California | California Air Resources Board, [Low Carbon Fuel Standard quarterly summaries](https://ww2.arb.ca.gov/resources/documents/low-carbon-fuel-standard-reporting-tool-quarterly-summaries) | State of California data. No open license stated; see the publisher's conditions of use |
| Soybean and canola oil used for fuel in the US | US Energy Information Administration, [Monthly Biofuels Capacity and Feedstocks Update](https://www.eia.gov/biofuels/update/) | US government data, public domain in the United States |
| Population | US Census Bureau, [Population estimates (FRED series CAPOP), with 1990 to 1999 as revised after the 2000 census](https://fred.stlouisfed.org/series/CAPOP) | US government data, public domain in the United States |
| Harvests and livestock, for the separate estimate. Harvests, for biocapacity | USDA National Agricultural Statistics Service, [Quick Stats and California annual statistical reviews](https://www.nass.usda.gov/datasets) | US government data, public domain in the United States |
| Harvests and livestock in 2022, for the separate estimate | California Department of Food and Agriculture, [California Agricultural Statistics Review 2022-2023](https://www.cdfa.ca.gov/Statistics/PDFs/2022-2023_california_agricultural_statistics_review.pdf) | State of California data. No open license stated; see the publisher's conditions of use |
| Freight of crops and livestock | US Census Bureau and US Bureau of Transportation Statistics, [Commodity Flow Survey](https://www2.census.gov/programs-surveys/cfs/tables/) | US government data, public domain in the United States |
| Rail freight of crops | Surface Transportation Board, [Public Use Waybill Sample](https://www.stb.gov/reports-data/waybill) | US government data, public domain in the United States |
| Fish landed and traded | NOAA Fisheries, [Commercial landings and foreign trade in fishery products](https://apps-st.fisheries.noaa.gov/ods/foss/trade_data/) | US government data, public domain in the United States |
| Timber harvest, 2002 | University of Montana, Bureau of Business and Economic Research, [California timber harvest, 2002](https://bber.umt.edu/FIR/HarvestCA.aspx) | No open license stated |
| Harvests of safflower, sunflower, sorghum, squash and pumpkins in years from 1980 without a state figure | USDA National Agricultural Statistics Service, [California county agricultural commissioners’ reports, 1980 to 2020](https://www.nass.usda.gov/Statistics_by_State/California/Publications/AgComm/index.php) | US government data, public domain in the United States |
| Level of the harvests in the county reports | US Census Bureau, [Census of Agriculture 1992 and 1997, California](https://www.nass.usda.gov/AgCensus/) | US government data, public domain in the United States |
| Area of pasture and range | USDA Natural Resources Conservation Service, [National Resources Inventory, 2017 summary report](https://www.nrcs.usda.gov/sites/default/files/2022-10/2017NRISummary_Final.pdf) | US government data, public domain in the United States |
| Forest growth in the 1991 to 1994 inventory, for the range | University of California Agriculture and Natural Resources, [Forestry, Forest Industry, and Forest Products Consumption in California, publication 8070](https://ucanr.edu/sites/forestry/files/326949.pdf) | Copyright University of California. One published figure is used |
| Harvests of fruit and nuts, for biocapacity | USDA Economic Research Service, [Fruit and Tree Nut Data](https://www.ers.usda.gov/data-products/fruit-and-tree-nuts-data) | US government data, public domain in the United States |
| US harvests, for biocapacity | Food and Agriculture Organization of the United Nations, [FAOSTAT, crops and livestock products](https://www.fao.org/faostat/en/#data/QCL) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| Forest area and growth | USDA Forest Service, [Forest Inventory and Analysis, Forest Statistics of the U.S. 1977, Forest Resources of the United States 1992, and report PNW-GTR-983](https://apps.fs.usda.gov/fia/datamart/) | US government data, public domain in the United States |
| Depth of the ocean shelf | Mapzen and its data providers, hosted by AWS, [Terrain Tiles (ETOPO1 from the US National Oceanic and Atmospheric Administration; 3DEP, GMTED2010 and SRTM courtesy of the US Geological Survey)](https://registry.opendata.aws/terrain-tiles/) | Open data, credit required: https://github.com/tilezen/joerd/blob/master/docs/attribution.md |
| Area of inland water | US Census Bureau, [Statistical Abstract of the United States 2012, table 358](https://www2.census.gov/library/publications/2011/compendia/statab/131ed/tables/) | US government data, public domain in the United States |

## `carbon_components.csv`

What makes up California’s carbon Footprint, 1993 to 2022.

| Used for | Source | License or terms |
|---|---|---|
| Method | Global Footprint Network, [The Ecological Footprint and Biocapacity of California (2013), its methodology report and its 2008 workbook](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf) | © 2013 Global Footprint Network, all rights reserved. The workbook states no license |
| Yield and equivalence factors | York University Ecological Footprint Initiative, FoDaFo and Global Footprint Network, [National Footprint and Biocapacity Accounts, 2023 Edition, Calculation Factors 1.0](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| CO2 released in California, and from imported electricity. Years before 2000 are scaled to it | California Air Resources Board, [California Greenhouse Gas Emission Inventory, 2000-2024, 2026 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 from imported electricity, 1990 to 1999, and CO2 released in California in 1993 | California Air Resources Board, [California Greenhouse Gas Inventory, 1990-2004, 2007 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
| CO2 released in California, 1961 to 2001 | US Energy Information Administration, [State Energy Data System, and state CO2 emissions](https://www.eia.gov/state/seds/) | US government data, public domain in the United States |
| Goods traded with other states and countries. Years before 1997 start from the 1997 figures | Oak Ridge National Laboratory and US Department of Transportation, [Freight Analysis Framework 5.7.1, state files](https://faf.ornl.gov/faf5/) | US government data. No license stated |
| Goods traded with other states in 1993, by weight and kind of good, from the surveys of 1993 and 1997. The years from 1978 to 1992 are tied to 1977 and 1993, and 1994 to 1996 are filled in | US Census Bureau and US Bureau of Transportation Statistics, [Commodity Flow Survey](https://www2.census.gov/programs-surveys/cfs/tables/) | US government data, public domain in the United States |
| Goods traded with other countries. Years before 2010 are carried back | US Census Bureau, [International trade by state, import and export weights](https://api.census.gov/data/timeseries/intltrade/imports/statehs) | US government data, public domain in the United States |
| Trade through California customs districts, 1961 to 1996 | US Census Bureau, [Statistical Abstract of the United States, editions 1982 to 1998, and Historical Statistics of the United States](https://www2.census.gov/library/publications/1997/compendia/statab/117ed/tables/) | US government data, public domain in the United States |
| Prices used to turn customs values into amounts | US Bureau of Economic Analysis, [Price indexes of imported and exported goods (FRED series B255RG3A086NBEA and B253RG3A086NBEA)](https://fred.stlouisfed.org/series/B255RG3A086NBEA) | US government data, public domain in the United States |
| Share of CO2 taken up by the ocean | Global Carbon Project (Friedlingstein and others), [Global Carbon Budget 2025](https://doi.org/10.18160/gcp-2025) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| CO2 per unit of energy, and US CO2 per person for years without trade data | Our World in Data, [CO2 and greenhouse gas emissions dataset](https://github.com/owid/co2-data) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| World trade by sea, for the share of international ship and aircraft fuel | UN Trade and Development (UNCTAD), [Review of Maritime Transport](https://unctad.org) | © United Nations. No open license stated |
| US imports by sea, for the share of international ship and aircraft fuel | US Army Corps of Engineers, [Waterborne commerce of the United States](https://www.iwr.usace.army.mil) | US government data, public domain in the United States |
| Population | US Census Bureau, [Population estimates (FRED series CAPOP), with 1990 to 1999 as revised after the 2000 census](https://fred.stlouisfed.org/series/CAPOP) | US government data, public domain in the United States |

## `biocapacity_by_land_type.csv`

California’s biocapacity by land type for every year, 1961 to 2026.

| Used for | Source | License or terms |
|---|---|---|
| Method | Global Footprint Network, [The Ecological Footprint and Biocapacity of California (2013), its methodology report and its 2008 workbook](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf) | © 2013 Global Footprint Network, all rights reserved. The workbook states no license |
| Yield and equivalence factors | York University Ecological Footprint Initiative, FoDaFo and Global Footprint Network, [National Footprint and Biocapacity Accounts, 2023 Edition, Calculation Factors 1.0](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |
| Population | US Census Bureau, [Population estimates (FRED series CAPOP), with 1990 to 1999 as revised after the 2000 census](https://fred.stlouisfed.org/series/CAPOP) | US government data, public domain in the United States |
| Harvests, for biocapacity | USDA National Agricultural Statistics Service, [Quick Stats and California annual statistical reviews](https://www.nass.usda.gov/datasets) | US government data, public domain in the United States |
| Harvests of safflower, sunflower, sorghum, squash and pumpkins in years from 1980 without a state figure | USDA National Agricultural Statistics Service, [California county agricultural commissioners’ reports, 1980 to 2020](https://www.nass.usda.gov/Statistics_by_State/California/Publications/AgComm/index.php) | US government data, public domain in the United States |
| Level of the harvests in the county reports | US Census Bureau, [Census of Agriculture 1992 and 1997, California](https://www.nass.usda.gov/AgCensus/) | US government data, public domain in the United States |
| Area of pasture and range | USDA Natural Resources Conservation Service, [National Resources Inventory, 2017 summary report](https://www.nrcs.usda.gov/sites/default/files/2022-10/2017NRISummary_Final.pdf) | US government data, public domain in the United States |
| Forest growth in the 1991 to 1994 inventory, for the range | University of California Agriculture and Natural Resources, [Forestry, Forest Industry, and Forest Products Consumption in California, publication 8070](https://ucanr.edu/sites/forestry/files/326949.pdf) | Copyright University of California. One published figure is used |
| Harvests of fruit and nuts, for biocapacity | USDA Economic Research Service, [Fruit and Tree Nut Data](https://www.ers.usda.gov/data-products/fruit-and-tree-nuts-data) | US government data, public domain in the United States |
| California’s harvests in 1964 to 1979, and its share of US harvests in 1961 to 1979 | USDA, [Agricultural Statistics, editions of 1963, 1969, 1974, 1975, 1978, 1979 and 1981](https://archive.org/details/agriculturalstat00unab) | US government data, public domain in the United States |
| Harvest of safflower, 1961 to 1983 | Giannini Foundation of Agricultural Economics, University of California, [California Field Crops: Location and Trends in Acreage, Yields, and Production, 1945-1991](https://s.giannini.ucop.edu/uploads/giannini_public/83/d6/83d6a2a7-0a51-4aa5-83fe-0a3e7e64ffdf/941-field_crops.pdf) | Copyright University of California. One table of harvests is used |
| US harvests, for biocapacity | Food and Agriculture Organization of the United Nations, [FAOSTAT, crops and livestock products](https://www.fao.org/faostat/en/#data/QCL) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| Forest area and growth | USDA Forest Service, [Forest Inventory and Analysis, Forest Statistics of the U.S. 1977, Forest Resources of the United States 1992, and report PNW-GTR-983](https://apps.fs.usda.gov/fia/datamart/) | US government data, public domain in the United States |
| Depth of the ocean shelf | Mapzen and its data providers, hosted by AWS, [Terrain Tiles (ETOPO1 from the US National Oceanic and Atmospheric Administration; 3DEP, GMTED2010 and SRTM courtesy of the US Geological Survey)](https://registry.opendata.aws/terrain-tiles/) | Open data, credit required: https://github.com/tilezen/joerd/blob/master/docs/attribution.md |
| Area of inland water | US Census Bureau, [Statistical Abstract of the United States 2012, table 358](https://www2.census.gov/library/publications/2011/compendia/statab/131ed/tables/) | US government data, public domain in the United States |

## `us_by_year.csv`

US average Ecological Footprint and biocapacity, 1961 to 2025.

| Used for | Source | License or terms |
|---|---|---|
| US averages, worked out per person from the published totals and rounded | York University and FoDaFo, [National Footprint and Biocapacity Accounts, 2026 Edition](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |

## `us_biocapacity_by_land_type.csv`

US average biocapacity by land type, 1961 to 2025.

| Used for | Source | License or terms |
|---|---|---|
| US averages, worked out per person from the published totals and rounded | York University and FoDaFo, [National Footprint and Biocapacity Accounts, 2026 Edition](https://footprint.info.yorku.ca/data/) | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ |

## `co2_by_sector.csv`

California’s CO2 emissions by sector, million tonnes, 2000 to 2024.

| Used for | Source | License or terms |
|---|---|---|
| CO2 released in California and from imported electricity, added up by sector | California Air Resources Board, [California Greenhouse Gas Emission Inventory, 2000-2024, 2026 Edition](https://ww2.arb.ca.gov/ghg-inventory-data) | State of California data. No open license stated; see the publisher's conditions of use |
