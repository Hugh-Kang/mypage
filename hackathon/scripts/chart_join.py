import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'Nanum' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'NanumGothic','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#eeeeee','axes.axisbelow':True})
j=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/join_dong.pkl'); j=j[j.ex19>15000]
fig,ax=plt.subplots(figsize=(8,5.4))
sz=j.ex19/600
hl=j.retain_wk<0.25
ax.scatter(j.retain_wk*100,j.ns*100,s=sz,color='#257de0',alpha=0.75,edgecolor='white',linewidth=1.5)
ax.scatter(j[hl].retain_wk*100,j[hl].ns*100,s=sz[hl],color='#f47230',alpha=0.9,edgecolor='white',linewidth=1.5)
m,b=np.polyfit(j.retain_wk*100,j.ns*100,1); xs=np.array([10,70]); ax.plot(xs,m*xs+b,color='#999999',lw=1,ls='--')
lab=['영등포구 여의동','중구 명동','중구 소공동','금천구 가산동','강남구 역삼1동','종로구 종로1.2.3.4가동','마포구 서교동','서대문구 신촌동','강남구 삼성1동','중구 을지로동']
for _,r in j[j.name.isin(lab)].iterrows():
    off={'중구 명동':(8,-12),'금천구 가산동':(-8,-14),'중구 소공동':(-44,6)}.get(r['name'],(6,4))
    ax.annotate(r['name'].split()[1],(r.retain_wk*100,r.ns*100),xytext=off,textcoords='offset points',fontsize=8.5,color='#191919')
r=np.corrcoef(j.retain_wk,j.ns)[0,1]
ax.set_xlabel('평일 22시 잔류율 (%) : 19시 외부 유입 중 22시까지 남는 비율'); ax.set_ylabel('야간(21~06시) 매출 비중 (%)')
ax.set_title(f'퇴근 인구가 오래 남는 동네일수록 야간 매출 비중이 높다 (r = {r:.2f})',loc='left',fontsize=12,fontweight='bold')
fig.text(0.01,0.01,'대상: 평일 19시 외부 유입 1.5만 명 이상 35개 행정동 · 원 크기 = 19시 유입 규모 · 주황 = 잔류율 25% 미만\n출처: 서울특별시·KT, 서울시 통신데이터(2026.10) / 서울시 상권분석서비스(추정매출-상권, 2025년 4개 분기 합계, 서울 열린데이터광장)',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.06,1,1)); fig.savefig('/home/user/mypage/hackathon/data_analysis/charts/sales_01_retention_vs_night.png',dpi=200)
