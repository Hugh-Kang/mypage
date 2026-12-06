# Run & Dine: 짐 거점(저녁에 한가한 업종) vs 뒤풀이(21시 이후 매출 큰 업종) 확인
# OA-15572 상권분석서비스(추정매출-상권) 2025, 망원·합정 권역과 자양 1km 안 골목상권, 서울 골목상권 전체
import pandas as pd, numpy as np
from pyproj import Transformer
import os, sys
SALES = os.environ.get('SALES_CSV')
if not SALES:
    sys.exit('SALES_CSV 환경변수로 OA-15572 2025년 CSV 경로를 지정한다')
from station_coords import station_coords
STC = station_coords()  # 공식 좌표(기준 B)
sa = pd.read_csv(SALES, encoding='cp949', dtype={'상권_코드': str})
sn = pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv', encoding='utf-8-sig', dtype={'상권_코드': str})
tf = Transformer.from_crs(4326, 5181, always_xy=True)
def near(pts, r=1000):
    s = set()
    for lat, lon in pts:
        x, y = tf.transform(lon, lat)
        s |= set(sn[(np.hypot(sn.XCNTS_VALU - x, sn.YDNTS_VALU - y) < r) & (sn.상권_구분_코드_명 == '골목상권')].상권_코드)
    return s
AREA = {'망원·합정 권역': near([STC['망원'], STC['합정']]),
        '자양(뚝섬)': near([STC['자양']]),
        '서울 골목상권 전체': set(sa[sa.상권_구분_코드_명 == '골목상권'].상권_코드)}
IND = ['커피-음료', '제과점', '호프-간이주점', '한식음식점', '치킨전문점', '양식음식점']
H = {'17~21': ('시간대_17~21_매출_금액', 4), '21~24': ('시간대_21~24_매출_금액', 3)}
rows = []
for a, codes in AREA.items():
    d = sa[sa.상권_코드.isin(codes) & sa.서비스_업종_코드_명.isin(IND)]
    g = d.groupby('서비스_업종_코드_명')[['당월_매출_금액'] + [c for c, _ in H.values()]].sum()
    for ind, r in g.iterrows():
        rows.append(dict(권역=a, 업종=ind, 매출_17_21비중=round(r[H['17~21'][0]] / r.당월_매출_금액 * 100, 1),
                         매출_21_24비중=round(r[H['21~24'][0]] / r.당월_매출_금액 * 100, 1),
                         연매출_억=round(r.당월_매출_금액 / 1e8, 1)))
out = pd.DataFrame(rows)
print(out.to_string(index=False))
out.to_csv('data_analysis/derived/runhub_industry_hours.csv', index=False, encoding='utf-8-sig')
