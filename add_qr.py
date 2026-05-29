"""自動產生 QR 轉跳頁面：index.html + qr.png"""

import argparse
import os
import qrcode

BASE_URL = "https://chc065c34.github.io/codes"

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


def create_product(model: str, youtube_url: str) -> None:
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), model)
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="產生 QR 轉跳頁面")
    parser.add_argument("model", help="商品型號 (資料夾名稱)")
    parser.add_argument("youtube_url", help="YouTube 影片網址")
    args = parser.parse_args()
    create_product(args.model, args.youtube_url)
