import json,urllib.request,time,calendar
def n(a,b,p):
    u=f"https://hn.algolia.com/api/v1/search_by_date?tags=show_hn&hitsPerPage=0&numericFilters=created_at_i>={a},created_at_i<{b},points>={p}"
    d=json.load(urllib.request.urlopen(u.replace('>','%3E').replace('<','%3C'),timeout=30)); time.sleep(.6); return d['nbHits'],d.get('exhaustiveNbHits')
for y,m in [(2022,11),(2024,11),(2026,3),(2026,7),(2026,11)]:
    a=calendar.timegm((y,m,1,0,0,0)); b=calendar.timegm((y,m+1,1,0,0,0))
    print(y,m,{p:n(a,b,p) for p in (0,2,10,50,100)},flush=True)
