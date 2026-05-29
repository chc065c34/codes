# QR 轉跳系統 (codes)

## 系統架構

- **GitHub Pages 網站**：`https://chc065c34.github.io/codes/`
- **用途**：每個商品型號對應一個資料夾，透過 QR Code 掃描後自動轉跳至該商品的 YouTube 影片
- **網址格式**：`https://chc065c34.github.io/codes/{型號}/`

## 目錄結構

```
codes/
├── CLAUDE.md          # 本文件
├── add_qr.py          # 自動化腳本：產生 index.html + qr.png
├── {型號}/
│   ├── index.html     # 轉跳頁面（JS redirect + meta refresh + 手動連結）
│   └── qr.png         # 該頁面網址的 QR Code 圖片
```

## index.html 模板

每個 index.html 包含三層轉跳機制（確保相容性）：
1. `window.location.replace()` — JavaScript 即時轉跳
2. `<meta http-equiv="refresh">` — 瀏覽器層級備援
3. `<a href>` 手動連結 — 最終備援

## 新增商品 SOP

```bash
python add_qr.py <型號> <YouTube網址>
# 例：python add_qr.py oic-2700 https://youtu.be/wgKRgxKAb_Y
```

腳本會自動：
1. 建立 `{型號}/` 資料夾（已存在則覆蓋檔案）
2. 產生 `index.html`（套用標準模板）
3. 產生 `qr.png`（指向 GitHub Pages 頁面網址）

完成後記得 commit & push 到 main 分支，GitHub Pages 會自動部署。
