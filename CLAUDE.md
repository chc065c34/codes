# QR 轉跳系統 (codes)

## 系統架構

- **GitHub Pages 網站**：`https://chc065c34.github.io/codes/`
- **用途**：每個商品型號對應一個資料夾，透過 QR Code 掃描後自動轉跳至該商品的 YouTube 影片
- **網址格式**：`https://chc065c34.github.io/codes/{型號}/`

## 目錄結構

```
codes/
├── CLAUDE.md          # 本文件
├── add_qr.py          # 自動化腳本：產生 index.html + qr.png，並記錄到 qr_list.csv
├── qr_list.csv         # 所有 QR 的總表（本地 CSV，會 commit 進 repo）
├── {型號}/
│   ├── index.html     # 轉跳頁面（JS redirect + meta refresh + 手動連結）
│   └── qr.png         # 該頁面網址的 QR Code 圖片
```

## qr_list.csv

- 每次執行 `add_qr.py` 都會自動把該筆資料 append 到 `qr_list.csv`（不存在就自動建立並寫入表頭）。
- 欄位順序：商品型號,品牌,QR用途,QR系統,我的管理網址,目前指向,出現地方,QR圖檔連結,備註
- QR系統固定為 `GitHub`；我的管理網址、QR圖檔連結會依型號自動帶入 github.io 網址。
- 用 `utf-8-sig` 編碼存檔，Excel 開啟中文欄位不會亂碼。
- 這是純本地檔案，不含機密，會直接 commit 進 repo。

## oauth_client.json / token.json（已不使用）

早期版本會把資料寫進 Google Sheet，需要這兩個檔案做 OAuth 授權。現在已改成寫入本地 `qr_list.csv`，
不再需要 Google 授權，這兩個檔案目前沒有作用，僅因為還留在資料夾裡才繼續列在 `.gitignore`（避免誤 commit）。
可以安全刪除，不影響腳本運作。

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
4. 把該筆資料 append 到本地 `qr_list.csv`（可加 `--no-csv` 略過）

完成後記得 commit & push 到 main 分支（包含 `qr_list.csv`），GitHub Pages 會自動部署。
