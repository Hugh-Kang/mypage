import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='NanumGothic'; plt.rcParams['axes.unicode_minus']=False
f=pd.read_csv('data_analysis/derived/foreigner_dong_202607.csv',encoding='utf-8-sig')
f=f.sort_values('낮_외출인원',ascending=False).head(8).iloc[::-1]
fig,ax=plt.subplots(1,2,figsize=(13,5.2),dpi=150)
y=range(len(f)); a=ax[0]
a.barh([i+0.2 for i in y],f['낮_외출인원'],0.4,color='#257de0',label='낮 13~16시')
a.barh([i-0.2 for i in y],f['밤_외출인원'].clip(lower=0),0.4,color='#f47230',label='밤 21~23시')
a.set_yticks(list(y)); a.set_yticklabels(f['행정동'])
for i,(d,n) in enumerate(zip(f['낮_외출인원'],f['밤_외출인원'])): a.text(max(n,0)+60,i-0.2,f'{n/d:.0%}',va='center',fontsize=9,color='#f47230')
a.set_title('외국인이 낮에 몰리는 동, 밤 21~23시에는 얼마나 남나\n(새벽 4시 대비 초과 인원. 소공동 숙박객은 밤에 옆 명동으로 이동함, 2026년 7월)',fontsize=11,loc='left')
a.legend(frameon=False,loc='lower right'); a.spines[['top','right']].set_visible(False); a.set_xlabel('명(일평균)')
k=pd.DataFrame({'업종':['호프·간이주점','커피·음료','일식','편의점','분식','패스트푸드','한식','양식','중식','제과점'],
 '순증':[-1084,-665,-608,-344,-299,-253,-243,-187,-149,5]}).iloc[::-1]
b=ax[1]; b.barh(k['업종'],k['순증'],color=['#f47230' if v==-1084 else ('#b9c4d0' if v<0 else '#00b894') for v in k['순증']])
for i,v in enumerate(k['순증']): b.text(v-25 if v<0 else v+20,i,f'{v:+,}',va='center',ha='right' if v<0 else 'left',fontsize=9)
b.axvline(0,color='#333',lw=0.8); b.set_xlim(-1300,150)
b.set_title('밤 장사의 대표 업종이 가장 많이 줄었다\n(2025년 서울 상권 개업 - 폐업 점포 수)',fontsize=11,loc='left'); b.spines[['top','right']].set_visible(False)
fig.text(0.01,0.01,'출처: 서울 열린데이터광장 OA-14993 행정동 단위 생활인구(단기체류 외국인), OA-15577 상권분석서비스(점포-상권)',fontsize=8,color='#666')
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('data_analysis/charts/problem_01_foreigner_night_store.png'); print('ok')
