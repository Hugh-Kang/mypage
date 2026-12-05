# 최종 기획안(md) → 공유용 단일 HTML(이미지 내장, 전체·장별 복사 버튼)
# 사용: python3 scripts/build_share_html.py [src.md] [out.html]
import base64, io, re, sys, pathlib, markdown
from PIL import Image
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'proposal/FINAL_PROPOSAL_v1.md')
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'proposal/FINAL_PROPOSAL_v1_share.html')
md = src.read_text()

def img_uri(rel):
    im = Image.open(src.parent / rel).convert('RGB')
    buf = io.BytesIO(); im.save(buf, 'WEBP', quality=90)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()

md = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', lambda m: f'<figure><img alt="{m.group(1)}" src="{img_uri(m.group(2))}"><figcaption>{m.group(1)}</figcaption></figure>', md)
html = markdown.markdown(md, extensions=['tables', 'md_in_html'])
html = re.sub(r'<p>\s*(<figure>.*?</figure>)\s*</p>', r'\1', html, flags=re.S)
# 열이 4개 이상인 표는 휴대폰에서 칸을 세로로 쌓는다(.stack)
html = re.sub(r'<table>(\s*<thead>\s*<tr>(?:\s*<th[^>]*>.*?</th>){4,})', r'<table class="stack">\1', html, flags=re.S)

# h1과 부제는 머리글로, h2부터 장(section)으로 나눈다
head, *rest = re.split(r'(?=<h2>)', html)
h1 = re.search(r'<h1>(.*?)</h1>', head).group(1)
sub = re.sub(r'<h1>.*?</h1>', '', head, flags=re.S).strip()
secs, nav = [], []
for i, s in enumerate(rest, 1):
    title = re.sub('<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', s).group(1))
    sid = f's{i}'
    nav.append(f'<a href="#{sid}">{title}</a>')
    secs.append(f'<section id="{sid}" class="sec"><button class="cp" data-t="{sid}" type="button">이 장 복사</button>{s}</section>')
for s in secs:
    pass
page = f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Run & Dine 예선 기획안</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;800&display=swap" rel="stylesheet">
<style>
/* VOICE: 제출용 서식 그대로의 차분한 공문서, 흑백에 남색 한 가지
   IDEA: 대회 예선 기획안 서식(남색 제목줄, 회색 머리칸 표)을 화면으로 옮긴 것
   PICTURE: 서비스 구조도가 첫 화면의 그림, 표는 서식처럼 촘촘하게
   COLOUR and TYPE: 흰 바탕·먹색 글자·서식 남색 #1f2a44, Noto Sans KR 네 크기
   LAYOUT: 상단 고정 줄(제목·전체 복사), 장 바로가기 한 줄, 860px 본문 한 단 */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#14171c);--ink:light-dark(#141414,#e9ebef);--mute:light-dark(#5b6170,#a3a9b6);--navy:light-dark(#1f2a44,#9fb3e0);--line:light-dark(#9aa0ab,#4a505c);--th:light-dark(#e8eaf5,#252b38);--bar:light-dark(rgba(255,255,255,.94),rgba(20,23,28,.94))}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif;overflow-x:clip;word-break:keep-all}}
html{{scroll-padding-top:120px}}
.top{{position:sticky;top:0;z-index:5;background:var(--bar);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}}
.top .in{{max-width:900px;margin:0 auto;padding:10px max(4vw,16px);display:flex;gap:12px;align-items:center;justify-content:space-between;flex-wrap:wrap}}
.top b{{font-size:15px;color:var(--navy)}}
.btns{{display:flex;gap:8px;flex-wrap:wrap}}
button{{font:inherit;font-size:14px;min-height:40px;padding:0 14px;border-radius:8px;border:1px solid var(--navy);background:var(--bg);color:var(--navy);cursor:pointer}}
button.main{{background:var(--navy);color:var(--bg);font-weight:600}}
button:focus-visible,a:focus-visible{{outline:3px solid #e3a008;outline-offset:2px}}
.nav{{max-width:900px;margin:0 auto;padding:0 max(4vw,16px) 8px;display:flex;gap:6px 14px;overflow-x:auto;white-space:nowrap;font-size:13.5px}}
.nav a{{flex:none;color:var(--mute);text-decoration:none}}.nav a:hover{{color:var(--navy);text-decoration:underline}}
main{{max-width:900px;margin:0 auto;padding:28px max(4vw,16px) 64px}}
h1{{font-size:clamp(24px,3.4vw,34px);line-height:1.2;color:var(--navy);margin:8px 0 6px;text-wrap:balance}}
.lead p{{margin:0 0 6px;color:var(--mute)}}
.note{{font-size:13.5px;color:var(--mute);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:16px 0 8px}}
.sec{{position:relative;padding-top:6px}}
.cp{{position:absolute;right:0;top:22px;min-height:34px;font-size:13px;padding:0 10px}}
h2{{font-size:22px;color:var(--navy);border-bottom:2px solid var(--navy);padding:0 110px 6px 0;margin:30px 0 12px}}
h3{{font-size:17px;color:var(--navy);border-left:4px solid var(--navy);padding-left:9px;margin:22px 0 8px}}
p,li{{font-size:16px}}ul,ol{{padding-left:22px}}
table{{border-collapse:collapse;width:100%;margin:8px 0 14px;font-size:14.5px}}
th{{background:var(--th);border:1px solid var(--line);padding:7px 8px;text-align:center;font-weight:600}}
td{{border:1px solid var(--line);padding:7px 9px;vertical-align:top}}
figure{{margin:12px 0 18px}}figure img{{width:100%;height:auto;border:1px solid var(--line);border-radius:6px;background:#fff}}
figcaption{{font-size:13px;color:var(--mute);margin-top:4px}}
.src{{font-size:13px;color:var(--mute);line-height:1.55;overflow-wrap:anywhere}}
hr{{border:0;border-top:1px solid var(--line);margin:22px 0}}
.toast{{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:var(--navy);color:var(--bg);padding:10px 18px;border-radius:999px;font-size:14px;opacity:0;transition:opacity .2s;pointer-events:none}}
.toast.on{{opacity:1}}
@media(prefers-reduced-motion:reduce){{.toast{{transition:none}}}}
@media(max-width:600px){{table{{font-size:13px}}h2{{padding-right:0}}.cp{{position:static;margin:16px 0 -14px}}.stack thead{{display:none}}.stack tr{{display:grid;padding:8px 0;border-bottom:1px solid var(--line)}}.stack td{{display:flow-root;border:0;padding:3px 0 3px 7.5em}}.stack td::before{{content:attr(data-l);float:left;width:7em;margin-left:-7.5em;color:var(--mute);font-weight:600}}.stack td:empty{{display:none}}}}
</style></head><body>
<header class="top"><div class="in"><b>Run &amp; Dine · 예선 기획안 v1</b>
<div class="btns"><button class="main" id="all" type="button">전체 복사</button><button id="txt" type="button">텍스트만 복사</button></div></div>
<nav class="nav" aria-label="장 바로가기">{''.join(nav)}</nav></header>
<main>
<h1>{h1}</h1><div class="lead">{sub}</div>
<p class="note">"전체 복사"나 "이 장 복사"를 누른 뒤 구글 문서·워드·메일에 붙여 넣으면 표와 제목 서식이 유지됩니다. 메신저에는 "텍스트만 복사"가 깔끔합니다. 그림은 붙여 넣는 곳에 따라 빠질 수 있으니, 빠지면 그림을 따로 복사하세요.</p>
<article id="doc">{''.join(secs)}</article>
</main><div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>{{
document.querySelectorAll('#doc table').forEach(tb=>{{if(tb.rows[0].cells.length<4)return;tb.classList.add('stack');const h=[...tb.rows[0].cells].map(c=>c.textContent.trim());tb.querySelectorAll('tbody tr').forEach(r=>[...r.cells].forEach((c,i)=>c.dataset.l=h[i]||''))}});
const toast=document.getElementById('toast');
const say=m=>{{toast.textContent=m;toast.classList.add('on');clearTimeout(say.t);say.t=setTimeout(()=>toast.classList.remove('on'),1800)}};
const S={{table:'border-collapse:collapse;width:100%;margin:6px 0 12px;font-size:10pt',th:'border:1px solid #888;background:#e8eaf5;padding:5px 6px;font-weight:bold;text-align:center',td:'border:1px solid #888;padding:5px 6px;vertical-align:top',h1:'font-size:18pt;color:#1f2a44',h2:'font-size:14pt;color:#1f2a44;border-bottom:2px solid #1f2a44;padding-bottom:3px',h3:'font-size:12pt;color:#1f2a44',img:'max-width:640px;width:100%'}};
const pack=nodes=>{{const box=document.createElement('div');nodes.forEach(n=>box.appendChild(n.cloneNode(true)));
box.querySelectorAll('.cp').forEach(b=>b.remove());
for(const[k,v]of Object.entries(S))box.querySelectorAll(k).forEach(e=>e.setAttribute('style',v));
box.querySelectorAll('figcaption').forEach(e=>e.setAttribute('style','font-size:9pt;color:#666'));
return box}};
const plain=box=>{{const t=[];box.querySelectorAll('h1,h2,h3,p,li,tr,figcaption').forEach(e=>{{if(e.tagName==='TR')t.push([...e.cells].map(c=>c.innerText.trim()).join(' | '));else if(e.tagName==='LI')t.push('- '+e.innerText.trim());else if(!e.closest('li')&&!e.closest('td,th'))t.push((/H[123]/.test(e.tagName)?'\\n':'')+e.innerText.trim())}});return t.join('\\n').replace(/\\n{{3,}}/g,'\\n\\n').trim()}};
const legacy=box=>{{box.style.cssText='position:fixed;left:-9999px;top:0';document.body.appendChild(box);const r=document.createRange();r.selectNodeContents(box);const s=getSelection();s.removeAllRanges();s.addRange(r);let ok=false;try{{ok=document.execCommand('copy')}}catch(e){{}}s.removeAllRanges();box.remove();return ok}};
async function copy(nodes,textOnly){{const box=pack(nodes);const txt=plain(box);
try{{if(textOnly)await navigator.clipboard.writeText(txt);else await navigator.clipboard.write([new ClipboardItem({{'text/html':new Blob([box.innerHTML],{{type:'text/html'}}),'text/plain':new Blob([txt],{{type:'text/plain'}})}})]);say('복사했습니다');}}
catch(e){{if(textOnly){{const p=document.createElement('pre');p.textContent=txt;say(legacy(p)?'복사했습니다':'복사가 막혔습니다. 본문을 직접 선택해 복사하세요')}}else say(legacy(box)?'복사했습니다':'복사가 막혔습니다. 본문을 직접 선택해 복사하세요')}}}}
const head=()=>[document.querySelector('main h1'),document.querySelector('.lead')];
document.getElementById('all').addEventListener('click',()=>copy([...head(),...document.querySelectorAll('#doc .sec')]));
document.getElementById('txt').addEventListener('click',()=>copy([...head(),...document.querySelectorAll('#doc .sec')],true));
document.querySelectorAll('.cp').forEach(b=>b.addEventListener('click',()=>copy([document.getElementById(b.dataset.t)])));
}}</script></body></html>'''
out.write_text(page)
print(out, round(len(page)/1024), 'KB,', len(secs), 'sections')
