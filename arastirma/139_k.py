B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy)
TB=(0.07,0.93,0.09,0.91)
K={
'nk':k('139_nk1878.jpg',"Namık Kemal (1878) · Abdullah Frères, kamu malı","Kamu malı","Namık Kemal portresi, papyon ve ceketle",.5,oy=.15),
'ga':k('139_gullu_agop.jpg',"Güllü Agop, Gedikpaşa'daki Osmanlı Tiyatrosu kumpanyasının sahibi · kamu malı","Kamu malı","Güllü Agop portresi (oval çerçeveli eski fotoğraf)",.5,oy=.15),
'n2':k('139_nk2.jpg',"Namık Kemal · kamu malı","Kamu malı","Namık Kemal portresi (eski baskı)",.5,box=(0,1,0,.86),oy=.15),
'ty':k('139_tiyatro26.jpg',"Osmanlı Tiyatrosu (Gedikpaşa) amblemi · Ahmet Refik, Yakın Çağlarda Türk Tiyatrosu Tarihi (1934), kamu malı","Kamu malı","Osmanlı Tiyatrosu yazılı çadır biçimli amblem (çizim)",.45),
'n6':k('139_nk6.jpg',"Namık Kemal ve bir arkadaşı (1867) · Charles Reutlinger, kamu malı","Kamu malı","Ayakta iki kişi, fesli ve takım elbiseli (stüdyo fotoğrafı)",.5,box=(0.08,0.92,0.05,0.88)),
'am':k('139_ahmet_mithat.jpg',"Ahmed Midhat Efendi, Namık Kemal'le birlikte sürülenlerden · kamu malı","Kamu malı","Fesli, sakallı Ahmed Midhat portresi",.5,oy=.15),
'az':k('139_abdulaziz1863.jpg',"Sultan Abdülaziz (1863) · Abdullah Frères, kamu malı","Kamu malı","Fesli, sakallı Sultan Abdülaziz, yandan portre",.5,oy=.15),
't1':k('139_magosa_t5.jpg',"Magosa, Kıbrıs (1878) · John Thomson, Wellcome Collection, CC BY 4.0","CC BY 4.0","Magosa'ya bakış: ağaçlar, evler, uzakta katedral",.5,box=TB),
't3':k('139_magosa_t3.jpg',"Magosa'da taş yıkıntılar (1878) · John Thomson, Wellcome Collection, CC BY 4.0","CC BY 4.0","Taş duvar ve yıkıntılar, yanında oturan bir adam",.3,box=TB),
'mu':k('139_murad5.png',"Veliaht Murad Efendi, sonra V. Murad · Abdullah Frères, kamu malı","Kamu malı","Fesli, nişanlı genç Murad Efendi",.5,oy=.15),
'as':k('139_abdulaziz_son.jpg',"Sultan Abdülaziz'in son fotoğrafı (1876) · Vassilaki Kargopoulo, kamu malı","Kamu malı","Ortada oturan Abdülaziz, iki yanında ayakta iki kişi",.5,box=(0.04,0.96,0.04,0.96)),
'mi':k('139_midilli1890.jpg',"Midilli (1890'lar) · Robert Koldewey, CC BY-SA 4.0","CC BY-SA 4.0","Midilli limanı, kıyıda evler ve kayıklar",.55,box=(0.02,0.98,0.03,0.9)),
'ro':k('139_rodos.jpg',"Rodos surları (1890-1928) · N. Catsimpoolas / DPLA, kamu malı","Kamu malı","Rodos'ta taş surlar ve kule",.5,box=(0.03,0.97,0.03,0.97)),
'sa':k('139_sakiz.jpg',"Sakız adası, Kambos (1881 öncesi, gravür) · kamu malı","Kamu malı","Sakız'da taş köşk ve merdiven (gravür)",.5,box=(0.02,0.98,0.02,0.86)),
'bo':k('139_bolayir1878.jpg',"Bolayır kıyısı (1878, gravür) · Illustrated London News, kamu malı","Kamu malı","Bolayır açıklarında gemiler ve kıyı (gravür)",.55,box=(0.02,0.98,0.02,0.47)),
'n1':k('139_nk1.jpg',"Namık Kemal · kamu malı","Kamu malı","Ayakta, elinde kâğıt tutan Namık Kemal",.5,box=(0,1,0.02,0.98),oy=.2),
't2':k('139_magosa_t2.jpg',"Magosa'ya giden yol (1878) · John Thomson, Wellcome Collection, CC BY 4.0","CC BY 4.0","Toprak yol, taş duvarlar, uzakta Magosa",.45,box=TB),
}

K['nk']=k('139_nk2.jpg',"Namık Kemal · kamu malı","Kamu malı","Namık Kemal portresi (eski baskı)",.5,box=(0,1,0,.86),oy=.15)
K['n2']=k('139_tiyatro37.jpg',"Namık Kemal · Ahmet Refik, Yakın Çağlarda Türk Tiyatrosu Tarihi (1934), kamu malı","Kamu malı","Oval çerçevede Namık Kemal portresi (kitap baskısı)",.5,box=(0.04,0.96,0.03,0.97),oy=.2)
K['n6']=k('139_nk1.jpg',"Namık Kemal · kamu malı","Kamu malı","Ayakta, elinde kâğıt tutan Namık Kemal",.5,box=(0,1,0.02,0.98),oy=.2)
K['am']=k('139_nk72.jpg',"Namık Kemal ve bir arkadaşı · kamu malı","Kamu malı","Fesli iki adam yan yana, biri sakallı (eski fotoğraf)",.5,box=(0.03,0.97,0.02,0.98),oy=.15)
K['n1']=k('139_nk2b.jpg',"Namık Kemal · Abdullah Frères, kamu malı","Kamu malı","Namık Kemal portresi, kartvizit fotoğraf",.5,box=(0.05,0.95,0.04,0.9),oy=.15)
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(x0+cx*(x1-x0)-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
