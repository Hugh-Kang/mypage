import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'Nanum' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'NanumGothic','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#eeeeee','axes.axisbelow':True})
c=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/culture.pkl'); r=c[(c['종료일']>='2025-01-01')&c.st.notna()]
h=r.st.astype(int).clip(6,23).value_counts().reindex(range(6,24),fill_value=0)
fig,ax=plt.subplots(figsize=(8,4.4))
ax.bar(h.index,h.values,color=['#f47230' if x>=18 else '#257de0' for x in h.index],width=0.8)
n18=int(h[h.index>=18].sum()); tot=int(h.sum())
ax.set_xticks(range(6,24)); ax.set_xticklabels([f'{x}시' for x in range(6,24)],fontsize=8)
ax.set_ylabel('행사 수'); ax.grid(axis='x',visible=False)
ax.set_title(f'문화행사 시작 시각: 18시 이후 시작 {n18:,}건 ({n18/tot*100:.0f}%), 19시 시작이 가장 많음',loc='left',fontsize=12,fontweight='bold')
top=r[r.st>=18].groupby('자치구').size().sort_values(ascending=False).head(3)
ax.text(0.40,0.95,'18시 이후 시작 행사 상위 자치구\n'+'\n'.join(f'{k} {v:,}건' for k,v in top.items()),transform=ax.transAxes,ha='left',va='top',fontsize=8.5,color='#191919')
fig.text(0.01,0.01,f'대상: 종료일 2025-01-01 이후 행사 중 행사시간 텍스트에서 시작 시각을 읽을 수 있는 {tot:,}건 · 주황 = 18시 이후\n출처: 서울시 문화행사 정보(서울 열린데이터광장, 2026-12-04 내려받음), 원천: 서울문화포털',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.07,1,1)); fig.savefig('/home/user/mypage/hackathon/data_analysis/charts/culture_01_start_hour.png',dpi=200)
c[['분류','자치구','행사명','장소','시작일','종료일','행사시간','st','en','경도','위도','유무료','상세URL']].to_csv('/home/user/mypage/hackathon/data_analysis/derived/culture_events_parsed.csv',index=False,encoding='utf-8-sig')
print(tot,n18)
