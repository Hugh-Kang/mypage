import pandas as pd, glob
rows=[]
for f in glob.glob('/tmp/claude-0/s/973707864860/scratchpad/data/noise/n7/*/*.xlsx'):
    for k,v in pd.read_excel(f,header=None,sheet_name=None).items():
        site=k.split('(')[0]; d=v.iloc[6:,1:28].copy(); d.columns=['date']+[f'h{i}' for i in range(1,25)]+['day','night']
        d=d[pd.to_datetime(d.date,errors='coerce').notna()]; d['site']=site; rows.append(d)
n=pd.concat(rows); 
for c in n.columns[1:-1]: n[c]=pd.to_numeric(n[c],errors='coerce')
n['date']=pd.to_datetime(n.date); n['dow']=n.date.dt.dayofweek
print(n.shape, n.date.min(), n.date.max())
s=n.groupby('site').agg(day=('day','mean'),night=('night','mean'),days=('night','count'),over60=('night',lambda x:(x>60).mean()),over65=('night',lambda x:(x>65).mean()))
print(s.round(2))
fs=n[n.dow.isin([4,5])].groupby('site').night.mean(); wk=n[n.dow<=3].groupby('site').night.mean(); print('금토 밤 - 평일 밤', (fs-wk).round(2).to_dict())
h=n.groupby('site')[[f'h{i}' for i in [21,22,23,24,1,2,3]]].mean().round(1); print(h)
s.round(3).to_csv('/home/user/mypage/hackathon/data_analysis/derived/noise_2026H1_summary.csv',encoding='utf-8-sig')
