B='assets/belgeler/'
TK={"tekrar":"TEK1 29.11 (K-VI fotoğrafını #069'dan tekrar kullan)"}
RN={"renkli":"TEK1 29.11 (bugünkü Hürkuş uçağının renkli fotoğrafını koy)"}
C="Commons"; KM="Kamu malı"
K={
'goz':('130_portre_gozluk.jpg',"Vecihi Hürkuş, 1920'ler",C,KM,"Pilot başlıklı, gözlüklü Vecihi Hürkuş portresi",(0,1,0,1),.5,None,1.0),
'izm':('130_izmir_harita.jpg',"İzmir haritası, 1922",C,KM,"Eski İzmir şehir haritası, körfez ve mahalleler",(0,1,0,1),.55,None,0.5),
'mon':('130_osm_montaj.jpg',"Uçak montajı, 1910'lar",C,KM,"Atölyede uçak motoru üzerinde çalışan adamlar",(0,1,0,1),.62,None,1.0),
'yap':('130_k6_yapim.jpg',"Vecihi K-VI yapım aşamasında",C,KM,"İskeleti açıkta, yapımı süren çift kanatlı uçak",(0,1,0,1),.5,None,1.0),
'sak':('130_sakarya_ucak.jpg',"Türk havacıları, 1920'ler",C,KM,"Bir uçağın önünde toplu duran havacılar",(0,1,0,1),.6,None,1.0),
'usk':('130_uskudar_ucak.jpg',"Türk havacıları, 1920'ler",C,KM,"Üsküdar Tayyaresi önünde duran ve oturan adamlar",(0,1,0,1),.45,None,1.0),
'k6a':('130_k6_ucak.jpg',"Vecihi K-VI, 1925",C,KM,"Vecihi K-VI çift kanatlı uçağı, gövdesi",(0,1,0,1),.42,TK,1.0),
'k6b':('130_k6_ucak.jpg',"Vecihi K-VI, 1925",C,KM,"Vecihi K-VI uçağının kuyruğu, ay yıldız",(0,1,0,1),.82,TK,1.0),
'hav':('130_hm_yandan.jpg',"Vecihi'nin uçağı meydanda (Hakimiyet-i Milliye, 1930)",C,KM,"Meydanda duran çift kanatlı uçak",(0,1,0,1),.4,None,1.0),
'pil':('130_osm_pilotlar.jpg',"Türk pilotları, 1910'lar",C,KM,"Uçak önünde toplu fotoğraf veren pilotlar",(0,1,0,1),.5,None,1.0),
'cev':('130_cevad_abbas.jpg',"Türk havacılık heyeti, 1925",C,KM,"Hangar önünde sıra hâlinde duran subaylar",(0,1,.05,.88),.5,None,1.0),
'ist':('130_portre_istiklal.jpg',"Vecihi Hürkuş, Kurtuluş Savaşı yılları",C,KM,"Asker üniformalı Vecihi Hürkuş portresi",(0,1,0,1),.5,None,1.0),
'uze':('130_hm_uzerinde.jpg',"Vecihi Hürkuş (Hakimiyet-i Milliye, 1930)",C,KM,"Vecihi uçağın kanadında oturuyor",(0,1,0,1),.5,None,1.0),
'xiv':('130_xiv_yaninda.jpg',"Vecihi Hürkuş ve Vecihi XIV, 1930",C,KM,"Vecihi uçağının önünde duruyor",(0,1,0,1),.42,None,1.0),
'mil':('130_milliyet_sayfa.jpg',"Milliyet, 29 Eylül 1930",C,KM,"Gazete: Vecihi B. tayyaresi, Dün kendi yaptığı tayyare ile uçtu",(0,1,0,1),.5,None,0.5),
'tre':('130_tren_istasyon.jpg',"Tren istasyonu, Çekoslovakya 1930 (P. Koblic)",C,KM,"Buharlı lokomotifler ve raylar, yukarıdan",(0,1,0,1),.5,None,1.0),
'hsp':('130_havacilik_spor.jpg',"Vecihi XIV (Havacılık ve Spor, 1930)",C,KM,"TC tescilli çift kanatlı uçak ve yanında iki kişi",(0,1,0,1),.47,None,1.0),
'hbo':('130_hurkus_bourget.jpg',"Hürkuş eğitim uçağı (2017)","Marie-Lan Nguyen, Commons","CC BY 4.0","Havada uçan Hürkuş eğitim uçağı",(0,1,0,1),.45,RN,1.0),
'ada':('130_hm_adamlar.jpg',"Vecihi XIV başında (Hakimiyet-i Milliye, 1930)",C,KM,"Uçağın yanında konuşan dört adam",(0,1,0,1),.62,None,1.0),
'htk':('130_hurkus_teknofest.jpg',"Hürkuş, Teknofest İzmir 2023","ToprakM, Commons","CC BY-SA 4.0","Yerde duran kırmızı beyaz Hürkuş uçağı",(0,1,.3,.95),.42,RN,1.0),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
