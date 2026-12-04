import pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'Nanum' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'NanumGothic','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#eeeeee','axes.axisbelow':True})
P=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/places121.pkl')
d=P.sort_values('night_events',ascending=False).head(10).sort_values('night_events')
fig,ax=plt.subplots(figsize=(8,5))
ax.barh(d.AREA_NM,d.night_events,color=['#f47230' if s<0.111 else '#257de0' for s in d.night_share],height=0.62)
for i,(v,s) in enumerate(zip(d.night_events,d.night_share)): ax.text(v+8,i,f'{v}건 · 주변 야간매출 {s*100:.1f}%',va='center',fontsize=8.5,color='#666666')
ax.set_xlim(0,800); ax.set_xlabel('18시 이후 시작 문화행사 수 (2025-01 ~ 2027-02 종료 행사, 장소 영역 300m 이내)'); ax.grid(axis='y',visible=False)
ax.set_title('밤 행사가 가장 많은 광화문 일대, 주변 야간매출 비중은 서울 평균(11.1%) 아래',loc='left',fontsize=11.5,fontweight='bold')
fig.text(0.01,0.01,'주황 = 주변 상권 야간(21~06시) 매출 비중이 서울 평균 11.1% 미만 · 주변 상권 = 장소 영역 500m 이내 상권 중심점\n출처: 서울시 실시간 도시데이터 주요 121장소 영역 / 서울시 문화행사 정보 / 서울시 상권분석서비스(추정매출·영역, 2025) — 서울 열린데이터광장',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.07,1,1)); fig.savefig('/home/user/mypage/hackathon/data_analysis/charts/places_01_events_vs_night_sales.png',dpi=200)
