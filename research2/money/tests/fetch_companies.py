import json,glob,os,re,threading,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
UA={"User-Agent":"research-script/1.0"}
L=threading.Lock(); nxt=[time.time()]
def wait():
    with L:
        t=max(nxt[0],time.time()); nxt[0]=t+1/7.5
    time.sleep(max(0,t-time.time()))
def get(u):
    for i in range(4):
        wait()
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read())
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(3*(i+1))
        except Exception: time.sleep(2*(i+1))
    return "FAIL"
fr=lambda t,p:{r['cik']:r['val'] for r in json.load(open(f'sec/{t}_{p}.json'))['data']}
CT=["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets"]
RT=["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","SalesRevenueNet"]
need=set(); cap25={}
for y in range(2010,2026):
    c={};r={}
    for t in CT[::-1]: c.update(fr(t,f'CY{y}'))
    for t in RT[::-1]: r.update(fr(t,f'CY{y}'))
    need|={k for k in c if r.get(k,0)>=5e7}
    if y==2025: cap25={k:v for k,v in c.items() if v>=2e7}
print("need sic",len(need),"concepts",len(cap25),flush=True)
def sub(k):
    f=f'sub/{k}.json'
    if os.path.exists(f): return
    d=get(f"https://data.sec.gov/submissions/CIK{k:010d}.json")
    if d=="FAIL": return
    json.dump({x:(d or {}).get(x) for x in('sic','sicDescription','name','fiscalYearEnd')},open(f,'w'))
def con(k):
    f=f'con/{k}.json'
    if os.path.exists(f): return
    out={}
    for t in CT:
        d=get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{k:010d}/us-gaap/{t}.json")
        if d=="FAIL": return
        if d: out[t]=[{x:r.get(x) for x in('start','end','val','filed','form')} for r in d['units'].get('USD',[]) if r['end']>='2024-12-01']
        if d and any(r['end']>='2026-05-01' for r in out[t]): break
    json.dump(out,open(f,'w'))
with ThreadPoolExecutor(8) as ex:
    list(ex.map(con,sorted(cap25,key=cap25.get,reverse=True)))
    print("con done",len(os.listdir('con')),flush=True)
    list(ex.map(sub,sorted(cap25)+sorted(need-set(cap25))))
print("sub done",len(os.listdir('sub')))
