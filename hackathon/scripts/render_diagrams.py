"""구조도·흐름도 HTML을 PNG로 렌더링한다(Node Playwright 사용).
usage: python3 scripts/render_diagrams.py proposal/img/run_and_dine_diagrams_v2.html v2
-> proposal/img/run_and_dine_structure_<tag>.png, run_and_dine_flow_<tag>.png
"""
import sys, json, pathlib, subprocess
src = pathlib.Path(sys.argv[1]).resolve(); tag = sys.argv[2]
outs = {n: str(src.parent / f'run_and_dine_{n}_{tag}.png') for n in ('structure', 'flow')}
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:1200,height:900}},deviceScaleFactor:2}});
await p.goto({json.dumps(src.as_uri())});await p.waitForTimeout(500);
const o={json.dumps(outs)};for(const k of Object.keys(o)){{await p.locator('#'+k).screenshot({{path:o[k]}});console.log(o[k]);}}
await b.close();}})();"""
subprocess.run(['node', '-e', js], check=True)
