import pandas as pd, numpy as np
d=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/subway/onoff.csv',encoding='cp949',dtype={'사용월':str})
d=d.iloc[:,:-1] if d.columns[-1].startswith('작업') else d
print(d['사용월'].min(), d['사용월'].max(), d.shape)
hrs=list(range(4,24))+[0,1,2,3]
lab=lambda h,k: f"{h:02d}시-{(h+1)%24:02d}시 {k}인원"
cols=[c for c in d.columns if '인원' in c]
# normalize names
def col(h,k):
    for c in cols:
        if c.startswith(f"{h:02d}시") and k in c: return c
on={h:col(h,'승차') for h in hrs}; off={h:col(h,'하차') for h in hrs}
print([h for h in hrs if on[h] is None])
m=d[d['사용월']=='202610'].copy()
g=m.groupby('지하철역')[[c for c in cols]].sum()
tot_on=g[[on[h] for h in hrs if on[h]]].sum(axis=1)
late=g[[on[h] for h in [23,0,1] if on[h]]].sum(axis=1)
ev_off=g[[off[h] for h in [17,18]]].sum(axis=1); night_on=g[[on[h] for h in [21,22,23,0]]].sum(axis=1)
t=pd.DataFrame({'일승차':tot_on/31,'23-02승차_일평균':late/31,'late_share':late/tot_on,'저녁하차17_19':ev_off/31,'야간승차21_01':night_on/31})
t.round(3).to_csv('/home/user/mypage/hackathon/data_analysis/derived/subway_station_night_202610.csv',encoding='utf-8-sig')
pd.set_option('display.width',200)
print('== 23시~02시 승차 일평균 상위'); print(t.sort_values('23-02승차_일평균',ascending=False).head(15).round(3))
print('== 23시 이후 승차비중 상위 (일승차 2만 이상)'); print(t[t['일승차']>20000].sort_values('late_share',ascending=False).head(12).round(3))
for n in ['광화문(세종문화회관)','광화문','시청','종각','을지로입구','을지로3가','명동','여의도','가산디지털단지','홍대입구','이태원','강남','잠실(송파구청)','성수']:
    if n in t.index: print(n, t.loc[n].round(3).tolist())
# trend: Oct each year late boardings total
tr=d[d['사용월'].str[4:]=='10'].groupby('사용월').apply(lambda x: x[[on[h] for h in [23,0,1]]].sum().sum()/ x[[on[h] for h in hrs]].sum().sum())
print('10월 23시~02시 승차비중 추이', tr.round(4).to_dict())
tr2=d[d['사용월'].str[4:]=='10'].groupby('사용월').apply(lambda x: x[[on[h] for h in [23,0,1]]].sum().sum()/31)
print('10월 23~02 승차 일평균 추이', tr2.round(0).to_dict())
