# B 짐 보관: 저녁 약속 도착(17~20시 하차)이 많은 역 대비 물품보관함 칸 수 (OA-22490 2024 + OA-12921 2025)
import pandas as pd, re
S='/tmp/claude-0/s/973707864860/scratchpad/'
lk=pd.read_csv(S+'dl/lk/locker_count.csv',encoding='cp949')
lk['역']=lk.보관함명.str.replace(r'[\d~\s\-,]+$','',regex=True).str.replace(r'\(.*\)','',regex=True).str.strip()
lk['역']=lk.역.replace({'뚝섬유원지':'자양','충정로B':'충정로'})  # 역명 변경(2025 뚝섬유원지→자양)·표기 차이
for c in ['소형','중형','대형']: lk[c]=pd.to_numeric(lk[c],errors='coerce').fillna(0)
lk['칸']=lk.소형+lk.중형+lk.대형
L=lk.groupby('역').agg(칸=('칸','sum'),대형=('대형','sum'))
sw=pd.read_csv(S+'dl/sw/sw2025.csv',encoding='cp949')
sw['역']=sw.역명.str.replace(r'\(.*\)','',regex=True).str.strip()
ev=['17-18시간대','18-19시간대','19-20시간대']
h=sw[sw.승하차구분=='하차']; days=h.수송일자.nunique()
E=h.groupby('역')[ev].sum().sum(axis=1)/days
E=E.rename('저녁하차_일평균').to_frame()
d=E.join(L,how='left').fillna({'칸':0,'대형':0})
d['칸_per_1만명']=d.칸/d.저녁하차_일평균*1e4
print('물품보관함 총',int(lk.칸.sum()),'칸 /',L.shape[0],'개 역 (1~8호선 역 수',E.shape[0],')')
print('보관함 없는 역',int((d.칸==0).sum()),'개')
top=d.sort_values('저녁하차_일평균',ascending=False).head(20).round(1)
print('\n저녁(17~20시) 하차 상위 20개 역과 보관함'); print(top.to_string())
print('\n저녁 하차 상위 20개 역의 보관함 칸 수 합',int(top.칸.sum()),', 하루 저녁 하차 합',int(top.저녁하차_일평균.sum()),'→ 1만 명당',round(top.칸.sum()/top.저녁하차_일평균.sum()*1e4,1),'칸')
d.round(2).to_csv('data_analysis/derived/locker_vs_evening_alight.csv',encoding='utf-8-sig')
