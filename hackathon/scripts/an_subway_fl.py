import pandas as pd
s=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/subway/firstlast.csv',encoding='cp949',dtype=str)
s.columns=['line','updn','dow','code','ext','stn','first','f_from_cd','f_to_cd','f_from','f_to','last','l_from_cd','l_to_cd','l_from','l_to']
print(s.shape, s.line.unique(), s.dow.value_counts().to_dict(), s.updn.value_counts().to_dict(), s.stn.nunique())
def tomin(x):
    try: return int(x[:2])*60+int(x[2:4])
    except: return None
s['last_m']=s['last'].map(tomin); s['first_m']=s['first'].map(tomin)
w=s[s.dow=='1'].copy()
print(w.last_m.describe())
st=w.groupby('stn').agg(last_min=('last_m','min'),last_max=('last_m','max'),lines=('line',lambda x:','.join(sorted(set(x)))),n=('last_m','size'))
fmt=lambda m: f"{int(m//60)%24:02d}:{int(m%60):02d}"
st['막차_가장이른']=st.last_min.map(fmt); st['막차_가장늦은']=st.last_max.map(fmt)
st.to_csv('/home/user/mypage/hackathon/data_analysis/derived/subway_last_train_by_station_weekday.csv',encoding='utf-8-sig')
print('평일 역별 가장 이른 막차 분포(시)', (st.last_min//60).value_counts().sort_index().to_dict())
for n in ['시청','광화문','종각','을지로입구','을지로3가','명동','여의도','가산디지털단지','홍대입구','이태원','성수','서울역','동대문역사문화공원','잠실']:
    if n in st.index: print(n, st.loc[n,['lines','막차_가장이른','막차_가장늦은']].tolist())
# direction detail for 광화문/시청
print(w[w.stn.isin(['광화문','시청','종각'])][['line','updn','stn','last','l_to']].sort_values(['stn','last']).to_string(index=False))
# 토/일 vs 평일
for d in ['1','2','3']: print(d, fmt(s[s.dow==d].last_m.median()))
