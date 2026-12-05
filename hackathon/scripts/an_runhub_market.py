# Run & Dine 시장 규모(점포·매출 기준): 서울 골목상권 전체 vs 러닝 거점 12개 역 1km 안 골목상권의 호프-간이주점
# OA-15572 추정매출 2025(4개 분기 합), OA-15577 점포 2025(분기 평균), 역 좌표는 서울시 역사마스터 정보(기준 B, scripts/station_coords.py)
# 실행: hackathon/ 에서 `SALES_CSV=... STORE_CSV=... python3 scripts/an_runhub_market.py`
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
ST = STC
gol = sn[sn.상권_구분_코드_명 == '골목상권']
hub = set()
for lat, lon in ST.values():
    x, y = tf.transform(lon, lat)
    hub |= set(gol[np.hypot(gol.XCNTS_VALU - x, gol.YDNTS_VALU - y) < 1000].상권_코드)
def stat(codes, name):
    d = sa[sa.상권_코드.isin(codes) & (sa.서비스_업종_코드_명 == '호프-간이주점')]
    s = st[st.trdar_cd.isin(codes) & (st.svc_induty_cd_nm == '호프-간이주점')]
    n = s.stor_co.sum() / s.stdr_yyqu_cd.nunique()
    print(f"{name}: 상권 {len(codes)}곳, 호프 {n:,.0f}곳, 연매출 {d.당월_매출_금액.sum()/1e8:,.0f}억, 21~24시 {d['시간대_21~24_매출_금액'].sum()/1e8:,.0f}억, 주중 21~24시 {d['주중_매출_금액'].sum()/d.당월_매출_금액.sum()*d['시간대_21~24_매출_금액'].sum()/1e8:,.0f}억(추정)")
stat(set(gol.상권_코드), '서울 골목상권 전체')
stat(hub, '러닝 거점 12개 역 1km 골목상권')
