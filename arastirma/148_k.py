B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
K={
'bb':k('148_bmm_bina.jpg',"Ankara, ilk Meclis binası önünde halk (1920) · kamu malı","Kamu malı","Ankara'daki ilk Meclis binasının önünde toplanmış kalabalık",.5),
'm1':k('148_meclis_salon1.jpg',"Meclis-i Mebusan'da oturum (1910'lar) · Bain News Service/LOC, kamu malı","Kamu malı","Fesli milletvekilleriyle dolu Meclis-i Mebusan salonu",.45,box=(0.03,0.97,0.04,0.96)),
'il':k('148_isgal_lcc.jpg',"İstanbul'da İtilaf askerleri (1919-1920) · LOC, kamu malı","Kamu malı","Nusretiye Camii önünden geçen işgal askerleri",.5,box=(0.04,0.96,0.05,0.93)),
's1':k('148_isgal_sb1.jpg',"İstanbul'da İngiliz birlikleri (işgal yılları) · Seyhun Binzet Koleksiyonu, kamu malı","Kamu malı","Meydanda tören düzeninde atlı ve yaya İngiliz askerleri",.5,box=(0,1,0,0.93)),
'by':k('148_isgal_beyoglu.jpg',"Beyoğlu'nda yürüyen İngiliz işgal askerleri · kamu malı","Kamu malı","Tramvay raylı caddede yürüyen İngiliz askerleri, kenarda halk",.5),
'm2':k('148_meclis_salon2.jpg',"Meclis-i Mebusan'da milletvekilleri (1910'lar) · Bain News Service/LOC, kamu malı","Kamu malı","Meclis sıralarında oturan fesli milletvekilleri",.45,box=(0.03,0.97,0.04,0.96)),
'rf':k('148_rauf_1922.jpg',"Rauf Bey (Orbay), 1922 · Agence Rol/BnF, kamu malı","Kamu malı","Denizci şapkalı Rauf Bey portresi",.5,box=(0,1,0,0.95),oy=.25),
's2':k('148_isgal_sb2.jpg',"İstanbul'da İngiliz subayları (işgal yılları) · Seyhun Binzet Koleksiyonu, kamu malı","Kamu malı","Bir binanın önünde sıra olmuş İngiliz subayları ve askerleri",.45,box=(0,1,0,0.93)),
'mb':k('148_meclis_bina1.jpg',"Meclis-i Mebusan'da milletvekilleri · kamu malı","Kamu malı","Meclis kürsüsü önünde fesli ve sarıklı milletvekilleri",.5),
'kv':k('148_kara_vasif2.jpg',"Kara Vasıf Bey · kamu malı","Kamu malı","Bıyıklı, takım elbiseli Kara Vasıf Bey portresi",.5,oy=.2),
'zb':k('148_zabit_497.jpg',"Meclis-i Mebusan Zabıt Ceridesi, 18 Mart 1336 (1920), s.497 · TBMM","Kamu malı","Zabıt sayfası: 'müttefikan tehir-i müzakere kabul edildi' satırı",.5,hz=0.5,kay="TBMM Kütüphanesi",yk={"hedef":[0.78,0.14],"son":0.4}),
'vh':k('148_vahdettin_lcc.jpg',"Padişah Vahdettin · Bain News Service/LOC, kamu malı","Kamu malı","Fesli, gözlüklü, askerî ceketli Vahdettin portresi",.5,oy=.2),
'el':k('148_isgal_elcilik.jpg',"İngiliz Elçiliği önünde işgal askerleri · kamu malı","Kamu malı","Elçilik önünde kalabalık arasından geçen askerler",.5),
'mk':k('148_mk_rauf_1919.jpg',"Rauf Bey (sağda), Mustafa Kemal ve Bekir Sami (Ekim 1919) · kamu malı","Kamu malı","Bankta oturan Rauf Bey (sağda), yanında Mustafa Kemal ve Bekir Sami",.88),
'hs':k('148_heyet_sivas.jpg',"Mustafa Kemal ve Heyet-i Temsiliye, Sivas 1919 · LOC, kamu malı","Kamu malı","Sivas'ta Heyet-i Temsiliye üyeleri toplu fotoğrafta",.5),
'gl':k('148_isgal_galata.jpg',"Galata'da İngiliz işgal birlikleri · kamu malı","Kamu malı","Galata'da tramvay yolunda sıra olmuş İngiliz askerleri",.5),
'g1':k('148_malta_grup1.jpg',"Malta sürgünleri (1920) · Seyhun Binzet Koleksiyonu, kamu malı","Kamu malı","Kemerli bir binanın önünde toplu poz veren Malta sürgünleri",.5,box=(0,1,0,0.92)),
'g3':k('148_malta_grup3.jpg',"Malta'da sürgün kampı (1920) · Seyhun Binzet Koleksiyonu, kamu malı","Kamu malı","Dikenli tellerle çevrili kampta sürgünler",.5,box=(0,1,0.05,0.95)),
'i9':k('148_isgal_1919.jpg',"İstanbul'da işgal kuvvetlerinin geçişi (1919) · kamu malı","Kamu malı","Caddede atlı subaylar ve askerler, kenarda halk",.5),
'du':k('148_bmm_dua.jpg',"Ankara, Meclis açılışı öncesi dua (23 Nisan 1920) · kamu malı","Kamu malı","Ankara'da Meclis binası önünde dua eden kalabalık",.5),
'tg':k('148_tgna_1920.jpg',"Ankara'daki ilk Meclis binası (1920 dolayları) · LOC, kısıtlama yok","Kısıtlama yok","Ankara'daki ilk Büyük Millet Meclisi binası ve önündeki yol",.5,box=(0.03,0.97,0.04,0.96)),
'g2':k('148_malta_grup2.jpg',"Malta sürgünleri (1920) · Seyhun Binzet Koleksiyonu, kamu malı","Kamu malı","Ağaçlar önünde toplu poz veren Malta sürgünleri",.5,box=(0,1,0,0.92)),
'vh2':k('148_vh_lcc2.jpg',"Padişah Vahdettin · Bain News Service/LOC, kamu malı","Kamu malı","Paltolu, fesli Vahdettin halı üzerinde yürürken",.5,box=(0.03,0.97,0.09,0.97),oy=.2),
'rs':k('148_rauf_sivas.png',"Rauf Bey ve Mustafa Kemal, Sivas Kongresi (1919) · kamu malı","Kamu malı","Sivas'ta paltolu kalabalığın ortasında Mustafa Kemal, yanında Rauf Bey",.5,oy=.2),
'bn':k('148_benbow1913.jpg',"İngiliz zırhlısı HMS Benbow · kamu malı","Kamu malı","Denizde dumanı tüten İngiliz savaş gemisi",.5),
'kv1':k('148_kara_vasif.jpg',"Kara Vasıf Bey · kamu malı","Kamu malı","Fesli, bıyıklı Kara Vasıf Bey yakın portresi",.5,oy=.2),
'tp':k('148_isgal_tophane.jpg',"Tophane'de yürüyen İngiliz işgal askerleri · kamu malı","Kamu malı","Bir sokakta sıra hâlinde yürüyen askerler, arkada binalar",.5),
'kh':k('148_kongre_heyet.jpg',"Sivas Kongresi heyeti (Eylül 1919) · kamu malı","Kamu malı","Sivas'ta kongre binası önünde toplu fotoğraf veren heyet",.5),
'pv':k('148_malta_polverista.jpg',"Malta, Polverista kışlası: Müslüman esirlerin imamı · kamu malı","Kamu malı","Malta'daki Polverista kışlasında, ay-yıldızlı kürsünün yanında imam",.5,box=(0,1,0,0.95)),
'ist':k('148_isgal_istiklal.jpg',"İstanbul'da işgal kuvvetlerinin geçişi (1918-1919) · kamu malı","Kamu malı","Bayraklarla süslü caddede atlı ve yaya işgal askerlerinin geçişi, kenarda halk",.5),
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
