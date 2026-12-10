#!/usr/bin/env node
'use strict';
// Generate standalone quizzes from the vocabulary used by the reading pages.
const template = "<!doctype html>\n<html lang=\"zh-Hant-TW\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n<meta name=\"theme-color\" content=\"#51439a\">\n<title>四{{TERM}}成語測驗｜學習小書房</title>\n<style>\n:root{color-scheme:light;--accent:#51439a;--ink:#26233a;--muted:#625f74;--line:#d8d1e9;--light:#f0ecfa;--paper:#fff;--bg:#f7f7fc}\n*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:1.08rem/1.65 system-ui,\"Noto Sans TC\",\"PingFang TC\",\"Microsoft JhengHei\",sans-serif}a{color:var(--accent);text-underline-offset:.22em}a:focus-visible,button:focus-visible{outline:3px solid #ac6209;outline-offset:3px}\n.wrap{width:min(100% - 2rem,43rem);margin-inline:auto}header{background:var(--paper);border-bottom:1px solid var(--line)}nav{display:flex;gap:.5rem 1.2rem;flex-wrap:wrap;padding:.8rem 0;font-size:.94rem}\nmain{padding:clamp(1.4rem,5vw,3rem) 0 2.5rem}h1,h2,p{margin:0}h1{font-size:clamp(1.65rem,6vw,2.6rem);line-height:1.25;margin:.3rem 0 .7rem}h2{line-height:1.55;font-size:clamp(1.14rem,4.5vw,1.42rem)}.eyebrow{color:var(--accent);font-size:.9rem;font-weight:750;letter-spacing:.06em}.muted{color:var(--muted)}\n.panel{margin-top:1.25rem;background:var(--paper);border:1px solid var(--line);border-radius:1rem;padding:clamp(.85rem,4vw,1.65rem);overflow-wrap:break-word}\n.progress{display:flex;justify-content:space-between;gap:.5rem;font-size:.9rem;font-weight:700}progress{display:block;width:100%;height:.65rem;margin:.4rem 0 1rem;accent-color:var(--accent)}\n.choices{display:grid;grid-template-columns:1fr 1fr;gap:.65rem;margin:1rem 0}.choices button,.action{min-height:48px;border-radius:.65rem;font:inherit;font-weight:700;cursor:pointer;padding:.55rem .8rem}\n.choices button{text-align:left;background:var(--light);border:1px solid var(--line);color:var(--ink)}.choices button:not(:disabled):hover{border-color:var(--accent)}.choices button:disabled{cursor:default;opacity:1}.choices button[data-result=\"correct\"]{background:#e4f4e8;border-color:#589367;color:#19562c}.choices button[data-result=\"incorrect\"]{background:#fce9e8;border-color:#b7635d;color:#822f29}\n.feedback:not(:empty){background:#f6f3fc;border-radius:.65rem;padding:.7rem .85rem;margin-bottom:.8rem}.action{color:white;background:var(--accent);border:1px solid var(--accent)}.action:disabled{color:var(--muted);background:#eeecf2;border-color:var(--line);cursor:default}.actions{display:flex;gap:.8rem;align-items:center;flex-wrap:wrap}.summary{margin:.45rem 0 1rem}\n[hidden]{display:none!important}@media(max-width:35rem){.choices{grid-template-columns:1fr}}\n.lesson-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,13rem),1fr));gap:.65rem;margin-top:1rem}.lesson-card{display:flex;flex-direction:column;justify-content:center;min-height:3.5rem;text-decoration:none;padding:.65rem .8rem;border-radius:.65rem;border:1px solid var(--line);background:var(--light);font-weight:700}.lesson-card:hover{border-color:var(--accent)}.lesson-card small{font-weight:600;color:var(--muted)}.nav-row{margin-bottom:.55rem}.lesson-info{margin-bottom:.75rem}\n</style>\n</head>\n<body>\n<header><nav class=\"wrap\" aria-label=\"學習導覽\"><a href=\"./index.html\" data-offline=\"https://komugichiu.github.io/study/\">學習首頁</a><a href=\"{{OTHER_URL}}\">四{{OTHER}}成語測驗</a></nav></header>\n<main class=\"wrap\">\n<p class=\"eyebrow\">康軒國語四{{TERM}} · 第 {{RANGE}} 課</p>\n<h1>四{{TERM}}成語測驗</h1>\n<p class=\"muted\">先選一課。每課 12 題，每題 4 個選項都來自該課。</p>\n<noscript><p class=\"panel\">請開啟 JavaScript 後再選課作答。</p></noscript>\n<section class=\"panel\" id=\"menu\" aria-labelledby=\"menu-title\">\n<h2 id=\"menu-title\" tabindex=\"-1\">選擇課次</h2>\n<div class=\"lesson-list\">{{LINKS}}</div>\n</section>\n<section class=\"panel\" id=\"quiz\" aria-labelledby=\"question\" hidden>\n<p class=\"nav-row\"><a href=\"#lessons\">返回選課</a></p>\n<p id=\"lesson-info\" class=\"eyebrow lesson-info\"></p>\n<div class=\"progress\"><span id=\"count\"></span><span id=\"score\"></span></div>\n<progress id=\"progress\" aria-label=\"作答進度\" max=\"12\" value=\"0\"></progress>\n<h2 id=\"question\" tabindex=\"-1\"></h2>\n<div class=\"choices\" id=\"choices\" role=\"group\" aria-label=\"成語選項\"></div>\n<p class=\"feedback\" id=\"feedback\" role=\"status\" aria-atomic=\"true\"></p>\n<button class=\"action\" id=\"next\" type=\"button\" disabled>下一題</button>\n</section>\n<section class=\"panel\" id=\"results\" aria-labelledby=\"result-title\" hidden>\n<h2 id=\"result-title\" tabindex=\"-1\">完成測驗！</h2>\n<p class=\"summary\" id=\"summary\"></p>\n<div class=\"actions\"><button class=\"action\" id=\"retry\" type=\"button\">再練一次</button><a id=\"review\" href=\"./index.html\">複習本課成語</a><a href=\"#lessons\">返回選課</a></div>\n</section>\n</main>\n<script type=\"application/json\" id=\"lesson-data\">{{DATA}}</script>\n<script>\n(() => {\n  'use strict';\n  const el = id => document.getElementById(id);\n  const lessons = JSON.parse(el('lesson-data').textContent);\n  let lesson, bank, words;\n  function shuffled(values) {\n    const copy = [...values];\n    for (let i = copy.length - 1; i > 0; i--) {\n      const j = Math.floor(Math.random() * (i + 1));\n      [copy[i], copy[j]] = [copy[j], copy[i]];\n    }\n    return copy;\n  }\n  let order, index, correct, answered;\n  function display(focus) {\n    const [answer, question, explanation] = order[index];\n    answered = false;\n    el('count').textContent = '第 ' + (index + 1) + ' 題／共 ' + bank.length + ' 題';\n    el('score').textContent = '答對 ' + correct + ' 題';\n    el('progress').value = index;\n    el('question').textContent = question;\n    el('feedback').textContent = '';\n    el('next').disabled = true;\n    el('next').textContent = index + 1 === bank.length ? '看成績' : '下一題';\n    const choices = el('choices');\n    choices.replaceChildren();\n    const options = shuffled([answer, ...shuffled(words.filter(word => word !== answer)).slice(0, 3)]);\n    options.forEach((word, i) => {\n      const button = document.createElement('button');\n      button.type = 'button';\n      button.textContent = 'ABCD'[i] + '．' + word;\n      button.addEventListener('click', () => {\n        if (answered) return;\n        answered = true;\n        const right = word === answer;\n        if (right) correct++;\n        [...choices.children].forEach((option, j) => {\n          option.disabled = true;\n          if (options[j] === answer) option.dataset.result = 'correct';\n          else if (j === i) option.dataset.result = 'incorrect';\n        });\n        el('progress').value = index + 1;\n        el('score').textContent = '答對 ' + correct + ' 題';\n        el('feedback').textContent = (right ? '答對了！' : '正確答案是「' + answer + '」。') + explanation;\n        el('next').disabled = false;\n        el('next').focus({preventScroll:true});\n      });\n      choices.append(button);\n    });\n    if (focus) el('question').focus();\n  }\n  function start(selected, focus) {\n    lesson = selected;\n    bank = lesson.questions;\n    words = [...new Set(bank.map(([word]) => word))];\n    el('menu').hidden = true;\n    el('lesson-info').textContent = '第 ' + lesson.number + ' 課｜' + lesson.title;\n    el('review').href = lesson.review;\n    order = shuffled(bank);\n    index = correct = 0;\n    el('quiz').hidden = false;\n    el('results').hidden = true;\n    display(focus);\n  }\n  el('next').addEventListener('click', () => {\n    if (!lesson || !answered) return;\n    index++;\n    if (index < bank.length) {\n      display(true);\n    } else {\n      el('quiz').hidden = true;\n      el('results').hidden = false;\n      el('summary').textContent = '第 ' + lesson.number + ' 課答對 ' + correct + '／' + bank.length + ' 題。' +\n        (correct === bank.length ? '12 題全部答對了！' : '可以先複習成語，再練一次。');\n      el('result-title').focus();\n    }\n  });\n  el('retry').addEventListener('click', () => { if (lesson) start(lesson, true); });\n  function route(focus) {\n    const match = /^#lesson-([0-9]+)$/.exec(location.hash);\n    const selected = match && lessons.find(item => item.number === Number(match[1]));\n    if (selected) {\n      start(selected, focus);\n    } else {\n      lesson = null;\n      el('menu').hidden = false;\n      el('quiz').hidden = true;\n      el('results').hidden = true;\n      if (focus) el('menu-title').focus();\n    }\n  }\n  window.addEventListener('hashchange', () => route(true));\n  route(false);\n})();\n</script>\n</body>\n</html>\n";
const originalLesson7 = [["妄自菲薄","小安其實練得很熟，卻總覺得自己一定比不上別人，連報名都不敢。老師鼓勵他：「不要＿＿＿＿，先試試看！」","明明有能力，卻把自己看得太差，就是妄自菲薄。"],["沾沾自喜","小傑只投進一球，就得意地到處說自己是全隊最厲害的人。他的樣子可以用哪個成語形容？","只取得一點成績就十分得意，叫作沾沾自喜。"],["心心相印","看到新同學一個人坐在角落，小晴和小雨還沒開口，就不約而同地拿著點心走過去陪他。哪個成語最適合形容這對好友？","兩人不用先說明，就懂得彼此在想什麼，可以用心心相印來形容。"],["因材施教","教游泳時，教練讓怕水的孩子先練習在水裡吐泡泡，讓已經會換氣的孩子練習游得更遠。教練用了什麼方法？","按每個人的程度和需要，用不同方法教導，就是因材施教。"],["義不容辭","班長看到同學跌倒，立刻上前扶他，還陪他去健康中心。他說：「同學需要幫忙，我當然＿＿＿＿。」","認為這是應該做的事，不推辭，就叫義不容辭。"],["壽比南山","全家替曾祖母慶生。小恩想在卡片上祝曾祖母長命百歲，哪個成語最適合？","壽比南山是祝福長輩健康長壽的吉祥話。"]];

const clearerClues = {
  "上8風雨無阻": "即使外面刮風下雨，爺爺每天還是準時到社區圖書館當志工，真是＿＿＿＿。",
  "下3寸步不離": "姊姊從房間走到客廳，小狗就跟到客廳，連她倒水時也緊緊跟著，簡直＿＿＿＿。",
  "下9牛刀小試": "姊姊是得過大獎的畫家。替班上畫一張小海報，她稍微露一手就畫好了，這只是＿＿＿＿。",
  "下11相映成趣": "紅磚屋和屋旁的白色小花彼此襯托，讓院子顯得更有趣，真是＿＿＿＿。",
  "下4方興未艾": "校園閱讀風氣剛開始盛行，新讀書會還在陸續成立，正是＿＿＿＿的時候。"
};
const secondClues = {
  "上8風雨無阻": "下大雨或刮強風時，媽媽還是照常陪弟弟到醫院做復健，幾年來都＿＿＿＿。",
  "上9否極泰來": "爸爸的店一直虧錢，差點要關門。後來客人慢慢變多，生意終於好轉，真是＿＿＿＿。",
  "下4蒸蒸日上": "花店的客人一年比一年多，收入也不斷增加，生意＿＿＿＿。",
  "下4方興未艾": "本地才開始流行騎單車，新車隊一支接一支成立，這股風氣正＿＿＿＿。",
  "下9引人入勝": "導覽員把古城的故事講得＿＿＿＿，孩子們忘了時間，只想知道接下來發生什麼事。",
  "下9津津有味": "阿公說起老家過年的習俗，我聽得＿＿＿＿，還請他再說一段。",
  "下11骨瘦如柴": "故事中的旅人迷路多日，獲救時身上瘦得只看得到凸出的骨頭，簡直＿＿＿＿。"
};
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
const write = (f, body) => fs.writeFileSync(path.join(root, f), body, 'utf8');
const escapeHtml = s => s.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);

for (const [term, code, first, last] of [['上','4a',7,12],['下','4b',1,12]]) {
  const upper = term === '上';
  const source = JSON.parse(read(upper ? 'data/idioms.json' : 'data/idioms-grade4b.json'));
  if (source.length !== last - first + 1) throw Error('Wrong lesson count: ' + term);
  const lessons = source.map(({lesson:number,title,items},i) => {
    if (number !== first + i || items.length !== 6 || new Set(items.map(x => x.word)).size !== 6) throw Error('Invalid lesson: '+term+number);
    const questions = items.map(({word,plain,examples},j) => {
      if (upper && number === 7) {
        if (originalLesson7[j][0] !== word) throw Error('Original quiz does not match lesson 7');
        return originalLesson7[j];
      }
      const example = examples.find(text => text.includes(word) && !items.some(other => other.word !== word && text.includes(other.word)));
      if (!example) throw Error('No suitable example for '+word);
      const question = clearerClues[term+number+word] || example.split(word).join('＿＿＿＿');
      return [word, question, plain];
    });
    const extraQuestions = items.map(({word,plain,examples},j) => {
      const example = examples[1];
      if (!example || !example.includes(word)) throw Error('Missing second example for '+word);
      const question = secondClues[term+number+word] || example.split(word).join('＿＿＿＿');
      if (question === questions[j][1] || items.some(item=>question.includes(item.word))) throw Error('Duplicate or answer revealed: '+word);
      return [word, question, plain];
    });
    if (new Set([...questions, ...extraQuestions].map(([, q])=>q)).size !== 12) throw Error('Duplicate question: '+term+number);
    const page = upper ? 'idioms.html' : number <= 6 ? 'idioms-grade4b-1-6.html' : 'idioms-grade4b-7-12.html';
    return {number,title,review:'./'+page+'#lesson-'+number,questions:[...questions, ...extraQuestions]};
  });
  const values = {
    TERM:term, OTHER:upper ? '下':'上',
    OTHER_URL:upper ? './idioms-quiz-grade4b.html' : './idioms-quiz-grade4a.html',
    RANGE:first+'～'+last,
    LINKS:lessons.map(({number,title})=>'<a class="lesson-card" href="#lesson-'+number+'"><small>第 '+number+' 課</small>'+escapeHtml(title)+'</a>').join('\n'),
    DATA:JSON.stringify(lessons).replace(/</g,'\\u003c')
  };
  write('idioms-quiz-grade'+code+'.html', template.replace(/\{\{([A-Z_]+)\}\}/g, (_,key)=>values[key]));
}
