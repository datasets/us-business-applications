Americans have filed about 450,000 applications to start a business every month since 2021 (522,000 a month in 2026), against under 300,000 before the pandemic; 2026 set a record of 5.8 million by November. Monthly business applications, nationally and by state, since 2004, from the Census Bureau's Business Formation Statistics. From the US Census Bureau's Business Formation Statistics, updated monthly.

## What stands out

- **The pandemic started a boom that never ended.** Seasonally adjusted applications averaged 293,000 a month in 2019 and 522,000 in 2026. Americans filed 3.5 million applications in all of 2019 and 5.8 million in 2026 to November, already more than any full year.
- **Fewer of them become employers.** Applications likely to turn into businesses with payroll rose much less, from 110,000 a month in 2019 to 147,000 in 2026; most of the growth is in applications unlikely to hire anyone, such as sole traders and side businesses.
- **Florida has the most applications, California the most likely employers.** Florida had 650,000 applications in 2025, ahead of California (556,000) and Texas (547,000). Of those likely to turn into businesses with payroll, California had 211,000 and Florida 199,000.

## Data

### data/us-business-applications.csv

One row per month, July 2004 to the latest release: all business applications, seasonally adjusted and not, and the seasonally adjusted series for high-propensity applications, applications with planned wages and applications from corporations.

### data/state-business-applications.csv

One row per state (and DC) and month: business applications, seasonally adjusted and not, and seasonally adjusted high-propensity applications.

## Caveats

- **Applications, not businesses.** These are applications for an Employer Identification Number (EIN) from the IRS that look like new businesses; many never start trading or hire.
- **Revisions.** Seasonal adjustment is revised each year, so past adjusted values change slightly.

## Source and licence

Source: US Census Bureau, Business Formation Statistics, monthly file (https://www.census.gov/econ/bfs/csv/bfs_monthly.csv), downloaded 19 December 2026 with `scripts/fetch.sh`.

Licence: public domain, a work of the US federal government. Please credit the US Census Bureau.

## Upkeep

Updated monthly: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the file on the 16th of each month, rebuilds the CSVs and commits them after the data gate passes.
