"""Görsel araştırma: her sorgu için Wikimedia Commons'tan aday fotoğrafları toplar,
numaralı küçük resim panoları (contact sheet) üretir. Doğru fotoğraf elle seçilir.

Girdi:  aday_sorgular.json  {"bolum": "...", "sorgular": ["...", ...]}
Çıktı:  out_adaylar/pano_XX.jpg  + adaylar.json (numara -> tam dosya adı, lisans)
"""
import io
import json, os, re, time
import requests
from PIL import Image, ImageDraw, ImageFont

API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "SiradanDegilShorts/1.0 (https://github.com/Mrc60/Claud-depo-; image research)"}
ALLOWED = re.compile(r"^(no restrictions|public domain|pd|cc0|cc[ -]by(-sa)?([ -]\d\.\d)?|cc[ -]by(-sa)? \d\.\d)", re.I)
OUT = "out_adaylar"
os.makedirs(OUT, exist_ok=True)
FONT = ImageFont.truetype("fonts/Inter-SemiBold.otf", 18)
FONT_B = ImageFont.truetype("fonts/InterDisplay-Black.otf", 34)

CEVAPSIZ = 0
def api(**p):
    # 14.12.2026 (TEK1 onayı, #170): Wikimedia 429 (hız sınırı) gelince 30-60 sn bekle; her istekten önce 2 sn ara.
    p.update(format="json", formatversion=2)
    # 22.12.2026 (TEK1 onayı "Konuyu beklet, aracı onar"): 200 koduyla gelen API hatası ve boş cevap artık
    # "sonuç yok" sanılmaz; sebep kayda yazılır, beklenip yeniden denenir, olmazsa CEVAPSIZ sayılır.
    global CEVAPSIZ
    for a in range(4):
        time.sleep(4)
        bekle = 15 + 15 * a
        try:
            r = requests.get(API, params=p, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                j = r.json()
                if "error" not in j: return j
                neden = "API hatası: " + str(j["error"].get("code")) + " " + str(j["error"].get("info"))[:120]
            else:
                neden = f"HTTP {r.status_code}"
            ra = r.headers.get("Retry-After", "")
            if ra.isdigit(): bekle = min(max(int(ra), 5), 120)
        except Exception as e:
            neden = f"bağlantı/JSON hatası: {str(e)[:100]}"
        print(f"  {neden}; {bekle} sn bekleniyor ({a + 1}/4)", flush=True)
        time.sleep(bekle)
    CEVAPSIZ += 1
    return {"_cevapsiz": True}

def strip(s): return re.sub(r"<[^>]+>", "", s or "").strip()

cfg = json.load(open("aday_sorgular.json", encoding="utf-8"))
seen, cands, cevapsiz_q = set(), [], []
ust_uste = 0
for q in cfg["sorgular"]:
    if ust_uste >= 2:  # site bizi durdurdu: zorlamadan kalanları cevapsız yaz
        cevapsiz_q.append(q); print("SORULMADI (site cevap vermiyor):", q); continue
    d = api(action="query", list="search", srsearch=q + " filetype:bitmap", srnamespace=6, srlimit=12)
    titles = [h["title"] for h in d.get("query", {}).get("search", []) if h["title"] not in seen]
    if d.get("_cevapsiz"): print("CEVAPSIZ (sonuç bilinmiyor):", q); cevapsiz_q.append(q); ust_uste += 1; continue
    ust_uste = 0
    if not titles:
        print("sonuç yok (site cevap verdi):" if not d.get("query", {}).get("search") else "yeni sonuç yok (hepsi önceki aramada):", q); continue
    dd = api(action="query", prop="imageinfo", titles="|".join(titles),
                iiprop="url|size|mime|extmetadata", iiurlwidth=320)
    if dd.get("_cevapsiz"): print("CEVAPSIZ (künye alınamadı):", q); cevapsiz_q.append(q); ust_uste += 1; continue
    pages = dd.get("query", {}).get("pages", [])
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        lic = strip(ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value"))
        if ii.get("mime") not in ("image/jpeg", "image/png") or ii.get("width", 0) < cfg.get("min_w", 800) or not ALLOWED.match(lic):
            continue
        seen.add(p["title"])
        cands.append({"no": len(cands) + 1, "q": q, "title": p["title"], "thumb": ii.get("thumburl"),
                      "license": lic, "w": ii.get("width"), "h": ii.get("height")})
    print(f"{q}: toplam aday {len(cands)}")

if cevapsiz_q:
    print(f"!!! TARAMA EKSİK: {len(cevapsiz_q)}/{len(cfg['sorgular'])} sorgu cevapsız; 'görsel yok' denemez. Tekrar aranacak: {cevapsiz_q}", flush=True)
else:
    print(f"TARAMA TAM: {len(cfg['sorgular'])} sorgunun hepsine cevap geldi", flush=True)

# 4x3 panolar
TW, TH, COLS, ROWS = 320, 300, 4, 3
for start in range(0, len(cands), COLS * ROWS):
    grp = cands[start:start + COLS * ROWS]
    sheet = Image.new("RGB", (COLS * TW, ROWS * (TH + 50)), (25, 25, 25))
    d = ImageDraw.Draw(sheet)
    for k, c in enumerate(grp):
        x, y = (k % COLS) * TW, (k // COLS) * (TH + 50)
        try:
            im = Image.open(io.BytesIO(requests.get(c["thumb"], headers=HEADERS, timeout=30).content)).convert("RGB")
            im.thumbnail((TW - 8, TH - 8)); sheet.paste(im, (x + (TW - im.width) // 2, y + (TH - im.height) // 2))
        except Exception:
            d.text((x + 10, y + 10), "indirilemedi", font=FONT, fill="red")
        d.rectangle([x + 4, y + 4, x + 70, y + 46], fill=(240, 180, 60))
        d.text((x + 10, y + 6), str(c["no"]), font=FONT_B, fill=(0, 0, 0))
        d.text((x + 6, y + TH + 4), c["title"].replace("File:", "")[:34], font=FONT, fill=(230, 230, 230))
        d.text((x + 6, y + TH + 26), c["q"][:34], font=FONT, fill=(140, 160, 180))
    sheet.save(f"{OUT}/pano_{start // (COLS * ROWS) + 1:02d}.jpg", quality=85)
json.dump(cands, open(f"{OUT}/adaylar.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# İsteğe bağlı: seçilen dosyaların açıklama/tarih/yer bilgisini doğrulamak için
incele = {}
for t in cfg.get("incele", []):
    pages = api(action="query", prop="imageinfo", titles=t, iiprop="extmetadata").get("query", {}).get("pages", [])
    em = ((pages[0].get("imageinfo") or [{}])[0].get("extmetadata", {})) if pages else {}
    incele[t] = {k: strip(em.get(k, {}).get("value"))[:600] for k in
                 ("ImageDescription", "DateTimeOriginal", "Artist", "Credit", "LicenseShortName", "Categories")}
if incele:
    json.dump(incele, open(f"{OUT}/incele.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("pano sayısı:", (len(cands) + COLS * ROWS - 1) // (COLS * ROWS))

# İsteğe bağlı: eski gazete PDF'lerinde metin araması + sayfa panoları (TEK1 12.12.2026 21:11, #165 Akşam gazetesi)
# cfg["pdf_tara"] = {"sorgular": [...], "sayfa_gen": 420, "en_fazla_dosya": 10}
pt = cfg.get("pdf_tara")
if pt:
    os.makedirs(f"{OUT}/pdf", exist_ok=True)
    pdfs, notlar = [], []
    for q in pt.get("sorgular", []):
        d = api(action="query", list="search", srsearch=q, srnamespace=6, srlimit=50)
        hits = [h for h in d.get("query", {}).get("search", []) if h["title"].lower().endswith(".pdf")]
        print(f"pdf sorgu: {q}: {len(hits)}")
        for h in hits:
            if h["title"] not in [x[0] for x in pdfs]:
                pdfs.append((h["title"], q, strip(h.get("snippet"))[:200]))
        time.sleep(2)
    json.dump(pdfs, open(f"{OUT}/pdf/pdf_sonuclar.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    gen = int(pt.get("sayfa_gen", 420))
    for title, q, snip in pdfs[: int(pt.get("en_fazla_dosya", 10))]:
        pg = api(action="query", prop="imageinfo", titles=title, iiprop="size|extmetadata").get("query", {}).get("pages", [])
        ii = (pg[0].get("imageinfo") or [{}])[0] if pg else {}
        n = int(ii.get("pagecount") or 0) or 12
        thumbs = []
        for s in range(1, min(n, 16) + 1):
            r = api(action="query", prop="imageinfo", titles=title, iiprop="url", iiurlparam=f"page{s}-{gen}px")
            pp = r.get("query", {}).get("pages", [])
            u = ((pp[0].get("imageinfo") or [{}])[0].get("thumburl")) if pp else None
            im = None
            for deneme in range(3):
                try:
                    im = Image.open(io.BytesIO(requests.get(u, headers=HEADERS, timeout=60).content)).convert("RGB"); break
                except Exception:
                    time.sleep(4 * (deneme + 1))
            thumbs.append(im); time.sleep(1)
        cols = 4; rows = (len(thumbs) + cols - 1) // cols
        tw = gen; th = int(gen * 1.45)
        sheet = Image.new("RGB", (cols * tw, rows * (th + 40)), (25, 25, 25)); dd = ImageDraw.Draw(sheet)
        for k, im in enumerate(thumbs):
            x, y = (k % cols) * tw, (k // cols) * (th + 40)
            if im: im.thumbnail((tw - 6, th - 6)); sheet.paste(im, (x + 3, y + 3))
            dd.rectangle([x + 4, y + 4, x + 70, y + 46], fill=(240, 180, 60))
            dd.text((x + 10, y + 6), str(k + 1), font=FONT_B, fill=(0, 0, 0))
        kok = re.sub(r"[^A-Za-z0-9_]+", "_", title[5:-4])
        dd.text((6, sheet.height - 34), title[5:][:60], font=FONT, fill=(230, 230, 230))
        sheet.save(f"{OUT}/pdf/sayfa_{kok}.jpg", quality=80)
        notlar.append(f"{title} | sayfa {n} | sorgu: {q} | {snip} | {strip(ii.get('extmetadata', {}).get('LicenseShortName', {}).get('value'))}")
        print("pdf pano:", title, n)
    open(f"{OUT}/pdf/notlar.txt", "w", encoding="utf-8").write("\n".join(notlar) + "\n")

# İsteğe bağlı: seçilen dosyaları (uzun video paketi için) 1920 px indir + künye listesi
indir = cfg.get("indir", [])
if indir:
    os.makedirs(f"{OUT}/paket", exist_ok=True)
    kunye = []
    gen = int(cfg.get("indir_genislik", 1920))
    for it in indir:
        # 22.12.2026: "File:" ön eki ve dosya uzantısı unutulursa tamamlanır (#184, #185 indirme hatası)
        if not it["file"].startswith("File:"): it["file"] = "File:" + it["file"]
        if not re.search(r"\.[A-Za-z0-9]{3,4}$", it["ad"]): it["ad"] += ".jpg"
        try:
            ek_p = {"iiurlparam": f"page{it['sayfa']}-{gen}px"} if it.get("sayfa") else {"iiurlwidth": gen}
            pages = api(action="query", prop="imageinfo", titles=it["file"], iiprop="url|extmetadata",
                        **ek_p).get("query", {}).get("pages", [])
            ii = (pages[0].get("imageinfo") or [{}])[0] if pages else {}
            url = ii.get("thumburl") or ii.get("url")
            em = ii.get("extmetadata", {})
            if not url:
                print("İNDİRİLEMEDİ:", it["file"]); continue
            if it["file"].lower().endswith((".ogv", ".webm", ".mp4", ".mpg", ".mpeg")):
                # Video: aslını indir, her 'kare_aralik' saniyede bir kare çıkar (TEK1 12.12 16:42, #164)
                import subprocess, imageio_ffmpeg
                ff = imageio_ffmpeg.get_ffmpeg_exe()
                vurl = ii.get("url"); vyol = f"/tmp/{it['ad']}"
                for deneme in range(4):
                    r = requests.get(vurl, headers=HEADERS, timeout=300)
                    if r.ok and len(r.content) > 100000: open(vyol, "wb").write(r.content); break
                    time.sleep(10 * (deneme + 1))
                else:
                    print("İNDİRİLEMEDİ (video):", it["file"]); continue
                aralik = float(it.get("kare_aralik", cfg.get("kare_aralik", 4)))
                kok = it["ad"].rsplit(".", 1)[0]
                subprocess.run([ff, "-loglevel", "error", "-i", vyol, "-vf", f"fps=1/{aralik}", "-q:v", "2",
                                f"{OUT}/paket/{kok}_k%02d.jpg"], check=False)
                n = len([f for f in os.listdir(f"{OUT}/paket") if f.startswith(kok + "_k")])
                kunye.append(f"{kok}_kNN.jpg ({n} kare, {aralik} sn arayla) | {it['file'][5:]} | "
                             f"{strip(em.get('Artist', {}).get('value'))[:80]} | {strip(em.get('LicenseShortName', {}).get('value'))} | {ii.get('descriptionurl', '')}")
                print("video kareleri:", kok, n); time.sleep(1); continue
            im = None
            for deneme in range(4):
                data = requests.get(url, headers=HEADERS, timeout=60).content
                try:
                    im = Image.open(io.BytesIO(data)).convert("RGB"); break
                except Exception:
                    time.sleep(5 * (deneme + 1))
            if im is None:
                print("İNDİRİLEMEDİ (bozuk/429):", it["file"]); continue
            im.save(f"{OUT}/paket/{it['ad']}", quality=90)
            kunye.append(f"{it['ad']} | {it['file'][5:]} | {strip(em.get('Artist', {}).get('value'))[:80]} | "
                         f"{strip(em.get('LicenseShortName', {}).get('value'))} | {ii.get('descriptionurl', '')}")
            print("indirildi:", it["ad"], im.size)
            time.sleep(1)
        except Exception as e:
            print("İNDİRİLEMEDİ (hata):", it["file"], e)
    open(f"{OUT}/paket/kunyeler.txt", "w", encoding="utf-8").write("\n".join(kunye) + "\n")
