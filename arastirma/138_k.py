B='assets/belgeler/'
C="Commons"; T={"temsili":"TEK1 02.12 10:04 ('2 3': yabancı hasat ve günümüz tarla görselleri)"}
R={**T,"renkli":"TEK1 02.12 10:04 ('2 3': renkli günümüz tarla, siyah-beyaza çevrildi)"}
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C): return (p,bs,kay,lis,gor,box,cx,on,hz)
K={
't1':k('138_tarla1.jpg',"Haşhaş tarlası, Türkiye (günümüz) · Bernard Gagnon, CC BY-SA 3.0","CC BY-SA 3.0","Geniş yeşil haşhaş tarlası, arkada dağ",.5,on=R),
'p10':k('138_tarla_pano10.jpg',"Haşhaş tarlası, Afyon yöresi (günümüz) · hursitakinci, CC BY-SA 3.0","CC BY-SA 3.0","Yakından haşhaş kapsülleri",.5,on=R),
'ovl':k('138_nixon_oval.jpg',"Başkan Richard Nixon, Oval Ofis (1970'ler) · Beyaz Saray / NARA, kamu malı","Kamu malı","Oval Ofis'te masasında oturan Nixon",.35,kay="NARA"),
'hin':k('138_hasat_hindistan.jpg',"Haşhaş hasadı, Hindistan (1890'lar) · Kurt Boeck, kamu malı","Kamu malı","Haşhaş tarlasında çalışan köylüler",.5,on=T),
'alm':k('138_hasat_almanya.jpg',"Haşhaş hasadı, Almanya (1950'ler) · Bundesarchiv, CC BY-SA 3.0 de","CC BY-SA 3.0 de","Tarlada haşhaş toplayan çiftçiler",.5,on=T),
'fc':k('138_fc_ele_gecirme.png',"French Connection: ele geçirilen uyuşturucu (1970'ler) · BNDD, kamu malı","Kamu malı","Masada ele geçirilen paketlerin çevresinde ajanlar",.5),
'kap':k('138_kapsul_cizim1911.png',"Haşhaş kapsülü çizimi, Encyclopaedia Britannica 1911 (çizim), kamu malı","Kamu malı","Çizilmiş haşhaş kapsülü ve kesiti (çizim)",.24),
'e50':k('138_erim1950.jpg',"Nihat Erim (1950) · Akşam gazetesi, kamu malı","Kamu malı","Takım elbiseli Nihat Erim (gazete fotoğrafı)",.5,hz=.5),
'ewa':k('138_erim_washington1972.jpg',"Başbakan Nihat Erim Washington'da (1972; renkliden siyah-beyaza çevrildi) · Robert L. Knudsen, CC BY-SA 4.0","CC BY-SA 4.0","Kürsüde Nihat Erim ve yanında Nixon",.5),
'net':k('138_nixon_erim_toren.jpg',"Nixon ve Erim, Beyaz Saray karşılama töreni (1972; renkliden siyah-beyaza çevrildi) · NARA, kamu malı","Kamu malı","Askerî tören, Nixon ve Erim yürüyor",.5,kay="NARA"),
'man':k('138_hasat_mancurya.jpg',"Haşhaş hasadı (1930'lar, Mançurya) · kamu malı","Kamu malı","Tarlada haşhaş toplayan kadın",.22,on=T),
'rg':k('138_rg_1974.jpg',"Resmî Gazete, 1 Temmuz 1974, Karar 7/8522 (Başbakan B. Ecevit)","Kamu malı (Resmî Gazete)","Gazete sayfası: Kararnameler, 7/8522, B. ECEVİT imzası",.25,hz=.5,box=(0,.52,0,1),kay="Resmî Gazete 14932",on={"tekrar":"TEK1 02.12 11:40 ('Benzer olsun sorun yok': aynı kabine imza listesi #126 RG ile benzer)"}),
'ece':k('138_ecevit_chp1974.jpg',"Bülent Ecevit, CHP yemeği, Ankara (1974) · Juancho1222 (Commons, CC0)","CC0","Masada Bülent Ecevit (sağda, bıyıklı) ve partililer",.66,on={"lisans":"TEK1 02.12 11:40 ('ecevit i de koyabilirsin'; yükleyenin CC0 beyanı şüpheli olduğu söylendi)"}),
't4':k('138_tarla4.jpg',"Haşhaş tarlası, Türkiye (günümüz) · Bernard Gagnon, CC BY-SA 3.0","CC BY-SA 3.0","Beyaz çiçekli haşhaş tarlası",.5,on=R),
't5':k('138_tarla5.jpg',"Haşhaş kapsülleri, Türkiye (günümüz) · Bernard Gagnon, CC BY-SA 3.0","CC BY-SA 3.0","Yakından çizilmemiş haşhaş kapsülleri",.5,on=R),
'p13':k('138_tarla_pano13.jpg',"Haşhaş tarlası, Afyon yöresi (günümüz) · hursitakinci, CC BY-SA 3.0","CC BY-SA 3.0","Tarlada haşhaş kapsülleri",.5,on=R),
't3':k('138_tarla3.jpg',"Haşhaş tarlası, Türkiye (günümüz) · Bernard Gagnon, CC BY-SA 3.0","CC BY-SA 3.0","Haşhaş kapsülleri ve beyaz çiçek",.5,on=R),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
