# 學習小書房

學習首頁：**<https://komugichiu.github.io/study/>**

首頁分為 **國語** 與 **數學** 兩區。國語提供四上、四下成語與四上句型學習；數學提供四則運算、三角形與分數練習。所有主題頁均可返回首頁。

## 國小四年級四則運算

繁體中文數學應用題練習網頁，共兩回，每回 10 題，合計 20 題。先找出數量關係，再列出合併算式；乘法依「每份的量 × 份數」排列。

線上練習：

- [練習（一）](https://komugichiu.github.io/study/arithmetic.html)
- [練習（二）](https://komugichiu.github.io/study/arithmetic-2.html)

每題有兩個獨立按鈕：

- **打開正確算式**：顯示合併算式、答案與單位。
- **打開解說**：說明要求的數量、要先算的數量與計算步驟。

預設隱藏算式與解說，再次點擊按鈕即可收合。支援手機版面與鍵盤操作。

## 使用方式

直接用瀏覽器開啟 `index.html` 即可，不需要安裝套件或建置。

也可以在此目錄執行 `python3 -m http.server 8000`，再開啟 <http://localhost:8000>。

## 檔案

- `index.html`：學習首頁，國語與數學分區陳列。
- `arithmetic.html`：四則運算練習，包含所有題目、樣式與互動程式。
- `arithmetic-2.html`：第二回四則運算練習，10 題全新應用題，含數量關係與分步解說。
- `idioms.html`：四上第 7～12 課成語。
- `idioms-grade4b-1-6.html`：四下第 1～6 課成語。
- `idioms-grade4b-7-12.html`：四下第 7～12 課成語。
- `triangles.html`：三角形學習。
- `triangles-exercises.html`：18 道三角形延伸題。
- `fractions.html`：分數學習。
- `sentence-patterns.html`：句型小書房，包含句型說明、例句與修句練習。

已啟用 GitHub Pages，發布來源為 `main` 分支的 `/ (root)`。更新並推送至 `main` 後，GitHub 會自動重新發布網站。


## 國語成語小書房

線上閱讀：**<https://komugichiu.github.io/study/idioms.html>**

康軒版國語四年級上學期第 7～12 課，共 36 個成語。每個成語有公開教學資料中的教材對應釋義、國小程度的原創白話說明，以及兩個原創生活例句（合計 72 句）。

- 第 7 課：美味的一堂課
- 第 8 課：建築界的長頸鹿
- 第 9 課：請到我的家鄉來
- 第 10 課：奇幻旋律
- 第 11 課：兔子先生等等我
- 第 12 課：老鞋匠和小精靈（部分參考資料標為「與」）

支援課次切換、全六課搜尋、隱藏例句及列印完整六課。`idioms.html` 可直接離線開啟；關閉 JavaScript 仍能閱讀所有內容。無外部依賴，不蒐集閱讀資料。

**來源限制：** 教材對應釋義取自頁尾所列的公開教學整理，尚未逐字核對康軒原版，不能視為康軒官方核定原文。各課來源連結與課名版本說明均保留在網頁內；白話說明及例句為另行撰寫。整理日期：2026-12-09。

### 康軒國語四下

- [第 1～6 課](https://komugichiu.github.io/study/idioms-grade4b-1-6.html)
- [第 7～12 課](https://komugichiu.github.io/study/idioms-grade4b-7-12.html)

採臺北市清江國小 114 學年度課程計畫所列課序。各課從頁尾列出的公開成語練習選錄六個成語，共 72 個成語。每個成語有本站撰寫的釋義、國小程度白話解釋與兩個生活例句。兩頁都支援課次切換、搜尋、隱藏例句與列印。

四上及四下的資料分別位於 `data/idioms.json` 與 `data/idioms-grade4b.json`。更新後執行 `python3 scripts/build_idioms.py`，即可重新產生三份可離線閱讀的 HTML。


## 成語測驗

- [四上成語測驗](https://komugichiu.github.io/study/idioms-quiz-grade4a.html)：第 7～12 課。
- [四下成語測驗](https://komugichiu.github.io/study/idioms-quiz-grade4b.html)：第 1～12 課。

每課 12 題（每個成語各 2 題），選項限同一課；作答後有解析、成績與重練。可分享選課網址，例如 `idioms-quiz-grade4a.html#lesson-7`。舊的四上第 7 課測驗網址仍可使用。閱讀資料變更後，執行 `node scripts/build_idiom_quizzes.js` 重新產生兩個可離線作答的網頁。

## 國語句型小書房

線上閱讀：**<https://komugichiu.github.io/study/sentence-patterns.html>**

康軒四上第 7～12 課相關句型，共 **10 個句型、20 個原創生活例句，另有 2 個修句練習**。每個句型都有國小程度的白話解釋、使用提醒與兩個例句。支援課次切換、跨課搜尋、例句顯示／隱藏與列印全部六課；無 JavaScript 時仍能閱讀全部內容。

「學習重點」與「延伸練習」分別標示。第 9 課的修改用詞為獨立活動，第 10 課的短句仿寫為補充，不將其冒稱教材指定的連接詞句型。參考資料與版本說明保留在各課及頁尾；解釋、例句與修句示範均另行撰寫，非康軒教材原文。

資料位於 `data/sentence-patterns.json`，更新後執行 `python3 scripts/build_sentence_patterns.py` 重新產生 HTML。整理日期：2026-12-10。
