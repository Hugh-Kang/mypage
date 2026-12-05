# S6(7장 사업화) 검토용 재계산: 시장 규모(전체·유효·시범)와 매출 시나리오 식을 한 번에 다시 확인한다
# 원자료: 서울 열린데이터광장 상권분석서비스 추정매출-상권 2025(OA-15572), 점포-상권 2025(OA-15577)
# 상권 좌표: data_analysis/derived/sales_trdar_night_2025.csv (영역-상권 OA-15560에서 뽑은 중심점, EPSG:5181)
# 방법은 an_runhub_market.py, an_runhub_hof_baseline.py와 같다(골목상권, 역 1km 안 중심점, 호프-간이주점, 점포는 4개 분기 평균)
# 사용: python3 scripts/an_s6_business_verify.py <추정매출 CSV> <점포 CSV>
import sys
import numpy as np
import pandas as pd
from pyproj import Transformer

sales_csv, store_csv = sys.argv[1], sys.argv[2]
sa = pd.read_csv(sales_csv, encoding='cp949', dtype={'상권_코드': str})
st = pd.read_csv(store_csv, encoding='cp949', dtype={'trdar_cd': str})
sn = pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv', encoding='utf-8-sig', dtype={'상권_코드': str})
tf = Transformer.from_crs(4326, 5181, always_xy=True)
ST = {'여의나루': (37.5271, 126.9326), '망원': (37.5560, 126.9101), '합정': (37.5495, 126.9139), '당산': (37.5349, 126.9025),
      '자양': (37.5315, 127.0667), '서울숲': (37.5444, 127.0446), '잠원': (37.5129, 127.0112), '이촌': (37.5222, 126.9741),
      '광나루': (37.5453, 127.1035), '경복궁': (37.5759, 126.9735), '매봉': (37.4869, 127.0467), '신림': (37.4842, 126.9297)}
gol = sn[sn.상권_구분_코드_명 == '골목상권']


def near(names):
    out = set()
    for n in names:
        lat, lon = ST[n]
        x, y = tf.transform(lon, lat)
        out |= set(gol[np.hypot(gol.XCNTS_VALU - x, gol.YDNTS_VALU - y) < 1000].상권_코드)
    return out


HOF = '호프-간이주점'


def stat(codes, name):
    d = sa[sa.상권_코드.isin(codes) & (sa.서비스_업종_코드_명 == HOF)]
    s = st[st.trdar_cd.isin(codes) & (st.svc_induty_cd_nm == HOF)]
    q = s.stdr_yyqu_cd.nunique()
    stores = s.stor_co.sum() / q
    frc = s.frc_stor_co.sum() / q
    tot = d.당월_매출_금액.sum()
    n21 = d['시간대_21~24_매출_금액'].sum()
    wk = d.주중_매출_금액.sum()
    print(f"[{name}] 상권 {len(codes)}곳 (호프 매출 있는 상권 {d.상권_코드.nunique()}곳), 분기 {d.기준_년분기_코드.nunique()}개")
    print(f"  호프 점포(분기 평균) {stores:,.1f}곳, 그중 프랜차이즈 {frc:,.1f}곳({frc / stores * 100:.1f}%)")
    print(f"  연매출 {tot / 1e8:,.1f}억, 21~24시 {n21 / 1e8:,.1f}억 ({n21 / tot * 100:.1f}%), 주중 비중 {wk / tot * 100:.1f}%")
    print(f"  점포당 21~24시 연매출 {n21 / stores / 1e4:,.0f}만 원")
    return stores, n21


all_st, all_21 = stat(set(gol.상권_코드), '서울 골목상권 전체')
hub_st, hub_21 = stat(near(ST.keys()), '러닝 거점 12개 역 1km 안 골목상권')
mh_st, mh_21 = stat(near(['망원', '합정']), '망원·합정 1km 안 골목상권')

# 매출 시나리오(기획안 7-1 가정을 그대로 넣어 식 확인)
shops = round(384 * 0.10)          # 유효 시장 384곳의 10%
bookings = shops * 5 * 40          # 가게당 주 5건 × 40주
fee = bookings * 5000              # 플랫폼 몫 5,000원
alley = bookings * 0.5 * 4 * 20000 # 쿠폰 사용 50% × 4명 × 1인 2만 원
print(f"\n[매출 시나리오] 가게 {shops}곳 → 연 {bookings:,}건, 플랫폼 이용료 {fee / 1e4:,.0f}만 원, 가게 보관 몫 {fee / 1e4:,.0f}만 원")
print(f"  골목 매출 증가 {alley / 1e8:.2f}억 원 = 유효 시장 21~24시 매출의 {alley / hub_21 * 100:.1f}%")
print(f"  가게 1곳당 연 {bookings / shops:.0f}건 → 보관 몫 {bookings / shops * 5000 / 1e4:.0f}만 원 + 뒤풀이 매출 {bookings / shops * 0.5 * 4 * 20000 / 1e4:,.0f}만 원")
# 확장: 서울 골목 호프 전체의 10%로 넓힐 때(가게 수 비례 가정)
shops_all = round(all_st * 0.10)
print(f"  서울 골목 호프 10%({shops_all}곳)로 넓히면 이용료 {shops_all * 5 * 40 * 5000 / 1e8:.1f}억 원(가게 수 비례)")
