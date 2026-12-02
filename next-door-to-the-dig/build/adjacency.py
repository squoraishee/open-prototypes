import sys, json, pandas as pd, numpy as np
from shapely.geometry import shape
from shapely.ops import transform
from shapely.strtree import STRtree
s=pd.read_csv(sys.argv[1],dtype={'bbl':str})
lots=json.load(open(sys.argv[2]))
pl=pd.read_csv(sys.argv[3],dtype=str); pl['bbl']=pl.bbl.str.split('.').str[0]
for c in ['yearbuilt','numfloors','unitsres','latitude','longitude']: pl[c]=pd.to_numeric(pl[c],errors='coerce')
pl=pl.set_index('bbl')
k=111320; cx=np.cos(np.radians(40.7))
f=lambda x,y,z=None:(np.asarray(x)*k*cx,np.asarray(y)*k)
G={};
for r in lots:
    if 'the_geom' in r:
        g=transform(f,shape(r['the_geom']))
        b=r['bbl'].split('.')[0]
        G[b]=g if b not in G else G[b].union(g)
keys=list(G); tree=STRtree([G[b] for b in keys])
sites=set(s.bbl)|{'3052110074'}
rows=[]
for sb in sites:
    if sb not in G: continue
    g=G[sb].buffer(1.5)
    for i in tree.query(g):
        nb=keys[i]
        if nb==sb or nb in sites: continue
        if g.intersects(G[nb]) and g.intersection(G[nb]).area>2:
            rows.append((sb,nb))
a=pd.DataFrame(rows,columns=['site','nb']).drop_duplicates()
a=a[a.nb.isin(pl.index)]
for c in ['address','yearbuilt','numfloors','unitsres','bldgclass','latitude','longitude']: a[c]=a.nb.map(pl[c])
a=a[a.yearbuilt>0]
print('sites matched',a.site.nunique(),'of',len(sites))
u=a.drop_duplicates('nb')
print('adjacent buildings',len(u),'units',u.unitsres.sum(),'per site',len(u)/a.site.nunique())
o=u[u.yearbuilt<1940]; print('pre1940',len(o),o.unitsres.sum(),len(o)/len(u))
o2=u[(u.yearbuilt<1940)&(u.unitsres>0)]; print('pre1940 residential',len(o2),o2.unitsres.sum())
print('sites with pre1940 resid neighbor',a[(a.yearbuilt<1940)&(a.unitsres>0)].site.nunique())
print(a[a.site=='3052110074'][['address','yearbuilt','numfloors','unitsres']])
a.to_csv(sys.argv[4],index=False)
