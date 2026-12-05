# Run & Dine: 한강 러닝 거점역(여의나루·뚝섬유원지) 평일 저녁 하차와 월별 계절성 (OA-12921, 2025)
import pandas as pd
S='/tmp/claude-0/s/973707864860/scratchpad/'
sw=pd.read_csv(S+'dl/sw/sw2025.csv',encoding='cp949')
sw['역']=sw.역명.str.replace(r'\(.*\)','',regex=True).str.strip()
sw['d']=pd.to_datetime(sw.수송일자); sw['wd']=sw.d.dt.dayofweek<5; sw['m']=sw.d.dt.month
H=[c for c in sw.columns if '시' in c and c!='수송일자']
for st in ['여의나루','뚝섬유원지','여의도']:
    x=sw[(sw.역==st)&(sw.승하차구분=='하차')]
    if x.empty: print(st,'없음'); continue
    g=x.groupby(['수송일자','wd','m'])[H].sum().reset_index()
    wd=g[g.wd][H].mean()
    print(f'\n{st} 평일 하차(일평균) 16~22시:',' '.join(f"{c[:5]}:{wd[c]:.0f}" for c in H[10:16]))
    ev=g[g.wd].assign(ev=g[['18-19시간대','19-20시간대']].sum(axis=1)).groupby('m').ev.mean()
    print(f'  평일 18~20시 하차 월평균:',' '.join(f"{m}월:{v:.0f}" for m,v in ev.items()))
    print(f'  최고/최저 월 비율: {ev.max()/ev.min():.2f}')
