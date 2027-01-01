"""Checks added after the attack (description only). usage: python3 after_attack.py DIR
1. Persistence: after a year with industry capex up 15%+, how often is the next year up 15%+?
2. US electric utilities, nine months 2026 against 2025, without duplicates, merchant generators and start-ups."""
import sys,json,os,contextlib
D0=sys.argv[1]; sys.argv=['x',D0,'--extra']
exec(open('capex_test.py').read().split("res=defaultdict")[0])
# same tag in both years, so that a change of accounting tag is not read as growth
raw={t:{y:fr(t,y) for y in C} for t in CT}
def yearly(y):
    g=defaultdict(list)
    for k,s in SIC.items():
        if R[y].get(k,0)<5e7: continue
        for t in CT:
            a,b=raw[t][y].get(k,0),raw[t][y+1].get(k,0)
            if a>0 and b>0: g[s].append((a,b)); break
    return {s:sum(b for _,b in v)/sum(a for a,_ in v)-1 for s,v in g.items() if len(v)>=5}
G={y:yearly(y) for y in range(2010,2025)}
pairs=[(G[y][s],G[y+1][s]) for y in range(2010,2024) for s in G[y] if s in G[y+1]]
boom=[b for a,b in pairs if a>=.15]
pct=lambda v:f"{100*sum(v)/len(v):.0f}%"
print(f"industry-years {len(pairs)}; any year up 15%+: {pct([b>=.15 for _,b in pairs])}; after a 15%+ year ({len(boom)}): up 15%+ again {pct([b>=.15 for b in boom])}, up at all {pct([b>0 for b in boom])}")
sys.argv=['x',D0]
exec(open('capex_2026.py').read().split("w=csv.writer")[0])
U=g['4911']+g['4931']
DUP=['SOUTHWESTERN PUBLIC SERVICE','NORTHERN STATES POWER','PUBLIC SERVICE CO OF COLORADO','Clearway Energy LLC','DAYTON POWER']
MER=['Constellation','Vistra','NRG','Talen','ORMAT','XPLR','Clearway','MN8','Greenbacker','HALLADOR','Oklo']
has=lambda n,L:any(x.lower() in n.lower() for x in L)
def show(n,v): a,b=sum(x[0] for x in v),sum(x[1] for x in v); print(f"{n}: {len(v)} firms, ${a/1e9:.1f}bn -> ${b/1e9:.1f}bn, {100*(b/a-1):+.1f}%")
show("utilities, all filers",U); V=[x for x in U if not has(x[2],DUP)]; show("no duplicates",V)
W=[x for x in V if not has(x[2],MER)]; show("also no merchant generators or start-ups",W); print('   ',', '.join(sorted(x[2] for x in W)))
