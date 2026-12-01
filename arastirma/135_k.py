B='assets/belgeler/'
C="Commons"; ON={"renkli":"TEK1 01.12 ('Renkli olabilir sorun yok serbest')"}
def k(p,bs,lis,gor,cx,hz=1.0,on=ON,box=(0,1,0,1)): return ('135_'+p+'.jpg',bs,C,lis,gor,box,cx,on,hz)
K={
'mik':k('mikrofon1',"Sahnede kürsü mikrofonu (A S M Jobaer, CC BY-SA 4.0)","CC BY-SA 4.0","Sahnede ışıklar önünde kürsü mikrofonu",.48),
'cat':k('catal_bicak',"Bir ziyafet masasında çatal ve bıçaklar (Traumrune, CC BY-SA 3.0)","CC BY-SA 3.0","Beyaz örtülü masada tabak, çatallar ve bıçaklar",.42),
'dol':k('salon_dolu',"Dolu bir konser salonu (Peace Center, CC BY-SA 3.0)","CC BY-SA 3.0","Koltukları dolu büyük salon ve localar",.5),
'tak1':k('taksim1',"İstanbul, Taksim Meydanı (Nevit Dilmen, CC BY-SA 3.0)","CC BY-SA 3.0","Taksim Meydanında yürüyen insanlar",.47),
'por':k('portre',"Ahmet Kaya (ahmetkaya.com, CC BY-SA 3.0)","CC BY-SA 3.0","Ahmet Kayanın yüzü, yakın çekim",.5,on=None),
'bag3':k('baglama3',"Bağlama (Sakhalinio, CC BY-SA 4.0)","CC BY-SA 4.0","Bankta duran bağlama",.5),
'sey':k('salon_seyirci',"Konser salonunda ayakta seyirciler (Peace Center, CC BY-SA 4.0)","CC BY-SA 4.0","Ayakta duran kalabalık seyirci, sahne ışıkları",.42),
'kon':k('konser_salon',"Büyük bir salonda konser (NARA 541890, kamu malı)","Kamu malı","Sahne ve dolu salon, siyah-beyaz",.5,hz=.5,on=None),
'tun':k('tunel',"İstanbul, Tünel meydanı (Nevit Dilmen, CC BY-SA 3.0)","CC BY-SA 3.0","Eski tramvay ve yürüyen insanlar",.45),
'tak2':k('taksim2',"İstanbul, Taksim (Nevit Dilmen, CC BY-SA 3.0)","CC BY-SA 3.0","Tramvay yolu ve yürüyen insanlar",.33),
'tak3':k('taksim3',"İstanbul, Taksim (Nevit Dilmen, CC BY-SA 3.0)","CC BY-SA 3.0","Bayrak direği, Atatürk Kültür Merkezi ve yürüyen insanlar",.62),
'sei':k('seine',"Paris, Seine nehri (Gary Todd, CC0)","CC0","Gün batımında Seine nehri ve köprü",.5),
'bag7':k('baglama7',"Bağlama (Sakhalinio, CC BY-SA 4.0)","CC BY-SA 4.0","Masada yatan bağlamanın gövdesi",.78),
'per':k('perelachaise',"Paris, Père-Lachaise Mezarlığı (Carlos Delgado, CC BY-SA 3.0)","CC BY-SA 3.0","Eski mezar taşları ve ağaçlar",.5,hz=.5),
'pso':k('perelachaise_sonbahar',"Père-Lachaise Mezarlığı, sonbahar (P.-Y. Beaudouin, CC BY-SA 3.0)","CC BY-SA 3.0","Sonbahar ağaçları ve mezar şapelleri",.55),
'mz3':k('mezar3',"Ahmet Kayanın Père-Lachaisedeki mezar taşı (Takabeg, CC BY-SA 3.0)","CC BY-SA 3.0","Mermer mezar taşı, yanında çiçekler",.55,hz=.5),
'mzt':k('mezar_tas',"Ahmet Kayanın mezarı ve çiçekler (CC0)","CC0","Çiçeklerle dolu beyaz mezar",.5),
'mz4':k('mezar4',"Ahmet Kayanın mezar taşındaki dizeler (Takabeg, CC BY-SA 3.0)","CC BY-SA 3.0","Mermer taşa kazınmış dizeler",.4,hz=.5),
'bag4':k('baglama4',"Bağlama (Sakhalinio, CC BY-SA 4.0)","CC BY-SA 4.0","Çardakta duran bağlama",.5),
}
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_=K[f]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(cx-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
