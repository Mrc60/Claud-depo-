B='assets/belgeler/'
C="Commons"; R={"renkli":"TEK1 01.12 12:03 ('Evet': türbe/Ulu Cami günümüz renkli)"}
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1)): return (p,bs,C,lis,gor,box,cx,on,hz)
K={
'pan':k('136_maras_panorama.jpg',"Maraş, genel görünüm (kartpostal, 1900'ler)","CC BY-SA","Kartpostalda yukarıdan Maraş şehri ve dağlar",.5),
'grv':k('136_maras_1879_gravur.jpg',"Maraş ve Ahır Dağı (gravür, Davis 1879)","Kamu malı","Gravürde Maraş evleri ve arkada karlı dağlar",.45,box=(0,1,.05,.86)),
'lam':k('136_antep_lamothe_giris.jpg',"Fransız generalin Antep'e girişi (1920)","Kamu malı","Sokakta atlı Fransız askerleri ve kalabalık",.55,box=(0,1,0,.91)),
'sub':k('136_antep_fransiz_subay.jpg',"Antep'te Fransız subay, lejyon askerleri ve Türk esirler (1921)","Kamu malı","Oturan ve ayakta duran Fransız subay, askerler ve esirler",.45,box=(0,1,0,.84)),
'kad':k('087_kadinlar1920.jpg',"1920'lerde Türk kadınları (İstanbul)","Kamu malı","Siyah çarşaflı kadınlar ayakta",.5,on={"tekrar":"TEK1 01.12 11:35 ('3 ve 5 i kullanma', 4 serbest)"}),
'kol':k('136_maras_kolej_1916.jpg',"Maraş'ta bir yapı (1916 tarihli kitaptan)","Kamu malı","İki katlı taş bina ve önünde boş alan",.4),
'kil':k('136_kilis_fransiz.jpg',"Kilis'te Fransız birlikleri (1919-1920)","Kamu malı","Caddede sıra hâlinde Fransız askerleri",.55),
'siv':k('136_sivas_heyet.jpg',"Mustafa Kemal ve Heyet-i Temsiliye, Sivas 1919 (LOC)","Kamu malı","Bahçede oturan ve ayakta duran fesli heyet üyeleri",.5),
'hey':k('136_antep_heyet.jpg',"Antep ileri gelenleri Fransız generalin karşısında","Kamu malı","Bina önünde toplanmış kalabalık ve askerler",.5,box=(0,1,0,.91)),
'mil':k('136_milisler_1920.jpg',"Kuva-yi Milliye atlı milisleri (1919-1920)","Kamu malı","Tüfekli atlı milisler",.5),
'kuv':k('136_kuvayi_milliye_1919.jpg',"Kuva-yi Milliye süvarileri (1919)","Kamu malı","Atlı ve yaya silahlı milisler",.5),
'abd':k('136_abdulmecid_biat.jpg',"Halife Abdülmecid'in biat alayı, İstanbul 1922","Kamu malı","Atlı Abdülmecid, askerler ve arkada Ayasofya",.45),
'tur':k('136_sutcu_turbe.jpg',"Sütçü İmam'ın türbesi, Kahramanmaraş (günümüz)","CC BY-SA 3.0 (Dilbirligi)","Kubbeli küçük türbe ve önünde yol",.5,on=R),
'ulu':k('136_ulucami_1990.jpg',"Maraş Ulu Camii (günümüz)","CC BY-SA 4.0 (Ziegler175)","Taş minare ve cami kubbeleri",.5,on=R),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
