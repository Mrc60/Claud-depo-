B='assets/belgeler/'
C="Commons"; KM="Kamu malı"
TK={"tekrar":"TEK1 29.11 (1-2 eski görsel kullanılabilir dedi)"}
RN={"renkli":"TEK1 29.11 (Albert Kahn renkli fotoğraflara izin verdi)"}
K={
'mec':('132_meclis_angora.jpg',"Birinci TBMM binası, Ankara (Bain News Service, LOC)","LOC",KM,"Tek katlı meclis binası, önünde toprak yol ve iki kişi",(.03,.97,.07,.97),.62,TK,1.0),
'ny':('132_imha_ny.jpg',"İçki yasağında el konan içki dökülüyor, New York, ABD",C,KM,"Polislerin önünde fıçıdaki içki kanalizasyona dökülüyor",(.04,.96,.05,.95),.35,None,1.0),
'ali':('132_ali_sukru.jpg',"Trabzon Milletvekili Ali Şükrü Bey",C,KM,"Kalpaklı, bıyıklı Ali Şükrü Bey portresi",(0,1,0,1),.5,None,1.0),
'fer':('132_ferit_bey.jpg',"Ahmet Ferit (Tek) Bey (Agence Meurisse, Gallica)",C,KM,"Takım elbiseli Ferit Bey portresi",(0,1,.02,.9),.5,None,1.0),
'pol':('132_polis.jpg',"İstanbulda bir polis, 1923 (Frank G. Carpenter, LOC)","LOC",KM,"Üniformalı, fesli polis ve yanında şapkalı bir adam",(.272,.59,.13,.42),.6,None,1.0),
'sec':('132_secim1924.jpg',"Seçim günü, Kuruçeşme, İstanbul, 1924",C,KM,"Sandık başında toplanmış fesli ve üniformalı kişiler",(.16,.845,.23,.77),.5,None,1.0),
'ic':('123_meclis_1921.jpg',"Birinci Mecliste oturum, 1921",C,KM,"Mecliste kürsü önünde oturan kalabalık milletvekilleri",(0,1,0,1),.55,TK,1.0),
'kar':('132_karikatur.jpg',"Men-i Müskirat Kanunu karikatürü, Resimli Gazete, 13 Ekim 1923",C,KM,"Elinde içki şişesi tutan figür, karikatür",(0,1,0,.45),.5,None,0.5),
'abd':('132_imha_abd.jpg',"El konan içkinin imhası, Washington, ABD, 1923 (LOC)","LOC",KM,"Adamlar balyozla içki şişelerini kırıyor",(.02,.98,.05,.95),.45,None,1.0),
'caf':('132_cafe_turc.jpg',"İstanbulda bir kahvehane (eski kartpostal)",C,KM,"Kahvehane önünde oturan fesli ve sarıklı adamlar",(.02,.98,.03,.9),.4,{"renkli":"TEK1 29.11 'Verdim' (renkli görsel izni; hafif renkli kartpostal teslimde ayrıca soruldu)"},1.0),
'ord':('132_ordu_kadikoy.jpg',"Milli Ordu Kadıköyde, 6 Ekim 1923",C,KM,"Tüfekli askerlerin kalabalık yürüyüşü",(0,1,0,.92),.45,None,1.0),
'gal':('132_galata.jpg',"Galatada bir sokak, 1920'ler",C,KM,"Arnavut kaldırımlı, cumbalı evlerin olduğu sokakta yürüyen insanlar",(.02,.96,.02,.97),.5,None,1.0),
'km1':('132_kahn_meclis1.jpg',"Birinci TBMM binası, Ankara, 1922 (Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0)",C,"CC BY-SA 4.0","Bayraklı meclis binası ve önündeki meydan, renkli",(.04,.96,.05,.95),.5,RN,1.0),
'kal':('132_kahn_kale.jpg',"Ankara Kalesi, 1922 (Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0)",C,"CC BY-SA 4.0","Taş surlar ve kale yamacı, renkli",(.05,.96,.05,.94),.3,RN,1.0),
'kgi':('132_kahn_giris.jpg',"Birinci TBMM girişi, Ankara, 1922 (Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0)",C,"CC BY-SA 4.0","Meclis bahçe kapısı ve bekçi kulübeleri, renkli",(.05,.96,.05,.95),.45,RN,1.0),
'kbi':('132_kahn_bina.jpg',"Birinci TBMM binası, yan cephe, Ankara, 1922 (Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0)",C,"CC BY-SA 4.0","Taş duvarlı meclis binası ve önündeki yol, renkli",(.05,.96,.05,.95),.4,RN,1.0),
'km2':('132_kahn_meclis2.jpg',"Birinci TBMM binası, Ankara, 1922 (Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0)",C,"CC BY-SA 4.0","Meclis binası ve bahçe parmaklığı, renkli",(.05,.96,.05,.95),.5,RN,1.0),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
