# 7-2 예시 술집 프랜차이즈의 서울 영업 매장 수(서울 열린데이터광장 '서울시 일반음식점 인허가 정보')
# 영업상태 '영업/정상'인 일반음식점 중 사업장명에 브랜드명이 들어간 곳을 센다(상호 기준이라 가맹점·직영점 구분은 없다)
# 망원·합정: 역 좌표에서 1km 안(인허가 좌표는 EPSG:5174, an_s6_business_verify.py와 같은 역 좌표)
# 사용: python3 scripts/an_s6_franchise_seoul.py <일반음식점 인허가 CSV>
import sys
import numpy as np
import pandas as pd
from pyproj import Transformer

df = pd.read_csv(sys.argv[1], encoding='cp949', encoding_errors='replace', dtype=str, usecols=['영업상태명', '사업장명', '업태구분명', '지번주소', '도로명주소', '좌표정보(X)', '좌표정보(Y)', '데이터갱신일자'])
print('전체 행', len(df), '최신 갱신일', df.데이터갱신일자.max())
live = df[df.영업상태명.str.strip() == '영업/정상'].copy()
live['name'] = live.사업장명.str.replace(' ', '', regex=False)
live['x'] = pd.to_numeric(live['좌표정보(X)'].str.strip(), errors='coerce')
live['y'] = pd.to_numeric(live['좌표정보(Y)'].str.strip(), errors='coerce')
tf = Transformer.from_crs(4326, 5174, always_xy=True)
ST = {'망원': (37.5560, 126.9101), '합정': (37.5495, 126.9139)}
near = np.zeros(len(live), bool)
for lat, lon in ST.values():
    x, y = tf.transform(lon, lat)
    near |= (np.hypot(live.x - x, live.y - y) < 1000).to_numpy()
live['mh'] = near
print('영업 중 일반음식점', len(live), '/ 망원·합정역 1km 안', int(live.mh.sum()))

BR = {'투다리': ['투다리'], '역전할머니맥주': ['역전할머니맥주'], '한신포차(더본코리아)': ['한신포차'], '백스비어(더본코리아)': ['백스비어']}
for b, keys in BR.items():
    m = live.name.str.contains('|'.join(keys), regex=True)
    s = live[m].copy()
    s['addr'] = s.지번주소.fillna(s.도로명주소).str.split().str[:4].str.join(' ')
    s = s.drop_duplicates('addr')  # 같은 자리에 두 번 신고된 매장(예: 층 표기만 다름)은 한 곳으로
    gu = s.지번주소.fillna(s.도로명주소).str.split().str[1].value_counts()
    print(f"{b}: 서울 영업 {len(s)}곳(상호 일치 {m.sum()}건), 망원·합정역 1km 안 {int(s.mh.sum())}곳 / 업태 {s.업태구분명.value_counts().head(3).to_dict()} / 상위 구 {gu.head(3).to_dict()}")
    for n in s[s.mh].사업장명.head(10):
        print('   ', n)
