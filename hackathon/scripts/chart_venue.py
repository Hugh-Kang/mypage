import pandas as pd, glob, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='NanumGothic'; plt.rcParams['axes.unicode_minus']=False
ex=pd.read_csv('data_analysis/derived/foreigner_dong_daily_night_202607.csv',encoding='utf-8-sig',dtype={'d':str})
o=ex[ex.nm=='송파구 오륜동'].sort_values('d')
gig={'03':'DAY6','04':'DAY6','05':'DAY6','10':'TWICE','11':'TWICE','12':'TWICE','17':'BOYNEXTDOOR','18':'BOYNEXTDOOR','19':'BOYNEXTDOOR','25':'Stray Kids','26':'Stray Kids','29':'Stray Kids'}
col={'DAY6':'#6a4ce2','TWICE':'#f47230','BOYNEXTDOOR':'#00b894','Stray Kids':'#257de0'}
fig,ax=plt.subplots(1,2,figsize=(13.5,5.2),dpi=150,gridspec_kw={'width_ratios':[1.5,1]})
a=ax[0]; days=[d[6:] for d in o.d]
a.bar(range(len(o)),o.ex.clip(lower=0),color=[col.get(gig.get(d),'#c9d1da') for d in days])
a.set_xticks(range(len(o))); a.set_xticklabels([str(int(d)) for d in days],fontsize=8); a.set_xlabel('2026년 7월 (일)')
for k,c in col.items(): a.bar(0,0,color=c,label=k)
a.bar(0,0,color='#c9d1da',label='공연 정보 없음'); a.legend(frameon=False,fontsize=8.5)
a.set_title('KSPO돔 공연일에 오륜동 밤(21~23시) 외국인이 급증한다\n(새벽 4시 대비 초과 인원, 일별)',fontsize=11,loc='left'); a.spines[['top','right']].set_visible(False)
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False).iloc[:,:6]
fr.columns=['d','h','cd','tot','cn','ncn']; fr['tot']=pd.to_numeric(fr.tot,errors='coerce'); fr['h']=fr.h.astype(int)
quiet=o[o.jump<300].d.tolist(); hrs=list(range(14,24))+[0,1]
b=ax[1]
for cd,lab,c in [('11710561','오륜동(KSPO돔)','#f47230'),('11710562','방이2동(인접)','#257de0')]:
    pass
ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str); m=dict(zip(ad.SGG_NM+' '+ad.ADMI_NM,ad.ADMI_CD))
for n,lab,c in [('송파구 오륜동','오륜동(KSPO돔)','#f47230'),('송파구 방이2동','방이2동(인접)','#257de0'),('송파구 방이1동','방이1동','#6a4ce2')]:
    p=fr[fr.cd==m[n]].pivot_table(index='h',columns='d',values='tot'); dlt=p['20260710']-p[quiet].median(axis=1)
    b.plot(range(len(hrs)),[dlt[h] for h in hrs],color=c,lw=2.2,label=lab)
b.set_xticks(range(len(hrs))); b.set_xticklabels(hrs); b.set_xlabel('시각 (7/10 트와이스 공연일)')
b.axhline(0,color='#999',lw=0.8); b.legend(frameon=False,fontsize=9); b.spines[['top','right']].set_visible(False)
b.set_title('공연 뒤 관객은 주변에 남지 않고 자정 전 흩어진다\n(평소일 대비 외국인 증감, 명)',fontsize=11,loc='left')
fig.text(0.01,0.01,'출처: 서울 열린데이터광장 OA-14993 단기체류 외국인 생활인구(2026.7, 서울시·KT) 자체 분석. 공연 일정: 문체부·NOL·언론 보도(7/24 금요일은 공연 정보 미확인)',fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('data_analysis/charts/encore_01_kspo_concert_days.png'); print('ok')
