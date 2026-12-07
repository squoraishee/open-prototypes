import json,glob,random,urllib.request,time,os,sys
recs={}
for fn in glob.glob("cq_*.jsonl"):
    for l in open(fn):
        h=json.loads(l); recs[h["id"]]=h
def pdfs(h): return [f for f in h.get("files",[]) if f["key"].lower().endswith(".pdf")]
late=[h for h in recs.values() if h["created"][:4]=="2026" and pdfs(h)]
early=[h for h in recs.values() if h["created"][:10]<"2025-01-01" and pdfs(h)]
random.seed(7); S={"2026":random.sample(late,70),"pre2025":random.sample(early,min(70,len(early)))}
json.dump({k:[h["id"] for h in v] for k,v in S.items()},open("sample.json","w"))
print(len(late),len(early))
for k,v in S.items():
    for h in v:
        f=pdfs(h)[0]; out=f"pdfs/{k}_{h['id']}.pdf"
        if os.path.exists(out): continue
        try:
            urllib.request.urlretrieve(f["links"]["self"],out); time.sleep(2)
        except Exception as e: print("fail",h["id"],e,file=sys.stderr); time.sleep(10)
