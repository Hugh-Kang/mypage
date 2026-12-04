import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='NanumGothic'; plt.rcParams['axes.unicode_minus']=False
ix=pd.read_csv('data_analysis/derived/foreigner_vs_korean_hourly_index.csv',encoding='utf-8-sig',index_col=0)
order=list(range(12,24))+[0,1,2,3]; ix=ix.loc[order]; x=range(len(order))
fig,ax=plt.subplots(1,2,figsize=(13,5.2),dpi=150)
a=ax[0]
for c,col,lw in [('외국인 전체','#f47230',2.6),('내국인(10월)','#257de0',2.6),('중국 외','#6a4ce2',1.2),('중국인','#00b894',1.2)]:
    a.plot(x,ix[c],color=col,lw=lw,label=c)
a.set_xticks(list(x)); a.set_xticklabels([f'{h}' for h in order]); a.set_xlabel('시각')
a.axvspan(order.index(22)-0.5,len(order)-0.5,color='#eee',zorder=0)
a.annotate('22시: 외국인 0.42\n내국인 0.20',xy=(order.index(22),0.42),xytext=(order.index(16),0.18),arrowprops=dict(arrowstyle='->',color='#555'),fontsize=9)
a.set_title('외국인은 내국인보다 늦게까지 밖에 있다. 다만 21시부터 급감한다\n(새벽 4시 대비 밖에 나와 있는 인원, 낮 13~16시=1.0)',fontsize=11,loc='left')
a.legend(frameon=False,fontsize=9); a.spines[['top','right']].set_visible(False)
h=pd.read_csv('data_analysis/derived/foreigner_dong_hourly_202607.csv',encoding='utf-8-sig').set_index('nm')
h.columns=[int(c) if c.isdigit() else c for c in h.columns]
b=ax[1]
for k,col in [('중구 명동','#f47230'),('마포구 서교동','#257de0'),('용산구 이태원1동','#6a4ce2'),('성동구 성수2가3동','#00b894')]:
    r=h.loc[k]; e=(pd.Series([r[t] for t in order])-r[4]).clip(lower=0); b.plot(x,e.values,color=col,lw=2,label=k.split()[1])
b.set_xticks(list(x)); b.set_xticklabels([f'{t}' for t in order]); b.set_xlabel('시각')
b.set_title('외국인이 밤에 머무는 곳은 소수 동에 몰려 있다\n(22~01시 초과 인원의 51%가 상위 5개 동, 내국인은 22%)',fontsize=11,loc='left')
b.legend(frameon=False,fontsize=9); b.spines[['top','right']].set_visible(False); b.set_ylabel('새벽 4시 대비 초과 인원(명)')
fig.text(0.01,0.01,'출처: 서울 열린데이터광장 OA-14993 단기체류 외국인 생활인구(2026.7), OA-23016 내국인 생활인구(2026.10, 공휴일 제외). 새벽 4시 인원을 숙소·거주 기준선으로 본 추정',fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('data_analysis/charts/problem_02_foreigner_night_curve.png'); print('ok')
