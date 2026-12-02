import sys, json, pandas as pd, numpy as np
from shapely.geometry import shape, mapping
d=sys.argv[1].rstrip('/')+'/'
s=pd.read_csv(d+'sites_ew.csv',dtype={'bbl':str})
a=pd.read_csv(d+'adjacent.csv',dtype={'site':str,'nb':str}); a=a[a.site!='3052110074']
p=pd.read_csv(d+'permits.csv',dtype=str)
nta=p.dropna(subset=['nta']).groupby('bbl').nta.first()
s['nta']=s.bbl.map(nta)
old=a[(a.yearbuilt<1940)&(a.unitsres>0)]
g=a.groupby('site'); go=old.groupby('site')
s['nAdj']=s.bbl.map(g.size()).fillna(0).astype(int)
s['nOld']=s.bbl.map(go.size()).fillna(0).astype(int)
s['uOld']=s.bbl.map(go.unitsres.sum()).fillna(0).astype(int)
s=s[s.bbl.isin(a.site)|(s.nAdj>=0)]
s['first']=pd.to_datetime(s['first']); s['addr']=s.addr.fillna(''); s['nta']=s.nta.fillna('')
B={'1':'Manhattan','2':'Bronx','3':'Brooklyn','4':'Queens','5':'Staten Island'}
s['boro']=s.bbl.str[0]
sites=[[round(r.plon,5),round(r.plat,5),int(r.boro),r.nAdj,r.nOld,r.uOld,(r.addr or '').title(),(r.nta or ''),r.first.strftime('%b %Y')] for r in s.itertuples() if not np.isnan(r.plon)]
u=a.drop_duplicates('nb')
uo=u[(u.yearbuilt<1940)&(u.unitsres>0)]
nb=[[round(r.longitude,5),round(r.latitude,5),int(r.yearbuilt),int(r.unitsres),float(r.numfloors or 0),r.address.title()] for r in uo.itertuples() if not np.isnan(r.longitude)]
dec=u.assign(dc=(u.yearbuilt//10*10).clip(1850,2020)).groupby('dc').agg(n=('nb','size'),units=('unitsres','sum')).reset_index()
bor=[]
for k,v in B.items():
    ss=s[s.boro==k]; uu=u[u.nb.str[0]==k]; oo=uo[uo.nb.str[0]==k]
    bor.append(dict(name=v,sites=len(ss),adj=len(uu),old=len(oo),oldUnits=int(oo.unitsres.sum()),units=int(uu.unitsres.sum())))
ntas=s.groupby('nta').agg(sites=('bbl','size'),old=('nOld','sum'),units=('uOld','sum')).sort_values('old',ascending=False).head(10).reset_index().to_dict('records')
c=pd.read_csv(d+'adj.csv',dtype=str); c['de']=pd.to_datetime(c.date_entered,format='%m/%d/%Y',errors='coerce')
cc=c[c.complaint_category.isin(['03','14'])&(c.de.dt.year.between(2005,2026))]
yr=cc.groupby(cc.de.dt.year).size().to_dict()
w=cc[(cc.de>='2016-01-01')&(cc.de<'2026-11-11')]
def bucket(x):
    if x=='I2': return 'No violation found'
    if x in('A1','A3','A8','A9','A4','A2','B1','B2','H3','H4','AF'): return 'Violation or stop-work order'
    if x in ('L2','L3'): return 'Stop-work order, since lifted'
    if x and x[0]=='C': return 'Inspector could not get in'
    return 'Other or referred'
w=w.assign(b=w.disposition_code.fillna('').map(bucket)); out=w.b.value_counts().to_dict()
lots=json.load(open(d+'lots.json'))
pl=pd.read_csv(d+'pluto.csv',dtype=str); pl['bbl']=pl.bbl.str.split('.').str[0]; pl=pl.set_index('bbl')
blk=[]
for r in lots:
    b=r['bbl'].split('.')[0]
    if b.startswith('305211') and 'the_geom' in r:
        gg=shape(r['the_geom'])
        info=pl.loc[b] if b in pl.index else None
        blk.append(dict(bbl=b,g=mapping(gg.simplify(0.000003)),addr=(info.address.title() if info is not None else ''),yb=(int(float(info.yearbuilt)) if info is not None and info.yearbuilt==info.yearbuilt else 0),u=(int(float(info.unitsres)) if info is not None and info.unitsres==info.unitsres else 0),fl=(float(info.numfloors) if info is not None and info.numfloors==info.numfloors else 0)))
bg=json.load(open(d+'boro.geojson'))
for f in bg['features']:
    f['geometry']=mapping(shape(f['geometry']).simplify(0.0004)); f['properties']={'n':f['properties'].get('boroname')}
for f in bg['features']:
    def rnd(x): return [rnd(y) for y in x] if isinstance(x[0],(list,tuple)) else [round(x[0],4),round(x[1],4)]
    f['geometry']['coordinates']=rnd(f['geometry']['coordinates'])
D=dict(sites=sites,nb=nb,dec=dec.to_dict('records'),bor=bor,ntas=ntas,yr=yr,out=out,blk=blk,
 tot=dict(sites=len(s),matched=int(a.site.nunique()),adj=len(u),units=int(u.unitsres.sum()),old=int((u.yearbuilt<1940).sum()),oldRes=len(uo),oldUnits=int(uo.unitsres.sum()),sitesOld=int(old.site.nunique()),compl=len(w)))
json.dump(D,open(d+'data.json','w'),separators=(',',':'),default=int)
json.dump(bg,open(d+'boro_s.json','w'),separators=(',',':'))
print(D['tot'],D['bor'],D['ntas'][:5],D['out'],len(blk),sep='\n')
