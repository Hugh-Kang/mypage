# Run & Dine: 러닝 코스 접근 역별 "골목상권 확장 초기 장소" 후보 지표
# 저녁 17~20시 하차·보관함(OA-12921, OA-22490: locker_vs_evening_alight.csv), 1km 안 골목상권 외식 점포·프랜차이즈 비율(OA-15577),
# 골목상권 21~24시 매출 비중(OA-15572 기반 sales_trdar_night_2025.csv). 역 좌표는 서울시 역사마스터 정보(OA-21232, 기준 B, scripts/station_coords.py).
# 실행: hackathon/ 에서 `SALES_CSV=... STORE_CSV=... python3 scripts/an_runhub_candidates.py` (SALES_CSV는 쓰지 않지만 다른 스크립트와 같게 받는다)
import pandas as pd, glob, numpy as np
from pyproj import Transformer
import os, sys
SALES, STORE = os.environ.get('SALES_CSV'), os.environ.get('STORE_CSV')
if not (SALES and STORE):
    sys.exit('SALES_CSV, STORE_CSV 환경변수로 원자료 경로를 지정한다(OA-15572·OA-15577 2025년 CSV, cp949)')
from station_coords import station_coords
STC = station_coords()  # 공식 좌표(서울시 역사마스터 정보, 기준 B)
C = {  # 역: (위도, 경도, 러닝 코스, 검증 상권명). 좌표는 공식 좌표
    '여의나루': (*STC['여의나루'], '한강 여의도', '여의도역(여의도)'),
    '망원': (*STC['망원'], '한강 망원', '망원역'),
    '합정': (*STC['합정'], '한강 양화·합정', '합정역'),
    '당산': (*STC['당산'], '한강 양화·당산', '당산역'),
    '자양': (*STC['자양'], '한강 뚝섬', '뚝섬유원지역 1번'),
    '서울숲': (*STC['서울숲'], '서울숲·중랑천', '서울숲역'),
    '잠원': (*STC['잠원'], '한강 잠원', '잠원역'),
    '이촌': (*STC['이촌'], '한강 이촌', '이촌종합시장'),
    '광나루': (*STC['광나루'], '한강 광나루', '광나루역 1번'),
    '경복궁': (*STC['경복궁'], '경복궁·청계천(고궁런)', '서촌(경복궁역)'),
    '매봉': (*STC['매봉'], '양재천', '매봉역'),
    '신림': (*STC['신림'], '도림천', '신림역(신림)'),
}
FOOD = ['호프-간이주점', '한식음식점', '분식전문점', '치킨전문점', '양식음식점', '일식음식점', '중식음식점']
sn = pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv', encoding='utf-8-sig', dtype={'상권_코드': str})
st = pd.read_csv(STORE, encoding='cp949', dtype={'trdar_cd': str})
q = st.stdr_yyqu_cd.nunique()
f = st[st.svc_induty_cd_nm.isin(FOOD)].groupby('trdar_cd')[['stor_co', 'frc_stor_co']].sum() / q
d = sn.merge(f, left_on='상권_코드', right_index=True, how='left')
lk = pd.read_csv('data_analysis/derived/locker_vs_evening_alight.csv', encoding='utf-8-sig').set_index('역')
tf = Transformer.from_crs(4326, 5181, always_xy=True)
rows = []
for name, (lat, lon, course, chk) in C.items():
    x, y = tf.transform(lon, lat)
    dist = np.hypot(d.XCNTS_VALU - x, d.YDNTS_VALU - y)
    g = d[(dist < 1000) & (d.상권_구분_코드_명 == '골목상권')]
    c = d[d.상권_코드_명 == chk]
    rows.append(dict(역=name, 코스=course,
                     저녁하차_17_20=round(lk.loc[name, '저녁하차_일평균']) if name in lk.index else np.nan,
                     보관함칸=int(lk.loc[name, '칸']) if name in lk.index else np.nan,
                     대형칸=int(lk.loc[name, '대형']) if name in lk.index else np.nan,
                     골목상권수_1km=len(g), 골목_외식점포=round(g.stor_co.sum()),
                     골목_프랜차이즈비율=round(g.frc_stor_co.sum() / g.stor_co.sum() * 100, 1) if g.stor_co.sum() else np.nan,
                     골목_21_24매출비중=round(g['시간대_21~24_매출_금액'].sum() / g['당월_매출_금액'].sum() * 100, 1) if len(g) else np.nan,
                     검증거리m=round(float(np.hypot(c.XCNTS_VALU - x, c.YDNTS_VALU - y).min())) if len(c) else np.nan))
out = pd.DataFrame(rows).sort_values('골목_외식점포', ascending=False)
print(out.to_string(index=False))
g = d[d.상권_구분_코드_명 == '골목상권']
print(f"\n서울 골목상권 전체: 외식 프랜차이즈 비율 {g.frc_stor_co.sum()/g.stor_co.sum()*100:.1f}%, 21~24시 매출 비중 {g['시간대_21~24_매출_금액'].sum()/g['당월_매출_금액'].sum()*100:.1f}%")
out.to_csv('data_analysis/derived/runhub_candidates.csv', index=False, encoding='utf-8-sig')
