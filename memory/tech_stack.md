# 技術棧 (Tech Stack)

- 專案類型：單頁靜態網站（主網域 shiratoriasahi.com 落地頁）
- 檔案：index.html（單一檔案，無任何外部 CSS/JS 框架、無打包工具，純原生 HTML + CSS + Vanilla JS）
- 語系：English-First（英文為主，保留日文曲名對照）；已移除舊四語 data-i18n 即時切換
- 品牌色板（深色數據新聞美學）：深海黑 #0B0F19、卡片 #111827、次級區塊 #161F33；強調色 珊瑚紅 #FF4D6D、霓虹青 #00F5D4、科技藍 #38BDF8
- 外部接口：Spotify embed iframe（80/20 策展歌單）、Spotify 藝人主頁、music.shiratoriasahi.com、X @JPopMetrics
- 響應式：Desktop 四欄指標 / 兩欄卡片，Tablet 兩欄，Mobile 單欄堆疊；表格 overflow-x 橫向捲動
- 部署位置：主網域根目錄，用於解決 403 Forbidden（缺 index.html）
- 圖表生成：Python 3 + matplotlib（generate_chart_post02.py），輸出原生 PNG（2880x1620，16:9），headless 模式不呼叫 plt.show()
