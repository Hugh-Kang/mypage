"""Apply the 4 revisions to the team's final docx.

Usage: python scripts/apply_docx_final.py spec.json out.docx

spec.json keys:
  structure_png      path of new structure diagram
  scenario_png       path of 4-2 scenario figure
  scenario_caption   list of caption lines under the 4-2 figure
  market_title       text that replaces the highlighted "시장 규모" line
  market_table       [[header...], [row...], ...]  (3+ columns)
  market_notes       list of lines under the market table
  kpi_table          [[header...], [row...], ...]  (3 columns)
  kpi_notes          list of lines under the KPI table
  pilot_rows         optional {"참여 대상·규모": "...", ...} edits for the 8장 top table
Formatting is copied from existing tables/paragraphs so the docx keeps its look.
"""
import copy
import json
import sys

import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.shared import Inches, Pt

SRC = "proposal/final_docx/맡기고런_예선기획안_팀최종.docx"
spec = json.load(open(sys.argv[1]))
out = sys.argv[2]
d = docx.Document(SRC)
W = Inches(6.27)


def paras():
    return d.paragraphs


def find_para(prefix):
    for p in d.paragraphs:
        if p.text.strip().startswith(prefix):
            return p
    raise SystemExit(f"paragraph not found: {prefix}")


def clear_highlight(p):
    for r in p.runs:
        r.font.highlight_color = None


def set_text(p, text, bold=None):
    runs = p.runs
    if not runs:
        p.add_run(text)
        return
    runs[0].text = text
    if bold is not None:
        runs[0].bold = bold
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    clear_highlight(p)


def insert_after(el, new_el):
    el.addnext(new_el)
    return new_el


def new_para_after(anchor_el, template_p, text, bold=False, size=None):
    np_el = copy.deepcopy(template_p._p)
    insert_after(anchor_el, np_el)
    np = docx.text.paragraph.Paragraph(np_el, template_p._parent)
    for r in list(np.runs):
        r._r.getparent().remove(r._r)
    for dr in np_el.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing'):
        dr.getparent().remove(dr)
    run = np.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    return np


def picture_para_after(anchor_el, template_p, png, width=W):
    np = new_para_after(anchor_el, template_p, "")
    np.runs[0].add_picture(png, width=width)
    return np


def set_cell(cell, text):
    lines = text.split("\n")
    ps = cell.paragraphs
    for p in ps[1:]:
        p._p.getparent().remove(p._p)
    p0 = ps[0]
    bold = None
    if p0.runs:
        bold = p0.runs[0].bold
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)
    for i, line in enumerate(lines):
        if i:
            p0.add_run().add_break()
        run = p0.add_run(line)
        run.bold = bold


def fill_table(tbl, rows, keep_header_style=True):
    """rows[0] = header. Body rows are cloned from the table's 2nd row."""
    tr_tpl = copy.deepcopy(tbl.rows[1]._tr)
    for r in list(tbl.rows)[1:]:
        r._tr.getparent().remove(r._tr)
    for i, txt in enumerate(rows[0]):
        set_cell(tbl.rows[0].cells[i], txt)
    for row in rows[1:]:
        tr = copy.deepcopy(tr_tpl)
        tbl._tbl.append(tr)
        cells = tbl.rows[-1].cells
        for i, txt in enumerate(row):
            set_cell(cells[i], txt)
    for c in tbl.rows[0].cells:
        for p in c.paragraphs:
            clear_highlight(p)
            for r in p.runs:
                r.bold = True


normal_tpl = find_para("한 줄 소개")

# 1) 대표 이미지
p = find_para("대표 이미지")
clear_highlight(p)
img_p = d.paragraphs[[x._p for x in d.paragraphs].index(p._p) + 1]
for dr in img_p._p.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing'):
    dr.getparent().remove(dr)
img_p.add_run().add_picture(spec["structure_png"], width=Inches(spec.get("structure_width_in", 6.27)))

# 2) 4-2 시나리오 그림
h = find_para("4-2.")
set_text(h, "4-2. 이용 시나리오", bold=True)
idx = [x._p for x in d.paragraphs].index(h._p)
steps = [q for q in d.paragraphs[idx + 1: idx + 6]]
assert steps[0].text.strip().startswith("[찾기") and steps[-1].text.strip().startswith("[귀가"), "4-2 steps moved"
anchor = h._p
pic = picture_para_after(anchor, normal_tpl, spec["scenario_png"], Inches(spec.get("scenario_width_in", 6.27)))
anchor = pic._p
for line in spec.get("scenario_caption", []):
    anchor = new_para_after(anchor, normal_tpl, line, size=9)._p
for q in steps:
    q._p.getparent().remove(q._p)

# 3) 7-1 시장 규모
m = find_para("시장 규모")
set_text(m, spec["market_title"], bold=True)
tpl_tbl = None
for t in d.tables:  # 7-1 고객 표를 서식 원본으로
    if t.rows[0].cells[0].text.strip() == "고객":
        tpl_tbl = t
new_tbl_el = copy.deepcopy(tpl_tbl._tbl)
insert_after(m._p, new_tbl_el)
new_tbl = docx.table.Table(new_tbl_el, m._parent)
ncol = len(spec["market_table"][0])
if ncol != len(new_tbl.columns):
    raise SystemExit("market table needs %d columns" % len(new_tbl.columns))
fill_table(new_tbl, spec["market_table"])
if spec.get("market_col_pct"):
    from docx.oxml.ns import qn
    total = sum(int(g.get(qn("w:w"))) for g in new_tbl_el.find(qn("w:tblGrid")).findall(qn("w:gridCol")))
    ws = [int(total * x / 100) for x in spec["market_col_pct"]]
    for g, w in zip(new_tbl_el.find(qn("w:tblGrid")).findall(qn("w:gridCol")), ws):
        g.set(qn("w:w"), str(w))
    for tr in new_tbl_el.findall(qn("w:tr")):
        for tc, w in zip(tr.findall(qn("w:tc")), ws):
            tcw = tc.find(qn("w:tcPr")).find(qn("w:tcW"))
            if tcw is not None:
                tcw.set(qn("w:w"), str(w)); tcw.set(qn("w:type"), "dxa")
anchor = new_tbl_el
for line in spec.get("market_notes", []):
    anchor = new_para_after(anchor, normal_tpl, line, size=9)._p

# 4) 8장 성과 지표
kpi = [t for t in d.tables if t.rows[0].cells[0].text.strip() == "성과 지표"][0]
fill_table(kpi, spec["kpi_table"])
anchor = kpi._tbl
for line in spec.get("kpi_notes", []):
    anchor = new_para_after(anchor, normal_tpl, line, size=9)._p
pilot = [t for t in d.tables if t.rows[0].cells[0].text.strip() == "구분"
         and any(r.cells[0].text.strip() == "운영 장소" for r in t.rows)][0]
for r in pilot.rows:
    k = r.cells[0].text.strip()
    if k in spec.get("pilot_rows", {}):
        set_cell(r.cells[1], spec["pilot_rows"][k])

# 그 밖의 문구 교체(문단·표 칸 모두에서 정확히 1번 나와야 한다)
def all_paragraphs():
    yield from d.paragraphs
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                yield from c.paragraphs
for old, new in spec.get("replace_text", []):
    hits = [p for p in all_paragraphs() if old in p.text]
    hits = list({id(p._p): p for p in hits}.values())
    if len(hits) != 1:
        raise SystemExit(f"replace_text hits {len(hits)}: {old}")
    p = hits[0]
    done = False
    for r in p.runs:
        if old in r.text:
            r.text = r.text.replace(old, new); done = True; break
    if not done:  # 여러 run에 걸쳐 있으면 문단 전체를 다시 쓴다
        set_text(p, p.text.replace(old, new))

# 5장: 실시간 도시데이터는 파일이 아니라 Open API
if spec.get("realtime_api_fix"):
    for t in d.tables:
        if t.rows[0].cells[0].text.strip() == "데이터명":
            for row in t.rows:
                if "실시간" in row.cells[0].text:
                    set_cell(row.cells[2], "Open API")

# 빈 문단 정리(내용 없는 빈 줄·빈 제목만, 그림이 든 문단은 그대로)
if spec.get("drop_empty_paragraphs"):
    from docx.oxml.ns import qn
    for p in list(d.paragraphs):
        if p.text.strip() == "" and not p._p.findall('.//' + qn('w:drawing')) and not p._p.findall('.//' + qn('w:sectPr')):
            p._p.getparent().remove(p._p)

# 제목이 그림·표와 떨어지지 않게
for prefix in ("4-2.", "시장 규모"):
    find_para(prefix).paragraph_format.keep_with_next = True

# 남은 강조 표시 제거
for p in d.paragraphs:
    clear_highlight(p)
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                clear_highlight(p)

d.save(out)
print("saved", out)
