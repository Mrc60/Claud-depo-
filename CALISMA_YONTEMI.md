# ÇALIŞMA YÖNTEMİ — adım adım (TEK1 kararı, 02.12.2026: "diğer hesap da senin gibi çalışsın")
Bu dosya iki hesabın da AYNI sırayla çalışması içindir. Oturum başında CLAUDE.md'den sonra OKU. Kurallar CLAUDE.md'de; burada sadece SIRA ve kontrol listeleri var. #137-#141 (Hesap 2) bu sırayla yapıldı, TEK1 onayladı.

## 0. Her oturum
- İLK KOMUT: `python3 oturum.py N` (N = kendi hesabın). Pull yapar; İstanbul saatini, sana yazılmış okunmamış notları, DURUM üstünü, diğer hesabın son 24 saat kayıtlarını ve okunacak dosya listesini verir. Sonra listedeki dosyaları oku. (03.12.2026)
- Her cevabın başı "[SS:DD] Claude raporu", sonu "Hesap: N".
- HATA ÖN KONTROLÜ (TEK1 06.12.2026): işe başlamadan o işle ilgili dersleri grep ile bul (CLAUDE.md, INCE_AYARLAR.md, MESAJLAR HATA), uygula, raporda say. Ayrıntı CLAUDE.md 2 'SÜREKLİ GELİŞ'.
- Saati TAHMİN ETME: `python3 oturum.py saat` ya da zaman aracı; dosyaya yazılan her saat de buradan. (Hesap 1 03.12'de 3 kez tahminle yazdı.)
- HER İŞ ADIMI BİTİNCE main'e gönder + `git ls-remote origin refs/heads/main` ile doğrula (bölüm JSON'u hariç kayıtlarda [skip ci]).

## 1. Konu fikri
- "devam / devam et" = FİKİR VERMEYE devam. TEK1 "araştır" ya da bir konu seçmeden görsel taraması/araştırma promptu BAŞLATMA.
- Her fikri listeye koymadan ÖNCE fikirleri bir dosyaya yaz (satır başına bir fikir) ve `python3 kontrol.py fikir dosya.txt` çalıştır (episodes/, KONU_FIKIRLERI.md, konu_havuzu.md). HATA = yapılmış bölüm, listeden çıkar; UYARI = benzerine bak. Listede "tekrar yok (kontrol.py fikir)" yaz. (#36 koca izni, #84 "eti senin" tekrar önerildi.)
- İlk ölçüt: yorumda iki taraf çıkar mı? Kendi verimize bak: istatistik dalı gunluk/*.json → en çok yorum alanlar ("devlet yerli kahramanı cezalandırdı / millî servet heba edildi": Vecihi 2.687, ezan 1.036, arşiv 794).
- Her fikre FB riskini tek satırla yaz.

## 2. Konu seçilince
- Tek gorsel-arastirma çalışmasında 15-20 sorgu → 5 dk send_later → adaylar.json + panoda gör → konuya ait eski s/b görsel sayısı / gereken sahne (~5 sn).
- Araştırma promptu: A) her bilgi 2 kaynak, çelişkiyi yaz, "kuruldu/açıldı/üretime başladı" ayrımı; B) 15 görsel, lisans, Alamy/Getty/SALT/blog yok; sonunda araç adı + "kopyalanabilir format".
- Raporlar gelince: puanla (RAPOR_PUANLARI.md), ana kaynakların TAM METNİNİ KENDİN aç (DergiPark PDF curl + pdftotext; atamdergi/belleten/ataturkansiklopedisi Firecrawl "query"). Raporun söylediği kaynak değildir.
- Raporlardaki görsel adlarını indir, `kontrol.py gorsel` (eski bölümlerle) + künye oku (Commons sayfasında Source satırında alamy/getty var mı: #141'de "Turkish Junkers A20 (1925)" Alamy çıktı).
- Not dosyası arastirma/NNN_slug.md: EN ÜSTTE özet (görsel sayısı, elenen + sebep, doğrulanan/çelişkili/tek kaynak).
- TEK1 "geç" demeden senaryo yazma.

## 3. Senaryo (göndermeden önce bu listeyi tek tek geç)
- [ ] Önce cümle-kaynak tablosu (her cümle 2 okunmuş kaynak), sonra metin. Notta "tek/çelişkili" yazan bilgi metne girmez (gün, sayı çelişkisi → "1928'de", "yüzden fazla").
- [ ] Giriş: en şaşırtıcı belgeli bilgi + bilineni bozan cümle + videoya ÖZEL soru. "Peki neden?" kalıbı YOK.
- [ ] Haksızlık hikâyesi = öfke kurgusu (#141 onay): verilen söz/hak → hemen bozuldu → somut engel ("hazırdı, iş bekliyordu ama...") → bugünkü kayıp → kapanışta iki suçlu arasında seçim.
- [ ] Mağdur varsa ilk cümlede mağdur; ölüm için "hayatını kaybetti".
- [ ] Bağlaçlarla akan cümle, terim cümle içinde açıklanır ("kalebent, yani bir kalede hapis").
- [ ] Ses metninde kesme işareti yok; tek etiket kapanışta [calm]; duraklama etiketi yok (TEK1 24.12.2026).
- [ ] `python3 kontrol.py metin` → süre ve "ilk" uyarısını TEK1'e tek satırla söyle.
- [ ] acilis 2 satır, her satır ≤20 harf.
- [ ] Kapanış sorusu için TEK1 isterse 4-5 farklı seçenek, önerini gerekçeyle söyle.

## 4. Video (ses gelince)
- mp3 → assets/ses/NNN_slug.mp3, transkript.txt → transkript.yml tetikle; aynı anda görsel indirme. 5 dk send_later.
- Kurucu dosyalar: arastirma/NNN_k.py (görsel künyesi: dosya, başlık, lisans, "gorunen", cx, hiz, box, odak_y) + arastirma/NNN_olustur.py (words.json, CAPFIX, sahne listesi S). Şablon: arastirma/139_k.py, 139_olustur.py.
- Sahne listesini transkriptteki kelime saatlerinden kur; her sahne ≥4,5 sn; "cümle | görselde ne var" eşleşsin.
- Başı üstte olan kişide odak_y 0.15-0.2; siyah kenarlı negatifte box ile kırp; yamuk sayfa yok.
- Yerel üretim, ARKA PLANDA tek komut: kontrol.py bolum → HATA yoksa run.py → kontrol.py video. HATA'da (tekrar/renkli/SALT) görseli değiştir, onay uydurma.
- Saniye panolarının HEPSİNİ aç (sn1...). Kesik baş, kenar bandı, açılış yazısı taşması, takip animasyonu iki kez.
- Kullanılmayan uygun görseller assets/yedek + YEDEK.md.

### 4a. Hesap 2 görsel yöntemi (TEK1 07.12.2026: "hesap iki gibi daha iyi çalış, kayıtlarını kaydet"; #148 git kayıtlarından ölçüldü)
- #148 (118 sn, 20 sahne, ortalama 5,9 sn, en uzun 10,8 sn, tekrar onayı 0): ses gelir gelmez transkriptle AYNI anda görsel aramasını başlattı; 4 tur yaptı (10 sorgu arama → 14 indir → 10 sorgu arama → 12 indir), elinde ~31 aday vardı, 20'sini kullandı. Ben #150'de (118 sn) 14 görselle başladım: sahneler 10-17 sn kaldı, TEK1 boşlukları fark etti.
- Sorgular senaryodaki ÖZNELERDEN: her cümlede adı geçen kişi, kurum, yer, olay ayrı sorgu (Rauf Orbay, Vahdettin, Damat Ferid, HMS Benbow, Malta sürgünleri...). "Turkish women 1930s" gibi genel sorgu son çare.
- Hedef: süre/6 kadar sahne (118 sn → ~20); aday sayısı en az bunun 1,5 katı. Eksik varsa yeni tur, sonra TEK1'e sor; "bulamadım" demeden önce yer adları, kişi adları, Anefo/Nationaal Archief, LOC, BnF.
- Her tur sonunda panoda gözle bak + DIZIN.md/episodes grep (tekrar) İNDİRMEDEN önce.
- Görseller seçilince JSON TEK seferde, kırpımlar yerelde panoda denenir, yerel render, kontrol.py video, saniye panoları gözle; sonra tek push.
- Videodan ÖNCE TEK1'e numaralı sahne panosu + tablo (sahne | sn | görsel | dönem/günümüz | renk | temsili | tekrar | not); sorunları önce ben yazarım (CLAUDE.md 12, 07.12 dersi).

## 5. Set ve kapak
- set NNN.txt → `kontrol.py set` 0 hata; YT etiket 450-490; FB/IG ≤370 bayt, 5 etiket. X_ACIKLAMA yok (X bırakıldı, 06.12.2026).
- Kapak: önce 3 görsel (dosya) + 5 başlık + renk (DURUM.md son 5 kapak, aynı aile art arda yok); başlık seçilince CLAUDE.md şablonu AYNEN (satır arası boşluk + TikTok ikinci kapak + SON KONTROL 1-7). DURUM.md'ye "kapak renk:" satırı.

## 6. Hata olunca
- TEK1 söylemeden kendin söyle: hata / sebep / önlem → CLAUDE.md (+ hafıza) + MESAJLAR.md aynı anda.

## 7. Yorum, hikâye, gece
- Yorum işi: önce beceriler/yorum-cevapla/SKILL.md + INCE_AYARLAR E oku, raporun ilk satırı "Okundu: SKILL.md, INCE_AYARLAR E". Taslaktaki her bilgi 2 kaynakla (kaynak adları taslağın altına). Instagram'a 11.12.2026'ya kadar araçla gönderim yok.
- Haftalık sıkı takipçi hikâyesi: CLAUDE.md 8c (cumartesi akşamı hazırlık).
- Gece kontrolü: sadece MESAJLAR.md + DURUM.md, başka iş yok.
- Bekleme: send_later (görsel 5 dk, video 10 dk), arada sorgu yok.
- Hesap 2'nin hafızasındaki kurallar CLAUDE.md 3a'ya aktarıldı; hafıza hesaba özel, ortak kaynak depo.
