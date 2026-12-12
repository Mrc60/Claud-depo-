B='assets/belgeler/'
C="Commons"
def k(p,bs,lis,gor,cx,hz=1.0,on=None,box=(0,1,0,1),kay=C,oy=None,yk=None): return (p,bs,kay,lis,gor,box,cx,on,hz,oy,yk)
FILM="Kore cephesi, Aralık 1950 (film karesi) · ABD Ulusal Arşivi (NARA), Commons, kamu malı"
def fk(n,gor,cx=.5): return k(f'164_film_k{n}.jpg',FILM,"Kamu malı",gor,cx)
ROK="Kore'de Türk askerleri · Kore Cumhuriyeti Silahlı Kuvvetleri, Commons, CC BY-SA 2.0"
K={
'bay':k('164_tugay_bayrak.jpg',"Kore'de Türk Tugayı ve Türk bayrağı · Commons, kamu malı","Kamu malı","Sıra hâlinde miğferli askerler, sağda dalgalanan ay yıldızlı bayrak",.78),
'tg':k('164_tugay_25tumen.jpg',"ABD 25. Tümene bağlı Türk Tugayı askerleri · Commons, kamu malı","Kamu malı","Miğferli, gülümseyen Türk askerleri yan yana",.5),
'f96':fk(96,"Kamyon kasasında başlıklı, kalın paltolu askerler",.6),
'f102':fk(102,"Dumanlar yükselen arazide yolda ilerleyen askerî araçlar",.45),
'f77':fk(77,"Sıra hâlinde duran miğferli askerler"),
'f83':fk(83,"Yakın planda miğferli asker grubu"),
'f78':fk(78,"Miğferli bir askerin yakın portresi",.45),
'f62':fk(62,"Paltolu, kalpaklı askerler bir arada duruyor"),
'f73':fk(73,"İki asker yan yana oturmuş konuşuyor",.66),
'f68':fk(68,"Miğferli askerler yerde oturmuş dinleniyor"),
'f89':fk(89,"Köy yolunda sıralanmış askerî kamyonlar",.4),
'f71':fk(71,"Bıyıklı bir asker çömelmiş, tıraş oluyor",.45),
'nob':k('164_nobet_pyongyang.jpg',"Pyongyang'da nöbet tutan Türk piyadesi · Phillip Hobson, Avustralya Savaş Anıtı (AWM), Commons, kamu malı","Kamu malı","Miğferli, tüfekli Türk askeri nöbette, arkada harap bina",.45,box=(0,1,0,.96)),
'r1':k('164_turk_asker_rok1.jpg',ROK,"CC BY-SA 2.0","Taşlık arazide tüfekleriyle ilerleyen Türk askerleri",.5),
'r2':k('164_turk_asker_rok2.jpg',ROK,"CC BY-SA 2.0","Havan topunun yanında bir yeri işaret eden Türk askerleri",.28),
'f80':fk(80,"Uzun bir sıra hâlinde dizilmiş paltolu askerler"),
'f66':fk(66,"Açık arazide yere oturmuş kalabalık asker grubu"),
'mez':k('164_busan_turk_mezarligi.jpg',"Pusan BM Askerî Mezarlığı'nın Türk bölümü · Douglas Lee, Avustralya Savaş Anıtı (AWM), Commons, kamu malı","Kamu malı","Sıra sıra ay yıldızlı beyaz mezar taşları",.5,box=(0,1,0,.96)),
'mil':k('164_milburn_yazici.jpg',"Tuğgeneral Tahsin Yazıcı ve ABD'li General Milburn · ABD Ordusu, Commons, kamu malı","Kamu malı","Miğferli Türk ve Amerikalı subaylar el sıkışıyor",.62),
'wal':k('164_walker_yazici.jpg',"General Walker, Tahsin Yazıcı'ya madalya takıyor · ABD Ordusu, Commons, kamu malı","Kamu malı","Kasketli Amerikalı general, selam veren miğferli Türk komutanın göğsüne madalya takıyor",.7),
'f110':fk(110,"Yolda bekleyen askerî kamyonlar ve önde paltolu bir asker",.6),
}
T="TEK1 12.12 19:17 (Meclis görselleri tekrar kullanılsın: evet)"
K['sal']=k('164_meclis_salon1928.jpg',"TBMM Genel Kurul salonu, 1928 · Wikimedia Commons, kamu malı","Kamu malı","Meclis Genel Kurul salonu, sıralarda oturan milletvekilleri, önde kürsü",.4,on={"tekrar":T})
K['bin']=k('164_meclis_bina.jpg',"TBMM binası, Ankara, 1940'ların sonu · DGPI arşivi, Wikimedia Commons, kısıtlamasız","Kısıtlamasız (DGPI)","Kemerli girişli taş Meclis binası ve önünde zincirli avlu",.5,on={"tekrar":T})
from PIL import Image
def kirp(f):
    p,_,_,_,_,(x0,x1,y0,y1),cx,_,_,_,yk=K[f]
    if yk: return [0,0,1,1]
    W,H=Image.open(B+p).size
    rw,rh=(x1-x0)*W,(y1-y0)*H
    if rw/rh>9/16:
        cw=rh*9/16/W; a=min(max(x0+cx*(x1-x0)-cw/2,x0),x1-cw); return [round(a,3),y0,round(a+cw,3),y1]
    ch=rw*16/9/H; c=(y0+y1)/2; b=min(max(c-ch/2,y0),y1-ch); return [x0,round(b,3),x1,round(b+ch,3)]
