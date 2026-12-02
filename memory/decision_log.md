# 決策紀錄 / 架構紅線 (Decision Log)

## 現行 (v3 — Animetrics 全球動漫 OST & J-POP 串流數據站)
- 品牌定位：Animetrics by Shiratori Asahi（對齊 X 帳號 @JPopMetrics）＝ Global Anime & J-POP Streaming Data & Acoustic Blog。
- 色板：深海黑 #0B0F19、卡片 #111827、次級區塊 #161F33；強調色 珊瑚紅 #FF4D6D、霓虹青 #00F5D4、科技藍 #38BDF8。
- 全通路導流：Data Analytics(#data)、Acoustic Blog(#blog)、Original Music ↗(music.shiratoriasahi.com)、Follow @JPopMetrics(https://x.com/JPopMetrics)。
- Spotify 雙向接口：80/20 策展歌單 iframe（playlist 5NTYMw0E3vs5pAqzSuJ8Ra）+ 藝人主頁（artist 5poANKBljVxYndPxYXeN4n）。
- 內容紅線：頁尾固定一級來源 Spotify Charts / Billboard Japan (Hot 100 / Global Japan Songs Excl. Japan) / Oricon Weekly Streaming Rankings / YouTube Music Charts。
- 隱私紅線：全站僅標示「Location: Global Archives」，絕不顯示任何個人所在地、城市或地區。
- 品牌隔離：絕不提及暗黑電子廠牌 KAGEZERO 或其曲目《ONI NO OTORI》。
- Report #02（2025 榜單分歧）：Global Excl. Japan 前四（Otonoke/Bling-Bang-Bang-Born/TOKYO DRIFT/IRIS OUT）對照 Japan Hot 100 前四（Lilac/Darling/APT./IRIS OUT）；圖表 chart-post02-global-vs-japan.png 以 Python matplotlib 產生（2880x1620 原生 PNG，腳本不呼叫 plt.show 以利 headless）。
- 圖表 v2 重構：generate_chart_post02.py 改採全圖座標 0~16 × 0~9（fig.add_axes([0,0,1,1])）繪製左右並排雙欄卡片；卡片文字一律靠左、以 renderer 量測文字寬度排多段樣式與右側圓角膠囊，杜絕歌名裁切／副標重疊／標題壓框。
- 四語系升級（v4）：於 index.html 恢復前端 `data-i18n` 即時切換，語言陣列 ['ja','zh','en','pt']、預設 'en'、localStorage key=`animetrics-lang`；切換器採用四顆膠囊（lang-pill，active 漸層 coral→cyan），外觀對齊 asahi-music-theme 的 `lang-pills`。葡萄牙文嚴格 PT-PT（blog→blogue、playlist→lista de reprodução、chart→top 等），禁混巴西葡語。
- 手機響應式升級：`@media (max-width:768px)` 下 Header 兩排（Logo＋語系切換器 / 可滑動 nav 膠囊）、`.brand-text` 隱藏僅留 Logo 圖標、KPI `repeat(2,1fr)`、觸控高度 44px、`.media img` 改 `height:auto`、全站 `overflow-x:hidden`。

## 歷史（已全面取代）
- v1/v2 股票量化研究時代：@_shiratoriasahi、stock.shiratoriasahi.com 預熱卡、Research Principles、量化色板（朝陽金 #F5A623 / 翡翠綠 #12B886 / 極夜黑曜石 #050709）均已移除，不再使用。
