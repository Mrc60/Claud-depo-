B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
T="TEK1 10.12 23:39 (Görsel yetmezse depodan kullanırız uygun olanı)"
K={
'e33':k('161_einstein_1933.jpg',"Albert Einstein, 1933 · ACME Newspictures, Commons, kamu malı","Kamu malı","Pipolu Albert Einstein portresi",.5),
'egr':k('161_einstein_grup_1931.jpg',"Albert Einstein ve bilim insanları, 1931 · Smithsonian Institution, Commons, kısıtlama yok","Kısıtlama yok","Ortada Einstein, yanında takım elbiseli adamlar",.5),
'ile':k('161_inonu_leningrad_1932.jpg',"İsmet Paşa'nın Leningrad ziyareti, 1932 · Commons, kamu malı","Kamu malı","Yağmurlu meydanda yürüyen heyet ve denizciler",.5),
'kyk':k('161_kitap_yakma_1933.jpg',"Berlin, Opernplatz: kitap yakma, 10 Mayıs 1933 · Georg Pahl, Bundesarchiv Bild 102-14597, CC BY-SA 3.0 de","CC BY-SA 3.0 de","Gece meydanda yanan kitap yığını ve kalabalık",.5,kay="Bundesarchiv"),
'ebe':k('161_einstein_belcika_1933.jpg',"Einstein eşiyle Belçika'da, 1933 · Commons, kamu malı","Kamu malı","Kapı önünde oturan Einstein ve ailesiyle bir grup",.42),
'ank':k('161_ankara_bulvar_1937.jpg',"Ankara, Ulus'tan Cumhuriyet Bulvarı, 1937 · Basın Yayın Genel Müdürlüğü, Commons, kısıtlama yok","Kısıtlama yok","Atlı heykel ve uzanan ağaçlı bulvar, Ankara",.42,on={"tekrar":T},kay="BYEGM"),
'ipo':k('161_inonu_portre.jpg',"İsmet İnönü, 1930'lar · Commons, kamu malı","Kamu malı","Takım elbiseli İsmet İnönü portresi",.5,on={"tekrar":T}),
'ny':k('161_newyork_1932.jpg',"New York, 1932 dolayları · Samuel H. Gottscho, Commons, kamu malı","Kamu malı","Yukarıdan New York gökdelenleri, ortada Chrysler binası",.5),
'kyo':k('161_kitap_yakma_ogrenciler.jpg',"Berlin, Opernplatz: yakılacak kitapları taşıyan öğrenciler ve SA'lar, 10 Mayıs 1933 · Bundesarchiv Bild 102-14598, CC BY-SA 3.0 de","CC BY-SA 3.0 de","Kucaklarında kitap ve kâğıt taşıyan gençler",.5,kay="Bundesarchiv"),
'aiu':k('161_ataturk_iu_1933.jpg',"Atatürk İstanbul Üniversitesi'nde, 1933 · Commons, kamu malı","Kamu malı","Öğrencilerin arasında Atatürk",.7),
'rus':k('161_rustow_calisma.jpg',"Alexander Rüstow, 1933'te İstanbul Üniversitesi'ne gelen Alman iktisatçı · Hellmut Rüstow, CC BY-SA 3.0","CC BY-SA 3.0","Kitaplık önünde masada çalışan gözlüklü adam",.45),
'aue':k('161_auerbach_1930.jpg',"Erich Auerbach, 1930 dolayları; 1936'da İstanbul'a geldi · Commons, CC BY-SA 4.0","CC BY-SA 4.0","Takım elbiseli Erich Auerbach, yandan portre",.55,on={"tekrar":T},box=(0,1,0,.88)),
'imo':k('161_inonu_moskova_1932.jpg',"İsmet Paşa Moskova'da, 1932 · Commons, kamu malı","Kamu malı","Masada oturan İsmet Paşa ve heyet",.55),
'bey':k('161_beyazit_kapi_1913.jpg',"Beyazıt'ta Seraskerlik (bugün İstanbul Üniversitesi) kapısı, 1913 · Hermann Barth, Commons, kamu malı","Kamu malı","Geniş meydanın sonunda büyük kapı ve kule",.5,on={"tekrar":T},box=(0,1,.04,.9)),
'res':k('161_rustow_es.jpg',"Alexander Rüstow ve eşi · Hellmut Rüstow, CC BY-SA 3.0","CC BY-SA 3.0","Paltolu, şapkalı bir kadın ve adam kol kola",.5),
'kam':k('161_kitap_kamyon_1933.jpg',"Berlin: yakılacak kitaplarla dolu kamyon, 'Alman ruhuna aykırı' yazılı pankart, Mayıs 1933 · Narodowe Archiwum Cyfrowe, CC BY-SA 4.0","CC BY-SA 4.0","Kitap dolu kamyon, pankart ve kalabalık",.5,box=(0,1,0,.9)),
'onu':k('161_onuncu_yil_1933.jpg',"Cumhuriyetin 10. yılı töreni, Ankara, 29 Ekim 1933 · Commons, kamu malı","Kamu malı","Bayraklı kürsüde Atatürk, İnönü ve devlet erkânı",.5,on={"tekrar":T}),
'iuo':k('161_iu_ogrenciler.jpg',"İstanbul Üniversitesi'nde hoca ve öğrencileri, 1930'lar · Commons, kamu malı","Kamu malı","Merdivenlerde toplu fotoğraf veren hoca ve öğrenciler",.5,on={"tekrar":T}),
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
