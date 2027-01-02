"""Share of Codeforces users at or above a rating. Uses the official public API. Prints totals only.
Get the data first (the second file is about 360 MB):
  curl -o recent.json "https://codeforces.com/api/user.ratedList?activeOnly=true&includeRetired=false"
  curl -o all.json    "https://codeforces.com/api/user.ratedList?activeOnly=false&includeRetired=true"
Run: python3 -I codeforces_levels.py recent.json all.json
"""
import json, sys
for f in sys.argv[1:]:
    r = json.load(open(f))['result']
    print(f, len(r), 'users')
    for k in ('rating', 'maxRating'):
        v = sorted(x[k] for x in r)
        print(' ', k, 'median', v[len(v)//2],
              {t: f'{100*sum(a >= t for a in v)/len(v):.2f}%' for t in (1600, 1900, 2100, 2400, 3000)})
    print('  ever reached 4000:', sum(x['maxRating'] >= 4000 for x in r))
