import pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'Nanum' in f: fm.fontManager.addfont(f)
plt.rcParams.update({'font.family':'NanumGothic','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#eeeeee','axes.axisbelow':True})
s=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/subway/firstlast.csv',encoding='cp949',dtype=str)
s.columns=['line','updn','dow','code','ext','stn','first','f_from_cd','f_to_cd','f_from','f_to','last','l_from_cd','l_to_cd','l_from','l_to']
s['m']=s['last'].str[:2].astype(int)*60+s['last'].str[2:4].astype(int)
p=s.groupby(['line','dow']).m.median().unstack()
diff=(p['1']-p['2']); print(diff.to_dict(), (s[s.dow=='1'].m.median()-s[s.dow=='2'].m.median()))
p=p.sort_index(ascending=False)
fig,ax=plt.subplots(figsize=(8,4.6)); y=range(len(p))
for i,(l,r) in enumerate(p.iterrows()): ax.plot([r['2'],r['1']],[i,i],color='#cccccc',lw=2,zorder=1)
ax.scatter(p['1'],y,color='#257de0',s=60,zorder=2,label='평일',edgecolor='white',linewidth=1.5)
ax.scatter(p['2'],y,color='#f47230',s=60,zorder=2,label='토요일',edgecolor='white',linewidth=1.5)
for i,(l,r) in enumerate(p.iterrows()): ax.text(r['1']+2,i,f"-{int(r['1']-r['2'])}분",va='center',fontsize=8.5,color='#666666')
ax.set_yticks(list(y)); ax.set_yticklabels([l.replace('0','',1) if l.startswith('0') else l for l in p.index])
tk=range(23*60,25*60+31,30); ax.set_xticks(list(tk)); ax.set_xticklabels([f"{(t//60)%24:02d}:{t%60:02d}" for t in tk])
ax.set_xlabel('역별 막차 시각의 중앙값 (호선 내 모든 역·방향)'); ax.legend(frameon=False,loc='lower right',fontsize=9); ax.grid(axis='y',visible=False)
ax.set_title('토요일 지하철 막차는 평일보다 약 50분 이르다 (1~9호선, 서울교통공사 구간)',loc='left',fontsize=11.5,fontweight='bold')
fig.text(0.01,0.01,'출처: 서울교통공사_지하철 호선별 첫차와 막차 정보(서울 열린데이터광장, 2026-12-04 내려받음) · 요일코드 1=평일, 2=토요일',fontsize=7,color='#666666')
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig('/home/user/mypage/hackathon/data_analysis/charts/subway_01_last_train.png',dpi=200)
