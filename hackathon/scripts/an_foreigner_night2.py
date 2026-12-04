# 외국인 '밤=숙소' 주장 재검증: 시간대 프로파일, 요일, 야간 집결지, 내국인 비교
import pandas as pd, glob
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False).iloc[:,:6]
fr.columns=['d','h','cd','tot','cn','ncn']
for c in ['tot','cn','ncn']: fr[c]=pd.to_numeric(fr[c],errors='coerce').fillna(0)
fr['h']=fr.h.astype(int); fr['dow']=pd.to_datetime(fr.d).dt.dayofweek
ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str)
nm=dict(zip(ad.ADMI_CD,ad.SGG_NM+' '+ad.ADMI_NM)); fr['nm']=fr.cd.map(nm)
print('일수',fr.d.nunique(),'동수',fr.cd.nunique())
# 1) 야간(22~01시) 증가가 큰 동 = 외국인이 밤에 가는 곳
p=fr.groupby(['nm','h']).tot.mean().unstack()
p['base04']=p[4]; p['n22_01']=p[[22,23,0,1]].mean(1); p['d14']=p[[13,14,15,16]].mean(1)
p['밤초과']=p['n22_01']-p['base04']; p['낮초과']=p['d14']-p['base04']
print('\n[밤 22~01시에 새벽4시보다 외국인이 많은 동 TOP12] (=밤에 외국인이 모이는 곳)')
print(p.sort_values('밤초과',ascending=False).head(12)[['base04','d14','n22_01','밤초과','낮초과']].round(0).to_string())
# 서울 전체: 동별 초과합
tot_day=p['낮초과'].clip(lower=0).sum(); tot_night=p['밤초과'].clip(lower=0).sum()
print(f'\n서울 전체 "기준선 대비 밖에 나온 외국인" 합: 낮13~16 {tot_day:,.0f}명, 밤22~01 {tot_night:,.0f}명, 비율 {tot_night/tot_day:.0%}')
# 2) 금토 vs 평일
fr['wk']=fr.dow.map(lambda x:'금토' if x in (4,5) else ('평일' if x<4 else '일'))
q=fr.groupby(['wk','nm','h']).tot.mean().unstack()
for w in ['평일','금토']:
    x=q.loc[w]; b=x[4]; dn=(x[[22,23,0,1]].mean(1)-b).clip(lower=0).sum(); dd=(x[[13,14,15,16]].mean(1)-b).clip(lower=0).sum()
    print(f'{w}: 낮초과 {dd:,.0f} 밤초과 {dn:,.0f} 비율 {dn/dd:.0%}')
# 3) 주요 동 시간 프로파일
keys=['중구 소공동','중구 명동','용산구 이태원1동','마포구 서교동','강남구 역삼1동','성동구 성수2가3동','종로구 종로1·2·3·4가동','강남구 삼성1동']
pr=p.loc[[k for k in keys if k in p.index],[4,10,14,18,20,22,0,2]].round(0)
print('\n주요 동 외국인 시간대별 평균'); print(pr.to_string())
p.reset_index().to_csv('data_analysis/derived/foreigner_dong_hourly_202607.csv',index=False,encoding='utf-8-sig')
