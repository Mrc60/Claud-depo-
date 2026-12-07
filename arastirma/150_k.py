B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
R={"renkli":"TEK1 07.12 (günümüz Meclisi renkli olsun, siyah-beyaz hoş olmaz)"}
T={"temsili":"TEK1 07.12 (mahkeme salonu kullanılsın; temsili görsel izni)"}
T2={"temsili":"TEK1 07.12 (33 için mahkeme görseli bul, siyah beyaz ekle; 3 sahne için hangisi uygunsa koy)"}
K={
'ms':k('150_mahkeme_salonu_1902.jpg',"Mahkeme salonu, 1902 (temsili; State Library Queensland) · kamu malı","Kamu malı","Boş, eski bir mahkeme salonu: kürsü, sıralar, parmaklık",.5,on=T),
'tk':k('150_tck765_m440.jpg',"765 sayılı Türk Ceza Kanunu, m.440-441 (1926 metni) · mevzuat.gov.tr","Kamu malı","Kanun metni: Madde 440 ve Madde 441",.45,hz=0.5,kay="mevzuat.gov.tr",yk={"hedef":[0.45,0.42],"son":0.4}),
'uk':k('150_ulucanlar_koridor.jpg',"Ulucanlar Cezaevi Müzesi, Ankara (günümüz) · Furkan Akkurt, CC BY-SA 4.0","CC BY-SA 4.0","Eski cezaevinin dar, karanlık geçidi ve merdiveni",.5,on=T),
'sk':k('150_sinop_koridor.jpg',"Sinop Cezaevi (günümüz) · Dosseman, CC BY-SA 4.0","CC BY-SA 4.0","Yüksek taş duvarlı eski cezaevi geçidi",.5,on=T),
'pu':k('150_puturge.jpg',"Pütürge, Malatya (günümüz) · Azrail4456, CC BY-SA 4.0","CC BY-SA 4.0","Pütürge'de dağlık arazi ve tepeler",.5),
'mt':k('150_mahkeme_toronto.jpg',"Mahkeme salonu (temsili; Toronto) · kamu malı","Kamu malı","Duvarında yargıç portreleri olan eski mahkeme salonu",.5,on=T),
'ah':k('150_adalet_heykeli_istanbul_barosu.jpg',"Adalet heykeli, İstanbul Barosu binası (günümüz) · Yair Haklai, CC BY-SA 4.0","CC BY-SA 4.0","Elinde terazi ve kılıç tutan adalet heykeli",.5,oy=.3,on=T),
'm8':k('053_meclis1928.jpg',"TBMM Genel Kurulu, 1928 · Wikimedia Commons, kamu malı","Kamu malı","Eski Meclis salonunda Genel Kurul oturumu",.5,on={"tekrar":"TEK1 07.12 (TBMM 1928 fotoğrafı tekrar kullanılsın, onayladım)"}),
'tb':k('150_torbali_istasyon.jpg',"Torbalı tren istasyonu (günümüz) · BSRF, CC BY-SA 4.0","CC BY-SA 4.0","Torbalı tren istasyonu binası ve raylar",.5),
'rg':k('150_rg23638_torbali_karar.jpg',"Resmî Gazete, 13 Mart 1999, sayı 23638: Anayasa Mahkemesi kararı (Torbalı)","Kamu malı","Resmî Gazete sayfası: Anayasa Mahkemesi kararı, itiraz yoluna başvuran Torbalı Asliye Ceza Mahkemesi",.5,hz=0.5,kay="Resmî Gazete",yk={"hedef":[0.45,0.30],"son":0.45}),
'af':k('150_afet_inan_konferans.jpg',"Afet İnan, kadın hakları konferansından sonra · kamu malı","Kamu malı","Afet İnan ve takım elbiseli erkekler (Atatürk kadraj dışında)",.6),
't1':k('150_tbmm_genelkurul.jpg',"TBMM Genel Kurulu (günümüz) · VOA, kamu malı","Kamu malı","Bugünkü Meclis Genel Kurul salonu, sıralarda milletvekilleri",.5,on=R),
't2':k('150_tbmm_genelkurul2.jpg',"TBMM Genel Kurulu (günümüz) · Yıldız Yazıcıoğlu (VOA), kamu malı","Kamu malı","Bugünkü Meclis Genel Kurul salonu, geniş açı",.5,on=R),
'fd':k('150_fevzi_cakmak_kizi_dugun.jpg',"Fevzi Çakmak'ın kızının düğünü · kamu malı","Kamu malı","Gelinlikli gelin ve davetli kadınlar",.38,oy=.3,on={"tekrar":"TEK1 07.12 (Fevzi Çakmak düğün fotoğrafını kullan, onaylıyorum)"}),
'ka':k('150_kadinlar_ataturk.jpg',"Atatürk portresi taşıyan kadınlar (Nationaal Archief) · kısıtsız","Kamu malı","Ellerinde Atatürk portresi tutan kadınlar ve askerler",.6,oy=.3),
'm1':k('150_mahkeme_turkiye.jpg',"Türkiye'de bir mahkeme salonu (temsili, günümüz) · Vikiçizer, CC BY-SA 3.0","CC BY-SA 3.0","Boş mahkeme salonu, duvarda \"Adalet mülkün temelidir\" yazısı",.5,on=T2),
'm2':k('150_mahkeme_salon2.jpg',"Türkiye'de bir mahkeme salonu (temsili, günümüz) · Vikiçizer, CC BY-SA 3.0","CC BY-SA 3.0","Hâkim kürsüsü, Türk bayrağı ve Atatürk büstü",.45,on=T2),
'ab':k('150_berlaymont.jpg',"Avrupa Komisyonu binası (Berlaymont), Brüksel (günümüz) · Cbliu, CC BY-SA 4.0","CC BY-SA 4.0","Brüksel'de Avrupa Komisyonu binası",.76),
'ay':k('115_anayasa_mah.jpg',"Anayasa Mahkemesi binası, Ankara (günümüz) · Murat Karabulut (VOA), kamu malı","Kamu malı","Anayasa Mahkemesi binasının önü, tabelası ve bayrak",.75,on={"tekrar":"TEK1 07.12 (AYM binası günümüz için uygunsa kullan)"}),
'bd':k('150_bosanma_davasi.jpg',"İstanbul'da bir boşanma davası (ABD Konsolosluk Mahkemesi) · kamu malı","Kamu malı","Masa başında oturan yargıçlar ve ayakta konuşan avukat",.5),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_,_,yk=K[f]
    if yk: return [0,0,1,1]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(x0+cx*(x1-x0)-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]

R2={"renkli":"TEK1 07.12 23:09 (renkli kalsın)"}
K.update({
'hm':k('150_hukuk_mektebi_acilis.jpg',"Ankara Adliye Hukuk Mektebi'nin açılış günü, 1925 · Cemal Işıksel, CC BY-SA 4.0","CC BY-SA 4.0","Hukuk Mektebi açılışında takım elbiseli kalabalık topluluk",.5),
'sb':k('150_sabanozu_gumerdigin.jpg',"Gümerdiğin, Şabanözü, Çankırı (2007, günümüz) · Mulazimoglu, kamu malı","Kamu malı","Şabanözü'ne bağlı köyde evler, ağaçlar ve minare",.5),
'tbb':k('150_tbmm_bina.jpg',"TBMM binası, Ankara (günümüz) · Makril, CC BY-SA 3.0","CC BY-SA 3.0","Meclis binası ve önündeki kabartmalı duvar",.5),
'trb':k('150_torbali_bahar.jpg',"Torbalı, İzmir (günümüz) · Halit Edip Özcan, CC BY-SA 3.0","CC BY-SA 3.0","Torbalı'da zeytin ağaçları altında papatya tarlası",.5),
'ap':k('150_avrupa_parlamentosu_2004.jpg',"Avrupa Parlamentosu genel kurul salonu, Brüksel, Haziran 2004 · CC BY 2.5","CC BY 2.5","Avrupa Parlamentosu'nun yarım daire genel kurul salonu",.5,on=R2),
'brr':k('150_berlaymont_renkli.jpg',"Avrupa Komisyonu binası (Berlaymont), Brüksel (günümüz) · Cbliu, CC BY-SA 4.0","CC BY-SA 4.0","Brüksel'de Avrupa Komisyonu binası",.76,on=R2),
})
K['bd']=K['bd'][:7]+({"tekrar":"TEK1 07.12 23:09 (19 numara kalsın; #126 tekrarı)"},)+K['bd'][8:]

R3={"renkli":"TEK1 08.12 00:24 (günümüz görseli siyah-beyaz yapılmaz, renkli + günümüz)"}
K.update({
'nk':k('126_noter_nikah_rorbye.jpg',"Osmanlı'da bir nikâh, tablo (Martinus Rørbye, 19. yy) · kamu malı","Kamu malı","Tablo: nikâh kıyılırken oturan erkekler ve peçeli kadınlar",.5,on={"tekrar":"TEK1 08.12 00:34 (9 numarayı kullan; #126 tekrarı)"}),
'm1c':k('150_mahkeme_turkiye_renkli.jpg',"Türkiye'de bir mahkeme salonu (günümüz) · Vikiçizer, CC BY-SA 3.0","CC BY-SA 3.0","Boş mahkeme salonu, duvarda \"Adalet mülkün temelidir\" yazısı",.5,on=R3),
'm2c':k('150_mahkeme_salon2_renkli.jpg',"Türkiye'de bir mahkeme salonu (günümüz) · Vikiçizer, CC BY-SA 3.0","CC BY-SA 3.0","Hâkim kürsüsü, Türk bayrağı ve Atatürk büstü",.45,on=R3),
'ahc':k('150_adalet_heykeli_renkli.jpg',"Adalet heykeli, İstanbul Barosu binası (günümüz) · Yair Haklai, CC BY-SA 4.0","CC BY-SA 4.0","Elinde terazi ve kılıç tutan adalet heykeli",.5,oy=.3,on=R3),
'ayc':k('150_aym_renkli.jpg',"Anayasa Mahkemesi binası, Ankara (günümüz) · Murat Karabulut (VOA), kamu malı","Kamu malı","Anayasa Mahkemesi binasının önü, tabelası ve bayrak",.75,on={**R3,"tekrar":"TEK1 07.12 (AYM binası günümüz için uygunsa kullan)"}),
})
