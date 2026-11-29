B='assets/belgeler/'
C="Commons"; KM="Kamu malı"
K={
'b24a':('131_bjk_1924a.jpg',"Beşiktaş, 1923-24 şampiyon kadrosu",C,KM,"Siyah-beyaz çizgili formalı Beşiktaş futbolcuları",(0,1,0,1),.5,None,1.0),
'gsfb':('131_gs_fb_1924.jpg',"Galatasaray ve Fenerbahçe futbolcuları, 1924-25",C,KM,"Kışla binası önünde toplu fotoğraf veren futbolcular",(0,1,0,1),.45,None,1.0),
'har':('131_taksim_harita1922.jpg',"Taksim haritası, 1922 (Taxim Kichlasi = Taksim Kışlası)",C,KM,"Eski haritada Taksim Kışlası ve çevresi",(0,1,0,1),.35,None,0.5),
'b20s5':('131_bjk_1920s5.jpg',"Beşiktaş futbolcuları, 1920'ler",C,KM,"Futbolcular ve seyirciler toplu hâlde",(0,1,0,1),.5,None,1.0),
'gs25':('131_gs_1925.jpg',"Galatasaray, 1925-26 (Cevat Çobanlı)",C,KM,"Galatasaray futbolcuları toplu fotoğraf",(0,1,0,1),.5,None,1.0),
'b24c':('131_bjk_1924c.jpg',"Beşiktaş kadrosu, 1924",C,KM,"Çizgili formalı futbolcular, öndeki top",(0,1,0,1),.5,None,1.0),
'kb':('131_kisla_berggren.jpg',"Taksim Topçu Kışlası (G. Berggren)",C,KM,"Kubbeli, büyük kışla binasının cephesi",(0,1,0,1),.5,None,1.0),
'k2':('131_kisla2.jpg',"Taksim Topçu Kışlası (Abdullah Frères)",C,KM,"Kışla binasının giriş kapısı",(0,1,0,1),.5,None,1.0),
'ref':('131_refik_osman.jpg',"Refik Osman Top",C,KM,"Siyah-beyaz çizgili formalı futbolcu portresi",(0,1,0,1),.5,None,1.0),
'b24b':('131_bjk_1924b.jpg',"Beşiktaş kadrosu, 1924",C,KM,"Sıraya dizilmiş çizgili formalı futbolcular",(0,1,0,1),.5,None,1.0),
'kupa':('131_bjk_kupa.jpg',"Beşiktaş, 1920'ler",C,KM,"Kupa ve flamalarla poz veren takım",(0,1,0,1),.5,None,1.0),
'b20s':('131_bjk_1920s.jpg',"Beşiktaş, Taksim Stadı, 1920'ler",C,KM,"Kışla önündeki sahada sıra hâlinde futbolcular",(0,1,0,1),.6,None,1.0),
'leb':('131_leblebi_mehmed.jpg',"Galatasaraylı Mehmet Leblebi (Gol Spor, 1925)",C,KM,"Çizgili formalı genç futbolcu portresi",(0,1,0,1),.5,None,1.0),
'gun':('131_gunduz.jpg',"Gündüz Kılıç (Yeni Sabah, 1950)",C,KM,"Gündüz Kılıç portresi",(0,1,.0,.92),.5,None,1.0),
'kis':('131_kisla.jpg',"Taksim Topçu Kışlası",C,KM,"Kubbeli kışla binası ve önündeki demir parmaklık",(0,1,0,1),.5,None,1.0),
'mey':('131_taksim_meydan.jpg',"Taksim Meydanı ve Cumhuriyet Anıtı",C,KM,"Meydanda tramvaylar ve anıt",(0,1,0,1),.45,None,1.0),
'sla':('131_gs_slavya1925.jpg',"Galatasaray, 1925 (Gol Spor)",C,KM,"Galatasaray ve rakip takım toplu fotoğraf",(0,1,0,1),.4,None,1.0),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
