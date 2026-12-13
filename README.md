# 微光札記｜Astro 雜誌風個人作品集

## 本地預覽
```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # 輸出靜態網站到 dist/
```
需要 Node.js 18.20+（建議 20 以上）。

## 新增文章
在 `src/content/reviews/` 或 `src/content/travel/` 新增 `.md` 檔，檔名即網址（`foo.md` → `/reviews/foo/`）。
欄位請參考範例文章與 `src/content.config.ts`；設 `draft: true` 可暫不發布。

- 影評：`tags` 會自動成為篩選標籤
- 遊記：`region` 會自動成為地區分類

## 自訂
- 網站名稱：`src/layouts/Base.astro`
- 色彩與字體：`src/styles/global.css` 最上方的 CSS 變數
- 關於我：`src/pages/about.astro`
