import pandas as pd, numpy as np
df=pd.read_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/pop202610.pkl')
hol={'20261003','20261005','20261009'}
df['grp']=np.where(df.YMD.isin(hol),'hol',np.where(df.dow.isin([4,5]),'frisat',np.where(df.dow<=3,'wkday','sun')))
p=df.groupby(['name','grp','TT'])[['SPOP','youth']].mean().reset_index()
def piv(g,col='SPOP'): return p[p.grp==g].pivot(index='name',columns='TT',values=col)
W=piv('wkday'); F=piv('frisat'); FY=piv('frisat','youth'); WY=piv('wkday','youth')
base=W[4]  # resident proxy at 04시 on weekdays
t=pd.DataFrame({'base04':base,
 'wk19':W[19],'wk22':W[22],'fs22':F[22],'fs00':F[0],
 'inflow_wk22':W[22]/base,'inflow_fs22':F[22]/base,
 'fs_uplift22':F[22]/W[22]-1,
 'youth_fs22':FY[22]/F[22],'youth_wk19':WY[19]/W[19]})
t['ex19']=t.wk19-t.base04; t['ex22']=t.wk22-t.base04
t['retain_wk']=t.ex22/t.ex19
t['ex22_fs']=t.fs22-t.base04
t.to_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/pop_metrics.pkl')
pd.set_option('display.width',200); pd.set_option('display.max_columns',20)
f=lambda x: x.round(2)
print('== 금·토 22시 유입지수 상위 (22시/평일04시)'); print(f(t.sort_values('inflow_fs22',ascending=False).head(15)[['base04','fs22','inflow_fs22','fs_uplift22','youth_fs22']]))
print('== 평일 19시 초과유입 상위 + 22시까지 남는 비율'); print(f(t.sort_values('ex19',ascending=False).head(20)[['ex19','ex22','retain_wk','youth_wk19','fs_uplift22']]))
print('== 금토 22시 청년비중 상위 (fs22>=20000)'); print(f(t[t.fs22>=20000].sort_values('youth_fs22',ascending=False).head(12)[['fs22','youth_fs22','inflow_fs22']]))
cand=['성동구 성수1가2동','성동구 성수2가3동','중구 을지로동','종로구 종로1·2·3·4가동','마포구 서교동','용산구 이태원1동','강남구 역삼1동','영등포구 여의동','중구 명동','광진구 화양동','중구 광희동','종로구 혜화동']
print([c for c in cand if c not in t.index])
print(f(t.loc[[c for c in cand if c in t.index],['base04','ex19','retain_wk','inflow_fs22','fs_uplift22','youth_fs22']]))
