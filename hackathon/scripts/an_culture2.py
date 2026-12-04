import pandas as pd, re, numpy as np
c=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/culture/culture.bin',encoding='cp949',encoding_errors='replace')
c.columns=['분류','자치구','행사명','날짜','장소','기관명','이용대상','이용요금','문의','출연자','프로그램','기타','홈페이지','이미지','신청일','시민기관','시작일','종료일','테마','경도','위도','유무료','상세URL','행사시간']
c['시작일']=pd.to_datetime(c['시작일'],errors='coerce'); c['종료일']=pd.to_datetime(c['종료일'],errors='coerce')
for k in ['경도','위도']: c[k]=pd.to_numeric(c[k],errors='coerce')
print('좌표', c[['경도','위도']].describe().loc[['count','min','max']].round(3).to_dict())
sw=(c['경도']<60)&(c['위도']>100); print('위경도 뒤바뀜', sw.sum()); c.loc[sw,['경도','위도']]=c.loc[sw,['위도','경도']].values
TIME=re.compile(r'(오전|오후|저녁|밤|낮|새벽)?\s*(\d{1,2})\s*(?::|시)\s*(\d{2}|반)?')
def parse(s):
    s=str(s).replace('：',':').replace('～','~').replace('？','~')
    hs=[]
    for m in TIME.finditer(s):
        ap,h,mi=m.group(1),int(m.group(2)),m.group(3)
        if h>24: continue
        if ap in ('오후','저녁','밤') and h<12: h+=12
        mm=30 if mi=='반' else (int(mi) if mi and mi.isdigit() else 0)
        if mm>=60: continue
        hs.append(h+mm/60)
    if not hs: return (np.nan,np.nan)
    st=hs[0]; en=hs[1] if len(hs)>1 and hs[1]>st else np.nan
    return (st,en)
p=c['행사시간'].apply(parse); c['st']=[a for a,b in p]; c['en']=[b for a,b in p]
print('시작시각 파싱률', c.st.notna().mean().round(3), '종료시각', c.en.notna().mean().round(3))
c['night_start']=c.st>=18; c['night_end']=c.en>=21
r=c[c['종료일']>='2025-01-01']
print('2025~ 행사', len(r), '18시 이후 시작', r.night_start.mean().round(3), '21시 이후 종료(종료시각 있는 것 중)', r[r.en.notna()].night_end.mean().round(3))
# 2025 단일 날짜 이벤트 기준 월별/요일
print(r[r.night_start].groupby('분류').size().sort_values(ascending=False).head(10).to_dict())
print(r[r.night_start].groupby('자치구').size().sort_values(ascending=False).head(10).to_dict())
print(r.groupby('유무료').size().to_dict())
# 야간 행사 대형 장소
print(r[r.night_start].groupby('장소').size().sort_values(ascending=False).head(15).to_dict())
c.to_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/culture.pkl')
# active on a date sample: 2026-12-18 / 19
for d in ['2026-12-18','2026-12-19']:
    a=c[(c['시작일']<=d)&(c['종료일']>=d)]
    print(d,'진행중', len(a), '18시 이후 시작', int(a.night_start.sum()), '축제', a['분류'].str.contains('축제').sum())
