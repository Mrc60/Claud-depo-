# #135 yazılı kartlar: eski kâğıt dokusu + kalın tırnaklı yazı (kendi üretimimiz, fotoğraf değil)
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
FONT='/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
def font(s):
    f=ImageFont.truetype(FONT,s)
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    return f
def kagit(seed):
    r=np.random.default_rng(seed)
    base=np.zeros((H,W,3),np.float32); base[...]=(226,214,186)
    n=r.normal(0,1,(H//4,W//4)).astype(np.float32)
    n=np.array(Image.fromarray(((n-n.min())/np.ptp(n)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(18)),np.float32)/255-.5
    base+=n[...,None]*40
    base+=r.normal(0,9,(H,W,1))            # gren (kenarlar düz kalmasın)
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
    base*= (1-0.18*np.clip(d-0.6,0,1))[...,None]
    return Image.fromarray(np.clip(base,0,255).astype(np.uint8))
def kart(satirlar,alt,yol,seed=1):
    im=kagit(seed); d=ImageDraw.Draw(im)
    ink=(43,33,24); red=(140,30,26)
    ys=[];fs=[]
    for i,s in enumerate(satirlar):
        sz=118
        while font(sz).getlength(s)>W-340: sz-=4
        fs.append(font(sz))
    tot=sum(f.size*1.18 for f in fs); y=H*0.44-tot/2
    for i,(s,f) in enumerate(zip(satirlar,fs)):
        w=f.getlength(s); d.text(((W-w)/2,y),s,font=f,fill=red if i==0 else ink); y+=f.size*1.18
    d.line([(W*0.3,y+38),(W*0.7,y+38)],fill=ink,width=5)
    if alt:
        f=font(50); 
        for line in alt.split('\n'):
            w=f.getlength(line); d.text(((W-w)/2,y+70),line,font=f,fill=ink); y+=66
    im.save(yol,quality=92)
K={
'k_gece':(["O gece","alkışların yerini","yuhalamalar aldı"],"Magazin Gazetecileri Derneği\nödül töreni"),
'k_tarih':(["10 Şubat 1999","İstanbul"],"Yılın en iyi sanatçısı ödülü"),
'k_catal':(["Masasına","çatal bıçaklar","fırlatıldı"],""),
'k_mars':(["Onuncu Yıl Marşı"],"Serdar Ortaç tepki olarak\nsahneye çıktı"),
'k_terk':(["Salonu terk","etmek zorunda","kaldı"],""),
'k_bitmedi':(["Olaylar","o geceyle","bitmedi"],""),
'k_gazete':(["Berlin, 1993"],"Bir gazete konser\nfotoğraflarını yayımladı"),
'k_dava':(["Dava açıldı"],"Kısa bir süre tutuklandı"),
'k_paris':(["Haziran 1999","Türkiye'den ayrılıp","Paris'e gitti"],""),
'k_ceza':(["Mart 2000","3 yıl 9 ay"],"Gıyabında, yani kendisi yokken\nhapis cezası"),
'k_odul':(["2013"],"Cumhurbaşkanlığı Kültür ve\nSanat Büyük Ödülü"),
'k_ozur':(["“O sahnede","olmaktan","pişmanım”"],"Serdar Ortaç"),
}
if __name__=='__main__':
    for i,(k,(s,a)) in enumerate(K.items()): kart(s,a,f'assets/belgeler/135_{k}.jpg',seed=i+3)
