import json,urllib.request,urllib.parse,time
S={1:'uvm verification',2:'static timing analysis',3:'cuda programming',4:'mlir',5:'llm evaluation',6:'stochastic calculus',7:'distance relay',8:'flyback converter',9:'field oriented control',10:'nanovna',11:'measurement uncertainty',12:'officer of the watch oral',13:'catastrophe modelling',14:'western blot',15:'510k submission',16:'plc troubleshooting',17:'replicate a paper',18:'relay protection in hindi','C1':'python tutorial','C2':'excel tutorial','C3':'machine learning roadmap','C4':'how to use chatgpt','C5':'how to invest','C6':'arduino tutorial'}
out={}
for k,q in S.items():
    gl='IN' if k==18 else 'US'
    r=urllib.request.urlopen('https://suggestqueries.google.com/complete/search?'+urllib.parse.urlencode(dict(client='firefox',ds='yt',hl='en',gl=gl,q=q)),timeout=30)
    out[k]=json.loads(r.read().decode('utf-8','replace'))[1]; print(k,q,'->',out[k],flush=True); time.sleep(3.2)
json.dump(out,open('sug.json','w'),ensure_ascii=False,indent=1)
