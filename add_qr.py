"""自動產生 QR 轉跳頁面：index.html + qr.png，並把該列 append 到本地 qr_list.csv"""

import argparse
import csv
import os

import qrcode

BASE_URL = "https://chc065c34.github.io/codes"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "qr_list.csv")

# 欄位順序（CSV 表頭）：
# 商品型號 / 品牌 / QR用途 / QR系統 / 我的管理網址 / 目前指向 / 出現地方 / QR圖檔連結 / 備註
CSV_HEADER = [
    "商品型號",
    "品牌",
    "QR用途",
    "QR系統",
    "我的管理網址",
    "目前指向",
    "出現地方",
    "QR圖檔連結",
    "備註",
]

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>前往影片中…</title>
  <script>
    var target = "{youtube_url}";
    window.location.replace(target);
  </script>
  <meta http-equiv="refresh" content="0; url={youtube_url}">
</head>
<body style="font-family:sans-serif;text-align:center;margin-top:40px;">
  <p>正在帶你前往影片…</p>
  <p>如果沒有自動跳轉,請點這裡:<br>
     <a href="{youtube_url}">開啟影片</a></p>
</body>
</html>
"""


def create_product(model: str, youtube_url: str) -> str:
    """產生 index.html 與 qr.png，回傳頁面網址。"""
    folder = os.path.join(BASE_DIR, model)
    os.makedirs(folder, exist_ok=True)

    # 產生 index.html
    html = HTML_TEMPLATE.replace("{youtube_url}", youtube_url)
    html_path = os.path.join(folder, "index.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[OK] {html_path}")

    # 產生 qr.png
    page_url = f"{BASE_URL}/{model}/"
    img = qrcode.make(page_url)
    qr_path = os.path.join(folder, "qr.png")
    img.save(qr_path)
    print(f"[OK] {qr_path}")

    print(f"\n頁面網址: {page_url}")
    return page_url


def append_to_csv(
    model: str,
    page_url: str,
    youtube_url: str,
    brand: str = "",
    purpose: str = "",
    where: str = "",
    note: str = "",
) -> None:
    """把一列資料 append 到本地 qr_list.csv（不存在就先建立並寫表頭）。"""
    qr_image_url = f"{BASE_URL}/{model}/qr.png"

    # 依表頭順序組這一列
    row = [
        model,        # 商品型號
        brand,        # 品牌
        purpose,      # QR用途
        "GitHub",     # QR系統（固定）
        page_url,     # 我的管理網址
        youtube_url,  # 目前指向
        where,        # 出現地方
        qr_image_url, # QR圖檔連結
        note,         # 備註
    ]

    file_exists = os.path.exists(CSV_FILE)
    # 只在第一次建立檔案時用 utf-8-sig 寫入 BOM，之後 append 用 utf-8，
    # 避免每次開檔都重複插入 BOM。
    mode = "a" if file_exists else "w"
    encoding = "utf-8" if file_exists else "utf-8-sig"
    with open(CSV_FILE, mode, newline="", encoding=encoding) as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(CSV_HEADER)
        writer.writerow(row)
    print(f"[OK] 已寫入 {CSV_FILE}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="產生 QR 轉跳頁面並寫入本地 qr_list.csv")
    parser.add_argument("model", help="商品型號 (資料夾名稱)")
    parser.add_argument("youtube_url", help="YouTube 影片網址")
    # 其餘沒自動帶入的欄位，可自行傳參數，沒傳就留空
    parser.add_argument("--brand", default="", help="品牌")
    parser.add_argument("--purpose", default="", help="QR用途")
    parser.add_argument("--where", default="", help="出現地方")
    parser.add_argument("--note", default="", help="備註")
    parser.add_argument(
        "--no-csv", action="store_true", help="只產生檔案，不寫入 qr_list.csv"
    )
    args = parser.parse_args()

    page_url = create_product(args.model, args.youtube_url)

    if args.no_csv:
        print("\n[SKIP] 已略過 qr_list.csv 寫入 (--no-csv)")
    else:
        append_to_csv(
            model=args.model,
            page_url=page_url,
            youtube_url=args.youtube_url,
            brand=args.brand,
            purpose=args.purpose,
            where=args.where,
            note=args.note,
        )
