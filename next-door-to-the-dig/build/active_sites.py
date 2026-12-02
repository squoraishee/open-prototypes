import sys, pandas as pd
p=pd.read_csv(sys.argv[1],dtype=str)
for c in ['issued_date','expired_date']: p[c]=pd.to_datetime(p[c],errors='coerce')
print(p.groupby('work_type').size())
now=pd.Timestamp('2026-11-18')
act=p[p.work_type.isin(['Earth Work','Support of Excavation','Foundation'])&(p.permit_status=='Permit Issued')&(p.expired_date>=now)&(p.issued_date<=now)]
print('active permits',len(act),'sites(bbl)',act.bbl.nunique())
print(act.groupby('borough').bbl.nunique())
s=act.groupby('bbl').agg(lat=('latitude','first'),lon=('longitude','first'),types=('work_type',lambda x:'|'.join(sorted(set(x)))),first=('issued_date','min')).reset_index()
print(s.types.value_counts())
print('missing latlon',s.lat.isna().sum())
s.to_csv(sys.argv[2],index=False)
e=p[p.work_type=='Earth Work']; print(e.issued_date.dt.year.value_counts().sort_index())
