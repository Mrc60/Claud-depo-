B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
T="TEK1 11.12 05:20 (bulamazsan depoya bak)"
R="TEK1 11.12 18:00 (Kullan)"
K={
'gk':k('162_galata_kule.jpg',"Galata Kulesi, 19. yüzyıl · Abdullah Frères, Commons, kamu malı","Kamu malı","Galata Kulesi ve çevresindeki binalar",.5,box=(.08,.92,.1,.84)),
'gg':k('162_galata_gravur.jpg',"Galata Kulesi ve Boğaz kayıkçıları, gravür (1883) · E. De Amicis, Commons, kamu malı","Kamu malı","Uzakta Galata Kulesi, önde vapurlar ve kayıklar, gravür",.5),
'sey':k('162_seyahatname670.jpg',"Evliya Çelebi Seyahatnamesi, 1. cilt, İkdam baskısı 1896, s. 670 · archive.org, kamu malı","Kamu malı","Osmanlıca basılı sayfa, Seyahatname",.5,hz=0.5,kay="archive.org",yk={"hedef":[0.5,0.42],"son":0.5}),
'ga':k('162_galata_album.jpg',"Galata Kulesi · Abdullah Frères, Library of Congress, kamu malı","Kamu malı","Yakından taş Galata Kulesi",.5),
'okm':k('162_okmeydani_gravur.jpg',"Okmeydanı'ndan Haliç, gravür (1838) · W. H. Bartlett, Commons, kamu malı","Kamu malı","Ağaçlı tepeden Haliç ve şehir manzarası, gravür",.35,box=(0,1,0,.82)),
'gs':k('162_galata_sokak.jpg',"Galata Kulesi'ne çıkan sokak · Sébah & Joaillier, Commons, kamu malı","Kamu malı","Dar sokağın sonunda Galata Kulesi",.5),
'bu':k('162_bogaz_uskudar.jpg',"Galata'dan Üsküdar yönü, 1870'ler · Commons, kamu malı","Kamu malı","Damlar üzerinden Boğaz ve karşı kıyı, gemiler",.5),
'mg':k('162_murad_gravur.jpg',"Sultan IV. Murad, gravür · Commons, CC0","CC0","Kavuklu padişah portresi, oval çerçeveli gravür",.5,box=(.08,.92,.04,.96)),
'ma':k('162_murad_ayakta.jpg',"IV. Murad, gravür · Library of Congress, kamu malı","Kamu malı","Ayakta duran kavuklu padişah, gravür",.5,on={"tekrar":T}),
'cp':k('162_cezayir_panorama.jpg',"Cezayir panoraması, 1880-1900 dolayları · Rijksmuseum, CC0","CC0","Beyaz evlerle dolu kıyı şehri, Cezayir",.5,box=(.12,.88,.18,.86),kay="Rijksmuseum"),
'cm':k('162_cezayir_mol_cizim.jpg',"Cezayir limanı, çizim (1830'lar) · A. Letouzé de Longuemar, Commons, kamu malı","Kamu malı","Denize uzanan kale ve liman, karakalem",.62),
'kk':k('162_kizkulesi087.jpg',"Kız Kulesi, eski fotoğraf · Commons, kamu malı","Kamu malı","Denizde Kız Kulesi",.5,on={"tekrar":T}),
'gko':k('162_galata_koprusu.jpg',"Galata Köprüsü · Sébah & Joaillier, Commons, kamu malı","Kamu malı","Kalabalık köprü ve arkada Galata Kulesi",.62),
'ph':k('162_panorama_halic.jpg',"Galata ve İstanbul panoraması, kartpostal · Commons, kamu malı","Kamu malı","Yukarıdan şehir, Haliç ve camiler",.5,box=(0,1,.12,1)),
'ku':k('162_kuleden_uskudar.jpg',"Galata Kulesi'nden İstanbul panoraması · M. Iranian, Gallica, kamu malı","Kamu malı","Kuleden bakış: damlar, deniz ve gemiler",.5,box=(.06,.94,.08,.92)),
'ort':k('162_ortayli2023.jpg',"İlber Ortaylı, 2023 · Kayra, Commons, CC BY 4.0 (günümüz, renkli)","CC BY 4.0","Mikrofonla konuşan yaşlı adam, İlber Ortaylı",.42,on={"renkli":R}),
'g93':k('162_galata_kule093.jpg',"Galata Kulesi, 20. yüzyıl başı · Agence Rol, Commons, kamu malı","Kamu malı","Galata Kulesi ve önünde binalar",.5,on={"tekrar":T},box=(0,1,0,.9)),
'pul':k('162_pul1950_kart.jpg',"1950 PTT pulu: Hezarfen'in uçuşu (ICAO kongresi) · Commons, kamu malı; arka plan Berggren panoraması 1880'ler","Kamu malı","Galata Kulesi ve kanatlı adam resimli mavi pul",.5,on={"renkli":R,"tekrar":T}),
'gaf':k('162_galata_koprusu_af.jpg',"Galata Köprüsü ve Pera, 1880-1900 · Abdullah Frères, Commons, kamu malı","Kamu malı","Köprü, kayıklar ve uzakta Pera sırtları",.5),
'kh':k('162_kayiklar_halic.jpg',"Haliç'te kayıklar, gravür (1883) · E. De Amicis, Commons, kamu malı","Kamu malı","Haliç'te kayıklar ve kıyı, gravür",.5,on={"tekrar":T}),
'bg':k('162_bogaz_gravur.jpg',"İstanbul'da ahşap evler, gravür (1839) · Internet Archive, kamu malı","Kamu malı","Kıyıda ahşap evler ve tekneler, gravür",.5,on={"tekrar":T}),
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
