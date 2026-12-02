B='assets/belgeler/'
C="Commons"; T={"tekrar":"TEK1 02.12 00:23 (seçtiklerim listesi)"}
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C): return (p,bs,kay,lis,gor,box,cx,on,hz)
K={
'kcc':k('079_kadincocuk1935.jpg',"Köyde kadınlar ve çocuklar (1930'lar)","Kamu malı","Sokakta duran küçük kızlar ve arkada kadınlar",.4,on=T),
'kk':k('126_koy_kadinlar.jpg',"Köylü kadınlar ve çocuklar","Kamu malı","Başörtülü köylü kadınlar, çocuk ve genç",.45,on=T),
'm26':k('133_meclis2_1926.jpg',"TBMM binası, Ankara (1920'ler)","Kamu malı","Taş Meclis binası ve önündeki cadde",.5,on=T),
'k26':k('137_kanun1926_m88.jpg',"743 sayılı Türk Kanunu Medenisi, 88. madde (1926)","Kamu malı (kanun metni, TBMM)","Kanun sayfası: Seksen sekizinci madde, erkek on sekiz kadın on yedi",.575,hz=.5,kay="TBMM Kanunlar Dergisi C.4"),
'koy':k('079_koy1935.jpg',"Anadolu'da bir köy (1930'lar)","Kamu malı","Taş köy evi ve önünde kadın",.5,on=T),
'bk':k('102_bilecik_kiz.jpg',"Küçük kız, Bilecik","Kamu malı","Yıkıntılar önünde ayakta küçük kız",.5,on=T,box=(0,1,.07,1)),
'gh':k('056_gelin_hazirlik.jpg',"Anadoluda köy düğünü, gelin (günümüz) · Gezer947, CC BY-SA 4.0","CC BY-SA 4.0","Duvaklı gelin ve yanında süslü kadın",.38,on={**T,"kalsin":"TEK1 02.12 01:37 ('Kalsın gerek yok': günümüz/Orta Asya görseli bilerek bırakıldı)"}),
'ger':k('137_gerekce_1938.jpg',"Hükümet gerekçesi, S. Sayısı 260 (1938)","Kamu malı (TBMM belgesi)","Gerekçe sayfası: yaş tashihi davaları 33 953",.5,hz=.5,kay="TBMM Zabıt Ceridesi D.5 C.26"),
'm28':k('053_meclis1928.jpg',"TBMM Genel Kurulu (1928)","Kamu malı","Meclis salonunda sıralarda oturan milletvekilleri ve kürsü",.45,on=T),
'sar':k('137_saracoglu.jpg',"Şükrü Saraçoğlu, Adliye Vekili","Kamu malı","Gözlüklü takım elbiseli Şükrü Saraçoğlu portresi",.5),
'k38':k('137_kanun3453_1938.jpg',"3453 sayılı Kanun (15 Haziran 1938)","Kamu malı (kanun metni, TBMM)","Kanun sayfası: Erkek on yedi, kadın on beş yaşını ikmal etmedikçe",.5,hz=.5,kay="TBMM Kanunlar Dergisi C.18"),
'g2':k('090_gelin.jpg',"Gelin ve yakınları (stereo fotoğraf, 1900'ler)","Kamu malı","Ortada duvaklı gelin, yanında kadınlar",.48,on=T,box=(.02,.49,.05,.95)),
'tut':k('137_tutanak_1938.jpg',"TBMM tutanağı, 15 Haziran 1938","Kamu malı (TBMM tutanağı)","Tutanak sayfası: Dr. Osman Şevki Uludağ konuşması",.25,hz=.5,box=(0,.53,.25,1),kay="TBMM Zabıt Ceridesi D.5 C.26"),
'kiz':k('079_kiz1935.jpg',"Genç köylü kız (1930'lar)","Kamu malı","Kaya önünde testi taşıyan genç kız",.5,on=T),
'sal':k('137_tbmm_salon_1922_sb.jpg',"TBMM toplantı salonu (1920'ler)","Kamu malı","Boş Meclis salonu, sıralar ve kürsü",.55,on={**T,"renkli":"TEK1 02.12 00:26 ('e22 istersen siyah beyaz yap')"},box=(.06,1,0,1)),
'men':k('137_mengi_dugun.jpg',"Bir düğün (1937)","Kamu malı","Salonda gelin, damat ve davetliler",.5),
'ga':k('063_gelin_at.jpg',"Gelinin baba evinden götürülmesi, Orta Asya, 1865-1872 · Türkistan Albümü, LOC","Kamu malı","At üstünde örtülü gelin",.5,on={**T,"kalsin":"TEK1 02.12 01:37 ('Kalsın gerek yok': günümüz/Orta Asya görseli bilerek bırakıldı)"}),
'dy':k('056_dugun_yemegi.jpg',"Köyde düğün yemeği","Kamu malı","Kazanda yemek pişiren kadınlar",.5,on=T),
'hal':k('056_kadin_halay.jpg',"Anadoluda köy düğünü (günümüz) · Gezer947, CC BY-SA 4.0","CC BY-SA 4.0","Yan yana halay çeken kadınlar, arkada dağlar",.5,on={**T,"kalsin":"TEK1 02.12 01:37 ('Kalsın gerek yok': günümüz/Orta Asya görseli bilerek bırakıldı)","sure":"TEK1 02.12 01:23 ('kapanıştaki görselle devam et, 10-12 sn kalsın sorun olmaz')"}),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
