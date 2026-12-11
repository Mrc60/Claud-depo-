B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
R="TEK1 11.12 23:50 (163 için de onayladım: renkli minyatürler, kazı fotoğrafları, levha)"
NZ="Feridun Ahmed Bey, Nüzhet-i Esrâr (1568-69), Topkapı Sarayı H.1339 · Commons, kamu malı (minyatür)"
FP="Fortepan (Ebner), Commons, CC BY-SA 3.0"
K={
'lev':k('163_turbek_levha.jpg',"Turbék kilisesindeki levha (Osmanlıca ve Macarca) · Attila Terbócs, Commons, CC BY-SA 4.0 (günümüz)","CC BY-SA 4.0","Mermer levha, üstte Osmanlıca, altta Macarca yazı",.5,hz=.5,on={"renkli":R},yk={"hedef":[0.5,0.78],"son":0.45}),
'kd':k('163_kazi_duvar.jpg',"Turbék'te ortaya çıkarılan türbe duvarları, 2016 · Szigetvar1566, Commons, CC BY-SA 4.0 (günümüz)","CC BY-SA 4.0","Toprakta açılmış taş temel duvarları, kazı alanı",.62,on={"renkli":R},hz=.5),
'kb':k('163_kale_kus_bakisi.jpg',"Zigetvar Kalesi, kuş bakışı · "+NZ,"Kamu malı","Su içinde surlarla çevrili kale, etrafta çadırlar (minyatür)",.72,on={"renkli":R}),
'kB':k('163_kusatma_B.jpg',"Zigetvar kuşatması · "+NZ,"Kamu malı","Kaleye hücum eden askerler, toplar ve bayraklar (minyatür)",.5,on={"renkli":R}),
'sy':k('163_sokullu_yas.jpg',"Sadrazam Sokullu Mehmed Paşa padişahın ölümüne yas tutarken · "+NZ,"Kamu malı","Mavi kaftanlı, kavuklu adam yere diz çökmüş, elinde mendil (minyatür)",.5,on={"renkli":R}),
'ko':k('163_kusatma_oncesi.jpg',"Zigetvar önünde Osmanlı ordusu ve otağ · "+NZ,"Kamu malı","Önde padişah otağı ve çadırlar, atlı askerler, üstte kale (minyatür)",.6,on={"renkli":R},box=(0,1,.3,1)),
'nb':k('163_naas_belgrad.jpg',"Kanuni'nin naaşı Belgrad'a ulaşıyor, II. Selim bekliyor · "+NZ,"Kamu malı","Örtülü araba ve önünde siyahlar içinde devlet adamları (minyatür)",.5,on={"renkli":R},hz=.5),
'sp':k('163_spry_kanuni_turbe.jpg',"Kanuni Sultan Süleyman'ın İstanbul'daki türbesi, gravür (1895) · W. Spry, Commons, kamu malı","Kamu malı","Kubbeli türbe ve önünde avlu duvarı, gravür",.4,hz=.5),
'kA':k('163_kusatma_A.jpg',"Zigetvar kuşatması · "+NZ,"Kamu malı","Su ortasında kale ve hücum eden askerler (minyatür)",.6,on={"renkli":R}),
'or':k('163_ordu_donus_sag_gibi.jpg',"Ordunun Zigetvar'dan dönüşü, padişah sağmış gibi · "+NZ,"Kamu malı","Atlılar ve ortada kapalı araba, yürüyen ordu (minyatür)",.5,on={"renkli":R}),
'hn':k('163_hunername_varis.jpg',"Kanuni ve ordusu Zigetvar'a varıyor · Hünername II (1584-88), Topkapı Sarayı · Commons, kamu malı (minyatür)","Kamu malı","Atlı ordu, sağda otağ ve çadırlar (minyatür)",.78,on={"renkli":R},hz=.5),
'pl':k('163_turbek_plan_1664.jpg',"Turbék planı: türbe, cami ve tekke (1664) · Esterházy Pál çizimi, Commons, kamu malı","Kamu malı","Eski kâğıtta surla çevrili yapıların planı",.6,hz=.5),
'k17':k('163_kazi_2017.jpg',"Turbék kazısı, 2017 · Szajci, Commons, CC BY-SA 4.0 (günümüz)","CC BY-SA 4.0","Kazı çukurunda taş temeller",.45,on={"renkli":R}),
'kh':k('163_kazi_hava.jpg',"Türbe kazısı havadan, ortada çukur · Szigetvar1566, Commons, CC BY-SA 4.0 (günümüz)","CC BY-SA 4.0","Havadan kare temel ve ortasında çukur, etrafta bağ",.5,on={"renkli":R}),
'kk':k('163_kale_kapi_1940.jpg',"Zigetvar Kalesi kapısı, 1940 · "+FP,"CC BY-SA 3.0","Ağaçlı yol ve kale kapısı, siyah-beyaz",.35),
'ka':k('163_kale_avlu_1940.jpg',"Zigetvar Kalesi avlusu, 1940 · "+FP,"CC BY-SA 3.0","Kale avlusunda yürüyen adam, siyah-beyaz",.5),
'zg':k('163_szigetvar_16yy.jpg',"Zigetvar, 16. yüzyıl tasviri (1908 baskı) · Tolnai világtörténelme, Commons, kamu malı","Kamu malı","Kale ve çevresinde savaş sahnesi, gravür",.55),
'ki':k('163_kale_ic_duvar.jpg',"Zigetvar Kalesi iç duvarı · Fortepan (Lechner), Commons, CC BY-SA 3.0","CC BY-SA 3.0","Kemerli kale duvarı ve geniş avlu, siyah-beyaz",.3),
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
