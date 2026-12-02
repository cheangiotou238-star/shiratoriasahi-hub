# 技術棧 (Tech Stack)

- 專案類型：單頁靜態網站（主網域 shiratoriasahi.com 落地頁）
- 檔案：index.html（單一檔案，無任何外部 CSS/JS 框架、無打包工具，純原生 HTML + CSS + Vanilla JS）
- 語系：四語系（日本語 / 繁體中文 / English / Português[PT-PT]），前端 JS `data-i18n` 屬性即時無刷新切換，預設 English，存 localStorage（key=`animetrics-lang`）；歌曲原名與官方榜單名稱（Spotify Charts、Billboard Japan、Oricon、YouTube Music Charts）保留原文
- 品牌色板（深色數據新聞美學）：深海黑 #0B0F19、卡片 #111827、次級區塊 #161F33；強調色 珊瑚紅 #FF4D6D、霓虹青 #00F5D4、科技藍 #38BDF8
- 外部接口：Spotify embed iframe（80/20 策展歌單）、Spotify 藝人主頁、music.shiratoriasahi.com、X @JPopMetrics
- 響應式：Desktop 四欄指標 / 兩欄卡片；Mobile（≤768px）全站 `overflow-x:hidden`、Header 兩排（上排 Logo＋四語系切換器，下排橫向可滑動導航膠囊，觸控高度≥44px）、KPI 2 欄、Report 兩欄對比表與多欄數據表 `overflow-x:auto` 容器、PNG 圖 `width:100%;height:auto`
- 部署位置：主網域根目錄，用於解決 403 Forbidden（缺 index.html）
- 圖表生成：Python 3 + matplotlib（generate_chart_post02.py），輸出原生 PNG（2880x1620，16:9），headless 模式不呼叫 plt.show()
