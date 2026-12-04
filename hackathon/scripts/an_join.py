import pandas as pd
W='/tmp/claude-0/s/973707864860/scratchpad/work/'
g=pd.read_pickle(W+'sales_trdar.pkl'); s_tot=g['당월_매출_금액'].sum()
print('17~06 비중(서울)', (g.night.sum()+g['시간대_17~21_매출_금액'].sum())/s_tot)
dg=g.groupby(['ADSTRD_CD']).agg(total=('당월_매출_금액','sum'),night=('night','sum'),eve=('시간대_17~21_매출_금액','sum'),n=('상권_코드','count')).reset_index()
dg['ns']=dg.night/dg.total; dg['es']=(dg.night+dg.eve)/dg.total
code=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/dongcode/SEOUL_ADMI/ADMI_202610.csv',dtype=str,encoding='utf-8-sig')
code['name']=code.SGG_NM+' '+code.ADMI_NM
dg=dg.merge(code[['ADMI_CD','name']],left_on='ADSTRD_CD',right_on='ADMI_CD',how='left')
print('unmatched',dg.name.isna().sum())
t=pd.read_pickle(W+'pop_metrics.pkl').reset_index().rename(columns={'index':'name'})
j=dg.merge(t,on='name',how='inner'); print('joined',len(j))
j.to_pickle(W+'join_dong.pkl')
cols=['name','n','total','ns','es','ex19','retain_wk','inflow_fs22','youth_fs22']
pd.set_option('display.width',220)
for n in ['영등포구 여의동','중구 명동','중구 소공동','금천구 가산동','강남구 역삼1동','종로구 종로1.2.3.4가동','마포구 서교동','중구 을지로동','용산구 이태원1동','성동구 성수2가3동']:
    print(j[j.name==n][cols].round(3).to_string(header=False,index=False))
print(j[['ns','retain_wk']].corr().round(2)); 
j2=j[j.ex19>15000]; print('ex19>1.5만 동', len(j2), j2[['ns','retain_wk']].corr().round(2).iloc[0,1])
print(j2.sort_values('retain_wk')[cols].head(12).round(3).to_string())
