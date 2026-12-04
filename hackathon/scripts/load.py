import pandas as pd, glob, os
D='/tmp/claude-0/s/973707864860/scratchpad/data'
cols=['YMD','TT','CD','SPOP']+[f'M{a}' for a in ['00','10','15','20','25','30','35','40','45','50','55','60','65','70']]+[f'F{a}' for a in ['00','10','15','20','25','30','35','40','45','50','55','60','65','70']]
fr=[]
for f in sorted(glob.glob(D+'/csv/*.csv')):
    l2=open(f,encoding='latin1').readlines()[1]
    sep=';' if ';' in l2 else ','
    d=pd.read_csv(f,sep=sep,header=None,skiprows=1,names=cols,dtype=str,encoding='latin1')
    fr.append(d)
df=pd.concat(fr)
for c in cols[3:]: df[c]=pd.to_numeric(df[c].str.strip().str.replace('"',''),errors='coerce')
for c in ['YMD','TT','CD']: df[c]=df[c].str.replace('"','').str.strip()
print('bad rows',df.TT.isna().sum(), df[df.TT.isna()].YMD.unique()[:5]); df=df[df.TT.notna()].copy(); df['TT']=df['TT'].astype(int)
df['date']=pd.to_datetime(df['YMD'])
df['dow']=df.date.dt.dayofweek
df['youth']=df[[f'{s}{a}' for s in 'MF' for a in ['20','25','30','35']]].sum(axis=1)
code=pd.read_csv(D+'/dongcode/SEOUL_ADMI/ADMI_202610.csv',dtype=str,encoding='utf-8-sig')
code=code[['SGG_NM','ADMI_NM','ADMI_CD']].rename(columns={'ADMI_CD':'CD'})
df=df.merge(code,on='CD',how='left')
df['name']=df.SGG_NM+' '+df.ADMI_NM
df.to_pickle('/tmp/claude-0/s/973707864860/scratchpad/work/pop202610.pkl')
print(df.shape, df.CD.nunique(), df.name.isna().sum(), df.YMD.nunique())
print(df.groupby('YMD').size().describe())
print(df[df.name.isna()].CD.unique()[:10])
print(df.SPOP.isna().sum(), df.groupby(['YMD','TT']).SPOP.sum().describe())
