# 공연일 vs 비공연일: 오륜동·인접동 외국인 시간대 흐름 (OA-14993, 2026-07)
import pandas as pd, glob
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False).iloc[:,:6]
fr.columns=['d','h','cd','tot','cn','ncn']
for c in ['tot','cn','ncn']: fr[c]=pd.to_numeric(fr[c],errors='coerce').fillna(0)
fr['h']=fr.h.astype(int)
ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str)
nm=dict(zip(ad.ADMI_CD,ad.SGG_NM+' '+ad.ADMI_NM)); fr['nm']=fr.cd.map(nm)
ex=pd.read_csv('data_analysis/derived/foreigner_dong_daily_night_202607.csv',encoding='utf-8-sig',dtype={'d':str})
o=ex[ex.nm=='송파구 오륜동'].sort_values('d')
print('오륜동 날짜별 21~23시 외국인(새벽4시 대비 초과):')
print(' '.join(f"{r.d[6:]}{r.dow[0:2]}:{r.ex:.0f}" for r in o.itertuples()))
quiet=o[o.jump<300].d.tolist()
print('\n평소일(급증 300명 미만)',len(quiet),'일')
hrs=list(range(14,24))+[0,1,2]
for n in ['송파구 오륜동','송파구 방이2동','송파구 방이1동','송파구 잠실6동','송파구 잠실2동']:
    x=fr[fr.nm==n]
    p=x.pivot_table(index='h',columns='d',values='tot')
    r10=p['20260710']; rq=p[quiet].median(axis=1)
    print(f'\n{n}  7/10(트와이스 첫날) vs 평소일 중앙값, 차이')
    print('  '+' '.join(f"{h}시:{r10[h]-rq[h]:+.0f}" for h in hrs))
# 국적: 7/10 오륜동 21~23시 중국/비중국
x=fr[(fr.nm=='송파구 오륜동')&(fr.h.isin([21,22,23]))].groupby('d')[['cn','ncn']].mean()
q=x.loc[quiet].median()
for d in ['20260710','20260711','20260712','20260717','20260725','20260729']:
    print(d, '중국인 %+.0f'%(x.loc[d,'cn']-q.cn),'중국외 %+.0f'%(x.loc[d,'ncn']-q.ncn))
