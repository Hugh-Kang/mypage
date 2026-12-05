# (1) 2025 공연일 추정: 올림픽공원·몽촌토성역 시간대 승차 급증  (2) KSPO 반경 상권 야간매출
import pandas as pd, numpy as np
from pyproj import Transformer
S='/tmp/claude-0/s/973707864860/scratchpad/'
sw=pd.read_csv(S+'dl/sw/sw2025.csv',encoding='cp949')
cols=[c for c in sw.columns if '시' in c and c not in ('수송일자',)]
def st(name,kind='승차'):
    x=sw[(sw.역명==name)&(sw.승하차구분==kind)].groupby('수송일자')[cols].sum(); return x
o=st('올림픽공원(한국체대)'); m=st('몽촌토성(평화의문)'); b=st('방이'); j=st('잠실(송파구청)')
late=['21-22시간대','22-23시간대']
ol=o[late].sum(axis=1)+m[late].sum(axis=1); med=ol.median()
gig=ol[ol>med*3].index.tolist()
print(f'올림픽공원(5)+몽촌토성(8) 21~23시 승차: 평소 중앙값 {med:.0f}명, 3배 이상인 날 {len(gig)}일')
quiet=ol[ol<med*1.3].index
def prof(x,label):
    a=x.loc[gig,cols].mean(); q=x.loc[quiet,cols].mean(); d=(a-q)
    print(f'  {label} 공연추정일-평소 차이:',' '.join(f"{c[:5]}:{d[c]:+.0f}" for c in cols[13:]))
    return d
d1=prof(o,'올림픽공원 승차'); d2=prof(m,'몽촌토성 승차'); prof(b,'방이 승차'); prof(st('방이','하차'),'방이 하차'); prof(j,'잠실 승차')
tot=d1[cols[13:]].sum()+d2[cols[13:]].sum()
print(f'  공연추정일 추가 승차(19시 이후) 합 {tot:.0f}명 중 21~23시 비중 {(d1[late].sum()+d2[late].sum())/tot:.0%}, 23시 이후 {(d1[cols[-2:]].sum()+d2[cols[-2:]].sum())/tot:.0%}')
print('  공연추정일 예:',', '.join(gig[:12]))
# (2) 상권
sn=pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv',encoding='utf-8-sig')
tf=Transformer.from_crs(4326,5181,always_xy=True); kx,ky=tf.transform(127.1273,37.5194)
sn['dist_m']=np.hypot(sn.XCNTS_VALU-kx,sn.YDNTS_VALU-ky).round(-1)
sn['21~24시 비중']=(sn['시간대_21~24_매출_금액']/sn['당월_매출_금액']).round(3)
near=sn[sn.dist_m<=1500].sort_values('dist_m')
print('\nKSPO돔 반경 1.5km 상권 (2025 연간, 야간=21~06시)')
print(near[['상권_코드_명','상권_구분_코드_명','dist_m','night_share','21~24시 비중']].to_string(index=False))
print('서울 전체 상권 21~24시 비중 중앙값',round((sn['시간대_21~24_매출_금액']/sn['당월_매출_금액']).median(),3))
near.to_csv('data_analysis/derived/kspo_nearby_trdar.csv',index=False,encoding='utf-8-sig')
# 요일별 막차 시간대 확인용: 공연추정일 23-24시 승차가 평소 대비
print('\n공연추정일 요일:',pd.Series(pd.to_datetime(gig).day_name()).value_counts().to_dict())
for nm,x in [('올림픽공원',o),('몽촌토성',m)]:
    print(nm,'공연추정일 평균 승차 by 시간:',' '.join(f"{c[:5]}:{x.loc[gig,c].mean():.0f}" for c in cols[13:]),'| 평소:',' '.join(f"{c[:5]}:{x.loc[quiet,c].mean():.0f}" for c in cols[13:]))
