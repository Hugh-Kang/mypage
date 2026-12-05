"""Merge child-session review results into proposal/FINAL_PROPOSAL_v3.md.

Usage: python scripts/merge_v3.py <scratch_dir>
scratch_dir holds the latest files from the review branches:
  S1_overview.md, s2v3.md (S2 branch FINAL_PROPOSAL_v3.md), S3_service.md
Sections 5-10 come from the current v3 (already merged from S4-S7),
then cross-section fixes are applied. Each replace must match exactly once.
"""
import re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
v3p = root / "proposal/FINAL_PROPOSAL_v3.md"
sd = pathlib.Path(sys.argv[1])
import subprocess
# always start from the provisional merge so the script can be re-run
doc = subprocess.run(["git", "show", "2059ec5:hackathon/proposal/FINAL_PROPOSAL_v3.md"], cwd=root, capture_output=True, text=True, check=True).stdout

def section(text, start, end):
    i = text.index(start)
    j = text.index(end, i) if end else len(text)
    return text[i:j]

# 1-2장: S1 ④ markdown block
s1 = (sd / "S1_overview.md").read_text()
s1_block = re.search(r"## ④.*?````markdown\n(.*?)````", s1, re.S).group(1)
doc = s1_block + doc[doc.index("## 3. 문제 정의"):]

# 3장: S2 branch v3
s2 = (sd / "s2v3.md").read_text()
doc = doc.replace(section(doc, "## 3. 문제 정의", "## 4. 서비스 내용"),
                  section(s2, "## 3. 문제 정의", "## 4. 서비스 내용"))

# 4장: S3 ④
s3 = (sd / "S3_service.md").read_text()
s3_sec = section(s3, "## 4. 서비스 내용", "**PDF 확인**").rstrip() + "\n\n"
doc = doc.replace(section(doc, "## 4. 서비스 내용", "## 5. 서울 열린데이터"), s3_sec)

def rep(old, new):
    global doc
    n = doc.count(old)
    if n != 1:
        sys.exit(f"replace count {n}: {old[:60]}")
    doc = doc.replace(old, new)

def rep_if(old, new):
    global doc
    if doc.count(old) == 1:
        doc = doc.replace(old, new)

# 7-1 (S5 ⑦, S6 version) + S4 65곳 + S2 wording + renames
rep("**플랫폼 이용료**: 예약 1건 10,000원(예시) 중 5,000원. 나머지",
    "**플랫폼 이용료**: 기본 요금 1건 10,000원(예시) 중 5,000원, 시범부터 인원·짐 부피별 차등. 나머지")
rep("→ 플랫폼 이용료 **연 3,800만 원**(가게", "→ 플랫폼 이용료 **연 3,800만 원**(기본 요금 기준, 가게")
rep("골목상권 66곳 | 384곳", "골목상권 65곳 | 384곳")
rep("- 이용자: 러닝 참여율 7.7%(2025, 문체부)", "- 이용자: 달리기 참여율 7.7%(2025, 문체부 국민생활체육조사)")
rep("한가한 19시에 짐을 받고 21시 이후 손님 확보", "한가한 19시에 짐을 받고 21~24시 손님 확보")
rep("골목 런베이스 시범사업", "골목 짐 보관 시범사업")
rep("가맹점을 6주 시범(8장)에 런베이스로 등록", "가맹점을 6주 시범(8장)에 맡기고런 가게로 등록")
rep("브랜드 러닝 참가자를 런베이스로 연결", "브랜드 러닝 참가자를 맡기고런 가게로 연결")
# 8장 (S7 latest + S5 ⑦)
rep("런베이스 10곳(골목 호프", "참여 가게 10곳(골목 호프")
rep("| 플랫폼: 건수 × 5,000원 /", "| 플랫폼: 예약별 플랫폼 몫 합계(결제 기록) /")
rep("| 이용료 약 63만 원,", "| 이용료 약 63만 원(기본 요금 기준),")
rep("125건 × 4명 = 500명 /", "125건 × 4명 = 500명, 이용료 125건 × 5,000원(기본 요금 기준) /")
# 9·10장 (S7 latest)
rep("'골목 런베이스'(짐 보관 협력 상점)", "'짐 보관 협력 상점'")
rep("· 팀명 [확인] ·", "· 팀명 골목러너스 ·")
# 출처 (S2 additions, keep S6/S7 sources)
rep("러닝 참여율: newsis.com/view/NISX20260220_0003520126",
    "달리기 참여율: mcst.go.kr/site/s_notice/press/pressView.jsp?pSeq=22201(문체부 2025 국민생활체육조사)")
rep("고궁박물관 공지: insight.co.kr/news/571930", "고궁박물관 공지: insight.co.kr/news/571930, news.tf.co.kr/read/video/2362869.htm")
rep("자정 이후 회수 불가: 또타라커 안내(팀 확인)", "지하철 보관함 운영시간(05~24시): 또타라커 이용 안내(blog.myezl.com 정리)")
rep("24시간 활력경제도시: biz.heraldcorp.com/article/10846327",
    "24시간 활력경제도시: biz.heraldcorp.com/article/10846327, mt.co.kr/policy/2026/08/20/2026082009070830687")
rep("7979 러닝크루·펀스테이션: kukinews", "7979 러닝크루·펀스테이션: mediahub.seoul.go.kr/archives/2010896, kukinews")
rep("달빛야장: khan.co.kr/article/202608202058025",
    "달빛야장: newdaily.co.kr/site/data/html/2026/09/14/2026091400348.html · 서울 나이트 맵: news.seoul.go.kr/economy/archives/573831")
# global renames (safety net)
for old, new in [("Run & Dine (런앤다인)", "맡기고런"), ("Run & Dine", "맡기고런"),
                 ("런앤다인 가게", "맡기고런 가게"), ("런베이스", "맡기고런 가게")]:
    doc = doc.replace(old, new)

v3p.write_text(doc)
left = [l for l in doc.splitlines() if re.search(r"Run & Dine|런앤다인|런베이스|\[확인\]", l)]
print("merged; lines still flagged:")
for l in left:
    print("  ", l[:100])
