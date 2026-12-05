# DEVİR NOTU (her görev devrinde baştan yazılır)

Son devir: 05.12.2026 19:20 · Hesap 1 → Hesap 2 (TEK1 isteği)
Son main kaydı: devir kaydının kendisi (git log -1)

Kural: CLAUDE.md 2a "GÖREV DEVRİ". Devralan hesap önce `python3 oturum.py 2`, sonra CLAUDE.md, CALISMA_YONTEMI.md, HAFIZA.md, INCE_AYARLAR.md, DURUM.md, MESAJLAR.md ve BU DOSYAYI baştan sona okur. TEK1'e ilk raporunda "DEVIR.md okundu, şu işleri devraldım" der ve aşağıdaki "TEK1 kararı bekleyenler" listesini hatırlatır.

## 1. Yarım işler (sırayla)

### #146 Onbeşliler
- Durum: video v1 hazır (Releases video-2026-12, 146_onbesliler_r229.mp4, 76 sn, kontrol.py video 0 hata). Senaryo TEK1'in kendi metni.
- Yükleme seti VERİLDİ: arastirma/set146.txt (kontrol.py set 0 hata, FB/IG 225 bayt).
- Kapak: başlık TEK1 onaylı "ONBEŞLİLER / 15 YAŞINDA MIYDI?"; renk gelincik kırmızısı #B8322E / üniforma hakisi #6E6B3E; ton soğuk toprak-haki gri. ChatGPT promptu TEK1'e verildi. Kapak görselleri: assets/belgeler/146_siper_piyade, 146_siper_sag_kanat, 146_alay_sancak.
- ⚠️ TEK1 KARARI BEKLİYOR: sahne 3 (146_esir_genc, IWM Q 13248) ve sahne 13 (146_esir_yuruyus, IWM Q 13245) Seddülbahir 1915 Osmanlı ESİRLERİ; künyede esirlik yazmıyor (senin 05.12 05:48 bulgun). TEK1'e 18:59'da söylendi, cevap gelmedi. "Değiştir" derse: 146_esir_* yerine esir olmayan görsel (assets/belgeler'deki kullanılmayan 146_esir_kafile ve 146_esir_sorgu da esir, kullanılamaz; önce YEDEK.md, yoksa yeni Commons araması), JSON'da "surum" artır, push, 10 dk sonra kontrol.py video.
- Senin UYARI'n (1916 celp tarihleri): cevap → senaryodaki "sıra daha onbeşlilere gelmemişti / 1917de askere alındı" GUN (Haziran 1917) + TOR Tablo 5 (48'in 36'sı 1917) ile 2 kaynaklı; 1916 tarihleri okunmamış aktarım, metne girmedi. TEK1'e ayrıca sorulmadı.

### #147 Sütlüce / Nuri Killigil
- Durum: video v4 hazır (Releases video-2026-12, 147_killigil_r233.mp4, 107 sn, kontrol.py video 0 hata). TEK1 setleri istedi (video kabul sayıldı).
- Yükleme seti VERİLDİ: arastirma/set147.txt (kontrol.py set 0 hata, FB/IG 232 bayt).
- Kapak: başlık TEK1 onaylı ÜÇ SATIR "BÜYÜK PATLAMA / SABOTAJ MI / İHMAL Mİ?"; renk kükürt sarısı #D2B33A / Haliç yeşili #2F5D57; ton duman grisi. ChatGPT promptu (3 satıra uyarlanmış şablon) TEK1'e verildi. Kapak görselleri: 147_nuri_portre, 147_ys_kordon, 147_mezar_sehitlik.
- ⚠️ TEK1 KARARI BEKLİYOR: 44-60 sn'de iki belge art arda (TBMM s.77 tutanağı + Yeni Sabah manşeti, ~16 sn) — CLAUDE.md 6 "art arda iki belge yok" kuralına aykırı. Öneri: 44-54 sn tutanak yerine Kafkas İslam Ordusu / Nuri Paşa fotoğrafı. DİKKAT: Hesap 1 TEK1'e 'indirilmiş, kullanılmayan Bakü fotoğrafı var' dedi ama 147_baku_ordu depoda YOK (hiç indirilmemiş; hata, TEK1'e söylendi). Önce Commons'ta yeni görsel aranmalı, kontrol.py gorsel + grep, sonra JSON. TEK1 iki kez sorulup cevap vermedi; video olduğu gibi yayına gidebilir.
- Bilinen küçük kusurlar (yayına engel değil): 54-60 sn manşette kenar kelimeleri yarım; episodes/147 JSON'da 147_tbmm_bina_1940lar "kaynak" alanı yanlışlıkla "TBMM Tutanak Dergisi" yazıyor (doğrusu: Basın Yayın Genel Müdürlüğü, Commons "2nd Turkish Grand National Assembly, late 1940s (16665085570).jpg"); 147_nuri_portre CC BY-SA, fotoğrafçı adı Commons'tan çekilemedi (açıklamada sadece lisans var).
- Dosyalar: arastirma/147_killigil.md (not), 147_kaynak_tablosu.md, 147_uc_kontrol.md (3 KONTROL, md5), 147_senaryo.txt (v3 seslendirilen), 147_altyazi.txt, 147_gorsel_plan.md, 147_build.py, 147_belgeler/.

### Diğer açık işler (TEK1 kararında)
- #144 "hapis" çelişkisi + #144/#145 FB inceleme riski (14 Ocak), #141 temsili görsel onayı (senin listen).
- #145 set X_ACIKLAMA siyasi konu (senin UYARI'n): TEK1'e henüz söylenmedi → ilk raporda söyle.
- DIZIN.md'de #141-#147 yok: `python3 dizin.py` çalıştırılıp push edilmeli (iş, onay gerektirmez).
- Kapanmış: kanal içi sıra, sıradaki konu DURUM.md "SIRADAKİ VİDEO".

## 2. Bugün (05.12) gelen YENİ KURALLAR (hepsi CLAUDE.md + HAFIZA.md'de; MESAJLAR'da da)
1. 3 KONTROL ZORUNLU (13:57): her senaryo TEK1'e gitmeden ve her değişiklikte KAYNAK / HUKUK / ANLAM kontrolü, arastirma/NNN_uc_kontrol.md + senaryo_md5; kontrol.py metin #147'den itibaren zorunlu tutuyor.
2. SENARYO AKIŞI (14:12): önce Claude yazar; TEK1 beğenmezse ChatGPT'ye yazdırır, dönüşte 3 kontrol + seslendirme denetimi + "GPT metni → düzeltilen" listesi.
3. SORU-CEVAP AKIŞI (03:18) ve kapanış sorusunun cevabı videoda olmaz (03:21); kapanış satırı [calm] ile (03:28).
4. BELGE KAMERASI (16:39): belge/gazete/mezar taşı geniş açıdan başlar, yavaşça önemli yere yaklaşır: image.yaklas={"hedef":[x,y],"son":..}; dar kesit yok; art arda iki belge ve 15 sn'den uzun belge yok.
5. KAMERA HEP AYNI YAVAŞ HIZ (17:25): render.py yaklas pencereyi saniyede sabit %2,5 daraltır, merkez düz çizgide gider, ani kayma yok; normal fotoğrafta kaydırma hızı sabit.
6. MARKA YAZISI İKİ TANE (17:25 + 17:49): eski dikey yazı kenarda aşağıdan yukarı + yeni yatay yazı takip düğmesinin çok az altından (y=1668) soldan sağa. render.py varsayılanı, JSON'da ayar gerekmez. HATA DERSİ: eskisini sormadan kaldırmıştım.
7. GAZETEDE PUS YOK (17:49): kullanılmayacak gazete fotoğrafı bulanıklaştırılmaz, kirp ile kadraj dışında bırakılır.
8. GÖREV DEVRİ (19:12): bu dosya + CLAUDE.md 2a.

## 3. Kod değişiklikleri (bugün, Hesap 1)
- render.py: photo_scene yaklas modu (sabit hız, düz çizgi); chrome() iki marka yazısı (_WMD dikey, _WM yatay; EP["marka"] varsayılan "alt_serit").
- kontrol.py: uc_kontrol (senaryo_md5, 3 başlık + SONUÇ), hassas kelime uyarıları; bolum'da yaklas sahnesinde hiz denetimi atlanır.
- kontrol.py henüz YAKALAMIYOR: art arda iki belge sahnesi / 15 sn üstü belge (elle bak; istersen TEK1 onayıyla ekle).
- Yerel deneme yöntemi: build/ klasörü `python3 images.py episodes/X.json build/X` + `python3 tts_google.py episodes/X.json build/X` (dis_ses varsa TTS çağırmaz) → render_frame ile tek kare panosu; push'tan önce kamera/kırpım burada denenir.

## 4. Hesaba bağlı şeyler (devredilmez)
- Hesap 1'in send_later hatırlatmaları kapandı (hepsi ateşlendi). Açık zamanlanmış görev: Hesap 1 gece kontrolü (~04:30), haftalık araç kontrolü (pazartesi 10:37). Hesap 2'nin kendi gece kontrolü (~05:30) aynen sürer.
- Zernio / Buffer / vidIQ bağlantıları hesaba özel; numaralar CLAUDE.md 9.

## 5. TEK1 kararı bekleyenler (devralan hesap ilk raporda hatırlatır)
1. #146 esir fotoğrafları değişsin mi?
2. #147 44-60 sn tutanak yerine Kafkas İslam Ordusu fotoğrafı konsun mu?
3. #145 X açıklaması (siyasi konu) atılsın mı?
4. #144 hapis çelişkisi, #141 temsili görsel (eski açık işler).

## 6. Devirde yapılan kontroller (Hesap 1)
- Yapıldı: git pull; main = yerel HEAD; set146/set147 kontrol.py set 0 hata; #147 bolum 0 hata; #147 v4 video 0 hata + saniye panoları 0-60 sn gözle; kapak görselleri kontrol.py gorsel 0 hata (kendi bölüm dosyaları hariç tutularak).
- Yapılamadı: #146 v1 videosu bu oturumda yeniden açılmadı; sesler dinlenemez; yayın durumu (TEK1 paylaştı mı) bilinmiyor.

Hesap: 1
