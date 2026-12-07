import json,urllib.request,urllib.parse,time,sys
def n(q):
    u="https://zenodo.org/api/records?"+urllib.parse.urlencode({"q":q,"size":1})
    for i in range(5):
        try:
            r=urllib.request.Request(u,headers={"User-Agent":"research-script"})
            return json.load(urllib.request.urlopen(r,timeout=60))["hits"]["total"]
        except Exception as e: time.sleep(5)
    return None
Q={
 "all_pubs":"resource_type.type:publication",
 "consc_quantum":"resource_type.type:publication AND consciousness AND quantum",
 "consc":"resource_type.type:publication AND consciousness",
 "quantum":"resource_type.type:publication AND quantum",
 "cq_ai":"resource_type.type:publication AND consciousness AND quantum AND (ChatGPT OR Claude OR Gemini OR \"large language model\" OR GPT-4 OR GPT-5 OR Grok OR DeepSeek)",
 "recursive_consc":"resource_type.type:publication AND consciousness AND recursive",
 "resonance_consc":"resource_type.type:publication AND consciousness AND resonance",
 "toe":"resource_type.type:publication AND \"theory of everything\"",
}
out={}
for y in range(2018,2027):
  for h,(a,b) in enumerate([("01-01","06-30"),("07-01","12-31")]):
    k=f"{y}H{h+1}"; out[k]={}
    for name,q in Q.items():
      out[k][name]=n(f"({q}) AND created:[{y}-{a} TO {y}-{b}]"); time.sleep(1.1)
    print(k,out[k],flush=True)
json.dump(out,open("halfyear.json","w"),indent=1)
