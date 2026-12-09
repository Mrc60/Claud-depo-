#!/usr/bin/env python3
"""Oturum başı tek komut (iki hesap için ortak; 03.12.2026, TEK1 onayı).

Kullanım:
  python3 oturum.py 3        # Hesap 3 oturum başı  (2 = Hesap 2; 1 = eski Hesap 1)
  python3 oturum.py saat     # sadece İstanbul saati (rapor başlığı için; TAHMİN ETME)

Yaptıkları:
  1. git pull
  2. İstanbul saatini sistemden yazar (rapor başlığında bunu kullan)
  3. MESAJLAR.md'de son 3 günde sana yazılmış ve '-> Hesap N: okundu' işareti olmayan notlar
  4. DURUM.md'nin üst kısmı
  5. Diğer hesabın son 24 saatteki kayıtları (karşılıklı denetim için)
  6. main'e gönderilmemiş kendi kayıtların
  7. Okunacak dosyalar listesi (CLAUDE.md 2a + CALISMA_YONTEMI 0. adım)
"""
import datetime
import os
import re
import subprocess
import sys
from zoneinfo import ZoneInfo

# Hesap 3, Hesap 1'in yerine geçti (TEK1, 06.12.2026): Hesap 1'e yazılan notlar Hesap 3'ün de,
# Hesap 2 denetimde hem "Hesap: 1" hem "Hesap: 3" kayıtlarını görür.
BEN_DESEN = {"1": "1", "2": "2", "3": "[13]"}
DIGER_DESEN = {"1": "2", "2": "[13]", "3": "2"}
DIGER_AD = {"1": "2", "2": "1/3", "3": "2"}

KOK = os.path.dirname(os.path.abspath(__file__))
OKU = ["CLAUDE.md", "CALISMA_YONTEMI.md", "HAFIZA.md", "hafiza_hesap3.md", "INCE_AYARLAR.md", "DURUM.md", "MESAJLAR.md", "DEVIR.md"]


def saat():
    return datetime.datetime.now(ZoneInfo("Europe/Istanbul")).strftime("%d.%m.%Y %H:%M")


def git(*a):
    r = subprocess.run(["git", "-C", KOK, *a], capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()


def okunmamis(ben):
    yol = os.path.join(KOK, "MESAJLAR.md")
    if not os.path.exists(yol):
        return []
    t = open(yol, encoding="utf-8").read()
    bolumler = re.split(r"(?m)^(?=## )", t)
    sonuc = []
    for b in bolumler:
        bas = b.split("\n", 1)[0]
        if not bas.startswith("## ") or not re.search(rf"→\s*Hesap {BEN_DESEN[ben]}\b", bas):
            continue
        if re.search(rf"->\s*Hesap {BEN_DESEN[ben]}\b[^\n]*(okundu|yapıldı|cevapland)", b, re.I):
            continue
        tm = re.search(r"(\d{2})\.(\d{2})\.(\d{4})", bas)
        if tm:
            gun = datetime.datetime(int(tm.group(3)), int(tm.group(2)), int(tm.group(1)), tzinfo=ZoneInfo("Europe/Istanbul"))
            if datetime.datetime.now(ZoneInfo("Europe/Istanbul")) - gun > datetime.timedelta(days=3):
                continue
        govde = [x for x in b.split("\n")[1:] if x.strip()][:4]
        sonuc.append((bas, govde))
    return sonuc


def diger_kayitlar(diger):
    cikti = git("log", "--since=24.hours", "--format=%x1e%h|%ad|%s%n%b", "--date=format:%d.%m %H:%M")
    sonuc = []
    for k in cikti.split("\x1e"):
        if not k.strip():
            continue
        ilk, _, govde = k.partition("\n")
        if re.search(rf"(?m)^Hesap:\s*{diger}\s*$", govde):
            sonuc.append(ilk.replace("|", "  ", 2))
    return sonuc


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "saat":
        print(saat())
        return
    if len(sys.argv) != 2 or sys.argv[1] not in ("1", "2", "3"):
        print(__doc__)
        sys.exit(2)
    ben = sys.argv[1]
    diger = DIGER_DESEN[ben]
    print("git pull:", git("pull", "-q", "--rebase") or "tamam")
    print(f"\nSAAT (İstanbul): {saat()}  -> rapor başlığına bunu yaz, tahmin etme")

    m = okunmamis(ben)
    print(f"\n== MESAJLAR: Hesap {ben}'e yazılmış, okundu işareti olmayan (son 3 gün): {len(m)}")
    for bas, govde in m:
        print(bas)
        for x in govde:
            print("   ", x[:160])
    if m:
        print(f"   (okuyunca bölümün altına '-> Hesap {ben}: okundu (tarih)' yaz)")

    print("\n== DURUM.md (üst)")
    yol = os.path.join(KOK, "DURUM.md")
    if os.path.exists(yol):
        for x in open(yol, encoding="utf-8").read().split("\n")[:8]:
            print("  ", x[:200])

    k = diger_kayitlar(diger)
    print(f"\n== Hesap {DIGER_AD[ben]}'nin son 24 saatteki kayıtları: {len(k)} (denetle: kaynak, senaryo, set, yorum, defter)")
    for x in k[:25]:
        print("  ", x[:150])

    bekleyen = git("log", "--oneline", "origin/main..HEAD")
    print("\n== main'e gönderilmemiş kayıt:", bekleyen if bekleyen else "yok")
    durum = git("status", "--short", "-uno")
    if durum:
        print("== kaydedilmemiş değişiklik:\n" + durum[:600])

    print("\n== Şimdi oku (işaretle):")
    for f in OKU:
        p = os.path.join(KOK, f)
        n = sum(1 for _ in open(p, encoding="utf-8")) if os.path.exists(p) else 0
        print(f"   [ ] {f} ({n} satır)" if n else f"   [ ] {f} (YOK)")
    print("   [ ] yorum işi varsa: beceriler/yorum-cevapla/SKILL.md + INCE_AYARLAR.md bölüm E")
    print("\n== KAPILAR (TEK1 09.12.2026, her oturumda; atlanırsa gece denetimi yakalar):")
    print("   1. İş başlatmadan önce DURUM.md'ye: ONAY NNN <iş>: TEK1 HH:MM \"<TEK1'in sözü>\"  (söz yoksa iş YOK)")
    print("   2. Konu önermeden: python3 kontrol.py fikir fikirler.txt")
    print("   3. 'Senaryoya geçeyim mi' / senaryo yazmadan: python3 kontrol.py arastirma NNN  -> 0 HATA")
    print("   4. TEK1'e her teslimde: python3 kontrol.py teslim NNN [mp4]  -> son satır AYNEN mesaja")
    print("   5. Görsel/tekrar kararı dosya adıyla verilmez; panoda göz + kontrol.py sonucu")
    kart = os.path.join(KOK, "KURAL_KARTI.md")
    if os.path.exists(kart):
        print("\n== KURAL KARTI (TEK1 10.12.2026: her oturumda okunur; ayrıntı CLAUDE.md'de):")
        for x in open(kart, encoding="utf-8").read().split("\n"):
            if x.strip(): print("   " + x)
    else:
        print("\n== KURAL KARTI YOK! (KURAL_KARTI.md bulunamadı, TEK1'e söyle)")
    okuma(ben)
    bellek_notlari(ben)


# ---------------- OKUMA ZORUNLULUĞU (TEK1 10.12.2026) ----------------
# Kurallar ekrana basılır (hesabın önüne gelir = okunur), sonra damga yazılır. kontrol.py'nin
# kapıları (teslim, arastirma, fikir, kapak, metin) damga yoksa ya da kurallar damgadan sonra
# değiştiyse HATA verir: "önce python3 oturum.py N".
KURAL_DOSYALARI = ["KURAL_KARTI.md", "CLAUDE.md", "HAFIZA.md", "INCE_AYARLAR.md", "beceriler/yorum-cevapla/SKILL.md"]
DAMGA = os.path.join(KOK, ".oturum_damga")


def kural_ozeti():
    import hashlib
    h = hashlib.md5()
    for f in KURAL_DOSYALARI:
        p = os.path.join(KOK, f)
        if os.path.exists(p): h.update(open(p, "rb").read())
    return h.hexdigest()[:10]


def okuma(ben):
    eski = open(DAMGA).read().split() if os.path.exists(DAMGA) else []
    if eski and len(eski) >= 3:
        aralik = [eski[2] + "..HEAD"]
        print("\n== SON OKUMADAN BU YANA DEĞİŞEN KURALLAR (hepsini oku ve uygula):")
    else:
        aralik = ["--since=2 days ago"]
        print("\n== SON 2 GÜNDE EKLENEN/DEĞİŞEN KURALLAR (ilk okuma; dosyaların tamamını da oku):")
    r = subprocess.run(["git", "log", *aralik, "-p", "--format=@@ %h %ad %s", "--date=format:%d.%m %H:%M", "--no-color", "--"] + KURAL_DOSYALARI,
                       capture_output=True, text=True, cwd=KOK).stdout
    yeni = [l[1:].strip() for l in r.splitlines() if l.startswith("+") and not l.startswith("+++") and len(l.strip()) > 3]
    # Sadece dosyalarda HÂLÂ duran satırlar basılır (aynı kuralın eski sürümleri tekrar basılmaz)
    simdi = "\n".join(open(os.path.join(KOK, f), encoding="utf-8").read() for f in KURAL_DOSYALARI if os.path.exists(os.path.join(KOK, f)))
    gor = set(); n = 0
    for l in yeni:
        if l in gor or l not in simdi: continue
        gor.add(l); n += 1
        print("   +", l[:900])
    if not n: print("   (değişiklik yok)")
    bas = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=KOK).stdout.strip()
    open(DAMGA, "w").write(f"{ben} {kural_ozeti()} {bas} {datetime.datetime.now(ZoneInfo('Europe/Istanbul')).strftime('%d.%m.%Y_%H:%M')}\n")
    print(f"== Okuma damgası yazıldı (Hesap {ben}). Kurallar değişirse kapılar seni yeniden buraya gönderir.")


def bellek_notlari(ben):
    """TEK1 10.12.2026: yeni kural her hesabın kendi belleğine geçer. Bu hesabın henüz geçirmediği
    'BELLEĞE GEÇİR' notlarını basar; geçirince notun altına '-> Hesap N belleğe geçirdi' yazılır."""
    yol = os.path.join(KOK, "MESAJLAR.md")
    if not os.path.exists(yol): return
    sat = open(yol, encoding="utf-8").read().splitlines()
    acik = []
    for i, l in enumerate(sat):
        if "BELLEĞE GEÇİR" not in l or not l.lstrip().startswith("- "): continue
        if f"(Hesap {ben} →" in l: continue  # notu bu hesap yazdı
        blok = [l]
        for m in sat[i + 1:]:
            if m.lstrip().startswith("- ") and not m.lstrip().startswith("- ->"): break
            blok.append(m)
        if not any(f"Hesap {ben} belleğe geçirdi" in b for b in blok):
            acik.append(l.strip())
    print("\n== BELLEĞE GEÇİRİLMEMİŞ NOTLAR (Hesap %s):" % ben)
    if not acik:
        print("   (yok)"); return
    for l in acik:
        print("   🟥", l[:900])
    print("   → Her maddeyi kendi belleğine geçir (eski satırı yan yana göstererek sil), notun altına "
          f"'-> Hesap {ben} belleğe geçirdi' yaz, main'e gönder.")


if __name__ == "__main__":
    main()
