# 비교군(내국인 생활인구 2026-10) + 국적별(중국/비중국) + 외국인 '밤 종료 시각'
import pandas as pd, glob, numpy as np
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False).iloc[:,:6]
fr.columns=['d','h','cd','tot','cn','ncn']
for c in ['tot','cn','ncn']: fr[c]=pd.to_numeric(fr[c],errors='coerce').fillna(0)
fr['h']=fr.h.astype(int)
def excess(df,val,cd='cd',h='h'):
    p=df.groupby([cd,h])[val].mean().unstack(); b=p[4]
    ex=p.sub(b,axis=0).clip(lower=0).sum()     # 시간대별: 기준선(04시) 초과 인원 합
    return ex
fx=excess(fr,'tot'); fcn=excess(fr,'cn'); fncn=excess(fr,'ncn')
po=pd.read_pickle(S+'work/pop202610.pkl'); po['dow']=pd.to_datetime(po.YMD.astype(str)).dt.dayofweek
po=po[~po.YMD.astype(str).isin(['20261003','20261005','20261009'])]
kx=excess(po,'SPOP','CD','TT')
t=pd.DataFrame({'외국인 전체':fx,'중국인':fcn,'중국 외':fncn,'내국인(10월)':kx})
idx=(t/t.loc[[13,14,15,16]].mean()).round(2)   # 낮(13~16) 평균=1
print('시간대별 "새벽4시 기준선 초과 인원" (낮 13~16시 평균=1.00)'); print(idx.loc[[14,17,18,19,20,21,22,23,0,1,2]].to_string())
# 외국인 피크 이후 반감 시각 (주요 야간 집결 동)
p=fr.groupby(['cd','h']).tot.mean().unstack(); ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str)
nm=dict(zip(ad.ADMI_CD,ad.SGG_NM+' '+ad.ADMI_NM)); p.index=p.index.map(nm)
po2=po.groupby(['CD','TT']).SPOP.mean().unstack(); po2.index=po2.index.astype(str).map(nm)
print('\n동별 기준선 초과 인원 피크 시각과 피크 대비 50% 이하로 떨어지는 시각')
for k in ['중구 명동','마포구 서교동','용산구 이태원1동','성동구 성수2가3동','종로구 종로1·2·3·4가동','강남구 역삼1동']:
    for lab,src in [('외국인',p),('내국인',po2)]:
        if k not in src.index: continue
        r=src.loc[k]; e=(r-r[4]).clip(lower=0); order=list(range(5,24))+[0,1,2,3]
        e=e[order]; pk=e.idxmax(); after=order[order.index(pk):]
        half=next((h for h in after if e[h]<=e[pk]*0.5),None)
        print(f'  {k:16s} {lab}: 피크 {pk:2d}시({e[pk]:,.0f}명) → 50% 이하 {half}시')
# 집중도: 22~01시 초과인원 상위 5개 동 점유율
n=(p[[22,23,0,1]].mean(1)-p[4]).clip(lower=0); print('\n외국인 22~01시 초과 인원 중 상위5개 동 점유율',round(n.nlargest(5).sum()/n.sum(),2), n.nlargest(5).round(0).to_dict())
kn=(po2[[22,23,0,1]].mean(1)-po2[4]).clip(lower=0); print('내국인 같은 지표 상위5개 동 점유율',round(kn.nlargest(5).sum()/kn.sum(),2))
idx.to_csv('data_analysis/derived/foreigner_vs_korean_hourly_index.csv',encoding='utf-8-sig')
