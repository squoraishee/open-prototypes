import sys, numpy as np, pandas as pd
f=pd.read_csv(sys.argv[1]); bg=pd.read_csv(sys.argv[2],encoding='utf-8-sig'); out=sys.argv[3]
blat=np.radians(bg.LATITUDE.values); blon=np.radians(bg.LONGITUDE.values); bpop=bg.POPULATION.values
R=6371.0
for r in (1,3,5): f[f'pop_{r}km']=0
for i,row in f.iterrows():
    la,lo=np.radians(row.Latitude),np.radians(row.Longitude)
    m=(np.abs(blat-la)<0.002)&(np.abs(blon-lo)<0.003/np.cos(la)+0.002)
    if not m.any(): continue
    d=2*R*np.arcsin(np.sqrt(np.sin((blat[m]-la)/2)**2+np.cos(la)*np.cos(blat[m])*np.sin((blon[m]-lo)/2)**2))
    for r in (1,3,5): f.at[i,f'pop_{r}km']=int(bpop[m][d<=r].sum())
f.to_csv(out,index=False)
s=f.groupby('Site_ID').agg(Site_Name=('Site_Name','first'),State=('State','first'),
  pop_1km=('pop_1km','max'),pop_3km=('pop_3km','max'),pop_5km=('pop_5km','max'),
  Superfund=('Superfund','first'),priority=('priority',lambda x: 'Dual' if (x=='Dual').any() else x.mode()[0]),
  best_conf=('confidence',lambda x: min(x)), Land=('Land_Mng',lambda x:'; '.join(sorted(set('; '.join(x.dropna()).split('; '))))),
  Pb=('Pb_median_ppm','max'),As=('As_median_ppm','max'),top_critical=('top_critical','first'),
  reclaimed=('Reclaimed',lambda x:'/'.join(sorted(set(x.fillna('NA').str[:3])))),score=('screening_score','max'))
s.to_csv(out.replace('.csv','_sites.csv'))
print('features with anyone within 1/3/5 km:',(f.pop_1km>0).sum(),(f.pop_3km>0).sum(),(f.pop_5km>0).sum())
d=s[s.priority=='Dual']
print('Dual sites',len(d)); 
for sf in ('Yes','No'):
    x=d[d.Superfund==sf]; print(f' Superfund={sf}: n={len(x)} pop3km sum={x.pop_3km.sum():,} pop5km sum={x.pop_5km.sum():,} with>=1000 in 3km={ (x.pop_3km>=1000).sum()}')
print('\nTop non-Superfund Dual sites by people within 3 km:')
print(d[d.Superfund=='No'].sort_values('pop_3km',ascending=False).head(25)[['Site_Name','State','pop_1km','pop_3km','pop_5km','best_conf','Pb','As','Land','reclaimed','top_critical']].to_string())
print('\nAll priorities, people within 3km of non-Superfund sites:'); print(s[s.Superfund=='No'].groupby('priority').pop_3km.agg(['count','sum']).to_string())
