"""Build a standalone sentence-pattern learning page from curated source data."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
lessons = json.loads((ROOT / 'data/sentence-patterns.json').read_text(encoding='utf-8'))
e = html.escape
items = [item for lesson in lessons for item in lesson['items']]
assert [lesson['lesson'] for lesson in lessons] == list(range(7, 13))
assert len(items) == 11 and sum(i['type'] == 'pattern' for i in items) == 10
assert all(len(i['examples']) == 2 for i in items)
assert len({i['id'] for i in items}) == len(items)

sections = []
for lesson in lessons:
    cards = []
    for item in lesson['items']:
        badge = '學習重點' if item['level'] == 'main' else '延伸練習'
        examples = []
        for index, example in enumerate(item['examples'], 1):
            if item['type'] == 'revision':
                body = f'<p class="before"><span>原句</span>{e(example["before"])}</p><p class="after"><span>修改後</span>{e(example["after"])}</p><p class="reason">{e(example["reason"])}</p>'
            else:
                pattern = '(' + '|'.join(re.escape(k) for k in sorted(item['keywords'], key=len, reverse=True)) + ')'
                body = '<p>' + ''.join('<strong>' + e(part) + '</strong>' if part in item['keywords'] else e(part) for part in re.split(pattern, example)) + '</p>'
            examples.append(f'<li><span class="example-number">例 {index}</span><div>{body}</div></li>')
        cards.append(f'''<article class="pattern-card" id="{e(item['id'])}" aria-labelledby="title-{e(item['id'])}">
  <div class="card-meta"><span class="badge {e(item['level'])}">{badge}</span><span>{e(item['category'])}</span></div>
  <h3 id="title-{e(item['id'])}">{e(item['title'])}</h3>
  <div class="explanation"><h4>用簡單的話說</h4><p>{e(item['explanation'])}</p></div>
  <p class="tip"><b>小提醒</b>{e(item['tip'])}</p>
  <div class="examples"><h4>{'修句示範' if item['type'] == 'revision' else '生活例句'}</h4><ol>{''.join(examples)}</ol></div>
</article>''')
    sources = ' · '.join(f'<a href="{e(source["url"], quote=True)}" target="_blank" rel="noopener noreferrer">{e(source["title"])}</a>' for source in lesson['sources'])
    sections.append(f'''<section class="lesson" id="lesson-{lesson['lesson']}" data-lesson="{lesson['lesson']}" aria-labelledby="lesson-title-{lesson['lesson']}">
<header class="lesson-head"><span class="lesson-number" aria-hidden="true">{lesson['lesson']:02d}</span><div><p class="eyebrow">第 {lesson['lesson']} 課</p><h2 id="lesson-title-{lesson['lesson']}">{e(lesson['title'])}</h2></div></header>
<p class="lesson-focus">{e(lesson['focus'])}</p><div class="cards">{''.join(cards)}</div><p class="lesson-sources">本課參考：{sources}</p></section>''')
nav = ''.join(f'<button type="button" data-lesson-filter="{l["lesson"]}" aria-pressed="false">第 {l["lesson"]} 課</button>' for l in lessons)
page = '''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#51439a">
<meta name="description" content="康軒國語四上第7～12課句型學習：10個句型的國小程度白話解釋與20個原創例句，另有2個修句練習。分清學習重點與延伸練習。">
<title>句型小書房｜康軒國語四上 7～12 課</title>
<style>
:root{color-scheme:light;--ink:#28243c;--muted:#625f74;--purple:#51439a;--dark:#34266d;--tint:#efecfb;--border:#dfdce9;--bg:#f7f7fc}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:24px}body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif;font-size:18px;line-height:1.85}h1,h2,h3,h4,p{margin:0}a{color:var(--purple);text-underline-offset:4px}button,input{font:inherit}button{cursor:pointer}a:focus-visible,button:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #b57b0a;outline-offset:4px}.wrap{width:min(1120px,calc(100% - 48px));margin-inline:auto}.topbar{background:#fff;border-bottom:1px solid var(--border)}.topbar .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-block:19px}.brand{display:flex;gap:11px;align-items:center;font-weight:800;font-size:20px;letter-spacing:.05em}.brand-mark{display:grid;place-items:center;width:39px;height:39px;border-radius:12px;background:var(--purple);color:white;font-family:serif;font-size:25px}.topnav{display:flex;gap:18px;flex-wrap:wrap;font-size:15px}.topnav a{color:var(--muted);text-decoration:none}.topnav a:hover{text-decoration:underline}.hero{padding-block:49px 28px;display:grid;grid-template-columns:1fr auto;gap:30px;align-items:center}.eyebrow{color:var(--purple);font-weight:750;font-size:14px;letter-spacing:.06em}.hero h1{font-size:clamp(32px,4.5vw,46px);line-height:1.5;letter-spacing:.025em;margin:9px 0 16px}.hero h1 span{color:var(--purple)}.intro{color:var(--muted);font-size:18px;max-width:750px}.sentence-art{width:210px;display:grid;gap:13px;padding:12px}.sentence-art span{background:var(--tint);color:var(--purple);padding:10px 19px;border-radius:12px;font-size:23px;font-weight:750;transform:rotate(-5deg)}.sentence-art span:nth-child(2){margin-left:30px;background:#fff0ce;color:#8a570d;transform:rotate(5deg)}.stats{display:flex;gap:9px;flex-wrap:wrap;margin-top:21px}.stats span{font-size:14px;background:#fff;border:1px solid var(--border);border-radius:99px;padding:4px 12px;color:var(--muted)}.stats b{font-size:17px;color:var(--purple);margin-right:4px}.notice{border-left:3px solid #b9acdf;padding:2px 0 2px 15px;color:var(--muted);font-size:15px;margin-bottom:29px}.notice b{color:var(--ink)}.controls{background:#fff;border:1px solid var(--border);border-radius:16px;padding:20px;margin-bottom:31px}.lesson-nav{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}.lesson-nav button{min-height:44px;border:1px solid var(--border);background:#fff;color:var(--purple);padding:8px 15px;border-radius:9px;font-size:15px;font-weight:700}.lesson-nav button[aria-pressed="true"]{color:#fff;background:var(--purple);border-color:var(--purple)}.tools{display:flex;gap:12px;align-items:end}.search-wrap{flex:1;min-width:0}.search-wrap label{display:block;font-size:14px;color:var(--muted);margin-bottom:5px;font-weight:700}.search-field{display:flex;border:1px solid #c8c3d9;border-radius:10px;align-items:center;padding:0 7px 0 13px}input[type="search"]{background:transparent;border:0;color:var(--ink);padding:10px 0;min-height:47px;font-size:16px;width:100%;min-width:0}input[type="search"]::-webkit-search-cancel-button{display:none}.clear,.print{border-radius:8px;font-size:14px;color:var(--purple);border:0;background:var(--tint);padding:6px 10px;flex-shrink:0}.clear{min-height:35px}.print{min-height:49px;padding:10px 15px;border:1px solid #c8c3d9;background:white;font-weight:700}.view-options{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:13px;color:var(--muted);font-size:14px}.view-options label{display:flex;align-items:center;gap:7px;cursor:pointer}.view-options input{accent-color:var(--purple);width:17px;height:17px}.lesson{margin-bottom:43px;scroll-margin-top:24px}.lesson-head{display:flex;gap:14px;align-items:center}.lesson-number{display:grid;place-items:center;width:54px;height:54px;background:var(--tint);color:var(--purple);font-weight:800;font-size:25px;border-radius:15px;flex-shrink:0}.lesson-head h2{font-size:26px;line-height:1.5}.lesson-focus{color:var(--muted);font-size:16px;margin:13px 0 19px}.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-items:start}.pattern-card{background:#fff;border:1px solid var(--border);border-radius:19px;padding:27px;overflow-wrap:anywhere;scroll-margin-top:24px}.card-meta{display:flex;gap:11px;align-items:center;flex-wrap:wrap;color:var(--muted);font-size:14px;margin-bottom:13px}.badge{padding:2px 9px;border-radius:6px;font-size:13px;font-weight:750}.badge.main{background:#e5f1eb;color:#17624f}.badge.extra{background:#fff0d5;color:#85510c}.pattern-card h3{font-size:26px;line-height:1.65;color:var(--dark);letter-spacing:.02em;margin-bottom:17px}.pattern-card h4{font-size:14px;font-weight:750;color:var(--purple);margin-bottom:5px}.explanation{background:var(--tint);padding:16px 18px;border-radius:12px}.explanation p{font-size:18px;color:#352c58;line-height:1.9}.tip{font-size:15px;line-height:1.8;color:var(--muted);margin:15px 0 21px}.tip b{color:var(--purple);margin-right:8px}.examples{border-top:1px solid #eceaf1;padding-top:17px}.examples h4{color:var(--muted)}.examples ol{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:16px}.examples li{display:grid;grid-template-columns:34px minmax(0,1fr);gap:9px;align-items:start;font-size:18px}.example-number{font-size:13px;color:#85510c;background:#fff0d5;border-radius:6px;text-align:center;margin-top:4px;line-height:1.9}.examples strong{color:var(--purple);font-weight:750;text-decoration:underline;text-decoration-thickness:3px;text-decoration-color:#d3c8ee;text-underline-offset:4px}.before,.after{font-size:17px}.before{color:var(--muted);margin-bottom:5px}.before span,.after span{display:inline-block;font-size:13px;font-weight:700;margin-right:8px}.after{color:#17624f;font-weight:650}.reason{font-size:15px;color:var(--muted);margin-top:8px;line-height:1.8}.lesson-sources{font-size:14px;color:var(--muted);margin-top:14px}.lesson-sources a{color:var(--muted)}.legend{display:flex;gap:18px;flex-wrap:wrap;font-size:14px;margin-bottom:22px;color:var(--muted)}.legend span{display:flex;align-items:center;gap:7px}.sources{border:1px solid var(--border);border-radius:16px;background:#fff;padding:21px 24px;font-size:15px;scroll-margin-top:24px}.sources summary{font-size:17px;font-weight:750;color:var(--dark);cursor:pointer}.sources p{margin-top:14px;color:var(--muted)}.empty{padding:32px;text-align:center;border:1px dashed #b9acdf;border-radius:16px;background:#fff;margin-bottom:30px}.empty h2{font-size:22px}.empty p{font-size:16px;color:var(--muted);margin:9px 0 17px}.empty button{background:var(--purple);color:#fff;border:0;border-radius:9px;padding:10px 18px;font-size:16px}.footer{display:flex;justify-content:space-between;gap:15px;flex-wrap:wrap;margin:28px 0 35px;font-size:14px;color:var(--muted)}.skip-link{position:absolute;left:15px;top:-100px;background:#fff;padding:10px 18px;z-index:5}.skip-link:focus{top:10px}.controls{display:none}.js-ready .controls{display:block}.examples-hidden .examples{display:none}[hidden]{display:none!important}
@media(max-width:760px){.hero{grid-template-columns:1fr;padding-top:32px}.sentence-art{display:none}.wrap{width:calc(100% - 32px)}.cards{grid-template-columns:1fr}.pattern-card{padding:24px}.hero h1{font-size:35px}.intro{font-size:17px}.lesson-head h2{font-size:23px}.topbar .wrap{padding-block:15px}.brand{font-size:18px}.topnav{font-size:14px;gap:14px}.controls{padding:17px}.lesson-nav{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px}.lesson-nav button{padding:7px 4px;font-size:14px}.pattern-card h3{font-size:25px}.notice{font-size:14px}.sources{padding:19px 21px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{body{background:white;color:#000;font-size:11pt}.wrap{width:100%}.topbar,.controls,.sentence-art,.notice,.legend,.footer,.lesson-sources,.empty,.skip-link{display:none!important}.hero{display:block;padding:0 0 17px}.hero h1{font-size:23pt;margin:4px 0}.hero h1 br{display:none}.intro{font-size:11pt}.stats{margin-top:8px}.stats span{border:0;padding:0 14px 0 0;font-size:10pt}.lesson[hidden],.pattern-card[hidden]{display:block!important}.lesson{margin-bottom:23px}.lesson-head{break-after:avoid}.lesson-head h2{font-size:17pt}.lesson-number{width:38px;height:38px;border:1px solid #bbb;border-radius:8px;background:white;font-size:17pt}.lesson-focus{font-size:10pt;margin:8px 0 12px}.cards{display:block;columns:2;column-gap:14px}.pattern-card{display:block;break-inside:avoid;page-break-inside:avoid;padding:14px;border-radius:8px;margin-bottom:15px;border-color:#aaa}.pattern-card h3{font-size:16pt;margin-bottom:9px}.card-meta{font-size:9pt;margin-bottom:6px}.badge{font-size:8pt}.explanation{background:#fff;border:1px solid #ddd;padding:9px 11px}.explanation h4,.examples h4{font-size:9pt}.explanation p,.examples li,.before,.after{font-size:11pt;line-height:1.7}.tip,.reason{font-size:9pt;line-height:1.7}.tip{margin:9px 0 12px}.examples{padding-top:10px}.examples ol{gap:10px;margin-top:8px}.examples li{grid-template-columns:28px 1fr;gap:6px}.example-number{font-size:8pt}.examples-hidden .examples{display:block}.sources{border:0;padding:0;font-size:9pt}.sources summary{font-size:12pt}.sources p{margin-top:9px}@page{size:A4;margin:14mm}}
</style>
</head>
<body>
<a class="skip-link" href="#learning">跳到句型學習區</a>
<header class="topbar"><div class="wrap"><div class="brand"><span class="brand-mark" aria-hidden="true">句</span>句型小書房</div><nav class="topnav" aria-label="學習導覽"><a href="./index.html">學習首頁</a><a href="./idioms.html">成語小書房</a></nav></div></header>
<main class="wrap">
<section class="hero" aria-labelledby="page-title"><div><p class="eyebrow">國語 · 康軒四上第 7～12 課</p><h1 id="page-title">想說的話，<br><span>一句一句說清楚。</span></h1><p class="intro">先讀簡單的說明，再看兩個生活例句。<br>想想前後兩句有什麼關係，也試著說一句自己的句子！</p><div class="stats"><span><b>10</b>個句型</span><span><b>20</b>個生活例句</span><span><b>2</b>個修句練習</span></div></div><div class="sentence-art" aria-hidden="true"><span>沒想到……</span><span>竟然……</span></div></section>
<aside class="notice"><b>給家長的小提醒：</b>每課重點不同，第 9 課主要練習修改用詞；第 10 課的短句仿寫屬補充。頁面分別標示「學習重點」與「延伸練習」，並附上公開教學來源。<a href="#sources">查看整理說明</a></aside>
<div class="controls"><nav class="lesson-nav" aria-label="句型課次"><button type="button" data-lesson-filter="all" aria-pressed="true">全部課次</button>__NAV__</nav><div class="tools"><div class="search-wrap"><label for="search">找句型，也可以找說明或例句</label><div class="search-field"><input type="search" id="search" placeholder="試試「以免」或「目的」" autocomplete="off"><button type="button" class="clear" id="clear" hidden>清除</button></div></div><button type="button" class="print" id="print">列印六課</button></div><div class="view-options"><p id="results" role="status" aria-live="polite">10 個句型＋1 項修句活動</p><label><input type="checkbox" id="show-examples" checked>顯示例句</label></div></div>
<div class="legend"><span><b class="badge main">學習重點</b>教學資料明列的句型或修句重點</span><span><b class="badge extra">延伸練習</b>由課文或教學整理補充的練習</span></div>
<div id="learning">__SECTIONS__</div>
<section class="empty" id="empty" hidden><h2>還沒找到這個字</h2><p>試著縮短關鍵字，或清除搜尋看看全部內容。</p><button type="button" id="reset">顯示全部內容</button></section>
<details class="sources" id="sources"><summary>資料來源與整理說明</summary><p>本頁沿用康軒國語四上第 7 課〈美味的一堂課〉至第 12 課〈老鞋匠和小精靈〉的編排。各課下方附有公開教學資料連結；這些資料並非康軒官方逐字核定版本，學校的實際練習範圍請對照所使用的課本與習作。</p><p>「學習重點」依公開語文讀寫統整表整理：第 7 課為轉折句型，第 8 課為假設句型，第 9 課為修改用詞，第 11 課為目的句型，第 12 課為選擇句型。第 10 課未在該表列出固定連接詞句型，因此以教學整理中的短句仿寫補充，標為「延伸練習」。</p><p>全頁共 10 個句型，其中「假如」與「如果」合併為一個句型的兩種說法；另有 1 項修改用詞活動。每個句型有 2 個原創例句，共 20 句；修句活動提供 2 組原句、修改後的句子與理由。</p><p>白話解釋、提醒、生活例句與修句示範均為本站另行撰寫，並非教材原句。整理日期：2026 年 12 月 10 日。可離線開啟；未啟用 JavaScript 時仍可閱讀全部內容。</p></details>
<footer class="footer"><p>讀懂意思，再試著說一句自己的話。</p><a href="#page-title">回到頁首</a></footer>
</main>
<script>
(() => {
  'use strict';
  const search = document.getElementById('search');
  const clear = document.getElementById('clear');
  const status = document.getElementById('results');
  const buttons = [...document.querySelectorAll('[data-lesson-filter]')];
  const records = [...document.querySelectorAll('.lesson')].map(section => ({section, cards:[...section.querySelectorAll('.pattern-card')].map(card => ({card, text:card.textContent.replace(/\\s+/g,'').toLocaleLowerCase('zh-TW')}))}));
  const empty = document.getElementById('empty');
  let selected = 'all';
  function render() {
    const query = search.value.trim().replace(/\\s+/g,'').toLocaleLowerCase('zh-TW');
    let count = 0;
    records.forEach(({section,cards}) => {
      let visible = 0;
      cards.forEach(({card,text}) => {
        const match = (query || selected === 'all' || section.dataset.lesson === selected) && (!query || text.includes(query));
        card.hidden = !match;
        if (match) {count++;visible++;}
      });
      section.hidden = visible === 0;
    });
    buttons.forEach(button => button.setAttribute('aria-pressed',String(button.dataset.lessonFilter === (query ? 'all' : selected))));
    status.textContent = query ? `搜尋結果：${count} 項（全六課）` : selected === 'all' ? '10 個句型＋1 項修句活動' : `第 ${selected} 課 · ${count} 項學習內容`;
    clear.hidden = !search.value;
    empty.hidden = count > 0;
  }
  function updateHash() {
    try {history.replaceState(null,'',location.pathname + location.search + (selected === 'all' ? '#all' : '#lesson-' + selected));} catch (_) {}
  }
  function readHash() {
    const match = location.hash.match(/^#lesson-(7|8|9|10|11|12)$/);
    if (match) selected = match[1];
    else if (location.hash === '#all') selected = 'all';
    else {
      const card = document.getElementById(location.hash.slice(1));
      if (card && card.classList.contains('pattern-card')) selected = card.closest('.lesson').dataset.lesson;
    }
    if (location.hash === '#sources') document.getElementById('sources').open = true;
    render();
  }
  buttons.forEach(button => button.addEventListener('click',()=>{selected=button.dataset.lessonFilter;search.value='';updateHash();render();}));
  search.addEventListener('input',render);
  clear.addEventListener('click',()=>{search.value='';render();search.focus();});
  document.getElementById('reset').addEventListener('click',()=>{selected='all';search.value='';updateHash();render();search.focus();});
  document.getElementById('show-examples').addEventListener('change',event=>document.body.classList.toggle('examples-hidden',!event.target.checked));
  let sourcesWereOpen = false;
  window.addEventListener('beforeprint',()=>{const sources=document.getElementById('sources');sourcesWereOpen=sources.open;sources.open=true;});
  window.addEventListener('afterprint',()=>{document.getElementById('sources').open=sourcesWereOpen;});
  document.getElementById('print').addEventListener('click',()=>window.print());
  document.querySelector('a[href="#sources"]').addEventListener('click',()=>document.getElementById('sources').open=true);
  window.addEventListener('hashchange',readHash);
  document.documentElement.classList.add('js-ready');
  readHash();
})();
</script>
</body>
</html>
'''
page = page.replace('__NAV__', nav).replace('__SECTIONS__', ''.join(sections))
(ROOT / 'sentence-patterns.html').write_text(page, encoding='utf-8')
print('Built sentence-patterns.html: 10 patterns, 20 examples, 2 revision exercises.')
