Tuberculosis deaths have fallen by three-fifths since 2000, from 2.9 million to 1.2 million a year, but the number of people falling ill has barely moved: about 10.6 million new cases in 2024, against 11.6 million in 2000. Because the world's population grew, the rate of new cases fell further, from 188 to 130 per 100,000 people. This dataset gives the World Health Organization's estimates of TB cases, deaths, HIV co-infection and treatment coverage for 217 countries and territories each year since 2000, with uncertainty bounds, and global totals.

## What stands out

- **Five countries have more than half the cases.** India (2.7 million new cases in 2024), Indonesia, the Philippines, China and Pakistan together had 56%.
- **Fewer people with HIV are dying of TB.** TB deaths among HIV-positive people fell from about 880,000 in 2000 to 150,000 in 2024.
- **New cases stopped falling around the pandemic.** The global estimate was 10.3 million in 2019 and 10.6 million in 2024.

## Data

- `data/tb-by-country.csv`: one row per country or territory and year, 2000 to 2024: population, estimated new cases and incidence per 100,000 (with low and high bounds), the share of cases who are HIV-positive, estimated deaths (with bounds, and split by HIV status), mortality per 100,000, case fatality ratio and treatment coverage.
- `data/tb-global.csv`: one row per year: the sums of the country estimates, with rates per 100,000.

These are modelled estimates, not counts: WHO combines case notifications, surveys and vital registration, and revises the whole series each year. Uncertainty is wide for some countries (the bounds are given), and the global totals here are sums of country best estimates, close to but not the same as WHO's published global figures, whose bounds are not reproduced. Deaths include those among people with HIV, which WHO's cause-of-death statistics count as HIV deaths.

## Source and licence

World Health Organization, Global Tuberculosis Programme, [TB burden estimates](https://www.who.int/teams/global-programme-on-tuberculosis-and-lung-health/data) ([CSV](https://extranet.who.int/tme/generateCSV.asp?ds=estimates), with a data dictionary on the same page). WHO's page says the data "are provided in accordance with WHO's data policy and their use are subject to WHO's terms and conditions"; WHO publishes its own publications under CC BY-NC-SA 3.0 IGO. These are estimates of facts, and we label the package CC-BY-4.0 so attribution travels with it; WHO's terms take precedence. Please credit the World Health Organization.

## Upkeep

Updated annually. WHO publishes a new year of estimates with its Global Tuberculosis Report, usually in October or November; a GitHub Actions job checks monthly, rebuilds both files with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for 2024.
