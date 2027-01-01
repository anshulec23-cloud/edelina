"""D2 (added after K1-K4 and D1 were seen, description only): sales Q3 2026 against Q3 2025 by 4-digit SIC, same firms.
Firms with at least $12.5m in Q3 2025; industries with at least 5. usage: python3 sales_2026.py DIR"""
import json,sys,os,statistics as st
from collections import defaultdict
D=sys.argv[1]; RT=["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues"]
def m(p):
    o={}
    for t in RT: 
        for r in json.load(open(f'{D}/sec/{t}_{p}.json'))['data']: o.setdefault(t,{})[r['cik']]=r['val']
    return o
a,b=m('CY2025Q3'),m('CY2026Q3'); g=defaultdict(list)
for k in set().union(*[set(x) for x in a.values()]):
    f=f'{D}/sub/{k}.json'
    if not os.path.exists(f): continue
    s=json.load(open(f))
    if not s.get('sic') or 6000<=int(s['sic'])<=6799: continue
    for t in RT:   # same tag in both years
        x,y=a[t].get(k),b[t].get(k)
        if x and y and x>=1.25e7 and y>0: g[(s['sic'].zfill(4),s['sicDescription'])].append((x,y,s['name'])); break
print("sic,industry,firms,sales_2025q3_musd,sales_2026q3_musd,growth_pct,growth_without_largest_pct,median_firm_growth_pct")
R=[]
for (s,n),v in g.items():
    if len(v)>=5:
        v.sort(key=lambda z:-z[1]); pc=lambda w:round(100*(sum(z[1] for z in w)/sum(z[0] for z in w)-1),1)
        R.append([s,n.replace(',',';'),len(v),round(sum(z[0] for z in v)/1e6),round(sum(z[1] for z in v)/1e6),pc(v),pc(v[1:]),round(100*(st.median(z[1]/z[0] for z in v)-1),1)])
for r in sorted(R,key=lambda r:-r[7]): print(*r,sep=',')
