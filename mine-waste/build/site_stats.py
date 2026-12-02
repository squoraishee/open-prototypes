import sys,json,numpy as np,pandas as pd
f=pd.read_csv(sys.argv[1]); bg=pd.read_csv(sys.argv[2],encoding='utf-8-sig')
f['cls']=1; f.loc[f.n_on_waste>0,'cls']=0; f.loc[f.priority=='Unsampled','cls']=2
blat=np.radians(bg.LATITUDE.values); blon=np.radians(bg.LONGITUDE.values)
near_any=np.zeros(len(bg),bool); near_t=np.zeros(len(bg),bool)
for _,r in f.iterrows():
    la,lo=np.radians(r.Latitude),np.radians(r.Longitude)
    m=np.where((np.abs(blat-la)<0.001)&(np.abs(blon-lo)<0.0015/np.cos(la)))[0]
    if not len(m): continue
    d=2*6371*np.arcsin(np.sqrt(np.sin((blat[m]-la)/2)**2+np.cos(la)*np.cos(blat[m])*np.sin((blon[m]-lo)/2)**2))
    k=m[d<=3]; near_any[k]=True
    if r.cls==0: near_t[k]=True
P=bg.POPULATION.values
print('people within 3km of any pile',P[near_any].sum(),'of a waste-sampled pile',P[near_t].sum(),'only untested',P[near_any&~near_t].sum())
s=f.groupby('Site_ID').agg(site=('Site_Name','first'),st=('State','first'),pop=('pop_3km','max'),piles=('Ftr_ID','count'),tested=('cls',lambda x:int((x==0).sum())),sf=('Superfund','first')).sort_values('pop',ascending=False)
print(s.head(14).to_string())
el=f.top_critical.dropna().str.split('; ').explode().str.split(' ').str[0].value_counts()
print(el.head(16).to_dict(), 'Li',el.get('Li',0))
h=f[f.cls!=2].nearest_m; print('inside',(h==0).sum(), 'median',h.median(), '>1000',(h>1000).sum())
