# 카드 C(7-1 시장 규모: 짐 보관 시장) 계산
# - 지하철 보관함 칸 수: 서울 열린데이터광장 '서울교통공사_물품보관함 설치수량_20241231.csv'(파일을 인자로 준다)
# - 나머지 입력값은 검색으로 확인한 공개 수치와 팀 가정(아래 상수, 출처는 proposal/review/R2_market.md ③)
# 사용: python3 scripts/an_r2_market.py <물품보관함 설치수량 CSV>
import sys
import pandas as pd

lk = pd.read_csv(sys.argv[1], encoding='cp949')
cells = lk[['소형', '중형', '대형']].apply(pd.to_numeric, errors='coerce').sum()
total = int(cells.sum())
print(f"[지하철 보관함] {len(lk)}개소, {total:,}칸 (소 {int(cells['소형']):,} / 중 {int(cells['중형']):,} / 대 {int(cells['대형']):,}, 대형 {cells['대형'] / total * 100:.1f}%)")
USE_2019 = 1_170_000   # 2019년 이용 약 117만 건(서울교통공사, 2020.4 보도)
CELLS_2020 = 5_557     # 2020년 5,557함(같은 보도)
print(f"  칸당 연 이용 약 {USE_2019 / CELLS_2020:.0f}회(2019 이용 ÷ 2020 칸 수)")

# 관광객
VISITORS_2025 = 18_936_562  # 2025 방한 외래관광객(한국관광공사)
SEOUL_RATE = 0.768          # 2025 외래관광객조사 서울 방문율
print(f"[관광객] 서울 방문 외국인 약 {VISITORS_2025 * SEOUL_RATE / 1e4:,.0f}만 명(팀 계산)")

# SAM: 서울 러너 일행의 퇴근 후 짐 보관
POP = 9_299_548   # 서울 내국인 주민등록인구 2025년 4분기
RUN = 0.077       # 달리기 참여율 2025(국민생활체육조사, 보도)
PARTY = 4         # 일행 4명(팀 가정, 4-2 시나리오)
TIMES = 10        # 일행당 연 10회 이용(팀 가정: 봄·가을 성수기 약 20주 중 격주)
FEE = 10_000      # 기본 요금(예시)
runners = POP * RUN
sam_cnt = runners / PARTY * TIMES
print(f"[SAM] 서울 러너 {runners / 1e4:.1f}만 명 → 일행 {runners / PARTY / 1e4:.1f}만 팀 × 연 {TIMES}회 = {sam_cnt / 1e4:.0f}만 건 × {FEE:,}원 = {sam_cnt * FEE / 1e8:.0f}억 원")

# SOM: 12개 역 확장(역마다 가게 10곳, 가게당 주 3건, 40주)
SHOPS, WK, WEEKS = 12 * 10, 3, 40
som_cnt = SHOPS * WK * WEEKS
print(f"[SOM] {SHOPS}곳 × 주 {WK}건 × {WEEKS}주 = {som_cnt:,}건 × {FEE:,}원 = {som_cnt * FEE / 1e8:.2f}억 원 (SAM의 {som_cnt / sam_cnt * 100:.1f}%)")
print(f"  플랫폼 몫 5,000원 기준 이용료 {som_cnt * 5000 / 1e4:,.0f}만 원")
pilot = 10 * WK * 6
print(f"  시범(10곳 × 주 {WK}건 × 6주) = {pilot}건")

# ── 2026-12-06 요금 변경 반영(인원별 이용료 + 쿠폰 5,000원, 팀 최종본) ──
# 인원별 이용료(예시): 1~4명 1명당 2,000원, 5~9명 10,000원, 10~15명 20,000원 + 쿠폰 5,000원
def pay(n):
    fee = 2000 * n if n <= 4 else (10000 if n <= 9 else 20000)
    return fee, fee + 5000
fee4, pay4 = pay(PARTY)
print(f"\n[새 요금] 4명 일행: 이용료 {fee4:,}원 + 쿠폰 5,000원 = 결제 {pay4:,}원")
for t in (10, 5):
    c = runners / PARTY * t
    print(f"[SAM] 연 {t}회: {c / 1e4:.0f}만 건 × {pay4:,}원 = {c * pay4 / 1e8:.0f}억 원")
AVG_PAY, AVG_FEE, COMMISSION = 13_800, 8_800, 2_000  # 8장 인원 구성 평균(팀 최종본), 수수료는 쿠폰 쓴 손님 1인당 1,000원 × 평균 2명
print(f"[SOM] {som_cnt:,}건 × 평균 결제 {AVG_PAY:,}원 = {som_cnt * AVG_PAY / 1e8:.2f}억 원")
print(f"  플랫폼: 이용료 {som_cnt * AVG_FEE / 1e8:.2f}억 + 수수료 {som_cnt * COMMISSION / 1e4:,.0f}만 = {som_cnt * (AVG_FEE + COMMISSION) / 1e8:.2f}억 원")
print(f"[국내 비교] 지하철 보관함 117만 건 × 2,200~4,400원 = {USE_2019 * 2200 / 1e8:.1f}억~{USE_2019 * 4400 / 1e8:.1f}억 원(팀 추정)")
