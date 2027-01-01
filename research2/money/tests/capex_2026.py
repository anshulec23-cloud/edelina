"""D1: industry capex, first nine months of 2026 against 2025, same firms. usage: python3 capex_2026.py DIR > capex_2026.csv
Nine months = a filing covering 250-290 days that ends Aug-Nov. Firms with other year-ends use the latest
year-to-date period (80-290 days) that exists in both years, ending May-Nov 2026."""
import json,sys,os,csv,datetime as dt
from collections import defaultdict
D=sys.argv[1]; d=dt.date.fromisoformat
BIG={1018724,1652044,789019,1326801,1341439}
g=defaultdict(list)
for f in os.listdir(f'{D}/con'):
    k=int(f[:-5]); s=f'{D}/sub/{k}.json'
    if not os.path.exists(s): continue
    s=json.load(open(s))
    if not s.get('sic') or 6000<=int(s['sic'])<=6799: continue
    P={}
    for t,rows in json.load(open(f'{D}/con/{f}')).items():
        for r in sorted(rows,key=lambda r:r['filed']):
            if r['start']: P[(r['start'],r['end'])]=r['val']
    best=None
    for (a,b),v in P.items():
        n=(d(b)-d(a)).days
        if not('2026-05-01'<=b<='2026-11-30' and 80<=n<=290): continue
        for (a0,b0),v0 in P.items():
            if 355<=(d(b)-d(b0)).days<=375 and abs((d(b0)-d(a0)).days-n)<=10 and v0>0 and v>0:
                key=(b,n)
                if best is None or key>best[0]: best=(key,v0,v)
    if best: g[s['sic'].zfill(4)].append((best[1],best[2],s['name'],k,s['sicDescription']))
w=csv.writer(sys.stdout); w.writerow("sic,industry,firms,capex_2025_musd,capex_2026_musd,growth_pct,growth_without_big5_pct,growth_without_largest_pct,median_firm_growth_pct,share_of_firms_raising,largest_firm,biggest_adders".split(','))
pc=lambda v:round(100*(sum(x[1] for x in v)/sum(x[0] for x in v)-1),1) if v else ''
import statistics as st
rows=[]
for s,v in g.items():
    if len(v)<5: continue
    v.sort(key=lambda x:-x[1]); rows.append([s,v[0][4],len(v),round(sum(x[0] for x in v)/1e6),round(sum(x[1] for x in v)/1e6),pc(v),pc([x for x in v if x[3] not in BIG]),pc(v[1:]),round(100*(st.median(x[1]/x[0] for x in v)-1),1),round(sum(x[1]>x[0] for x in v)/len(v),2),v[0][2],'; '.join(x[2] for x in sorted(v,key=lambda x:x[0]-x[1])[:4])])
rows.sort(key=lambda r:-(r[7]))
w.writerows(rows)
allv=[x for v in g.values() for x in v]
for n,v in (("ALL",allv),("ALL without big 5",[x for x in allv if x[3] not in BIG])): print(f"{n}: firms {len(v)} {sum(x[0] for x in v)/1e9:.0f}bn -> {sum(x[1] for x in v)/1e9:.0f}bn {pc(v)}% median {100*(st.median(x[1]/x[0] for x in v)-1):.1f}%",file=sys.stderr)
