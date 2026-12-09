"""Soru videosu için ERKEK Chirp 3 HD sesleri tek dosyada dinletir (ffmpeg gerekmez).
Çıktı: out_quiz/ses_secim.wav + ses_secim.txt"""
import base64, io, os, sys, wave
import requests
KEY = os.environ["GOOGLE_TTS_API_KEY"]
METIN = ("Birinci soru. Atasözünü tamamla: Ağaç ne zaman eğilir? Yaşken, kuruyken, büyükken. "
         "Doğru cevap: yaşken! Ağaç yaşken eğilir, insan da küçükken eğitilir.")
r = requests.get("https://texttospeech.googleapis.com/v1/voices", params={"key": KEY, "languageCode": "tr-TR"}, timeout=30)
sesler = sorted(v["name"] for v in r.json().get("voices", []) if "Chirp3-HD" in v["name"] and v.get("ssmlGender") == "MALE")
def synth(text, ses, hiz=1.15):
    b = {"input": {"text": text}, "voice": {"languageCode": "tr-TR", "name": ses},
         "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000, "speakingRate": hiz}}
    rr = requests.post("https://texttospeech.googleapis.com/v1/text:synthesize", params={"key": KEY}, json=b, timeout=60)
    if rr.status_code != 200: return None
    with wave.open(io.BytesIO(base64.b64decode(rr.json()["audioContent"]))) as w: return w.readframes(w.getnframes())
os.makedirs("out_quiz", exist_ok=True)
bosluk = b"\x00\x00" * int(24000 * 0.8)
parcalar, satirlar = [], []
for n, s in enumerate(sesler, 1):
    a, g = synth(f"Ses {n}.", "tr-TR-Chirp3-HD-Sadachbia", 1.0), synth(METIN, s)
    if not a or not g: print("atlandı", s); continue
    parcalar += [a, bosluk[:9600], g, bosluk]; satirlar.append(f"{n}. {s.replace('tr-TR-Chirp3-HD-', '')}"); print(satirlar[-1])
with wave.open("out_quiz/ses_secim.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b"".join(parcalar))
open("out_quiz/ses_secim.txt", "w", encoding="utf-8").write("\n".join(satirlar) + "\n")
