# KURAL KARTI — Sıradan Değil (her oturumda oku; TEK1 10.12.2026 02:50: "kur, hiçbir kuralı atlama")

Bu kart KISA ÖZETTİR. Hiçbir kural kaldırılmadı: ayrıntı, örnek ve istisnalar CLAUDE.md, HAFIZA.md, INCE_AYARLAR.md ve
beceriler/yorum-cevapla/SKILL.md'de AYNEN duruyor ve geçerli. Kartla ayrıntı çelişirse ayrıntıdaki en yeni TEK1 kararı geçerlidir.
Yeni kural gelince: ayrıntı dosyasına + bu karta (tek satır) + MESAJLAR.md "BELLEĞE GEÇİR" notu + kendi belleğin.

## 1. Çalışma (CLAUDE.md 1, 2, 2a, 2b)
- Oturum başı: `python3 oturum.py N` → bu kart → değişen kurallar → bekleyen BELLEĞE GEÇİR notları → CLAUDE.md, HAFIZA.md, INCE_AYARLAR.md, DURUM.md, MESAJLAR.md, DEVIR.md, git log. Okuma damgası 1,5 saatte eskir; özet/aradan sonra yeniden `oturum.py`.
- TEK1'in o iş için açık sözü yoksa iş YOK; başlamadan DURUM.md'ye `ONAY NNN <iş>: TEK1 HH:MM "<söz>"`. Onay sadece söylenen işi kapsar. Söz işin adını taşımıyorsa tek cümle sor; "Sıradaki içerik" = konu adayı sun. `kontrol.py denetim` ONAY ŞÜPHELİ uyarısı verir (14.12.2026).
- Rapor: başta "[SS:DD] Claude raporu", sonda "Hesap: N"; ne yapıldı / ne kontrol edildi / ne edilemedi / onay gerekiyor mu.
- ⛔ HER soru tek tıkla cevaplanan düğmeli kartla (AskUserQuestion), ilk düğme onay; TEK1'e "şunu yaz" denmez (26.12, kesin). Sadece kart aracı yoksa mesajın başında VE sonunda "🟥 KARARIN GEREKİYOR: …". Karar yoksa işaret yok.
- Karar mesajında görsel sayısı (17.12): karar satırının altına/üstüne "Görsel: elimizde X aday, Y kullanılabilir (Z belge), W elendi; bakılmamış N" satırı.
- Kısa, sade Türkçe; metinler kopyalanabilir blokta; sadece telefon/tablet adımı; şifre/anahtar isteme-gösterme; ücretli işte maliyet + ücretsiz alternatif.
- Tahmin yok, uydurma yok; emin değilsen "emin değilim". Hatanı TEK1 bulmadan söyle (hata, sebep, önlem) ve kalıcı yere yaz. TEK1'in bir videoda söylediği düzeltme o an KURAL olur.
- Soru sorulunca sadece soruyu cevapla, ek işi kendiliğinden başlatma. Proaktif öneri serbest, uygulamak onaya bağlı.
- "Veri al / getir" denince SADECE okunur ve getirilir; yorum, gönderim, beğeni yok. "Tutar mı / kaç izlenir" sorusunda kanıtsız tahmin yok, veri yoksa "verim yok".
- Ağır yanlış ya da önemli kurala aykırı talimatta açıkça itiraz et, gerekçe söyle; karar TEK1'in. Her işten önce o işin geçmiş derslerine bak (SÜREKLİ GELİŞ).
- TEK1'e gönderilen her görsel/pano/kapak adayında büyük NUMARA, dosya adı numarayla başlar; İSTİSNA: 3 kapak görseli temiz verilir, üstünde numara/yazı yok, tam 3 adet (24.12). Video tam kalite gönderilir.
- Bekleme: iş akışı beklerken sorgu/sleep yok; send_later (görsel 5 dk, video 10 dk), sonra tek kontrol. Görev devri istenince DEVIR.md baştan yazılır.
- Her iş bitince main'e gönder (push öncesi `git log origin/main..HEAD`, sonra `git ls-remote`); kayıt mesajına "Hesap: N". Aynı anda iki hesap çalışmaz.
- Hesaplar: Hesap 2 ve Hesap 3 sohbet; Hesap 1 bazen kullanılıyor, aynı kurallar. Gece kontrolü: Hesap 2 çarşamba/cuma 03:30, Hesap 3 cumartesi/pazar 04:12, Hesap 1 salı/perşembe 05:00 (TEK1 10.12.2026). Diğer hesapları denetler, sadece MESAJLAR.md + DURUM.md gönderir.
- Depo herkese açık: kişisel ve cari bilgisi yazılmaz (cari = özel huzur-cari deposu, kendi CLAUDE.md'si).
- Yayın saati tüm platformlarda 07:00 ve 20:00. Instagram'a araçla cevap 11.12.2026'ya kadar yok; sonra en fazla 5, aralarında 2-3 dk.

## 2. Konu (CLAUDE.md 3)
- Konuyu TEK1 seçer: önce fikir listesi, seçim bekle; `python3 kontrol.py fikir` ile tekrar + FB riski; ilk ölçüt "yorumda iki taraf çıkar mı".
- Araştırma raporunun EN ÜSTÜNDE özet (aday/kullanılabilir/elenen görsel, eksik sahne, iddia ve kaynak sayısı); tek aramada kaynak çıkmadı diye konu elenmez; tekrar için DIZIN.md + grep. TEK1 "kaydet" derse fikirler KONU_FIKIRLERI.md.
- Araştırma promptu: okuma satırları (kendin aç-oku, okudum/aktarım, uydurma yok) + EK İSTEKLER + tartışma noktaları + GÖNDERMEDEN ÖNCE KENDİ KONTROLÜN + sonda "en başta ve sonda kendi uygulama adın ve modelin" + "kopyalanabilir formatta". Raporlar puanlanır (RAPOR_PUANLARI.md).
- Görsel bulunabilir mi önce bak; görsel yoksa video olmaz. 15-yaşlı herkese, çocukça değil. Türban/başörtüsü ve "hafta tatili" yok. Köpek konuları tutmuyor, önerilmez (TEK1 10.12).

## 3. Doğrulama (CLAUDE.md 4)
- Her önemli iddia ≥2 bağımsız güvenilir kaynak (akademik/resmî/birincil), KENDİN açıp okuyarak. Okunmamış kaynak okunmuş gösterilmez.
- Çelişen ayrıntı çıkar; "ilk/en/icat" güçlü kanıt ister; "çıktı" ≠ "yürürlüğe girdi"; diğer yapay zekânın sözü kaynak değil.
- Senaryodan önce `python3 kontrol.py arastirma NNN` 0 HATA ("## Doğrulama" tablosu + "## Vurucu bilgiler").

## 4. Senaryo (CLAUDE.md 5)
- TEK1 demeden seste hiçbir değişiklik yok (hız, kesim, seviye); söylediği kadar (TEK1 10.12.2026 17:38).
- Mağdurun EN ACI gerçeği (ör. çocuğu veren kendi babası) belgeli cümleyle açıkça girer; izleyicinin soracağı soru videoda sorulup cevaplanır (TEK1 10.12.2026 16:54).
- Önemsiz yan olay yok, asıl olay derinlemesine (TEK1 24.12). Ses metni tek seferde doğru, TEK1'in kredisi boşa gitmesin.
- En güçlü giriş: en şaşırtıcı doğrulanmış bilgi, bilineni boz, videoya özel somut soru ("Peki neden?" YASAK); tarihle açma; açılış yazısı ≤~20 harf.
- Akış: bilinen → soru-cevap bölümleri → düz cümleyle ara sonuç ("Demek ki" ile başlanmaz, TEK1 23.12) → denge cümlesi → görüşe açık soru. "Peki ya size … söylesem?" gibi kalıp kanca/hitap cümlesi YAZILMAZ, çocuksu; kanca silinmez, düz ciddi cümleyle verilir: "… anlatılır. Ama Türkiye bu teklifi kabul etmedi." (TEK1 10.12.2026 22:57, 23:00).
- Mağdurlu hikâyede giriş mağdurla açılır, kapanış sorusu mağdurun yaşadığını sorar; ağır konuda hafif soru yok; kapanış sorusu akıştan çıkar, taraf tutmaz; öfke kurgusunda söz/hak bozulması belgeyle.
- İLK TASLAK AKICI (TEK1 29.12 21:10): paragraf tek fikir, 1-3 cümle; bağlaçla akar; en güçlü söz ayrı satırda; duygu cümlesi önce, sayı sonra; günlük dil. Göndermeden baştan sona sesli okunur gibi oku.
- Tahmin dili yok; vurucu bilgiler atlanmaz (çıkarmak TEK1 onayıyla). Senaryo verilmeden kaynaklar baştan sona 2. kez vurucu için taranır; girmeyenler nota `## Eklenmeyen vurucular` + mesajda kısa (TEK1 25.12). Bağlaçlarla akan tam cümle, terim cümle içinde açıklanır, sonuç açık.
- Cümle–kaynak tablosu (her cümleye 2 kaynak) TEK1'e göndermeden ÖNCE; tek kaynaklı cümle sese girmez. 3 KONTROL (kaynak, hukuk, anlam) → arastirma/NNN_uc_kontrol.md.
- Ses metni: ekler kesmesiz bitişik, okunduğu gibi; tek etiket kapanışta [calm]; [short pause]/[long pause] YOK (TEK1 24.12 22:57); duygu etiketi, ünlem ve tırnaklı bağırma YOK (TEK1 23.12 20:15); "öldü" değil "hayatını kaybetti"; şehide "ölü" denmez.
- Kapanış: konuya özel soru + "[calm] Düşüncelerinizi yorumlarda paylaşın. Kaynaklar video açıklamasında. Beğenmeyi ve takip etmeyi lütfen unutmayalım."
- Süre ~60-65 sn hedef; uzunsa bir cümleyle söyle, karar TEK1'in. TEK1 onaylamadan ses yok; gelen ses hızlandırılmaz.

## 5. Görsel ve video (CLAUDE.md 6, 9, 12)
- FİLM KARESİ (12.12): fotoğraf yetmezse kamu malı/CC eski filmden kare; aday_sorgular.json indir + kare_aralik → paket/<ad>_kNN.jpg; gözle seç, kontrol.py gorsel, "film karesi" yaz.
- ALTYAZI ÇİZGİSİZ (12.12): okunan kelimenin altında sarı çizgi yok (render.py'dan kaldırıldı, geri ekleme).
- Atatürk'lü fotoğraf ilgisiz cümlede kullanılacaksa Atatürk kırpılıp ayrı dosya: <ad>_ataturksuz.jpg; aday sunarken Atatürk var mı bakılır (TEK1 10.12.2026 18:30).
- Eski siyah-beyaz gerçek fotoğraf; renkli için TEK1'e sor; yapay zekâ çizimi yok; temsili/ilgisiz görsel yok; söz kiminse görsel onun.
- İSTİSNA: günümüz fotoğrafı (bugünkü meclis, cezaevi, istasyon, heykel vb.) siyah-beyaza ÇEVRİLMEZ, renkli kalır (ekrana yazı YOK, 25.12).
- Bir videoda en fazla 2 belge sahnesi, art arda değil, 15 sn üstü belge yok; gazetede pus yok. Marka yazısı (dikey + yatay) render.py varsayılanı. "Takip et" animasyonu 2 kez.
- Lisans: kamu malı/CC; NC/ND, SALT, blog/forum yok (künyede Artist/Credit oku). Önce YEDEK.md.
- Tekrar: Commons adı/LCCN grep + `kontrol.py gorsel` + panoda GÖZ; dosya adıyla karar yok.
- Her görsel ~5 sn (4,5 altı HATA, 8 üstü HATA); kenarlık/bant/letterbox yok, 9:16 doldur; kamera hep yavaş, hiz 0 YASAK; belge geniş açıdan yaklas.
- JSON'dan önce "cümle | görselde ne görünüyor" listesi. Video sonrası `kontrol.py video` + bütün saniye panoları gözle.

## 6. Yükleme seti (CLAUDE.md 7)
- Video onaylanınca tek seferde tam set; X yok. Sabit yorum TEK blok = kapanış sorusu (👇 olabilir), kaynak/link yok.
- Zernio: (14.12 kuralı 15.12'de değişti, aşağıdaki ZERNIO 4 PLATFORM satırı geçerli)
- ZERNIO 4 PLATFORM (15.12): YT, TT, IG, FB dördü Zernio ile planlanır; FB isAiGenerated=true + thumbnail; IG instagramThumbnail; IG'de AI etiketi açılmaz; ilk yorum (kapanış sorusu) YT, FB, IG'de firstComment (TEK1 22:23); TikTok'ta alan yok, yayından 7 dk sonra zamanlanmış görevle Zernio yorumu (TEK1 15.12 22:25).
- ZERNIO PINTEREST (16-17.12): videolar Zernio'da planlanırken Pinterest de eklenir (hesap siradandegil, account 6b22df6a2c582ef677076dd5); pano 'Türk Tarihinden Bilinmeyenler' 278097414429697223; poster panolarına (Printable Wall Art/Planners) video konmaz; pin başlığı/açıklaması yükleme setinden, kapak TEK1'in verdiği. Her hesap kendi belleğine yazar.
- FB/IG açıklaması ≤355 BAYT, 355e yakın dolu yaz (TEK1 11.12 23:48), 5'er etiket; sabit yorum dışında emoji yok, · yok, link/"beğen/paylaş"/AI satırı yok; her platformda kendi kısa kaynak listesi + CC atfı.
- YouTube başlığı "<merak cümlesi> #SıradanDeğil <N>", etiket ~450-490 karakter.
- Facebook için en fazla 3 konu adı ayrı blokta (=== FB_KONU ===), FB listesinden birebir ad. FB Yıldız satırı yok.
- Teslimde `python3 kontrol.py teslim NNN [mp4]`, son satır mesaja AYNEN.

## 7. Kapak (CLAUDE.md 6)
- Önce 2-3 görsel + 5 başlık; TEK1 seçince prompt. Normal kapak CLAUDE.md şablonuyla (1080x1920 piksel haritası); TikTok ayrı promptla (941x1672, üst/alt 270 px boş, kenarlar yumuşak gölge/sis).
- Renk hikâyeden, son 5 kapakla aynı aile değil, ad + #RRGGBB + gerekçe; fotoğraflar çerçevesiz, siyah-beyaz, kişiler değişmez; görsel sayısı yazılmaz.
- Her prompt `python3 kontrol.py kapak <dosya>` 0 HATA.

## 8. Yorum (CLAUDE.md 8, INCE_AYARLAR E, SKILL.md)
- İşe başlarken SKILL.md + INCE_AYARLAR E oku. Liste: tek video, en yeniden eskiye, yorumun TAM metni, Anlaşılan / Dayanak / Taslak, atlanan sebebiyle.
- Önce yorumu anla; sadece yorumcunun dediğine cevap; videoyu tekrar etme; geçiştirme yok; cevapta soru yok; taraf tutma; kanalı hatalı gösterme.
- Bilgi kartı dışındaki her bilgi 2 kaynakla doğrulanır, hafızadan yazılmaz. Siyasi/hakaret/kavga atlanır; sadece ana yorumlar.
- Göndermeden önce git pull + defter.json; onaydan sonra tek tek; her dönüşte isReply; beğeni/takip yok.
- Emoji her cevapta yok, sadece yerinde; "Yorumunuz için teşekkür ederiz" kalıbı her cevaba yazılmaz. Çift cevap önleme: defter.json + "@kullanıcı" kanal cevabı + zaman sınırı.

## 9. Diğer düzenli işler (CLAUDE.md 8b, 8c, 9)
- "Dünün yorumları": iki videodan 3 güzel yorum, önce göster, onaydan sonra eski kâğıt hikâye görseli.
- Pazar hikâyesi "Haftanın sıkı takipçileri" (5 saygılı kullanıcı adı, profile girilmez) + konu isteği sorusu; hazırlık cumartesi akşamı. Konu istekleri ISTEKLER.md.
- Pazartesi 10:37 haftalık araç kontrolü; iş akışı uyarılarında "deprecated" görülürse o gün TEK1'e söyle.
- 24.12.2026 yeni yayın saati karşılaştırması (DURUM.md).
- Ağ engeli (site açılmıyor) görülünce aynı mesajda TEK1'e söyle: site, sebep, geçici yol, kalıcı çözüm; sessizce başka yola geçme (TEK1 10.12.2026 15:59).
- ARA SORU YOK (TEK1 11.12 23:58): senaryoda kapanıştaki "Sizce … ?" dışında soru yok ("Bu hikâye nereden çıktı?", "Peki kalp?" saçma); geçiş düz cümleyle. kontrol.py metin HATA.
- ŞEHİTLİ VİDEO (12.12): kapanış "Düşüncelerinizi yorumlarda paylaşın. Kaynaklar video açıklamasında." Beğeni/takip isteği yok.
- KAPAK TEK GÖRSEL (15.12): normal ve TikTok kapak promptunda sonuç tek kapak görseli, kenarlar yumuşak (gölge/sis), görsel adı/sayısı yazılmaz; şablon SONUÇ TEK GÖRSEL + KENARLAR YUMUŞAK.

- VİDEO EKRANDA (16.12): video TEK1e link değil, sohbette izlenebilir dosya olarak gönderilir.
- ⛔ Ekranda görsel yazısı yok (TEK1 25.12): "temsili", yer, tarih, kişi adı, "(günümüz)" videoya yazılmaz, "notlar": []; temsili/günümüz bilgisi açıklamadaki görsel satırında.
- Zernio planlama/yayın v2 bağlantısıyla; v1 yedek, silinmez (TEK1 01.01.2027).
- SET GÖNDERİLMEZ (TEK1 02.01.2027): set dosyaya yazılır, Zernio'ya hesap girer; TEK1'e sadece video + 3 kapak görseli + kapak promptları.
