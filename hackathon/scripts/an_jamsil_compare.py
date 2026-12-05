# 비교 사례: 잠실야구장(종합운동장역) 경기 밤에 인접 먹자골목(잠실새내역)으로 넘어가는가 (OA-12921, 2025)
import pandas as pd, numpy as np
from pyproj import Transformer
S='/tmp/claude-0/s/973707864860/scratchpad/'
sw=pd.read_csv(S+'dl/sw/sw2025.csv',encoding='cp949')
cols=[c for c in sw.columns if '시' in c and c!='수송일자']
def st(n,k): return sw[(sw.역명==n)&(sw.승하차구분==k)].groupby('수송일자')[cols].sum()
print(sw[sw.역명.str.contains('종합운동장|잠실새내|올림픽공원|방이')].역명.unique())
g=st('종합운동장','승차'); late=['21-22시간대','22-23시간대']
s=g[late].sum(axis=1); game=s[s>s.median()*3].index; quiet=s[s<s.median()*1.3].index
print('종합운동장 경기 추정일',len(game),'일')
H=cols[13:]
def show(n,k,days_a,days_b):
    x=st(n,k); a=x.loc[x.index.intersection(days_a),H].mean(); b=x.loc[x.index.intersection(days_b),H].mean()
    print(f'{n} {k}  행사밤/평소:',' '.join(f"{c[:5]}:{a[c]:.0f}/{b[c]:.0f}" for c in H))
show('종합운동장','승차',game,quiet); show('잠실새내','하차',game,quiet); show('잠실새내','승차',game,quiet)
o=st('올림픽공원(한국체대)','승차'); m=st('몽촌토성(평화의문)','승차'); ol=o[late].sum(axis=1)+m[late].sum(axis=1)
gig=ol[ol>ol.median()*3].index; q2=ol[ol<ol.median()*1.3].index
show('방이','하차',gig,q2); show('방이','승차',gig,q2)
# 거리: 경기장/공연장 → 인접 먹자 상권
sn=pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv',encoding='utf-8-sig')
tf=Transformer.from_crs(4326,5181,always_xy=True)
for nm,(lon,lat) in {'잠실야구장':(127.0719,37.5122),'KSPO돔':(127.1273,37.5194)}.items():
    x,y=tf.transform(lon,lat); sn['d']=np.hypot(sn.XCNTS_VALU-x,sn.YDNTS_VALU-y)
    r=sn[sn.d<1300].sort_values('d')[['상권_코드_명','d','night_share','시간대_21~24_매출_금액','당월_매출_금액']]
    r['21~24비중']=r['시간대_21~24_매출_금액']/r['당월_매출_금액']; r['21~24매출(억)']=r['시간대_21~24_매출_금액']/1e8
    print('\n',nm,'반경 1.3km 상권'); print(r[['상권_코드_명','d','21~24비중','21~24매출(억)']].round(2).head(10).to_string(index=False))
