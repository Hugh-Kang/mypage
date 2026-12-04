import shapefile, pandas as pd, numpy as np
from shapely.geometry import shape, Point
from shapely import STRtree
from pyproj import Transformer
W='/tmp/claude-0/s/973707864860/scratchpad/work/'; D='/tmp/claude-0/s/973707864860/scratchpad/data/'
r=shapefile.Reader(D+'places/p121',encoding='utf-8')
pl=pd.DataFrame(r.records(),columns=['AREA_CD','CATEGORY','AREA_NM']); pl['geom']=[shape(s.__geo_interface__) for s in r.shapes()]
print(pl.CATEGORY.value_counts().to_dict())
g=pd.read_pickle(W+'sales_trdar.pkl')
tf=Transformer.from_crs(5181,4326,always_xy=True)
g['lon'],g['lat']=tf.transform(g.XCNTS_VALU.values,g.YDNTS_VALU.values)
c=pd.read_pickle(W+'culture.pkl'); c=c[(c['종료일']>='2025-01-01')&c['위도'].between(37.4,37.75)]
pts=[Point(x,y) for x,y in zip(g.lon,g.lat)]; tree=STRtree(pts)
cpts=[Point(x,y) for x,y in zip(c['경도'],c['위도'])]; ctree=STRtree(cpts)
rows=[]
for _,p in pl.iterrows():
    poly=p.geom; buf=poly.buffer(0.005)  # ~500m
    idx=tree.query(buf,predicate='contains'); sub=g.iloc[idx]
    cidx=ctree.query(poly.buffer(0.003),predicate='contains'); cs=c.iloc[cidx]
    tot=sub['당월_매출_금액'].sum()
    rows.append(dict(AREA_CD=p.AREA_CD,CATEGORY=p.CATEGORY,AREA_NM=p.AREA_NM,lon=poly.centroid.x,lat=poly.centroid.y,
      n_trdar=len(sub),sales=tot,night_share=(sub.night.sum()/tot if tot else np.nan),
      dongs=','.join(sorted(set(sub.ADSTRD_CD_.dropna()))[:4]),
      events=len(cs),night_events=int((cs.st>=18).sum())))
P=pd.DataFrame(rows); P.to_pickle(W+'places121.pkl')
P.drop(columns=[]).round(4).to_csv('/home/user/mypage/hackathon/data_analysis/derived/places121_profile.csv',index=False,encoding='utf-8-sig')
pd.set_option('display.width',230); pd.set_option('display.max_colwidth',30)
print('== 야간 행사(2025~, 18시 이후 시작) 상위'); print(P.sort_values('night_events',ascending=False).head(10)[['AREA_NM','CATEGORY','night_events','events','night_share']].round(3).to_string())
q=P[P.sales>P.sales.median()]
print('== 주변 매출 상위 절반 중 야간 매출비중 하위 (기회)'); print(q.sort_values('night_share').head(12)[['AREA_NM','CATEGORY','n_trdar','night_share','night_events','dongs']].round(3).to_string())
print('== 야간 매출비중 상위'); print(q.sort_values('night_share',ascending=False).head(8)[['AREA_NM','night_share','dongs']].round(3).to_string())
for k in ['여의도','명동','가산','광화문','을지로','홍대','성수','종로','이태원']: print(k, P[P.AREA_NM.str.contains(k)].AREA_NM.tolist())
