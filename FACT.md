# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, statistics as st, collections
r=list(csv.DictReader(open('data/us-business-applications.csv')))
y=collections.defaultdict(list); h=collections.defaultdict(list); t=collections.defaultdict(int)
for x in r:
    y[x['month'][:4]].append(int(x['business_applications'])); h[x['month'][:4]].append(int(x['high_propensity_applications'])); t[x['month'][:4]]+=int(x['business_applications_nsa'])
print({k: round(st.mean(y[k])) for k in ('2019','2026')}, {k: round(st.mean(h[k])) for k in ('2019','2026')}, {k: t[k] for k in ('2019','2025','2026')})
s=list(csv.DictReader(open('data/state-business-applications.csv'))); u=collections.defaultdict(int)
for x in s:
    if x['month'][:4]=='2025': u[x['state']]+=int(x['business_applications_nsa'])
print(sorted(u.items(), key=lambda t: -t[1])[:3], len(r), len(s))
PY
```

Expected: SA monthly averages 2019 293k, 2026 522k; high-propensity 110k (2019), 147k (2026). NSA totals 2019 3.50m, 2025 5.70m (largest full year), 2026 5.76m (Jan-Nov). 2025 NSA state totals: FL 650k, CA 556k, TX 547k. 269 months; 13,719 state rows. Since-2021 SA monthly average ~460k; 2021-2025 yearly 424-473k.
