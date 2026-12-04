import pandas as pd
b=pd.read_csv('/tmp/claude-0/s/973707864860/scratchpad/data/bus/bus.csv',encoding='cp949',dtype={'사용년월':str,'노선번호':str,'표준버스정류장ID':str,'버스정류장ARS번호':str})
print(b['사용년월'].unique(), b.shape, b.columns[-3:].tolist())
typ=b.columns[-3]; print(b[b.columns[-2]].value_counts().to_dict())
on=lambda h: [c for c in b.columns if c.startswith(f'{h:02d}시승차' if h==0 else f'{h}시승차')][0]
b['late']=b[[on(h) for h in [0,1,2,3]]].sum(axis=1); b['h23']=b[on(23)]
b['tot']=b[[on(h) for h in range(24)]].sum(axis=1)
b['N']=b['노선번호'].str.startswith('N')
print('N버스 노선수', b[b.N]['노선번호'].nunique(), '00~04시 승차 중 N버스 비중', round(b[b.N].late.sum()/b.late.sum(),3))
print('서울버스 00~04시 승차 일평균', round(b.late.sum()/31), '23시', round(b.h23.sum()/31))
r=b[b.N].groupby(['노선번호','노선명']).late.sum().sort_values(ascending=False)/31; print(r.head(10).round(0))
s=b.groupby(['버스정류장ARS번호','역명']).agg(late=('late','sum'),h23=('h23','sum'),tot=('tot','sum'),nN=('N','sum')).reset_index()
s['late_d']=s.late/31; s['h23_d']=s.h23/31
print(s.sort_values('late',ascending=False).head(15)[['역명','late_d','h23_d','nN']].round(0).to_string())
s.round(2).to_csv('/home/user/mypage/hackathon/data_analysis/derived/bus_stop_late_202610.csv',index=False,encoding='utf-8-sig')
r.round(1).to_csv('/home/user/mypage/hackathon/data_analysis/derived/bus_N_routes_late_202610.csv',encoding='utf-8-sig')
for k in ['광화문','시청','세종문화회관','을지로','명동','여의도','가산']:
    q=s[s['역명'].str.contains(k)].sort_values('late',ascending=False).head(3)
    print(k, q[['역명','late_d','h23_d']].round(0).values.tolist())
