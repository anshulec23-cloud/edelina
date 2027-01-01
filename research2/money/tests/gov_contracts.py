"""US federal contract obligations by industry code and fiscal year (Oct-Sep), from api.usaspending.gov. Added after the attack.
usage: python3 gov_contracts.py > gov_contracts.csv . Defence contracts appear about 90 days late, so 2026 is nearly complete on 2027-01-01."""
import json,urllib.request,csv,sys
N={"336414":"Guided missiles and space vehicles","334511":"Radar, search and navigation","336611":"Shipbuilding and repair","3364":"All aircraft, missiles and space (includes row 1)","332993":"Ammunition, except small arms","332992":"Small arms ammunition","3344":"Chips and electronic parts","237130":"Power and communication lines","336412":"Aircraft engines and parts"}
def q(path,b): return json.load(urllib.request.urlopen(urllib.request.Request("https://api.usaspending.gov/api/v2/"+path,json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=60))
F={"time_period":[{"start_date":"2022-10-01","end_date":"2026-09-30"}],"award_type_codes":["A","B","C","D"]}
w=csv.writer(sys.stdout); w.writerow("code,industry,fy2023_busd,fy2024_busd,fy2025_busd,fy2026_busd,growth_2026_pct".split(','))
for c,n in N.items():
    r={x["time_period"]["fiscal_year"]:x["aggregated_amount"]/1e9 for x in q("search/spending_over_time/",{"group":"fiscal_year","filters":{**F,"naics_codes":{"require":[c]}}})["results"]}
    w.writerow([c,n]+[round(r[y],2) for y in("2023","2024","2025","2026")]+[round(100*(r["2026"]/r["2025"]-1),1)])
r={x["time_period"]["fiscal_year"]:x["aggregated_amount"]/1e9 for x in q("search/spending_over_time/",{"group":"fiscal_year","filters":{**F,"agencies":[{"type":"awarding","tier":"toptier","name":"Department of Defense"}]}})["results"]}
w.writerow(["all","Department of Defense, all contracts"]+[round(r[y],2) for y in("2023","2024","2025","2026")]+[round(100*(r["2026"]/r["2025"]-1),1)])
for n in sys.argv[1:]:
    d=q("search/spending_by_award/",{"filters":{"time_period":[{"start_date":"2025-07-01","end_date":"2026-12-31"}],"award_type_codes":["A","B","C","D"],"recipient_search_text":[n]},"fields":["Recipient Name","Award Amount","Start Date","Last Modified Date","Awarding Agency"],"limit":6,"sort":"Award Amount","order":"desc"})
    for x in d["results"]: print(n,x["Recipient Name"],x["Award Amount"],x["Start Date"],x["Last Modified Date"],file=sys.stderr)
