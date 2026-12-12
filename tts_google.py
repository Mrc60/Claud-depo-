"""Seslendirme (Google Cloud Text-to-Speech, Chirp 3 HD Türkçe).

Her segmenti ayrı seslendirir, süreleri timeline.json'a, birleşik sesi voice.wav'a yazar.
Kullanım: python3 tts_google.py episodes/001_kolonya.json build/001
Ortam değişkenleri:
  GOOGLE_TTS_API_KEY  (zorunlu)  Google Cloud API anahtarı
  TTS_VOICE           (isteğe bağlı) tüm bölümler için tek ses zorlar; boşsa kanal ses düzeni
  TTS_RATE            (isteğe bağlı) konuşma hızı, varsayılan 0.97 (bölümde "hiz" ile değiştirilebilir)
"""
import base64, io, json, os, re, subprocess, sys, time, wave
import requests

KEY = os.environ.get("GOOGLE_TTS_API_KEY", "")

# Kanalın ses düzeni (TEK1'in seçimi):
#   ana   = 23 Sadachbia (erkek, öncelikli)
#   erkek2 = 11 Enceladus, erkek3 = 20 Puck (ara sıra)
#   kadin = 14 Gacrux (ara sıra, konuya uygun bölümlerde)
SESLER = {"ana": "tr-TR-Chirp3-HD-Sadachbia", "erkek2": "tr-TR-Chirp3-HD-Enceladus",
          "erkek3": "tr-TR-Chirp3-HD-Puck", "kadin": "tr-TR-Chirp3-HD-Gacrux"}

def pick_voice(ep):
    # 1) Bölüm dosyasında "voice" varsa o (ör. "kadin" ya da tam ses adı)
    v = ep.get("voice")
    if v: return SESLER.get(v, v)
    # 2) Yoksa 10 bölümlük düzen: 7 ana, 1'er erkek2 / erkek3 / kadın
    n = int(ep.get("episode", 1)) % 10
    return {4: SESLER["erkek2"], 7: SESLER["erkek3"], 0: SESLER["kadin"]}.get(n, SESLER["ana"])
RATE = float(os.environ.get("TTS_RATE", "0.97"))  # TEK1: acele etmeden, biraz yavaş
URL = "https://texttospeech.googleapis.com/v1/text:synthesize"
GAP = 0.34
SR = 24000

from sayilar import temizle as clean  # kesme işareti + sayıları yazıya çevirir

def synth(text):
    body = {"input": {"text": clean(text)},
            "voice": {"languageCode": "tr-TR", "name": VOICE},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": SR, "speakingRate": RATE}}
    for attempt in range(4):
        r = requests.post(URL, params={"key": KEY}, json=body, timeout=60)
        if r.status_code == 200:
            return base64.b64decode(r.json()["audioContent"])
        if r.status_code in (429, 500, 503):
            time.sleep(2 ** attempt); continue
        sys.exit(f"Google TTS hatası {r.status_code}: {r.text[:400]}")
    sys.exit("Google TTS: tekrar denemeler başarısız")

ep = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
VOICE = os.environ.get("TTS_VOICE") or pick_voice(ep)
RATE = float(ep.get("hiz", RATE))

# Kanal kuralı (TEK1): kapanış kibar ve nazik olmalı; videoya göre yazılmış bir soru,
# yorum daveti, takip ve beğeni ricası içermeli. Eksikse video üretilmez.
# İstisna: TEK1 bir bölümde kapanışı bilerek kısaltırsa bölüm JSON'una "kapanis_kontrol_atla": true yazılır (ilk kez #111, 21.11.2026).
if ep["segments"] and not ep.get("kapanis_kontrol_atla"):
    son = " ".join(s["say"] for s in ep["segments"][-3:]).lower()  # kapanış üç sahneye bölünebilir
    # ŞEHİTLİ VİDEO (TEK1 12.12.2026 17:53): beğeni/takip istenmez, sadece soru + yorum daveti aranır
    sehitli = any("şehit" in s["say"].lower() for s in ep["segments"])
    kosul = [("soru (?)", "?" in son), ("yorum daveti", "yorum" in son)]
    if not sehitli: kosul += [("takip ricası", "takip" in son), ("beğeni ricası", "beğen" in son)]
    eksik = [ad for ad, ok in kosul if not ok]
    if eksik:
        sys.exit("HATA: kapanış sahnesinde eksik: " + ", ".join(eksik) +
                 ". Kibar bir kapanış yazın (ör. 'Peki size soruyorum, değerli izleyicilerimiz... "
                 "Yorumlarda buluşalım. Takip edip beğenirseniz çok mutlu olurum.')")

def synth_frames(text):
    data = synth(text)
    # LINEAR16 yanıtı WAV başlığıyla gelir; yine de güvenli şekilde yeniden yaz
    try:
        with wave.open(io.BytesIO(data)) as w:
            return w.readframes(w.getnframes()), w.getframerate()
    except wave.Error:
        return data, SR

# TEK1: soru sorulduktan sonra hemen devam etme; izleyiciye kısa bir düşünme payı bırak.
SORU_ARASI = float(os.environ.get("SORU_ARASI", "0.7"))
def soru_bol(text):
    return [p for p in re.split(r"(?<=\?)\s+", text.strip()) if p]

# Dış ses (ör. TEK1'in ElevenLabs kaydı): sentez yapma, verilen kayıt ve kesim zamanlarını kullan.
# "dis_ses": {"file": "assets/ses/x.mp3", "kesimler": [[[bas, son]], [[bas, son], [bas, son]], ...]}
# Her segment için konuşma parçaları (soru sonrası duraklama varsa iki parça).
dis = ep.get("dis_ses")
if dis:
    kes = dis["kesimler"]
    if len(kes) != len(ep["segments"]):
        sys.exit(f"HATA: dis_ses kesim sayısı ({len(kes)}) segment sayısıyla ({len(ep['segments'])}) uyuşmuyor")
    timeline = []
    for seg, pp in zip(ep["segments"], kes):
        item = {**seg, "start": pp[0][0], "end": pp[-1][1]}
        cap_parts = soru_bol(seg["caption"])
        if len(pp) > 1 and len(cap_parts) == len(pp):
            item["bolumler"] = [{"start": a, "end": b, "n": len(cp.split())} for (a, b), cp in zip(pp, cap_parts)]
        timeline.append(item)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", dis["file"], "-ar", "44100", "-ac", "1",
                    os.path.join(out, "voice.wav")], check=True)
    sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 os.path.join(out, "voice.wav")], capture_output=True, text=True).stdout)
    total = max(sure, timeline[-1]["end"]) + 0.8
    json.dump({"episode": ep, "segments": timeline, "duration": round(total, 3), "voice": "dis_ses:" + dis["file"]},
              open(os.path.join(out, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Dış ses kullanıldı: {dis['file']}, {total:.1f} sn")
    sys.exit(0)

timeline, parts, t = [], [], 0.12  # ilk saniyeden konuşmaya başla
for i, seg in enumerate(ep["segments"]):
    wav_path = os.path.join(out, f"seg{i:02d}.wav")
    say_parts = soru_bol(seg["say"])
    frames, rate, bolumler = b"", SR, []
    for j, p in enumerate(say_parts):
        if j:
            frames += b"\x00\x00" * int(rate * SORU_ARASI)
        fr, rate = synth_frames(p)
        b0 = len(frames) / 2 / rate
        frames += fr
        bolumler.append((b0, len(frames) / 2 / rate))
    with wave.open(wav_path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(frames)
    dur = len(frames) / 2 / rate
    item = {**seg, "start": round(t, 3), "end": round(t + dur, 3)}
    cap_parts = soru_bol(seg["caption"])
    if len(say_parts) > 1 and len(cap_parts) == len(say_parts):
        # altyazı kelimeleri her parçanın kendi konuşma süresine dağıtılsın (duraklamada yazı beklesin)
        item["bolumler"] = [{"start": round(t + a, 3), "end": round(t + b, 3), "n": len(cp.split())}
                            for (a, b), cp in zip(bolumler, cap_parts)]
    timeline.append(item)
    parts.append((wav_path, t))
    t += dur + GAP
    print(f"  seg {i}: {dur:.1f} sn")

total = t + 1.2
json.dump({"episode": ep, "segments": timeline, "duration": round(total, 3), "voice": VOICE},
          open(os.path.join(out, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

inputs, filters = [], []
for k, (wav_path, start) in enumerate(parts):
    inputs += ["-i", wav_path]
    ms = int(start * 1000)
    filters.append(f"[{k}:a]adelay={ms}|{ms}[a{k}]")
mix = "".join(f"[a{k}]" for k in range(len(parts)))
filters.append(f"{mix}amix=inputs={len(parts)}:normalize=0,apad=whole_dur={total}[v]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filters),
                "-map", "[v]", "-ar", "44100", "-ac", "1", os.path.join(out, "voice.wav")], check=True)
print(f"Seslendirme tamam: {len(parts)} segment, {total:.1f} sn, ses: {VOICE}")
