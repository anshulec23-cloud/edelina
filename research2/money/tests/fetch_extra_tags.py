import json,os,threading,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
UA={"User-Agent":"research-script/1.0"}; L=threading.Lock(); nxt=[time.time()]
def get(p):
    for i in range(4):
        with L: t=max(nxt[0],time.time()); nxt[0]=t+1/7.5
        time.sleep(max(0,t-time.time()))
        try: return json.loads(urllib.request.urlopen(urllib.request.Request("https://data.sec.gov/"+p,headers=UA),timeout=40).read())
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(2*(i+1))
        except Exception: time.sleep(2*(i+1))
X=["PaymentsToAcquireOtherPropertyPlantAndEquipment","PaymentsForCapitalImprovements","PaymentsToAcquireMachineryAndEquipment","PaymentsToAcquireOilAndGasPropertyAndEquipment","PaymentsToExploreAndDevelopOilAndGasProperties"]
def fr(a):
    t,y=a; f=f'sec/{t}_CY{y}.json'
    if not os.path.exists(f):
        d=get(f"api/xbrl/frames/us-gaap/{t}/USD/CY{y}.json"); json.dump(d or {'data':[]},open(f,'w'))
with ThreadPoolExecutor(8) as ex: list(ex.map(fr,[(t,y) for t in X for y in range(2010,2026)]))
need={}
for t in X[::-1]:
    for r in json.load(open(f'sec/{t}_CY2025.json'))['data']:
        if r['val']>=2e7 and not os.path.exists(f"con/{r['cik']}.json"): need[r['cik']]=t
print('extra firms',len(need))
def co(a):
    k,t=a; d=get(f"api/xbrl/companyconcept/CIK{k:010d}/us-gaap/{t}.json")
    if d: json.dump({t:[{x:r.get(x) for x in('start','end','val','filed','form')} for r in d['units'].get('USD',[]) if r['end']>='2024-12-01']},open(f'con/{k}.json','w'))
    if not os.path.exists(f'sub/{k}.json'):
        s=get(f"submissions/CIK{k:010d}.json") or {}; json.dump({x:s.get(x) for x in('sic','sicDescription','name','fiscalYearEnd')},open(f'sub/{k}.json','w'))
with ThreadPoolExecutor(8) as ex: list(ex.map(co,need.items()))
