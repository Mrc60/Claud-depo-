#!/usr/bin/env python3
"""Sıradan Değil teslim öncesi kontrol (iki hesap için ortak).

Kullanım:
  python3 kontrol.py metin  senaryo.txt          # ElevenLabs metni
  python3 kontrol.py bolum  episodes/NNN_x.json   # bölüm JSON'u (görsel, süre)
  python3 kontrol.py set    set.txt               # yükleme seti
  python3 kontrol.py gorsel a.jpg b.jpg ...       # aday/kapak görseli: eski görsellerle aynı fotoğraf mı
  python3 kontrol.py video  episodes/NNN_x.json NNN_x.mp4   # üretilen video: kare panosu + kenarlık/koyuluk
  python3 kontrol.py kaynak arastirma/NNN_kaynak_tablosu.md  # her cümlede okunmuş 2 kaynak var mı (03.12.2026)
  python3 kontrol.py fikir  fikirler.txt          # fikir listesi (her satır bir fikir): eski bölümlerle tekrar var mı (03.12.2026)

Yükleme seti dosya biçimi: her alan "=== AD ===" satırıyla başlar. Adlar:
  YT_BASLIK, YT_ACIKLAMA, YT_ETIKET, YT_SABIT, TT_ACIKLAMA, TT_SABIT,
  FBIG_ACIKLAMA (Facebook, 5 etiket), IG_ACIKLAMA (Instagram, 5 etiket), FBIG_SABIT  (X_ACIKLAMA yok: TEK1 X'i bıraktı, 06.12.2026)

HATA = teslim etme, düzelt. UYARI = TEK1'e bir cümleyle bildir.
Süre 75 sn'yi geçerse sadece UYARI (TEK1 bazen bilerek uzun istiyor).
"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.abspath(__file__))
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍]")
ETIKETLER = {"serious", "thoughtful", "calm", "sad", "short pause", "long pause", "laughs"}  # laughs: TEK1 izni 13.11.2026
# TEK1 kararı 13.11.2026: kapanış kısaltıldı
SON_CUMLE = "Kaynaklar video açıklamasında. Beğenmeyi ve takip etmeyi lütfen unutmayalım."
CAGRI = re.compile(r"\b(beğen\w*|paylaş\w*|etiketle\w*|takip et\w*)", re.I)
LINK = re.compile(r"(https?://|www\.|\.com\b|\.gov\b|\.org\b)", re.I)

hatalar, uyarilar = [], []


def hata(m):
    hatalar.append(m)


def uyari(m):
    uyarilar.append(m)


def kesme_isareti(metin, yer):
    # Türkçe ek ayrımı: Harf + ' + küçük harf (Çanakkale'ye)
    for m in re.finditer(r"\w+['’]\w+", metin):
        hata(f"{yer}: kesme işareti var ({m.group()}); ek bitişik yazılmalı")


# Ekranda okunan yazı (altyazı, açılış) ve açıklamalar doğru Türkçe yazılır:
# sayıya ve özel ada gelen ek kesmeyle ayrılır (1936'ya, Lozan'da).
# Bitişik yazım SADECE ElevenLabs ses metni (say / senaryo) içindir. (12.11.2026)
EK = r"(?:[ıiuü]n(?:da|de|ta|te|dan|den|tan|ten)|d[ae]n?|t[ae]n?|[yn]?[ıiuüae]|l[ae]r\w*|l[ıiuü]\w*|nc[ıiuü]\w*)"
SAYI_EK = re.compile(r"\b\d+" + EK + r"\b")
OZEL_EK = re.compile(r"(?<=[a-zçğıöşü,] )([A-ZÇĞİÖŞÜ][a-zçğıöşü]{2,}(?<!st)(?<!l[ae]r)(?:d[ae]n?|t[ae]n?|y[ae]|[ıiuü]n))\b")


def kesme_eksik(metin, yer):
    duz = re.sub(r"#\w+", " ", metin)
    for m in SAYI_EK.finditer(duz):
        hata(f"{yer}: sayıya gelen ek kesmesiz ({m.group()}); doğrusu örn. 1936'ya")
    for m in OZEL_EK.finditer(duz):
        w = m.group(1)
        if re.search(r"(stan|iye|ye|l[ae]r\w*)$", w):  # Yunanistan, Türkiye, Rumların: kök/çoğul, atla
            continue
        uyari(f"{yer}: özel ada ek kesmesiz olabilir ({m.group(1)}); özel adsa örn. Lozan'da")


# ---------------- METİN ----------------
def metin_kontrol(yol):
    t = open(yol, encoding="utf-8").read()
    for et in re.findall(r"\[([^\]]+)\]", t):
        if et.strip().lower() not in ETIKETLER:
            hata(f"izinsiz ElevenLabs etiketi: [{et}]")
    # SESTE BAĞIRMA YOK (TEK1 23.12.2026 20:15, #188'den itibaren)
    bn = re.match(r"(\d{3})", os.path.basename(yol))
    if not bn or int(bn.group(1)) >= 188:
        for et in re.findall(r"\[([^\]]+)\]", t):
            if et.strip().lower() in {"serious", "thoughtful", "sad", "laughs"}:
                hata(f"duygu etiketi yasak: [{et}] (tek izinli etiket: kapanışta [calm])")
        if "!" in t:
            hata("ses metninde ünlem (!) var; ElevenLabs bağırarak okuyor, düz cümle yaz")
    kesme_isareti(t, "metin")
    # TAHMİN YOK (TEK1 10.12.2026): belgesiz tahmin dili senaryoya girmez
    for k in re.findall(r"\b(muhtemelen|galiba|sanırım|tahminen|herhalde|büyük ihtimalle|belki de|söylenir ki|denir ki|rivayete göre)\b", t, flags=re.I):
        hata(f"tahmin dili: '{k}' -> ya kaynakla kesinleştir ya cümleyi çıkar (ya da 'X kaynağına göre' diye iddia sahibine dayandır)")
    # VURUCU BİLGİLER (TEK1 10.12.2026: "en önemli yerleri, vurucu yerleri atlamayın")
    no = os.path.basename(yol)[:3]
    for not_ in glob.glob(os.path.join(os.path.dirname(os.path.abspath(yol)), no + "_*.md")):
        nt = open(not_, encoding="utf-8").read()
        m = re.search(r"^##+ *Vurucu.*?(?=^##? |\Z)", nt, flags=re.S | re.M | re.I)
        if not m: continue
        tl = _kucuk(t)
        for l in m.group(0).splitlines():
            a = re.search(r"anahtar:\s*([^|\n]+)", l, flags=re.I)
            if not a or re.search(r"çıkarıldı|TEK1 onay", l, re.I): continue
            kel = [x.strip() for x in a.group(1).split(",") if x.strip()]
            if kel and not any(_kucuk(x) in tl for x in kel):
                hata(f"vurucu bilgi senaryoda yok ({not_[-30:]}): {l.strip()[:120]}")
    # DURAKLAMA YOK (TEK1 24.12.2026 22:57, #190'dan itibaren)
    if not bn or int(bn.group(1)) >= 190:
        for et in re.findall(r"\[((?:short|long) pause)\]", t, flags=re.I):
            hata(f"duraklama etiketi yasak: [{et}] (TEK1 24.12.2026: ses boşuna bekliyor)")
    else:
        for m in re.finditer(r"\?(?!\s*\[short pause\])", t):
            hata(f"sorudan sonra [short pause] yok: ...{t[max(0, m.start()-40):m.start()+1]}")
    duz = re.sub(r"\[[^\]]+\]", " ", t)
    ilk = duz.strip().split("\n")[0]
    if re.match(r"\s*\d{3,4}", ilk):
        hata("metin tarihle açılıyor")
    if re.search(r"\bölü\b|\bölüler", duz, re.I):
        uyari("'ölü' geçiyor; şehit ise 'şehit' yaz")
    # TEK1 01.12.2026 kesin: kişiler için "öldü" değil "hayatını kaybetti" (HATA, iki hesap 03.12.2026)
    for m in re.finditer(r"\b(öldü(?:ler)?|ölmüş(?:tü|tür|ler)?)\b", duz, re.I):
        hata(f"'{m.group()}' geçiyor; kişiler için 'hayatını kaybetti' yaz")
    # TEK1 11.12.2026 23:58: "Bu hikâye nereden çıktı? Bunları yazma artık saçma kalıyor" -> kapanış sorusu dışında ara soru yok
    # TEK1 onaylı istisna (TEK1 21.12.2026 19:40, #182 "Sesi olduğu gibi kullan"): DURUM.md'de "ONAY NNN kapanış soru" satırı varsa ara soru UYARI olur
    _no_m = re.match(r"(\d{3})", os.path.basename(yol))
    _soru_onay = None
    if _no_m:
        try:
            _d = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "DURUM.md"), encoding="utf-8").read()
            _soru_onay = next((L.strip() for L in _d.splitlines() if L.lstrip("- ").startswith(f"ONAY {_no_m.group(1)} kapanış soru")), None)
        except OSError:
            pass
    for c in re.findall(r"[^.!?\n…]*\?", duz):
        if not re.search(r"\bsizce\b", c, re.I):
            if _soru_onay:
                uyari(f"ara soru: '{c.strip()}'  [TEK1 onaylı: {_soru_onay[:80]}]")
                continue
            hata(f"ara soru yazılmaz (TEK1 11.12 23:58, 'saçma kalıyor'): '{c.strip()}' -> düz cümleyle geçiş yap; sadece kapanıştaki 'Sizce … ?' kalır")
    # TEK1 02.12.2026 kesin: "Peki neden?" kalıbı yasak
    if re.search(r"peki,?\s+neden\s*\?", duz, re.I):
        hata("'Peki neden?' kalıbı yasak; videonun kendi somut merakını sor")
    # TEK1 01.12.2026: izleyiciyi seyirci yapan kapanış sorusu yok
    if re.search(r"(orada|yerinde|yerine)\s+olsaydınız|olsaydınız\s+ne\s+yapardınız", duz, re.I):
        hata("kapanışta 'siz orada olsaydınız' tipi soru var; mağdurun yaşadığını sor")
    acilis_tekrar(yol, duz)
    uc_kontrol(yol, t)
    # TEK1 05.12.2026: hassas/hukuki risk kelimeleri (uyarı; 3 kontrolün HUKUK bölümünde tek tek değerlendirilir)
    for k in ("suikast", "katil", "hain", "ajan", "casus", "israil", "yahudi", "ermeni", "kürt", "rum ", "alevi", "sabotaj", "iftira", "rüşvet", "yolsuz"):
        if k in _kucuk(duz):
            uyari(f"hassas kelime '{k.strip()}': belgesiz suç/fail isnadı var mı? (3 kontrol, 2. HUKUK)")
    for k in ("ilk ", "icat"):
        if k in duz.lower():
            uyari(f"'{k.strip()}' geçiyor: güçlü kanıt var mı?")
    if "Düşüncelerinizi yorumlarda paylaşın" not in duz:
        uyari("kapanışta yorum daveti yok")
    SEHIT_SON = "Düşüncelerinizi yorumlarda paylaşın. Kaynaklar video açıklamasında."
    if "şehit" in duz.lower():
        # ŞEHİTLİ VİDEO (TEK1 12.12.2026 17:53): beğeni/takip istenmez
        if "Beğenmeyi" in duz or "takip etmeyi" in duz:
            hata("şehitli videoda beğeni/takip isteği var (TEK1 12.12: 'şehitlerimiz var beğeni istemeyelim')")
        elif not duz.rstrip().endswith(SEHIT_SON):
            hata("şehitli video kapanışı: '" + SEHIT_SON + "' ile bitmeli")
    elif SON_CUMLE not in duz:
        hata("sabit son cümle yok ya da farklı yazılmış")
    if "dede" in duz.lower():
        uyari("'dede' çerçevesi geçiyor (her videoda kullanma)")
    kelime = len(duz.split())
    sn = kelime / 1.7  # gerçek ElevenLabs hızı (061: 174 kelime = 101,7 sn), 03.11.2026
    print(f"kelime: {kelime}, tahmini süre: {sn:.0f} sn")
    if sn > 75:
        uyari(f"tahmini süre {sn:.0f} sn (75 üstü; TEK1 isterse sorun değil)")


def uc_kontrol(yol, t):
    """TEK1 05.12.2026 13:57 kesin: senaryo TEK1'e gitmeden ÖNCE 3 kez kontrol edilir (hassas konu, uyarı/dava riski).
    #147'den itibaren arastirma/NNN_uc_kontrol.md zorunlu: '## 1. KAYNAK', '## 2. HUKUK', '## 3. ANLAM' bölümleri,
    her birinde 'SONUÇ:' satırı ve 'senaryo_md5: <md5>' (metin değişirse 3 kontrol yeniden yapılır)."""
    ad = os.path.basename(yol)
    m = re.match(r"(\d{3})_senaryo", ad)
    if not m or int(m.group(1)) < 147:
        return
    uk = os.path.join(os.path.dirname(yol), f"{m.group(1)}_uc_kontrol.md")
    if not os.path.exists(uk):
        hata(f"3 KONTROL yok: {uk} yaz (1. KAYNAK, 2. HUKUK, 3. ANLAM) — TEK1 05.12.2026")
        return
    u = open(uk, encoding="utf-8").read()
    for bas in ("## 1. KAYNAK", "## 2. HUKUK", "## 3. ANLAM"):
        if bas not in u:
            hata(f"3 KONTROL eksik bölüm: {bas}")
            continue
        bol = u.split(bas, 1)[1].split("\n## ", 1)[0]
        if "SONUÇ:" not in bol:
            hata(f"3 KONTROL: {bas} bölümünde 'SONUÇ:' satırı yok")
    h = hashlib.md5(t.encode("utf-8")).hexdigest()
    mm = re.search(r"senaryo_md5:\s*([0-9a-f]{32})", u)
    if not mm or mm.group(1) != h:
        hata(f"3 KONTROL bu metin için yapılmamış (senaryo_md5 uymuyor; güncel: {h}). Metin değişti, 3 kontrolü yeniden yap.")
    else:
        print("3 kontrol: tamam (md5 uyuyor)")


def _ilk_soru(metin):
    metin = re.sub(r"\[[^\]]+\]", " ", metin)
    m = re.search(r"([^.!?\n]*\?)", metin)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def _kucuk(t):
    return t.replace("I", "ı").replace("İ", "i").lower()


def acilis_tekrar(yol, duz):
    """TEK1 02.12.2026: açılış sorusu son 3 senaryoda aynı kalıp olmasın."""
    soru = _ilk_soru(duz)
    if not soru:
        uyari("açılışta soru bulunamadı")
        return
    ad = os.path.basename(yol)
    digerleri = sorted(f for f in glob.glob(os.path.join(KOK, "arastirma", "[0-9][0-9][0-9]_senaryo.txt"))
                       if os.path.basename(f) != ad)
    no = re.match(r"(\d{3})", ad)
    if no:
        digerleri = [f for f in digerleri if os.path.basename(f)[:3] < no.group(1)]
    k = _kucuk(re.sub(r"[^\w\s]", "", soru)).split()
    for f in digerleri[-3:]:
        eski = _ilk_soru(open(f, encoding="utf-8").read())
        e = _kucuk(re.sub(r"[^\w\s]", "", eski)).split()
        if k == e:
            hata(f"açılış sorusu {os.path.basename(f)[:3]} ile aynı: {soru}")
        elif len(k) > 1 and k[:2] == e[:2]:
            uyari(f"açılış sorusu {os.path.basename(f)[:3]} ile aynı kalıpla başlıyor ('{' '.join(k[:2])}'): {eski}")
    print(f"açılış sorusu: {soru}")


# ---------------- KAYNAK TABLOSU (03.12.2026, iki hesap) ----------------
# Tablonun üstündeki "KIS = kaynak — ben okudum" satırlarından okunmuş kısaltmalar çıkarılır;
# her tablo satırında en az 2 farklı OKUNMUŞ kısaltma aranır. "anlatım" satırları atlanır.
KIS = re.compile(r"\b([A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ0-9]{1,5})\s*=\s*")
OKUNMADI = re.compile(r"okunmad|okumad|indirilemedi|okunamad|sadece rapor|aktarım|manus okudu|gpt okudu", re.I)


def kaynak_kontrol(yol):
    t = open(yol, encoding="utf-8").read()
    satirlar = t.split("\n")
    ust = [x for x in satirlar if not x.lstrip().startswith("|")]
    hepsi_okundu = any(re.search(r"hepsini ben okudum", x, re.I) for x in ust[:3])
    okunan, tanimli = set(), set()
    for x in ust:
        bul = list(KIS.finditer(x))
        for i, m in enumerate(bul):
            parca = x[m.end(): bul[i + 1].start() if i + 1 < len(bul) else len(x)]
            tanimli.add(m.group(1))
            if (hepsi_okundu or re.search(r"\bben okudum\b|\bokudum\b", parca, re.I)) and not OKUNMADI.search(parca):
                okunan.add(m.group(1))
    if not tanimli:
        hata("tablonun üstünde 'KIS = kaynak — ben okudum' satırı yok")
    print("okunmuş kaynaklar:", ", ".join(sorted(okunan)) or "-")
    okunmamis = sorted(tanimli - okunan)
    if okunmamis:
        uyari("okundu yazmayan kaynaklar (cümle desteği sayılmaz): " + ", ".join(okunmamis))
    say = 0
    for n, x in enumerate(satirlar, 1):
        if not x.lstrip().startswith("|") or re.match(r"\s*\|\s*[-:]+", x):
            continue
        h = [c.strip() for c in x.strip().strip("|").split("|")]
        if len(h) < 2 or h[0].lower() in ("cümle", "cumle"):
            continue
        say += 1
        if "anlatım" in h[1].lower() or "anlatim" in h[1].lower():
            continue
        kis = set(re.findall(r"\b[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ0-9]{1,5}\b", re.sub(r"\([^)]*\)", " ", h[1])))
        bilinmeyen = kis - tanimli
        if bilinmeyen:
            hata(f"satır {n}: tanımsız kısaltma {', '.join(sorted(bilinmeyen))}")
        iyi = kis & okunan
        if len(iyi) < 2:
            # TEK1 onaylı tek kaynak istisnası (TEK1 10.12.2026 00:32): hücrede "tek kaynak" + onay saati yazmalı
            # VE DURUM.md'de aynı bölüm için o saatle "ONAY NNN ... tek kaynak" satırı bulunmalı; yoksa HATA kalır.
            _no = re.match(r"(\d{3})", os.path.basename(yol))
            _saat = re.search(r"\b(\d{2}:\d{2})\b", h[1])
            _ok = False
            if len(iyi) == 1 and _no and _saat and re.search(r"tek kaynak", h[1], re.I):
                try:
                    _d = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "DURUM.md"), encoding="utf-8").read()
                    _ok = any(f"ONAY {_no.group(1)}" in L and _saat.group(1) in L and re.search(r"tek kaynak", L, re.I) for L in _d.splitlines())
                except OSError:
                    _ok = False
            if _ok:
                uyari(f"satır {n}: TEK1 onaylı tek kaynak ({', '.join(sorted(iyi))}, onay {_saat.group(1)}): {h[0][:60]}")
            else:
                hata(f"satır {n}: okunmuş kaynak {len(iyi)} ({', '.join(sorted(iyi)) or '-'}), 2 gerekli: {h[0][:60]}")
    print(f"tablo satırı: {say}")
    # Araştırma notunda hâlâ "okunamadı" yazan satır kalmış mı (#141 yanlış alarmı, 03.12.2026)
    no = re.match(r"(\d{3})", os.path.basename(yol))
    if no:
        for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(yol)), no.group(1) + "_*.md")):
            if os.path.abspath(f) == os.path.abspath(yol):
                continue
            for i, x in enumerate(open(f, encoding="utf-8"), 1):
                if re.search(r"indirilemedi|okunamad|okunmad", x, re.I):
                    uyari(f"{os.path.basename(f)} satır {i}: '{x.strip()[:90]}' (kaynak sonradan okunduysa notu düzelt)")


# ---------------- FİKİR TEKRARI (03.12.2026, "koca izni" hatası) ----------------
DURAK = set("bir için olan gibi neden nasıl kadar sonra önce daha çok bile ancak ama veya yasak yasağı yasaklandı "
             "türkiye türk osmanlı tarih tarihi eski zamanlar dönem dönemi kim hangi olarak oldu olmuş "
             "bugün aslında gerçek hikâyesi hikayesi".split())


def _kok(w):
    return w[:5] if len(w) > 5 else w


FB_RISK = ["istiklal mahkeme", "takrir", "idam", "ceset", "şeriat", "hilafet", "halife", "tarikat", "din-devlet", "laiklik", "isyan", "suikast"]


def fikir_kontrol(yol):
    fikirler = [x.strip(" -*\t\n0123456789.)") for x in open(yol, encoding="utf-8") if x.strip()]
    kaynaklar = {}
    for f in sorted(glob.glob(os.path.join(KOK, "episodes", "[0-9][0-9][0-9]_*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        metin = os.path.basename(f)[4:-5].replace("_", " ") + " " + " ".join(
            str(sg.get("say", "")) + " " + str(sg.get("caption", "")) for sg in d.get("segments", []))
        kaynaklar["#" + os.path.basename(f)[:3]] = (_kucuk(os.path.basename(f)[4:-5].replace("_", " ")), _kucuk(metin))
    # DIZIN.md'deki Türkçe başlıklar da başlığa eklenir (10.12.2026: "köpek vergisi" #034 Köpek Sürgünü'nü kaçırdı; dosya adı "kopek")
    dz = os.path.join(KOK, "DIZIN.md")
    if os.path.exists(dz):
        for x in open(dz, encoding="utf-8"):
            m = re.match(r"\|\s*(\d{3})\s*\|\s*([^|]+)\|", x)
            if m and "#" + m.group(1) in kaynaklar:
                b, t = kaynaklar["#" + m.group(1)]
                kaynaklar["#" + m.group(1)] = (b + " " + _kucuk(m.group(2)), t + " " + _kucuk(m.group(2)))
    for ad in ("KONU_FIKIRLERI.md", "arastirma/konu_havuzu.md"):
        p = os.path.join(KOK, ad)
        if os.path.exists(p):
            for i, x in enumerate(open(p, encoding="utf-8"), 1):
                if x.strip():
                    kaynaklar[f"{ad}:{i}"] = (_kucuk(x), _kucuk(x))
    for fk in fikirler:
        kel = [w for w in re.findall(r"\w+", _kucuk(fk)) if len(w) >= 4 and w not in DURAK]
        kokler = {_kok(w) for w in kel}
        if not kokler:
            continue
        bulgu = []
        for ad, (baslik, metin) in kaynaklar.items():
            ortak = {k for k in kokler if re.search(r"\b" + re.escape(k), metin)}
            baslikta = {k for k in kokler if re.search(r"\b" + re.escape(k), baslik)}
            if baslikta and ad.startswith("#"):
                # bölüm BAŞLIĞINDA tek bir ortak kelime bile uyarı sebebi (aynı ana konu: köpek, tuz, kira...)
                bas_kel = {_kok(w) for w in kel[:2]}  # fikrin ana kelimeleri (ör. "köpek vergisi")
                skor = len(baslikta) * 3 + len(ortak) if len(baslikta) >= 2 else (4.5 if baslikta & bas_kel else 3.9)  # tek ortak kelime = UYARI (gözle bak)
                bulgu.append((skor, ad, sorted(ortak | baslikta)))
            elif baslikta and (len(baslikta) >= min(2, len(kokler)) or len(ortak) >= 2):
                bulgu.append((len(baslikta) * 3 + len(ortak), ad, sorted(ortak)))
            elif len(ortak) >= max(3, (len(kokler) + 1) // 2):  # 10.12.2026: #161 Einstein fikri #143 (Schwartz, 1933 Alman bilim insanları) ile örtüştü, yakalanmadı
                bulgu.append((len(ortak), ad, sorted(ortak)))
        bulgu.sort(key=lambda b: (b[0], len(b[2])), reverse=True)
        # FB para kazanma incelemesi (DURUM 01.12.2026): 14.01.2027'ye kadar riskli konu (06.12 Hesap 2 hatası: Takrir-i Sükûn önerisi)
        if datetime.date.today() <= datetime.date(2027, 1, 14):
            riskli = [k for k in FB_RISK if k in _kucuk(fk)]
            if riskli:
                uyari(f"'{fk}': FB İNCELEME RİSKİ ({', '.join(riskli)}) -> 14.01.2027'ye kadar yayınlanmaz; TEK1 açıkça onaylamadıkça önerme (DURUM 'FB PARA KAZANMA')")
        bulgu = [b for b in bulgu if not (b[0] == 3.9 and len(b[2]) < 3 and any(x[0] >= 4.5 for x in bulgu))] or bulgu  # metinde 3+ ortak kelime varsa atılmaz (#143 kaçtı)
        if any(b[1].startswith("#") and b[0] >= 5 for b in bulgu):
            hata(f"'{fk}': yapılmış bölüm olabilir -> " + "; ".join(f"{a} ({', '.join(o)})" for _, a, o in bulgu[:3]))
        elif bulgu:
            uyari(f"'{fk}': benzer -> " + "; ".join(f"{a} ({', '.join(o)})" for _, a, o in bulgu[:3]))
        else:
            print(f"tekrar yok: {fk}")


# ---------------- GÖRSEL BENZERLİĞİ (15.11.2026, #90 hatası) ----------------
# Aynı fotoğraf başka adla / başka kırpımla indirilince md5 ve ad kontrolü yakalamıyordu
# (#68, #87, #90). Burada resmin kendisi karşılaştırılır (ORB özellik eşleşmesi + RANSAC).
# Skor = ortak nokta sayısı. Ölçüm: aynı fotoğraf 139-675; farklı fotoğraf ~10, aynı kitap çerçevesindeki farklı fotoğraf 41 (yanlış alarm, bu yüzden HATA 60).
BENZER_HATA, BENZER_UYARI = 60, 20


def _cv():
    try:
        import cv2  # noqa
        return cv2
    except Exception:
        hata("görsel benzerlik kontrolü çalışmadı: OpenCV yok. Kur: pip install --break-system-packages opencv-python-headless")
        return None


def _ozellik(cv2, yol, orb):
    im = cv2.imread(yol, cv2.IMREAD_GRAYSCALE)
    if im is None:
        return None
    s = 600 / max(im.shape)
    if s < 1:
        im = cv2.resize(im, None, fx=s, fy=s)
    return orb.detectAndCompute(im, None)


def _skor(cv2, a, b, bf):
    import numpy as np
    if not a or not b or a[1] is None or b[1] is None or len(a[0]) < 10 or len(b[0]) < 10:
        return 0
    m = bf.knnMatch(a[1], b[1], k=2)
    g = [x[0] for x in m if len(x) == 2 and x[0].distance < 0.75 * x[1].distance]
    if len(g) < 12:
        return 0
    src = np.float32([a[0][x.queryIdx].pt for x in g])
    dst = np.float32([b[0][x.trainIdx].pt for x in g])
    _, mask = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)
    return int(mask.sum()) if mask is not None else 0


def benzerlik_kontrol(yeni, haric_onek=None, etiket=None):
    """yeni: [(etiket, yol)]. Her biri assets/belgeler'deki TÜM eski görsellerle ve birbirleriyle karşılaştırılır."""
    cv2 = _cv()
    if not cv2:
        return
    orb = cv2.ORB_create(1000)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING)
    yeni_yollar = {os.path.abspath(y) for _, y in yeni}
    eski = {}
    # assets/onizleme: yerel kopyası olmayan eski bölüm görsellerinin küçük önizlemeleri (oniz_NNN_*.jpg)
    adaylar = glob.glob(os.path.join(KOK, "assets", "belgeler", "*")) + glob.glob(os.path.join(KOK, "assets", "onizleme", "*"))
    for p in adaylar:
        if not p.lower().endswith((".jpg", ".jpeg", ".png")) or os.path.abspath(p) in yeni_yollar:
            continue
        b = os.path.basename(p)
        if haric_onek and (b.startswith(haric_onek) or b.startswith("oniz_" + haric_onek)):
            continue
        f = _ozellik(cv2, p, orb)
        if f:
            eski[p] = f
    yf = [(e, y, _ozellik(cv2, y, orb)) for e, y in yeni]
    for e, y, f in yf:
        en = max(((_skor(cv2, f, g, bf), p) for p, g in eski.items()), default=(0, ""))
        if en[0] >= BENZER_HATA:
            hata(f"{e}: ESKİ GÖRSELLE AYNI FOTOĞRAF -> {os.path.relpath(en[1], KOK)} (skor {en[0]})")
        elif en[0] >= BENZER_UYARI:
            uyari(f"{e}: eski görsele benziyor -> {os.path.relpath(en[1], KOK)} (skor {en[0]}), panoda gözle bak")
    for i in range(len(yf)):
        for j in range(i + 1, len(yf)):
            if os.path.abspath(yf[i][1]) == os.path.abspath(yf[j][1]):
                continue
            s = _skor(cv2, yf[i][2], yf[j][2], bf)
            if s >= BENZER_HATA:
                hata(f"{yf[i][0]} ve {yf[j][0]}: aynı fotoğraf (skor {s}), videoda tek kez olsun")
    print(f"görsel benzerliği: {len(yf)} görsel, {len(eski)} eski görselle karşılaştırıldı")


def ad_kontrol(segs, no):
    """Commons dosya adı ve LCCN numarası başka bölümde / DIZIN'de geçiyor mu."""
    metin = ""
    for f in glob.glob(os.path.join(KOK, "episodes", "*.json")):
        if os.path.basename(f)[:3] != no:
            metin += open(f, encoding="utf-8").read()
    dz = os.path.join(KOK, "DIZIN.md")
    for i, s in enumerate(segs, 1):
        img = s.get("image") or {}
        alan = " ".join(str(img.get(k, "")) for k in ("file", "kaynak", "baslik", "commons")) + " " + str(s.get("file", ""))
        for lccn in set(re.findall(r"LCCN\s?\d{8,}", alan)):
            if lccn.replace(" ", "") in metin.replace(" ", ""):
                hata(f"sahne {i}: {lccn} başka bölümde kullanılmış")
        for fn in set(re.findall(r"File:[^\"|]+?\.(?:jpg|jpeg|png|tif)", alan, re.I)):
            if fn in metin:
                hata(f"sahne {i}: {fn[:70]} başka bölümde kullanılmış")



# ---------------- GÖRSELİN İÇİ (22.11.2026, TEK1: "eklenecekleri hepsini ekle, hata istemiyorum") ----------------
# Bu denetimler dosya adına/ayara değil, görüntünün kendisine bakar.
# KENARLIK: #111'de banknotu ortaya koyup üstü/altı gri bulanık doldurulunca FB "Videonda kenarlık var" dedi
# (4. kez). Ölçüm (Laplace kenar şiddeti, 270x480): bulanık/düz bant 0-1,1; gerçek fotoğraf kenarı 5-100.
# Belge kenarına konan beyaz pay da bant sayılır (0,0). Düşük ayrıntılı fotoğrafta yanlış alarm olmasın diye eşik
# min(2,5, orta*0,25). 1263 eski görselde denendi: #51/#54 banknot kolajları, #75-#87 belge payları yakalandı.
# RENKLİ: sepya (ton 5-25) sayılmaz; doygun ve sepya dışı piksel oranı >%5 ise renkli (#80 dia fotoğrafları %18-21).
# KOYU: ortalama parlaklık <60 uyarı, açılış sahnesinde <70 HATA ("açılış karesi asla koyu görünmesin").
YAZI_KELIME = re.compile(r"gazete|\bbelge|tutanak|resm[iî] gazete|kanun|ferman|mektup|sayfa|manşet|ilan|dilekçe|kimlik|tezkere|nüfus", re.I)
LISANS_YASAK = re.compile(r"\bSALT\b|SALT Araştırma|\bCC[- ]?BY[- ]?NC|\bCC[- ]?BY[- ]?ND|-NC\b|-ND\b|\bNC-|\bND-|non-?commercial|no ?deriv|blogspot|wordpress|\bblog\b|\bforum\b|tarihtarih|arastiralim", re.I)


def _bolge(cv2, yol, kirp=None):
    """Render'ın ekranda göstereceği 9:16 bölgeyi yaklaşık verir (kirp + ortadan 9:16)."""
    im = cv2.imread(yol, cv2.IMREAD_COLOR)
    if im is None:
        return None
    h, w = im.shape[:2]
    if kirp:
        x0, y0, x1, y1 = kirp
        im = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
        h, w = im.shape[:2]
    if w / h > 9 / 16:
        nw = int(h * 9 / 16); x = (w - nw) // 2; im = im[:, x:x + nw]
    else:
        nh = int(w * 16 / 9); y = (h - nh) // 2; im = im[y:y + nh]
    return cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)


def kenar_bant(cv2, im):
    """Bulanık/düz kenar bandı (letterbox, çerçeve) var mı: (var_mı, ölçümler)."""
    import numpy as np
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    L = np.abs(cv2.Laplacian(g, cv2.CV_32F))
    m = {"ust": float(L[:48].mean()), "alt": float(L[-48:].mean()), "sol": float(L[:, :24].mean()),
         "sag": float(L[:, -24:].mean()), "orta": float(L[120:360, 40:230].mean())}
    e = min(2.5, 0.25 * m["orta"])
    var = (m["ust"] < e and m["alt"] < e) or (m["sol"] < e and m["sag"] < e)
    return var, m


def renk_orani(cv2, im):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    H, S, V = h[..., 0], h[..., 1], h[..., 2]
    renkli = (S > 70) & (V > 50) & ~((H >= 5) & (H <= 25))
    return float(renkli.mean()) * 100


def parlaklik(cv2, im):
    return float(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).mean())


def yazi_yogunlugu(cv2, im):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    return float((cv2.Canny(g, 80, 200) > 0).mean()) * 100


def icerik_kontrol(i, yol, img, seg):
    cv2 = _cv()
    if not cv2:
        return
    im = _bolge(cv2, yol, img.get("kirp"))
    if im is None:
        hata(f"sahne {i}: görsel açılamadı ({yol})")
        return
    var, m = kenar_bant(cv2, im)
    if var:
        hata(f"sahne {i}: KENARLIK/BULANIK BANT var (üst {m['ust']:.1f}, alt {m['alt']:.1f}, sol {m['sol']:.1f}, sağ {m['sag']:.1f}; "
             f"orta {m['orta']:.1f}). FB 'kenarlık' der. Görsel 9:16'yı kendisi doldursun ya da keskin fotoğrafın üstüne kart (≤%66) olsun")
    r = renk_orani(cv2, im)
    if r > 5:
        hata(f"sahne {i}: RENKLİ görsel (renkli piksel %{r:.0f}). Siyah-beyaz ara; yoksa TEK1'e sor, onay gelirse image.onay.renkli yaz")
    b = parlaklik(cv2, im)
    if i == 1 and b < 70:
        hata(f"sahne 1 (açılış): görsel koyu (parlaklık {b:.0f}/255); açılış karesi koyu olmaz")
    elif b < 60:
        uyari(f"sahne {i}: görsel koyu (parlaklık {b:.0f}/255), karede bak")
    hiz = img.get("hiz", 1.0)
    metin = " ".join(str(img.get(k, "")) for k in ("baslik", "kaynak")) + " " + os.path.basename(str(img.get("local", "")))
    # TEK1 23.11.2026: "kamera yine sabit" -> SABİT SAHNE YOK. Belge/tahvil/gazete dahil her sahnede hiz 0,4-0,6.
    if img.get("yaklas"):
        pass  # TEK1 05.12.2026: geniş açıdan hedefe yaklaşan kamera; hiz kullanılmaz, kamera her karede hareketli
    elif (hiz or 0) < 0.3:
        hata(f"sahne {i}: kamera sabit (hiz {hiz}); TEK1 kuralı: sabit sahne yok, belgede hiz 0.5 ver")
    elif YAZI_KELIME.search(metin) and (hiz or 0) > 0.6 and not (img.get("onay") or {}).get("hareket"):
        hata(f"sahne {i}: yazılı belge/gazete, hiz {hiz} fazla; yazı titrer, hiz 0.5 ver")
    elif yazi_yogunlugu(cv2, im) > 22 and (hiz or 0) > 0.6:
        uyari(f"sahne {i}: çok ayrıntılı/yazılı görsel, hiz {hiz} titreyebilir; karede bak")
    lis = " ".join(str(img.get(k, "")) for k in ("lisans", "kaynak", "sayfa", "baslik"))
    mm = LISANS_YASAK.search(lis)
    if mm:
        hata(f"sahne {i}: lisans/kaynak yasak listede ('{mm.group()}'): SALT, NC/ND, blog/forum kullanılmaz")
    if not str(seg.get("gorunen", "")).strip():
        hata(f"sahne {i}: 'gorunen' alanı boş. Sahnede ne göründüğünü yaz ve altyazıyla eşleştir (ses-görsel uyumu)")


ONAY_ESLES = {
    "tekrar": ("bölümünde kullanılmış", "ESKİ GÖRSELLE AYNI", "başka bölümde"),
    "renkli": ("RENKLİ",),
    "benzer": ("aynı fotoğraf (skor",),
    "sure": ("ekranda (<4,5",),
}


def onay_uygula(segs):
    """TEK1'in onayladığı istisnalar: image.onay = {"tekrar": "TEK1 21.11", ...}. KENARLIK onaylanamaz."""
    global hatalar
    kalan = []
    for h_ in hatalar:
        sahneler = [int(x) for x in re.findall(r"sahne (\d+)", h_)]
        tasindi = False
        for tur, kaliplar in ONAY_ESLES.items():
            if not any(k in h_ for k in kaliplar) or not sahneler:
                continue
            onaylar = [((segs[n - 1].get("image") or {}).get("onay") or {}).get(tur) if 0 < n <= len(segs) else None for n in sahneler]
            if all(onaylar):
                uyarilar.append(f"{h_}  [TEK1 onaylı: {onaylar[0]}]")
                tasindi = True
                break
        if not tasindi:
            kalan.append(h_)
    hatalar[:] = kalan


# ---------------- BÖLÜM ----------------
def md5(yol):
    return hashlib.md5(open(yol, "rb").read()).hexdigest()


def bolum_kontrol(yol):
    d = json.load(open(yol, encoding="utf-8"))
    no = os.path.basename(yol)[:3]
    if not d.get("acilis"):
        hata("'acilis' (ilk 3 sn merak yazısı) yok")
    kesme_eksik(d.get("acilis", ""), "açılış yazısı")
    segs = d.get("segments", [])
    kes = (d.get("dis_ses") or {}).get("kesimler") or []
    if kes:
        son = kes[-1][-1][1]
        print(f"ses süresi: {son:.1f} sn, sahne: {len(segs)}")
        if son > 75:
            uyari(f"süre {son:.1f} sn (75 üstü; TEK1 isterse sorun değil)")
        if len(kes) != len(segs):
            hata(f"kesim sayısı ({len(kes)}) sahne sayısıyla ({len(segs)}) uyuşmuyor")
        for i, k in enumerate(kes, 1):
            sure = sum(b - a for a, b in k)
            if sure < 4.5:  # TEK1 kararı 15.11.2026: görsel ~5 sn, daha kısası çok hızlı
                hata(f"sahne {i}: görsel {sure:.1f} sn ekranda (<4,5 sn; hedef 5 sn, sahneyi birleştir)")
            elif sure > 7:
                _so = ((segs[i-1].get("image") or {}).get("onay") or {}).get("sure") if i <= len(segs) else None
                uyari(f"sahne {i}: görsel {sure:.1f} sn ekranda (hedef 5 sn, ikinci görsel ekle)" + (f"  [TEK1 onaylı: {_so}]" if _so else ""))
    if segs and re.match(r"\s*\d{3,4}", segs[0].get("say", "")):
        # TEK1 metni kendisi tarihle açtıysa bölüm JSON'unda "onay": {"tarihle_acilis": "TEK1 GG.AA ..."} yazılır.
        if (d.get("onay") or {}).get("tarihle_acilis"):
            uyari(f"ilk sahne tarihle açılıyor [TEK1 onaylı: {d['onay']['tarihle_acilis']}]")
        else:
            hata("ilk sahne tarihle açılıyor")

    # diğer bölümlerin görselleri (md5 + ad)
    diger = {}
    for f in glob.glob(os.path.join(KOK, "episodes", "*.json")):
        if os.path.basename(f)[:3] == no:
            continue
        try:
            e = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        for s in e.get("segments", []):
            loc = (s.get("image") or {}).get("local")
            p = os.path.join(KOK, loc) if loc else None
            if p and os.path.exists(p):
                diger.setdefault(md5(p), os.path.basename(f)[:3])

    gorulen = {}
    try:
        from PIL import Image
    except Exception:
        Image = None
    for i, s in enumerate(segs, 1):
        kesme_isareti(s.get("say", ""), f"sahne {i} say")
        kesme_eksik(s.get("caption", ""), f"sahne {i} altyazı")
        img = s.get("image") or {}
        loc = img.get("local")
        if not loc:
            hata(f"sahne {i}: görsel yok")
            continue
        p = os.path.join(KOK, loc)
        if not os.path.exists(p):
            hata(f"sahne {i}: dosya yok ({loc})")
            continue
        h = md5(p)
        if h in gorulen:
            _onay = (img.get("onay") or {}).get("tekrar")
            if _onay:
                uyari(f"sahne {i}: görsel sahne {gorulen[h]} ile aynı  [TEK1 onaylı: {_onay}]")
            else:
                hata(f"sahne {i}: görsel sahne {gorulen[h]} ile aynı (tekli olsun)")
        gorulen.setdefault(h, i)
        if h in diger:
            hata(f"sahne {i}: görsel #{diger[h]} bölümünde kullanılmış ({loc})")
        if img.get("fit") != "doldur":
            hata(f"sahne {i}: fit 'doldur' değil (küçük pencere olur)")
        if not (img.get("kaynak") or img.get("baslik")):
            uyari(f"sahne {i}: künye/kaynak boş")
        if Image:
            try:
                w, hgt = Image.open(p).size
                if w < 720:
                    uyari(f"sahne {i}: görsel küçük ({w}x{hgt}), bulanık görünebilir")
            except Exception:
                pass
        if "atatürk" in (img.get("baslik", "") + img.get("kaynak", "")).lower():
            uyari(f"sahne {i}: Atatürk görseli (az kullan)")
        icerik_kontrol(i, p, img, s)
    ad_kontrol(segs, no)
    yeni = [(f"sahne {i}", os.path.join(KOK, (s.get("image") or {}).get("local")))
            for i, s in enumerate(segs, 1)
            if (s.get("image") or {}).get("local") and os.path.exists(os.path.join(KOK, s["image"]["local"]))]
    benzerlik_kontrol(yeni, haric_onek=no + "_")
    onay_uygula(segs)


# ---------------- YÜKLEME SETİ ----------------
def set_kontrol(yol):
    t = open(yol, encoding="utf-8").read()
    alan = {}
    for m in re.finditer(r"^===\s*(\w+)\s*===\s*\n(.*?)(?=^===|\Z)", t, re.M | re.S):
        alan[m.group(1).upper()] = m.group(2).strip()
    gerekli = ["YT_BASLIK", "YT_ACIKLAMA", "YT_ETIKET", "YT_SABIT",
               "TT_ACIKLAMA", "TT_SABIT", "FBIG_ACIKLAMA", "IG_ACIKLAMA", "FBIG_SABIT"]  # X_ACIKLAMA çıkarıldı (TEK1 06.12.2026: X bırakıldı)
    for g in gerekli:
        if not alan.get(g):
            hata(f"{g} eksik (set tek seferde eksiksiz verilir)")
    for ad, v in alan.items():
        sabit = ad.endswith("_SABIT")
        if ad != "YT_ETIKET":
            kesme_eksik(v, ad)
        if not sabit and EMOJI.search(v):
            hata(f"{ad}: emoji var (sadece sabit yorumda serbest)")
        if "·" in v:
            hata(f"{ad}: '·' işareti var")
        if sabit:
            if v.count("?") != 1:
                hata(f"{ad}: tek soru olmalı ('?' sayısı {v.count('?')})")
            if LINK.search(v) or "kaynak" in v.lower():
                hata(f"{ad}: sabit yorumda kaynak/link olmaz")
            if len(v) > 120:
                uyari(f"{ad}: sabit yorum uzun ({len(v)} karakter)")
        if False and ad == "FB_SABIT":  # İPTAL TEK1 28.11 01:44
            hata("FB_SABIT: Yıldız satırı yok (TEK1 28.11.2026: FB sabit yorumu = soru + 'Bizi desteklemek isterseniz Yıldız gönderebilirsiniz ⭐')")
        if ad in ("TT_ACIKLAMA", "FBIG_ACIKLAMA", "IG_ACIKLAMA", "X_ACIKLAMA"):
            if LINK.search(v):
                hata(f"{ad}: link var")
            if CAGRI.search(v):
                hata(f"{ad}: çağrı kelimesi var ({CAGRI.search(v).group()})")
            if "kaynak" not in v.lower():
                hata(f"{ad}: kaynak listesi yok")
            if "youtube" in v.lower():
                hata(f"{ad}: 'kaynaklar YouTube'da' gibi yönlendirme olmaz")
        if ad == "YT_ACIKLAMA" and CAGRI.search(v):
            uyari(f"YT_ACIKLAMA: çağrı kelimesi var ({CAGRI.search(v).group()})")
    # FBIG_ACIKLAMA = Facebook metni (5 etiket, TEK1 22.11.2026); IG_ACIKLAMA = Instagram (5, IG sınırı)
    for ad, hedef in (("FBIG_ACIKLAMA", (5, 5)), ("IG_ACIKLAMA", (5, 5))):
        fb = alan.get(ad, "")
        if not fb:
            continue
        b, k = len(fb.encode()), len(fb)
        ne = len(re.findall(r"#\w+", fb))
        print(f"{ad}: {b} bayt, {k} karakter, {ne} etiket")
        if b > 355:
            hata(f"{ad} {b} bayt (en fazla 355; TEK1 11.12.2026 23:48 son karar)")
        if k < 200:
            uyari(f"{ad} {k} karakter (en az ~200 hedef)")
        if k >= 400:
            hata(f"{ad} {k} karakter (400 altı olmalı)")
        if not (hedef[0] <= ne <= hedef[1]):
            hata(f"{ad} {ne} etiket ({hedef[0]} olmalı)")
    if alan.get("X_ACIKLAMA"):
        uyari("X_ACIKLAMA: X bırakıldı (TEK1 06.12.2026), bu blok yeni sette olmaz; sil")
    yb = alan.get("YT_BASLIK", "")
    if yb and not re.search(r"#SıradanDeğil \d+$", yb):
        hata("YT_BASLIK biçimi '<cümle> #SıradanDeğil N' değil")
    if yb and len(yb) > 100:
        hata(f"YT_BASLIK {len(yb)} karakter (YouTube sınırı 100)")
    et = alan.get("YT_ETIKET", "")
    if et and len(et) > 500:
        hata(f"YT_ETIKET {len(et)} karakter (YouTube sınırı 500)")
    for ad in ("YT_ACIKLAMA", "TT_ACIKLAMA", "FBIG_ACIKLAMA"):
        v = alan.get(ad, "")
        if v and "CC BY" not in v and "Görseller" not in v:
            uyari(f"{ad}: görsel atfı satırı yok (CC BY/BY-SA görsel varsa ekle)")
    sorular = {alan.get(a, "").replace("👇", "").strip() for a in ("YT_SABIT", "TT_SABIT", "FBIG_SABIT")} - {""}
    if len(sorular) > 1:
        uyari("sabit yorumlar platformlar arasında farklı (kapanış sorusuyla aynı olmalı)")


def gorsel_kontrol(yollar):
    """Aday ya da kapak görsellerini sunmadan önce: python3 kontrol.py gorsel a.jpg b.jpg ..."""
    benzerlik_kontrol([(os.path.basename(y), y) for y in yollar])


# ---------------- HAZIR VİDEO (22.11.2026) ----------------
def video_kontrol(json_yol, mp4):
    """Üretilen videodan her sahnenin başı/ortası/sonu karesini alır; kenarlık, koyuluk ve kenardan taşma için
    tarar, tek panoya koyar. Pano GÖZLE de açılır: python3 kontrol.py video episodes/NNN_x.json NNN_x.mp4"""
    import subprocess, tempfile
    cv2 = _cv()
    if not cv2:
        return
    import numpy as np
    d = json.load(open(json_yol, encoding="utf-8"))
    kes = (d.get("dis_ses") or {}).get("kesimler") or []
    try:
        sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                                    capture_output=True, text=True).stdout.strip())
    except Exception:
        hata("video okunamadı (ffprobe)"); return
    if kes and abs(sure - kes[-1][-1][1]) > 2.5:
        uyari(f"video süresi {sure:.1f} sn, ses {kes[-1][-1][1]:.1f} sn")
    tmp = tempfile.mkdtemp()
    kareler = []
    for i, k in enumerate(kes, 1):
        a, b = k[0][0], k[-1][1]
        for oran in (0.12, 0.5, 0.88):
            ts = a + (b - a) * oran
            f = os.path.join(tmp, f"s{i:02d}_{int(oran*100)}.jpg")
            subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ts:.2f}", "-i", mp4, "-frames:v", "1", "-y", f])
            im = cv2.imread(f)
            if im is None:
                hata(f"sahne {i}: {ts:.1f}. sn karesi alınamadı"); continue
            k_ = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
            # altyazı ve etiket alt/yan kenarda olduğundan bant ölçümü üst kenar + iki yan kenarla yapılır
            g = cv2.cvtColor(k_, cv2.COLOR_BGR2GRAY).astype(np.float32)
            L = np.abs(cv2.Laplacian(g, cv2.CV_32F))
            # Ölçüm (#111): gri bantlı v5 karelerinde üst 0,7-1,3 ve alt (altyazının altı) 1,0-2,2; temiz v7'de en az biri ≥4,8.
            ust, alt = L[:48].mean(), L[400:470, 30:240].mean()
            sol, sag, orta = L[60:300, :24].mean(), L[60:300, -24:].mean(), L[120:300, 40:230].mean()
            e = min(3.0, 0.3 * orta)
            if (ust < e and alt < e) or (sol < e and sag < e):
                hata(f"sahne {i} ({ts:.1f}. sn): karede KENARLIK/BULANIK BANT (üst {ust:.1f}, alt {alt:.1f}, sol {sol:.1f}, sağ {sag:.1f})")
            if i == 1 and oran == 0.12 and g.mean() < 70:
                hata(f"açılış karesi koyu (parlaklık {g.mean():.0f})")
            kareler.append(k_)
    if kareler:
        sut = 9
        satir = (len(kareler) + sut - 1) // sut
        pano = np.full((satir * 484, sut * 274, 3), 255, np.uint8)
        for n, k_ in enumerate(kareler):
            r, c = divmod(n, sut)
            pano[r * 484:r * 484 + 480, c * 274:c * 274 + 270] = k_
        cik = os.path.splitext(mp4)[0] + "_pano.jpg"
        cv2.imwrite(cik, pano)
        print(f"kare panosu: {cik} (her sahne başı/ortası/sonu; GÖZLE aç: kenardan taşma, yarım yüz, sesle uyum)")
    # Kamera hareketi (TEK1 23.11.2026): sahne başı (%12) ile sonu (%88) karesi üst bölgede neredeyse aynıysa kamera duruyor
    for i in range(0, len(kareler) - 2, 3):
        a_, b_ = (cv2.cvtColor(kareler[i + j], cv2.COLOR_BGR2GRAY)[0:330].astype(np.float32) for j in (0, 2))
        fark = float(np.abs(a_ - b_).mean())
        if fark < 3:
            hata(f"sahne {i // 3 + 1}: kamera SABİT (baş-son farkı {fark:.1f}); hiz ver, yeniden üret")
    # Saniyede bir kare panosu (TEK1 23.11.2026: her videoda baştan sona kare kontrolü)
    fps_dir = os.path.join(tmp, "fps"); os.makedirs(fps_dir)
    subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", "fps=1,scale=180:320", os.path.join(fps_dir, "k%03d.jpg")])
    ks = sorted(os.listdir(fps_dir))
    for p_ in range(0, len(ks), 30):
        grup = [cv2.imread(os.path.join(fps_dir, k)) for k in ks[p_:p_ + 30]]
        pn = np.full((3 * 324, 10 * 184, 3), 255, np.uint8)
        for n, k_ in enumerate(grup):
            r, c = divmod(n, 10)
            pn[r * 324:r * 324 + 320, c * 184:c * 184 + 180] = k_
            cv2.putText(pn, str(p_ + n), (c * 184 + 4, r * 324 + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        f_ = os.path.splitext(mp4)[0] + f"_sn{p_ // 30 + 1}.jpg"
        cv2.imwrite(f_, pn)
        print(f"saniye panosu: {f_} ({p_}-{p_ + len(grup) - 1}. sn; GÖZLE aç)")
    # Ses ölçümü: patlama (clipping) ve uzun sessizlik
    r_ = subprocess.run(["ffmpeg", "-v", "info", "-i", mp4, "-af", "volumedetect,silencedetect=n=-45dB:d=1.5", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    import re as _re
    mx = _re.search(r"max_volume: (-?[\d.]+) dB", r_); mn = _re.search(r"mean_volume: (-?[\d.]+) dB", r_)
    if mx:
        print(f"ses: ortalama {mn.group(1) if mn else '?'} dB, tepe {mx.group(1)} dB")
        if float(mx.group(1)) > -0.3:
            uyari(f"ses tepe {mx.group(1)} dB: patlama (clipping) olabilir")
        if mn and float(mn.group(1)) < -30:
            uyari(f"ses ortalaması {mn.group(1)} dB: çok kısık")
    for s_ in _re.findall(r"silence_start: ([\d.]+)", r_):
        if 1.0 < float(s_) < sure - 3:
            uyari(f"{float(s_):.1f}. sn: 1,5 sn'den uzun sessizlik")


# ---------------- OKUMA DAMGASI (TEK1 10.12.2026: kuralları okuma zorunluluğu) ----------------
def damga_kontrol():
    import hashlib
    d = os.path.join(KOK, ".oturum_damga")
    if not os.path.exists(d):
        hata("KURALLAR OKUNMADI: önce `python3 oturum.py N` çalıştır (kuralları basar, damga yazar)"); return
    x = open(d).read().split()
    h = hashlib.md5()
    for f in ["KURAL_KARTI.md", "CLAUDE.md", "HAFIZA.md", "INCE_AYARLAR.md", "beceriler/yorum-cevapla/SKILL.md"]:  # oturum.py KURAL_DOSYALARI ile aynı olmalı (10.12.2026)
        p = os.path.join(KOK, f)
        if os.path.exists(p): h.update(open(p, "rb").read())
    if len(x) < 2 or x[1] != h.hexdigest()[:10]:
        hata("KURALLAR DEĞİŞTİ, son hâli okunmadı: `python3 oturum.py N` çalıştır (yeni kuralları basar)")
    # 1,5 SAAT (TEK1 10.12.2026 01:02): uzun sohbette eski kısımlar özetlenip kurallar unutulabilir -> en geç 1,5 saatte bir tazele
    elif len(x) >= 4:
        try:
            t = datetime.datetime.strptime(x[3], "%d.%m.%Y_%H:%M")
            simdi = datetime.datetime.utcnow() + datetime.timedelta(hours=3)
            if simdi - t > datetime.timedelta(minutes=90):
                hata(f"KURAL OKUMASI 1,5 SAATTEN ESKİ ({x[3]}): `python3 oturum.py N` çalıştır (kapıları ve değişen kuralları yeniden basar)")
        except ValueError:
            pass


# ---------------- ARAŞTIRMA KAPISI (TEK1 09.12.2026: Hesap 3 kaynakları açmadan "senaryoya geçeyim mi" dedi) ----------------
# "Senaryoya geçeyim mi?" ancak bu kapı OK ise sorulur. Senaryo dosyası da kapı OK olmadan yazılmaz (teslim bunu denetler).
def arastirma_kontrol(no):
    no = str(no).zfill(3); A = os.path.join(KOK, "arastirma")
    notlar = [f for f in glob.glob(os.path.join(A, no + "_*.md"))
              if not re.search(r"_(kaynak_tablosu|uc_kontrol(_v\d+)?|gorsel_plani?|sahne_listesi)\.md$", f)]
    if not notlar:
        hata(f"{no}: araştırma notu yok (arastirma/{no}_<konu>.md: en üstte özet + '## Doğrulama' tablosu)"); return
    t = open(notlar[0], encoding="utf-8").read()
    rd = os.path.join(A, no + "_raporlar")
    n_rapor = len(os.listdir(rd)) if os.path.isdir(rd) else 0
    if n_rapor < 2: hata(f"{no}: {no}_raporlar/ içinde {n_rapor} rapor var; TEK1'in verdiği raporlar kaydedilmeden doğrulama başlamaz")
    m = re.search(r"^##+ *Doğrulama.*?(?=^##? |\Z)", t, flags=re.S | re.M | re.I)
    if not m:
        hata(f"{no}: notta '## Doğrulama' bölümü yok (iddia | kaynak 1 | kaynak 2 | durum)"); return
    sat = [l for l in m.group(0).splitlines() if l.startswith("|") and not re.match(r"^\|[\s:-]+\|", l)][1:]
    tamam = [l for l in sat if re.search(r"okundu|okudum|doğrulandı|✓", l, re.I)]
    acik = [l for l in sat if re.search(r"okunmadı|bekliyor|doğrulanamadı|açılmadı|\?\s*\|", l, re.I) and not re.search(r"çıkar|alınmadı|girmez", l, re.I)]
    if len(tamam) < 5: hata(f"{no}: doğrulama tablosunda kendin okuduğun ('okundu') iddia {len(tamam)}; en az 5 gerekli")
    for l in acik[:8]: hata(f"{no}: açık iddia (okunmadı/bekliyor; ya doğrula ya 'çıkarıldı' yaz): {l[:110]}")
    v = re.search(r"^##+ *Vurucu.*?(?=^##? |\Z)", t, flags=re.S | re.M | re.I)
    if not v or len(re.findall(r"anahtar:", v.group(0), flags=re.I)) < 3:
        hata(f"{no}: notta '## Vurucu bilgiler' yok ya da 3'ten az (her satır: bilgi | anahtar: <senaryoda geçecek kelime>) (TEK1 10.12)")
    if not re.search(r"görsel", t[:1500], re.I): uyari(f"{no}: notun en üstünde görsel özeti yok (ARAŞTIRMA ÖZETİ EN ÜSTTE kuralı)")
    if re.search(r"tarama(sı)? henüz yapılmadı|görsel taraması yapılmadı", t[:1500], re.I): hata(f"{no}: görsel taraması yapılmadan 'senaryoya geçeyim mi' sorulmaz (TEK1 11.12 23:31); önce gorsel-arastirma + pano + tekrar kontrolü, sonra notun özetini güncelle")


# ---------------- ONAY ŞÜPHELİ (TEK1 14.12.2026 22:23 "Ekle") ----------------
# 14.12'de iki kez: "sesi veriyorum" görsel indirmeye, "Sıradaki içerik" konu+prompt'a onay sayıldı.
# DURUM.md'ye eklenen "ONAY NNN <iş>: TEK1 HH:MM "<söz>"" satırında söz işin adını taşımıyorsa UYARI.
# Seçenekli soru kartıyla gelen cevap (satırda "seçenekli soru") soru zaten işi adlandırdığı için geçer.
ONAY_ES_ANLAM = {
    "görsel": ["görsel", "resim", "fotoğraf", "pano", "tara", "indir"], "indir": ["indir", "görsel"],
    "senaryo": ["senaryo", "metin", "yaz"], "ses": ["ses", "seslendir"], "video": ["video", "üret", "render"],
    "set": ["set", "yükleme"], "kapak": ["kapak"], "konu": ["konu", "araştır", "geçerli", "bunu", "seç"],
    "araştırma": ["araştır", "prompt", "rapor"], "prompt": ["prompt", "araştır"], "yorum": ["yorum", "cevap", "gönder"],
    "planla": ["planla", "saat", "yayın", "zernio"], "yayın": ["yayın", "planla", "saat"],
}
def onay_supheli(satir, kayit="?"):
    m = re.match(r"\s*-?\s*ONAY\s+(\S+)\s+(.+?):\s*TEK1\s+(\d{1,2}:\d{2})\s*(.*)$", satir)
    if not m or "seçenekli soru" in satir: return
    is_ad, soz = m.group(2).lower(), m.group(4).lower()
    soz_t = re.findall(r"[\"“](.+?)[\"”]", soz); soz = soz_t[0] if soz_t else soz  # sadece TEK1'in ilk alıntılanan sözü (sonraki açıklama sayılmaz)
    anahtar = [k for k in ONAY_ES_ANLAM if k in is_ad]
    if not anahtar: return
    if any(w in soz for k in anahtar for w in ONAY_ES_ANLAM[k]): return
    # Kısa cevap ("geç", "2", "evet") doğrudan soruya verilmiş sayılır; başka işin adını taşıyan ya da uzun söz şüpheli.
    baska = [k for k in ONAY_ES_ANLAM if k not in anahtar and any(w in soz for w in ONAY_ES_ANLAM[k])]
    # "Sıradaki içerik" konu adayı ister; prompt/araştırma/görsel onayı değildir (14.12.2026 21:30 dersi)
    soru_soz = re.search(r"sıradaki|içerik ne|ne yapalım", soz)
    if baska or soru_soz or len(soz.split()) > 4:
        uyari(f"ONAY ŞÜPHELİ ({kayit}): '{m.group(2)[:50]}' işi için TEK1'in sözü işi adlandırmıyor: {soz[:70]} -> TEK1'e tek cümle sor (14.12.2026 dersi)")


# ---------------- GECE DENETİMİ (TEK1 09.12.2026: "başka zamanlarda yine yaparsanız") ----------------
# Son N saatin kayıtlarında bölüm işi var mı, DURUM'da TEK1 onay satırı var mı, senaryo kapısı geçmiş mi bakar.
def denetim_kontrol(saat):
    import subprocess
    bas = max(datetime.datetime.now() - datetime.timedelta(hours=int(saat)), datetime.datetime(2026, 12, 9, 20, 30))  # kural 09.12 20:30'da başladı
    log = subprocess.run(["git", "log", "--since=" + bas.strftime("%Y-%m-%d %H:%M"), "--format=@@%h|%ad|%s", "--date=format:%d.%m %H:%M", "--name-only"],
                         capture_output=True, text=True, cwd=KOK).stdout
    durum = open(os.path.join(KOK, "DURUM.md"), encoding="utf-8").read()
    isler = {}
    for blok in log.split("@@")[1:]:
        satir = [x for x in blok.strip().splitlines() if x.strip()]
        if not satir or "|" not in satir[0]: continue
        h, t, msg = satir[0].split("|", 2)
        for no in re.findall(r"^#(\d{3})\b", msg.strip())[:1]:  # sadece mesajın başındaki bölüm no (içte geçen eski bölüm sayılmaz)
            isler.setdefault(no, []).append((h, t, msg[:70], satir[1:]))
    # GİZLİ BİLGİ (TEK1 10.12.2026; depo herkese açık): eklenen satırlarda IBAN, telefon, TC no, e-posta
    fark = subprocess.run(["git", "log", "--since=" + bas.strftime("%Y-%m-%d %H:%M"), "-p", "--format=@@%h", "--no-color", "--", ".", ":!*.json", ":!*.jpg", ":!*.png", ":!*.mp3", ":!*.pdf"],
                          capture_output=True, text=True, cwd=KOK).stdout
    izinli = ("noreply@anthropic.com",)
    kayit = "?"
    for l in fark.splitlines():
        if l.startswith("@@") and not l.startswith("@@ "): kayit = l[2:]; continue
        if not l.startswith("+") or l.startswith("+++"): continue
        l = re.sub(r"https?://\S+|File:\S+|\b[\w-]+\.(jpe?g|png|tif|pdf|mp4)\b", " ", l)
        bul = []
        if re.search(r"\bTR\s?\d{2}(\s?\d{4}){5}\s?\d{2}\b", l): bul.append("IBAN")
        if re.search(r"(?<!\d)(\+90\s?)?0?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\d)", l): bul.append("telefon")
        if re.search(r"(?<![\d.])[1-9]\d{10}(?![\d.])", l) and "pause" not in l: bul.append("TC no olabilir (11 hane)")
        for e in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", l):
            if e not in izinli and not e.endswith("users.noreply.github.com"): bul.append("e-posta " + e)
        if bul: hata(f"GİZLİ BİLGİ? kayıt {kayit}: {', '.join(bul)} -> {l[1:90]}")
        onay_supheli(l[1:], kayit)
    if not isler: print("denetim: bu aralıkta bölüm işi yok")
    for no, kay in sorted(isler.items()):
        if not re.search(rf"ONAY {no}\b", durum):
            hata(f"#{no}: {len(kay)} kayıt var ({kay[-1][1]} '{kay[-1][2]}') ama DURUM.md'de 'ONAY {no}' satırı yok -> TEK1 onayı olmadan iş başlatılmış olabilir; TEK1'e sor")
        dosyalar = [f for k in kay for f in k[3]]
        if any(f.endswith(f"{no}_senaryo.txt") for f in dosyalar):
            onceki = list(hatalar); arastirma_kontrol(no)
            if len(hatalar) > len(onceki): hata(f"#{no}: senaryo yazılmış ama araştırma kapısı geçmiyor (yukarıdaki hatalar)")


# ---------------- KAPAK PROMPTU (TEK1 10.12.2026) ----------------
# Prompt arastirma/NNN_kapak_prompt.txt'ye yazılır; CLAUDE.md'deki şablonun sabit satırlarının hepsi aynen olmalı.
def kapak_kontrol(yol):
    p = open(yol, encoding="utf-8").read()
    c = open(os.path.join(KOK, "CLAUDE.md"), encoding="utf-8").read()
    # TikTok promptu (941x1672) ayrı şablonla denetlenir (TEK1 10.12.2026: yumuşak kenar dahil)
    tiktok = "941 x 1672" in p or "TİKTOK sürümünü" in p
    ad = "TİKTOK KAPAK ŞABLONU" if tiktok else "KAPAK TALİMAT ŞABLONU"
    i = c.find(ad); a = c.find("```", i); b = c.find("```", a + 3)
    if i < 0 or a < 0 or b < 0:
        hata(f"CLAUDE.md'de {ad} bulunamadı"); return
    if tiktok:
        print("   (TikTok kapak promptu: TİKTOK KAPAK ŞABLONU ile denetleniyor)")
        if "KENARLAR YUMUŞAK" not in p: hata("TikTok promptunda 'KENARLAR YUMUŞAK' paragrafı yok (TEK1 10.12.2026)")
        for s in ("0-270 px", "1402-1672 px"):
            if s not in p: hata(f"TikTok boşluğu eksik: {s}")
    sablon = c[a + 3:b]
    eksik = 0
    for l in sablon.splitlines():
        l = l.strip()
        if len(l) < 20 or "[" in l: continue
        if l not in p:
            eksik += 1
            if eksik <= 8: hata("şablon satırı eksik/değişmiş: " + l[:110])
    if eksik > 8: hata(f"... toplam {eksik} şablon satırı eksik")
    for k in re.findall(r"\[[A-ZÇĞİÖŞÜ][^\]]{2,60}\]", p):
        hata(f"doldurulmamış yer: {k}")
    if re.search(r"\b(\d+|iki|üç|dört|beş)\s+(gerçek\s+)?(fotoğraf|görsel)", p, re.I):
        hata("talimatta görsel sayısı yazılmış (TEK1 09.12.2026 19:29: görsel sayısı yazılmaz)")
    if not tiktok and not re.search(r"#[0-9A-Fa-f]{6}", p): hata("renk kodu (#RRGGBB) yok")
    if "kopyalanabilir formatta" not in p: hata("son satır 'Cevabını bana kopyalanabilir formatta ver.' yok")


# ---------------- TESLİM KAPISI (TEK1 09.12.2026: "hatalar kesin tekrarlanmasın") ----------------
# Tek komut, o bölümün bütün kontrollerini çalıştırır. Teslim mesajında son satır (TESLİM-NNN-...) AYNEN yazılır.
# Satır yoksa ya da HATA diyorsa TEK1 işi kabul etmez. Hesabın sözüne değil, aracın sonucuna güvenilir.
def teslim_kontrol(no, mp4=None):
    import subprocess, hashlib
    no = str(no).zfill(3); A = os.path.join(KOK, "arastirma")
    ep = sorted(glob.glob(os.path.join(KOK, "episodes", no + "_*.json")))
    adimlar = []
    sen = os.path.join(A, no + "_senaryo.txt")
    if os.path.exists(sen):
        adimlar.append(("arastirma", [no]))
        adimlar.append(("metin", [sen]))
    kt = os.path.join(A, no + "_kaynak_tablosu.md")
    if os.path.exists(kt): adimlar.append(("kaynak", [kt]))
    elif os.path.exists(sen): hata(f"{no}: senaryo var ama kaynak tablosu yok (arastirma/{no}_kaynak_tablosu.md)")
    if os.path.exists(sen) and not os.path.exists(os.path.join(A, no + "_uc_kontrol.md")):
        hata(f"{no}: 3 KONTROL dosyası yok (arastirma/{no}_uc_kontrol.md)")
    if ep: adimlar.append(("bolum", [ep[0]]))
    if ep and mp4: adimlar.append(("video", [ep[0], mp4]))
    elif ep: uyari(f"{no}: video kontrolü bu çağrıda yok (mp4 yolu verilmedi); video teslimi ise: kontrol.py teslim {no} <mp4>")
    st = os.path.join(A, "set" + no.lstrip("0") + ".txt")
    if not os.path.exists(st): st = os.path.join(A, "set" + no + ".txt")
    if os.path.exists(st): adimlar.append(("set", [st]))
    kp = os.path.join(A, no + "_kapak_prompt.txt")
    if os.path.exists(kp): adimlar.append(("kapak", [kp]))
    if not adimlar: hata(f"{no}: kontrol edilecek dosya bulunamadı")
    imza = hashlib.md5()
    for kom, arg in adimlar:
        r = subprocess.run([sys.executable, os.path.abspath(__file__), kom] + arg, capture_output=True, text=True, cwd=KOK)
        out = r.stdout + r.stderr
        son = [l for l in out.splitlines() if l.startswith("SONUÇ")]
        print(f"[{kom}] " + (son[-1] if son else "SONUÇ yok (çalışmadı?)"))
        for l in out.splitlines():
            if l.startswith("HATA"): hata(f"[{kom}] " + l[7:].strip())
        if not son: hata(f"[{kom}] çalışmadı: " + out.strip()[-200:])
        # Sık atlanan kuralları teslimde sertleştir (uyarı değil engel):
        for l in out.splitlines():
            m = re.search(r"görsel ([\d.]+) sn ekranda", l)
            if m and float(m.group(1)) > 8.0 and "TEK1 onaylı" not in l:
                hata(f"[{kom}] " + l[7:].strip() + " (teslimde 8 sn üstü görsel yasak)")
        for f in arg:
            if os.path.isfile(str(f)) and not str(f).endswith(".mp4"): imza.update(open(f, "rb").read())
    if os.path.exists(st) and "=== X_ACIKLAMA ===" in open(st, encoding="utf-8").read():
        hata(f"{no}: sette X_ACIKLAMA var; X 06.12.2026'da bırakıldı")
    return imza.hexdigest()[:6]


def main():
    if len(sys.argv) >= 3 and sys.argv[1] in ("teslim", "arastirma", "fikir", "kapak", "metin", "set", "bolum"):
        damga_kontrol()
    if len(sys.argv) in (3, 4) and sys.argv[1] == "teslim":
        im = teslim_kontrol(sys.argv[2], sys.argv[3] if len(sys.argv) == 4 else None)
        for m in hatalar: print("HATA  :", m)
        for m in uyarilar: print("UYARI :", m)
        no = sys.argv[2].zfill(3)
        print(f"TESLİM-{no}-" + ("OK-" + im if not hatalar else f"HATA-{len(hatalar)}") + "   <- bu satırı teslim mesajına AYNEN yaz")
        sys.exit(1 if hatalar else 0)
    if len(sys.argv) >= 3 and sys.argv[1] == "gorsel":
        gorsel_kontrol(sys.argv[2:])
    elif len(sys.argv) == 4 and sys.argv[1] == "video":
        video_kontrol(sys.argv[2], sys.argv[3])
    elif len(sys.argv) != 3 or sys.argv[1] not in ("metin", "bolum", "set", "kaynak", "fikir", "arastirma", "denetim", "kapak"):
        print(__doc__)
        sys.exit(2)
    else:
        {"metin": metin_kontrol, "bolum": bolum_kontrol, "set": set_kontrol,
         "kaynak": kaynak_kontrol, "fikir": fikir_kontrol, "arastirma": arastirma_kontrol, "denetim": denetim_kontrol, "kapak": kapak_kontrol}[sys.argv[1]](sys.argv[2])
    for m in hatalar:
        print("HATA  :", m)
    for m in uyarilar:
        print("UYARI :", m)
    print(f"SONUÇ: {len(hatalar)} hata, {len(uyarilar)} uyarı"
          + (" -> TESLİM EDİLEBİLİR" if not hatalar else " -> DÜZELTMEDEN TESLİM ETME"))
    sys.exit(1 if hatalar else 0)


if __name__ == "__main__":
    main()
