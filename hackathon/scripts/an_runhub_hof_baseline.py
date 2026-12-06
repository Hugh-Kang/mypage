# Run & Dine: 망원·합정 권역(역 1km 안 골목상권) 호프-간이주점 기준선
# OA-15572 추정매출(2025 4개 분기), OA-15577 점포(2025 분기 평균). 건당 결제액 = 매출액 / 매출 건수(1인 객단가 아님)
import pandas as pd, numpy as np, glob
from pyproj import Transformer
import os, sys
SALES, STORE = os.environ.get('SALES_CSV'), os.environ.get('STORE_CSV')
if not (SALES and STORE):
    sys.exit('SALES_CSV, STORE_CSV 환경변수로 원자료 경로를 지정한다(OA-15572·OA-15577 2025년 CSV, cp949)')
from station_coords import station_coords
STC = station_coords()  # 공식 좌표(서울시 역사마스터 정보, 기준 B)
sa = pd.read_csv(SALES, encoding='cp949', dtype={'상권_코드': str})
sn = pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv', encoding='utf-8-sig', dtype={'상권_코드': str})
st = pd.read_csv(STORE, encoding='cp949', dtype={'trdar_cd': str})
tf = Transformer.from_crs(4326, 5181, always_xy=True)
codes = set()
for lat, lon in [STC['망원'], STC['합정']]:
    x, y = tf.transform(lon, lat)
    codes |= set(sn[(np.hypot(sn.XCNTS_VALU - x, sn.YDNTS_VALU - y) < 1000) & (sn.상권_구분_코드_명 == '골목상권')].상권_코드)
d = sa[sa.상권_코드.isin(codes) & (sa.서비스_업종_코드_명 == '호프-간이주점')]
q = d.기준_년분기_코드.nunique()
tot, cnt = d.당월_매출_금액.sum(), d.당월_매출_건수.sum()
n21, c21 = d['시간대_21~24_매출_금액'].sum(), d['시간대_건수~24_매출_건수'].sum()
wk = d.주중_매출_금액.sum()
s = st[st.trdar_cd.isin(codes) & (st.svc_induty_cd_nm == '호프-간이주점')]
stores = s.stor_co.sum() / s.stdr_yyqu_cd.nunique()
print(f'상권 {len(codes)}곳, 분기 {q}개, 호프 점포 평균 {stores:.0f}곳')
print(f'연매출 {tot/1e8:.1f}억, 21~24시 {n21/1e8:.1f}억 ({n21/tot*100:.1f}%), 주중 비중 {wk/tot*100:.1f}%')
print(f'건당 결제액 전체 {tot/cnt:,.0f}원, 21~24시 {n21/c21:,.0f}원')
print(f'점포당 21~24시 연매출 {n21/stores/1e4:,.0f}만원, 분기 평균 {n21/q/1e8:.2f}억')
