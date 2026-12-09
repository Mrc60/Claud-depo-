B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
R={"renkli":"TEK1 09.12 16:33 (renkli kullan sorun yok)"}
F={"renkli":"TEK1 09.12 16:33","lisans":"TEK1 09.12 16:42-16:47 (internet faturası, telif belirsiz; Claude itiraz etti, TEK1 kullanılmasını istedi)"}
K={
't3':k('157_tv_philips3.jpg',"Eski bir Philips televizyon, 1950'ler · Alf van Beem, Commons, CC0","CC0","Ahşap kasalı eski televizyon, önden",.5,on=R),
't6':k('157_tv_philips6.jpg',"Eski bir Philips televizyon, 1950'ler · Alf van Beem, Commons, CC0","CC0","Ahşap kasalı eski televizyon, yandan",.55,on=R),
'ri':k('157_trt_istanbul_radyoevi.jpg',"TRT İstanbul Radyoevi, Harbiye (günümüz) · Stambouliote, Commons, kamu malı","Kamu malı","TRT İstanbul Radyoevi binası",.5,on=R),
't10':k('157_tv_philips10.jpg',"Eski bir Philips televizyon, 1950'ler · Alf van Beem, Commons, CC0","CC0","Ahşap kasalı eski televizyon",.55,on=R),
'cu':k('157_trt_cukurova.jpg',"TRT Çukurova Radyosu binası, Mersin (günümüz) · Nedim Ardoğa, Commons, CC BY-SA 3.0","CC BY-SA 3.0","TRT Çukurova binası, girişte TRT logosu",.5,on=R),

'eh':k('157_elektrik_hatti.jpg',"Ankara Yenimahalle'de elektrik hattı (günümüz) · LoudHmen, Commons, CC BY-SA 3.0","CC BY-SA 3.0","Elektrik direkleri ve gökyüzüne uzanan hatlar",.5,on=R),
'ao':k('153_grigas_aile_oda.jpg',"Ankara'da bir ev, 1970 · Victor Grigas, Commons, CC BY-SA 2.0","CC BY-SA 2.0","Evde yerde oturan çocuklar",.35,on=R),
'ag':k('153_grigas_aile.jpg',"Ankara'da bir aile, 1970 · Victor Grigas, Commons, CC BY-SA 2.0","CC BY-SA 2.0","Odada oturan aile, kadın ve erkekler",.45,on=R),
'gc':k('153_grigas_cadde.jpg',"Ankara'da bir cadde, 1970 · Victor Grigas (düzenleme Kaganer), Commons, CC BY-SA 2.0","CC BY-SA 2.0","Ankara caddesinde arabalar ve binalar",.5,on=R),
'oz':k('157_ozal.jpg',"Başbakan Turgut Özal; 3093 sayılı kanunun tasarısı onun imzasıyla Meclis'e gitti (1984) · Commons, kamu malı","Kamu malı","Turgut Özal masa başında, arkasında iki adam",.5,hz=0.5,on=R,box=(0,1,0.42,1)),
'rg':k('157_rg_3093_s6.jpg',"3093 sayılı TRT Gelirleri Kanunu, madde 4/c, Resmî Gazete 15 Aralık 1984, sayı 18606","Resmî metin","Kanun metni: elektrik bedelinin yüzde 3,5'i TRT'ye",.5,hz=0.5,kay="Resmî Gazete",yk={"hedef":[0.5,0.37],"son":0.4}),
'bh':k('157_bogaz_hat.jpg',"Boğaz'dan geçen elektrik hattı, İstanbul (günümüz) · One Homo Sapiens, Commons, CC BY 3.0","CC BY 3.0","Boğaz kıyısında yüksek gerilim direkleri ve hatlar",.07,on=R),
'mb':k('150_tbmm_bina.jpg',"TBMM binası, Ankara (günümüz) · Makril, Commons, CC BY-SA 3.0","CC BY-SA 3.0","Meclis binası, önünde İstiklal Marşı kabartması",.46,on=R),
'mi':k('157_meclis_ic.jpg',"TBMM Genel Kurul salonu (günümüz) · VOA, Commons, kamu malı","Kamu malı","Genel Kurul salonunda oturan milletvekilleri",.5,on={**R,"tekrar":"TEK1 09.12 17:01 (bulamazsan Meclisi kullan sorun yok; yeni aday 1024x576, bulanık olurdu)"}),
'oc':k('157_ozal_cec.jpg',"Başbakan Turgut Özal, Brüksel, 1980'ler · Avrupa Toplulukları / C. Lambiotte, Commons, CC BY 4.0","CC BY 4.0","Turgut Özal takım elbiseyle",.6,on=R),
'f17':k('157_fatura_2017.jpg',"Bir elektrik faturası, 2017: TRT PAYI satırı","—","Fatura kalemleri: Enerji Fonu, TRT PAYI 3,06",.3,hz=0.5,kay="internet (kaynak belirsiz)",on=F,yk={"hedef":[0.3,0.25],"son":0.45}),
'tm':k('153_trt_merkez.jpg',"TRT Genel Müdürlüğü binası, Ankara (günümüz) · Vikiçizer, Commons, CC BY-SA 3.0","CC BY-SA 3.0","TRT merkez binası ve kulesi",.5,on=R),
'f21':k('157_fatura_2021.jpg',"Bir elektrik faturası, Ağustos 2021: Vergi ve Fonlar, TRT Payı","—","Fatura: Enerji Fonu ve TRT Payı satırları",.4,hz=0.5,kay="internet (kaynak belirsiz)",on=F,yk={"hedef":[0.45,0.8],"son":0.45}),
'tr':k('157_trt_radyo_2022.jpg',"TRT Ankara Radyosu, 2022 · Modern primat, Commons, CC BY-SA 4.0","CC BY-SA 4.0","TRT Ankara Radyosu binası girişi",.5,on=R),
'gy':k('153_grigas_yolcular.jpg',"Ankara'da otobüs yolcuları, 1970 · Victor Grigas, Commons, CC BY-SA 2.0","CC BY-SA 2.0","Otobüste oturan yolcular",.5,on=R),
'tt':k('153_trt_tepebasi.jpg',"TRT İstanbul, Tepebaşı (günümüz) · CeeGee, Commons, CC BY-SA 4.0","CC BY-SA 4.0","TRT Tepebaşı binası",.45,on=R),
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
