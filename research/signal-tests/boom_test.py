"""Goods agent, Test B: do commodity booms reverse? Usage: python boom_test.py PINK_SHEET.xlsx"""
import sys
# RULE FIXED BEFORE RUN: all nominal single-commodity monthly series in Pink Sheet (no averages/indices).
# Signal: 12m change >= +50%; first month of crossing, then 24m lockout per commodity. Outcome: price lower at +12m, +24m; median change.
# Rival: same stats over all months of same series. Split at 2000. Bootstrap by calendar year for the difference. 
import openpyxl,statistics as s,random
wb=openpyxl.load_workbook(sys.argv[1],data_only=True);ws=wb['Monthly Prices']
rows=list(ws.iter_rows(values_only=True));h=rows[4]
d=[r for r in rows if r[0] and str(r[0])[:4].isdigit()]
skip=('average','index','avg')
ev=[];allm=[];n=0
for i in range(1,len(h)):
    if not h[i] or any(k in h[i] for k in skip): continue
    p=[r[i] if isinstance(r[i],(int,float)) and r[i]>0 else None for r in d]
    if sum(x is not None for x in p)<120: continue
    n+=1;lock=-1
    for t in range(12,len(d)):
        if p[t] is None: continue
        y=int(d[t][0][:4])
        o=tuple((p[t+k]/p[t]-1) if t+k<len(d) and p[t+k] else None for k in (12,24))
        allm.append((y,)+o)
        if p[t-12] and p[t]/p[t-12]>=1.5 and t>lock:
            ev.append((y,)+o+(h[i],d[t][0]));lock=t+24
print('series',n,'events',len(ev))
def st(x,k):
    v=[e[k] for e in x if e[k] is not None]; return len(v),sum(a<0 for a in v)/len(v),s.median(v),sum(a<-.25 for a in v)/len(v)
for nm,f in (('all',lambda y:True),('<2000',lambda y:y<2000),('>=2000',lambda y:y>=2000)):
    for k,l in ((1,12),(2,24)):
        a=st([e for e in ev if f(e[0])],k);b=st([e for e in allm if f(e[0])],k)
        print(nm,l,'boom n=%d fell=%.2f med=%.2f fell>25%%=%.2f'%a,'| all n=%d fell=%.2f med=%.2f fell>25%%=%.2f'%b)
ys=sorted({e[0] for e in ev}|{e[0] for e in allm});random.seed(1)
E={};A={}
for e in ev: E.setdefault(e[0],[]).append(e)
for e in allm: A.setdefault(e[0],[]).append(e)
for k in (1,2):
    D=[]
    for _ in range(2000):
        sm=random.choices(ys,k=len(ys));
        x=[e[k]<0 for y in sm for e in E.get(y,[]) if e[k] is not None]; z=[e[k]<0 for y in sm for e in A.get(y,[]) if e[k] is not None]
        if x and z: D.append(sum(x)/len(x)-sum(z)/len(z))
    D.sort();print('diff fell share 90% CI',k*12,round(D[100],2),round(D[1900],2))
print([e[3:] for e in ev if e[0]>=2025])
