"""Firm-level nine-month capex, 2025 and 2026, at least $30m in 2025 or $60m in 2026. usage: python3 firms_2026.py DIR > capex_2026_firms.csv"""
import sys,csv
exec(open('capex_2026.py').read().split("w=csv.writer")[0])
w=csv.writer(sys.stdout); w.writerow(["firm","industry","capex_2025_musd","capex_2026_musd","growth_pct"])
v=[x for l in g.values() for x in l if x[0]>=3e7 or x[1]>=6e7]
for x in sorted(v,key=lambda x:-x[1]/x[0]): w.writerow([x[2],x[4],round(x[0]/1e6),round(x[1]/1e6),round(100*(x[1]/x[0]-1),1)])
