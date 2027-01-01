"""K1-K4: does industry capex growth predict later industry revenue growth? Rules in RULES.md.
usage: python3 capex_test.py DIR   (DIR holds sec/ frames and sub/ company records)"""
import json,sys,os,statistics as st,math
from collections import defaultdict
D=sys.argv[1]
CT=["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets"]
if "--extra" in sys.argv: CT+=["PaymentsToAcquireOtherPropertyPlantAndEquipment","PaymentsForCapitalImprovements","PaymentsToAcquireMachineryAndEquipment","PaymentsToAcquireOilAndGasPropertyAndEquipment","PaymentsToExploreAndDevelopOilAndGasProperties"]
RT=["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","SalesRevenueNet"]
fr=lambda t,y:{r['cik']:r['val'] for r in json.load(open(f'{D}/sec/{t}_CY{y}.json'))['data']}
def merge(ts,y):
    o={}
    for t in ts[::-1]: o.update(fr(t,y))
    return o
C={y:merge(CT,y) for y in range(2010,2026)}; R={y:merge(RT,y) for y in range(2010,2026)}
SIC={}
for f in os.listdir(f'{D}/sub'):
    s=json.load(open(f'{D}/sub/{f}')).get('sic')
    if s and not 6000<=int(s)<=6799: SIC[int(f[:-5])]=s.zfill(4)[:3]
def ranks(x):
    o=sorted(range(len(x)),key=x.__getitem__); r=[0]*len(x); i=0
    while i<len(o):
        j=i
        while j+1<len(o) and x[o[j+1]]==x[o[i]]: j+=1
        for k in range(i,j+1): r[o[k]]=(i+j)/2
        i=j+1
    return r
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
sp=lambda a,b:corr(ranks(a),ranks(b))
def resid(y,x):
    y,x=ranks(y),ranks(x); mx,my=st.mean(x),st.mean(y); b=sum((u-mx)*(v-my) for u,v in zip(x,y))/sum((u-mx)**2 for u in x)
    return [v-my-b*(u-mx) for u,v in zip(x,y)]
def growth(T,a,b,base,median):
    g=defaultdict(list)
    for k,s in SIC.items():
        if R[base].get(k,0)>=5e7 and T[a].get(k,0)>0 and T[b].get(k,0)>0: g[s].append((T[a][k],T[b][k]))
    return {s:(st.median(math.log(y/x) for x,y in v) if median else math.log(sum(y for _,y in v)/sum(x for x,_ in v))) for s,v in g.items() if len(v)>=5}
def tcdf(t,n):  # two-sided p by numeric integration
    c=math.gamma((n+1)/2)/math.sqrt(n*math.pi)/math.gamma(n/2); h=abs(t)/2000
    a=sum(c*(1+((i+.5)*h)**2/n)**(-(n+1)/2)*h for i in range(2000)); return 1-2*a
res=defaultdict(dict); N={}
for t in range(2012,2024):
    for med in (False,True):
        cg,rg,out=growth(C,t-2,t,t-2,med),growth(R,t-2,t,t-2,med),growth(R,t,t+2,t,med)
        ks=sorted(set(cg)&set(rg)&set(out)); a,b,o=[[d[k] for k in ks] for d in (cg,rg,out)]
        if not med:
            N[t]=len(ks); res['K1'][t]=sp(a,o); res['K2'][t]=corr(resid(a,b),resid(o,b)); res['K3'][t]=sp(b,o)
        else:
            res['K4'][t]=sp(a,o); res['K4b (K4 after revenue growth)'][t]=corr(resid(a,b),resid(o,b))
print("firms with industry",len(SIC),"industries per year",N)
for k,v in res.items():
    print(k,' '.join(f"{t}:{x:+.2f}" for t,x in v.items()))
    ok=[]
    for nm,ys in (("even",range(2012,2024,2)),("odd",range(2013,2024,2))):
        x=[v[y] for y in ys]; m=st.mean(x); t=m/(st.stdev(x)/math.sqrt(len(x))); p=tcdf(t,len(x)-1); ok.append(m>0 and p<.05)
        print(f"   {nm}: mean {m:+.3f} t={t:.2f} p={p:.3f}")
    h1,h2=st.mean(v[y] for y in range(2012,2018)),st.mean(v[y] for y in range(2018,2024))
    print(f"   halves {h1:+.3f} {h2:+.3f}  -> {'PREDICTS' if all(ok) and h1>0 and h2>0 else 'not shown'}")
