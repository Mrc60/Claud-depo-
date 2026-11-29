B='assets/belgeler/'
C="Commons"; KM="Kamu malı"; BY="CC BY-SA 4.0"
TK={"tekrar":"TEK1 30.11 ('bulamazsan evdekilerden kullan')"}
RN={"renkli":"TEK1 30.11 (Kahn renkli Meclis fotoğrafı: '1 kullan')"}
TR={"tekrar":"TEK1 30.11 ('bulamazsan evdekilerden kullan')","renkli":"TEK1 30.11 (Kahn renkli: '1 kullan')"}
K={
'rih':('133_istanbul_rihtim.jpg',"İstanbul rıhtımı ve liman, 1920'ler (Agence Rol, BnF Gallica)",C,KM,"Limanda kayıklar ve rıhtım",(.02,.98,.14,.95),.45,None,1.0),
'ati':('133_atina1935.jpg',"Atina, Stadiou Caddesi, 1930'lar",C,KM,"Atinada kalabalık bir cadde ve yürüyen insanlar",(0,1,0,1),.42,None,1.0),
'hal':('133_halep_sokak.jpg',"Halep, eski şehirde bir sokak, 1930'lar (BnF Gallica)",C,KM,"Taş duvarlı dar sokak ve arkada minare",(.06,.94,.04,.9),.5,None,1.0),
'ing':('133_ingiliz_asker.jpg',"İşgal altındaki İstanbulda İngiliz askerleri (Agence Rol, BnF Gallica)",C,KM,"Tüfekli İngiliz askerleri yürüyor, arkada cami",(.02,.98,.03,.95),.4,None,1.0),
'loz':('133_lozan_delegeler.jpg',"Lozan Konferansı delegeleri, 1923 (Frank-Henri Jullien)",C,KM,"Ağaç altında oturan ve ayakta duran takım elbiseli delegeler",(0,1,0,1),.5,None,1.0),
'pas':('133_pasaport1912.jpg',"Osmanlı pasaportu, 1912",C,KM,"Empire Ottoman yazılı pasaport kapağı ve iç sayfası",(0,1,0,1),.28,None,0.5),
'mec':('053_tgna.jpg',"Birinci TBMM binası, Ankara, 1920'ler (LOC)","LOC",KM,"Bayraklı tek katlı meclis binası ve önünde yürüyen iki kişi",(0,1,0,1),.52,TK,1.0),
'ter':('133_kahn_teras.jpg',"Birinci TBMM, terasta mebuslar, Ankara, 1922 (Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0)",C,BY,"Meclis binasının terasında toplanmış mebuslar, renkli",(.03,.97,.04,.96),.45,RN,1.0),
'sal':('075_tbmm_salon_1922.jpg',"Birinci TBMM oturum salonu, Ankara, 1922 (Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0)",C,BY,"Meclisin boş oturum salonu, sıralar ve kürsü, renkli",(0,1,0,1),.5,TR,1.0),
'eth':('133_ethem_mk1920.jpg',"Çerkez Ethem, adamları ve Mustafa Kemal, Haziran 1920",C,KM,"Tüfekli Çerkez savaşçıları ve önde subaylar, grup fotoğrafı",(0,1,0,1),.5,{"ataturk":"TEK1 30.11 ('Mustafa Kemalle olan fotoğrafını kullan')"},1.0),
'sab':('133_sabri.jpg',"Şeyhülislam Mustafa Sabri Efendi",C,KM,"Beyaz sarıklı, ak sakallı Mustafa Sabri Efendi portresi",(0,1,0,1),.5,None,1.0),
'sev':('133_sevr_merdiven.jpg',"Sevr Antlaşması imza günü, Sèvres, 10 Ağustos 1920 (Agence Rol, BnF Gallica)",C,KM,"İmzadan sonra merdivenden inen heyet",(.02,.98,.05,.95),.45,None,1.0),
'ayd':('133_aydede1922.jpg',"Refik Halitin çıkardığı Aydede dergisi, 1922",C,KM,"Aydede dergisinin kapak sayfası, Osmanlıca yazı ve çizim",(.04,.96,.03,.97),.5,None,0.5),
'kal':('133_halep_kale.jpg',"Halep Kalesi önü, 1930'lar (BnF Gallica)",C,KM,"Kale kapısı önünde yürüyen insanlar",(.08,.92,.06,.88),.5,None,1.0),
'pa2':('067_pasaport.jpg',"Osmanlı pasaportu, 1914",C,KM,"Padişah tuğralı eski pasaport belgesi",(0,1,0,1),.5,TK,0.5),
'ank':('133_ankara1938.jpg',"Ankara, Cumhuriyet Bulvarı, 1938 (DGPI)",C,KM,"Yukarıdan Ankara, bulvar ve bahçe",(0,1,0,1),.5,None,1.0),
'mc2':('133_meclis2_1926.jpg',"İkinci TBMM binası, Ankara, 1926 (Spaarnestad)",C,KM,"Bayraklı taş meclis binası ve önündeki yol",(0,1,.05,1),.5,TK,1.0),
'ref':('133_refik1919.jpg',"Refik Halit (Karay), Servet-i Fünun, 1919",C,KM,"Koltukta oturan bıyıklı Refik Halit",(0,1,0,1),.42,None,1.0),
'bey':('133_beyrut1925.jpg',"Beyrut, Basta Caddesi, 1925",C,KM,"Tramvay ve ağaçlı cadde",(0,1,0,.9),.55,None,1.0),
'hs2':('133_halep_sokak2.jpg',"Halep, eski şehirde bir sokak, 1930'lar (BnF Gallica)",C,KM,"Yüksek taş duvarlar arasında dar sokak",(.06,.94,.04,.92),.5,None,1.0),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
