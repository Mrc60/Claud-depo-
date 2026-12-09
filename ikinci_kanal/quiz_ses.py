"""İkinci kanal (soru videosu) seslendirmesi: Google Chirp 3 HD, her parça ayrı wav.
Çıktı: out_quiz/<ad>.wav + sureler.json"""
import base64, json, os, sys, wave
import requests
KEY = os.environ["GOOGLE_TTS_API_KEY"]
cfg = json.load(open("ikinci_kanal/quiz_metin.json", encoding="utf-8"))
os.makedirs("out_quiz", exist_ok=True)
sure = {}
for ad, metin in cfg["parcalar"]:
    body = {"input": {"text": metin}, "voice": {"languageCode": "tr-TR", "name": cfg["ses"]},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000, "speakingRate": cfg.get("hiz", 1.0)}}
    r = requests.post("https://texttospeech.googleapis.com/v1/text:synthesize", params={"key": KEY}, json=body, timeout=60)
    if r.status_code != 200: sys.exit(f"{ad}: hata {r.status_code} {r.text[:300]}")
    p = f"out_quiz/{ad}.wav"; open(p, "wb").write(base64.b64decode(r.json()["audioContent"]))
    with wave.open(p) as w: sure[ad] = round(w.getnframes() / w.getframerate(), 3)
    print(ad, sure[ad])
json.dump(sure, open("out_quiz/sureler.json", "w"), indent=1)
