# 기획안 마크다운 → 서식 스타일 HTML → A4 PDF(쪽수 확인용)
# 사용: python3 scripts/render_proposal.py [입력.md] [--pt 11]
#   입력 기본값 proposal/FULL_PROPOSAL_DRAFT.md, 출력은 입력과 같은 이름의 .html/.pdf
#   --pt N: 본문 글꼴 크기(pt)를 바꿔 쪽수만 확인한다(출력은 *_<N>pt.pdf)
import markdown, subprocess, sys, pathlib, argparse
ap = argparse.ArgumentParser()
ap.add_argument('src', nargs='?', default='proposal/FULL_PROPOSAL_DRAFT.md')
ap.add_argument('--pt', type=float)
a = ap.parse_args()
src = pathlib.Path(a.src)
stem = src.with_suffix('') if a.pt is None else src.with_name(f'{src.stem}_{a.pt:g}pt')
body = markdown.markdown(src.read_text(), extensions=['tables', 'md_in_html'])
css = """
@page{size:A4;margin:16mm 15mm 15mm 15mm}
body{font-family:'NanumGothic','NanumSquare',sans-serif;font-size:9.6pt;line-height:1.5;color:#111;word-break:keep-all}
h1{font-size:17pt;color:#1f2a44;text-align:center;margin:0 0 4px}
h1+p{text-align:center;color:#33405e;margin:0 0 8px}
h2{font-size:13pt;color:#1f2a44;border-bottom:2px solid #1f2a44;padding-bottom:3px;margin:14px 0 7px;break-after:avoid}
h3{font-size:10.8pt;color:#1f2a44;border-left:4px solid #1f2a44;padding-left:7px;margin:10px 0 5px;break-after:avoid}
table{border-collapse:collapse;width:100%;margin:4px 0 8px;font-size:8.8pt;break-inside:auto}
th{background:#e8eaf5;font-weight:700;border:1px solid #999;padding:4px 5px}
td{border:1px solid #999;padding:4px 6px;vertical-align:top}
tr{break-inside:avoid}
td:first-child{white-space:normal}
p{margin:4px 0}
ul,ol{margin:3px 0 6px 18px;padding:0}
li{margin:1px 0}
img{width:100%;margin:4px 0;break-inside:avoid}
.src{font-size:7.4pt;color:#555;line-height:1.4}
hr{border:none;border-top:1px solid #bbb;margin:8px 0}
"""
if a.pt:
    css = css.replace('font-size:9.6pt', f'font-size:{a.pt}pt')
html = f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'
out = stem.with_suffix('.html'); out.write_text(html)
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{out.resolve()}');await p.waitForTimeout(400);
await p.pdf({{path:'{stem.with_suffix(".pdf")}',format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})()"""
subprocess.run(['node', '-e', js], check=True)
print(subprocess.run(['pdfinfo', str(stem.with_suffix('.pdf'))], capture_output=True, text=True).stdout.split('Pages:')[1].split('\n')[0].strip(), 'pages')
