"""Do adverts AND advertised pay rise together? A weak check on shortages.

RULE, WRITTEN BEFORE ANY RESULT WAS SEEN (2027-01-01)
Known in advance: research/batches/03 already reported one-year advert changes for some fields, and US
pay growth for therapy, medical technicians, nursing, management and customer service. So the US result
was partly foreseeable. Before writing this rule I looked only at file names, column names, the list of
sectors and the date range. That showed that pay BY SECTOR exists for the US only, for 19 sectors.
No engineering, software or security-analyst sector has pay data. The full test is therefore US only.

Definitions
  adverts  = Indeed index, seasonally adjusted, "total postings"; mean of the last 28 days in the file,
             divided by the mean of the same 28 days 12 months before, minus 1.
  pay      = posted_wage_growth_yoy_3moavg, latest month in the file (change on a year before).
  general  = the same pay figure for the whole country.
Variants (all reported, none dropped)
  V1 adverts > 0 and pay > 0                  (the loose rule in the task)
  V2 adverts > 0 and pay > general            (MAIN rule: pay must beat general pay)
  V3 adverts > +5% and pay > general + 0.5 points
  V4 V2, but adverts measured over 24 months
  V5 no pay data: sectors whose adverts rose in at least 4 of the 6 countries (US GB DE FR CA AU)
  V6 no pay data: V5 with a rise of more than 5%
Back-test of the MAIN rule, US, every month with data
  For each sector-month, V2 pass or fail (adverts = monthly mean on the month 12 months before).
  B1 12 months later, is the pay gap to general larger for passes than fails?
  B2 rival: does the pay gap alone do as well? Compare passes with sectors that had pay > general but
     adverts <= 0. If these two do not differ, the advert half of the rule adds nothing.
  B3 how long does a run of V2 passes last, in months (runs cut off by the data's end are marked)?
A standard error is not claimed: 19 related sectors and overlapping windows are few independent cases.

BUG FIXED AFTER THE FIRST RUN: blanks were counted in the back-test, so n and the share above general
were wrong. No rule was changed. The averages did not move.

LIMITS: adverts are not vacancies. One site, one advert can cover many posts or none, and employers
change how much they advertise. Pay is what adverts state, not what people are paid. Indeed revises
its history. Sectors are far broader than the skills in the report.

Usage: python3 -I scarcity_indeed.py DATA_DIR      (add --download to fetch the files first)
Data: github.com/hiring-lab/job_postings_tracker and indeed-wage-tracker, CC BY 4.0.
"""
import sys, pathlib, subprocess
import pandas as pd

CC = ["US", "GB", "DE", "FR", "CA", "AU"]
D = pathlib.Path(sys.argv[1])
RAW = "https://raw.githubusercontent.com/hiring-lab"
if "--download" in sys.argv:
    D.mkdir(parents=True, exist_ok=True)
    todo = {f"sector_{c}.csv": f"job_postings_tracker/master/{c}/job_postings_by_sector_{c}.csv" for c in CC}
    todo |= {f"wage_{k}.csv": f"indeed-wage-tracker/main/posted-wage-growth-by-{k}.csv" for k in ("sector", "country")}
    for name, path in todo.items():
        subprocess.run(["curl", "-sfS", "-o", str(D / name), f"{RAW}/{path}"], check=True)

ads = {}
for c in CC:
    x = pd.read_csv(D / f"sector_{c}.csv", parse_dates=["date"])
    x = x[x.variable == "total postings"]
    ads[c] = x.pivot(index="date", columns="display_name", values="indeed_job_postings_index").sort_index()

def growth(t, months):
    end = t.index.max(); old = end - pd.DateOffset(months=months); w = pd.Timedelta(days=27)
    return (t.loc[end - w:end].mean() / t.loc[old - w:old].mean() - 1) * 100

w = pd.read_csv(D / "wage_sector.csv"); n = pd.read_csv(D / "wage_country.csv")
for z in (w, n):
    z["m"] = pd.to_datetime(z.month, format="%b-%y")
P = "posted_wage_growth_yoy_3moavg"
pay = w.pivot(index="m", columns="sector", values=P).sort_index() * 100
gen = n[n.jobcountry == "US"].set_index("m")[P].sort_index() * 100
last = pay.index.max()

t = pd.DataFrame({"ads12": growth(ads["US"], 12), "ads24": growth(ads["US"], 24),
                  "level": ads["US"].iloc[-28:].mean()}).reindex(pay.columns)
t["pay"] = pay.loc[last]; t["gap"] = t.pay - gen[last]
t["V1"] = (t.ads12 > 0) & (t.pay > 0)
t["V2"] = (t.ads12 > 0) & (t.gap > 0)
t["V3"] = (t.ads12 > 5) & (t.gap > 0.5)
t["V4"] = (t.ads24 > 0) & (t.gap > 0)
print(f"US. Adverts to {ads['US'].index.max():%Y-%m-%d}; pay to {last:%Y-%m}; general pay growth {gen[last]:.2f}%")
print(t.sort_values("gap", ascending=False).round(1).to_string())
for v in ("V1", "V2", "V3", "V4"):
    print(v, int(t[v].sum()), "of", len(t), list(t.index[t[v]]))

g = pd.DataFrame({c: growth(ads[c], 12) for c in CC})
for v, cut in (("V5", 0), ("V6", 5)):
    k = (g > cut).sum(axis=1); s = g[k >= 4]
    print(f"\n{v}: adverts up more than {cut}% in at least 4 of 6 countries: {len(s)} of {len(g)}")
    print(s.round(0).to_string())
print("\nAll US sectors, 12-month advert change, top and bottom 8")
u = g.US.dropna().sort_values(ascending=False); print(u.head(8).round(0).to_dict()); print(u.tail(8).round(0).to_dict())
print("National pay growth, latest:", {c: round(float(n[n.jobcountry == c].set_index('m')[P].dropna().iloc[-1] * 100), 1) for c in ("US", "GB", "DE", "FR", "CA")})

mon = ads["US"].resample("MS").mean()[pay.columns]
yoy = (mon / mon.shift(12) - 1) * 100
gap = pay.sub(gen, axis=0)
ix = yoy.dropna(how="all").index.intersection(gap.index)
yoy, gp = yoy.loc[ix], gap.loc[ix]
ok = (yoy > 0) & (gp > 0); paid = (yoy <= 0) & (gp > 0); rest = gp <= 0
fut = gap.shift(-12).loc[ix]
print(f"\nBack-test, {ix.min():%Y-%m} to {ix.max():%Y-%m}; outcome = pay gap 12 months later, points")
for name, mask in (("V2 pass", ok), ("pay gap > 0, adverts not up", paid), ("adverts up, pay gap <= 0", (yoy > 0) & rest), ("pay gap <= 0, all", rest)):
    a, b = gp[mask].stack().dropna(), fut[mask].stack().dropna()  # dropna: pandas 3 keeps blanks
    a = a[a.index.isin(b.index)]
    print(f"  {name:30s} n={len(b):4d}  gap then {a.mean():5.2f}  gap 12m later {b.mean():5.2f}  still above general {100*(b>0).mean():.0f}%")
print("  by calendar year of the signal (V2 pass minus pay-only):",
      {int(y): round(float(fut[ok][fut.index.year == y].stack().dropna().mean() - fut[paid][fut.index.year == y].stack().dropna().mean()), 2) for y in sorted(set(fut.dropna(how='all').index.year))})
runs = []
for s in ok.columns:
    k = 0
    for v in ok[s]:
        if v: k += 1
        elif k: runs.append((k, False)); k = 0
    if k: runs.append((k, True))
r = pd.Series([a for a, _ in runs])
print(f"  B3 runs of V2: {len(r)}, still running {sum(b for _, b in runs)}, median {r.median():.0f} months, 75th pct {r.quantile(.75):.0f}, longest {r.max()}")
