import pandas as pd, numpy as np
from shapely.geometry import Point
from shapely import STRtree
x=pd.read_excel('/tmp/claude-0/s/973707864860/scratchpad/data/bike/station.xlsx',header=None,skiprows=5)
x=x.iloc[:,:10]; x.columns=['id','name','gu','addr','lat','lon','installed','lcd','qr','mode']
x=x[pd.to_numeric(x.lat,errors='coerce').notna()].copy(); x[['lat','lon']]=x[['lat','lon']].astype(float)
x['racks']=pd.to_numeric(x.lcd,errors='coerce').fillna(0)+pd.to_numeric(x.qr,errors='coerce').fillna(0)
print(len(x), x.racks.sum(), x.gu.value_counts().head(5).to_dict(), x.lat.describe()[['min','max']].tolist())
P=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/places121.pkl')
import shapefile
from shapely.geometry import shape
r=shapefile.Reader('/tmp/claude-0/s/973707864860/scratchpad/data/places/p121',encoding='utf-8')
geo={rec[0]:shape(s.__geo_interface__) for rec,s in zip(r.records(),r.shapes())}
pts=[Point(a,b) for a,b in zip(x.lon,x.lat)]; tree=STRtree(pts)
res=[]
for cd,g in geo.items():
    idx=tree.query(g.buffer(0.005),predicate='contains'); res.append((cd,len(idx),x.iloc[idx].racks.sum()))
R=pd.DataFrame(res,columns=['AREA_CD','bike_stations_500m','bike_racks_500m'])
P=P.merge(R,on='AREA_CD'); P.to_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/places121.pkl')
P.round(4).to_csv('/home/user/mypage/hackathon/data_analysis/derived/places121_profile.csv',index=False,encoding='utf-8-sig')
x.to_csv('/home/user/mypage/hackathon/data_analysis/derived/bike_stations_2606.csv',index=False,encoding='utf-8-sig')
print(P[['bike_stations_500m']].describe().round(1).T)
for n in ['광화문·덕수궁','시의회 앞','명동 관광특구','여의도','가산디지털단지역','홍대 관광특구','이태원역','성수카페거리','종로·청계 관광특구']:
    print(n, P[P.AREA_NM==n][['bike_stations_500m','bike_racks_500m']].values.tolist())
print(P.sort_values('bike_stations_500m').head(6)[['AREA_NM','bike_stations_500m']].values.tolist())
