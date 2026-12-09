# Hata analizi ve kesin önlemler (Hesap 2, 09.12.2026)
TEK1: "Hatalar nereden kaynaklanıyor sen bileceksin; ne kesin engellenir." MESAJLAR/CLAUDE/HAFIZA'daki ~200 hata kaydı tarandı.

## Hataların 5 kökü
1. **Kuralı o an hatırlamamak.** Kurallar uzun dosyalarda; hesap işe başlarken okumuyor ya da atlıyor (yorum işine SKILL/INCE_AYARLAR okumadan girmek, FB yasak listesine bakmadan konu önermek).
2. **Kontrol aracını çalıştırmamak ya da uyarıyı geçiştirmek.** kontrol.py vardı ama çağrılmadı veya "uyarı" deyip geçildi (8-10 sn kalan görsel, renkli görsel).
3. **Görmeden hüküm.** Dosya adına/künyeye bakıp karar (#157 "tekrar" sanma, Atatürk'lü düğün fotoğrafı, SALT sanma).
4. **Hafızadan bilgi.** Kaynağı açmadan cümle/cevap yazmak (tek kaynaklı cümle sese girdi, "kaynak bulamadık" yorumu).
5. **Muhakeme/zevk.** Görsel konuyu göstermiyor, bulanık yüz, kötü kadraj, ton. Makine tam yakalayamaz.

## Önlemler (hangisi kesin)
| Kök | Önlem | Kesinlik |
|---|---|---|
| 1, 2 | `python3 kontrol.py teslim NNN [mp4]` = tek kapı; bütün kontrolleri çalıştırır, sonda `TESLİM-NNN-OK-xxxxxx` ya da `HATA` basar. Teslim mesajında bu satır AYNEN yazılır; yoksa ya da HATA ise TEK1 kabul etmez. | Kesin (ölçülebilen her kural) |
| 2 | Sık atlanan uyarılar teslimde engel: görsel 8 sn üstü, sette X_ACIKLAMA, kaynak tablosu / 3 KONTROL dosyası eksik. Yeni tekrar eden hata = aynı gün kontrol.py'ye denetim. | Kesin |
| 1 | `kontrol.py fikir`: konu tekrarı + FB inceleme riski (14.01.2027'ye kadar). Konu önermeden önce zorunlu. | Kesin |
| 3 | Görsel kararı dosya adıyla verilmez; tekrar için kontrol.py bolum/gorsel sonucu ve bölüm JSON'ları esas. Her görsel önerisi panoda açılır. | Kural (alışkanlık) |
| 4 | Kaynak tablosu her cümleye 2 okunmuş kaynak; kontrol.py kaynak + teslim zorunlu kılar. | Kesin (tablo yoksa HATA) |
| 5 | Video/senaryo TEK1'e gitmeden diğer hesap kısa göz kontrolü yapar: söz kiminse görsel onun mu, yüz net mi, görsel konuyu gösteriyor mu, kadraj boş mu. | Azaltır (kesin değil) |

## Kalan risk (dürüst)
Zevk ve muhakeme hataları (5) sıfırlanamaz; çift göz ile azalır. Ölçülebilen her şey teslim kapısında durur.
