"""İkinci kanal soru videosu: 3 soru, 3 şık, 5 sn geri sayım, seslendirme.
Kullanım: python3 quiz_render.py SES_KLASORU CIKTI.mp4 [onizleme]
SES_KLASORU: quiz_ses.py çıktısı (giris.wav, s1.wav, c1.wav ... kapanis.wav, sureler.json)"""
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
SES, CIKTI = sys.argv[1], sys.argv[2]
ONIZ = len(sys.argv) > 3
FD = "/usr/share/fonts/truetype/google-fonts/"
def F(ad, s): return ImageFont.truetype(FD + f"Poppins-{ad}.ttf", s)

SORULAR = [
    {"etiket": "ATASÖZÜ", "soru": "Atasözünü tamamla:\nAğaç ne zaman eğilir?",
     "siklar": ["Yaşken", "Kuruyken", "Büyükken"], "dogru": 0,
     "aciklama": "Ağaç yaşken eğilir.\nİnsan da küçükken eğitilir."},
    {"etiket": "HAYVANLAR", "soru": "Bal arısının kaç\nkanadı var?",
     "siklar": ["2", "4", "6"], "dogru": 1,
     "aciklama": "Ön ve arka kanatlar uçarken\nminik çengellerle kenetlenir."},
    {"etiket": "HERKES YANLIŞ BİLİYOR", "soru": "Japon balığının hafızası\nne kadar sürer?",
     "siklar": ["3 saniye", "Birkaç dakika", "Aylarca"], "dogru": 2,
     "aciklama": "\"3 saniye\" bir efsane.\nÖğrendiğini aylarca hatırlar."},
]
SAY = 5.0  # geri sayım

sure = json.load(open(os.path.join(SES, "sureler.json")))
def wav(ad):
    with wave.open(os.path.join(SES, ad + ".wav")) as w:
        sr = w.getframerate(); d = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return sr, d

# --- zaman çizelgesi ---
t = 0.0; plan = []  # (tür, başlangıç, bitiş, veri)
ses_yer = []        # (ad, başlangıç)
g = max(2.6, sure["giris"] + 0.4); ses_yer.append(("giris", 0.2)); plan.append(("giris", 0, g, None)); t = g
for i, q in enumerate(SORULAR, 1):
    qs = t; ses_yer.append((f"s{i}", t + 0.3)); okuma = sure[f"s{i}"] + 0.5
    sayac = qs + okuma; cevap = sayac + SAY
    son = cevap + sure[f"c{i}"] + 1.0
    ses_yer.append((f"c{i}", cevap + 0.4))
    plan.append(("soru", qs, son, dict(q=q, n=i, okuma_son=sayac, cevap=cevap)))
    t = son
k = sure["kapanis"] + 1.8; ses_yer.append(("kapanis", t + 0.2)); plan.append(("kapanis", t, t + k, None)); T = t + k

# --- ses izleri: konuşma, efekt, müzik ayrı; sonra ffmpeg ile işlenip karıştırılır ---
SR = 24000
N = int((T + 0.5) * SR)
konusma = np.zeros(N, dtype=np.float32); efekt = np.zeros(N, dtype=np.float32)
def ekle(iz, d, bas, kazanc=1.0):
    i = int(bas * SR); iz[i:i + len(d)] += d[:len(iz) - i] * kazanc
for ad, bas in ses_yer:
    sr, d = wav(ad); assert sr == SR; ekle(konusma, d, bas)
def ton(f, sure_, kazanc, sonum=30, sr=SR):
    x = np.arange(int(sure_ * sr)) / sr
    return np.sin(2 * np.pi * f * x) * np.exp(-x * sonum) * kazanc
for _, bas, _, v in [p for p in plan if p[0] == "soru"]:
    for s in range(int(SAY)):
        ekle(efekt, ton(1400 if s < 3 else 1800, 0.08, 0.25, 40), v["okuma_son"] + s)
    ekle(efekt, ton(880, 0.6, 0.25, 6) + ton(1320, 0.6, 0.18, 6), v["cevap"])

def muzik(dur, sr=44100):
    """Hafif, neşeli fon (kodla üretilir, telifsiz): C-G-Am-F, yumuşak pad + pluck arpej + hafif vuruş, ~108 bpm."""
    n = int(dur * sr); t = np.arange(n) / sr; m = np.zeros(n)
    akor = [[48, 60, 64, 67], [43, 59, 62, 67], [45, 57, 60, 64], [41, 57, 60, 65]]
    vurus = 60 / 108; bar = vurus * 4
    for b in range(int(dur / bar) + 1):
        s0 = int(b * bar * sr)
        if s0 >= n: break
        s1 = int(min(dur, (b + 1) * bar + 0.4) * sr); tt = t[s0:s1] - b * bar
        env = np.minimum(1, tt / 0.5) * np.exp(-np.maximum(0, tt - bar) * 4)
        for nota in akor[b % 4]:
            fq = 440 * 2 ** ((nota - 69) / 12)
            m[s0:s1] += env * (np.sin(2 * np.pi * fq * tt) + 0.2 * np.sin(4 * np.pi * fq * tt)) * 0.03
        for k in range(8):  # sekizlik arpej
            nota = akor[b % 4][1 + k % 3] + 12
            p0 = s0 + int(k * vurus / 2 * sr); ln = int(0.35 * sr)
            if p0 + ln > n: continue
            pt = np.arange(ln) / sr; fq = 440 * 2 ** ((nota - 69) / 12)
            m[p0:p0 + ln] += np.sin(2 * np.pi * fq * pt) * np.exp(-pt * 9) * 0.045
        for k in range(4):  # yumuşak vuruş
            p0 = s0 + int(k * vurus * sr); ln = int(0.18 * sr)
            if p0 + ln > n: continue
            pt = np.arange(ln) / sr
            m[p0:p0 + ln] += np.sin(2 * np.pi * (55 + 60 * np.exp(-pt * 30)) * pt) * np.exp(-pt * 18) * 0.12
    fade = np.minimum(1, np.minimum(t / 1.0, (dur - t) / 2.0))
    return np.clip(m * fade, -1, 1)

os.makedirs("/tmp/quiz", exist_ok=True)
def yaz(ad, d, sr):
    with wave.open(f"/tmp/quiz/{ad}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(d, -1, 1) * 32767).astype(np.int16).tobytes())
yaz("konusma", konusma, SR); yaz("efekt", efekt, SR); yaz("muzik", muzik(T + 0.5), 44100)
# Konuşma: alt uğultu temizliği, hafif netlik (3 kHz), sıkıştırma; müzik konuşma varken kısılır; sonuç -14 LUFS
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/quiz/konusma.wav", "-i", "/tmp/quiz/muzik.wav", "-i", "/tmp/quiz/efekt.wav",
    "-filter_complex",
    "[0:a]aresample=48000,highpass=f=80,equalizer=f=200:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,"
    "acompressor=threshold=-20dB:ratio=3:attack=5:release=120,volume=1.5,asplit=2[v][vsc];"
    "[1:a]aresample=48000,volume=0.5[m];[m][vsc]sidechaincompress=threshold=0.03:ratio=6:release=350[md];"
    "[2:a]aresample=48000,volume=0.9[e];"
    "[v][md][e]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
    "-map", "[a]", "-ar", "48000", "/tmp/quiz/iz.wav"], check=True)

# --- görsel ---
LAC = (14, 20, 48); SARI = (255, 200, 60); YESIL = (46, 204, 113); KIR = (231, 76, 60); BEYAZ = (245, 245, 250)
def arka(tt):
    im = Image.new("RGB", (W, H), LAC); g = Image.new("RGB", (W // 4, H // 4), LAC); d = ImageDraw.Draw(g)
    for cx, cy, r, renk, hz in [(0.2, 0.25, 0.45, (110, 60, 200), 0.11), (0.85, 0.7, 0.5, (20, 170, 180), 0.08), (0.5, 0.95, 0.4, (60, 80, 200), 0.13)]:
        x = (cx + 0.08 * math.sin(tt * hz * 2 * math.pi)) * W / 4; y = (cy + 0.05 * math.cos(tt * hz * 2 * math.pi)) * H / 4; rr = r * W / 4
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=renk)
    return g.filter(ImageFilter.GaussianBlur(60)).resize((W, H), Image.BILINEAR)
_ARKA = {}
def arka_k(tt):  # her 1/10 sn bir yeni arka plan (hız için)
    k = round(tt * 10) / 10
    if k not in _ARKA:
        if len(_ARKA) > 4: _ARKA.clear()
        _ARKA[k] = arka(k)
    return _ARKA[k].copy()

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def ortala(d, y, yazi, font, renk, aralik=12):
    for satir in yazi.split("\n"):
        w_ = d.textbbox((0, 0), satir, font=font)[2]; d.text(((W - w_) / 2, y), satir, font=font, fill=renk)
        y += font.size + aralik
    return y
def rgba(c, a): return c + (int(255 * a),)

def kare(tt):
    im = arka_k(tt).convert("RGBA"); L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    for tur, bas, bit, v in plan:
        if not (bas <= tt < bit): continue
        lt = tt - bas
        if tur == "giris":
            a = ease(lt / 0.6); s = int(260 * (0.7 + 0.3 * a))
            ortala(d, 620, "3 SORU", F("Bold", s), rgba(SARI, a))
            ortala(d, 980, "Kaçını bilirsin?", F("Medium", 78), rgba(BEYAZ, ease((lt - 0.4) / 0.6)))
        elif tur == "kapanis":
            a = ease(lt / 0.6)
            ortala(d, 700, "Kaç doğru\nyaptın?", F("Bold", 130), rgba(SARI, a), 20)
            ortala(d, 1080, "Puanını yorumlara yaz!", F("Medium", 70), rgba(BEYAZ, ease((lt - 0.5) / 0.6)))
        else:
            q, n = v["q"], v["n"]; a = ease(lt / 0.5)
            # üst bilgi
            ortala(d, 200, f"SORU {n}/3", F("Bold", 64), rgba(SARI, a))
            et = q["etiket"]; ef = F("Medium", 40); ew = d.textbbox((0, 0), et, font=ef)[2]
            d.rounded_rectangle([(W - ew) / 2 - 30, 300, (W + ew) / 2 + 30, 370], 35, fill=rgba((255, 255, 255), 0.12 * a))
            d.text(((W - ew) / 2, 308), et, font=ef, fill=rgba(BEYAZ, a))
            # soru kartı
            d.rounded_rectangle([70, 430, W - 70, 760], 40, fill=rgba((255, 255, 255), 0.10 * a), outline=rgba((255, 255, 255), 0.25 * a), width=3)
            satir = q["soru"].count("\n") + 1; sf = F("Bold", 70)
            ortala(d, 595 - satir * (sf.size + 12) / 2, q["soru"], sf, rgba(BEYAZ, a))
            # şıklar
            cevap_t = tt - v["cevap"]; acik = cevap_t >= 0
            for j, sik in enumerate(q["siklar"]):
                gir = ease((lt - 0.6 - j * 0.45) / 0.4)
                if gir <= 0: continue
                y0 = 850 + j * 190; x_kay = int((1 - gir) * 120)
                renk, kenar, ya = (255, 255, 255), (255, 255, 255), 0.13
                harf_renk = SARI
                if acik:
                    if j == q["dogru"]: renk, ya, kenar, harf_renk = YESIL, 0.85, YESIL, BEYAZ
                    else: ya = 0.05; gir *= 0.45
                d.rounded_rectangle([90 + x_kay, y0, W - 90 + x_kay, y0 + 150], 75, fill=rgba(renk, ya), outline=rgba(kenar, 0.35 * gir), width=3)
                d.text((150 + x_kay, y0 + 33), "ABC"[j], font=F("Bold", 64), fill=rgba(harf_renk, gir))
                d.text((260 + x_kay, y0 + 37), sik, font=F("Medium", 62), fill=rgba(BEYAZ, gir))
            # geri sayım halkası
            say_t = tt - v["okuma_son"]
            if 0 <= say_t < SAY:
                kalan = SAY - say_t; cx, cy, r = W // 2, 1560, 95
                renk = KIR if kalan <= 2 else SARI
                d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba((255, 255, 255), 0.15), width=14)
                d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * kalan / SAY, fill=rgba(renk, 1), width=14)
                sn = str(math.ceil(kalan)); nf = F("Bold", 96); nw = d.textbbox((0, 0), sn, font=nf)[2]
                d.text((cx - nw / 2, cy - 72), sn, font=nf, fill=rgba(BEYAZ, 1))
            if acik:
                ortala(d, 1480, q["aciklama"], F("Medium", 52), rgba(BEYAZ, ease(cevap_t / 0.5)), 10)
            # kısa geçiş kararması
            if bit - tt < 0.3: L.alpha_composite(Image.new("RGBA", (W, H), (14, 20, 48, int(255 * (1 - (bit - tt) / 0.3)))))
    im.alpha_composite(L)
    return im.convert("RGB")

if ONIZ:
    zaman = [1.0] + [p[1] + x for p in plan if p[0] == "soru" for x in (1.5, p[3]["okuma_son"] - p[1] + 1, p[3]["cevap"] - p[1] + 1.5)] + [T - 1]
    ims = [kare(z).resize((270, 480)) for z in zaman]
    P = Image.new("RGB", (270 * len(ims), 480))
    for i, x in enumerate(ims): P.paste(x, (i * 270, 0))
    P.save(CIKTI); print("önizleme", CIKTI, "süre", round(T, 1)); sys.exit()

p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", "/tmp/quiz/iz.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                      "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", CIKTI], stdin=subprocess.PIPE)
for f in range(int(T * FPS)):
    p.stdin.write(kare(f / FPS).tobytes())
p.stdin.close(); p.wait(); print("video", CIKTI, "süre", round(T, 1))
