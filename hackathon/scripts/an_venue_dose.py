# 같은 요일끼리 비교: TWICE 공연 밤(대규모) vs 다른 금·토 공연 밤(소규모)
# 오륜동에 추가로 모인 외국인이 자정 이후·새벽 4시에 어느 동에 있나 → 숙소 지역 이동 근거
import pandas as pd, glob, numpy as np
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False).iloc[:,:6]
fr.columns=['d','h','cd','tot','cn','ncn']
for c in ['tot','cn','ncn']: fr[c]=pd.to_numeric(fr[c],errors='coerce').fillna(0)
fr['h']=fr.h.astype(int)
ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str)
fr['nm']=fr.cd.map(dict(zip(ad.ADMI_CD,ad.SGG_NM+' '+ad.ADMI_NM)))
p=fr.pivot_table(index=['d','h'],columns='nm',values='tot')
nxt=lambda d:(pd.Timestamp(d)+pd.Timedelta(days=1)).strftime('%Y%m%d')
big=['20260710','20260711']; small=['20260703','20260724','20260718','20260725']  # 금,금,토,토
def at(days,h,next_day=False): return pd.concat([p.loc[(nxt(d) if next_day else d,h)] for d in days],axis=1).mean(axis=1)
out={}
for lab,h,nd in [('21시',21,False),('23시',23,False),('자정후0시',0,True),('1시',1,True),('새벽4시',4,True)]:
    out[lab]=at(big,h,nd)-at(small,h,nd)
D=pd.DataFrame(out)
print('TWICE 금·토 밤 − 다른 금·토 공연 밤 (외국인 수 차이)')
print('오륜동:',D.loc['송파구 오륜동'].round(0).to_dict())
tot21=D['21시'].clip(lower=0).sum()
for lab in ['자정후0시','새벽4시']:
    s=D[lab].drop('송파구 오륜동').sort_values(ascending=False)
    print(f'\n{lab} 증가 상위 12개 동 (오륜동 제외):'); print(s.head(12).round(0).to_string())
    print(f'  {lab} 서울 전체 순증(오륜동 제외): {s.sum():+.0f} / 상위 12개 동 합 {s.head(12).sum():+.0f}')
D.to_csv('data_analysis/derived/foreigner_twice_vs_other_nights.csv',encoding='utf-8-sig')
# 국적 구성: TWICE 밤 오륜동 21시 중국인 비중
c=fr[(fr.nm=='송파구 오륜동')&(fr.h==21)].set_index('d')
print('\n오륜동 21시 중국인 비중',{d:round(c.loc[d,'cn']/c.loc[d,'tot'],2) for d in big+small})
