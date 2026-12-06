"""Assemble proposal/FINAL_PROPOSAL_v3.md from the latest child-session results.

Usage: python scripts/merge_v3.py <scratch_dir>

scratch_dir holds the latest files from the review branches (git show ...):
  S1_overview.md  S3_service.md  S5_build.md  S6_business.md  S7_pilot_policy.md
  s2v3.md (FINAL_PROPOSAL_v3.md on claude/review-s2-problem)
Section 5 (S4) comes from the provisional merge commit 2059ec5.

Then cross-section fixes unify everything to the latest decisions:
  names (맡기고런 / 맡기고런 가게 / 골목러너스), 384명, 21~24시 44%,
  step pricing from the first pilot (S5 ⑧), 65곳 (S4·S6), 재예약률 40% (S6),
  sources merged from S2·S6·S7. Every replace must match exactly once.
"""
import re
import subprocess
import sys
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
sd = pathlib.Path(sys.argv[1])
rd = lambda name: (sd / name).read_text()


def section(text, start, end=None):
    i = text.index(start)
    j = text.index(end, i) if end else len(text)
    return text[i:j]


base = subprocess.run(["git", "show", "2059ec5:hackathon/proposal/FINAL_PROPOSAL_v3.md"],
                      cwd=root, capture_output=True, text=True, check=True).stdout

parts = [
    re.search(r"## ④.*?````markdown\n(.*?)````", rd("S1_overview.md"), re.S).group(1).rstrip() + "\n\n",   # 1·2장 S1
    section(rd("s2v3.md"), "## 3. 문제 정의", "## 4. 서비스 내용"),                         # 3장 S2
    section(rd("S3_service.md"), "## 4. 서비스 내용", "**PDF 확인**").rstrip() + "\n\n",    # 4장 S3
    section(base, "## 5. 서울 열린데이터", "## 6. 구현 계획"),                               # 5장 S4
    section(section(rd("S5_build.md"), "## ④"), "## 6. 구현 계획", "## ⑤").rstrip() + "\n\n",  # 6장 S5
    section(section(rd("S6_business.md"), "## ④"), "## 7. 사업화", "출처란").rstrip() + "\n\n",  # 7장 S6
    section(section(rd("S7_pilot_policy.md"), "## ⑤"), "## 8. 시범 운영 계획\n", "## ⑥").rstrip() + "\n",  # 8~10장·출처 S7
]
doc = "".join(parts)


def rep(old, new):
    global doc
    n = doc.count(old)
    if n != 1:
        sys.exit(f"replace count {n}: {old[:70]}")
    doc = doc.replace(old, new)


# ---- 2장: 단계 요금이면 쿠폰은 예약비의 절반 이상 (S5 ⑦)
rep("1만 원(예시) 선결제, 절반은 그 가게에서 원하면 쓰는 쿠폰",
    "1만 원(예시)부터 선결제, 절반 이상은 그 가게에서 원하면 쓰는 쿠폰")

# ---- 3장: 일행 인원은 4-1과 같게, 44%·소비 시간대는 21~24시로
rep("뒤풀이하는 러너 일행(2~4명, 크루 포함)", "뒤풀이하는 러너 일행(2명 이상, 크루 포함)")
rep("퇴근 후 러너의 21시 이후 소비가 골목 가게로", "퇴근 후 러너의 21~24시 소비가 골목 가게로")
rep("달빛야장 상권 가게를 짐 거점·뒤풀이 목적지로 등록해, 21시 이후 손님을", "달빛야장 상권 가게를 짐 거점·뒤풀이 목적지로 등록해, 21~24시 손님을")

# ---- 4장: 단계 요금·짐 칸 (S5 ⑦·⑧), 4-4 ② 인터뷰 (S2 ⑨)
rep("**대표 1명이 일행 짐을 1건으로 예약하고 10,000원(예시)을 선결제한다(1인도 가능).** 식사·좌석 예약 없이 짐 보관만 예약한다. 5,000원은 플랫폼, 5,000원은 가게 몫이다. MVP는 단일가, 선결제라 노쇼를 막는다",
    "**대표 1명이 일행 짐을 1건으로 예약하고, 인원·짐 칸에 따라 10,000·15,000·20,000원(예시) 중 한 단계로 선결제한다(1인도 가능).** 식사·좌석 예약 없이 짐 보관만 예약한다. 기본 10,000원은 플랫폼 5,000원 + 가게 5,000원이고, 한 단계 오를 때마다 플랫폼 +1,000원, 가게 +4,000원. 단계는 인원과 짐 칸(지하철 보관함 소형 1·중형 2·대형 3칸) 중 높은 쪽으로 정한다(기본 4명·4칸, 2단계 8, 3단계 12까지). 예약 화면에 기준표·추가 요금을 먼저 안내하고, 선결제라 노쇼를 막는다")
rep("가게 몫 5,000원이 짐을 맡긴 그 가게의 할인 쿠폰이 된다", "가게 몫 전액(단계별 5,000·9,000·13,000원)이 짐을 맡긴 그 가게의 할인 쿠폰이 된다")
rep("받을 짐 수", "받을 짐 칸 수")
rep("② [동선] 짐 찾는 곳이 곧 먹고 마실 수 있는 가게라 역에 들르지 않고 바로 귀가한다. 역 보관함도 함께 보여 준다.",
    '② [동선] 크루가 단골 호프에서 하던 "짐 맡기고 뒤풀이 후 귀가"(3-1)를 누구나 예약으로 쓴다. 역 보관함도 보여 준다.')
rep("예약비 절반이 짐 찾는 그 가게의 당일 쿠폰", "예약비 절반 이상이 짐 찾는 그 가게의 당일 쿠폰")

# ---- 6장: 사전 준비 데이터 수 (S4 역 좌표, S6 음식점 인허가 추가)
rep("열린데이터 6종(승하차·보관함·점포·상권 영역·추정매출·펀스테이션) 정제·결합(분석 스크립트 8종)",
    "열린데이터 8종(승하차·보관함·역 좌표·점포·상권 영역·추정매출·펀스테이션·음식점 인허가) 정제·결합(분석 코드 공개)")

# ---- 7장: 단계 요금 (S5 ⑦ S6 수정본 기준), 용어 통일
rep("**플랫폼 이용료**: 예약 1건 10,000원(예시) 중 5,000원. 나머지 5,000원은 그 가게 당일 쿠폰(선택)",
    "**플랫폼 이용료**: 기본 1건 10,000원(예시) 중 5,000원. 시범부터 인원·짐 크기별 15,000·20,000원 단계(플랫폼 6,000·7,000원). 나머지는 그 가게 당일 쿠폰(선택)")
rep("한가한 19시에 짐을 받고 21시 이후 손님 확보", "한가한 19시에 짐을 받고 21~24시 손님 확보")
rep("예약 1건당 5,000원을 받는다(", "예약 1건당 5,000원(큰 단계는 9,000·13,000원)을 받는다(")
rep("골목 런베이스 시범사업", "골목 짐 보관 시범사업")
rep("- 이용자: 러닝 참여율 7.7%(2025, 문체부)", "- 이용자: 달리기 참여율 7.7%(2025, 문체부 국민생활체육조사)")
rep("× 주 5건(시범은 주 약 3건) × 40주", "× 주 5건(시범은 가게당 주 약 2건, 8장) × 40주")
rep("→ 플랫폼 이용료 **연 3,800만 원**(가게", "→ 플랫폼 이용료 **연 3,800만 원**(기본 요금 기준, 가게")
rep("① 시범(2027): 이용료 + 자치구 시범사업·성과 리포트 ② 확장: 프랜차이즈 일괄 제휴, 인원·짐 부피별 차등 요금.",
    "① 시범(2027): 인원·짐 크기별 단계 이용료 + 자치구 시범사업·성과 리포트 ② 확장: 프랜차이즈 일괄 제휴.")
rep("6주 시범(8장) 런베이스로 등록", "6주 시범(8장)에 맡기고런 가게로 등록")
rep("③ [시간] 야간(19~24시)으로 시작해", "③ [시간] 야간(19~23시)으로 시작해")
rep("브랜드 러닝 참가자를 런베이스로 연결", "브랜드 러닝 참가자를 맡기고런 가게로 연결")

# ---- 8장: 매출 측정 (S5 ⑦ S7 수정본 기준), 재예약률 7-2와 같게 40% (S6 ⑥-1)
rep("| 플랫폼: 건수 × 5,000원 /", "| 플랫폼: 예약별 플랫폼 몫 합계(결제 기록) /")
rep("| 이용료 약 63만 원,", "| 이용료 약 63만 원(기본 요금 기준),")
rep("125건 × 4명 = 500명 /", "125건 × 4명 = 500명, 이용료 125건 × 5,000원(기본 요금 기준) /")
rep("| 50% 이상(20팀, 목표) |", "| 40% 이상(16팀. 예약 앱 1년 재예약 49.1% 참고, 7-2 확대 기준과 같음) |")

# ---- 단계 요금을 본선 MVP부터 (사용자 결정, 2026-12-05)
rep("식사·좌석 예약 없이 짐 보관만 예약하고 10,000원(예시)을 선결제하면 그 가게 5,000원 쿠폰이 생긴다.",
    "식사·좌석 예약 없이 짐 보관만 예약한다. 4명·백팩 4개라 기본 단계 10,000원(예시)을 선결제하면 그 가게 5,000원 쿠폰이 생긴다.")
rep("③ 짐 보관 예약·선결제: 인원·짐 개수 입력, 요금 기준표·추가 요금 안내 동의, 10,000원(예시) 테스트 결제",
    "③ 짐 보관 예약·선결제: 인원·짐(백팩·캐리어 수) 입력 → 단계 요금 자동 계산(10,000·15,000·20,000원, 예시), 기준표·추가 요금 안내 동의 후 테스트 결제")
rep("④ 선택형 쿠폰: 5,000원 쿠폰 QR·코드", "④ 선택형 쿠폰: 가게 몫만큼 쿠폰(5,000~13,000원) QR·코드")
rep("**1차(시범 운영 전)** 인원·짐 크기별 단계 요금과 현장 추가 결제(첫 시범 운영부터),",
    "**1차(시범 운영 전)** 현장 추가 결제(짐이 기준보다 클 때 차액), 수수료 절반 부담 정산,")
rep("**플랫폼 이용료**: 기본 1건 10,000원(예시) 중 5,000원. 시범부터 인원·짐 크기별 15,000·20,000원 단계(플랫폼 6,000·7,000원). 나머지는 그 가게 당일 쿠폰(선택)",
    "**플랫폼 이용료**: 인원·짐 크기별 단계 요금 10,000·15,000·20,000원(예시) 중 5,000·6,000·7,000원. 나머지는 그 가게 당일 쿠폰(선택)")
rep("① 시범(2027): 인원·짐 크기별 단계 이용료 +", "① 시범(2027): 단계 이용료(본선 MVP부터 적용) +")
rep("40팀 × 약 3회 = 125건 × 4명 = 500명,", "40팀 × 약 3회 = 125건(첫 예약 40건 + 재예약 16팀이 6주간 주 1회꼴 85건) × 4명 = 500명,")

# ---- 출처: S2·S6 추가분을 S7 출처란에 합침
rep("러닝 참여율: newsis.com/view/NISX20260220_0003520126",
    "달리기 참여율: mcst.go.kr/site/s_notice/press/pressView.jsp?pSeq=22201(문체부 2025 국민생활체육조사)")
rep("러너 인터뷰: kukinews.com/article/view/kuk202603040126",
    "러너 인터뷰: kukinews.com/article/view/kuk202603040126 · 러닝크루 뒤풀이 인터뷰: chosun.com/national/weekend/2023/06/03/O2MB5QWWHVDGPCGHQBXA7KP6MY")
rep("대구마라톤 4만 명: kbmaeil.com/article/202502230910088",
    "마라톤 참가자: immarathon.com/articles/?bmode=view&idx=172458014")
rep("고궁박물관 공지: insight.co.kr/news/571930", "고궁박물관 공지: insight.co.kr/news/571930, news.tf.co.kr/read/video/2362869.htm")
rep("자정 이후 회수 불가: 또타라커 안내(팀 확인)", "지하철 보관함 운영시간(05~24시): 또타라커 이용 안내(blog.myezl.com 정리)")
rep("24시간 활력경제도시: biz.heraldcorp.com/article/10846327",
    "24시간 활력경제도시: biz.heraldcorp.com/article/10846327, mt.co.kr/policy/2026/08/20/2026082009070830687")
rep("7979 러닝크루·펀스테이션: kukinews", "7979 러닝크루·펀스테이션: mediahub.seoul.go.kr/archives/2010896, kukinews")
rep("달빛야장: khan.co.kr/article/202608202058025",
    "달빛야장: newdaily.co.kr/site/data/html/2026/09/14/2026091400348.html · 서울 나이트 맵: news.seoul.go.kr/economy/archives/573831")
rep("· 상법 제152조:",
    "· 재예약 사례: venturesquare.net/?p=1121460 · 쿠폰 사례: korea.kr/briefing/policyBriefingView.do?newsId=148727200 · 상법 제152조:")
rep("· 서울시 실시간 도시데이터(선택):",
    "· 서울시 일반음식점 인허가 정보: <https://data.seoul.go.kr/dataList/OA-16094/S/1/datasetView.do> · 서울시 실시간 도시데이터(선택):")
rep("시장 규모(4,711곳·384곳)도 같은 방법이다.",
    "시장 규모(4,711곳·384곳)도 같은 방법이다. 프랜차이즈 비중(458곳, 9.7%)은 점포-상권 데이터의 프랜차이즈 점포 수로, 브랜드별 서울 매장 수는 일반음식점 인허가 정보에서 영업 중이고 상호에 브랜드명이 들어간 곳을 세었다(가맹·직영 구분 없음).")

# ---- 이름 안전망
for old, new in [("Run & Dine (런앤다인)", "맡기고런"), ("Run & Dine", "맡기고런"),
                 ("런앤다인 가게", "맡기고런 가게"), ("런베이스", "맡기고런 가게")]:
    doc = doc.replace(old, new)

out = root / "proposal/FINAL_PROPOSAL_v3.md"
out.write_text(doc)
print("merged ->", out)
for l in doc.splitlines():
    if re.search(r"Run & Dine|런앤다인|런베이스|\[확인\]|66곳|385명|21시 이후|러닝 참여율|절반은|절반이", l):
        print("  check:", l[:110])
