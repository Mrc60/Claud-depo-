B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy)
TB=(0.07,0.93,0.09,0.91)
K={
'tm':k('141_tomtas_b.jpg',"TOMTAŞ reklamı, 1920'ler · kamu malı","Kamu malı","Uçak resmi ve Osmanlıca-Latin harfli Tomtasch yazısı (eski reklam)",.5,box=(0.03,0.97,0.02,0.98)),
'a2':k('141_a20_sdasm.jpg',"Türk Junkers A20 uçakları (1925) · SDASM Arşivi, kısıtlama yok","Kısıtlama yok","Kanatlarında ay-yıldız ve kare işaret olan Junkers A20 uçakları",.45),
'es':k('141_eskisehir1925.jpg',"Eskişehir hava alanı, havadan (1925) · kamu malı","Kamu malı","Havadan hava alanı: dizili uçaklar, hangarlar, kıvrılan nehir",.5,box=(0.03,0.97,0.03,0.97)),
'h1':k('141_hugo_junkers1929.jpg',"Hugo Junkers (1929) · Hugo Erfurth, kamu malı","Kamu malı","Ak saçlı, takım elbiseli Hugo Junkers portresi",.5,oy=.15),
'cz':k('141_a20_cizim1927.png',"Junkers A20 çizimi (1927) · Le Document aéronautique, kamu malı","Kamu malı","Junkers A20 uçağının yandan ve üstten teknik çizimi",.5),
'iz':k('141_izmir_atolye.jpg',"İzmir bakım atölyesinde Türk teknisyenler · kamu malı","Kamu malı","Atölyede uçak motorları başında üniformalı teknisyenler",.4),
'de':k('141_dessau.jpg',"Dessau'daki Junkers fabrikası · Bundesarchiv, CC BY-SA 3.0 de","CC BY-SA 3.0 de","Havadan Junkers fabrikası: hangarlar ve fabrika binaları",.4,box=(0,0.8,0,1)),
'ek':k('141_junkers_ekip.jpg',"Hugo Junkers ve çalışma arkadaşları · Bundesarchiv, CC BY-SA 3.0 de","CC BY-SA 3.0 de","Pervaneli uçağın önünde paltolu, şapkalı adamlar",.4,oy=.25),
'hb':k('141_hugo_junkers_b.jpg',"Hugo Junkers masa başında · kamu malı","Kamu malı","Masada kâğıtların başında oturan Hugo Junkers",.5,oy=.15),
'ni':k('141_nieuport_tr.jpg',"Türk hava kuvvetlerinde Nieuport uçağı ve pilotlar · kamu malı","Kamu malı","Uçağın önünde oturan Türk pilotlar ve askerler",.45),
'a3':k('141_a35w.jpg',"Junkers A35 çizimi (1927) · Le Document aéronautique, kamu malı","Kamu malı","Junkers A35 deniz uçağı çizimi",.5),
'hj':k('141_hugo_junkers_ba.jpg',"Hugo Junkers · Bundesarchiv, CC BY-SA 3.0 de","CC BY-SA 3.0 de","Siyah takım elbiseli Hugo Junkers portresi",.5,oy=.15),
'ks':k('141_kayseri_lise1930.png',"Kayseri (19 Kasım 1930) · kamu malı","Kamu malı","Kayseri'de bir okul önünde toplanan kalabalık (1930)",.5),
'f1':k('141_junkers_f13.jpg',"Kayseri'de TOMTAŞ hangarları ve Türk Junkers F13 (1925) · kamu malı","Kamu malı","Yarım daire hangarların önünde tek motorlu Junkers F13",.45),
'hy':k('141_hava_yollari1925.jpg',"Türkiye hava yolları haritası (1925) · Francis J. Field, kamu malı","Kamu malı","Batı Anadolu hava yollarını gösteren eski harita (İngilizce)",.5,hz=0.5,box=(0.04,0.96,0.03,0.97)),
'g23':k('141_g23_cizim.png',"Junkers G.23 çizimi (1926) · Les Ailes, kamu malı","Kamu malı","Üç motorlu Junkers yolcu uçağının önden, yandan ve üstten çizimi",.5),
'an':k('141_a35_naca.png',"Junkers A35 çizimi · NACA, kamu malı","Kamu malı","Junkers A35 uçağının ölçülü teknik çizimi",.5),
'g24':k('141_g24_kabin.jpg',"Junkers G.24 yolcu kabini (1926) · L'Aéronautique, kamu malı","Kamu malı","Junkers yolcu uçağının içi: deri koltuklar ve pencereler",.5),
'ip':k('141_ismet_1927.jpg',"İsmet Paşa'nın imzalı portresi (Ankara, 1926) · Museo Pietro Canonica, kamu malı","Kamu malı","Takım elbiseli, bıyıklı İsmet Paşa portresi, köşede imza",.55,box=(0.03,0.98,0.02,0.97),oy=.2),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(x0+cx*(x1-x0)-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
