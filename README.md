Tuberculosis deaths have fallen by three-fifths since 2000, from 2.9 million to 1.2 million a year, but the number of people falling ill has barely moved: about 10.6 million new cases in 2024, against 11.6 million in 2000. Because the world's population grew, the rate of new cases fell further, from 189 to 130 per 100,000 people. This dataset gives the World Health Organization's estimates of TB cases, deaths, HIV co-infection and treatment coverage for 216 countries and territories each year since 2000, with uncertainty bounds, and global totals, from WHO's 2025 release (data to 2024).

## What stands out

- **Five countries have more than half the cases.** India (2.7 million new cases in 2024), Indonesia, the Philippines, China and Pakistan together had 56%.
- **Fewer people with HIV are dying of TB.** TB deaths among HIV-positive people fell from about 880,000 in 2000 to 150,000 in 2024. Among HIV-negative people they halved, from 2.1 million to 1.1 million.
- **New cases stopped falling around the pandemic.** The global estimate was 10.3 million in 2019 and 10.6 million in 2024.

## Data

- `data/tb-by-country.csv`: one row per country or territory and year, 2000 to 2024: population, estimated new cases and incidence per 100,000 (with low and high bounds), the share of cases who are HIV-positive, estimated deaths (with bounds, and split by HIV status), mortality per 100,000, case fatality ratio and treatment coverage.
- `data/tb-global.csv`: one row per year: the sums of the country estimates, with rates per 100,000.

These are modelled estimates, not counts: WHO combines case notifications, surveys and vital registration, and revises the whole series each year. Uncertainty is wide for some countries (the bounds are given), and the global totals here are sums of country best estimates, close to but not the same as WHO's published global figures, whose bounds are not reproduced. North Korea has no estimates and is left out of the totals. The HIV-positive and HIV-negative death sums are partial, as WHO splits deaths by HIV status for most but not all countries. Deaths include those among people with HIV, which WHO's cause-of-death statistics count as HIV deaths.

## Source and licence

World Health Organization, Global Tuberculosis Programme, [TB burden estimates](https://www.who.int/teams/global-programme-on-tuberculosis-and-lung-health/data) ([CSV](https://extranet.who.int/tme/generateCSV.asp?ds=estimates), with a data dictionary on the same page). WHO's page says the data "are provided in accordance with WHO's data policy and their use are subject to WHO's terms and conditions"; WHO publishes its own publications under CC BY-NC-SA 3.0 IGO. The file used here is in `archive/`. These are estimates of facts, and we label the package CC-BY-4.0 so attribution travels with it; WHO's terms take precedence. Please credit the World Health Organization.

## Upkeep

Frozen snapshot of WHO's 2025 release (estimates to 2024), downloaded on 19 December 2026 and kept in `archive/`; `python3 scripts/build.py` rebuilds both files from it. WHO's 2026 release, now published on [GitHub](https://github.com/GTB-TME/gtbreport2026), adds 2025 but has no estimates for India in any year, so it is not used here; WHO's headline for 2025 is that 10.6 million people fell ill with TB and 1.13 million died ([fact sheet](https://www.who.int/news-room/fact-sheets/detail/tuberculosis)). When a release includes all countries again, this dataset should move to it.
