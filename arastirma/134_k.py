B='assets/belgeler/'
C="Commons"; KM="Kamu malı"; BY4="CC BY 4.0"; BYD="CC BY-SA 3.0 de"
K={
'per':('134_pera_dukkan.jpg',"Beyoğlu, Cadde-i Kebir'de dükkânlar, 1930'lar",C,KM,"Tramvay raylı cadde, dükkân tabelaları ve yürüyen insanlar",(0,1,0,1),.5,None,1.0),
'hal':('134_halic_1937.jpg',"Haliç üzerinden İstanbul, 1937 (Willy Pragher, LABW, CC BY 4.0)",C,BY4,"İskelede insanlar, kayıklar, arkada Süleymaniye",(0,1,0,1),.55,None,1.0),
'kap':('134_darulfunun_kapi.jpg',"Beyazıt'ta Darülfünun kapısı ve Beyazıt Kulesi, eski kartpostal",C,KM,"Büyük taş kapı, meydan ve sağda yüksek kule",(0,1,.06,1),.45,None,1.0),
'bin':('134_darulfunun_bina.jpg',"Süleymaniye ve önündeki Darülfünun binası, 1910'lar (W. H. Goodyear)",C,KM,"Kubbeli cami ve önünde uzun taş bina",(.05,.95,.05,.95),.5,None,1.0),
'huk':('134_hukuk_ders.jpg',"İstanbul Üniversitesi Hukuk Fakültesinde ders, 15 Aralık 1930 (Milliyet arşivi)",C,KM,"Sıralarda oturan hukuk öğrencileri, ortada Atatürk",(0,1,0,1),.42,None,1.0),
'ogr':('134_ogrenciler.jpg',"İstanbul Üniversitesi öğrencileri, 1930'lar (Nazan Ölçer Koleksiyonu)",C,KM,"Merdivende takım elbiseli genç erkek ve kadın öğrenciler",(0,1,0,1),.5,None,1.0),
'sok':('134_sokak_suleymaniye.jpg',"İstanbulda bir sokak, arkada Süleymaniye (Bundesarchiv, Bild 137-018648, CC BY-SA 3.0 de)",C,BYD,"Ahşap evler, eski bir sebil ve arkada cami",(0,1,0,.9),.4,None,1.0),
'cum':('134_cumhuriyet.jpg',"Cumhuriyet gazetesi, 20 Mayıs 1937",C,KM,"Gazete sayfası, büyük manşet ve fotoğraflar",(0,1,0,1),.5,None,0.5),
'ciw':('134_ciwl_zarf.jpg',"Yataklı Vagonlar Şirketinin İstanbul Pera Palas zarfı, 1912",C,KM,"Üstünde Compagnie Internationale des Wagons-Lits yazan mektup zarfı ve pul",(.02,.98,.02,.98),.3,None,0.5),
'tel':('134_telefon2.jpg',"1930'larda bir telefon santrali (Bell Telephone Magazine, 1937, ABD)",C,KM,"Santral başında kablo takan telefoncu kadın",(0,1,0,1),.5,None,1.0),
'vag':('134_vagon_personel.jpg',"Orient Express çalışanları, 1938",C,KM,"Vagon önünde iş kıyafetli dört çalışan",(0,1,0,1),.5,None,1.0),
'gos':('134_gosteri.jpg',"Türkiyede bir gösteri, 1922 (Bundesarchiv, Bild 137-012604, Klinghardt, CC BY-SA 3.0 de)",C,BYD,"Tramvay yolunda yürüyen kalabalık",(0,1,0,1),.5,None,1.0),
'kam':('134_kamondo.jpg',"Galatada Kamondo Merdivenleri, 1937 (Willy Pragher, LABW, CC BY 4.0)",C,BY4,"Kıvrımlı taş merdiven ve çıkan insanlar",(0,1,.03,1),.5,None,1.0),
'hah':('134_hahambasi.jpg',"Hahambaşı Hayim Nahum Efendi, eski kartpostal",C,KM,"Kalpaklı, sakallı hahambaşı portresi",(0,1,0,1),.5,None,1.0),
'seh':('134_sehremaneti.jpg',"İstanbul Şehremaneti (belediye) binası, Servet-i Fünun, 1918",C,KM,"Büyük çok katlı bina ve önünde araba",(0,1,0,1),.5,None,1.0),
'sil':('134_silivri_gravur.jpg',"Silivri kalesi ve kasabası, gravür, 1832 (Francis Hervé)",C,KM,"Tepede kale, köprü ve kıyı, gravür",(.03,.97,.04,.9),.35,None,1.0),
'mec':('134_meclis_bahce.jpg',"Ankarada ikinci TBMM binası ve bahçesi (Basın Yayın Genel Müdürlüğü)",C,KM,"Havuzlu bahçe ve arkada meclis binası",(0,1,0,1),.5,None,1.0),
'mis':('134_misir_carsisi_1937.jpg',"Mısır Çarşısı çıkışı, 1937 (Willy Pragher, LABW, CC BY 4.0)",C,BY4,"Kemerli kapıdan çıkan ve yürüyen insanlar",(0,1,0,1),.5,None,1.0),
'esk':('134_eskici_1937.jpg',"İstanbulda bir eskici dükkânı, 1937 (Willy Pragher, LABW, CC BY 4.0)",C,BY4,"Asılı eski giysiler ve eşyalar arasında insanlar",(0,1,0,1),.5,None,1.0),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
