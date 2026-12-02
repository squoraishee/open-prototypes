import sys, json
t=open(sys.argv[1]).read(); D=json.load(open(sys.argv[2])); B=open(sys.argv[3]).read()
T=D['tot']
for k,v in {'__T_SITES__':T['sites'],'__T_ADJ__':T['adj'],'__T_OLD__':T['old'],'__T_OLDU__':T['oldUnits']}.items(): t=t.replace(k,str(v))
t=t.replace('__T_COMPL__',f"{T['compl']:,}")
t=t.replace('__DATA__',json.dumps(D,separators=(',',':'))).replace('__BORO__',B)
assert '__' not in t.replace('__proto__','') or print([l for l in t.split('\n') if '__' in l][:3])
open(sys.argv[4],'w').write(t); print(len(t))
