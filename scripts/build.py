"""Build WHO estimates of tuberculosis cases and deaths by country, and global totals, since 2000.

Source: WHO Global Tuberculosis Programme, TB burden estimates from the 2025 Global TB Report release (data to 2024),
downloaded on 19 December 2026 from https://extranet.who.int/tme/generateCSV.asp?ds=estimates and kept in
archive/TB_burden_estimates_2025-release.csv (data dictionary alongside). WHO's 2026 release
(github.com/GTB-TME/gtbreport2026, data to 2025) publishes no estimates for India, a quarter of all cases, so it is
not used.

Writes data/tb-by-country.csv (selected columns, renamed) and data/tb-global.csv (sums of the country best
estimates, for countries with estimates; WHO's own global uncertainty bounds are not reproduced). Standard library only.
Run: python3 scripts/build.py
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLS = {  # output column: WHO variable
    "population": "e_pop_num",
    "incidence_per_100k": "e_inc_100k", "incidence_per_100k_low": "e_inc_100k_lo", "incidence_per_100k_high": "e_inc_100k_hi",
    "new_cases": "e_inc_num", "new_cases_low": "e_inc_num_lo", "new_cases_high": "e_inc_num_hi",
    "hiv_positive_pct": "e_tbhiv_prct",
    "deaths": "e_mort_num", "deaths_low": "e_mort_num_lo", "deaths_high": "e_mort_num_hi",
    "deaths_hiv_negative": "e_mort_exc_tbhiv_num", "deaths_hiv_positive": "e_mort_tbhiv_num",
    "mortality_per_100k": "e_mort_100k",
    "case_fatality_pct": "cfr_pct", "treatment_coverage_pct": "c_cdr",
}
REGIONS = {"AFR": "Africa", "AMR": "Americas", "EMR": "Eastern Mediterranean", "EUR": "Europe", "SEA": "South-East Asia", "WPR": "Western Pacific"}


def main():
    with open(ROOT / "archive" / "TB_burden_estimates_2025-release.csv", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    missing = [v for v in COLS.values() if v not in rows[0]]
    assert not missing and len(rows) > 5000, (missing, len(rows))
    out, glob = [], defaultdict(lambda: defaultdict(float))
    for r in rows:
        y = int(r["year"])
        out.append([r["country"], r["iso3"], REGIONS[r["g_whoregion"]], y, *(r[v] for v in COLS.values())])
        if not r[COLS["new_cases"]]:  # no estimates (North Korea): leave out of the totals and their denominators
            continue
        for c in ("population", "new_cases", "deaths", "deaths_hiv_negative", "deaths_hiv_positive"):
            if r[COLS[c]]:
                glob[y][c] += float(r[COLS[c]])
    out.sort(key=lambda x: (x[0], x[3]))
    assert len({(x[1], x[3]) for x in out}) == len(out)
    with open(ROOT / "data" / "tb-by-country.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "iso3", "who_region", "year", *COLS])
        w.writerows(out)
    with open(ROOT / "data" / "tb-global.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "population", "new_cases", "deaths", "deaths_hiv_negative", "deaths_hiv_positive", "incidence_per_100k", "mortality_per_100k"])
        for y in sorted(glob):
            g = glob[y]
            w.writerow([y, round(g["population"]), round(g["new_cases"]), round(g["deaths"]), round(g["deaths_hiv_negative"]),
                        round(g["deaths_hiv_positive"]), f"{1e5 * g['new_cases'] / g['population']:.1f}", f"{1e5 * g['deaths'] / g['population']:.1f}"])
    print(f"{len(out)} country-years, {min(glob)}-{max(glob)}, {len({x[1] for x in out})} countries and territories")


if __name__ == "__main__":
    main()
