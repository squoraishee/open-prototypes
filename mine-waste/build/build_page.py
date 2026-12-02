import sys, json, pandas as pd
f=pd.read_csv(sys.argv[1]); tpl=open(sys.argv[2]).read(); states=open(sys.argv[3]).read()
c=pd.Series(1,index=f.index); c[f.n_on_waste>0]=0; c[f.priority=='Unsampled']=2; f['cls']=c
rows=[[round(r.Longitude,5),round(r.Latitude,5),int(r.cls),round(float(r.Area_SqKm),4),str(r.Ftr_Name),str(r.Site_Name),r.State,str(r.Ftr_Type),
       None if pd.isna(r.nearest_m) else round(float(r.nearest_m),1),0 if pd.isna(r.n_on_waste) else int(r.n_on_waste),int(r.pop_3km)] for _,r in f.iterrows()]
s=f.groupby('Site_ID').agg(site=('Site_Name','first'),st=('State','first'),pop=('pop_3km','max'),piles=('Ftr_ID','count'),tested=('cls',lambda x:int((x==0).sum())),sf=('Superfund','first')).sort_values('pop',ascending=False).head(10)
assert (s.tested==0).all()
sites=s.to_dict('records')
names={'Ag':'Silver','Pb':'Lead','Zn':'Zinc','Cu':'Copper','As':'Arsenic','Sb':'Antimony','In':'Indium','Te':'Tellurium','Bi':'Bismuth','W':'Tungsten','Sn':'Tin','Re':'Rhenium','Li':'Lithium'}
el=f.top_critical.dropna().str.split('; ').explode().str.split(' ').str[0].value_counts()
elems=[{'s':k,'name':names[k],'n':int(el[k])} for k in list(el.index[:12])+['Li']]
out=tpl.replace('__STATES__',states).replace('__DATA__',json.dumps(rows,separators=(',',':'))).replace('__SITES__',json.dumps(sites)).replace('__ELEMS__',json.dumps(elems))
open(sys.argv[4],'w').write(out); print(len(out)//1024,'KB', elems[-1], sites[0])
