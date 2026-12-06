# 러닝 거점 12개 역 공식 좌표(서울시 역사마스터 정보, 열린데이터광장 시트) 불러오기
# 기준 B: 승하차·보관함(서울교통공사 1~8호선)과 같은 호선의 좌표 1개를 쓴다. 서울숲은 분당선뿐이라 분당선.
# 역사마스터는 옛 역명 '뚝섬유원지'를 쓰므로 승하차 2025 역명 '자양'으로 바꿔 붙인다.
import pathlib
import pandas as pd

LINE = {'합정': '2호선', '당산': '2호선', '이촌': '4호선', '신림': '2호선'}
CSV = pathlib.Path(__file__).resolve().parent.parent / 'data_analysis/derived/station_master_runhub12.csv'

def station_coords():
    """{역: (위도, 경도)} 12개 역"""
    sm = pd.read_csv(CSV, encoding='utf-8-sig')
    sm['역'] = sm.역.replace({'뚝섬유원지': '자양'})
    sm = sm[sm.apply(lambda r: LINE.get(r.역, r.호선) == r.호선, axis=1)]
    assert sm.역.is_unique and len(sm) == 12, sm
    return {r.역: (r.위도, r.경도) for r in sm.itertuples()}
