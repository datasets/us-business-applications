"""Build data/*.csv from the Census Bureau's Business Formation Statistics (archive/raw/bfs_monthly.csv).
    python3 scripts/build.py        (standard library only; run scripts/fetch.sh first)

The source is wide (one row per year, columns jan..dec) with a flag sa (A adjusted, U unadjusted), an industry
(naics_sector, TOTAL for all), a series code and a geography (US, regions, states).
  data/us-business-applications.csv     US, all industries, by month: applications (seasonally adjusted and not)
                                        and the adjusted high-propensity, planned-wages and corporation series
  data/state-business-applications.csv  each state and DC, all industries, by month: applications (adjusted and
                                        not) and adjusted high-propensity applications
Empty months (before July 2004, after the latest release) are dropped. Stops if a series or the US rows are missing.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
STATES = set("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split())


def fail(msg):
    raise SystemExit(f"build: {msg}")


rows = list(csv.DictReader(open(ROOT / "archive" / "raw" / "bfs_monthly.csv", newline="", encoding="utf-8-sig")))
series = {}  # (geo, series, sa) -> {month: value}
for r in rows:
    if r["naics_sector"] != "TOTAL":
        continue
    for i, m in enumerate(MONTHS):
        v = r[m].strip()
        if v:
            series.setdefault((r["geo"], r["series"], r["sa"]), {})[f"{r['year']}-{i + 1:02d}"] = v


def get(geo, code, sa):
    s = series.get((geo, code, sa))
    if not s:
        fail(f"missing series {geo} {code} {sa}")
    return s


us = {"business_applications": get("US", "BA_BA", "A"), "business_applications_nsa": get("US", "BA_BA", "U"),
      "high_propensity_applications": get("US", "BA_HBA", "A"), "applications_with_planned_wages": get("US", "BA_WBA", "A"),
      "corporation_applications": get("US", "BA_CBA", "A")}
months = sorted(us["business_applications"])
with open(ROOT / "data" / "us-business-applications.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month", *us])
    for m in months:
        w.writerow([m, *(us[k].get(m, "") for k in us)])
states = sorted(g for g, c, s in series if g in STATES and c == "BA_BA" and s == "A")
if len(states) != 51:
    fail(f"{len(states)} states")
n = 0
with open(ROOT / "data" / "state-business-applications.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month", "state", "business_applications", "business_applications_nsa", "high_propensity_applications"])
    for st in states:
        ba, ba_nsa, hba = get(st, "BA_BA", "A"), get(st, "BA_BA", "U"), get(st, "BA_HBA", "A")
        for m in sorted(ba):
            w.writerow([m, st, ba[m], ba_nsa.get(m, ""), hba.get(m, "")])
            n += 1
print(f"data/us-business-applications.csv: {len(months)} months, {months[0]} to {months[-1]}; state file {n} rows")
