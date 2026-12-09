B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
HR={"renkli":"TEK1 09.12 20:59 (1 nasıl uygunsa ona göre kullan: eski renkli haritalar)"}
MR={"renkli":"TEK1 09.12 21:53 (4ve5 görseli kullan: Haçlı minyatürleri)"}
K={
'izp':k('158_izmir_panorama.jpg',"İzmir'in genel görünümü, eski fotoğraf · N. Catsimpoolas koleksiyonu (DPLA), Commons, kamu malı","Kamu malı","Damlı evler ve camilerle eski İzmir şehri",.5),
'izg':k('158_izmir_genel.jpg',"İzmir, genel görünüm ve Lazaretto, eski fotoğraf · Library of Congress, Commons, kamu malı","Kamu malı","Selviler, koy ve gemilerle İzmir kıyısı",.5),
'the':k('158_theophanes_yazma.jpg',"Synkellos ve Theophanes kroniği, Yunanca el yazması · BnF Supplément grec 327, Commons, kamu malı","Kamu malı","Açık el yazması kitabın iki sayfası, Yunanca yazı",.5),
'hk':k('158_hacli_konstantinopolis.jpg',"II. Haçlı Seferi: VII. Louis ve III. Konrad Konstantinopolis'te, Jean Fouquet minyatürü, 15. yüzyıl · Commons, kamu malı","Kamu malı","Atlı Haçlı şövalyeleri ve surlu şehir, minyatür",.5,on=MR),
'ha':k('158_hacli_antakya.jpg',"II. Haçlı Seferi: Kral VII. Louis Antakya'da karşılanıyor, J. Colombe minyatürü, 15. yüzyıl · Commons, kamu malı","Kamu malı","Saray önünde karşılanan kral ve kalabalık, minyatür",.5,hz=0.5,on=MR),
'dun':k('158_dunn_1794.jpg',"\"A Map of Turkey in Asia\", Samuel Dunn, 1794 · Commons, kamu malı","Kamu malı","Anadolu haritası, sol üstte 'Turkey in Asia' başlığı",.12,on=HR),
'pit':k('158_pitteri_turchia.jpg',"\"La Turchia d'Asia\", G. M. Pitteri, 18. yüzyıl · Commons, kamu malı","Kamu malı","Anadolu haritası, sol üstte 'Turchia d'Asia' kartuşu",.2,on=HR),
'har':k('158_ankara_harbiye_1920.jpg',"Ankara'da Harbiye mezuniyet töreni, 1 Kasım 1920 · Clarence K. Streit, Commons, kamu malı","Kamu malı","Ankara'da sıra halinde askerler ve binalar",.5),
'sim':k('158_sevr_imza.jpg',"Sevr Antlaşmasının imzası, 10 Ağustos 1920 · Agence Meurisse, Commons, kamu malı","Kamu malı","Uzun masada imza töreni, delegeler",.5),
'mec':k('158_meclis_1920.jpg',"Birinci Türkiye Büyük Millet Meclisi binası, Ankara, 1920 · Commons, kamu malı","Kamu malı","Meclis binası önünde toplanan kalabalık",.55,on={"tekrar":"TEK1 09.12 20:59 (2 kullan: Meclis 1920 tekrarı)"}),
'k21':k('158_kanun1921_madde3.jpg',"Teşkilât-ı Esasiye Kanunu (1921), 3. madde · TBMM, Düstur baskısı","Kanun metni (5846 m.31)","Kanun sayfası: ÜÇÜNCÜ MADDE — Türkiye Devleti",.5,hz=0.5,kay="TBMM",yk={"hedef":[0.45,0.345],"son":0.4}),
'mk':k('158_mustafa_kemal_1920.jpg',"Mustafa Kemal Ankara'da, Temmuz 1920 · Commons, kamu malı","Kamu malı","Otomobilde Mustafa Kemal, arkada bina",.45),
'k364':k('158_kanun364.jpg',"364 sayılı Kanun, 29 Ekim 1923: Cumhuriyetin ilanı · TBMM, Düstur baskısı","Kanun metni (5846 m.31)","Kanun sayfası: Türkiye Devletinin şekli Hükümeti, Cumhuriyettir",.5,hz=0.5,kay="TBMM",yk={"hedef":[0.5,0.215],"son":0.4}),
'kon':k('158_konya_istasyon.jpg',"Konya tren istasyonu, 1900 dolayları · Commons, kamu malı","Kamu malı","İstasyonda lokomotif ve bekleyen insanlar",.5),
'dua':k('102_tbmm_dua.jpg',"Meclisin açılış günü dua, Ankara, 23 Nisan 1920 · Kâzım Karabekir Vakfı, kamu malı","Kamu malı","Meclis binası önünde dua eden kalabalık",.5,on={"tekrar":"TEK1 09.12 21:53 (15 teki görseli de kullan dua; #102 tekrarı)"}),
'ssa':k('158_sevr_salon.jpg',"Sevr'de antlaşmanın imzalanacağı salon, 1920 · Agence Meurisse, Commons, kamu malı","Kamu malı","İmza için hazırlanmış salon, masa ve sandalyeler",.5),
'trd':k('158_trabzon_deniz.jpg',"Trabzon'un denizden görünümü, eski fotoğraf · Cacouli Kardeşler, Commons, kamu malı","Kamu malı","Denizde yelkenliler, kıyıda Trabzon",.5),
'trk':k('158_trabzon_kartpostal.jpg',"Trabzon, Tabakhane köprüsü, eski kartpostal · Th. Stylianidis, Commons, kamu malı","Kamu malı","Taş köprü ve evlerle Trabzon",.5),
'bal':k('158_meclis_balkon_1922.jpg',"Mustafa Kemal Meclis'in balkonundan halkı selamlıyor, Ankara, 28 Mayıs 1922 · Commons, kamu malı","Kamu malı","Meclis balkonunda Mustafa Kemal ve milletvekilleri",.5),
'rg23':k('158_resimli_gazete_1923.jpg',"Resimli Gazete, 3 Kasım 1923: Cumhuriyetin ilanı · Commons, kamu malı","Kamu malı","Gazete kapağı: Mustafa Kemal portresi ve milletvekilleri",.5,hz=0.5,kay="Resimli Gazete",on={"belge3":"TEK1 09.12 22:36 (Onayladım: 3. belge istisnası, gazete kapağı)"},yk={"hedef":[0.5,0.5],"son":0.45}),
'man':k('158_manisa_1923.jpg',"Manisa halkı, 1923 (dönemin renkli fotoğrafı) · Frédéric Gadmer, Albert Kahn arşivi, Commons, kamu malı","Kamu malı","Manisa'da bir araya gelmiş kadın ve erkekler",.5,on={"renkli":"TEK1 09.12 22:36 (Onayladım: Manisa 1923 renkli)"}),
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
