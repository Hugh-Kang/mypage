# Run & Dine: 러닝 모임 역에서 거리별(역세권 vs 도보 골목) 외식 점포의 프랜차이즈 비율과 상권 유형
# 데이터: OA-15577 상권분석서비스(점포-상권) 2025 분기별, OA-15572 기반 상권 좌표(sales_trdar_night_2025.csv: EPSG:5181 중심점)
# 역 좌표: 지도 기준 근사값(WGS84). 같은 이름의 발달상권 중심점과의 거리로 검증 출력
import pandas as pd, glob, numpy as np
from pyproj import Transformer
S = '/tmp/claude-0/s/973707864860/scratchpad/'
ST = {  # 역: (위도, 경도, 검증용 상권명)
    '여의나루': (37.5271, 126.9326, '여의도역(여의도)'),
    '망원': (37.5560, 126.9101, '망원역'),
    '자양(뚝섬유원지)': (37.5315, 127.0667, '뚝섬유원지역 1번'),
    '합정': (37.5495, 126.9139, '합정역'),
    '강남': (37.4979, 127.0276, '강남역'),
    '신림': (37.4842, 126.9297, '신림역(신림)'),
}
FOOD = ['호프-간이주점', '한식음식점', '분식전문점', '치킨전문점', '양식음식점', '일식음식점', '중식음식점']
sn = pd.read_csv('data_analysis/derived/sales_trdar_night_2025.csv', encoding='utf-8-sig', dtype={'상권_코드': str})
st = pd.read_csv(glob.glob(S + 'dl/st/*.csv')[0], encoding='cp949', dtype={'trdar_cd': str})
q = st.stdr_yyqu_cd.nunique()
f = st[st.svc_induty_cd_nm.isin(FOOD)].groupby('trdar_cd')[['stor_co', 'frc_stor_co']].sum() / q
d = sn.merge(f, left_on='상권_코드', right_index=True, how='left')
tf = Transformer.from_crs(4326, 5181, always_xy=True)
rows = []
for name, (lat, lon, chk) in ST.items():
    x, y = tf.transform(lon, lat)
    dist = np.hypot(d.XCNTS_VALU - x, d.YDNTS_VALU - y)
    c = d[d.상권_코드_명 == chk]
    cd = float(np.hypot(c.XCNTS_VALU - x, c.YDNTS_VALU - y).min()) if len(c) else np.nan
    for lab, lo, hi in [('역세권 0~400m', 0, 400), ('도보권 400~1,000m', 400, 1000)]:
        r = d[(dist >= lo) & (dist < hi)]
        g = r[r.상권_구분_코드_명 == '골목상권']
        rows.append(dict(역=name, 거리=lab, 상권수=len(r), 골목상권수=len(g), 발달상권수=int((r.상권_구분_코드_명 == '발달상권').sum()),
                         외식점포=round(r.stor_co.sum()), 프랜차이즈=round(r.frc_stor_co.sum()),
                         프랜차이즈비율=round(r.frc_stor_co.sum() / r.stor_co.sum() * 100, 1) if r.stor_co.sum() else np.nan,
                         골목상권_프랜차이즈비율=round(g.frc_stor_co.sum() / g.stor_co.sum() * 100, 1) if g.stor_co.sum() else np.nan,
                         검증상권거리m=round(cd)))
out = pd.DataFrame(rows)
print(out.to_string(index=False))
allf = f.frc_stor_co.sum() / f.stor_co.sum() * 100
gm = d[d.상권_구분_코드_명 == '골목상권']; bm = d[d.상권_구분_코드_명 == '발달상권']
print(f'\n서울 전체 외식 7업종 프랜차이즈 비율 {allf:.1f}% / 골목상권 {gm.frc_stor_co.sum()/gm.stor_co.sum()*100:.1f}% / 발달상권 {bm.frc_stor_co.sum()/bm.stor_co.sum()*100:.1f}%')
out.to_csv('data_analysis/derived/station_franchise_ring.csv', index=False, encoding='utf-8-sig')
