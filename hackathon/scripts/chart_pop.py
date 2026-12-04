import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts(): 
    if 'Nanum' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'NanumGothic','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','text.color':'#191919','axes.grid':True,'grid.color':'#eeeeee','grid.linewidth':0.8,'axes.axisbelow':True})
OUT='/home/user/mypage/hackathon/data_analysis/charts/'
S1,S2,S3,S4='#257de0','#f47230','#00b894','#6a4ce2'
t=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/pop_metrics.pkl')
src='출처: 서울특별시·KT, 서울시 통신데이터 ([내국인] 행정동별 서울 생활인구(250m), 2026년 10월)'
# 1 retention
d=t.sort_values('ex19',ascending=False).head(15).sort_values('retain_wk')
fig,ax=plt.subplots(figsize=(8,5.6))
cols=[S2 if v<0.3 else S1 for v in d.retain_wk]
ax.barh(d.index,d.retain_wk*100,color=cols,height=0.62)
for i,(v,e) in enumerate(zip(d.retain_wk,d.ex19)): ax.text(v*100+1,i,f'{v*100:.0f}%  (19시 +{e/1e4:.1f}만)',va='center',fontsize=8.5,color='#666666')
ax.set_xlim(0,75); ax.set_xlabel('평일 19시 외부 유입인구 중 22시까지 남는 비율 (%)')
ax.set_title('퇴근 인구가 몰리는 동네 상위 15곳: 밤 10시까지 남는 비율',loc='left',fontsize=12,fontweight='bold')
ax.grid(axis='y',visible=False)
fig.text(0.01,0.01,src+'\n외부 유입 = 해당 시각 인구 - 평일 04시 인구. 주황 = 잔류율 30% 미만. 평일 = 공휴일 제외 월~목',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.05,1,1)); fig.savefig(OUT+'pop_01_retention.png',dpi=200); plt.close()
# 2 hourly curves
df=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/pop202610.pkl')
hol={'20261003','20261005','20261009'}
w=df[(df.dow<=3)&(~df.YMD.isin(hol))].groupby(['name','TT']).SPOP.mean().unstack()
names=[('영등포구 여의동',S1),('중구 명동',S2),('마포구 서교동',S3),('중구 을지로동',S4)]
fig,ax=plt.subplots(figsize=(8,4.6))
order=list(range(17,24))+list(range(0,4))
x=np.arange(len(order))
for n,c in names:
    y=(w.loc[n,order]/w.loc[n,18]*100).values
    ax.plot(x,y,color=c,lw=2,label=n.split()[1],marker='o',ms=4)
ax.axvspan(order.index(19)-0.5,order.index(22)+0.5,color='#f6f6f6',zorder=0)
ax.set_xticks(x); ax.set_xticklabels([f'{h}시' for h in order],fontsize=8)
ax.set_ylabel('18시 인구 = 100'); ax.set_xlim(-0.5,len(order)-0.5); ax.set_ylim(0,105)
ax.legend(frameon=False,fontsize=8.5,loc='upper right')
ax.set_title('평일 18시 인구 = 100일 때 22시: 명동 25 · 여의동 39 · 을지로동 43 · 서교동 66',loc='left',fontsize=11.5,fontweight='bold')
fig.text(0.01,0.01,src+' · 평일 = 공휴일 제외 월~목 평균',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(OUT+'pop_02_hourly.png',dpi=200); plt.close()
# 3 fri/sat inflow
d=t.sort_values('inflow_fs22',ascending=False).head(12).sort_values('inflow_fs22')
fig,ax=plt.subplots(figsize=(8,5))
ax.barh(d.index,d.inflow_fs22,color=S1,height=0.62)
for i,(v,y) in enumerate(zip(d.inflow_fs22,d.youth_fs22)): ax.text(v+0.04,i,f'{v:.1f}배 · 20~39세 {y*100:.0f}%',va='center',fontsize=8.5,color='#666666')
ax.set_xlim(0,4.2); ax.set_xlabel('금·토 22시 인구 ÷ 평일 04시 인구')
ax.set_title('금·토 밤 10시, 거주 인구 대비 사람이 가장 많이 모이는 동네',loc='left',fontsize=12,fontweight='bold')
ax.grid(axis='y',visible=False)
fig.text(0.01,0.01,src+' · 금·토 = 공휴일 제외',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(OUT+'pop_03_friday_night.png',dpi=200); plt.close()
print('ok')
