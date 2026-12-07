B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
K={
'tv':k('149_tevhid.png',"Tevhid-i Efkâr gazetesi, ilk sayı (1921) · kamu malı","Kamu malı","Tevhid-i Efkâr gazetesinin birinci sayfası",.5,hz=0.5,yk={"hedef":[0.5,0.1],"son":0.45}),
'ki':k('149_karabekir_ist1924.jpg',"Kâzım Karabekir Paşa (ortada) ve heyeti, İstanbul 1924 · kamu malı","Kamu malı","Ortada kemerli üniformalı Kâzım Karabekir Paşa, yanında sivil ve askerî heyet",.45),
'tn':k('149_tanin1924.jpg',"Tanin gazetesi, 13 Ocak 1924 · kamu malı","Kamu malı","Tanin gazetesinin bir sayfası (borsa sütunu)",.5,hz=0.5,yk={"hedef":[0.5,0.1],"son":0.45}),
'cs':k('149_cahit_servet.jpg',"Hüseyin Cahit (Servet-i Fünun, 1914) · kamu malı","Kamu malı","Yuvarlak çerçevede bıyıklı, takım elbiseli Hüseyin Cahit",.5,oy=.3),
'kn':k('149_kanun578.jpg',"578 sayılı Takrir-i Sükûn Kanunu, 4 Mart 1341 (1925) · TBMM","Kamu malı","Takrir-i Sükûn Kanunu metni: birinci madde",.5,hz=0.5,kay="TBMM",yk={"hedef":[0.45,0.2],"son":0.42}),
'ih':k('144_istiklal_heyet.jpg',"İstiklâl Mahkemesinin üç üyesi, 1926 · kamu malı","Kamu malı","İstiklâl Mahkemesinin üç üyesi otomobilde",.7,on={"tekrar":"TEK1 07.12 (seçenek 1: #144 İstiklâl Mahkemesi heyet fotoğrafı tekrar kullanılsın)"},oy=.4),
'kr':k('149_karabekir_resimli.jpg',"Kâzım Karabekir Paşa, Resimli Gazete kapağı (1924) · kamu malı","Kamu malı","Resimli Gazete kapağında üniformalı Kâzım Karabekir Paşa portresi",.5,hz=0.5,oy=.3),
'kc':k('149_karabekir_cnk1924.jpg',"Kâzım Karabekir Paşa selam verirken, Çanakkale 1924 · kamu malı","Kamu malı","Elini şapkasına götürüp selam veren Kâzım Karabekir Paşa, yanında fesli siviller",.56,oy=.25),
'kb':k('149_karabekir_cnk1924b.jpg',"Kâzım Karabekir Paşa ve heyeti, Çanakkale 1924 · kamu malı","Kamu malı","Ağaçların önünde ayakta duran Kâzım Karabekir Paşa ve yanındakiler",.45,oy=.3),
'sb':k('149_sebil.png',"Sebilürreşad dergisi (1921) · kamu malı","Kamu malı","Sebilürreşad dergisinin kapak sayfası",.5,hz=0.5,yk={"hedef":[0.5,0.1],"son":0.45}),
'cr':k('149_cahit_resimli.jpg',"Hüseyin Cahit, Resimli Gazete (1923) · kamu malı","Kamu malı","Fesli Hüseyin Cahit çizimi",.5,hz=0.5,oy=.3),
'c1':k('149_cahit1.jpg',"Hüseyin Cahit (1920 öncesi) · kamu malı","Kamu malı","Oturan, bıyıklı, takım elbiseli Hüseyin Cahit",.45,oy=.15),
'ka':k('149_karabekir_aydin1924.jpg',"Kâzım Karabekir Paşa ve kurmayları, Aydın 1924 · kamu malı","Kamu malı","Sıra hâlinde duran Kâzım Karabekir Paşa ve subaylar",.62,oy=.3),
'is':k('149_ismet_lozan_portre.jpg',"İsmet Paşa, Lozan 1922 (Agence Meurisse, BnF) · kamu malı","Kamu malı","Takım elbiseli, bıyıklı İsmet Paşa yakın portre",.42,box=(0.03,0.97,0.07,0.97),oy=.3),
'ip':k('144_ismet_portre.jpg',"İsmet Paşa portresi · kamu malı","Kamu malı","Takım elbiseli, bıyıklı İsmet Paşa portresi",.5,on={"tekrar":"TEK1 07.12 (yeni görsel bulunamazsa depodan kullan; Commons'ta tek yeni İsmet Paşa portresi çıktı)"},oy=.3),
'zb':k('149_zabit155.jpg',"TBMM Zabıt Ceridesi, 4 Mart 1341 (1925), s.155: oylama sonucu · TBMM","Kamu malı","Tutanak sayfası: Takrir-i Sükûn Kanunu oylaması 144 / 122 / 22",.5,hz=0.5,kay="TBMM",yk={"hedef":[0.42,0.12],"son":0.4}),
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
