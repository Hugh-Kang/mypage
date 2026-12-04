import pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'Nanum' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'NanumGothic','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#eeeeee','axes.axisbelow':True})
d=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/subway/onoff.csv',encoding='cp949',dtype={'사용월':str})
cols=[c for c in d.columns if c[:3] in ('23시','00시','01시') and '승차' in c]
d=d[d['사용월'].str[4:]=='10']; y=d.groupby('사용월')[cols].sum().sum(axis=1)/31/1e4
x=[s[:4] for s in y.index]
fig,ax=plt.subplots(figsize=(8,4.4))
ax.plot(x,y.values,color='#257de0',lw=2,marker='o',ms=6)
for xi,yi in zip(x,y.values):
    if xi in ('2015','2019','2021','2026'): ax.annotate(f'{yi:.1f}만',(xi,yi),xytext=(0,-16 if xi=='2021' else 9),textcoords='offset points',ha='center',fontsize=9,color='#191919')
ax.set_ylim(0,17); ax.set_ylabel('23시~02시 지하철 승차 (일평균, 만 명)')
chg=(y.iloc[-1]/y.loc['201910']-1)*100
ax.set_title(f'심야 지하철 승차는 코로나 이전(2019년 10월)보다 {abs(chg):.0f}% 적다',loc='left',fontsize=12,fontweight='bold')
fig.text(0.01,0.01,'각 연도 10월, 1~9호선(서울시 관할 운송기관) 교통카드 기준 · 23~02시 승차 합계 ÷ 31일 · 연도별 막차 시각 조정 영향이 섞여 있음\n출처: 서울시 지하철 호선별 역별 시간대별 승하차 인원 정보(서울 열린데이터광장)',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.06,1,1)); fig.savefig('/home/user/mypage/hackathon/data_analysis/charts/subway_02_late_night_trend.png',dpi=200)
