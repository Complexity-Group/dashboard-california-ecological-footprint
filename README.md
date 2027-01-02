# California's Ecological Footprint, 1961 to 2026

**Live dashboard:** https://www.complexitygroup.org/dashboard-california-ecological-footprint/

**Principal Investigator:** [Dr. Garry Sotnik](https://www.linkedin.com/in/garry-sotnik/)

A dashboard of California's Ecological Footprint in eight tabs:

- **1960s**, **1970s**, **1980s**, **1990s**, **2000s**, **2010s** and **2020s**: one tab for each decade, with every year's figures and how each was made. The 1960s start in 1961 and the 2020s run to 2026. The years calculated in full are covered in detail in their decade: 1997, 2002, 2008 and 2022
- **1961–2026**: the trend over every year, and a closer comparison of the four years calculated in full

Every tab compares California with the United States average, 1961 to 2025.

| Global hectares per person | 1997 | 2002 | 2008 | 2022 |
|---|---|---|---|---|
| Best estimate | 7.33 | 8.01 | 7.30 | 6.00 |
| Indicative range | 6.71 to 7.96 | 7.39 to 8.63 | 6.67 to 7.92 | 5.38 to 6.63 |
| Separate estimate, from other data | 7.11 | 7.69 | 6.99 | 5.73 |

The Footprint per person likely peaked in the late 1970s, at about 8.7 (7.9 to 9.5) as a five-year average, and has fallen by about 30% since. The peak rests on a rough reconstruction of most years before 1993, and on a calculation for 1977 that could be about 0.8 too high or too low. The firmer finding is the fall of 18% from 1997 to 2022. There is no clear change since, at 5.9 a year through 2026. In 2022, California was 20% below the US average of 7.49.

## What changed in version 2.16.2

On phones, the US and California biocapacity labels in the trend chart no longer overlap, and the "Change" column heading fits its column. No figure changed.

## What changed in version 2.16.1

The estimates are the same. The list of sources at the foot of the page shows the main sources, and a "Read more" button opens the rest.

## What changed in version 2.16.0

The estimates are the same. The notes and the method show their first part, and a "Read more" button opens the rest. Printed pages include the whole text.

## What changed in version 2.15.1

Some figures in the notes now match the data behind them. No result changes.

- the fall from 1997 to 2022 is 1.33 global hectares per person, not 1.32
- carrying 2002 back to 1997 missed by 0.47, not 0.48, on the 1961–2026 tab and on the tabs for the 1960s, 1970s and 1980s
- the share of cropland biocapacity in 1961 to 1975 and in 1979 that rests on California's share of US harvests is 5% to 24% in the list of limits below, as on the page. It was 6% to 27%
- the 1980s tab and the list of limits also give this share for 1980 to 1983, 9% to 13%

## What changed in version 2.15.0

Built-up land uses corrected crop yields, in every year. It is counted as if it were average California cropland, so it depends on how California's crop yields compare with the world's. The same correction applies to its biocapacity. No finding changes: the fall from 1997 to 2022 is still 18%, and California was still 20% below the US average in 2022.

| Global hectares per person | 1961 | 1977 | 1993 | 1997 | 2002 | 2008 | 2022 |
|---|---|---|---|---|---|---|---|
| Footprint, now | 7.06 | 9.17 | 7.12 | 7.33 | 8.01 | 7.30 | 6.00 |
| Footprint, before | 7.06 | 9.16 | 7.11 | 7.32 | 8.00 | 7.27 | 6.00 |
| Biocapacity, now | 2.38 | 1.95 | 1.47 | 1.47 | 1.36 | 1.31 | 1.15 |
| Biocapacity, before | 2.37 | 1.94 | 1.46 | 1.46 | 1.35 | 1.28 | 1.15 |

California's crop yields are now 1.94 times the world's in 1997, 1.99 in 2002, 2.12 in 2008 and 2.13 in 2022. They were 1.80, 1.86, 1.66 and 2.11. The corrections:

- **alfalfa** is counted at green weight and **prunes** at fresh weight, as the world yields are. Version 2.14.0 and version 2.12.0 did this for biocapacity
- **2008 had other errors, and changes the most.** The barley harvest was 20 times too low, cotton lacked its seed, and prunes were missing. Areas planted were used in place of areas harvested for corn, wheat, oats and barley, which counted corn grown for silage twice
- **every harvest and area** of the 1997, 2002, 2008 and 2022 workbooks is checked against the records, and some are replaced. The result is on the new Crop yields sheet of each workbook, and the areas are in `source-files/extracts/california_crop_areas.csv`
- the other years follow these four, as before

Checked and left as it was: **the cropland Footprint does not use California's harvests.** It starts from a 2008 estimate based on household spending and follows the US accounts. Those accounts use FAO data, where US alfalfa is at green weight (24.4 tonnes per hectare around 2000, in [maps built on them](https://geodata.ucdavis.edu/geodata/crops/monfreda/)) and US plums include prunes at fresh weight. The separate estimate takes its cropland from food tonnages and California's harvest, and how it weighed alfalfa and prunes is not recorded. If it has both errors in full, it would be up to 0.04 higher, and the range would be 0.61 instead of 0.62.

## What changed in version 2.14.0

Biocapacity for 1977 is calculated from that year's own records, and two inputs are corrected in every year. The Footprint is the same.

| Biocapacity, global hectares per person | 1961 | 1965 | 1970 | 1977 | 1980 | 1993 | 2022 |
|---|---|---|---|---|---|---|---|
| Now | 2.37 | 2.20 | 2.05 | 1.94 | 1.94 | 1.46 | 1.15 |
| Before | 2.29 | 2.11 | 1.97 | 1.87 | 1.88 | 1.41 | 1.12 |

The range for 1977 is 1.68 to 2.16. Two corrections raise every year, by 0.02 to 0.09:

- **alfalfa** is counted at green weight. California's records give dry hay, and the world yield it was compared with is for green weight. That gave California's alfalfa about half the world's yield, although the state's hay yields are about twice the US average. [Crop maps](https://geodata.ucdavis.edu/geodata/crops/monfreda/) built on the same FAO data (Monfreda, Ramankutty and Foley, 2008) give California 47.4 tonnes per hectare around 2000, 3.05 times its hay yield. The correction adds 0.05 in 1977 and 0.01 in 2022. The same maps show that the US figures behind the world yield are also at green weight
- **the ocean** has a yield for California, 1.41 times the world average. Before, it had the US average, 1.06. It comes from satellite measurements off California in 1996 to 2006 ([Barlow, Kahru and Mitchell, 2008](https://ccelter.ucsd.edu/wp-content/uploads/bibliodocs/082ccelter.pdf)). It adds 0.02 in 1977 and 0.01 in 2022

The rest of this work is on 1977 and the harvests before 1984:

- **crops**: about a third of cropland biocapacity in 1977 rested on California's share of US harvests. Now almost none does. California's harvests of 31 crops or groups of crops in 1976 to 1978 are copied from *Agricultural Statistics* 1979, and nine of them are recorded for every year from 1964 to 1978. Grapes, peaches, pears and tomatoes are added for more years from other editions. In 1961 to 1975, 5% to 24% of cropland still rests on California's share of US harvests, now set from closer years
- **safflower** was the largest crop without a record. A University of California report gives its harvest for 1957 to 1987. In 1977 it was 126,000 tonnes, where the estimate was 127,000. In 1964 to 1969 it was about a quarter more than the estimate
- **forest** is unchanged, because growth is held the same in every year. The Forest Service's survey for 1976 measured 791 million cubic feet of net growth a year on commercial timberland, against the 1,086 used. A [second report](https://research.fs.usda.gov/treesearch/26355), for 1975, gives 802 million. Both are now in the measured series, and biocapacity with measured growth is 1.70 in 1977
- **grazing land** stays at the 1982 land survey. The 1977 survey is published only in round millions of acres and its method was later changed. A second land use series gives an area in 1978 that is 1.4% above 1982
- **world yields**: with the world crop yields of 1977 instead of those of 2008, cropland in 1977 is 1% lower. In 1961 and 1970 it is 8% lower, and in 2022 4% higher. The yields of 2008 are kept
- **the drought** is not counted, because the accounts hold grazing yields the same in every year. In the 1976-77 season, two research stations recorded 40% to 60% of their usual range forage (University of California, [ANR publication 8018](https://ucanr.edu/sites/default/files/2020-12/341043.pdf)). Counting it would lower 1977 by about 0.07
- **hay other than alfalfa** is still left out, because no world yield on a known basis was found. It would add at least 0.01
- not found: a productivity for grazing land across the state, or for cities and inland water, in 1977, and harvests of sunflower, squash and pistachios that year, which are under 1% of cropland

## What changed in version 2.13.0

The year 1977 is now calculated, and the other years before 1993 are tied to it as well as to 1993. The figures from 1993 on are the same.

- **1977 is 9.16 (8.35 to 9.98).** It was 8.98 (7.96 to 10.00) when carried back from 1993. It uses state emissions, power plant records, customs records, home building and world fuel use for 1977, and the 1977 Commodity Transportation Survey for goods traded with other states
- **goods use the energy factories used in 1977.** The Census of Manufactures gives the energy, and the 1998 energy survey is the comparison. Per unit of output, chemicals took 39% more energy in 1977 than in 1998, metals 20% more, and cement, glass and concrete 77% more. Net goods from other states rise from 0.83 to 1.01 before the steps below
- **the survey covers factories only.** In the surveys of 2012, 2017 and 2022, other shippers lowered the net inflow by 0.33 to 0.39 per person, almost all of it factory goods sold on by wholesalers. That part is scaled with imports through California's ports, which were 16% of the 2012 level per person in 1977, after inflation. The allowance is 0.10. The range allows for an error of half the later average
- **electricity from other states** uses the output of every power plant and the sales of electricity in 11 western states, for each year from 1970 to 1984. California's share of the Mohave, Four Corners and Navajo coal plants is counted first. The rest follows the surpluses of the Northwest and the Southwest. The method comes out 11% below the state inventory for 1990 and 13% below for 1995, so it is raised to match 1990. 1977 stays at 35 million tonnes of CO2, because the drought left the Northwest little hydropower to sell. 1976 falls from 50 to 28 and 1984 from 63 to 50. 1961 to 1969 use the 1970 rate. 1985 to 1989 are not changed
- **forest products for 1961 to 1992 follow home building in California.** New homes took about a quarter of US forest products in 1977, and California built 16% of them with 10% of the population. Forest products in 1977 rise from 1.11 to 1.29. The correction is largest around 1961 (from 1.08 to 1.46) and close to zero in 1993. It assumes that wood for new homes follows the number of homes authorized, with an apartment counted as 0.355 of a house
- **customs exports for 1976 to 1979** come from published totals for the Los Angeles and San Francisco customs regions. They had been filled in between 1975 and 1980. Exports in 1977 fall from $15.1 to $11.9 billion
- 1961 to 1976 are carried back from 1977, and 1978 to 1992 move evenly between the two calculations. 1961 goes from 6.69 to 7.06, 1970 from 8.21 to 8.23 and 1990 from 7.65 to 7.76. The peak five-year average goes from 8.70 to 8.69
- the change is a test of the method: carrying 1993 back 16 years, without the home building, missed the 1977 calculation by 0.16
- checked and left as it was: food, because surveys from 1965 and 1977 show only small differences between the West and the country, and the energy used to make goods, because a comparison with tonnes of chemicals and metals produced points in both directions
- not found: the computer tape of the 1977 Multiregional Input-Output Accounts, which covered all shippers. Factory surveys for 1963, 1967 and 1972 show only total weight for the Los Angeles and San Francisco areas, so no earlier year can be calculated this way

## What changed in version 2.12.0

Biocapacity for 1993 is checked against records from that time, and every year is calculated again with what they show. The Footprint is the same.

| Biocapacity, global hectares per person | 1961 | 1993 | 1997 | 2002 | 2008 | 2022 | 2026 |
|---|---|---|---|---|---|---|---|
| Now | 2.29 | 1.41 | 1.41 | 1.30 | 1.24 | 1.12 | 1.15 |
| Before | 2.25 | 1.39 | 1.40 | 1.29 | 1.23 | 1.12 | 1.15 |

The range for 1993 is 1.35 to 1.56.

- **crops without a state figure in 1993** now come from the county agricultural commissioners' reports: safflower, sunflower, sorghum, squash and pumpkins. Farm census and state records set their level. Safflower was the largest gap. It was estimated at 134,000 tonnes for 1993 and is now 220,000. The farm census of 1992 supports the county reports: 151,000 tonnes against 144,000, where the old method gave 102,000
- **prunes** are counted at fresh weight in every year. They are recorded dried, but the world yield they are compared with is for fresh plums
- **grazing land** is the pasture and range that is not federal, from the National Resources Inventory, a US land survey taken every five years from 1982 to 2017. It is 21.7 million acres in 1993, 22.7 million in 1982 and 20.5 million in 2017. Before, a round figure of 20 million acres without a year was used for all years. The county reports give 21.9 million for 1993
- **forest** is unchanged, because it follows the national accounts and holds growth the same in every year. The state inventory of 1991 to 1994 found about 1,300 million cubic feet a year, against the 1,086 used. It is now in the measured series, so biocapacity with measured growth is 1.50 in 1993
- **inland water and built-up land** are unchanged. The land survey gives 1.8 million acres of inland water for 1992, 2% less than the figure used. It would raise built-up land in 1993 by less than 0.01
- on the page, the 1990s tab shows 1993 beside 1997 for the total, land types and biocapacity, as it did for carbon. Notes, sources and table texts describe the new data
- not found: a productivity for California's ocean, grazing land or cities in 1993, and harvests of some minor vegetables

## What changed in version 2.11.0

The year 1993 is now calculated, and the years around it start from that calculation. The figures from 1997 on are the same.

- **1993 is 7.11 (6.43 to 7.79).** It uses that year's emissions, imported electricity, customs records, fuel use and the 1993 Commodity Flow Survey, a national survey of freight. The energy used to make goods, the mix of goods traded abroad, and the land types other than carbon are adjusted from 1997. The reconstruction it replaces also gave 7.11, with a range of 6.35 to 7.87, so the figure is confirmed rather than changed
- goods traded with other states use the survey's tables by kind of good. The 1993 survey has an older list of goods, and the 1997 US report, which restates 1993 in the newer list, is used to match them. Cells withheld in the survey are filled in from the value of the goods, their weight in the 1997 survey and the state totals. They are about a quarter of the weight into California. In a test that hid published figures, this missed the total carbon by 4%. The figure is the average of total weight and weight by kind of good. In the years with known answers (1997, 2002 and 2017), the average came closer than total weight for goods in and for goods out, and about as close for the net
- US imports by sea in 1993 are a published figure (648.8 million short tons), not an estimate (638.6)
- other 1993 inputs were checked against fuel sales, miles flown, customs weights, a US land survey, factory energy surveys, store sales by state and building permits. They support the figures used, and the gaps they show are in the range. The results are on the Other checks sheet of the 1993 workbook
- the survey was tested against the freight tables in years that have both. Moving trade between 1997 and 2002 with the survey missed the tables by about 0.1. Over ten years or more it missed by 0.3 to 0.4, so it is not used further back
- 1961 to 1992 are carried back from 1993, not 1997. They change by 0.02 at most, and the peak five-year average moves from 8.72 to 8.70
- 1994 to 1996 are no longer part of the rough reconstruction. They use each year's own emissions and customs records, with trade with other states filled in between 1993 and 1997
- the 1977 Commodity Transportation Survey was read from page images and used as a check. It covers only shipments from factories and gives a net inflow of goods from other states of about 0.8 per person, which is in line with the estimate. An earlier note here that it might lower the 1970s was based on weight alone and is withdrawn

## What changed in version 2.10.1

The estimates are the same. The lines for the US averages are thinner than the lines for California in every chart.

## What changed in version 2.10.0

The estimates are the same. In the trend charts and the yearly chart of each decade, California and the US both have solid lines, told apart by color and labels. A broken line now always marks a different kind of figure: the Footprint with the ocean's share of CO2 held at its 1997 level, or a land type held at its 2022 level. The six land type charts also show the US average Footprint and biocapacity, which end in 2023. Their download has new columns at the end, for California's biocapacity and the US averages by land type.

## What changed in version 2.9.0

The estimates are the same. Every download now lists its sources, with their links and licenses, and credits Complexity Group for compiling it. Each one comes in two forms:

- an Excel file, with the sources on the first sheet and the data on the second
- a ZIP file, with the table as a CSV and the sources in `SOURCES.txt`. The CSV holds only the table, so it opens as before

The files in `data/` have their sources next to them, in `data/SOURCES.md`.

## What changed in version 2.8.0

The estimates are the same. The trend chart and the yearly chart in each decade also show US biocapacity per person, and their descriptions name the US averages. The downloads of every year and of each decade have two new columns at the end, for the US average Footprint and biocapacity. Text now uses the full width of its box on every tab.

## What changed in version 2.7.0

The Footprint and biocapacity estimates are the same. The page now says "California" wherever a figure could be taken for the US one, and the download of the 2022 comparison has a region column. Text and charts left from earlier versions are brought up to date:

- the headline and key numbers of the 1961–2026 tab cover the whole period. Before, they compared 1997, 2002, 2008 and 2022
- emissions by sector run from 2000 to 2024, the whole state inventory. Before, they stopped at 2022. New script `build_co2.py` writes them
- the parts of the carbon Footprint are shown every five years from 1997 to 2022. Before, nothing was shown between 2008 and 2022
- sections that still compare 1997, 2002, 2008 and 2022 say why: they are the years calculated in full
- the data tables describe how biocapacity is now calculated, and the notes give its range

## What changed in version 2.6.0

The estimates are the same as in version 2.5.0. The page shows more of them:

- each land type's Footprint and biocapacity are on the same chart, for 1961 to 2026. Only cropland biocapacity is calculated from records of each year. Forest, fishing grounds and grazing land are counted as supplying the same amount every year, so their lines per person fall because the population grew
- the US comparison in each decade also covers biocapacity by land type. The US figures by land type end in 2023
- the text of every tab is edited so that notes, tables and chart descriptions are complete sentences. No figures changed

## What changed in version 2.5.0

The Footprint is the same as before. Biocapacity is calculated again for every year, and now covers 2023 to 2026:

| Global hectares per person | 1961 | 1997 | 2002 | 2008 | 2022 | 2026 |
|---|---|---|---|---|---|---|
| Biocapacity | 2.25 | 1.40 | 1.29 | 1.23 | 1.12 | 1.15 |
| Before | 2.09 | 1.20 | 1.12 | 1.05 | 0.97 | none |

- cropland uses California's harvest of 58 crops in each year. Before, years between the calculated ones followed the US total
- forest is about twice as large. The 2013 study's growth rate divided by acres per hectare where it had to multiply, and applied the growth of timberland to all forest. Two federal reports give growth of 1,086 million cubic feet a year, which is the same per hectare as the US value in the national accounts, within 3%
- the continental shelf is 2.9 million hectares, measured from seafloor depths. The study had no shelf map and used California's share of the US coastline, which gave 15.1 million
- inland water is 0.7 million hectares. The study's 2.0 million included the ocean within 3 miles of the coast
- almonds are counted with the shell weight in USDA records, which lowers them by 17%. Barley, plums and cotton for 2008 had entry errors

## What changed in version 2.4.0

The California estimates are the same as in version 2.3.0. The comparison with the United States moves into every tab, and its own tab is gone:

- each decade shows the US average in its chart, and compares footprint, land types and biocapacity per person, with a table of every year
- the 1961–2026 tab has a US line in its trend and a section on how far to trust the gap. Links to the old tab (`#us`) open it
- the comparison by land type for 2022 is in the 2020s
- US averages now cover 1961 to 2025, in `data/us_by_year.csv`. Land types end in 2023, and there is no US figure for 2026

## What changed in version 2.3.0

The estimates are the same as in version 2.2.0. The page changes:

- tabs are organized by decade instead of by calculated year. Links to the old year tabs, such as `#y2008`, open the matching decade
- each decade has a yearly chart, averages by land type compared with the decade before, a table of every year, and notes on its data
- the 2010s show what made up carbon in 2012, 2017 and 2019, from `data/carbon_components.csv`
- Dr. Garry Sotnik is named as Principal Investigator
- lines, margins, text colors and tables are consistent, on computers and phones

## What changed in version 2.2.0

Version 2.1.0 gave 7.36 for 1997, and a peak of 8.9 in the late 1970s. The figures for 2002, 2008 and 2022 to 2026 are the same as before; only their ranges move slightly. The new version:

- calculates 2007, 2012 and 2017 to 2021 from each year's emissions and freight, and fills in the other years from 2003 to 2016, so every year from 1961 to 2026 now has a figure
- uses customs records for goods traded abroad from 1961 to 1996, in place of the assumption that they moved with CO2 per person. This lowers most of those years by 0.1 to 0.2
- uses the Census population for 1990 to 1999 as revised after the 2000 census, which lowers those years by up to 1%, including 1997
- uses recorded electricity imports for 1985 to 1989
- uses official state CO2 for 1961 to 1969
- lists on the page the figures that are still uncertain, and compares recent carbon with a model from the US Environmental Protection Agency

## What changed in version 2.1.0

Version 2.0.0 gave 7.30 for 1997, 7.93 for 2002, 7.04 for 2008 and 5.90 for 2022. The new version changes the estimates:

- gives no carbon credit for waste and scrap sent away, because its energy was counted when the original goods were used
- uses one Census population series for every year, which changes 2008 and 2022
- counts cropland for diesel from soybean and canola oil in the 2022 separate estimate, as later years already did

It also changes how they are shown:

- 1961 to 1996 are labeled a rough reconstruction and drawn as five-year averages, with a wider range based on how far the method missed when tested
- a line shows the Footprint with the ocean rate held at its 1997 level, to separate California's changes from the ocean's
- the ranges are called indicative, because the two estimates behind them share some factors and sources
- the text says where US averages for government and investment remain in the land types
- the checks in the 1961 to 2002 workbook are formulas that follow the estimates
- six small charts show the trend of each land type
- extracts of the freight, ocean, energy and US account data are included, with the steps to make them

## What changed in version 2.0.0

Version 1.0.0 gave 8.23 for 2002, 7.45 for 2008 and 5.91 for 2022. Its figures should not be compared with the ones here. The new version:

- adds 1997, an estimate for 1961 to 2001, and figures for 2023 to 2026
- calculates carbon from complete freight data, and no longer adds a US average for government and investment spending, which would count many goods twice
- averages two sources for goods from abroad: freight tables and Census import weights
- takes cropland, grazing land, fishing grounds and forest products from Global Footprint Network's 2008 estimate for California, based on household spending plus US averages for government and investment, moved to each year with the change in the US accounts
- uses the share of CO2 absorbed by the ocean from the Global Carbon Budget 2025, as a five-year average for each year, in place of 27.9% in every year
- uses the 2026 Edition of the state emissions inventory
- adds almonds, walnuts and pistachios to 2008 biocapacity

## Files

| File | Contents |
|---|---|
| `index.html` | The dashboard. Data, styles and charts are all inside. |
| `downloads.js` | Makes the Excel and ZIP downloads in the browser |
| `data/footprint_by_year.csv` | Footprint, range, biocapacity and population for each year shown, 1961 to 2026, with the status of each figure (calculated, estimated or projected), the five-year average for 1961 to 1992, and the Footprint with the ocean rate held at 1997 |
| `data/biocapacity_by_land_type.csv` | Biocapacity by land type for each year, 1961 to 2026, with a range, the status of each figure, and the total if measured forest growth counted |
| `data/us_biocapacity_by_land_type.csv` | US biocapacity by land type, 1961 to 2023, and its total to 2025 |
| `data/land_types_by_year.csv` | Footprint by land type for each year shown, 1961 to 2026 |
| `data/footprint.csv` | Footprint, separate estimate and biocapacity by land type, 1997, 2002, 2008 and 2022, plus the 2022 US average |
| `data/us_by_year.csv` | US average Footprint by land type and biocapacity, per person, 1961 to 2025, from the 2026 Edition of the national accounts |
| `data/carbon_components.csv` | What makes up the carbon Footprint in 1993, 1997, 2002, 2007, 2008, 2012 and 2017 to 2022, the years up to 2022 with freight data: emissions, electricity, goods in and out, and international fuel |
| `data/co2_by_sector.csv` | California CO2 emissions by sector for each year, 2000 to 2024, 2026 Edition |
| `data/SOURCES.md` | The sources, links and licenses of each file in `data/`, and credit to Complexity Group |
| `data/sources.json` | The list behind `data/SOURCES.md` and the sources in each download. Edit this one |
| `workbook/` | The Excel workbooks, with their sources and assumptions |
| `source-files/` | Original input files and extracts, with their owners and terms, and a list of what is missing |
| `scripts/` | Cut the extracts from the publishers' files, check the workbooks against them, and write the yearly totals and land types into `data/` and the page (`build_years.py`, then `build_land_types.py`), the US averages (`build_us.py`), biocapacity by land type (`build_biocapacity_land.py`), emissions by sector (`build_co2.py`), and the sources (`build_sources.py`) |
| `CITATION.cff` | Citation details. GitHub shows these under "Cite this repository". |
| `LICENSE` | GNU General Public License v3.0 |

## Limits of the data

- These are Complexity Group's estimates.
- Each calculated year could be about 0.6 higher or lower, 1993 about 0.7 and 1977 about 0.8. This is indicative: it comes from the gaps between two estimates in four years, a small sample, and the two share some factors and sources. The rise from 1997 to 2002 and the changes since 2022 are too small to be findings.
- Trade with other states has only one source from 1997 on, the Freight Analysis Framework. For 1993 it rests on the Commodity Flow Survey, whose figures for four states are withheld. For 1977 it rests on a survey of factories only. For 2008 it is from 2007, and for 2022 it is the average of 2017 and 2022.
- No figures were found for the food, wood and paper that Californians themselves consume. Wood for 1961 to 1992 is adjusted for the number of homes built in the state, which is known, but not for how large they were.
- 1961 to 1992, apart from 1977, are a rough reconstruction, tied to 1977 and 1993 with state emissions, US accounts and customs records. Trade with other states has no usable data for these years, and who bought the surplus electricity of the western states is not recorded, so the size and year of the peak are uncertain. Read them as five-year averages.
- No freight tables exist for 2003 to 2006, 2009 to 2011 or 2013 to 2016. Trade in those years is filled in from nearby years. In tests, this missed by 0.1 on average.
- The freight source changed how it counts foreign goods after 2017. 2018 to 2021 are linked to an average of 2017 and 2022.
- **Carbon is probably too low, because services traded with other states are not counted.** A US Environmental Protection Agency model gives 19.0 tonnes of CO2 per person for 2022, against 11.9 here. About 5.5 tonnes of that looks like an overstatement in the model: electricity from other states (2.9), emissions inside California (1.4) and goods from abroad (1.2). The other 1.6 may be missing here, and the model's earlier version leaves 2.4 for 2019. Recent Footprints could be 0.3 to 0.8 too low, though the separate estimate, which covers services through household spending, does not show this. For services alone, a rough estimate is about 0.3 per person, which would narrow the 2022 gap with the US from 20% to about 16%. They are left out because the only data found are for 2012 to 2022, from one model. The parts are in `source-files/extracts/epa_state_model_breakdown.csv`.
- **The fall since 1997 is firm in direction, but 18% is probably the high end.** Recorded emissions and imported electricity account for 1.27 of the 1.33 fall. With the missing services, the fall could be 16% to 17%, or 7% to 14% if they have grown since 1997.
- US averages for government and investment are 48% of the 2008 forest products figure and 12% of cropland, the starting values for every year.
- 2025 is partly projected and 2026 is a projection.
- **Biocapacity could be lower in recent years.** Like the national accounts, it holds forest growth the same in every year. Forest inventories show that growth less natural deaths fell from about 1,087 million cubic feet a year in 2015 to 140 million in 2024. With measured growth, biocapacity would be 0.83 in 2022 and 0.69 in 2024.
- Cropland biocapacity in 1961 to 1975 and in 1979 rests for 5% to 24% on California's share of US harvests, and in 1980 to 1983 for 9% to 13%, set from years with both figures. 2026 is partly a projection.
- Not verified: how productive California's ocean shelf is (the US value is used, as in the 2013 study), and grazing land (the 2013 study's rate is used). The area of grazing land is not measured before 1982 or after 2017, so it is held at the nearest survey.
- Forests are assumed to absorb 0.73 tonnes of carbon per hectare a year. The published range, 0.37 either way, would move the 2022 total anywhere from 4.7 to 9.9. It moves every year in the same direction.
- The US averages are official results from the 2026 Edition of the national accounts. The California figures use a different method, so gaps by land type are approximate. The US accounts use each year's own ocean uptake; on that basis the 2022 gap would be 19%, not 20%.

## Acknowledgements

Complexity Group used Claude (Opus 5.6, Anthropic) to create this dashboard.

## Citation

> Complexity Group. (2027). *California's Ecological Footprint, 1961 to 2026* (Version 2.16.2) [Data dashboard]. https://www.complexitygroup.org/dashboard-california-ecological-footprint/

To cite one decade, use the citation at the foot of that tab.

Please also cite the original study and its method:

> Larson, J., Moore, D., & Gracey, K. (2013). [*The Ecological Footprint and Biocapacity of California*](https://www.footprintnetwork.org/content/uploads/2025/08/EcologicalFootprintBiocapacityOfCalifornia_Results_Global-Footprint-Network-2013-03-10.pdf). Global Footprint Network.
>
> Moore, D., Larson, J., Iha, K., Gracey, K., & Wackernagel, M. (2013). *Methodology for Calculating the Ecological Footprint of California*. Global Footprint Network.

Calculation factors come from the National Ecological Footprint and Biocapacity Accounts, 2023 Edition, and US figures from the 2026 Edition, both licensed CC BY-SA 4.0. Other sources are listed in `CITATION.cff` and at the foot of the dashboard.

## License

GNU General Public License v3.0 only (SPDX: `GPL-3.0-only`). See `LICENSE`. The license does not cover `source-files/`, `workbook/` or other source data, which remain under their owners' terms.

The dashboard embeds the Newsreader and Manrope typefaces, licensed under the [SIL Open Font License 1.1](https://openfontlicense.org).
