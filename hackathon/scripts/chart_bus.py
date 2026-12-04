import pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'Nanum' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'NanumGothic','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#eeeeee','axes.axisbelow':True})
b=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/bus/bus.csv',encoding='cp949',dtype=str,low_memory=False)
hrs=[21,22,23,0,1,2,3,4]
col=lambda h: '00시승차총승객수' if h==0 else f'{h}시승차총승객수'
for h in hrs: b[col(h)]=pd.to_numeric(b[col(h)])
N=b['노선번호'].str.startswith('N')
a=pd.DataFrame({'심야버스(N)':[b[N][col(h)].sum()/31 for h in hrs],'일반 노선':[b[~N][col(h)].sum()/31 for h in hrs]},index=[f'{h}시' for h in hrs])
fig,ax=plt.subplots(figsize=(8,4.4))
ax.bar(a.index,a['일반 노선'],color='#257de0',width=0.7,label='일반 노선')
ax.bar(a.index,a['심야버스(N)'],bottom=a['일반 노선'],color='#f47230',width=0.7,label='심야버스(N)')
for i,(g,n) in enumerate(zip(a['일반 노선'],a['심야버스(N)'])):
    ax.text(i,g+n+1500,f'{(g+n)/1e4:.1f}만',ha='center',fontsize=8.5,color='#191919')
ax.set_ylabel('승차 인원 (일평균)'); ax.legend(frameon=False,fontsize=9); ax.grid(axis='x',visible=False)
ax.set_ylim(0,235000); ax.set_yticks([0,50000,100000,150000,200000]); ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f'{v/1e4:.0f}만'))
ax.set_title('자정 이후 서울버스 승차, 1시부터는 사실상 심야버스(N) 14개 노선이 전부',loc='left',fontsize=11.5,fontweight='bold')
fig.text(0.01,0.01,'2026년 10월 교통카드 기준, 서울시내·광역·마을버스 · 일평균 = 월합계 ÷ 31\n출처: 서울시 버스노선별 정류장별 시간대별 승하차 인원 정보(서울 열린데이터광장)',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.06,1,1)); fig.savefig('/home/user/mypage/hackathon/data_analysis/charts/bus_01_night_hours.png',dpi=200)
print(a.round(0))
