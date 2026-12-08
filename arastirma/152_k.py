B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
TR={"renkli":"TEK1 08.12 17:49 (1:06 mahkeme, 1:10 Avrupa İnsan Hakları Mahkemesi görseli varsa koy)"}
TK={"tekrar":"TEK1 08.12 16:16 (depo panosu 3, 4, 6, 7, 8 kullanılsın)"}
K={
'dg':k('152_dugun_1930lar_kibris.jpg',"1930'larda bir düğün fotoğrafı (Lefkoşa) · Commons, kamu malı","Kamu malı","Gelinlikli gelin ve takım elbiseli damat yan yana",.5,oy=.25),
'k1':k('079_kadin1935.jpg',"Kapadokya'da köylü bir kadın, 1935 · Matson Photo Service, Library of Congress, kamu malı","Kamu malı","Başörtülü köylü kadın, arkada peri bacası",.5,on=TK),
'tkm':k('152_tkm1926_m95.jpg',"743 sayılı Türk Kanunu Medenisi, m.95 (1926) · TBMM","Kamu malı","Kanun metni: Doksan beşinci madde, kadın için üç yüz gün",.4,hz=0.5,kay="TBMM",yk={"hedef":[0.42,0.23],"son":0.4}),
'a45':k('045_aile.jpg',"Mübadil Gencer ailesi, 1923 · Lozan Mübadilleri Vakfı","Kamu malı","Anne, baba ve çocuklardan oluşan aile",.5,on=TK),
'tmk':k('152_tmk2001_m132.jpg',"4721 sayılı Türk Medeni Kanunu, m.132 (2001) · mevzuat.gov.tr","Kamu malı","Kanun metni: Madde 132, kadın için bekleme süresi",.45,hz=0.5,kay="mevzuat.gov.tr",yk={"hedef":[0.44,0.31],"son":0.4}),
'k2':k('079_kadin1935b.jpg',"Kapadokya'da köylü bir kadın, 1935 · Matson Photo Service, Library of Congress, kamu malı","Kamu malı","Başörtülü kadın arkadan, karşısında peri bacası",.5,on=TK),
'cr':k('152_carsafli_kadinlar_loc.jpg',"Türk kadınları, İstanbul · Library of Congress, kamu malı","Kamu malı","Çarşaflı kadınlar ve bir çocuk oturuyor",.55),
'b1':k('152_peceli_kadinlar_ba1.jpg',"Peçeli Türk kadınları · Bundesarchiv Bild 137-012602, Klinghardt, CC BY-SA 3.0 de","CC BY-SA 3.0","Taş duvar önünde oturan peçeli kadınlar",.5),
'b2':k('152_peceli_kadinlar_ba2.jpg',"Türk kadınları · Bundesarchiv Bild 137-012603, Klinghardt, CC BY-SA 3.0 de","CC BY-SA 3.0","Sokakta yürüyen çarşaflı kadınlar",.6),
'an':k('152_ankara_sokak_1935.jpg',"Ankara'da bir cadde, 1935 · Matson Photo Service, Library of Congress, kamu malı","Kamu malı","Ankara'da cadde, yürüyen insanlar ve camiler",.3,box=(0.05,0.86,0.05,0.94)),
'er':k('138_erim1950_aile.jpg',"Bir aile, 1950","Kamu malı","Oturma odasında anne, baba ve çocuklar",.5,on=TK),
'ms':k('152_adliye_salon.jpg',"İstanbul Anadolu Adliyesi'nde bir duruşma salonu (günümüz) · Prætor, Commons, CC0","CC0","Boş duruşma salonu, sıralar ve hâkim kürsüsü",.5,on=TR),
'ab':k('152_aihm_salon3.jpg',"Avrupa İnsan Hakları Mahkemesi duruşma salonu, Strazburg (günümüz) · Adrian Grycuk, Commons, CC BY-SA 3.0 pl","CC BY-SA 3.0","Mahkeme kürsüsü üstünde 'European Court of Human Rights' yazısı, mavi halı",.5,on=TR),
'as':k('152_aihm_salon2.jpg',"Avrupa İnsan Hakları Mahkemesi duruşma salonu, Strazburg (günümüz) · Adrian Grycuk, Commons, CC BY-SA 3.0 pl","CC BY-SA 3.0","Geniş duruşma salonu, avukat masaları ve hâkim kürsüsü",.45,on=TR),
'aym':k('152_aym_bina.jpg',"Anayasa Mahkemesi binası, Ankara (günümüz) · Commons, kamu malı","Kamu malı","Anayasa Mahkemesi'nin modern binası ve önündeki alan",.5,on={"renkli":"TEK1 08.12 19:15 (A: AYM binası, günümüz renkli)","tekrar":"TEK1 08.12 19:15 (A: #36'daki AYM binası kullanılsın)"}),
'kb':k('107_kadin_isciler.jpg',"Sümerbank fabrikalarında kadın işçiler, 1937 · kamu malı","Kamu malı","Laboratuvarda çalışan genç kadın",.4,on=TK,box=(0.3,1,0.27,0.62)),
'is2':k('107_kadin_isciler.jpg',"Sümerbank fabrikalarında kadın işçiler, 1937 · kamu malı","Kamu malı","Masa başında kumaş üzerinde çalışan kadınlar",.62,on=TK,box=(0,1,0.57,0.97)),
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
