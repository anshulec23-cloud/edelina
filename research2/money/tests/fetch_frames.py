import urllib.request,json,time,os,sys
UA={"User-Agent":"research-script/1.0"}
def get(u,f):
    if os.path.exists(f): return
    for i in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); json.loads(d); open(f,'wb').write(d); time.sleep(.15); return
        except urllib.error.HTTPError as e:
            if e.code==404: open(f,'w').write('{"data":[]}'); return
            time.sleep(2*(i+1))
        except Exception as e: time.sleep(2*(i+1))
    print("FAIL",u)
tags={"capex":["PaymentsToAcquirePropertyPlantAndEquipment","PaymentsToAcquireProductiveAssets"],"rev":["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","SalesRevenueNet"]}
B="https://data.sec.gov/api/xbrl/frames/us-gaap/"
for k,ts in tags.items():
    for t in ts:
        for y in range(2010,2026): get(f"{B}{t}/USD/CY{y}.json",f"sec/{t}_CY{y}.json")
        for y in (2025,2026):
            for q in (1,2,3): get(f"{B}{t}/USD/CY{y}Q{q}.json",f"sec/{t}_CY{y}Q{q}.json")
for f in sorted(os.listdir('sec')):
    if f.endswith('.json'): print(f,len(json.load(open('sec/'+f))['data']),end='; ')
