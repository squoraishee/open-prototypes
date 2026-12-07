import json,urllib.request,urllib.parse,time,sys
q=sys.argv[1]; fn=sys.argv[2]
out=open(fn,"w"); page=1; got=0
while True:
    u="https://zenodo.org/api/records?"+urllib.parse.urlencode({"q":q,"size":25,"page":page,"sort":"oldest"})
    for i in range(6):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-script"}),timeout=90)); break
        except Exception as e: print("retry",e,file=sys.stderr); time.sleep(30)
    hits=d["hits"]["hits"]
    for h in hits: out.write(json.dumps(h)+"\n")
    got+=len(hits); print(page,got,d["hits"]["total"],file=sys.stderr,flush=True)
    if not hits or got>=d["hits"]["total"] or page*25>=10000: break
    page+=1; time.sleep(3)
