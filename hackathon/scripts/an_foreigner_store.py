# 단기체류 외국인 생활인구(OA-14993, 2026-07) + 점포 개폐업(OA-15577, 2025) 분석
import pandas as pd, glob, sys
S='/tmp/claude-0/s/973707864860/scratchpad/'
fr=pd.read_csv(glob.glob(S+'dl/fr/*.csv')[0],encoding='utf-8-sig',dtype=str,index_col=False)
fr=fr.iloc[:,:6]; fr.columns=['d','h','cd','tot','cn','ncn']
for c in ['tot','cn','ncn']: fr[c]=pd.to_numeric(fr[c],errors='coerce').fillna(0)
ad=pd.read_csv(S+'data/dongcode/SEOUL_ADMI/ADMI_202607.csv',encoding='utf-8-sig',dtype=str)
ad['nm']=ad.SGG_NM+' '+ad.ADMI_NM; nm=dict(zip(ad.ADMI_CD,ad.nm))
fr['h']=fr.h.astype(int)
g=fr.groupby(['cd','h'])[['tot','ncn']].mean().unstack('h')
day=g['tot'][[13,14,15,16]].mean(1); n21=g['tot'][[21,22,23]].mean(1); n00=g['tot'][[0,1,2]].mean(1); m04=g['tot'][4]
out=pd.DataFrame({'행정동':[nm.get(c,c) for c in g.index],'낮13_16':day,'밤21_23':n21,'심야00_02':n00,'새벽04':m04})
out['밤_외출인원']=out['밤21_23']-out['새벽04']   # 숙소 기준선 대비 밖에 나와 있는 인원(추정)
out['낮_외출인원']=out['낮13_16']-out['새벽04']
out['밤/낮_외출비']=(out['밤_외출인원']/out['낮_외출인원']).round(2)
out=out.round(0); out['밤/낮_외출비']=(out['밤_외출인원']/out['낮_외출인원']).round(2)
seoul_h=fr.groupby('h').tot.sum()/fr.d.nunique()
print('서울 전체 단기체류 외국인 시간대 평균(명):'); print((seoul_h/1).round(0).to_string())
print('\n낮(13~16시) 상위 15개 동'); print(out.sort_values('낮_외출인원',ascending=False).head(15).to_string(index=False))
big=out[out['낮_외출인원']>1500]
print('\n낮 외출 1500명 이상 동:',len(big),' 밤/낮 외출비 중앙값',big['밤/낮_외출비'].median())
print(big.sort_values('밤/낮_외출비')[['행정동','낮_외출인원','밤_외출인원','밤/낮_외출비']].to_string(index=False))
out.to_csv('data_analysis/derived/foreigner_dong_202607.csv',index=False,encoding='utf-8-sig')
# 점포
st=pd.read_csv(glob.glob(S+'dl/st/*.csv')[0],encoding='cp949')
st=st[st.stdr_yyqu_cd.astype(str).str.startswith('2025')]
k=st.groupby('svc_induty_cd_nm')[['stor_co','opbiz_stor_co','clsbiz_stor_co']].sum()
q=st.stdr_yyqu_cd.nunique(); k['stor_avg']=k.stor_co/q
k['폐업률(연,%)']=(k.clsbiz_stor_co/k.stor_avg*100).round(1); k['개업률(연,%)']=(k.opbiz_stor_co/k.stor_avg*100).round(1)
k['순증']=k.opbiz_stor_co-k.clsbiz_stor_co
F=['호프-간이주점','한식음식점','커피-음료','분식전문점','치킨전문점','양식음식점','일식음식점','중식음식점','제과점','노래방','편의점','패스트푸드점','미용실','일반의류']
print('\n2025 업종별 점포 개폐업(서울 상권 합계, 분기 평균 점포수 기준 연간률)')
print(k.loc[[f for f in F if f in k.index],['stor_avg','opbiz_stor_co','clsbiz_stor_co','개업률(연,%)','폐업률(연,%)','순증']].round(0).to_string())
# 상권별 야간 매출비중 vs 음식/주점 폐업률
food=['호프-간이주점','한식음식점','분식전문점','치킨전문점','양식음식점','일식음식점','중식음식점']
t=st[st.svc_induty_cd_nm.isin(food)].groupby(['trdar_cd','trdar_cd_nm','trdar_se_cd_nm'])[['stor_co','opbiz_stor_co','clsbiz_stor_co']].sum().reset_index()
t['stor_avg']=t.stor_co/q; t=t[t.stor_avg>=30]
t['폐업률']=t.clsbiz_stor_co/t.stor_avg*100; t['순증']=t.opbiz_stor_co-t.clsbiz_stor_co
sn=pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv',encoding='utf-8-sig')
m=t.merge(sn[['상권_코드','night_share']],left_on='trdar_cd',right_on='상권_코드')
m['야간비중구간']=pd.qcut(m.night_share,4,labels=['Q1(낮음)','Q2','Q3','Q4(높음)'])
print('\n음식·주점 30개 이상 상권',len(m),'곳: 야간(21~06) 매출비중 사분위별 연 폐업률·순증')
print(m.groupby('야간비중구간',observed=True).agg(상권수=('trdar_cd','size'),야간비중=('night_share','median'),폐업률=('폐업률','median'),순감상권비율=('순증',lambda x:(x<0).mean())).round(3).to_string())
print('상관 r(야간비중, 폐업률)=',round(m.night_share.corr(m['폐업률']),3))
print('\n폐업 순감 큰 상권 TOP12'); print(m.sort_values('순증').head(12)[['trdar_cd_nm','trdar_se_cd_nm','stor_avg','opbiz_stor_co','clsbiz_stor_co','폐업률','night_share']].round(2).to_string(index=False))
m.to_csv('data_analysis/derived/trdar_food_closure_2025.csv',index=False,encoding='utf-8-sig')
