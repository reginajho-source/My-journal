import os, re, glob, requests
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
from PIL import Image
from io import BytesIO
from difflib import SequenceMatcher

# ================= 設定區 =================
MEDIUM_RSS = "https://medium.com/feed/@reginaj.ho"
VOCUS_USER_URL = ""  # 若要順便抓 vocus，請在引號內貼上你的 vocus 主頁網址，例如 https://vocus.cc
POSTS_DIR = "src/content/posts"
IMG_DIR = "public/images"
# ==========================================

os.makedirs(IMG_DIR, exist_ok=True)
md_files = glob.glob(os.path.join(POSTS_DIR, "*.md")) + glob.glob(os.path.join(POSTS_DIR, "*.mdx"))

# 1. 自動讀取 south-america-2027.md 確認你網站真實的封面欄位名稱
cover_key = "cover"
sample_file = os.path.join(POSTS_DIR, "south-america-2027.md")
if os.path.exists(sample_file):
    sample_txt = open(sample_file, "r", encoding="utf-8").read()
    m = re.search(r"^(cover|image|heroImage|thumbnail|banner)\s*:", sample_txt, re.M)
    if m:
        cover_key = m.group(1)

print(f"📂 找到 {len(md_files)} 篇文章，偵測到封面欄位名稱為：`{cover_key}`")

articles = []  # 格式: [(文章標題, [圖片網址1, 圖片網址2...]), ...]

# 2. 抓取 Medium RSS 文章與高畫質圖片
try:
    print("⏳ 正在讀取 Medium 文章與圖片...")
    resp = requests.get(MEDIUM_RSS, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
    root = ET.fromstring(resp.content)
    ns = {"content": "http://purl.org"}
    for item in root.findall("./channel/item"):
        title = item.find("title").text.strip()
        html = item.find("content:encoded", ns).text or ""
        soup = BeautifulSoup(html, "html.parser")
        imgs = []
        for img in soup.find_all("img"):
            src = img.get("src", "")
            if "stat?event=" in src or not src.startswith("http"):
                continue
            src = re.sub(r"/resize:fit:\d+/", "/max/2000/", src)
            imgs.append(src)
        if imgs:
            articles.append((title, imgs))
    print(f"   已從 Medium 取得 {len(articles)} 篇含圖文章")
except Exception as e:
    print(f"⚠️ Medium 讀取異常: {e}")

# 3. 若有填入 vocus 主頁網址，順便抓取 vocus 文章圖片
if VOCUS_USER_URL.strip():
    try:
        print("⏳ 正在讀取 vocus 文章與圖片...")
        r = requests.get(VOCUS_USER_URL.strip(), headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
        soup = BeautifulSoup(r.text, "html.parser")
        post_links = set()
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if "/article/" in href:
                full_url = href if href.startswith("http") else "https://vocus.cc" + href
                post_links.add(full_url.split("?")[0])
        for link in post_links:
            pr = requests.get(link, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
            psoup = BeautifulSoup(pr.text, "html.parser")
            h1 = psoup.find("h1")
            if not h1:
                continue
            v_title = h1.get_text(strip=True)
            v_imgs = []
            for img in psoup.find_all("img"):
                src = img.get("src", "")
                if src.startswith("http") and ("images.vocus.cc" in src or "amazonaws.com" in src):
                    if "avatar" not in src and "icon" not in src:
                        v_imgs.append(src)
            if v_imgs:
                articles.append((v_title, list(dict.fromkeys(v_imgs))))
        print(f"   已從 vocus 補充抓圖，目前累計 {len(articles)} 篇待配對")
    except Exception as e:
        print(f"⚠️ vocus 讀取異常: {e}")

# 4. 自動比對標題、下載轉檔為 WebP 並寫入 Markdown
matched = 0
for m_title, img_urls in articles:
    best_file, best_score = None, 0
    clean_m = re.sub(r"[《》「」『』：:！!？?，,、\s\-｜|]", "", m_title)
    for f in md_files:
        content = open(f, "r", encoding="utf-8").read()
        t_match = re.search(r'^title:\s*["\']?(.*?)["\']?\s*$', content, re.M)
        if not t_match:
            continue
        clean_local = re.sub(r"[《》「」『』：:！!？?，,、\s\-｜|]", "", t_match.group(1))
        score = SequenceMatcher(None, clean_m, clean_local).ratio()
        if clean_m in clean_local or clean_local in clean_m:
            score = max(score, 0.85)
        if score > best_score:
            best_score, best_file = score, f

    if best_file and best_score >= 0.50:
        slug = os.path.splitext(os.path.basename(best_file))[0]
        saved_paths = []
        for idx, url in enumerate(img_urls, 1):
            try:
                r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
                im = Image.open(BytesIO(r.content)).convert("RGB")
                if im.width > 1200:
                    im = im.resize((1200, int(im.height * 1200 / im.width)), Image.LANCZOS)
                out_name = f"{slug}-{idx}.webp"
                im.save(os.path.join(IMG_DIR, out_name), "WEBP", quality=85)
                saved_paths.append(f"/images/{out_name}")
            except Exception as e:
                print(f"   ⚠️ 圖片下載略過 ({url[:40]}...): {e}")

        if saved_paths:
            text = open(best_file, "r", encoding="utf-8").read()
            parts = text.split("---", 2)
            if len(parts) == 3:
                fm, body = parts[1], parts[2]
                if re.search(rf"^{cover_key}\s*:", fm, re.M):
                    fm = re.sub(rf"^{cover_key}\s*:.*$", f'{cover_key}: "{saved_paths[0]}"', fm, flags=re.M)
                else:
                    fm = fm.rstrip() + f'\n{cover_key}: "{saved_paths[0]}"\n'

                if len(saved_paths) > 1 and "/images/" not in body:
                    paras = [p for p in body.strip().split("\n\n") if p.strip()]
                    step = max(1, len(paras) // len(saved_paths))
                    for i, p_img in enumerate(saved_paths[1:], 1):
                        pos = min(len(paras), i * step)
                        paras.insert(pos, f"![{slug}-{i+1}]({p_img})")
                    body = "\n\n" + "\n\n".join(paras) + "\n"

                open(best_file, "w", encoding="utf-8").write(f"---{fm}---{body}")
                matched += 1
                print(f"✅ 成功：《{m_title}》 ➔ {os.path.basename(best_file)}（{len(saved_paths)} 張圖）")

print(f"\n🎉 全部執行完畢！共為 {matched} 篇文章自動補齊圖片並存入 {IMG_DIR}/。")
