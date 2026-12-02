# 當前脈絡 (Active Context)

- 任務：主網域落地頁 = Animetrics by Shiratori Asahi（全球動漫 OST & J-POP 串流數據 + 創作者聲學 Blog）。
- 進度：index.html 已完成（深色數據新聞美學、Hero 4 指標卡、篩選標籤 JS、旗艦 Report #01 6 曲對比表、Report #02 全球 vs 日本榜單分歧、雙軌聲學卡片、Spotify 導流、頁尾來源）。
- 圖表資產：chart-100m-club.png（Report #01）、chart-post02-global-vs-japan.png（Report #02，2880x1620 原生 PNG）。
- 圖表生成：generate_chart_post02.py 已重寫為 0~16 x 0~9 全圖座標的「左右並排雙欄卡片式」設計；修復歌名裁切、副標重疊、標題壓框；headless（matplotlib Agg，不呼叫 plt.show）。
- 待辦：本地瀏覽器預覽驗證後部署主網域。
