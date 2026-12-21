# DEVİR NOTU (her görev devrinde baştan yazılır)

Son devir: 21.12.2026 19:2x · Hesap 3 → diğer hesap (TEK1: "Videoyu sende yapmayacağım çünkü kredin bitti ses bende sen geri kalan görselleri bilgileri koy 182 nin diğer hesap a yaptıracağım")
Önceki devir içeriği git geçmişinde (05.12.2026, #146/#147).

Kural: CLAUDE.md 2a "GÖREV DEVRİ". Devralan hesap önce `python3 oturum.py N`, sonra CLAUDE.md, KURAL_KARTI.md, DURUM.md, MESAJLAR.md ve BU DOSYAYI okur; ilk raporda "DEVIR.md okundu" der.

## 1. Yarım iş: #182 Johnson Mektubu (1964)
- Araştırma: arastirma/182_johnson_mektubu.md (kontrol.py arastirma 182: 0 hata). Raporlar arastirma/182_raporlar/ (4 rapor).
- Senaryo v1: arastirma/182_senaryo.txt (182 kelime, ~107 sn). Kaynak tablosu arastirma/182_kaynak_tablosu.md, 3 kontrol arastirma/182_uc_kontrol.md. TESLİM-182-OK-b181c5.
- TEK1 senaryoyu açıkça "onaylıyorum" demedi; ama "ses bende" dedi (sesi bu metinden aldığı anlaşılıyor). Devralan hesap sesi transkriptle senaryoya karşılaştırsın; metin farklıysa kaynak tablosu ve 3 kontrol yeniden.
- Görseller: arastirma/182_gorsel_plani.md (kim nerede, sahne planı), künyeler arastirma/182_kunyeler.txt, dosyalar assets/belgeler/182_*.jpg (15 dosya; sepyalılar _sb siyah-beyaz kopya).
- Sıradaki adımlar: TEK1 mp3'ü gönderir → assets/ses/182_johnson_mektubu.mp3 (SESE DOKUNMA) → transkript.yml → episodes/182_johnson_mektubu.json (yaklas yok, belge yok; kişi kırpımları plandaki gibi; acilis örn. "YENİ BİR DÜNYA\nKURULUR SÖZÜ" ~20 harf) → kontrol.py bolum + teslim → video → kontrol.py video + saniye panosu gözle → TEK1'e dosya kartı.

## 2. TEK1 kararı bekleyenler
1. Depodaki TEKRAR görseller (080_*, 096_*, 105_inonu2, 177_nato_bakanlar) kullanılsın mı? (image.onay.tekrar için TEK1 sözü gerekli; sorulmadı.)
2. İsrail GPO lisanslı iki İnönü fotoğrafı (182_inonu_1964_paris_sb, 182_inonu_eshkol_1964_sb): ABD'de kamu malı durumu belirsiz. TEK1'e söylendi, karar yok. Kullanılmazsa 096_inonu / 105_inonu2.
3. "Ordu ertesi sabah saat sekizde yola çıkacaktı" (sadece HAR, tek kaynak) senaryoya kaynak adıyla eklensin mi? Sorulup cevap gelmedi; ses alındıysa konu kapanmış olabilir.
4. 1966 Hürriyet görseli yok; sahne 19 için plan önerisi var.

## 3. Bilinen kusurlar / eksikler
- Raymond Hare, Johnson-İnönü görüşmesi fotoğrafı yok. Belge sahnesi yok (mektup metni görseli bulunamadı; FRUS sayfası ekran görüntüsü alternatif olabilir, denenmedi).
- Lefkoşa 1969 fotoğrafları olaydan 5 yıl sonra: altyazıda "1969".
- Hesap 3 Zernio/hatırlatma: #182 için kurulu görev yok.

## 4. Yapılan / yapılamayan kontroller
- Yapıldı: kontrol.py arastirma/metin/kaynak/teslim 182 (0 hata), kontrol.py gorsel yeni 15 dosya (0 hata), Commons adı grep (tekrar yok), kişiler gözle tanımlandı.
- Yapılamadı: Milliyet 16.04.1964 sayfası (gastearsivi 403), Hürriyet 13.01.1966 sayfası, İnönü'nün 13.06.1964 cevabı.

Hesap: 3
