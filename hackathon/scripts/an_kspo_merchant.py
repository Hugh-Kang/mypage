# 상인 입장: KSPO돔 인근 상권의 점포 수·폐업률·점포당 21~24시 매출 (OA-15572 매출 + OA-15577 점포, 2025)
# 주의: 매출은 전 업종, 점포 수·폐업률은 외식 7개 업종(한식·중식·일식·양식·분식·치킨·호프) 기준이다.
import pandas as pd
near=pd.read_csv('data_analysis/derived/kspo_nearby_trdar.csv',encoding='utf-8-sig',dtype={'상권_코드':str})
cl=pd.read_csv('data_analysis/derived/trdar_food_closure_2025.csv',encoding='utf-8-sig',dtype={'상권_코드':str,'trdar_cd':str})
sn=pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv',encoding='utf-8-sig',dtype={'상권_코드':str})
a=sn.merge(cl[['상권_코드','stor_avg','폐업률']],on='상권_코드',how='inner')
a['점포당_21_24_매출_만원']=a['시간대_21~24_매출_금액']/a.stor_avg/1e4
a['21_24비중']=a['시간대_21~24_매출_금액']/a['당월_매출_금액']
m=near[['상권_코드','dist_m']].merge(a,on='상권_코드')
cols=['상권_코드_명','dist_m','stor_avg','폐업률','21_24비중']
print(m[cols].round(2).to_string(index=False))
print('\n서울 전체 상권 중앙값:',a[['stor_avg','폐업률','21_24비중']].median().round(2).to_dict())
m[cols].to_csv('data_analysis/derived/kspo_nearby_merchant.csv',index=False,encoding='utf-8-sig')
