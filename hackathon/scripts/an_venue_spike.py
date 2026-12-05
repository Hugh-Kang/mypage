# 공연장 동네의 날짜별 외국인 야간(21~23시) 급증일 탐지 (OA-14993, 2026-07)
import pandas as pd, glob
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False).iloc[:,:6]
fr.columns=['d','h','cd','tot','cn','ncn']
for c in ['tot','cn','ncn']: fr[c]=pd.to_numeric(fr[c],errors='coerce').fillna(0)
fr['h']=fr.h.astype(int)
ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str)
nm=dict(zip(ad.ADMI_CD,ad.SGG_NM+' '+ad.ADMI_NM)); fr['nm']=fr.cd.map(nm)
night=fr[fr.h.isin([21,22,23])].groupby(['nm','d']).tot.mean()
base=fr[fr.h==4].groupby(['nm','d']).tot.mean()
ex=(night-base).rename('ex').reset_index()
st=ex.groupby('nm').ex.agg(['median','std']).reset_index()
ex=ex.merge(st,on='nm'); ex['jump']=ex.ex-ex['median']
ex['dow']=pd.to_datetime(ex.d).dt.day_name().str[:3]
tg=[n for n in ex.nm.unique() if any(k in n for k in ['오륜','고척','잠실','방이','장충','광장동','구의','한남','석촌','삼전'])]
print('대상 동:',sorted(tg))
for n in ['송파구 오륜동','구로구 고척1동','구로구 고척2동','송파구 잠실2동','송파구 잠실6동','송파구 방이1동','송파구 방이2동','중구 장충동','광진구 광장동']:
    x=ex[ex.nm==n].sort_values('d')
    if x.empty: continue
    top=x.sort_values('jump',ascending=False).head(6)
    print(f'\n{n}: 21~23시 외국인 초과 중앙값 {x["median"].iloc[0]:.0f}명')
    print('  급증일 TOP6:',', '.join(f"{r.d[4:6]}/{r.d[6:]}({r.dow}) +{r.jump:.0f}" for r in top.itertuples()))
ex.to_csv('data_analysis/derived/foreigner_dong_daily_night_202607.csv',index=False,encoding='utf-8-sig')
