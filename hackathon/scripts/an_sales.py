import pandas as pd, shapefile, numpy as np
D='/tmp/claude-0/s/973707864860/scratchpad/data/'
s=pd.read_csv(D+'sales/sales2025.csv',encoding='cp949',dtype={'상권_코드':str,'기준_년분기_코드':str})
print(s.shape, s['기준_년분기_코드'].unique(), s['상권_구분_코드_명'].value_counts().to_dict(), s['상권_코드'].nunique(), s['서비스_업종_코드_명'].nunique())
r=shapefile.Reader(D+'area/area',encoding='utf-8')
a=pd.DataFrame(r.records(),columns=[f[0] for f in r.fields[1:]])
a=a.rename(columns={'TRDAR_CD':'상권_코드'})
print(len(a), s['상권_코드'].isin(a['상권_코드']).mean())
amt=lambda c: c+'_매출_금액'
s['night']=s['시간대_21~24_매출_금액']+s['시간대_00~06_매출_금액']
g=s.groupby(['상권_코드','상권_코드_명','상권_구분_코드_명'])[['당월_매출_금액','night','시간대_17~21_매출_금액','시간대_21~24_매출_금액','시간대_00~06_매출_금액']].sum().reset_index()
g['night_share']=g.night/g['당월_매출_금액']
g=g.merge(a[['상권_코드','ADSTRD_CD','ADSTRD_CD_','SIGNGU_CD_','XCNTS_VALU','YDNTS_VALU']],on='상권_코드',how='left')
g.to_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/sales_trdar.pkl')
tot=s['당월_매출_금액'].sum(); print('서울 전체 야간(21~06) 매출비중', s.night.sum()/tot, '21-24',s['시간대_21~24_매출_금액'].sum()/tot,'00-06',s['시간대_00~06_매출_금액'].sum()/tot)
pd.set_option('display.width',220); pd.set_option('display.max_columns',20)
big=g[g['당월_매출_금액']>g['당월_매출_금액'].quantile(0.75)]
print('== 매출 상위25% 상권 중 야간비중 상위'); print(big.sort_values('night_share',ascending=False).head(15)[['상권_코드_명','상권_구분_코드_명','SIGNGU_CD_','ADSTRD_CD_','night_share']].round(3))
ind=s.groupby('서비스_업종_코드_명')[['당월_매출_금액','night']].sum(); ind['share']=ind.night/ind['당월_매출_금액']
print('== 업종별 야간비중 (야간매출 상위 15)'); print(ind.sort_values('night',ascending=False).head(15).assign(night_조=lambda d:d.night/1e12).round(3))
# dong level
dg=g.groupby('ADSTRD_CD').agg(total=('당월_매출_금액','sum'),night=('night','sum'),n=('상권_코드','count')).reset_index()
dg['night_share_dong']=dg.night/dg.total
dg.to_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/sales_dong.pkl')
print('matched dongs', len(dg))
