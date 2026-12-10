"""Build a standalone, offline-readable HTML page from the curated idiom data."""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parents[1]
e = html.escape

PAGE = '''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#51439a">
<meta name="description" content="康軒版國語四年級__TERM__學期第__RANGE__課，36個成語、__DEFINITION__、國小程度的白話解釋與72個原創例句。支援課次切換、搜尋與列印。">
<title>成語小書房｜康軒國語四__TERM__ __RANGE__ 課</title>
<style>
:root{color-scheme:light;--purple:#51439a;--purple-dark:#34266d;--purple-light:#efecfb;--ink:#26233a;--muted:#625f74;--border:#dfdce9;--paper:#fff;--orange:#f1b64d;--bg:#f7f7fc}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:28px}body{margin:0;color:var(--ink);background:var(--bg);font-family:system-ui,-apple-system,"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif;font-size:18px;line-height:1.85}a{color:var(--purple);text-underline-offset:4px}button,input{font:inherit}button,a,input{touch-action:manipulation}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #be6d09;outline-offset:4px}p,h1,h2,h3,h4{margin:0}button{transition:background .15s}.wrap{width:min(1200px,calc(100% - 64px));margin-inline:auto}.topbar{background:white;border-bottom:1px solid var(--border)}.topbar .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;padding-block:19px}.brand{display:flex;align-items:center;gap:11px;font-weight:800;font-size:20px;letter-spacing:.06em}.brand-mark{width:39px;height:39px;border-radius:12px;display:grid;place-items:center;color:white;background:var(--purple);font-family:serif;font-size:25px}.back-link{font-size:15px;text-decoration:none;color:var(--muted)}.back-link:hover{text-decoration:underline}.hero{display:grid;grid-template-columns:1fr 280px;gap:40px;align-items:center;padding-block:52px 28px}.eyebrow{font-size:14px;letter-spacing:.08em;color:var(--purple);font-weight:750}.hero h1{font-size:clamp(32px,4.3vw,49px);line-height:1.45;letter-spacing:.035em;margin:10px 0 16px}.hero h1 span{color:var(--purple)}.hero .intro{max-width:690px;color:var(--muted);line-height:1.9}.hero-art{position:relative;width:246px;height:226px;justify-self:center}.book{position:absolute;border:2px solid var(--purple-dark);border-radius:9px 20px 20px 9px;width:196px;height:139px;transform:rotate(-9deg);left:12px;top:30px;background:#ddd6fa;box-shadow:6px 8px 0 var(--purple-dark);display:flex;align-items:center;justify-content:center;gap:5px}.book:before{content:"";height:100%;width:20px;border-right:2px solid var(--purple-dark);position:absolute;left:0;background:#c1b4ed;border-radius:7px 0 0 7px}.book span{font-family:serif;font-weight:800;font-size:36px;color:var(--purple-dark);padding:0 3px}.book-line{position:absolute;width:140px;height:9px;background:white;border:2px solid var(--purple-dark);border-radius:3px;left:40px;bottom:35px;transform:rotate(-9deg)}.art-star{position:absolute;right:2px;top:4px;font-size:47px;line-height:1;color:#b36a08;transform:rotate(12deg)}.art-note{position:absolute;right:0;bottom:13px;padding:9px 14px;background:var(--orange);border:2px solid var(--purple-dark);border-radius:11px;transform:rotate(6deg);font-weight:800;font-size:16px}.stats{display:flex;gap:9px;flex-wrap:wrap;margin-top:22px}.stat{display:inline-flex;align-items:center;gap:7px;padding:5px 13px;background:white;border:1px solid var(--border);border-radius:99px;font-size:14px;color:var(--muted)}.stat b{color:var(--purple);font-size:17px}.source-notice{font-size:15px;line-height:1.8;color:var(--muted);border-left:3px solid #b9acdF;padding:2px 0 2px 15px;margin-bottom:36px}.source-notice strong{color:var(--ink)}.layout{display:grid;grid-template-columns:212px minmax(0,1fr);align-items:start;gap:34px}.sidebar{position:sticky;top:24px}.nav-label{font-size:14px;color:var(--muted);margin:0 0 12px;font-weight:700}.lesson-nav{display:flex;flex-direction:column;gap:7px}.lesson-button{display:flex;flex-direction:column;align-items:flex-start;border:1px solid transparent;background:transparent;color:var(--muted);border-radius:12px;padding:11px 15px;line-height:1.65;min-height:48px;text-align:left}.lesson-button span{font-size:16px;font-weight:750}.lesson-button small{font-size:14px}.lesson-button:hover{background:#eeecf6}.lesson-button[aria-pressed="true"]{background:var(--purple);border-color:var(--purple);color:white}.sidebar-tip{font-size:14px;border-top:1px solid var(--border);padding:18px 4px;margin-top:21px;color:var(--muted)}.sidebar-tip b{display:block;color:var(--purple);margin-bottom:4px}.toolbar{display:flex;gap:12px;align-items:center;margin-bottom:12px}.search-box{flex:1;position:relative}.search-box label{display:block;font-size:14px;font-weight:700;margin-bottom:6px;color:var(--muted)}.search-field{display:flex;align-items:center;border:1px solid #c8c3d9;border-radius:12px;background:white;padding:0 8px 0 14px}.search-field:focus-within{border-color:var(--purple);box-shadow:0 0 0 2px #51439a20}.search-icon{font-size:24px;color:var(--purple);margin-right:9px;line-height:1}input[type="search"]{width:100%;min-width:0;border:0;background:transparent;padding:12px 0;color:var(--ink);outline:none;min-height:49px;font-size:16px}input[type="search"]::placeholder{color:#777286}input[type="search"]::-webkit-search-cancel-button{display:none}.clear-button{border:0;color:var(--purple);background:var(--purple-light);font-size:14px;border-radius:8px;padding:6px 10px;min-height:36px;flex-shrink:0}.print-button{align-self:end;min-height:51px;background:white;border:1px solid #c8c3d9;border-radius:12px;color:var(--purple);padding:9px 15px;font-size:15px;font-weight:700}.print-button:hover{background:var(--purple-light)}.view-options{display:flex;align-items:center;justify-content:space-between;gap:15px;font-size:14px;color:var(--muted);margin-bottom:24px}.view-options label{display:inline-flex;gap:7px;align-items:center;cursor:pointer}.view-options input{accent-color:var(--purple);width:17px;height:17px}.lesson{margin-bottom:46px;scroll-margin-top:24px}.lesson-head{display:flex;align-items:center;gap:14px;margin-bottom:21px}.lesson-number{height:55px;width:55px;flex-shrink:0;background:var(--purple-light);color:var(--purple);display:grid;place-items:center;font-size:25px;font-weight:800;border-radius:16px}.lesson-head .eyebrow{font-size:13px;letter-spacing:.06em}.lesson-head h2{font-size:25px;line-height:1.5}.lesson-source{font-size:13px;margin-left:auto;white-space:nowrap;align-self:end;padding-bottom:4px;color:var(--muted)}.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-items:stretch}.card{background:white;border:1px solid var(--border);border-radius:20px;padding:25px 25px 26px;box-shadow:0 3px 9px #30275403;scroll-margin-top:24px;overflow-wrap:anywhere}.card-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:5px}.item-number{font-size:13px;letter-spacing:.07em;color:var(--muted);font-weight:650}.mini-label{font-size:12px;color:var(--purple);background:var(--purple-light);border-radius:5px;padding:1px 7px}.card h3{font-family:"Noto Serif TC","Songti TC","PMingLiU",serif;font-size:31px;line-height:1.6;letter-spacing:.13em;font-weight:800;color:var(--purple-dark);margin-bottom:15px}.card h4{font-size:13px;font-weight:750;letter-spacing:.035em;margin-bottom:5px}.textbook{padding-bottom:17px;border-bottom:1px solid #eceaf1}.textbook h4{color:var(--muted)}.textbook h4 a{font-weight:500;font-size:12px;margin-left:7px}.textbook p{font-size:16px;line-height:1.85;color:#575165}.plain{padding:16px 17px;background:#f2effb;border-radius:12px;margin:18px 0}.plain h4{color:var(--purple);font-size:14px}.plain h4 span{margin-right:2px}.plain p{font-size:18px;line-height:1.85;color:#352c58}.examples h4{color:var(--muted);font-size:14px}.examples ol{list-style:none;counter-reset:example;margin:8px 0 0;padding:0}.examples li{counter-increment:example;position:relative;padding-left:28px;font-size:17px;line-height:1.9;margin:0 0 12px}.examples li:last-child{margin-bottom:0}.examples li:before{content:counter(example);position:absolute;left:0;top:5px;height:20px;width:20px;line-height:20px;text-align:center;border-radius:50%;background:#fff1d5;color:#8a570d;font-size:12px;font-weight:750}.examples strong{font-weight:750;color:var(--purple-dark);text-decoration:underline;text-decoration-color:#c8b9f0;text-decoration-thickness:3px;text-underline-offset:4px}.examples-hidden .examples{display:none}.empty{background:white;text-align:center;border:1px dashed #b7accf;border-radius:16px;padding:36px 20px;margin:24px 0}.empty h2{font-size:22px}.empty p{color:var(--muted);font-size:16px;margin:8px 0 18px}.empty button{border:0;border-radius:10px;padding:10px 18px;background:var(--purple);color:white;font-size:16px}.sources{background:white;border:1px solid var(--border);border-radius:18px;margin:12px 0 20px;padding:22px 26px;font-size:15px;scroll-margin-top:24px}.sources summary{cursor:pointer;font-weight:750;font-size:17px;color:var(--purple-dark)}.sources-content{padding-top:16px}.sources p{color:var(--muted);margin-bottom:14px}.sources ul{padding-left:21px;margin:14px 0}.sources li{margin-bottom:10px}.sources li span{display:block;font-size:13px;color:var(--muted)}.sources .version{border-top:1px solid var(--border);padding-top:14px;margin-top:18px}.footer{display:flex;justify-content:space-between;gap:20px;margin:29px 0 40px;font-size:14px;color:var(--muted)}.footer a{color:var(--muted)}.skip-link{position:absolute;left:16px;top:-100px;background:white;padding:10px 20px;z-index:10}.skip-link:focus{top:10px}.no-script{padding:15px 18px;border-radius:12px;background:#fff1d5;margin-bottom:20px;font-size:16px}.js-controls{display:none}.js-ready .js-controls{display:flex}[hidden]{display:none!important}
@media(min-width:1000px){.card{display:flex;flex-direction:column}.plain{flex:1}.textbook{min-height:114px}}
@media(max-width:1040px){.wrap{width:calc(100% - 40px)}.layout{grid-template-columns:173px minmax(0,1fr);gap:24px}.card{padding:22px 21px}.hero{grid-template-columns:1fr 220px}.hero-art{transform:scale(.85)}.lesson-head h2{font-size:23px}.lesson-source{display:none}.card h3{font-size:29px;letter-spacing:.09em}}
@media(max-width:800px){.hero{grid-template-columns:1fr 180px;gap:0;padding-top:34px}.hero-art{transform:scale(.7);transform-origin:right center;width:220px;margin-left:-50px}.hero h1{font-size:36px}.layout{grid-template-columns:1fr;gap:0}.sidebar{position:static;margin-bottom:24px}.nav-label,.sidebar-tip{display:none}.lesson-nav{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.lesson-button{border:1px solid var(--border);background:white;align-items:center;text-align:center;padding:9px 7px;min-height:48px;justify-content:center}.lesson-button small{display:none}.lesson-button span{font-size:16px}.source-notice{margin-bottom:26px}.cards{gap:17px}.lesson-head h2{font-size:25px}.hero .intro{font-size:17px}.hero h1{margin-top:7px}.sources{padding:20px 22px}}
@media(max-width:560px){.wrap{width:calc(100% - 32px)}.topbar .wrap{padding-block:15px}.brand{font-size:18px;gap:8px}.back-link{font-size:14px}.brand-mark{width:34px;height:34px;font-size:22px}.hero{display:block;padding-block:32px 24px}.hero-art{display:none}.hero h1{font-size:35px}.hero .intro{font-size:17px}.stat{font-size:13px;padding:3px 10px}.stat b{font-size:16px}.source-notice{font-size:14px}.cards{grid-template-columns:1fr}.card{padding:24px}.card h3{font-size:32px;letter-spacing:.12em}.lesson-head{gap:12px}.lesson-head h2{font-size:23px}.lesson-number{width:49px;height:49px;font-size:23px}.toolbar{gap:8px}.print-button{font-size:14px;padding:8px 10px}.search-field{padding-left:11px}input[type="search"]{font-size:16px}.search-icon{display:none}.view-options{font-size:13px;gap:8px;margin-bottom:23px}.footer{flex-direction:column;gap:4px;margin-top:22px}.sources summary{font-size:16px}.plain p{font-size:18px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}button{transition:none}}
@media print{body{background:white;font-size:11pt;line-height:1.6;color:#000}.wrap{width:100%;max-width:none}.topbar,.hero-art,.sidebar,.toolbar,.view-options,.source-notice,.lesson-source,.footer,.empty,.no-script,.skip-link{display:none!important}.hero{display:block;padding:0 0 18px}.hero h1{font-size:24pt;margin:4px 0}.hero .intro{font-size:11pt}.hero h1 br{display:none}.stats{margin-top:8px}.stat{border:0;padding:0 14px 0 0;font-size:10pt}.layout{display:block}.lesson[hidden],.card[hidden]{display:block!important}.lesson{margin:0 0 24px}.lesson-head{margin:0 0 12px;break-after:avoid}.lesson-head h2{font-size:17pt}.lesson-number{font-size:18pt;width:38px;height:38px;border:1px solid #ccc;background:white}.cards{display:block;columns:2;column-gap:16px}.card{display:block;break-inside:avoid;page-break-inside:avoid;box-shadow:none;padding:14px;margin-bottom:16px;border:1px solid #aaa;border-radius:8px}.card h3{font-size:21pt;margin-bottom:7px}.card-top{margin-bottom:0}.mini-label{display:none}.textbook{min-height:0;padding-bottom:8px}.textbook h4,.plain h4,.examples h4{font-size:9pt}.textbook h4 a{display:none}.textbook p{font-size:10pt}.plain{padding:8px 10px;margin:10px 0;border:1px solid #ddd;background:white}.plain p,.examples li{font-size:11pt;line-height:1.7}.examples-hidden .examples{display:block}.examples li{padding-left:23px;margin-bottom:8px}.examples li:before{font-size:9pt;top:3px;width:17px;height:17px;line-height:17px}.sources{border:0;padding:0;font-size:9pt}.sources-content{display:block!important}.sources summary{font-size:12pt}.sources a{color:black}.sources li span{font-size:8pt}.sources .version{margin-top:10px}a{color:inherit}h2,h3{color:#000!important}@page{size:A4;margin:14mm}}
</style>
</head>
<body>
<a class="skip-link" href="#learning">跳到成語學習區</a>
<header class="topbar"><div class="wrap"><div class="brand"><span class="brand-mark" aria-hidden="true">語</span>成語小書房</div><nav aria-label="學習導覽" class="back-link"><a class="back-link" href="./index.html">學習首頁</a> · <a class="back-link" href="./sentence-patterns.html">四上句型</a>__SIBLING__</nav></div></header>
<main class="wrap">
<section class="hero" aria-labelledby="page-title"><div><p class="eyebrow">康軒版國語 · 四年級__TERM__學期 · 第 __RANGE__ 課</p><h1 id="page-title">四個字的意思，<br><span>用生活讀懂。</span></h1><p class="intro">先讀釋義，再用簡單的話想一想。<br>每個成語都有兩個生活例句，讀懂之後，也試著說一句！</p><div class="stats"><span class="stat"><b>6</b>課一起學</span><span class="stat"><b>36</b>個成語</span><span class="stat"><b>72</b>個生活例句</span></div></div><div class="hero-art" aria-hidden="true"><span class="art-star">✦</span><div class="book"><span>成</span><span>語</span></div><div class="book-line"></div><span class="art-note">今天，又懂了一點！</span></div></section>
__NOTICE__
<div class="layout"><aside class="sidebar" aria-label="課次選擇"><p class="nav-label">今天想讀哪一課？</p><nav class="lesson-nav" aria-label="成語課次"><button type="button" class="lesson-button" data-filter="all" aria-pressed="true"><span>全部課次</span><small>36 個成語，一起複習</small></button>__NAV__</nav><p class="sidebar-tip"><b>試試這樣學</b>讀懂一個成語，<br>用自己的生活造一句。<br>能說出來，就更記得住。</p></aside>
<div id="learning"><noscript><p class="no-script">下方已完整列出六課內容，可直接閱讀。開啟 JavaScript 後，可使用搜尋與課次切換。</p></noscript>
<div class="toolbar js-controls"><div class="search-box"><label for="search">找成語，也可以找例句裡的字</label><div class="search-field"><span class="search-icon" aria-hidden="true">⌕</span><input id="search" type="search" placeholder="試試「合作」或「心」" autocomplete="off"><button type="button" class="clear-button" id="clear-search" hidden>清除</button></div></div><button type="button" class="print-button" id="print">列印六課</button></div>
<div class="view-options js-controls"><p id="result-count" role="status" aria-live="polite">共 36 個成語</p><label><input type="checkbox" id="show-examples" checked>顯示生活例句</label></div>
<div id="lessons">__SECTIONS__</div>
<section class="empty" id="empty" hidden><h2>還沒找到這個字</h2><p>試著縮短關鍵字，或清除搜尋，再看看其他成語。</p><button type="button" id="reset">顯示全部成語</button></section>
<details class="sources" id="sources"><summary>資料來源與版本說明</summary><div class="sources-content">__SOURCE_NOTES__</div></details>
<footer class="footer"><p>慢慢讀，想一想，再說一句自己的例句。</p><a href="#page-title">回到頁首</a></footer>
</div></div>
</main>
<script>
(() => {
  'use strict';
  const search = document.getElementById('search');
  const clear = document.getElementById('clear-search');
  const status = document.getElementById('result-count');
  const buttons = Array.from(document.querySelectorAll('[data-filter]'));
  const sections = Array.from(document.querySelectorAll('.lesson'));
  const empty = document.getElementById('empty');
  const records = sections.map(section => ({section, cards: Array.from(section.querySelectorAll('.card')).map(card => ({card, text: card.textContent.replace(/\\s+/g, '').toLocaleLowerCase('zh-TW')}))}));
  let selected = '__FIRST__';
  function apply() {
    const query = search.value.trim().replace(/\\s+/g, '').toLocaleLowerCase('zh-TW');
    let count = 0;
    records.forEach(({section, cards}) => {
      let shown = 0;
      cards.forEach(({card, text}) => {
        const match = (query ? true : selected === 'all' || section.dataset.lesson === selected) && (!query || text.includes(query));
        card.hidden = !match;
        if (match) { shown++; count++; }
      });
      section.hidden = shown === 0;
    });
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === (query ? 'all' : selected))));
    clear.hidden = !search.value;
    empty.hidden = count > 0;
    status.textContent = query ? `搜尋結果：${count} 個成語（全六課）` : selected === 'all' ? '共 36 個成語 · 第 __RANGE__ 課' : `第 ${selected} 課 · 6 個成語`;
  }
  function setHash(value) {
    try { history.replaceState(null, '', location.pathname + location.search + value); } catch (_) { /* Local file readers can still use the filters. */ }
  }
  function readHash() {
    const match = location.hash.match(/^#(?:lesson-|idiom-)(__LESSON_IDS__)(?:-\\d+)?$/);
    if (match) selected = match[1];
    else if (location.hash === '#all') selected = 'all';
    else if (location.hash && location.hash !== '#sources' && location.hash !== '#page-title' && location.hash !== '#learning') selected = '__FIRST__';
    if (location.hash === '#sources') document.getElementById('sources').open = true;
    apply();
  }
  buttons.forEach(button => button.addEventListener('click', () => {
    selected = button.dataset.filter;
    search.value = '';
    setHash(selected === 'all' ? '#all' : '#lesson-' + selected);
    apply();
  }));
  search.addEventListener('input', apply);
  clear.addEventListener('click', () => { search.value = ''; apply(); search.focus(); });
  document.getElementById('reset').addEventListener('click', () => { search.value = ''; selected = 'all'; setHash('#all'); apply(); search.focus(); });
  document.getElementById('show-examples').addEventListener('change', event => document.body.classList.toggle('examples-hidden', !event.target.checked));
  let sourcesWereOpen = false;
  window.addEventListener('beforeprint', () => { const sources = document.getElementById('sources'); sourcesWereOpen = sources.open; sources.open = true; });
  window.addEventListener('afterprint', () => { document.getElementById('sources').open = sourcesWereOpen; });
  document.getElementById('print').addEventListener('click', () => window.print());
  document.querySelectorAll('a[href="#sources"]').forEach(link => link.addEventListener('click', () => { document.getElementById('sources').open = true; }));
  window.addEventListener('hashchange', readHash);
  document.documentElement.classList.add('js-ready');
  readHash();
})();
</script>
</body>
</html>
'''

UPPER_NOTICE = '<aside class="source-notice"><strong>給家長的小提醒：</strong>「教材對應釋義」依公開教學練習整理，尚未逐字核對康軒原版；白話說明與例句為本站另行撰寫。<a href="#sources">查看來源與版本</a></aside>'
UPPER_SOURCE_NOTES = '<p>本頁整理康軒版國語四上第 7～12 課的每課六個成語。課次及「教材對應釋義」參考下列公開教學練習，並非康軒官方網站，也尚未取得原版教材逐字核對。若與學校使用的講義不同，請以該版本教材為準。</p><ul>__SOURCES__</ul><p>第 7 課另以 <a href="https://wordwall.net/resource/81497590/國語/康軒四上第七課成語解釋-問答" target="_blank" rel="noopener noreferrer">Nt3551 的成語解釋練習</a>交叉確認；第 8 課另參考 <a href="https://wordwall.net/hu/resource/81267710/國語/康軒四上國語第八課成語應用" target="_blank" rel="noopener noreferrer">Nt3551 的成語應用練習</a>。</p><p class="version">課名採用第 7 課〈美味的一堂課〉至第 12 課〈老鞋匠和小精靈〉這一編排。第 12 課課名依<a href="https://digitalmaster.knsh.com.tw/test/quiz/aispeaking/ch/4-12.html" target="_blank" rel="noopener noreferrer">康軒官方語音小助教</a>標為「老鞋匠和小精靈」；部分參考練習標為「老鞋匠與小精靈」。其他年度也可能使用不同課名與課次。</p><p>「換個說法，就懂了」的白話解釋與 72 個例句均為本次另行撰寫，並非康軒教材原句。部分白話說明補充了成語常見用法，例如「門可羅雀」也可形容商店生意冷清。</p><p>整理日期：2026 年 12 月 9 日。網頁可離線閱讀，不使用外部字型或追蹤服務。</p>'

LOWER_NOTICE = (
    '<aside class="source-notice"><strong>給家長的小提醒：</strong>'
    '每課從公開練習選錄六個成語，釋義、白話說明與例句由本站撰寫。'
    '<a href="#sources">查看來源與版本</a></aside>'
)
LOWER_SOURCE_NOTES = (
    '<p>本頁採康軒版國語四下第 __RANGE__ 課的課序。課名參照'
    '<a href="https://tten.tp.edu.tw/Login/Downment?grade=4&amp;spid=7b153656-c095-40c6-a68e-ae419b06ddde&amp;subject=Consolidate#page=8"'
    ' target="_blank" rel="noopener noreferrer">臺北市清江國小 114 學年度課程計畫</a>。'
    '各課成語選自下列公開練習，請以學校發放的教材為準。</p><ul>__SOURCES__</ul>'
    '<p>釋義、白話說明與生活例句由本站撰寫。網頁可離線閱讀。</p>'
)


def build_page(lessons, filename, term, first, last, sibling=''):
    assert [lesson['lesson'] for lesson in lessons] == list(range(first, last + 1))
    assert all(len(lesson['items']) == 6 for lesson in lessons)
    items = [item for lesson in lessons for item in lesson['items']]
    assert len({item['word'] for item in items}) == 36
    assert all(
        len(item['examples']) == 2 and all(item['word'] in sentence for sentence in item['examples'])
        for item in items
    )
    definition_label = '教材對應釋義' if term == '上' else '成語釋義'
    source_aria = '釋義來源' if term == '上' else '選錄來源'
    source_label = 'Wordwall · Spe00' if term == '上' else '公開教學整理 · 聯合新聞網部落格'
    source_link_label = '成語與釋義' if term == '上' else '成語練習'
    sections = []
    for lesson in lessons:
        n = lesson['lesson']
        cards = []
        for index, item in enumerate(lesson['items'], 1):
            word = e(item['word'])
            sentences = ''.join('<li>' + e(s).replace(word, '<strong>' + word + '</strong>') + '</li>' for s in item['examples'])
            cards.append(f'''<article class="card" id="idiom-{n}-{index}" aria-labelledby="word-{n}-{index}">
          <div class="card-top"><span class="item-number">{index:02d} / 06</span><span class="mini-label">第 {n} 課</span></div>
          <h3 id="word-{n}-{index}">{word}</h3>
          <div class="textbook"><h4>{definition_label} <a href="#sources" aria-label="查看{word}的{source_aria}">來源</a></h4><p>{e(item['definition'])}</p></div>
          <div class="plain"><h4><span aria-hidden="true">✦</span> 換個說法，就懂了</h4><p>{e(item['plain'])}</p></div>
          <div class="examples"><h4>生活例句</h4><ol>{sentences}</ol></div>
        </article>''')
        sections.append(f'''<section class="lesson" id="lesson-{n}" data-lesson="{n}" aria-labelledby="lesson-title-{n}">
      <header class="lesson-head"><div class="lesson-number" aria-hidden="true">{n:02d}</div><div><p class="eyebrow">第 {n} 課 · 6 個成語</p><h2 id="lesson-title-{n}">{e(lesson['title'])}</h2></div><a class="lesson-source" href="{e(lesson['source'], quote=True)}" target="_blank" rel="noopener noreferrer">本課參考資料</a></header>
      <div class="cards">{''.join(cards)}</div>
    </section>''')

    nav = ''.join(f'<button type="button" class="lesson-button" data-filter="{l["lesson"]}" aria-pressed="false"><span>第 {l["lesson"]} 課</span><small>{e(l["title"])}</small></button>' for l in lessons)
    sources = ''.join(f'<li><a href="{e(l["source"], quote=True)}" target="_blank" rel="noopener noreferrer">第 {l["lesson"]} 課〈{e(l["title"])}〉{source_link_label}</a><span>{source_label}</span></li>' for l in lessons)

    replacements = {
        '__NOTICE__': UPPER_NOTICE if term == '上' else LOWER_NOTICE,
        '__SOURCE_NOTES__': UPPER_SOURCE_NOTES if term == '上' else LOWER_SOURCE_NOTES,
        '__TERM__': term,
        '__FIRST__': str(first),
        '__LESSON_IDS__': '|'.join(str(lesson['lesson']) for lesson in lessons),
        '__RANGE__': f'{first}～{last}',
        '__DEFINITION__': definition_label,
        '__SIBLING__': sibling,
        '__NAV__': nav,
        '__SECTIONS__': ''.join(sections),
        '__SOURCES__': sources,
    }
    page = PAGE
    for key, value in replacements.items():
        page = page.replace(key, value)
    (ROOT / filename).write_text(page, encoding='utf-8')
    print(f'Built {filename}: 6 lessons, 36 idioms, 72 original examples.')


if __name__ == '__main__':
    upper = json.loads((ROOT / 'data/idioms.json').read_text(encoding='utf-8'))
    lower = json.loads((ROOT / 'data/idioms-grade4b.json').read_text(encoding='utf-8'))
    build_page(upper, 'idioms.html', '上', 7, 12,
               ' · <a class="back-link" href="./idioms-quiz-grade4a-7.html">第 7 課測驗</a>')
    build_page(
        lower[:6], 'idioms-grade4b-1-6.html', '下', 1, 6,
        ' · <a class="back-link" href="./idioms-grade4b-7-12.html">四下 7～12 課</a>',
    )
    build_page(
        lower[6:], 'idioms-grade4b-7-12.html', '下', 7, 12,
        ' · <a class="back-link" href="./idioms-grade4b-1-6.html">四下 1～6 課</a>',
    )
