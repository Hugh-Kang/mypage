import pandas as pd, re, numpy as np
n=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/night/nightspot.csv',encoding='cp949',encoding_errors='replace')
print(n.shape); print(n.columns.tolist())
n.columns=['NUM','분류','장소명','주소','위도','경도','전화','URL','운영시간','유무료','요금','소개','지하철','버스','주차','등록일','수정일'][:n.shape[1]]
print(n['분류'].value_counts().to_dict()); print(n['유무료'].value_counts().to_dict())
print(n['운영시간'].dropna().sample(15,random_state=2).tolist())
n['gu']=n['주소'].astype(str).str.extract(r'(\S+구)')[0]; print(n.gu.value_counts().head(10).to_dict())
for k in ['위도','경도']: n[k]=pd.to_numeric(n[k],errors='coerce')
print(n[['위도','경도']].describe().loc[['count','min','max']])
def close(s):
    s=str(s); hs=[int(h) for h in re.findall(r'(\d{1,2}):\d{2}',s)]
    return max(hs) if hs else np.nan
n['close_h']=n['운영시간'].map(close)
print('운영종료 시각 분포', n.close_h.value_counts().sort_index().to_dict())
print('24시간/상시', n['운영시간'].astype(str).str.contains('24시간|상시|연중').sum())
n.to_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/night.pkl')
print(n['등록일'].min(), n['수정일'].max())
