# Bobo Labs

> 邊學邊做，做完就分享。 — Learn by doing, share when done.

Personal corner / 個人角落：<https://labs.moneyai168.com>

Hand-written static site with Bobo Labs brand tokens. No framework or build step.
手寫靜態站，以 Bobo Labs 共用品牌變數維護；無框架、無建置步驟。網站目前載入 Cloudflare Web Analytics，公式頁另嵌入外部計算機。

## Structure / 結構

```
index.html          Single-page home (Work / Writing / Contact)
styles.css          Design tokens + layout
writing/
  article.css       Article-layer styles (reuses index tokens)
  *.html            Long-form notes linked from the Writing section
CNAME               Custom domain (labs.moneyai168.com)
```

## 品牌與驗證

品牌來源：[v1.0 規範](docs/brand/Bobo-Labs-Guidelines.md)。套用範圍、驗證結果與未完成事項見 [2026-12-14 紀錄](docs/brand/2026-12-14-rollout.md)。

```sh
python3 scripts/check_site.py
python3 scripts/test_regen_sitemap.py
python3 scripts/test_verify_formula_math.py
python3 scripts/verify_formula_math.py --optional formulas/*.html
```

`--optional` 會略過未宣告 formula-check 的頁面，不能當成每篇公式都已驗算。離線檢查不涵蓋外部連線、瀏覽器排版或完整無障礙驗收。

## Changelog / 變更紀錄
- **2026-12-14** — 套用炭灰／陶土紅品牌色、首頁文案、字體備援、鍵盤焦點與減少動態效果；同步調整文章與公式共用元件。公式索引改以實際 108 篇文章計數，移除過期的待撰寫說明。新增站內檔案引用、索引數量與色票對比檢查。
- **2026-12-11**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/kinetic-friction.html`（#86 · 物理 · Pro，動摩擦力 f = μmg，含推木箱、煞車距離與斜面實例）。
  Formula 卡片由 placeholder 轉為連結、分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-11.

- **2026-12-10**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/spring-potential-energy.html`（#84 · 物理 · Pro，½kx² 彈簧位能，200 N/m 拉長 10 cm = 1.00 J）。
  Formula 卡片由 placeholder 轉為連結（Tier 一致，分類計數不動）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-10.
- **2026-12-09** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/spring-period.html`（#83 · 物理 · Pro，簡諧週期 T=2π√(m/k)，0.5 kg／200 N/m 得 0.314 s）、`2026-12-07-ai-benchmarks-mechlab.html`（把外部 repo 改成評測題：標準答案先驗算、作答隔離）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結（Tier 一致，分類計數不動）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線；`karvonen-heart-rate.html` 仍因 QA #5 留在 `_pending/`。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-12-09.
- **2026-12-08**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/karvonen-heart-rate-reserve.html`（#121 · 健康 · Pro，Karvonen 心率儲備公式，35 歲實例）。
  Formula 卡片由 placeholder 轉為連結（Tier 一致，分類計數不動）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-08.
- **2026-12-07**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/electric-field-strength.html`（#80 · 物理 · Pro，E=F/q 定義與點電荷、平行板實例）。
  Formula 卡片由 placeholder 轉為連結（Tier 一致，分類計數不動）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-07.
- **2026-12-06** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/coulombs-law.html`（#78 · 物理 · Pro，庫倫力 F=k·q₁q₂/r²，1 μC／10 cm 得 0.899 N）、`2026-12-04-epoch-rts-release-note-fix.html`（GitHub Release 本文單行修正與命中斷言）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線；`karvonen-heart-rate.html` 仍因 QA #5 留在 `_pending/`。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-12-06.
- **2026-12-04** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-12-02-epoch-rts-v051-upgrade-verify.html`（升級安裝驗證與 zip 條目固定時間造成 XMB 快取誤用）。
  Writing 區依時間倒序插入。通過 QA gate 自動上線；`karvonen-heart-rate.html` 因 QA #5 內文與自身算式矛盾留在 `_pending/`。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-04.
- **2026-12-03**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/ideal-body-weight.html`（#122 · 健康 · Free，BMI 22 反推理想體重、對照 Devine 公式）。
  Formula 卡片由 placeholder 轉為連結、分類計數不動（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-03.
- **2026-12-02**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/max-heart-rate-tanaka.html`（#120 · 健康 · Free，Tanaka 最大心率 208−0.7×年齡 對照 220−年齡，附 Karvonen 代入）。
  Formula 卡片由 placeholder 轉為連結、分類計數不動（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-02.
- **2026-12-01**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/waist-hip-ratio.html`（#119 · 健康 · Free，腰臀比 WHR = 腰圍 / 臀圍，腰 80 臀 100 → 0.8，WHO 切點男 0.90 / 女 0.85）。
  Formula 卡片由 placeholder 轉為連結、分類計數不變（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-12-01.
- **2026-11-30**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/dividend-yield-fair-price.html`（#116 · 金融 · Pro，殖利率法合理股價，年配 2.4 元 5% → 48 元）、`2026-11-22-dependabot-dismissed-alerts.html`（被 auto-dismiss 的 3 個 high 警示逐一查過）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不變（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-30.
- **2026-11-29**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/dividend-reinvestment-future-value.html`（#114 · 金融 · Pro，配息再投入終值，100 萬 20 年 → 3,957,412）、`2026-11-25-epoch-rts-16-ages.html`（RTS 時代擴到 16 個、AI 升級優先度卡死）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不變（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線；`2026-11-22-dependabot-dismissed-alerts.html` 通過 QA 但超過每次 2 篇上限，留待下次。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-29.

- **2026-11-28**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/dca-future-value.html`（#113 · 金融 · Pro，定期定額終值，年化報酬換算等效月報酬而非直接除以 12）、`2026-11-27-epoch-rts-v050-release.html`（發布前先驗收 Epoch RTS v0.5.0 與 3489 行音效 ERROR）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-28.
- **2026-11-27**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/mortgage-burden-ratio.html`（#118 · 金融 · Free，房貸負擔率，月付÷月收入與三分之一／40% 線反推可貸金額）、`2026-11-26-brave-youtube-spinner.html`（YouTube 轉圈圈用排除法縮到單一瀏覽器）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不動（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-27.
- **2026-11-26**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/price-to-book.html`（#117 · 金融 · Free，股價淨值比 P/B，含 P/B = P/E × ROE 與目標 P/B 反推）、`2026-11-24-thunderbird-removal.html`（刪 App 前用四個獨立證據證明本機沒存東西）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線；`2026-11-22-dependabot-dismissed-alerts.html` 通過 QA 但超過每次 2 篇上限，順延下次。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-26.

- **2026-11-25**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/four-percent-rule.html`（#115 · 金融 · Free，4% 法則退休本金 = 年支出 ÷ 提領率，年花 60 萬需 1,500 萬）、`2026-11-23-three-live-island-terrain.html`（three-live 沙盒 500 ms 上限下生成程序小島）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-25.
- **2026-11-24**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/real-return.html`（#112 · 金融 · Free，實質報酬率，名目 5%、通膨 2% 實質 2.94%）、`2026-11-23-sigma-calc-labs-quality-pass.html`（公式擴充後的範例、百分比與手機版對帳）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-24.
- **2026-11-23**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/cagr.html`（#111 · 金融 · Free，年化報酬率 CAGR，100 萬變 200 萬 10 年 = 7.18%，對比算術平均）。
  Formula 卡片由 placeholder 轉為連結，分類計數不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-11-23.
- **2026-11-21**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/planck-energy.html`（#85 · 物理 · Pro，E = hf 光子能量，綠光與微波爐實例）、`2026-11-14-harness2-evals-attribution.html`（評測加上 CONFOUNDED 與分歧題）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-21.

- **2026-11-18**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/buoyancy.html`（#103 · 物理 · Pro，浮力 F = ρgV 與鐵錨入海實例）、`2026-11-16-grid-bot-heal-and-shift.html`（網格 bot 缺格修補與窗口內移）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結（Tier 一致，分類計數不動）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-18.
- **2026-11-17**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/power.html`（#102 · 物理 · Free，P = W/t：60 kg 爬 3 層樓做功 5,297.4 J、走 30 秒 176.58 W vs 衝 10 秒 529.74 W 差 3 倍、150 匹 hp 111,855 W 與 PS 110,325 W 差 1,530 W、100 km/h 定速 500 N 阻力約 13.9 kW、1,200 W 吹風機 10 分鐘 0.2 kWh、時間用分鐘代入錯 60 倍陷阱）。
  Formula 卡片由 placeholder 轉為連結、分類計數不變（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-11-17.
- **2026-11-16**— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/pressure.html`（#101 · 物理 · Free，P = F/A：50 kg 鞋跟 1 cm² 達 4.9 MPa、為 5,000 kg 大象腳底 122.5 kPa 的 40 倍、胎壓 32 psi ≈ 221 kPa 反推每輪接地約 167 cm²、圖釘兩端壓力差 1,000 倍、cm² 換 m² 只除 100 的陷阱）。
  Formula 卡片由 placeholder 轉為連結、分類計數不變（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-11-16.
- **2026-11-15**— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/centripetal-acceleration.html`（#82 · 物理 · Free，a = v²/r：時速 72 公里過半徑 100 m 彎道 4 m/s² ≈ 0.41 g、提速到 108 公里變 2.25 倍、洗衣機 1200 轉脫水約 403 g、赤道自轉 0.0339 m/s²、太空站 8.66 m/s² 約 88% g、時速沒換 m/s 錯 12.96 倍陷阱）。
  Formula 卡片由 placeholder 轉為連結（公式表達式依文章補上 a =），分類計數不變（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-11-15.
- **2026-11-14**— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/specific-heat.html`（#77 · 物理 · Free，Q = mcΔT：1 公升水 25→100 °C 需 313,950 J ≈ 0.087 度、1500 W 快煮壺理想 3.5 分鐘/效率 85% 約 4.1 分鐘、200 公升洗澡水 15→40 °C 需 5.81 度、水的比熱是鐵 9.3 倍、比熱 g/kg 混用差 1,000 倍與汽化潛熱陷阱）。
  Formula 卡片由 placeholder 轉為連結（公式表達式依文章補上 Q =），分類計數不變（Tier 一致）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 21 cases）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-11-14.
- **2026-11-13**— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/free-fall-height.html`（#75 · 物理 · Free，h = ½gt²：1/2/3 秒落下 4.9/19.6/44.1 m、逐秒 1:3:5、10 公尺跳台 1.43 秒入水 14 m/s、丟石頭測井深扣聲音時間 18.55 m、高度加倍時間只變 √2 倍）、
  `2026-10-31-slem-aprime-default.html`（本地 coding agent 評測換預設 A′：子行程繼承 addopts 疊成 -qq 讓測試數歸零、A′ +13.7 分但耗時 1.57 倍、題目 60 重跑 7/10、判準先 commit 踩線不改門檻）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結（Tier 一致、分類計數不變）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-13.
- **2026-11-12**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/average-speed.html`（#74 · 物理 · Free，v̄ = d/t：360 公里 4.5 小時均速 80 km/h、休息 30 分鐘掉到 72 km/h、區間測速前段超速後段要還時間、馬拉松配速是均速倒數、去程 60 回程 40 平均是 48 不是 50）、
  `2026-11-03-electron45-mermaid12.html`（Electron 40 → 45.2.1 讓未簽章 app 的 macOS 通知全數 failed、降級為 Dock 彈跳；mermaid 12 預設改 neo＋ELK、明確設回 classic＋dagre；audit 12 → 6）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結（Tier 一致、分類計數不變）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-12.
- **2026-11-11**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/momentum.html`（#73 · 物理 · Free，p = mv：1.5 噸汽車時速 60 公里與 15 噸卡車時速 6 公里同為 25,000 kg·m/s、動能差 10 倍、氣囊把停止時間拉長 10 倍力縮小 10 倍、追撞後時速 36 公里損失 40% 動能、方向與 km/h 的常見錯誤）、
  `2026-11-09-dashboard-neural-tab.html`（PolyForm Noncommercial 與 GPL-3.0 不相容，改用 Canvas 2D 原生 JS 自寫神經網絡圖面板；一卡多服務拆節點、休眠狀態改用空心環、JSDOM 跨 realm 陣列比對）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結（Tier 一致、分類計數不變）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-11.
- **2026-11-10**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/gravitational-potential-energy.html`（#72 · 物理 · Free，U = mgh：60 kg 爬 10 層樓 17,658 J 只有 4.22 kcal、1 噸水抬高 100 m 存 0.2725 kWh、5 m 落下 9.90 m/s、質量代公克與斜坡長當 h 的常見錯誤、400 km 高空 mgh 高估 6.28%）、
  `2026-11-04-super-calculator-pages-deploy.html`（萬能計算機部署到 GitHub Pages 子路徑；主站 scope 為 / 的 Service Worker 清掉子路徑 App 快取、overrides 清 audit 後比對 precache 產物、auto-merge 三個隱藏前提、cancel-in-progress 要分事件）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結（Tier 一致、分類計數不變）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-10.
- **2026-11-09**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/ideal-gas-volume.html`（#108 · 科學 · Pro，V = nRT/P：1 mol 在 STP 22.41 L／SATP 24.79 L、100 g 乾冰昇華成 54.66 L 放大 853 倍、洋芋片袋上山膨脹到 1.552 L、R 配 atm 與溫度代攝氏的常見錯誤、高壓氣瓶的理想氣體極限）、
  `2026-11-07-desktop-stdout-epipe.html`（關掉終端機後 stdout pipe 斷線、'error' 事件無 listener 變 uncaught exception；只守 EPIPE／ERR_STREAM_DESTROYED、用子程序關 stdout 重現成測試、本機格式檢查要跟 CI 同一條指令）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數同步。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-09.
- **2026-11-08**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/wavelength-from-frequency.html`（#107 · 科學 · Pro，λ = c / f：FM 98.1 MHz ≈ 3.06 m、5G 毫米波 28 GHz ≈ 10.7 mm、λ/4 天線長度、雷射波長反算頻率、光纖中波長縮為 λ/n，與 MHz/GHz 混用差 1,000 倍的常見錯誤）、
  `2026-11-06-desktop-agent-window-lock.html`（Desktop Agent 一個 run 鎖定同一個 window id、type 回報不符先 get 讀回再走 set-value／headed 三段 fallback、寫死日期的測試藏著到期日）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數同步。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-08.
- **2026-11-07**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/half-life.html`（#106 · 科學 · Pro，N = N₀·(½)^(t/T)：碘-131 3,700 MBq 30 天後剩約 277 MBq、碳-14 定年反解 t = T·ln(N₀/N)/ln 2、λ = ln 2/T 換算，與線性推論、t/T 寫反的常見錯誤）、
  `2026-11-05-agent-desktop-local-llm.html`（本機 27B 模型經 agent-desktop 操作 Mac 桌面：ACTION_FAILED 改回 unknown 先驗證、精簡樹丟掉 Finder value 欄位、打包版 PERM_DENIED 源於 TCC responsible process）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數同步。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-07.
- **2026-11-06**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/bohr-model-energy.html`（#57 · 科學 · Pro，Eₙ = −13.6 eV/n²：n = 3 → 2 放出 1.89 eV、656.4 nm 的 Hα 紅光，巴耳末系四條可見譜線、游離能 13.6 eV 與忘了平方的常見錯誤）、
  `2026-11-04-super-calculator-audit.html`（重開封存的萬能計算機：IRR 被二分法下限釘在 -45.96%、日期字串時區錯、StrictMode 重複歷史，修到 137 個測試全綠）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結、分類計數同步。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-06.
- **2026-11-05**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/ideal-gas-pressure.html`（#50 · 科學 · Pro，P = nRT/V：0.5 mol 氮氣 10 L 鋼瓶 25 °C 為 123,941 Pa、100 °C 升到 155,118 Pa，表壓與絕對壓力、攝氏與公升的常見單位錯誤）、
  `2026-11-03-aistudio-split-dropzone.html`（Nomad AI Studio aistudio.ts 4145 行拆成 7 個模組，實測揪出 capture 階段 stopPropagation 與 t() 回傳 key 兩個舊 bug）。
  Writing 區依時間倒序插入；Formula 卡片 #50 由 placeholder 轉為連結，Tier 一致、分類計數不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-05.
- **2026-11-04**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/percent-yield.html`（#56 · 科學 · Pro，產率 = 實際 ÷ 理論 × 100%：阿斯匹靈 2.00 g 水楊酸理論 2.609 g、實得 2.10 g 產率 80.50%，限量試劑誤判、多步驟 0.9¹⁰ = 34.87%）、
  `2026-11-02-pgrep-katex-jsdom-gaps.html`（Nomad AI Studio PR #56～#59 收尾：macOS pgrep 預設排除自己、從未顯示的 view 不渲染、KaTeX 改讀原始 TeX、jsdom 缺 insertText）。
  Writing 區依時間倒序插入；Formula 卡片 #56 由 placeholder 轉為連結，Tier 一致、分類計數不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-04.

- **2026-11-03**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/density.html`（#55 · 科學 · Free，ρ = m/V：皇冠 1000 g ÷ 60 cm³ = 16.67 g/cm³、冰山水下 89.5%、房間空氣 72.24 kg）、
  `2026-11-01-roundtable-relay-hidden-view.html`（隱藏 WebContentsView 的 requestAnimationFrame 0 次導致圓桌接力回覆未寫入 DOM，修復後六平台 2 輪 12/12）。
  Writing 區依時間倒序插入；Formula 卡片 #55 由 placeholder 轉為連結，Tier 一致、分類計數不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-03.
- **2026-11-02**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/molarity.html`（#52 · 科學 · Free，C = n/V：0.9% 生理食鹽水 = 0.1540 M、血糖 mg/dL 換 mmol/L、37% 濃鹽酸 ≈ 12.08 M）、
  `formulas/dilution-equation.html`（#54 · 科學 · Free，C₁V₁ = C₂V₂：濃鹽酸配 0.1 M、75% 酒精、漂白水 1:100、序列稀釋，「加入」與「加到」的差別）。
  Formula 卡片由 placeholder 轉為連結（#54 expr 依文章改為 C₂ = C₁ × V₁ / V₂），Tier 一致、分類計數不動；兩篇延伸閱讀互相連結。
  molarity 已修正 10/31 被擋的中間值算式。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-11-02.
- **2026-10-31**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-10-28-starry-night-3d-shader.html`（把梵谷星夜做成 830 行 three.js 單檔 3D 小鎮——旋渦靠方向旋轉加正弦條紋、點星星用方向內積不做 raycast、柏樹用逐圈縮放半徑的 TubeGeometry）。
  Writing 區依時間倒序插入（同日文章之前）。`formulas/molarity.html` 因正文中間值算式 0.1027 ÷ 0.5 = 0.2053（應為 0.2054）被 QA #5 擋下，留 `_pending/` 待重寫。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-31.

- **2026-10-30**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/moles.html`（#51 · 科學 · Free，莫耳數 n = m/M —— 500 mL 水 27.75 mol、約 1.6714×10²⁵ 個分子；6 g 食鹽 0.1027 mol；4 g 氫氣燃燒需 31.74 g 氧、生成 35.74 g 水；常見錯誤是氧氣誤用 O 原子量，差 2 倍）、
  `2026-10-28-web-fps-one-frame-late.html`（AI 評測題 002 網頁 FPS：開火讀到上一幀相機朝向、三元運算缺括號、受擊閃白後自發光歸零等四個 bug）。
  Writing 區依時間倒序插入；Formula #51 卡片由 placeholder 轉為連結（Tier 一致、分類計數不變）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 24 cases）自動上線；`2026-10-28-starry-night-3d-shader.html` 通過 QA 但超出每次 2 篇上限，留待下次。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-10-30.

- **2026-10-29**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/voltage-divider.html`（#105 · 工程 · Pro，分壓定則 Vout = Vin × R₂/(R₁+R₂) —— 12 V 電池接 3.3 V ADC，取 R₂ = 10 kΩ 反推 R₁ = 26,363.64 Ω，捨入方向決定安全：E24 27 kΩ 得 3.2432 V、E96 26.1 kΩ 得 3.3241 V 已超限；照標稱設計的 27 kΩ/10 kΩ 遇充電 14.4 V 送出 3.8919 V，改以 15 V 上限設計選 36 kΩ，12/14.4/15 V 對應 2.6087/3.1304/3.2609 V；分壓器常駐 0.2609 mA、一年漏 2,285.22 mAh，放大十倍降到 228.52 mAh 但戴維寧電阻升到 78,260.87 Ω；100 kΩ 負載讓輸出低 7.26%、1 MΩ 只低 0.78%；±1% 最壞情況 2.5681–2.6498 V，15 V 遇最壞組合 3.3122 V 剛好越線；常見錯誤是分子放成 R₁、得到 9.3913 V）。
  Formula 卡片 #105 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 36 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-29.
- **2026-10-28**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/rc-cutoff-frequency.html`（#62 · 工程 · Pro，RC 截止頻率 fc = 1/(2πRC) —— 10 kΩ 配 100 nF 得 fc = 159.15 Hz，「截止」不是切斷：fc 處仍有 70.7107% 通過、衰減 3.0103 dB（半功率點），十倍頻處剩 9.9504%；一階 RC 每十倍頻只掉 20 dB，壓 50 Hz 市電到 1% 需 fc ≈ 0.48 Hz、代價是 5τ = 1.65 秒的反應時間；兩級串接遠端斜率翻倍但 −3 dB 點下移到 102.43 Hz；±1% 電阻與 ±10% 電容讓 fc 落在 143.25–178.63 Hz，RC 不像 LC 有根號壓縮誤差；常見錯誤是掉了 2π，把角頻率 1,000 rad/s 當成赫茲）。
  Formula 卡片 #62 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 45 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-28.
- **2026-10-27**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/mechanical-efficiency.html`（#38 · 工程 · Pro，機械效率 η = Pout/Pin —— 公式只是一個除法，難的地方在分母放什麼、多級傳動怎麼合併、以及一個百分點值多少電費；1,500 W 捲揚機把 50 kg 以 2 m/s 上拉，有用輸出 Pout = 50 × 9.81 × 2 = 981 W，η = 65.4%，剩下 519 W（34.6%）全成了熱，而損耗不必逐項實測——輸入減有用輸出就是能量守恆給的答案，519 W 要靠風量排掉：維持櫃內外 10 K 溫差需 519 ÷ (1200 × 10) = 0.04325 m³/s 即 155.7 m³/h，效率同時決定散熱設計；效率恆小於 1 是因為分子是分母的子集，宣稱超過 100% 的裝置一定是分母漏算了能量來源——熱泵 COP 的分母只放電力、沒放從低溫側搬來的熱，是搬運比不是效率；多級傳動一律連乘不能平均：馬達 90% × 齒輪箱 95% × 皮帶 97% × 軸承 98% = 81.28%，四級都在 90% 以上整條鏈卻只剩八成，取算術平均會得到 95%、差 13.72 個百分點，選型直接偏小一成，逐級軌跡 90.00% → 85.50% → 82.94% → 81.28% 說明每級扣的是前一級剩下的量而不是從 100% 裡扣，級數多時後果殘酷——每級 95% 串十級是 0.95¹⁰ = 59.87%，這是大減速比寧可用一級行星齒輪而非疊三四級的理由；滑輪組 n = 5 載 1,000 N 理想拉力 200 N、實測 240 N，實際 MA = 4.1667 ÷ 理想 5 = 83.33%，改走功的路徑（Wout = 1,000 J、Win = 240 × 5 = 1,200 J）收斂到同一個 83.33%，因為 MA 定義裡已內含行程比；反過來用 Pin = Pout ÷ η 做選型與電費試算：效率在分母所以邊際價值非線性，7.5 kW 馬達 IE2 89.7% → IE3 92.2% 輸入從 8.3612 降到 8.1345 kW，2.5 個百分點一年（6,000 小時）差 1,360 kWh、以 3.5 元/kWh 算 4,761 元，回收期以月計——這是能效法規淘汰低等級馬達的算術基礎；帳面與實際的落差來自負載率與系統邊界：同顆 7.5 kW IE3 只帶 2 kW 時效率掉到 82%，輸入 2.439 kW 而非按額定算的 2.169 kW，馬達選太大是持續在收低效率的罰款；電動車馬達標 95%，但插座到輪子串起來（充電器 93% × 電池 95% × 逆變器 97% × 馬達 95% × 齒輪 97%）只有 78.97%，兩個數字都沒說謊、量的是不同邊界，看到效率數字第一個該問的是分母從哪開始、分子到哪結束；另附梯形螺桿 20–40% 的反例——低效率有時是刻意買來的自鎖特性，把效率當唯一選型指標會砍掉功能需求）。
  Formula 卡片 #38 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 38 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-27.
- **2026-10-26**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/decibel-voltage.html`（#36 · 工程 · Pro，分貝 dB = 20 log₁₀(V/V₀) —— 電壓 1 V → 2 V 是 6.02 dB 不是 3 dB，係數 20 不是另一套規定而是從功率版 10 log(P/P₀) 推來：固定 R 下 P = V²/R，對數把平方變成乘 2，前提是分子分母的 R 可約掉；用 600 Ω 實算一次，1 V 為 1.6667 mW、2 V 為 6.6667 mW，功率比 4 倍走功率版得 10 log(4) = 6.02 dB，與電壓版收斂到同一點，而「3 dB」是功率翻倍（10 log 2 = 3.01，對應電壓 √2 倍）—— 兩個數字不是兩派說法而是兩個物理量；倍率對照 1→0、√2→3.01、2→6.02、4→12.04、10→20、100→40、1000→60，倍率等比而 dB 等差；反推 V/V₀ = 10^(dB/20)：1 dB = 1.1220 倍（+12.20%）、3 dB = 1.4125 倍（不等於 √2 = 1.41421，因整數 3 ≠ 3.01）、6 dB = 1.9953 倍（四捨五入少了 0.24%，十級串接累積偏差 2.34%）、26 dB = 19.95 倍；串接時 dB 相加即倍率相乘（+26 接 −6 得 20 dB = 10 倍，不必算 19.95 × 0.5012），9 kΩ/1 kΩ 分壓輸出 0.1 即衰減 20 dB、等值分壓剩一半即 6.02 dB，但加法只在各級不互相拉載時成立；參考點差異最容易出事：dBV 以 1 V 為基準（−10 dBV = 0.3162 V）、dBu 以 1 mW 於 600 Ω 推得的 0.7746 V 為基準（+4 dBu = 1.228 V）、dBm 參考 1 mW（50 Ω 下 0 dBm = 0.2236 V），消費級 −10 接專業級 +4 帳面差 14 dB、實際只差 11.78 dB，少補這 2.22 dB 增益結構會一路歪掉；最隱蔽的錯誤是阻抗不同時仍用 20 log——同樣輸出 1 V 接 10 kΩ 與接 8 Ω，電壓比 1 倍即 0 dB，功率比卻是 1,250 倍即 30.97 dB）。
  Formula 卡片 #36 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 41 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-26.
- **2026-10-25**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/capacitor-energy.html`（#35 · 工程 · Pro，電容能量 E = ½CV² —— 4,700 µF 配 12 V 只存 0.3384 J（AA 鹼性電池的 1/31,915），½ 來自充電時端電壓由 0 線性升到 V 故取平均 V/2；電壓是平方、電容是一次方，升壓比堆容量划算（12→24 V 儲能 4 倍，1,000→4,700 µF 只 4.7 倍），容差也因此 V +10% → 能量 +21%、C +10% → 只 +10%；電阻充電固定損失 50%（電源做功 CV² = 0.6768 J、電容只收 0.3384 J）且與電阻值無關，R 小則電流大時間短、R 大則反之，∫I²R dt 恆等；hold-up 設計必須用可用能量 ½C(V₁²−V₂²)，12 V → 9 V 僅 0.14805 J 即總儲能的 43.75%，5 W 下只撐 29.61 ms 而非 67.68 ms，反解「5 W 撐 50 ms」需 7,936.5 µF、取 10,000 µF 實得 63 ms；尺度對照 100 F／2.7 V 超級電容存 364.5 J = 0.10125 Wh，18650（11.1 Wh）是它的 109.6 倍，但超級電容一秒放到 2.0 V 可吐 164.5 J 即 164.5 W 平均功率，勝在功率密度非能量密度；最常見錯誤是 µF 沒換成 F，4700 直接代入得 338,400 J，差 1,000,000 倍且不會報錯）。
  Formula 卡片 #35 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 35 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-25.

- **2026-10-24**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/rc-time-constant.html`（#34 · 工程 · Pro，RC 時間常數 τ = R × C 最大的誤解是把它當成「充飽要多久」—— 10 kΩ 配 100 µF 換成 10⁴ Ω 與 10⁻⁴ F 得 τ = 1 秒即 1,000 毫秒，接上 5 V 後一個 τ 只到 5 × (1 − e⁻¹) = 3.1606 V、佔電源 63.21%，而這個比例與 R、C 的絕對值完全無關，τ 只縮放時間軸、不決定終點；Ω × F 為何等於秒不是湊出來的係數而是定義直接推出 —— 1 F = 1 C/V、1 Ω = 1 V/A、1 A = 1 C/s，相乘後伏特與庫侖約掉只剩秒，這也解釋了 kΩ × µF 直接得毫秒、MΩ × µF 直接得秒這條實務捷徑；每過一個 τ 走掉剩餘差距的 63.21%，故 2 τ 到 86.47%（4.3233 V）、3 τ 到 95.02%（4.7511 V）、4 τ 到 98.17%（4.9084 V）、5 τ 到 99.33%（4.9663 V），「五個 τ 當充飽」是因為剩下的 0.67% 小於多數電路容差而非物理定律，要更嚴格可取 7 τ 的 99.91%；放電是同一條曲線倒過來，一個 τ 剩 36.79%、5 V 掉到 1.8394 V，形狀與指數衰減相同只是衰減常數寫成 1/τ；「充到一半」不是 0.5 τ 而是 ln2 = 0.693 τ，90% 要 ln10 = 2.3026 τ、99% 要 ln100 = 4.605 τ；反解式 t = τ·ln(1/(1−k)) 讓規格反推零件 —— 要 2 秒充到 90% 則 τ = 2 ÷ 2.3026 = 0.8686 秒，配 10 µF 電容需 R = 86,859 Ω 即 86.86 kΩ，實作取 E24 的 91 kΩ 或 82 kΩ；同一條反解式解釋了 555 資料手冊的魔術數字 1.1RC —— 門檻在 2/3 VCC，故 T = τ·ln3 = 1.0986 τ，手冊寫 1.1 只高估 0.13%，以 τ = 1 秒計僅差 1.39 毫秒，遠小於電容容差；按鍵去彈跳取 10 kΩ 配 1 µF 得 τ = 10 毫秒，但真正該算的是越過邏輯門檻的時刻 —— 門檻 0.7 VDD 需 ln(1/0.3) = 1.204 τ，即按下後 12.04 毫秒才判定有效，這個數字同時是保護窗也是使用者摸得到的延遲；容差方面 RC 沒有 LC 諧振那種根號庇護（該篇電容偏 5% 頻率只偏 2.41%），R 與 C 都是一次方、誤差 1:1 原封不動傳到時間，電解電容 ±20% 就讓 τ = 1 秒落在 0.8 ～ 1.2 秒，再加電阻 ±5% 最差多出 26%、五個 τ 從 5 秒變 6.3 秒，故 RC 只適合做「大約多久」，要準確計時得用 ppm 等級的石英振盪器；換到頻域同一組零件就是低通濾波器 f_c = 1/(2πτ)，去彈跳那組 τ = 10 ms 對應 15.92 Hz、主例 τ = 1 s 對應 0.159 Hz，時域反應慢與頻域只過低頻是同一件事；最常見的錯誤是把 kΩ 與 µF 直接代入 —— 470 kΩ 配 2.2 µF 正解 1.034 秒，直接相乘得 1,034 若當秒就是 17.23 分鐘，差一千倍而且不會報錯）。
  Formula 卡片 #34 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 40 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-24.

- **2026-10-23**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/lc-resonant-frequency.html`（#61 · 工程 · Pro，LC 諧振頻率 f₀ = 1/(2π√LC) 的反直覺之處全在那個根號 —— 100 µH 配 100 pF 先換成 10⁻⁴ H 與 10⁻¹⁰ F，LC = 10⁻¹⁴、√(LC) 剛好 100 ns，故 ω₀ = 10,000,000 rad/s、除以 2π 得 f₀ = 1,591,549 Hz 即 1,591.55 kHz ＝ 1.59 MHz、週期 T = 628.32 ns，波長 188 公尺正落在台灣 AM 中波波段（約至 1,600 kHz）的高頻端，「中波」之名由此而來、同一組零件就是收音機的選台電路；關鍵在 C 被關在根號裡故 f₀ 與 √C 成反比，電容從 100 pF 加倍到 200 pF 頻率並非減半而是只降 29.29%（1/√2 = 0.7071 倍）得 1,125.4 kHz，誤以為減半的人會算出 795.8 kHz 低了 29.29%，要讓頻率真的減半電容得加到四倍 400 pF 才得 795.8 kHz，反之降到 25 pF 才能翻倍到 3,183.10 kHz，L 與 C 在根號裡完全對稱故電感難湊時固定 L 調 C；反解用 C = 1/((2πf₀)²L)，要讓 100 µH 諧振在 1,000 kHz 需配 253.30 pF，而手上只有 100 pF 時電感也正好要 253.30 µH —— 數字相同不是巧合，所需的 LC 放大倍率固定、分給 L 或 C 皆同；整個波段才看得出威力：AM 要從 530 kHz 掃到 1,600 kHz，取 L = 240 µH 則需 375.73 pF 至 41.23 pF，電容範圍要 9.11 倍而頻率只變 3.02 倍，因為 (1,600÷530)² = 9.11 又是倍率平方那條規則，這解釋了老收音機可變電容規格常寫「40 ～ 400 pF」看似寬鬆、實則得涵蓋 41.23 到 375.73 pF 整段再留餘裕給寄生電容，其規格是被「最大比最小」的比值綁住而非絕對值；兩個實際頻段同屬一條公式 —— 無線充電（Qi）送電線圈取 L = 24 µH 串 68 nF 得 124.58 kHz 正落在 WPC 基本功率型 110 ～ 205 kHz 區間內，該電容若偏大 5% 諧振點掉到 121.58 kHz、下移 3.00 kHz，單看仍在窗內但送受兩端反向偏移時失配量加倍，故槽路電容須挑 C0G／NP0 而非隨溫度偏壓大幅變動的 X7R；另一端 VLF 金屬探測器取 L = 10 mH 配 0.1 µF 得 5.03 kHz，金屬入場改變等效電感使諧振點偏移、L 的變化同樣要過根號才傳到 f₀，靈敏度比的是能否量到千分之幾的頻率變化；容差這次根號站在設計者這邊 —— 電容偏大 5% 時 √1.05 = 1.0247、頻率只降 2.41% 不到容差的一半，L 與 C 都偏大 5% 時根號抵掉平方剛好降 4.76%，但最差情況 L 偏大 10%、C 偏大 5% 會讓標稱 1.59 MHz 實際落在 1.48 MHz、低 6.95% 即絕對值 110.64 kHz，而 AM 電台間隔僅 9 kHz 等於偏掉 12.29 個頻道，想聽的電台早已不在刻度上，這才是調諧電路一定留一顆微調電容（trimmer）的原因 —— 不是設計算錯，而是容差在頻率軸上的位移遠超過頻道寬度；最高頻的錯誤是把 µH 和 pF 直接代進公式，它不會報錯只給出單位看起來很正常的荒謬值：代成 100 與 100 得 0.00159 Hz，比正確答案小十億倍，因 µ 配 p 合起來要退 18 個數量級、開根號後 9 個恰是 Hz 到 GHz 的距離，快速自檢是 µH 配 pF 必落 MHz 級、mH 配 µF 必落 kHz 級，第二名則是忘了開根號寫成 1/(2πLC)，量綱當場就不對）。
  Formula 卡片 #61 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 33 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-23.

- **2026-10-22**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/mechanical-work.html`（#37 · 工程 · Free，機械功 W = F d 的關鍵不在乘法而在「力與位移必須同向」這個前提，一般式 W = F d cos θ 把折扣寫明：25 公斤的箱子抬上 1.5 公尺貨架，先把質量換成力 F = 25 × 9.81 = 245.25 N，夾角 0° 故作功 245.25 × 1.5 = 367.875 J，恰等於貨物增加的重力位能；搬 100 箱累積 36,787.5 J 折合 8.79 大卡，數字小不是公式錯，而是人體把食物能量轉成機械功的效率本來就低；θ 的折扣逐級驗證 —— 200 N 拉 10 m 水平施力得 2,000 J，改成繩索斜拉 30° 只剩 2,000 × 0.866 = 1,732.05 J、白費 267.95 J 即 13.40%，到 90° 時 cos 90° = 0、提著 20 公斤行李箱走平路整段機械功是 0 J（手痠源於肌肉持續收縮的代謝消耗，但行李箱的動能與位能從頭到尾沒變），同一個 90° 也解釋等速圓周運動的向心力不作功、月球公轉數十億年萬有引力一焦耳的功都沒作，這正是軌道速率能長期維持的原因；最高頻的兩個錯誤是把 θ 取成斜面傾角（沿 30° 斜坡推箱時推力與位移同向、夾角 0° 應乘 1 而非 0.866）與把公斤直接當成力（忘了乘 9.81 答案就差 9.81 倍）；功與功率的分野直接變成採購成本 —— 同一筆 367.875 J 用 2 秒抬是 183.94 W、0.5 秒甩上去是 735.75 W，功相同而功率差四倍，載重 600 公斤的電梯上升 30 公尺總功 5,886 × 30 = 176,580 J 是物理下限且與時間無關，但限定 20 秒走完即需 8,829 W、再除以馬達效率 85% 得軸端 10.39 kW，故電梯設計的成本槓桿不在重量而在速度要求，按 8.83 kW 輸出值挑型號會爬不動；負功則說明能量流向反轉：把同一箱貨從架上放回地面施力向上而位移向下、夾角 180° 得 −367.875 J，對應下樓與放下重物時肌肉在吸收能量（離心收縮），動摩擦力更是恆為負功，μ = 0.4 推 50 公斤木箱 8 公尺摩擦作功 −1,569.6 J、人為維持等速必須輸出 +1,569.6 J 且全數轉為接觸面的熱、一絲都沒存進動能，正負相抵合力作功為零恰好印證功能定理；最後用健身房收束量級落差 —— 槓鈴 80 公斤深蹲 10 下機械功 784.8 × 0.5 × 10 = 3,924 J 僅 0.94 大卡，取運動生理學最樂觀的 25% 機械效率回推代謝端為 15,696 J 即 3.75 大卡，器材螢幕的卡路里與公式結果相差四倍以上而兩者都沒錯，一個是輸出端一個是輸入端，餘下 75% 變成體熱即流汗的由來）。
  Formula 卡片 #37 由 placeholder 轉為連結；Tier 與文章一致（Free），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 30 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-22.
- **2026-10-21**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/resistors-in-parallel.html`（#33 · 工程 · Free，並聯總電阻是倒數相加、兩顆時可簡化為乘積除以和（僅兩顆成立，三顆以上要老實加倒數），同樣由兩個事實推得而非規定：並聯兩端是同兩個節點故各支路電壓皆為 V，再由克希荷夫電流定律 I = V/R₁ + V/R₂ = V·(1/R₁ + 1/R₂) 對照 I = V/R總 即得；以 220 Ω 並 330 Ω 接 12 V 實算，總電阻 220 × 330 ÷ 550 = 132 Ω，不只小於 330 Ω、連比最小的 220 Ω 都還少 88 Ω，因此「算出來大於任一顆就是算錯了」可當即時合理性檢查；總電流 12 ÷ 132 = 90.91 mA，拆成 220 Ω 吃 54.55 mA（60%）、330 Ω 吃 36.36 mA（40%），兩路相加回到 90.91 mA，印證等效電阻的意義是電源分不出接的是一顆 132 Ω 還是兩顆；比例反過來是重點 —— 並聯裡電阻是阻力不是權重，阻力小的路走的人多，故分流定則 I₁ = I × R₂ ÷ (R₁ + R₂) 的分子必須放**對方**的阻值，與串聯分壓 V₁ = V × R₁ ÷ R總 形式像但分子換人，這正是常見錯誤的根源：照搬分壓寫成 90.91 × 220 ÷ 550 = 36.36 mA 看似合理，實際剛好是另一條支路的電流、兩路被完整對調，阻值接近時誤差小到看不出來、差十倍就錯一個量級；倒數相加另帶三個結論 —— n 顆同阻值並聯即 R/n（兩顆 330 Ω 直接 165 Ω）、並聯不是取平均（220 與 330 的平均 275 Ω，真值 132 Ω 不到一半，真要類比是調和平均家族）、差距大時小的那顆說話（1 kΩ 並 100 kΩ 得 990.10 Ω，只被拉低 9.90 Ω 即 0.99%，這是高阻抗量測點幾乎不影響原電路的原因）；實務三用途為湊阻值（需要 75 Ω 而 E12 只有 68 與 82，兩顆 150 Ω 並聯剛好）、分攤功率（6 V 跨 75 Ω 耗散 36 ÷ 75 = 0.48 W 會燒掉單顆 1/4 W，改兩顆 150 Ω 各承受 0.24 W 雖落在額定內但用掉 96%、餘裕太薄，實務改 1/2 W 或並三顆）、以及家用插座全並聯因而各電器同電壓、拔一個不影響其他；功率檢查必須逐顆做 —— 本文 220/330 接 12 V 總耗散 144 ÷ 132 = 1.09 W 分成 0.65 W 與 0.44 W，前者已是 1/4 W 額定的 2.62 倍，總功率在範圍內不代表每顆都安全；放大到配電箱是同一條公式：110 V 迴路並聯 1,200 W 吹風機與 800 W 電熱水瓶，合計 2000 W、電流 2000 ÷ 110 = 18.18 A，對 15 A 無熔絲開關是 1.21 倍故跳電是設計上該發生的事，換算等效電阻則是 10.08 Ω 並 15.125 Ω 得 6.05 Ω 比任一台都小 —— 迴路電阻下降電流就上升，所以延長線「再多一台應該沒差」的直覺是錯的，而跳電取決於同時使用的功率總和而非電器數量，高瓦數電器要分迴路不是分插座）。
  Formula 卡片 #33 由 placeholder 轉為連結；Tier 與文章一致（Free），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 27 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-21.

- **2026-10-20**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/resistors-in-series.html`（#32 · 工程 · Free，串聯總電阻直接相加是 KVL 加歐姆定律的一行結果而非規定：電流處處相同、繞一圈電位回原值，故 V = I·R₁ + I·R₂ + I·R₃ = I·(R₁+R₂+R₃)，括號內即等效電阻，只用到乘法分配律所以幾顆都成立；以 100 Ω、220 Ω、330 Ω 接 12 V 實算，總電阻 650 Ω、電流 12 ÷ 650 = 0.01846 A 即 18.46 mA 對整串都成立，電壓則按比例切開為 1.85 V／4.06 V／6.09 V（佔比 15.4%／33.8%／50.8%）加回來正好 12 V，說明電阻在串聯裡是比例權重不是絕對值 —— 三顆同時放大十倍成 1 kΩ／2.2 kΩ／3.3 kΩ 分壓完全不變、只有電流降到十分之一；附帶結論是串聯不放大百分比公差，兩顆 220 Ω ±5% 最壞各偏 11 Ω、合計 22 Ω，而 440 Ω 的 5% 也是 22 Ω，絕對誤差相加但相對誤差守恆，並聯則因倒數相加更接近調和平均；實務用途其實是湊值，12 V 點 V_F = 3.2 V／20 mA 的白光 LED 需 (12 − 3.2) ÷ 0.02 = 440 Ω，但 440 Ω 不在 E12 系列、市售只有 390 Ω 與 470 Ω，兩顆 220 Ω 串聯剛好命中，且功率同時被攤開 —— 整串 0.02² × 440 = 0.176 W 即 176 mW，單顆只承受 88 mW，對 1/4 W 的 250 mW 額定有近三倍餘裕，若用單顆 440 Ω 則 176 mW 對 250 mW 僅剩 1.4 倍、密閉外殼會明顯發燙；串聯相加的對象不限外接電阻，四顆 1.5 V AA 串成 6 V 時內阻也一起相加成 4 × 0.2 = 0.8 Ω，驅動 5 Ω 馬達時總電阻 5.8 Ω、電流 6 ÷ 5.8 = 1.03 A，其中 0.83 V 耗在內阻發熱、馬達只拿到 5.17 V，這解釋了電池越舊越沒力與高電流應用該選低內阻電芯而非一味堆串數；常見錯誤為把分壓器當電源用，兩顆 1 kΩ 從 12 V 中間抽出空載確實是 12 × 1000 ÷ 2000 = 6 V，但接上同樣 1 kΩ 負載後下半部等效變 500 Ω、輸出掉到 12 × 500 ÷ 1500 = 4 V，分壓器只適合餵運放或 ADC 這類高阻抗輸入，供電給實際負載該用降壓轉換器或線性穩壓器 —— 萬用電表量得到 6 V 只因電表幾乎不吃電流）。
  Formula 卡片 #32 由 placeholder 轉為連結；Tier 與文章一致（Free），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 33 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-20.

- **2026-10-19**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/electrical-power.html`（#31 · 工程 · Free，P = VI 不是實驗歸納的經驗式而是單位定義的直接結果：1 W = 1 J/s、1 V = 1 J/C、1 A = 1 C/s，庫侖相消後剩下焦耳／秒；110 V 插座配 10 A 的快煮壺是 1,100 W，5 V／2 A 的手機充電器只有 10 W，兩者差 110 倍，解釋了為何快煮壺要獨立插座；反推同樣成立，1.2 kW 冷氣換算 1,200 W 接 220 V 專線得 1,200 ÷ 220 = 5.45 A，這個數字決定拉幾號線與選幾安培的無熔絲開關；電費只差兩個乘法 —— 1.2 × 8 × 30 = 288 度、以每度 5 元概算為 1,440 元（註明非台電公告費率），同法量化省電效益，60 W 白熾換 10 W LED 每天 5 小時一年省 (60 − 10) ÷ 1,000 × 5 × 365 = 91.25 度、456.25 元，回收期不到半年；代入歐姆定律得兩個等價變形 P = I²R 與 P = V²/R，以 11 Ω 加熱線三路驗算同得 1,100 W，並點出 I²R 的真正意義是導線損耗隨電流平方成長 —— 送同樣 1,100 W、導線 0.5 Ω，110 V 走 10 A 燒掉 50 W，220 V 走 5 A 只燒 12.5 W，電壓加倍損耗變四分之一、省 37.5 W，這就是台電 345 kV 超高壓輸電與快充從 5 V 爬到 20 V 的同一個理由；行動電源的 mAh 量電荷不是能量，20,000 mAh × 3.7 V = 74 Wh，扣掉升壓與線損約 15% 剩 62.9 Wh，餵 10 W 手機約 6.29 小時，標稱電壓 3.6 V 與 3.7 V 之差即 2.7% 能量，判斷依據應為 Wh —— 也是航空隨身電池以 100 Wh 為界的單位；常見錯誤為交流電的 V × I 是伏安不是瓦特，220 V × 6 A = 1,320 VA 在功率因數 0.9 下實功率只有 1,188 W，用 VA 當 W 挑 UPS 會買小）。
  Formula 卡片 #31 由 placeholder 轉為連結；Tier 與文章一致（Free），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 26 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-19.

- **2026-10-18** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/dot-product-2d.html`（#60 · 數學 · Pro，a·b = x₁x₂ + y₁y₂ 為什麼是對應相乘再相加、結果為什麼是純量不是向量：以 200 牛頓拉力與地面夾 30 度拉箱子走 10 公尺切入，水平分力 200 × cos 30° = 173.21 牛頓、垂直分力 100 牛頓乘零位移不做功，正確做功 1,732.05 焦耳，直接拿 200 × 10 得 2,000 會高估 267.95 焦耳；用 a = (3, 4)、b = (12, 5) 走完 3 × 12 = 36、4 × 5 = 20 → 56 的兩步，說明 x 分量不會乘到 y 分量是整條公式唯一的設計理由；b 換成 a 自己得 a·a = 9 + 16 = 25 = |a|²，指出長度是內積的特例、比大小時直接比 a·a 可省一次開根號；以符號分類夾角 —— |a||b| = 65、cos θ = 56 ÷ 65 = 0.8615 → 30.51 度，反轉成 (−12, −5) 絕對值仍 56 但符號為負、夾角 149.49 度，(−4, 3) 得 0 代表垂直，並說明判垂直算內積是否為零比反三角快且避開浮點誤差；投影長度 56 ÷ 13 = 4.31 接回做功，正規化後即餘弦相似度；財務情境公式一字不改，0.6 × 8% + 0.4 × 3% = 4.8% + 1.2% = 6%，點出所有加權平均都是一次內積；常見錯誤含把內積當兩長度相乘（56 vs 65，高估 16.07%）、把結果當向量寫成 (36, 20) 漏掉相加、以及與外積 x₁y₂ − x₂y₁ = 33 混用）。
  Formula 卡片 #60 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 21 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-18.

- **2026-10-17** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/vector-magnitude.html`（#59 · 數學 · Pro，|v| = √(x² + y²) 的分量不能直接相加：往東 1,200 公尺再往北 900 公尺，街道路程 2,100 公尺但直線距離只有 1,500 公尺，差 600 公尺等於多走 40%；以 (3, 4) → 9 + 16 = 25 → 5 立下平方消負號、開根號換回長度的兩步，並用 (−8, 15) → 64 + 225 = 289 → 17 示範負分量；兩段位移相加示範「路程會相加、位移不會」—— a = (1200, 900) 與 b = (−400, 300) 合成 (800, 1,200) 長 1,442.22，而兩段長度加總 2,000，差 557.78 是往回走的 400 公尺折抵掉的；單位向量 (3, 4)/5 = (0.6, 0.8) 驗算 0.6² + 0.8² = 1、方向角 atan(4 ÷ 3) = 53.13 度；換到無人機水平 12 m/s 爬升 5 m/s 得速率 13 m/s、爬升角 22.62 度，公式一字不改；末段點出比大小與算動能時 |v|² = x² + y² = 169 就夠，½ × 1.2 × 169 = 101.4 焦耳，開根號再平方是白做；常見錯誤含直接相加 8 + 15 = 23 高估 35.29%、把負號帶進平方得 −64 + 225 → 12.69 比分量 15 還小的量級攔截法則、以及忘記開根號把 289 當答案）。
  Formula 卡片 #59 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 33 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-17.

- **2026-10-16** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/geometric-series-sum.html`（#58 · 數學 · Pro，S = a(1 − qⁿ)/(1 − q) 的 q 是 1.03 不是 0.03：年存 100,000 元、利率 3%、連存十年結算 1,146,388 元，投入 1,000,000、利息 146,388；以公式版（1.03¹⁰ = 1.3439 → 年金因子 11.4639）與逐筆到期值版（第 1 筆滾 9 年 130,477、第 5 筆 115,927、第 10 筆 100,000）兩條獨立路徑交叉驗算同一筆終值；加法 vs 乘法對照同為 10,000 起跳 10 期，等差第 10 項 19,000／和 145,000，等比 q = 1.1 第 10 項 23,579／和 159,374，差 14,374，點明 1.1 連乘十次是 2.59 倍而非把 10% 累加；期初年金整串乘 1.03 得 1,180,780，多 34,392；q < 1 收斂段以永續年金 50,000/0.04 = 1,250,000 對照有限 30 年版 864,602（69.17%）與貨幣乘數準備率 10% 極限 1,000 億、前 10 輪 651.32 億（65.13%），量化「收斂」與「收斂得快」是兩件事；常見錯誤把利率當公比得 103,093，正確值是它的 11.12 倍，附量級攔截法則「q > 1 的等比和不可能小於本金總額」）。
  Formula 卡片 #58 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 32 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-16.

- **2026-10-15** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/circular-sector-arc-length.html`（#28 · 數學 · Pro，L = rθ 的 θ 只吃弧度：吊臂 25 公尺旋轉 70 度掃過 30.54 公尺，把 70 當弧度得 1,750 會差 57.3 倍、且是整圓周長 157.08 的 11.14 倍可做量級攔截；以弧度版、角度版 (70/360)×2πr、由扇形面積反解 L = 2A/r = 2×381.79/25 三條獨立路徑交叉驗算同一條弧，附 1～90 度的弧弦誤差表（0.0013 % → 11.0721 %）並點明該比值與半徑無關；跑道分道 ΔL = 2πΔr 解釋 1→2 道錯開 7.04、之後每道 7.67、第 8 道一圈多 53.03 公尺；地球半徑 6,371 公里下緯度 1 度 = 111.19 公里、1 角分 1.8532 與海里 1.852 僅差 0.067 %；反解 θ = L/r 與圈數 θ = 2πN 的車輪里程 219.91 公尺）。
  Formula 卡片 #28 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 41 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-15.

- **2026-10-14** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/circular-sector-area.html`（#27 · 數學 · Pro，½r²θ 的 θ 只吃弧度：灑水器射程 6 公尺、擺動 120 度覆蓋 37.70 平方公尺，角度直接代入得 2,160 會差 57.3 倍；用角度版 (θ°/360)πr²、弧長版 ½Lr 兩條獨立路徑交叉驗算同一答案，附 30～360 度的弧長面積對照表與「比值恆為 r/2 = 3」、10 吋披薩切 8 片單片 9.82 平方吋；半徑與角度各加 16.67 % 的槓桿對比（36.11 % vs 16.67 %）、已知面積 50 反解圓心角 159.15 度，並區分直徑誤代差 4 倍與弓形 ½r²(θ−sin θ) = 22.11 只佔扇形 58.65 %）。
  Formula 卡片 #27 由 placeholder 轉為連結；Tier 與文章一致（Pro），分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 45 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-14.

- **2026-10-13** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/exponential-growth-decay.html`（#100 · 數學 · Pro，A = A₀·e^(kt) 不分成長衰減、差別只在 k 的正負：以 200 毫克咖啡因半衰期 5 小時算到睡前剩 65.98 毫克、降到 10 % 需 16.61 小時；成長側由 90 天 1,200→4,800 人反解 k = ln4/90、倍增時間 45 天並點出外推一年得 331,794 人的失效邊界；換底 1.05^t = e^(t·ln1.05) 與複利終值交叉驗算、72 法則精度、半衰期 3 與 7 小時的指數放大、線性近似 e^x ≈ 1+x 的 kt 界線）。
  Formula 卡片 #100 由 placeholder 轉為連結；Tier 與文章一致，分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 49 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-13.
- **2026-10-11** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/discriminant.html`（#24 · 數學 · Pro，以 40 公尺圍籬圍出指定面積為例，說明 Δ = b²−4ac 的正負如何在解方程式之前判斷實根個數，並延伸到頂點高度 −Δ/(4a)、兩根差 √Δ/|a|、完全平方數與有理根、Δ 趨近 0 時尺寸的敏感度）。
  Formula 卡片 #24 由 placeholder 轉為連結；Tier 與文章一致，分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 46 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-11.
- **2026-10-10** — 新增第五個內容區「日常記事」`daily/`（非技術的個人記事，如詩作）：
  首頁新增 `#daily` 區塊與導覽連結（Contact 編號改為 04）；藏頭詩由 `writing/` 移入
  `daily/2026-10-10-zhonghua-minguo-acrostic-poem.html`（舊網址不保留）；`scripts/regen_sitemap.py`
  納入 daily 區並補測試（44/44 通過）。
  Added a new "Daily notes" section (`daily/`) for non-technical posts; moved the acrostic poem there and taught the sitemap generator about it.
- **2026-10-10** — 人工發布 1 篇文章：
  `writing/2026-10-10-zhonghua-minguo-acrostic-poem.html`（〈中華民國〉藏頭詩與賞析：國慶七言絕句、平仄格律表、初稿第三句失黏與重字的修改過程、逐句賞析）。
  首頁 Writing 區置頂新增條目，sitemap 重生（writing 94 篇）。
  Published 1 writing post by hand: a National Day acrostic poem with meter table and commentary.
- **2026-10-10** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/herons-formula.html`（#26 · 數學 · Pro，海倫公式三邊長求三角形面積：半周長 s 的角色、把周長當半周長會得到 11.4 倍答案、與底乘高／勾股／等邊公式交叉驗算、量錯最短邊的槓桿最大）。
  Formula 卡片由 placeholder 轉為連結，Tier 一致故分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 40 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-10.
- **2026-10-09** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/sphere-surface-area.html`（#99 · 數學 · Free，球的表面積 4πr²：四個大圓的來由、直徑與周長換算、半球曲面與底面、表面積與體積的關係）。
  Formula 卡片由 placeholder 轉為連結，Tier 一致故分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-09.

- **2026-10-07** — 修正 5 個公式頁的閱讀增強腳本路徑：
  `formulas/arithmetic-mean.html`、`distance-formula.html`、`mortgage-payment.html`、`newtons-second-law.html`、`universal-gravitation.html`
  原本引用 `../article.js`（站台根目錄沒有此檔，線上 404），改為與其他 46 頁一致的 `../writing/article.js`。
  修正後這 5 頁恢復自動目錄、捲動高亮與閱讀進度條（自 2026-06-07／06-18 起失效）。由 /bobo-ops 巡檢發現，經人工核可修正。

- **2026-10-04**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/arithmetic-series-sum.html`（#29 · 數學 · Free，等差數列和 S = (n/2)[2a + (n−1)d]：a 首項／d 公差／n 項數三輸入拆解、1 加到 10 得 55 與 d = 0 退化為 10 × 100 = 1,000、高斯配對 1 + 100 = 101 配成 50 組得 5050、改寫成項數 × 首末平均 (1 + 100)/2 = 50.5、52 週存錢法末項 10 + 51 × 10 = 520 元與首末和 530 乘 26 組得 13,780 元（後半年 26 週占 74.5%）、365 天版 66,795 元為 52 週版的 4.85 倍（和對 n 平方級、對 d 線性）、常見錯誤「n 是項數不是末項」用 (100 − 7) ÷ 3 = 31 加一得 32 項算出 1,712，誤代 n = 100 得 15,550 為正確值的 9.08 倍、等額本金房貸借 1,200,000 元分 12 期月利率 0.5%：每期本金 100,000 元、首期利息 6,000 元、每期遞減 500 元，利息總額 (12/2)(2 × 6,000 − 11 × 500) = 39,000 元，並以 1 + 2 + … + 12 = 78 乘 500 交叉驗證，同時點明等額本息的利息不是等差數列）。
  Formula 卡片由 placeholder 轉為連結（47 → 46），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 20 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-04.

- **2026-10-01**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/linear-function.html`（#22 · 數學 · Free，一次函數 y = ax + b：手機資費 100x + 399 得 0 GB 399 元與 3 GB 699 元、台北計程車續程 5 × (1000 ÷ 200) = 25 元／公里與 b = 85 − 25 × 1.25 = 53.75、代入 3/4/5 公里得 128.75／153.75／178.75 元且差值恆定 25、階梯跳表 3,750 公尺共 19 段（18.75 進位）實收 180 元比直線多 1.25 元、兩點求斜率 (212 − 32) ÷ (100 − 0) = 1.8 得 F = 1.8C + 32、25 °C 為 77 °F 與 37 °C 為 98.6 °F、反函數 100 °F 為 37.8 °C、兩刻度唯一重合 −32 ÷ (1.8 − 1) = −40、咖啡店邊際貢獻 250 − 120 = 130 元與損益兩平 39,000 ÷ 130 = 300 杯、交點營收與成本同為 75,000 元、月賣 400 杯利潤 13,000 元）。
  Formula 卡片由 placeholder 轉為連結（48 → 47），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 22 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-10-01.

- **2026-09-30**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/common-logarithm.html`（#21 · 數學 · Free，常用對數 log x：log 2 = 0.3010、log 1 = 0、log 100 = 2、pH 2 與 pH 7 差 5 級即濃度差 100,000 倍、音壓兩倍 6.0206 分貝、功率十倍 10 分貝、芮氏每級能量 31.6228 倍與差 2 級 1000 倍、換底 ln 10 = 2.3026 與 ln 2 = 0.6931 除得 0.3010、6% 翻倍 11.8957 年、運算律 log 4 + log 25 = 2 與 10 × log 2 = 3.0103 = log 1024、2¹⁰⁰ 位數 30.103 取整加 1 得 31 位、log(a+b) ≠ log a + log b 反例）。
  Formula 卡片由 placeholder 轉為連結（49 → 48），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 27 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-30.

- **2026-09-29** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/natural-logarithm.html`（#20 · 數學 · Free，自然對數 ln x：ln 2 = 0.6931、ln e = 1、6% 年報酬翻倍 11.8957 年對 72 法則的 12 年、5% 需 14.2067 年差 2.3110 年、連續複利翻倍 11.5525 年少 0.3432 年、20 年三倍反解 5.6467%、運算律 ln 6 = ln 2 + ln 3 = 1.7918、換底 log₂1000 = 9.9658、碳十四衰減常數 0.000121 與剩 25% 定年 11,460 年、ln(a+b) ≠ ln a + ln b 反例）。
  Formula 卡片由 placeholder 轉為連結（50 → 49），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 24 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-29.

- **2026-09-28** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/exponential-function.html`（#19 · 數學 · Free，自然指數 eˣ：伯努利複利極限收斂到 e = 2.718281828、100 萬 6% 30 年年複利 5,743,491 對連續複利 6,049,647 差 306,156 元、泰勒級數 9 項手算、eˣ 常用值表、咖啡因半衰期衰減 32.99 毫克、連續複利 EAR 6.18% 對月複利 6.17%、e^(a+b) ≠ e^a + e^b）。
  Formula 卡片由 placeholder 轉為連結（51 → 50），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 26 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-28.

- **2026-09-27** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/cube-root.html`（#18 · 數學 · Free，∛x 立方根：2000 公升立方體水塔邊長 1.2599 公尺、夾擠法與牛頓迭代手算開立方、1–12 立方根表、三年年均成長率 16.96%、∛(a+b) ≠ ∛a + ∛b 與負數可開立方根）。
  Formula 卡片由 placeholder 轉為連結（52 → 51），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 31 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-27.

- **2026-09-26** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/square-root.html`（#17 · 數學 · Free，√x 平方根：200 m² 地坪邊長 14.142 公尺、夾擠法與牛頓迭代手算開方、1–15 平方根表、√(a+b) ≠ √a + √b）。
  Formula 卡片由 placeholder 轉為連結（53 → 52），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 33 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-26.

- **2026-09-25**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/cube.html`（#16 · 數學 · Free，x³ 立方：2 公尺見方水塔 8 m³／8,000 公升、邊長加五成體積變 3.375 倍、平方立方定律）。
  Formula 卡片由 placeholder 轉為連結（54 → 53），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 38 case）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-25.

- **2026-09-24**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/square.html`（#15 · 數學 · Free，x² 平方：144 m² 換算 43.56 坪、邊長加倍面積變 4 倍、(a+b)² 的交叉項）。
  Formula 卡片由 placeholder 轉為連結（55 → 54），Tier 一致故分類計數與註腳不動。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 36 cases）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-24.
- **2026-09-23**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/cone-volume.html`（#10 · 數學 · Free，⅓πr²h 三步拆解；除以 3 來自同底同高圓柱裝得下三個圓錐，r 帶平方所以半徑加倍體積四倍、高加倍只有兩倍；最常見的錯是把沿外側量到的斜高 12.37 當垂直高 12，高估 3.08%；錐球柱在 h=2r 時是 1:2:3）、`formulas/triangle-perimeter.html`（#12 · 數學 · Free，P = a+b+c 沒有係數，出錯的是三角不等式——5、6、12 圍不起來，固定兩邊 5、6 時 12 < P < 22；周長倍率等於邊長倍率、面積要平方，放大 2.5 倍是 2.5 對 6.25；周長固定面積不固定，同樣 126 公尺圍等邊比 28／45／53 直角三角地多 21.2%）。
  Formula 卡片 #10、#12 由 placeholder 轉為連結，Tier 皆一致故分類計數與註腳不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 18+33 case 全過）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-09-23.

- **2026-09-21**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/cuboid-volume.html`（#9 · 數學 · Free，長×寬×高只是起點，卡住人的是換算：60×40×30 紙箱＝72,000 cm³＝72 公升＝0.072 CBM；「才」有 28,316.85 與 27,000 兩種口徑，同箱差 4.88%，是報價對不攏的主因；體積重除數 5000 等於假設每立方公尺 200 公斤，同箱 14.4 kg 對 12 kg；等比放大走三次方，三邊各放大 1.1 倍容積變 1.331 倍）。
  Formula 卡片 #9 由 placeholder 轉為連結，Tier 一致故分類計數與註腳不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 24 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-21.

- **2026-09-14**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/percentage.html`（#14 · 數學 · Free，百分比算錯幾乎都錯在分母：漲 6% 之後要跌 5.66% 才回得到原點；百分點與百分比之別用 1,000 萬房貸實算，利率升 1 個百分點＝升 50%，月付金只升 14.06%；連續調整相乘不相加，漲 10% 再打 8 折淨降 12%）。
  Formula 卡片 #14 由 placeholder 轉為連結，Tier 一致故分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 22 案全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-14.

- **2026-09-13** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/cylinder-volume.html`（#8 · 數學 · Free，πr²h 就是底面積乘高，r 的平方項讓加粗的容量增幅是加高的兩倍；含公升換算、直徑與周長反解半徑，以及同底同高圓柱:球:圓錐 3:2:1）。
  Formula 卡片 #8 由 placeholder 轉為連結，Tier 一致故分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-13.

- **2026-09-12**（今日）— 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/circle-circumference.html`（#5 · 數學 · Free，2πr 是 π 定義的移項，400 公尺跑道每往外一道固定多 7.67 公尺且與跑道大小無關）、
  `formulas/rectangle-perimeter.html`（#6 · 數學 · Free，2(l + w) 的一次性 vs 面積的二次性，踢腳板扣開口加耗損的實際採購量）。
  Formula 卡片 #5、#6 由 placeholder 轉為連結，Tier 一致故分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-09-12.

- **2026-09-10**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/trapezoid-area.html`（#4 · 數學 · Free，用「複製一份旋轉半圈拼成平行四邊形」解釋為何除以 2、
  中位線 (a+b)/2 × 高的等價寫法、780 m² 梯形地以主公式／中位線／矩形+三角形三路徑交叉驗算、
  拿斜腰 5.0 當高會高估 25.0% 的等腰梯形錯算並以勾股定理回推真高 4.0、
  a=b 退化成矩形與 a=0 退化成三角形的兩個端點檢查、坪係數 0.3025 與公分／公尺面積差 10,000 倍）。
  Formula 卡片 #4 由 placeholder 轉為連結（Tier 一致，分類計數不動）；sitemap 已重生。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 22 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-10.

- **2026-09-08**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/triangle-area.html`（#3 · 數學 · Free，用「複製一份拼成平行四邊形」解釋為何除以 2、
  拿斜邊當高會高估 66.7% 的山牆錯算、鈍角三角形的高落在底邊延長線外、
  13/14/15 三角形換底自我驗算同得 84、三邊 28/45/53 的三角地以海倫公式與 ½bh 交叉驗證同得 630 m²、
  單位未統一時公分／公尺面積差 10,000 倍）。
  Formula 卡片由 placeholder 轉為連結（64 → 63），Tier 與名稱／表達式皆與文章一致，分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 21 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-08.

- **2026-09-06** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/rectangle-area.html`（#2 · 數學 · Free，長乘寬為何是面積的數格子解釋、
  坪的精確係數 400/121 與 0.3025、公分／公尺單位差 10,000 倍的量綱陷阱、
  L 形空間切割法與補滿法互為驗算、周長與面積混淆、權狀含公設 32% 的實坪換算、
  地板 10% 耗損的採購量與材料費）。
  Formula 卡片由 placeholder 轉為連結（65 → 64），Tier 與名稱／表達式皆與文章一致，分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 24 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-06.

- **2026-09-05** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/sphere-volume.html`（#7 · 數學 · Free，阿基米德「球為外接圓柱三分之二」的推導、
  直徑 πd³/6 與周長 C³/(6π²) 兩條換算、由體積反解半徑 ∛(3V/4π)，含半球 (2/3)πr³、
  球殼 (4/3)π(R³−r³)、把直徑當半徑的 8 倍錯誤與漏掉 4/3 的 25% 短缺）。
  Formula 卡片由 placeholder 轉為連結（66 → 65），Tier 與名稱／表達式皆與文章一致，分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 19/19）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-05.

- **2026-09-02**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/circle-area.html`（#1 · 數學 · Free，πr² 的扇形拼合推導、直徑／周長／反解半徑三條換算路徑，
  含環形 π(R²−r²)、把直徑當半徑的 4 倍錯誤、π 取 3 的 4.51% 短缺，以及 12 吋 vs 兩個 9 吋披薩對照）。
  Formula 卡片由 placeholder 轉為連結（67 → 66），Tier 與名稱／表達式皆與文章一致，分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 16/16）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-02.

- **2026-09-01**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/daily-water-intake.html`（#98 · 健康 · Free，體重 × 30 mL 的每日水分需求公式，
  含 30/35 係數之爭、EFSA 總水分定義、Holliday–Segar 4-2-1 分段法對照與 ACSM 運動補水加成）。
  Formula 卡片由 placeholder 轉為連結（68 → 67），Tier 與名稱／表達式皆與文章一致，分類計數不變。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 21/21）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-09-01.

- **2026-08-31**（同日第二次）— 刪除 `scripts/regen-sitemap-writing.py`（2026-06-08 建立，
  2026-08-05 起已是轉呼叫的相容層）。查核後全站無任何可執行呼叫者：launchd 排程、技能檔、
  settings.json 皆未提及，只有兩處文件字串。**刪除的真正理由不是「沒人用」而是它會說謊**——
  它硬寫 `--section writing`，所以同日 guides 併入後，任何走舊入口的呼叫都會**安靜地少重生一區**，
  而它印的棄用提醒還停在「可一併重生 formulas 區」。連帶更新 `regen_sitemap.py` 的溯源註記
  （標明該檔已刪，讓日後 grep 到的人不會以為 repo 壞了）與 `/boboweb` 技能檔第 5 步的描述。
  檔案內容由 git 保存（`54abce4`、`20ef628`），需要時可還原。
  Removed the regen-sitemap-writing.py compatibility shim. It had no executable callers, but the
  real reason is that it hardcoded --section writing: after guides was folded in the same day, any
  call through the old entrypoint would have silently regenerated one section too few.

- **2026-08-31** — sitemap 產生器納入 guides 區（非發文，改的是工具）：
  ①**動機**：guides 那行原本手動維護（08-30 的紀錄還明寫「`regen_sitemap.py` 重跑不動該區」），
  等於保留了 08-29 才修掉的那個坑——改了文章但忘記手改 sitemap，**完全沒有症狀**。
  ②**併入時多出兩個既有兩區沒有的需求，兩個都不做就等於沒併**：
  (a) **lastmod 精確到秒**。該篇的改動發生在 2026-08-30 23:53:48，寫成日期型 `2026-08-30`
  依 sitemap 規範等同當日 00:00，**比 sitemap 當時的值還舊**——重生一次就把剛解掉的凍結裝回去。
  改用 `%cI`（W3C datetime 含時區），同日內的改動仍是嚴格較新的值。
  (b) **保留 `changefreq`**。guides 那行本來就有 `monthly`，而 `build_block` 只吐 loc/lastmod/priority，
  直接併入會靜默掉一個既有欄位。兩者都做成 per-section 選填，**writing / formulas 的輸出逐字不變**。
  ③**驗證**：TDD 先紅後綠，測試從 30 增至 38 項（新增 guides 精度、changefreq 只出現在該區、
  欄位順序、`<!-- Guides -->` 註解不被吃、別區不被動、冪等、重生後仍是合法 XML）；
  對真實 sitemap 跑出 **byte-for-byte 無差異**，再故意把值改成 `2026-01-01` 重跑，確認它
  **真的會糾正**而不是掃描範圍空掉的假通過。`test_verify_formula_math` 46/46 同步不受影響。
  ④連帶更新 `/bobo-autopublish` 技能檔 Phase 3-C 的描述（它呼叫的是不帶 `--section` 的
  `regen_sitemap.py`＝`all`，所以 guides 自 2026-08-31 起已納入每日自動化）。
  Folded the hand-maintained guides entry into regen_sitemap.py so it can no longer silently freeze.
  Required two new per-section options — second-precision lastmod and changefreq preservation —
  without changing a byte of the writing/formulas output. Tests 30 -> 38, TDD red first.

- **2026-08-30**（同日第五次，人工）— `guides/mac-mini-vs-mac-studio-2026.html` 新增「多機叢集」整節，補上前一版漏掉的 Thunderbolt 4／5 使用情境分野：
  ①**核心缺口**：前一版把 Thunderbolt 定位成「接周邊與螢幕，不是擴充算力」，這句話在 TB5 世代是錯的。macOS 26.2 起支援 RDMA over Thunderbolt，可把多台 Mac 的統一記憶體串成一個池跑單機裝不下的模型——**而這件事硬性要求 TB5，Mac mini M6（TB4）做不到**。官方依據：Apple 台灣 Mac mini 頁「還能讓你將多部 Mac mini 串連成裝置叢集，以執行更大型的本地 AI 模型」（僅 M5 Pro 段落）、Mac Studio 頁「支援叢集運算，分散式 AI 推論速度提升，最快可達 3 倍」。
  ②**節點上限是埠數推出來的**：全網狀要求每兩台之間一條實體 TB5 線，故上限 = 埠數 + 1（mini M5 Pro 4 台／M5 Max 5 台／M5 Ultra 7 台），N 節點需 N(N−1)/2 條線；市面上無 TB5 switch。Apple 自己示範與標示的都是 4 節點，5／7 台標為理論值。mini 組完 4 節點後 **TB 埠一個不剩**，螢幕只能走 HDMI。
  ③**釐清「官方 3 倍」與「實測 1.6 倍」不衝突**：Apple 註腳 22 寫明測的是 72B **稠密**模型配 32K 提示詞（算力瓶頸，平行化有效）；第三方實測（Geerling 2025-12，4 × M3 Ultra／1.5TB）測的是巨大 MoE，exo + RDMA 在 Qwen3 235B 上是 19.5 → 31.9 tok/s（1.64 倍），而 llama.cpp 走 TCP 反而 20.4 → 15.2（**越串越慢**）。結論：串連買到的主要是容量，速度是附帶的。
  ④**回答「TB5 只有 10 GB/s 怎麼串得動」**：跨機器傳的是活化值（每詞元數 MB）不是權重，瓶頸是往返延遲而非頻寬（TCP 約 300 µs → RDMA 50 µs 以下）；並區分張量平行（會變快、吃延遲）與管線平行（只解決裝不裝得下）。
  ⑤**成本結論（用本頁既有官網實價算的）**：湊 256GB 記憶體池，1 台 M5 Ultra NT$339,900／2 台 M5 Max NT$351,800／4 台 M5 Pro NT$379,600——**單機在售價、頻寬、功率、佈線四項全勝**，因為記憶體單價固定 875 元／GB，串連不會讓那個常數變便宜。串連唯一無可取代的是單機買不到的容量（上限 512GB，10 月底推出）。附七項動手門檻（版本號須完全一致、Recovery 執行 `rdma_ctl enable`、線材須支援 TB5、四台 Studio 峰值 1,920W 超過台灣 110V／15A 迴路的 1,650W 上限等）。
  ⑥連帶更新 title／meta／og／JSON-LD／導覽列／Markdown 匯出／「數字怎麼來的」段（新增第三方數字類別並註明是前一代硬體、只能看趨勢），並在 TB4／TB5 對照表加一列 RDMA。1232px 與 375px 皆 0 溢出、0 擠壓，未引入任何寫死顏色。
  Added a full section on multi-Mac RDMA clustering over Thunderbolt 5, correcting the previous claim that Thunderbolt is only for peripherals. Cluster size is capped by port count (full mesh); Apple's 3x claim and the measured 1.6x are both real but measure different things; and at equal capacity a single machine beats a cluster on price, bandwidth, power and cabling.

- **2026-08-30**（同日第四次，人工）— `guides/mac-mini-vs-mac-studio-2026.html` **全文重寫**，加入記憶體頻寬與 Thunderbolt 兩條新軸線：
  ①**四個售價經官網設定工具逐項核實，全部正確**——因此移除前一版「售價為推估值」的標註。該標註本身是錯的（50,900／94,900／175,900／339,900 皆為官網實算金額）。
  ②**新發現：記憶體加購邊際單價全線一律 NT$875／GB**。七個級距（M6 16→24／16→32、M5 Pro 24→48／24→64、M5 Max 48→64／48→128、M5 Ultra 96→256）換算後完全相同。這使舊版兩張互相矛盾的「售價÷記憶體」表失效——該指標把機殼、散熱、SSD、10GbE 都攤進記憶體，故同批機器換個配置就得出相反結論。改以大數字＋七列驗算表呈現，並附 SSD 邊際單價 17.09 元／GB（記憶體是它的 51.2 倍）。
  ③**新增記憶體頻寬節**：M6 的頻寬綁在容量上（16GB 153GB/s，加購 24／32GB 才是 170GB/s）；Mac Studio 的 128GB 只有 40 核 GPU 版可選，因此 128GB 必然拿到 614GB/s，36GB 版只有 460GB/s。對數軸點圖把四台的統一記憶體頻寬與 TB5／TB4／10GbE／2.5GbE 放在同一條軸上（M5 Ultra 是 TB5 對稱頻寬的 120 倍）。
  ④**新增 Thunderbolt 節**：釐清官網標示的 120Gb/s 是頻寬提升模式（120 下行／40 上行）而非對稱頻寬（80Gb/s）；補上各機埠數、正面埠速度、USB4 上限（Studio 120Gb/s vs mini 40Gb/s）、DP 1.4 與 2.1、單一埠可帶螢幕數（2／3／4／4）。
  ⑤**本地 LLM 段改為可驗算的 roofline**：`tok/s ≈ 記憶體頻寬 ÷ 權重位元組 × 0.70`，取代舊版無來源的體感數字，並明確區分官方數字／推導值／經驗係數三類。
  ⑥**更正舊版兩處事實**：M5 Ultra 記憶體上限是 512GB（36 核／80 核版，官網註明 10 月底推出）而非 256GB；補上媒體引擎階梯（1/1/1 → 1/1/1 → 1/2/2 → 2/4/4）。
  ⑦**修六個既有前端缺陷**：白字壓在 `--accent-gradient` 上三個色停僅 2.14／2.98／2.64:1（漸層是 background-image，掃描器讀不到底色故長期潛伏）；亮色主題未覆寫 `--accent-blue`／`--accent-purple`／`--accent-amber`（2.14／3.96／1.67:1）；兩張重點卡把深色底 `rgba(22,27,39,.8)` 寫死在漸層裡，亮色主題下變成深底配深字；整份樣式表沒有任何 `:focus-visible` 規則；88 個圖示只有 24 個標了 `aria-hidden`；`localStorage.getItem` 未加 try/catch，瀏覽器封鎖網站資料時會讓整包互動初始化中止。另移除假造即時狀態的無限脈動點與漸層標題字，補上 `prefers-reduced-motion`。兩主題各掃 560 個文字元素、皆 0 違規；375px 無溢出。
  Full rewrite adding memory-bandwidth and Thunderbolt axes. Key finding: Apple charges a flat NT$875/GB for unified memory across all seven upgrade tiers and all four chips, which invalidates the old price-per-GB metric. Also fixed six pre-existing frontend defects, including white text on a gradient that no contrast scanner could see.

- **2026-08-30**（同日第三次，人工）— `guides/mac-mini-vs-mac-studio-2026.html` 兩輪內容更正，全部依 Apple 台灣官網實查：
  ①**M6 的 NPU 是「雙 16 核心神經網路引擎」**，原文寫 16 核心；卡片、參數表、Markdown 匯出三處同步更正（M5 Pro 16 核／M5 Max 16 核／M5 Ultra 32 核核對無誤）。
  ②**更正前一版標註**——前一版斷言這些晶片「非 Apple 官方已發表資料、依市場傳聞推估」，實查後這是錯的，四款規格官網都查得到；真正的落差是本頁四台機器的記憶體皆為加購後的客製配置、售價為推估值。標註改寫並附官方起價對照，連帶更正 meta / og / 表格欄名 / 頁尾共 6 處。
  ③**新增「官方標配起售價 × 標配記憶體」對照表**（Mac mini M6 NT$29,900／16GB，M5 Pro NT$59,900／24GB，Mac Studio M5 Max NT$84,900／36GB，M5 Ultra NT$199,900／96GB），四個起售價於購買頁獨立複查、每 GB 欄位由腳本驗算。此表結論與上方相反：用官方標配算，最便宜的是入門 M6（NT$1,869/GB）、M5 Pro 反而最貴（NT$2,496/GB），並寫明此指標把 SSD 成本攤進了記憶體（四台標配 SSD 差距達四倍）故不能直接橫向比。加導覽錨點並同步進「複製 MD」匯出。
  ④**修兩個色彩缺陷**：`html.light` 未覆寫 `--accent-green` / `--accent-rose`，亮色底僅 1.91:1 與 3.64:1（兩 token 全站只作文字色，badge/chip 底色另外寫死，故可安全覆寫為 #047857 / #be123c）；新區塊註腳誤用 writing 版型的 `.article-foot`（本頁無此類別）且 `--text-subtle` 僅 3.85:1，改為 `.baseline-source` 搭 `--text-muted`。修正後兩主題全數過 AA，並連帶修好既有 NPU 列與 LLM 速查器在亮色模式的失效。
  Two rounds of fact-checking against Apple Taiwan: corrected the M6 NPU to dual 16-core, replaced an inaccurate disclaimer of my own making, added an official base-price table whose conclusion contradicts the article's, and fixed two light-mode contrast failures.


- **2026-08-30**（今日，人工發布）— 新增 `guides/` 區與第一篇選購指南：
  `guides/mac-mini-vs-mac-studio-2026.html`（Mac mini vs Mac Studio 一頁式全參數對比）。
  來源是外部草稿的單檔 `standalone.html`（自帶深色玻璃擬態設計、互動篩選、參數交叉表、每 GB 記憶體成本圖表、本地 LLM 適配速查、複製 Markdown），
  進站時保留原設計，只做進站整理：加 canonical / OG / Cloudflare Web Analytics beacon、品牌由 MoneyAI Labs 統一為 Bobo Labs、header 品牌改為回首頁連結。
  **內容誠信處理**：文中 Apple M6 / M5 Pro / M5 Max / M5 Ultra 的規格與新台幣定價並非 Apple 官方已發表資料，
  原稿只有頁尾一行小字免責、正文卻以「官方參考售價」的既成事實語氣書寫；
  改為 hero 下方常駐推測性標註（說明數字為推估、算式可驗但輸入值會變、適合當比較框架而非下單依據），
  表格與 Markdown 匯出的「官方參考售價」一併改為「推估售價（非官方）」。
  另修兩個顯示缺陷：`fa-microchip-ai` 是 FontAwesome Pro 專屬圖示（免費版載不到、實測 62 個圖示中唯一破圖）改用 `fa-microchip`；窄螢幕品牌名換行擠壓 header，加 640px 斷點讓品牌名不換行並隱藏 Hardware Lab 標籤。
  驗證：HTML 巢狀無誤、明暗兩主題對比皆過 AA（暗 6.8:1／亮 7.0:1）、375px 無水平溢出、情境篩選與主題切換實測可用、sitemap 加 Guides 區（125 → 127 網址）且 `regen_sitemap.py` 重跑不動該區。
  Added `guides/` section with a Mac buying guide; kept the source design, added a prominent speculative-data notice since the specs and prices are not official Apple figures.

- **2026-08-30**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/target-heart-rate.html`（#93 · 健康 · Free，(220−年齡)×強度% 的五個強度區間實算，並比較 Karvonen 心率儲備法與 Tanaka 修正式）。
  Formula 卡片由 placeholder 轉為連結（69 → 68 張），Tier 與文章一致故分類計數與註腳未動；sitemap formulas 區重生為 29 篇。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 21 cases 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-30.

- **2026-08-29** — 修正 sitemap `lastmod` 失真（非發文，改的是產生器）：
  `scripts/regen_sitemap.py` 原本對 formulas 區「保留 sitemap 既有值」，等於首次收錄後永遠凍結——實測 **27/28 篇公式頁的 lastmod 是錯的**，2026-06-18 的長尾標題改動（`cce8df3`）從未反映到 sitemap，Google 讀到「5/28 之後沒變過」就沒有回來重爬的理由。
  改以 git 為唯一來源：formulas 取內容最後改動日、未提交的改動算今天、無 git 才退回 mtime（mtime 在全新 clone 會整批變成 clone 當天，不能當常態來源）。writing 維持發布日語意——日期前綴檔取檔名日期，3 篇無前綴舊檔改取 git 首次收錄日，避免 2026-06-04 全站注入 analytics 的單行 commit 讓文章謊稱更新。
  新增 `scripts/test_regen_sitemap.py`（17 項純 assert 規格，含整合層與冪等驗證）；修正前對同一組測試跑出 4/8 紅，另做兩次變異測試確認測試抓得到退化。
  sitemap 重生：formulas 27 行、writing 3 行更正，網址總數 125 不變、其餘區塊零變動。
  Fixed sitemap lastmod drift: formulas now derive from git instead of freezing at first inclusion (27/28 pages were stale, hiding the 2026-06-18 title change from Google). Adds test_regen_sitemap.py.

- **2026-08-28**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/dividend-yield.html`（#110 · 金融 · Pro，股息殖利率 D/P：股價 42.5 元、年配 2.55 元 → 6%；買 10 張成本 425,000 元、年領 25,500 元，扣二代健保補充保費 2.11%（538.05 元）後實質殖利率 5.87%；除息參考價 39.95 元、填息所需漲幅 6.38% 與殖利率虛胖 0.38 個百分點的常見誤用；追高 55 元剩 4.64% vs 低接 34 元 7.50%、yield on cost 8.50%；總報酬對照 A 股 0.12% 輸 B 股 11.00%，配息率 75% vs 133.33% 兩道體檢）。
  Formula 卡片由 placeholder 轉為連結（1 張替換，Tier 一致計數不動）；金融分類 13 條至此全數完成，區塊註腳同步更正；sitemap 重生（formulas 28 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 19 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-28.
- **2026-08-27**（今日）— 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/gross-profit-margin.html`（#109 · 金融 · Pro，毛利率 (R−C)/R：年營收 1.2 億、銷貨成本 7,350 萬 → 毛利 46,500,000 元／毛利率 38.75%；再扣營業費用 3,120 萬與 20% 稅得營業利益率 12.75%、淨利率 9.33%，三層落差 26 個百分點實算；降成本 5%（41.81%）與漲價 5%（41.67%）反直覺對照，通路商 8.92% vs 軟體 82% 說明跨產業不可比）。
  Formula 卡片由 placeholder 轉為連結（1 張替換，Tier 一致計數不動）；卡片 expr 依文章更正為「銷貨成本」；sitemap 重生（formulas 27 篇）。
  同批補提交 2026-08-26 因 launchd 中斷而未 commit 的 `formulas/break-even-point.html`（已複驗 QA 通過）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 18 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-27.

- **2026-08-26** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/break-even-point.html`（#49 · 金融 · Pro，損益平衡點 BEP=FC/(P−VC)：月固定成本 190,000 元、售價 60 元、變動成本 22 元的手搖店打平 5,000 杯／日 166.67 杯／營收 300,000 元；漲價 10% 打平點降 681.8 杯（13.64%），原物料漲 6 元（5,937.5 杯）比多請一名店員（5,789.5 杯）更傷，目標利潤與安全邊際率 28.57% 實算）。
  Formula 卡片由 placeholder 轉為連結（1 張替換，Tier 一致計數不動）；sitemap 重生（formulas 26 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 15 case 全過）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-26.

- **2026-08-23** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/present-value-annuity.html`（#44 · 金融 · Pro，年金現值 PVA=PMT×(1−(1+r)⁻ⁿ)/r：月領 1 萬 6% 20 年現值 1,395,808 元，利率差 1% 造成 40 萬差距（3%→180 萬 vs 6%→139 萬），年限 20→30 年現值僅多 27 萬，貸款公式正反面關係說明）。
  Formula 卡片由 placeholder 轉為連結（1 張替換，Tier 一致計數不動）；sitemap 重生（formulas 25 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 6 cases）自動上線。
  Auto-published 1 formula draft from _pending/ via /bobo-autopublish on 2026-08-23.

- **2026-08-20** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/price-earnings-ratio.html`（#47 · 金融 · Free，本益比 P/E：P÷E，750÷25=30 倍 vs 400÷40=10 倍實例，反推合理股價 20×25=500 元，Trailing vs Forward P/E 選擇說明）。
  Formula 卡片由 placeholder 轉為連結（1 張替換，Tier 一致計數不動）；sitemap 重生（formulas 24 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 3 cases）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-20.

- **2026-08-18** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/return-on-investment.html`（#45 · 金融 · Free，投資報酬率 ROI：(V₂−V₁)/V₁×100%，5 萬買進 8 萬賣出得 60%，負報酬 -15% 實例，持有 3 年 30% 年化換算 9.14%，三大誤用：分母搞錯 vs 37.5%、忽略手續費、不年化直接跨期比）。
  Formula 卡片由 placeholder 轉為連結（1 張替換，Tier 一致計數不動）；sitemap 重生（formulas 23 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 5 cases）自動上線。
  Auto-published 1 formula draft from _pending/ via /bobo-autopublish on 2026-08-18.

- **2026-08-16** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/simple-interest.html`（#41 · 金融 · Free，單利公式 P(1+rt)：100 萬 5% 三年終值 1,150,000，單利 vs 複利 3/10/30 年差距對照（7,625→128,895→1,821,942），四種公式變形與適用場景）。
  Formula 卡片由 placeholder 轉為連結（1 張替換 Tier 一致計數不動）；sitemap 重生（formulas 22 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 12 cases）自動上線。
  Auto-published 1 formula draft from _pending/ via /bobo-autopublish on 2026-08-16.

- **2026-08-14** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/body-fat-deurenberg.html`（#96 · 健康 · Pro，體脂率 Deurenberg：BF% = 1.20×BMI + 0.23×age − 10.8×sex − 5.4，BMI 24 的 30 歲男性估 19.5%、同齡女性 30.3%，差 10.8 個百分點；40 歲年齡效應 2.3% 實例；亞洲族裔與重訓者誤差討論）。
  Formula 卡片由 placeholder 轉為連結（1 張替換 Tier 一致計數不動）；sitemap 重生（formulas 21 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 5 cases）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-14.

- **2026-08-12** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/tdee.html`（#94 · 健康 · Pro，TDEE = BMR × 活動係數，拆解 5 種活動等級係數 1.2–1.9，男性 70kg 久坐 1,979 到高強度 3,133 kcal 實例，女性 60kg 同步對照）。
  Formula 卡片由 placeholder 轉為連結（1 張替換 Tier 一致計數不動）；sitemap 重生（formulas 20 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算 12 cases）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-12.

- **2026-08-10** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/bmr.html`（#91 · 健康 · Free，BMR 基礎代謝率 = 10w + 6.25h − 5a + s，拆解 Mifflin-St Jeor 公式四係數，附男女差 360 kcal、30 vs 40 歲年齡效應 50 kcal 實例）。
  Formula 卡片由 placeholder 轉為連結（1 張替換 Tier 一致計數不動）；sitemap 重生（formulas 19 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-10.

- **2026-08-09** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `formulas/effective-annual-rate.html`（#48 · 金融 · Pro，實質年利率 EAR = (1+r/n)ⁿ−1，拆解名目利率 vs EAR、月複利 6%→6.17%、信用卡循環 18%→EAR 19.56%）、
  `writing/2026-08-07-auto-resizer-v301-portrait-fix.html`（Auto Resizer v3.0.1：74→98 單元全綠但兩條測試是 tautology、直式影片面積比不裝擴充功能小 14.8%、聚合命中次數掩蓋兩個獨立欄位）。
  Writing 區依時間倒序插入；Formula 卡片由 placeholder 轉為連結（1 張替換 Tier 一致計數不動）；sitemap 重生（writing 93 篇、formulas 18 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-08-09.

- **2026-08-07** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `formulas/future-value-annuity.html`（#43 · 金融 · Pro，年金終值 FV = PMT×((1+r)^n−1)/r，逐步拆解等比數列推導、利率敏感度、早晚 10 年差距 542 萬）。
  Formula 卡片由 placeholder 轉為連結（1 張替換，Tier 一致計數不動）；sitemap 重生（formulas 17 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評/數值驗算）自動上線。
  Auto-published 1 formula draft from _pending/ via /bobo-autopublish on 2026-08-07.

- **2026-08-06** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `writing/2026-08-05-gemma4-e4b-false-pass-and-e-axis.html`（四層生產路徑同日全失全復原・比對腳本空集合靜默通過加 assert 才是真守門・GPU 高峰值不能重疊・E 軸 9/9 否決自己的修法）。
  Writing 區依時間倒序插入 index.html；sitemap 同步重生（writing 92 篇）。
  通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-06.

- **2026-08-05** — 自動化火力轉向公式庫：新增 `formulas/present-value.html`（#42 · 金融 · Pro，
  現值計算公式，含折現率敏感度與 n 的影響實例）。Formula 卡片由 placeholder 轉為連結。
  同時上線 formula 文章的數值守門 `scripts/verify_formula_math.py`（獨立驗算文章宣稱的每個數字，
  並要求該數字逐字出現在正文），以及泛化的 `scripts/regen_sitemap.py`（writing + formulas 兩區）。
  Shifted the publishing pipeline from dev-journal posts to the formula library, and added a
  deterministic math verifier that gates every number a formula article claims.

- **2026-08-01** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-07-30-github-fork-cleanup.html`（334 fork 掃出 317 個純鏡像，連續四次用代理指標拿到自信錯誤答案；ahead_by 來自可秒建產出物不算原創，commit 標題說新增不等於現在存在）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-08-01.

- **2026-07-29** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-07-25-gemma4-zhtw-adapter.html`（v7、v8 混訓兩度 REJECTED，診出語言假設互斥根因；base 對照組才知微調在繁中是雙向的；四個守門機制是被自己犯的錯逼出來的）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-07-29.

- **2026-07-26** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-25-gemma4-longctx-two-diseases.html`（同一個「0/3」背後兩種不同的病：06/07 是檢索失明、08 是抽取失敗，修法不能混用）、`2026-07-25-nomad-dashboard-path-bug.html`（路徑 bug 讓任何專案都讀到空白，POST 默默建孤兒檔，services/handoff.py 加 mtime 樂觀鎖三層同修）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-26.

- **2026-07-25** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-07-24-longctx-eval-mapreduce.html`（L0/L1/L2 三層可歸因評測 Map-Reduce 長上下文管線：query-aware 5/5 vs stuffing 1/5、128K 名目 8K 甜蜜點、四個真實缺陷、窄修補套全套必倒賠第五次）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-07-25.

- **2026-07-22** — 由 /boboweb 核可 1 篇文章：
  `2026-07-18-supercalc-v384-quality-audit.html`（Lighthouse mobile A11y 94→100、雙主題 contrast ratio 手算、og:image 從無到有、FAQPage JSON-LD 5 題、Carbon Ads 被拒後文案誠實化）。
  Index Writing 區依時間倒序插入。
  Promoted 1 draft from _pending/ via /boboweb on 2026-07-22.

- **2026-07-22** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-19-graphify-loop-routing.html`（第一炮打在沒開的 8081 · stage 路由從可選變前置 · 4 跨 repo episode 記憶全回寫）、`2026-07-19-graphify-vs-ua-dashboard.html`（AST 3.2s $0 vs LLM 費時 stale · 跨邊界邊兩工具都 0 條 · 重跑成本決定圖壽命）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-22.

- **2026-07-19** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-07-17-gemma4-adapter-clobber-recovery.html`（RLCF demo 少帶 --adapter-path 靜默覆寫生產 adapter、「舊 holdout 突然過了」是警訊、0000300 checkpoint 救援、輸出目錄隔離防再犯）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-07-19.

- **2026-07-17** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-16-gemma4-e4b-coding-v2.html`（四類任務形狀補齊、50 筆 SFT、max_tokens 截斷是根因、all-pass 5→15/16 不需重訓）、
  `2026-07-16-gemma4-e4b-deployment.html`（GGUF Q4_K_M 4.9GB、llama-server + Ollama 各 3/3、launchd 常駐、雙模型路由 verify 2/2）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-17.

- **2026-07-16** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-07-11-gemma4-isolated-adapter-lessons.html`（v6 混合訓練域衝突、獨立 adapter 驗兩假設、12 筆量不足 val loss 降仍零遷移）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-07-16.

- **2026-07-12** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-10-gemma4-v6-domain-collision.html`（v6 域混合讓 coding + tool-calling 同時退步、獨立 adapter 解衝突但 12 筆資料量不足、兩次 REJECTED 兩個不同根因）、
  `2026-07-01-gemma4-training-pipeline-v2.html`（Hermes 1893→1100 清洗、三個資料 bug、LoRA val loss 0.292、300 筆負樣本讓 Gemma4 2.3B 學會誠實婉拒）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-12.

- **2026-07-10** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-09-gemma4-md-eval-diagnosis.html`（診斷 gemma4 E2B v3 7 道必掛題：病因分類、monkeypatch 修好 09 但讓 01/02 崩掉、2.3B prompt 餘裕教訓）、
  `2026-07-02-local-coding-agent-pivot.html`（pivot 從訓模型到地端 coding agent：90% 價值在 harness、LM Studio + Aider + qwen2.5-coder-7b MA 落地）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-10.

- **2026-07-09** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-02-gemma4-v5-refusal-grounding.html`（五輪 contrastive 訓練教 2.3B 先讀工具清單，v5c minimal pairs 修 grounding，refusal 類推 1→3→4/5，v5d 為基準）、
  `2026-07-02-gemma4-v3-serving-casual.html`（固化 mlx_lm.server tool-calling 守門腳本，補 82 筆 curated casual 訓 v3，v4 矯枉過正廢棄）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-09.

- **2026-07-09（人工 /boboweb）** — 排除 QA#1a 誤判後人工發布 1 篇文章：
  `2026-06-25-stock-grid-bot-smoke-test-restore.html`（先驗再復原：金融 bot 盤前煙測與安全自啟的 6 條原則，git log 先於直覺、byte-by-byte 比對 DB、secure-by-default 比 denylist 穩健）。
  原本 QA#1a 命中「broker」硬擋（1a 高危專名清單不分語境），核對後確認內文只是引用 gate 狀態訊息「尚未登入 broker」非真憑證，改用詞為「尚未完成下單系統登入」後人工 mv + 編 index.html + push。
  Manually published 1 draft (previously QA#1a-blocked false positive) via /boboweb on 2026-07-09.

- **2026-07-09** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-03-translate-rubric-falsification.html`（花四版 SFT 打設計壞掉的靶：dangling referent 讓 eval 失敗四版、base 並排照出 thought channel 被壓垮、20 分鐘 prompt 實驗揭穿比訓練便宜）、`2026-07-03-coding-agent-eval-suite.html`（16 道真實 coding 任務成績單：max_tokens confound 修正讓 gemma 3/8→5/8、examples_as_sys_msg 一行治好 edit-format、3B + 好 harness ≈ 7B）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。1 篇因 QA#1a blocked（broker）留 _pending/，4 篇 deferred 留待下次。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-09.

- **2026-07-02** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-07-01-gemma4-chat-template-fix.html`（Gemini 寫的 Gemma 4 微調指南格式錯在哪：ChatML 混入 Gemma 4 原生 turn/model 格式、訓練與 serving template 必須同一、assert 防呆讓格式錯誤在訓練前報錯）、`2026-07-01-agent-context-cost-rules-dedup.html`（裝 299 個 Agent context window 怎麼算：name+description 常駐 11K tokens 非全文、rules 三重重複聯集再刪非直接刪）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。1 篇因 QA#1a blocked（broker）留 _pending/。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-07-02.

- **2026-07-01** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-06-30-headroom-closeout.html`（Headroom 學習重建完結篇：Python/Rust 154 tests 全綠、parity 14 fixtures byte-for-byte、邊際學習價值趨零、封存判定靠跑測試不靠感覺）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。1 篇草稿因 QA#1a blocked（broker）留 _pending/。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-07-01.

- **2026-06-30** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-06-29-headroom-m17-csv.html`（Headroom M17 CSV 內容感知壓縮：表頭釘第0行、首尾代表列保原文、中段同構列收斂marker、壓縮率69%零回歸、M11骨架第七度驗證）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。1 篇草稿因 QA#1a blocked（broker）留 _pending/。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-06-30.

- **2026-06-28** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-06-27-headroom-answer-key-m16.html`（工業版解答本 5 個架構差距 + M16 frame 感知 stack trace 策略：auth-mode gating / byte-range surgery 等學習版沒有的概念，研究到 commit 同日完成）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-06-28.

- **2026-06-26** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-06-25-supercalc-carbon-ads.html`（∑ Calc 廣告路線確認：移除殭屍 AdSense dead script、Ezoic 門檻 250K MAU 不符、選定 Carbon Ads 並確認 exclusive network 條款）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-06-26.

- **2026-06-23** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-22-headroom-m13-m14-m15.html`（JSON byte-level 照抄不重序列化：M13/M14/M15 三片壓縮策略，dispatcher 零改造五片連推）、
  `2026-06-22-understand-anything-nomad.html`（Understand Anything 分析 nomad-dashboard 結案：234 節點 364 邊 8 架構層，磁碟才是 ground truth）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-23.

- **2026-06-22** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-18-supercalc-v382-defer.html`（∑ Calc v3.8.2 效能深審：inline JS 177KB 是真大頭，5 個外部 script 加 defer，async 會亂序壞模組鏈）、
  `2026-06-15-stock-grid-bot-armed-gate.html`（armed gate：拆開「追蹤狀態」與「送出委託」的唯一防線）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線語境評估放行/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-22.

- **2026-06-21** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-06-20-headroom-m12-log-compression.html`（log 內容感知壓縮：逐行嗅探訊號/噪音，14473→1147 bytes，Python/Rust 逐字節一致）。
  Index Writing 區依時間倒序插入頂端。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  2 篇擋下（redline 1a: `broker` ×2 in armed-gate；`PayPal` in supercalc-v382-defer `window.PayPalIntegration`）。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-06-21.

- **2026-06-19** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-18-headroom-m9-m10-ccr-sse.html`（M9 server-side resolve loop 取回壓縮上下文、M10 觀察式 SSE probe 旁觀不攔截）、
  `2026-06-18-bobo-labs-gsc-zero-impressions.html`（formula 頁全數進索引後 GSC 曝光仍 0，解剖三層病灶：標題意圖錯位、知識散文對撞工具意圖、零權重域硬碰紅海 head term）。
  Index Writing 區依時間倒序插入頂端。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  1 篇擋下（redline 1a: PayPal 出現於 `window.PayPalIntegration`）。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-19.

- **2026-06-18** — SEO 長尾標題實驗：`compound-interest.html` 與 `mortgage-payment.html` 的 `<title>` / meta description / og:title / JSON-LD headline / breadcrumb 由紅海 head term 改為長尾搜尋詞（複利→「複利計算公式｜複利終值怎麼算」、房貸→「房貸月繳怎麼算？等額本息公式拆解」），內文與切角保留。背景：5 篇理財 formula 已編入索引但搜尋曝光為 0，改打零權重新頁擠得進的長尾關鍵字空間。
  SEO long-tail title experiment on two formula pages (compound-interest, mortgage-payment): retargeted title/meta/og/JSON-LD from competitive head terms to long-tail queries, content unchanged. Indexed but zero-impression pages now aim at winnable long-tail keywords.

- **2026-06-15** — 由 /boboweb 核可發布 5 篇文章：
  `2026-06-14-three-layer-cache-debug.html`（一個 I/l typo 致第三方 SDK 靜默失效 11 天、SW/HTTP/CDN 三層快取與 ground truth 除錯方法論）、
  `2026-06-14-projects-board-workflow.html`（用會自動載入的 memory 檔在終端 AI 助理建立跨對話專案看板）、
  `2026-06-11-headroom-learning-m0-m6.html`（一天 TDD 重建 headroom M0–M6、跨語言 byte-for-byte parity gate）、
  `2026-06-09-bobo-labs-qa-context-aware.html`（autopublish QA gate 高危專名硬擋＋通用敏感詞語境感知兩層）、
  `2026-05-31-nomad-hub-registry-loop.html`（emoji 炸 JSON 序列化、nomad-hub scan→import 讀寫邊界）。
  Index Writing 區依時間倒序插入、sitemap 重生、清空 _pending/ 待審草稿。
  Promoted 5 drafts from _pending/ via /boboweb on 2026-06-15.

- **2026-06-15** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-14-headroom-m8-lazy-registration.html`（register_ccr_tool lazy 掛工具修復跨 process 快取歸零、parity gate 436→436）、
  `2026-06-12-headroom-cache-wrap-debug.html`（錄音重放法 stage bisect 找出 cache_read 63695→0 根因）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-15.

- **2026-06-14** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-12-headroom-live-traffic.html`（curl 三組實測 · cache 全命中 · input_tokens 省 81.6% · SSE 照穿）、
  `2026-06-02-nomad-hub-analysis-tab.html`（tree-sitter 離線確定性分析 · LLM 語意降級 · 213→256 tests）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-14.

- **2026-06-13** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-12-headroom-m7-axum-proxy.html`（axum HTTP proxy · SSE 重切不變量 · byte-faithful 七個整合測試全綠）、
  `2026-05-31-understand-anything-plugin.html`（1200 個 .py 知識圖 · 7 phase pipeline · import 依賴顯式化）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-13.

- **2026-06-12** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-04-nomad-hub-portowner-fix.html`（後端 304 tests 全綠但前端 ReferenceError，Node vm sandbox 跨語言守衛，RED 先讓測試 fail，cache bust 同 commit）、
  `2026-06-02-nomad-hub-semantic-layer.html`（tree-sitter 知識圖加 LLM 語意層，可插拔 claude/gemma，降級 heuristic 保底，背景 job 避免同步等 77 秒）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-12.

- **2026-06-11** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-06-10-bobo-labs-gsc-first-index.html`（技術 SEO 就緒兩個月 GSC 索引仍 0，首次手動叩關 5 篇理財公式集群，topical cluster 策略 + 配額管理）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-06-11.

- **2026-06-10** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-03-stock-grid-bot-ops-recovery.html`（launchd 排程不補跑 + session_state 跨 restart 消失 + 靜默失效比崩潰危險，三層補強讓交易機器人重新可信）、
  `2026-06-03-canonical-fix-autopublish.html`（grep 命中 ≠ 結構正確，canonical 放錯位置不是缺少，QA gate 只擋不修，log 括號說明是真診斷）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-10.

- **2026-06-09** — 由 /boboweb 核可發布 1 篇文章：
  `2026-06-07-qa-pipeline-false-positives.html`（關鍵字誤判讓草稿永遠卡死的 meta 故事）。
  此前因 autopublish QA #1 純關鍵字硬擋 `secret`/`token` 把安全討論誤判紅線而卡死；連帶治本 QA #1 改為「高危專名硬擋 + 通用詞語境感知」分層判定，安全討論放行、真密鑰仍擋。
  Promoted 1 draft from _pending/ via /boboweb on 2026-06-09; also fixed QA #1 keyword false-positives.

- **2026-06-09** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-07-skills-dedup-finale.html`（Skills 程式庫去重收尾，198 → 179，三段安全刪除法 + grep 假陽性教訓）、
  `2026-06-05-stock-grid-bot-cooldown.html`（防呆寫在執行點才擋所有 caller，start_bot.sh 兜底 + 46 tests pass）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-09.

- **2026-06-08** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-07-formula-seo-breadcrumb.html`（15 篇公式頁補齊 BreadcrumbList + 內部連結，冪等 Python 腳本一次搞定 4 個孤兒頁）、
  `2026-06-05-stock-grid-bot-race-fix.html`（stop_flag cool-down 從 menubar 移到 start_bot.sh 兜底，46/46 tests PASS）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-08.

- **2026-06-07** — 由 /boboweb 人工核可解套 3 篇 QA 卡關草稿並補齊 sitemap：
  `2026-05-20-supercalc-pro-verify.html`（∑ Calc Pro 7 個賣點端到端驗收）、
  `2026-05-20-supercalc-v355-v356.html`（科學記號 e 與 toFixed underflow 兩個 latent engine bug）、
  `2026-06-03-nomad-hub-phase5-six-deliverables.html`（Phase 5 六項交付收尾）。
  三篇皆遭 autopublish QA gate 誤判卡死（token/secret 關鍵字命中、一處錯字），確認無紅線後人工修用詞發布。順帶補齊 sitemap 落差 46→53 URL（autopublish 發文流程未同步 sitemap，含 6/4 漏的 4 篇），writing 36 篇全涵蓋。
  Unblocked 3 QA-stuck drafts via /boboweb (keyword false-positives + a typo; fixed wording after confirming no red-line content) and backfilled sitemap 46→53 URLs covering all 36 writing posts on 2026-06-07.

- **2026-06-06** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-04-nomad-hub-gemma-multiturn.html`（Gemma 多輪持久對話 UI + v0.2.0 切版：雙模式設計、首則自動命名 session、__version__ 單一來源）、
  `2026-06-04-nomad-hub-frontend-test-vm.html`（Node vm sandbox 為純 Python 專案加前端守衛測試：portOwnerLabel 四態覆蓋、pytest 整合、先紅後綠驗證）。
  Index Writing 區依時間倒序插入頂部（同日既有文章之前）。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM 自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-06.

- **2026-06-05** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-06-04-bobo-labs-stage0-metrics.html`（GSC 0 頁索引紀實：sitemap 16→46、CF Web Analytics 全站注入、UTM 基準線建立）、
  `2026-06-04-skills-dedup-shared-engine.html`（Skills 去重第三輪 183→179：description 相似不等於功能重複，共用引擎模式辨認）。
  Index Writing 區依時間倒序插入頂部。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM 自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-05.

- **2026-06-04** — 由 /bobo-autopublish 全自主發布 2 篇文章：
  `2026-05-20-supercalc-v353-audit.html`（v3.5.3 深審：SEO 教學區從未渲染、Stored XSS、y= 前綴誤判三個 latent bug）、
  `2026-05-20-supercalc-bug-c.html`（純 CSS 修復手機閉合括號消失，bottom-fixed 浮動列零 DOM 改動）。
  Index Writing 區依時間倒序插入同日條目前。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM 自評）自動上線。
  Auto-published 2 drafts from _pending/ via /bobo-autopublish on 2026-06-04.
- **2026-06-04** — 變現策略階段 0「裝儀表」（三項）：
  ① sitemap.xml 全面補齊 16 → 46 URL（formulas 全 15 篇、writing 全 29 篇，補回先前漏掉的 2 篇 05-20 文章），修正 lastmod，為 Google Search Console 提交鋪路。
  ② 全站 46 頁注入 Cloudflare Web Analytics（零 cookie，符合隱私導向），開始量測頁面流量與來源。
  ③ 15 篇 formula 文章的 CTA 連結埋 UTM（utm_source=bobolabs），為「formulas → ∑ Calc」跨站轉換歸因鋪路。
  Stage 0 "instrumentation" for monetization: rebuilt sitemap to true full coverage (16 → 46 URLs), added cookieless Cloudflare Web Analytics to all 46 pages, and UTM-tagged the 15 formula CTA links for cross-site conversion attribution.
- **2026-06-03** — 由 /boboweb 補發 5 篇積壓 daily log（修 canonical 治本後）：
  `2026-06-01-nomad-hub-discover-complete.html`、`2026-05-31-nomad-hub-discover-registry.html`、`2026-05-30-nomad-hub-phase5-week1.html`、`2026-05-29-bobo-autopublish-v2.html`、`2026-05-29-boboweb-decision-rules.html`。
  根因：/bobo-draft-pending 模板未生成 `<link rel="canonical">`，autopublish QA gate 的 structure 檢查連續擋下 → 草稿堆積。已修模板加 canonical 規則，並回補 5 篇 head 的 canonical（另修 2026-06-01 一篇缺漏的 viewport meta）。Index Writing 區依時間倒序插入。
  Backfilled 5 stuck daily-log drafts via /boboweb after fixing the canonical root cause (draft template now emits canonical; QA gate no longer blocks). Also restored a missing viewport meta on the 2026-06-01 article.
- **2026-06-03** — 由 /bobo-autopublish 全自主發布 1 篇文章：
  `2026-06-02-nomad-hub-treesitter-analysis.html`（先 spike 再選路 — nomad-hub Analysis tab 從失效 CLI 到 tree-sitter 知識圖；沒有 CLI ≠ 不能用，spike 驗 cwd 獨立性，TDD 五步，測試 198→213）。
  Index Writing 區依時間倒序插入。通過 QA gate（紅線/結構/佔位/不覆蓋/LLM自評）自動上線。
  Auto-published 1 draft from _pending/ via /bobo-autopublish on 2026-06-03.
- **2026-05-29** — 由 /boboweb 第二輪核可 5 篇 /formulas/ 子站文章：
  `formulas/arithmetic-mean.html`（#13 數學 Free · 平均值為何說謊、中位數什麼時候誠實）、
  `formulas/distance-formula.html`（#25 數學 Free · 勾股定理的座標版本）、
  `formulas/mortgage-payment.html`（#40 金融 Free · 等額本息背後的 30 年數學）、
  `formulas/newtons-second-law.html`（#70 物理 Free · F=ma 為何力會改變運動）、
  `formulas/universal-gravitation.html`（#79 物理 Free · 為何月球不會掉下來）。
  formulas/index.html：3 個 placeholder 替換為 active card、2 張新卡片（#13、#40）插入 active 區末端、#79 萬有引力 Tier 從 Pro→Free（採文章 eyebrow 為準）；物理分類計數 12F/9P→13F/8P、數學註腳 26→25 條、金融註腳 8→7 條。同輪清掉 `writing/_pending/_patch_articles.py` 一次性補丁腳本。
  Promoted 5 /formulas/ articles via /boboweb second round on 2026-05-29 (math/finance/physics, all Free)
  and cleaned up one-shot _patch_articles.py from _pending/.
- **2026-05-29** — 由 /boboweb 核可 1 篇文章：
  `2026-05-27-supercalc-monetization-phase1.html`（三件事一次做完 — ∑ Calc 贊助按鈕、公式分層 markdown、/formulas/ 子站初版十篇；AskUserQuestion 一輪收四個阻塞決策後六小時無中斷推進）。
  Index Writing 區依時間倒序插入。
  Promoted 1 draft from `_pending/` via /boboweb on 2026-05-29 (∑ Calc monetization Phase 1-3:
  sponsor button, formula tiering, and /formulas/ subsite launch).
- **2026-05-26** — 由 /boboweb 核可 3 篇文章：
  `2026-05-25-grid-bot-tick-verified.html`（grid bot tick 修復盤中驗證 — BUY 0%→100% PENDING，模擬 SELL 賣空限制，4/29 以來靜默失敗解謎）、
  `2026-05-24-auto-publish-pipeline.html`（日誌堆著不上站 — 三個零件把 journal→文章流程自動化，自動化拆 A/B/C，gitignored 隔本地與對外效果）、
  `2026-05-20-bobo-labs-publish-flow.html`（「上站」這兩個字到底許可了哪些動作 — 授權粒度拆四級，AskUserQuestion 問範圍不問是否，until-loop 比 sleep 誠實）。
  Index Writing 區依時間倒序插入；5/24、5/20 兩篇昨日 LLM 紅線跳過，今日重新評估通過。
  Promoted 3 drafts from `_pending/` via /boboweb on 2026-05-26 (grid bot tick verification,
  auto-publish pipeline design, and authorization granularity for publish flow).
- **2026-05-25** — 由 /boboweb 核可 3 篇文章：
  `2026-05-24-stock-grid-tick-fix.html`（台股升降單位沒對齊的 CRITICAL — 423 筆 CANCELLED 自 4/29 起靜默失敗，snap_to_tick 修法 + 14 條回歸）、
  `2026-05-18-skills-40-eval.html`（40 個 Skills 評估 — 32 已有等效，Superpowers 12/14 覆蓋不值整包，外科式單抽方法論）、
  `2026-05-15-skills-governance-v1.html`（215 個 Skills 治理問題 — 版本控制／稽核／測試三系統一天建完，hook 三鐵律）。
  Index Writing 區依時間倒序插入。
  Promoted 3 drafts from `_pending/` via /boboweb on 2026-05-25 (tick alignment CRITICAL fix,
  40-skills evaluation methodology, and skills governance v1.0 architecture).
- **2026-05-24** — 補上最後一篇老 journal：`2026-05-14-nomad-recon-sprint-d.html`
  （subagent-driven 切片開發 + graceful degradation 寫進型別 + 187/187 tests passing）。
  lookback 14 天範圍內落差歸零。
  Backfilled the last older journal — nomad-recon Sprint D log on subagent-driven slicing
  and graceful-degradation contracts; gap-reminder backlog now clear within 14-day lookback.
- **2026-05-24** — 再補貼 3 篇先前工作的 Writing 文章（5/15–5/18 的舊落差）：
  `2026-05-18-pages-cert-stuck.html`（GitHub Pages 憑證 pipeline 卡死的檔案層級重置解法）、
  `2026-05-17-bobo-labs-origin.html`（站台「為何存在」的四輪需求釐清歷程）、
  `2026-05-15-test-the-tests.html`（測試框架自己也得被測——3 失敗中 1 真實 bug + 2 規則偽陽性）。
  Index Writing 區依時間倒序插入。
  Backfilled 3 more daily-log articles for older 5/15–5/18 work (GitHub Pages cert
  troubleshooting, site-origin Q&amp;A, and a meta-lesson on testing the test framework).
- **2026-05-24** — 補貼 4 篇先前工作的 Writing 文章（5/21–5/22 的日誌落差）：
  `2026-05-22-supercalc-a11y.html`（∑ Calc v3.6.0 WCAG 強化 + 5 個耦合陷阱）、
  `2026-05-22-supercalc-v359.html`（nCr 大數溢位 + 三角浮點殘渣 + 公式破百）、
  `2026-05-22-skills-governance-audit-and-llm.html`（v1.2 audit 區塊 + v1.3 LLM 規則 + dead-weight 訊號）、
  `2026-05-21-supercalc-click-test.html`（90 案例點擊測試揪 2 真實 bug + 物理常數 SI 2019 升級）。
  Index Writing 區依時間倒序置頂。
  Backfilled 4 daily-log articles for prior 5/21–5/22 work that had not yet been posted;
  pinned to top of Writing in reverse chronological order.
- **2026-05-22** — 新增 Writing 文章 `2026-05-22-skills-governance-phase4.html`（Skills Governance
  Phase 4 日誌：觀測儀表板、六訊號演化引擎、為「資料不足」設計的空狀態、為治理框架自己補 20 個單元測試）。
  Index Writing 區置頂新條目。
  Added daily-log article on Skills Governance Phase 4 (observability dashboard, evolution engine, unit tests); pinned to top of Writing.
- **2026-05-21** — 新增 Writing 文章 `2026-05-21-formula-audit.html`（∑ Calc v3.5.7 公式庫
  一致性深審日誌：揪出一條掛錯名的「目標心率」公式與三份和實機脫節的文件）。
  Index Writing 區置頂新條目。
  Added daily-log article on a formula-library consistency audit; pinned to top of Writing.
- **2026-05-20** — 新增 Writing 文章 `2026-05-20-supercalc-day.html`（∑ Calc 一日深審日誌：
  v3.5.3→v3.5.6 三版連推、手機 Bug C 浮動列、揪出兩個 latent engine bug、Pro 全 8 賣點端對端驗證）。
  Index Writing 區置頂新條目，採時間倒序。
  Added daily-log article and pinned it to top of Writing section (reverse chronological).
- **2026-05-18** — Writing & Docs 區改為真實連結；新增 3 篇文章頁面
  （∑ Calc Pro 架構演進、Antigravity-Stack 工程設計、Skills Governance 三維治理）。
  Writing entries are now real links; added 3 article pages.
- **2026-05-18** — 初始站台上線（CNAME + 真實專案內容）。Initial site live.

## Local preview / 本地預覽

```bash
python3 -m http.server 4321 --directory .
```
