import pandas as pd
D='/tmp/claude-0/s/973707864860/scratchpad/data/trash/'
t=pd.read_excel(D+'t6.xlsx',header=4); t.columns=['no','gu','loc','detail','type','kind']; t=t[t.gu.notna()&(t.gu!='자치구명')]
print(len(t), t.type.value_counts().head(8).to_dict(), t.kind.value_counts().head(5).to_dict())
y=pd.read_excel(D+'t5.xlsx'); y=y.set_index('자치구')
print('연도별 합계', y.loc['합계'].to_dict())
g=t.groupby('gu').size().rename('bins')
pop=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/pop_metrics.pkl').reset_index()
pop['gu']=pop['name'].str.split().str[0]
pg=pop.groupby('gu').agg(fs22=('fs22','sum'),ex22=('ex22_fs','sum'))
m=pg.join(g); m['bins_per_10k_night']=m.bins/(m.fs22/1e4)
m['외부유입_fs22']=m.ex22
m=m.sort_values('bins_per_10k_night')
pd.set_option('display.width',200); print(m.round(2).to_string())
m.round(3).to_csv('/home/user/mypage/hackathon/data_analysis/derived/trash_bins_by_gu.csv',encoding='utf-8-sig')
for k in ['광화문','세종대로','을지로','명동','무교','다동','북창','여의','가산','홍대','와우산','이태원']:
    print(k, t[t['loc'].astype(str).str.contains(k)|t['detail'].astype(str).str.contains(k)].shape[0])
