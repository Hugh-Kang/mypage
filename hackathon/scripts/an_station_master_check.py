# Run & Dine: 공식 역 좌표(서울시 역사마스터 정보)로 망원·합정 권역 기준선을 다시 계산한다
# 기존 분석(an_runhub_*.py)은 지도에서 잡은 근사 좌표를 썼다. 공식 좌표로 바꿔도 결과가 같은지 확인한다.
# 입력
#   data_analysis/derived/station_master_runhub12.csv : 서울시 역사마스터 정보(열린데이터광장 시트) 중 러닝 거점 12개 역
#   data_analysis/derived/sales_trdar_night_2025.csv  : 상권 중심 좌표(EPSG:5181, 영역-상권 결합 결과)
#   SALES_CSV : '서울시 상권분석서비스(추정매출-상권)_2025년.csv'(cp949)
#   STORE_CSV : '서울시 상권분석서비스(점포-상권)_2025년.csv'(cp949)
# 실행: hackathon/ 에서 `SALES_CSV=... STORE_CSV=... python3 scripts/an_station_master_check.py`
# 2026-12-05 결과: 근사 좌표 / 공식 좌표 모두 골목상권 17곳, 호프 148곳, 21~24시 65.3억 원 (좌표 차이 9~11m)
import os, sys
import pandas as pd, numpy as np
from pyproj import Transformer
SALES, STORE = os.environ.get('SALES_CSV'), os.environ.get('STORE_CSV')
if not (SALES and STORE):
    sys.exit('SALES_CSV, STORE_CSV 환경변수로 원자료 경로를 지정한다')
sa = pd.read_csv(SALES, encoding='cp949', dtype={'상권_코드': str})
st = pd.read_csv(STORE, encoding='cp949', dtype={'trdar_cd': str})
sn = pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv', encoding='utf-8-sig', dtype={'상권_코드': str})
sm = pd.read_csv('data_analysis/derived/station_master_runhub12.csv', encoding='utf-8-sig')
tf = Transformer.from_crs(4326, 5181, always_xy=True)
gol = sn[sn.상권_구분_코드_명 == '골목상권']

def area(pts):
    codes = set()
    for lat, lon in pts:
        x, y = tf.transform(lon, lat)
        codes |= set(gol[np.hypot(gol.XCNTS_VALU - x, gol.YDNTS_VALU - y) < 1000].상권_코드)
    h = sa[sa.상권_코드.isin(codes) & (sa.서비스_업종_코드_명 == '호프-간이주점')]
    s = st[st.trdar_cd.isin(codes) & (st.svc_induty_cd_nm == '호프-간이주점')]
    return len(codes), round(s.stor_co.sum() / s.stdr_yyqu_cd.nunique()), round(h['시간대_21~24_매출_금액'].sum() / 1e8, 1)

approx = [(37.5560, 126.9101), (37.5495, 126.9139)]  # an_runhub_*.py의 근사 좌표
off = sm[(sm.역 == '망원') | ((sm.역 == '합정') & (sm.호선 == '6호선'))]
official = list(zip(off.위도, off.경도))
for name, pts in [('근사 좌표', approx), ('공식 좌표(역사마스터)', official)]:
    n, stores, won = area(pts)
    print(f'{name}: 골목상권 {n}곳, 호프 {stores}곳, 호프 21~24시 {won}억 원')
