# Run & Dine: 골목 연결 핵심 기능 근거. 망원·합정 권역(역 1km 안 골목상권 17곳)
# 1) 상권별 호프 점포·21~24시 매출 분포(뒤풀이를 골목 여러 가게로 나눌 수 있나)
# 2) 업종별 21~24시 매출 절대액(호프 밖으로 쿠폰 사용처를 넓히면 대상 매출이 얼마나 커지나)
# 3) 호프 요일·분기·연령 구조(목요일 7979, 평일 빈 요일, 성수기, 2030 비중)
# 4) 호프 프랜차이즈 비율·폐업률(비프랜차이즈 골목 가게 지표의 기준선)
# OA-15572 추정매출-상권 2025, OA-15577 점포-상권 2025, 상권 좌표 EPSG:5181
# 실행: hackathon/ 에서 `SALES_CSV=... STORE_CSV=... python3 scripts/an_runhub_alley_spread.py`
#   SALES_CSV: OA-15572 '서울시 상권분석서비스(추정매출-상권)_2025년.csv'(cp949)
#   STORE_CSV: OA-15577 '서울시 상권분석서비스(점포-상권)_2025년.csv'(cp949)
#   둘 다 data.seoul.go.kr 파일 내려받기(zip). 원자료는 저장소에 넣지 않는다.
import os, sys
import pandas as pd, numpy as np
from pyproj import Transformer
SALES, STORE = os.environ.get('SALES_CSV'), os.environ.get('STORE_CSV')
if not (SALES and STORE):
    sys.exit('SALES_CSV, STORE_CSV 환경변수로 원자료 경로를 지정한다')
sa = pd.read_csv(SALES, encoding='cp949', dtype={'상권_코드': str})
sn = pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv', encoding='utf-8-sig', dtype={'상권_코드': str})
st = pd.read_csv(STORE, encoding='cp949', dtype={'trdar_cd': str})
tf = Transformer.from_crs(4326, 5181, always_xy=True)
codes = set()
from station_coords import station_coords
STC = station_coords()  # 공식 좌표(서울시 역사마스터 정보, 기준 B)
for lat, lon in [STC['망원'], STC['합정']]:
    x, y = tf.transform(lon, lat)
    codes |= set(sn[(np.hypot(sn.XCNTS_VALU - x, sn.YDNTS_VALU - y) < 1000) & (sn.상권_구분_코드_명 == '골목상권')].상권_코드)
HOF = '호프-간이주점'
d = sa[sa.상권_코드.isin(codes)]
s = st[st.trdar_cd.isin(codes)]
nq = s.stdr_yyqu_cd.nunique()
print(f'상권 {len(codes)}곳, 매출 분기 {sorted(d.기준_년분기_코드.unique())}, 점포 분기 {sorted(s.stdr_yyqu_cd.unique())}\n')

# 1) 상권별 호프 분포
h = d[d.서비스_업종_코드_명 == HOF].groupby(['상권_코드', '상권_코드_명'])['시간대_21~24_매출_금액'].sum() / 1e8
hs = s[s.svc_induty_cd_nm == HOF].groupby('trdar_cd').stor_co.sum() / nq
t = h.reset_index().rename(columns={'시간대_21~24_매출_금액': '호프21_24억'})
t['호프점포'] = t.상권_코드.map(hs).fillna(0).round(1)
t = t.sort_values('호프21_24억', ascending=False)
t['누적비중%'] = (t.호프21_24억.cumsum() / t.호프21_24억.sum() * 100).round(1)
print('[1] 상권별 호프 21~24시 연매출(억)·점포 수(분기 평균)')
print(t.round(2).to_string(index=False))
print(f'호프 매출이 있는 상권 {len(t)}곳, 호프 3곳 이상 상권 {(t.호프점포 >= 3).sum()}곳, 5곳 이상 {(t.호프점포 >= 5).sum()}곳')
print(f'상위 3개 상권 21~24시 매출 비중 {t.호프21_24억.head(3).sum() / t.호프21_24억.sum() * 100:.1f}%\n')

# 2) 업종별 21~24시 매출 절대액
g = d.groupby('서비스_업종_코드_명')[['당월_매출_금액', '시간대_21~24_매출_금액']].sum() / 1e8
g['21_24비중%'] = g['시간대_21~24_매출_금액'] / g.당월_매출_금액 * 100
g = g.sort_values('시간대_21~24_매출_금액', ascending=False)
print('[2] 업종별 21~24시 연매출(억), 상위 8개')
print(g.head(8).round(1).to_string())
food = ['한식음식점', '중식음식점', '일식음식점', '양식음식점', '분식전문점', '치킨전문점', '호프-간이주점']
f = g.loc[g.index.isin(food), '시간대_21~24_매출_금액']
print(f'외식 7업종 21~24시 합계 {f.sum():.1f}억, 이 중 호프 {f[HOF]:.1f}억({f[HOF] / f.sum() * 100:.1f}%)\n')

# 3) 호프 요일·분기·연령
hd = d[d.서비스_업종_코드_명 == HOF]
days = ['월요일', '화요일', '수요일', '목요일', '금요일', '토요일', '일요일']
ds = hd[[f'{x}_매출_금액' for x in days]].sum()
print('[3a] 호프 요일별 매출 비중(%)')
print((ds / ds.sum() * 100).round(1).rename(lambda c: c[:3]).to_string())
qs = hd.groupby('기준_년분기_코드')['시간대_21~24_매출_금액'].sum() / 1e8
print('[3b] 호프 분기별 21~24시 매출(억)'); print(qs.round(2).to_string())
print(f'최대/최소 분기 비 {qs.max() / qs.min():.2f}')
ages = ['10', '20', '30', '40', '50', '60_이상']
ag = hd[[f'연령대_{a}_매출_금액' for a in ages]].sum()
print(f'[3c] 호프 20~30대 매출 비중 {(ag.iloc[1] + ag.iloc[2]) / ag.sum() * 100:.1f}%\n')

# 4) 호프 프랜차이즈 비율·폐업
hs4 = s[s.svc_induty_cd_nm == HOF]
print(f'[4] 호프 점포 평균 {hs4.stor_co.sum() / nq:.0f}곳, 프랜차이즈 {hs4.frc_stor_co.sum() / nq:.1f}곳'
      f'({hs4.frc_stor_co.sum() / hs4.stor_co.sum() * 100:.1f}%), 분기 폐업 점포 합계 {hs4.clsbiz_stor_co.sum():.0f}곳'
      f'(연간, 분기 평균 점포 대비 {hs4.clsbiz_stor_co.sum() / (hs4.stor_co.sum() / nq) * 100:.1f}%)')

# 5) 호프 점포당 21~24시 매출, 결제 1건당 금액(건수는 결제 건, 사람 수가 아님)
hk = hd[['당월_매출_금액', '당월_매출_건수', '시간대_21~24_매출_금액', '시간대_건수~24_매출_건수']].sum()
print(f"[5] 호프 결제 1건당 금액: 하루 전체 {hk.당월_매출_금액 / hk.당월_매출_건수:,.0f}원, "
      f"21~24시 {hk['시간대_21~24_매출_금액'] / hk['시간대_건수~24_매출_건수']:,.0f}원")
print(f"    호프 점포 1곳당 21~24시 연매출 {t.호프21_24억.sum() * 1e8 / (hs4.stor_co.sum() / nq) / 1e4:,.0f}만 원")

# 6) 상권별 비프랜차이즈 호프 점포 수(골목 분산 후보: 한 상권에 독립 호프 몇 곳)
nf = (hs4.groupby('trdar_cd').stor_co.sum() - hs4.groupby('trdar_cd').frc_stor_co.sum()) / nq
nm = d.drop_duplicates('상권_코드').set_index('상권_코드').상권_코드_명
o = nf.clip(lower=0).rename('비프랜차이즈호프').round(1).to_frame()  # 일부 분기 프랜차이즈>점포 이상값은 0으로
o['상권명'] = o.index.map(nm)
o = o.sort_values('비프랜차이즈호프', ascending=False)
print('[6] 상권별 비프랜차이즈 호프 점포(분기 평균)')
print(o.to_string())
print(f'비프랜차이즈 호프 3곳 이상 상권 {(o.비프랜차이즈호프 >= 3).sum()}곳')

# 저장: 상권별 호프 21~24시 매출·점포·비프랜차이즈 점포
out = t.merge(o[['비프랜차이즈호프']], left_on='상권_코드', right_index=True, how='outer')
out['상권_코드_명'] = out.상권_코드_명.fillna(out.상권_코드.map(nm))
out.to_csv('data_analysis/derived/runhub_alley_spread.csv', index=False, encoding='utf-8-sig')
