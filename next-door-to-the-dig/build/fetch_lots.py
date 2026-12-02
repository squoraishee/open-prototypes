import sys, json, urllib.request, urllib.parse, pandas as pd, time
s=pd.read_csv(sys.argv[1],dtype={'bbl':str})
blocks=sorted(set((b[0],str(int(b[1:6]))) for b in list(s.bbl)+['3052110074']))
out=[]
for i in range(0,len(blocks),40):
    ch=blocks[i:i+40]
    w=' or '.join(f"(boro='{a}' and block='{b}')" for a,b in ch)
    q=urllib.parse.urlencode({'$where':w,'$select':'bbl,the_geom','$limit':50000})
    for t in range(3):
        try:
            out+=json.load(urllib.request.urlopen('https://data.cityofnewyork.us/resource/i38t-6if2.json?'+q,timeout=120)); break
        except Exception as e: print(e); time.sleep(3)
print(len(blocks),len(out))
json.dump(out,open(sys.argv[2],'w'))
