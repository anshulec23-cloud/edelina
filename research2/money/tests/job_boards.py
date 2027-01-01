"""Every job on the public Greenhouse boards of firms in batch 7, read 2027-01-01. usage: python3 job_boards.py DIR > job_boards.csv
DIR holds {board}.json from https://boards-api.greenhouse.io/v1/boards/{board}/jobs?content=true&pay_transparency=true
Pay = the advert's stated range. Structured pay field first; if absent, the first '$a - $b' pair in the text that looks like
a yearly (60k-700k) or hourly (15-150) range; hourly x 2,080. Several ranges in one advert: lowest low and highest high are NOT
merged; each advert uses the range with the highest middle for 'mid' and the lowest middle for 'mid_low'. Line: $174,000."""
import json,sys,os,re,csv,html,statistics as st
LINE=174000
SEN=re.compile(r'\b(senior|sr\.?|staff|principal|lead|head|director|manager|vp|vice president|chief|counsel|architect|fellow|distinguished|supervisor)\b|\b(iii|iv|v)\b',re.I)
JUN=re.compile(r'\b(intern|internship|co-?op|new grad|graduate|entry|junior|jr|apprentice|early career|university)\b|associate engineer|\bengineer i\b|\btechnician\b|\bassociate\b',re.I)
num=r'\$\s?([\d,]+(?:\.\d+)?)\s?([kK])?'
RG=re.compile(num+r'\s*(?:USD|per year|annually|/\s?(?:yr|year|hr|hour)|per hour)?\s*(?:-|–|—|to|and)\s*'+num)
YR=re.compile(r'(\d{1,2})\s*(?:\+|-|–|to)?\s*(?:\d{1,2})?\s*\+?\s*(?:or more )?years?\b',re.I)
def years(t): return [int(m[1]) for m in YR.finditer(t) if 0<int(m[1])<=25 and re.search(r'experience|degree|professional|industry|working|hands',t[m.start():m.end()+90],re.I)]
def val(a,k): v=float(a.replace(',','')); return v*1000 if k else v
rows=[]
for f in sorted(os.listdir(sys.argv[1])):
    try: J=json.load(open(f'{sys.argv[1]}/{f}')).get('jobs')
    except Exception: continue
    if not J: continue
    for j in J:
        full=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',html.unescape(html.unescape(j.get('content') or '')))); Y=years(full)
        R=[]; src='field'
        for p in j.get('pay_input_ranges') or []:
            if p.get('currency_type')!='USD' or not p.get('max_cents'): continue
            a,b=(p.get('min_cents') or 0)/100,p['max_cents']/100
            if b<400: a,b=a*2080,b*2080
            if 25000<=a<=b<=700000: R.append((a,b))
        if not R:
            src='text'; t=re.sub(r'<[^>]+>',' ',html.unescape(html.unescape(j.get('content') or '')))
            for m in RG.finditer(t):
                a,b=val(m[1],m[2] or (m[4] if float(m[1].replace(',',''))<1000 and m[4] else None)),val(m[3],m[4])
                if 15<=a<=b<=150: a,b=a*2080,b*2080
                if 30000<=a<=b<=700000 and b/a<3: R.append((a,b))
        ttl=j['title']; lvl='junior' if JUN.search(ttl) and not re.search(r'senior|sr\.|principal|director|manager|lead|staff|counsel',ttl,re.I) else 'senior' if SEN.search(ttl) else 'middle'
        mids=sorted(((a+b)/2,a,b) for a,b in R)
        hi=mids[-1] if mids else None
        rows.append([f[:-5],j['id'],ttl,(j.get('location') or {}).get('name',''),lvl,round(hi[1]) if hi else '',round(hi[2]) if hi else '',round(hi[0]) if hi else '',round(mids[0][0]) if hi else '',len(R),src if hi else '',(j.get('first_published') or '')[:10],(j.get('updated_at') or '')[:10],j['absolute_url'],max(Y) if Y else ''])
w=csv.writer(sys.stdout); w.writerow('board,id,title,location,level_from_title,low,high,mid,mid_low,ranges,pay_source,first_published,updated,url,most_years_named'.split(',')); w.writerows(rows)
P=lambda *a:print(*a,file=sys.stderr)
P('board | jobs | with pay | median mid | % over line | % whole range over | junior n, median | senior n, % over | middle n, % over')
def line(n,r):
    p=[x for x in r if x[7]!='']
    if not p: P(n,len(r),0); return
    ov=lambda v:f"{100*sum(x[7]>LINE for x in v)/len(v):.0f}%" if v else '-'
    L={k:[x for x in p if x[4]==k] for k in('junior','middle','senior')}
    P(f"{n} | {len(r)} | {len(p)} | {st.median(x[7] for x in p):,.0f} | {ov(p)} | {100*sum(x[5]>LINE for x in p)/len(p):.0f}% | {len(L['junior'])}, {st.median(x[7] for x in L['junior']) if L['junior'] else 0:,.0f} | {len(L['senior'])}, {ov(L['senior'])} | {len(L['middle'])}, {ov(L['middle'])}")
for b in sorted({r[0] for r in rows}): line(b,[r for r in rows if r[0]==b])
line('ALL',rows)

def share(v): return f"n {len(v)}, median ${st.median(x[7] for x in v):,.0f}, {100*sum(x[7]>LINE for x in v)/len(v):.0f}% over the line" if v else 'none'
p=[x for x in rows if x[7]!='']
P('by the most years of experience the advert names:')
for a,b in((1,2),(3,4),(5,7),(8,25)): P(f'  {a}-{b}:',share([x for x in p if x[14]!='' and a<=x[14]<=b]))
P('  none named:',share([x for x in p if x[14]=='']))
P('lowest range of multi-level adverts instead of highest, share over the line:',' '.join(f"{b} {100*sum(x[8]>LINE for x in p if x[0]==b)/sum(x[0]==b for x in p):.0f}%" for b in sorted({x[0] for x in p})))
