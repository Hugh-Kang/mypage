# 공연 당일 밤 자정 이후(다음 날 0~1시)에 외국인이 늘어난 동: 숙소 지역 이동 근거 재점검
# 주의: OA-14993의 '0시'는 그 날짜의 00:00~00:59. 공연 당일 밤의 자정 이후는 '다음 날짜의 0시'다.
import pandas as pd, glob, numpy as np
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False).iloc[:,:6]
fr.columns=['d','h','cd','tot','cn','ncn']
for c in ['tot','cn','ncn']: fr[c]=pd.to_numeric(fr[c],errors='coerce').fillna(0)
fr['h']=fr.h.astype(int)
ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str)
fr['nm']=fr.cd.map(dict(zip(ad.ADMI_CD,ad.SGG_NM+' '+ad.ADMI_NM)))
p=fr.pivot_table(index=['nm','d'],columns='h',values='tot')
ex=pd.read_csv('data_analysis/derived/foreigner_dong_daily_night_202607.csv',encoding='utf-8-sig',dtype={'d':str})
o=ex[ex.nm=='송파구 오륜동'].set_index('d')
nxt=lambda d:(pd.Timestamp(d)+pd.Timedelta(days=1)).strftime('%Y%m%d')
days=sorted(o.index)
gig=[d for d in days if o.loc[d,'jump']>=700 and nxt(d) in days]
quiet=[d for d in days if o.loc[d,'jump']<300 and nxt(d) in days]
print('공연 밤',gig,'\n평소 밤',len(quiet))
# 오륜동 공연 밤 21~23시 → 다음날 0,1,2시
w=p.loc['송파구 오륜동']
def night(nmdf,d): return [nmdf.loc[d,21],nmdf.loc[d,22],nmdf.loc[d,23],nmdf.loc[nxt(d),0],nmdf.loc[nxt(d),1],nmdf.loc[nxt(d),2]]
q=np.median([night(w,d) for d in quiet],axis=0)
print('\n오륜동 (평소 밤 중앙값 대비) 21,22,23시 | 다음날 0,1,2시')
for d in gig: print(' ',d,' '.join(f"{v:+.0f}" for v in np.array(night(w,d))-q))
# 모든 동: 공연 밤 다음날 0시 인원 - 평소 밤 다음날 0시 중앙값 (요일 효과 줄이려 금·토 평소 밤만 비교군)
dow=lambda d:pd.Timestamp(d).dayofweek
rows=[]
for nm in p.index.get_level_values(0).unique():
    x=p.loc[nm]
    if not all(nxt(d) in x.index for d in gig): continue
    g=np.array([x.loc[nxt(d),0] for d in gig]); 
    qq=np.array([x.loc[nxt(d),0] for d in quiet])
    b=np.median([x.loc[nxt(d),4] for d in quiet])   # 새벽4시(숙소 근사)
    rows.append((nm,(g-np.median(qq)).mean(),np.median(qq),b,(g-np.median(qq)>0).mean()))
r=pd.DataFrame(rows,columns=['nm','공연밤_자정후_증가','평소_자정후','평소_새벽4시','증가한_밤_비율']).sort_values('공연밤_자정후_증가',ascending=False)
print('\n공연 밤 자정 이후(다음날 0시) 외국인 증가 상위 15개 동 (평소 밤 대비. 7월 금·토는 모두 공연일이라 평일 밤과 비교)')
print(r.head(15).round(0).to_string(index=False))
print('\n하위 5'); print(r.tail(5).round(0).to_string(index=False))
top=r.head(30); print('\n상위 30개 동 증가분과 새벽4시 인원의 상관',round(np.corrcoef(r.공연밤_자정후_증가,r.평소_새벽4시)[0,1],2))
print('증가분 합(양수) 중 상위 10개 동 비중',round(r.head(10).공연밤_자정후_증가.sum()/r[r.공연밤_자정후_증가>0].공연밤_자정후_증가.sum(),2))
r.to_csv('data_analysis/derived/foreigner_after_concert_midnight.csv',index=False,encoding='utf-8-sig')
