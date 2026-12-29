import textwrap
from PIL import Image,ImageDraw,ImageFont
# (cumle, gorsel, x merkez, kod, zoom) saniyeler ses gelince
S=[("Medine'yi savunan Paşa'yı sonunda düşman yakalamadı, kendi subayları teslim etti.",'pasa_suud',.72,'Y',1),
("Ateşkesin üzerinden tam 72 gün geçmişti.",'medine_sur',.55,'Y',1),
("Ama Fahreddin Paşa, Medine'yi hâlâ teslim etmiyordu.",'pasa_bayram',.52,'Y',1),
("İki yıldan uzun süredir İngilizlerin desteklediği Şerif Hüseyin...",'serif',.5,'Y',1),
("...kuvvetlerine karşı şehri savunuyordu.",'yenbu_deve',.5,'Y',1),
("30 Ekim 1918'de Mondros Mütarekesi, yani ateşkes imzalandı.",'agamemnon',.62,'Y',1),
("Anlaşmaya göre Medine'deki askerler de teslim olacaktı.",'mahmal',.6,'Y',1),
("Ancak teslim emri, düşmanın telsizinden gelmişti.",'yenbu_liman',.3,'Y',1),
("Paşa buna güvenmedi ve emri uygulamadı.",'pasa_grup',.80,'Y',1),
("Yüzbaşı Ziya, İstanbul'dan gelen emri...",'izzet',.5,'Y',1),
("...bizzat Medine'ye getirdi.",'medina1916',.5,'Y',1),
("Askerlerinizi mezbahaya göndermeye hakkınız yok, dedi.",'asker',.42,'TR',1),
("Paşa: Burası yalnızca bir kale değil, Medine'dir.",'kubbe',.45,'Y',1),
("Şehri ancak padişahın kendi emriyle bırakacaktı.",'vahdettin1',.45,'R',1),
("Yüzbaşının raporuna göre Medine'yi teslim etmektense...",'mescid1908',.25,'Y',1),
("...Peygamber'in türbesini cephaneyle uçurmayı göze almıştı.",'mescid_dis',.33,'Y',1),
("Askerlerin dayanacak gücü kalmamıştı.",'geri',.45,'TR',1),
("Günlük un miktarı 80 grama düşmüştü.",'hicaz_deve',.55,'Y',1),
("Hastaneler dolmuş, İspanyol gribi yayılmıştı.",'hilal',.45,'T',1),
("Emin Bey, her gün 150 kişinin hayatını kaybettiğini söyledi.",'yarali',.5,'T',1),
("Paşa ise onu görevden aldı.",'pasa_suud',.70,'Y',.62),
("Kendi subayları teslim anlaşmasını imzaladı.",'subay_kudus',.33,'T',1),
("Fahreddin Paşa, Peygamber'in mescidine sığındı.",'selam',.55,'Y',1),
("Oradan ayrılmayacağını söyledi.",'mescid_ic',.45,'Y',1),
("10 Ocak 1919'da kendi subayları onu alıp götürdü.",'gar',.35,'Y',1),
("Yedi binden fazla asker Mısır'a esir gönderildi.",'esir_kudus',.35,'TR',1),
("Padişah emri teslimden üç gün sonra ulaştı.",'vahdettin2',.42,'R',1),
("Paşa emri okudu, tek kelime etmeden geri verdi.",'pasa_bayram',.55,'Y',.86),
("Zavallı askerler çok güçsüz düştü.",'esir_cenin',.80,'TR',1),
("Sizce Fahreddin Paşa doğru mu yaptı, yoksa...",'pasa_suud',.74,'Y',.8),
("...askerlerini mi kurtarmalıydı? (kapanış)",'medine_genel',.5,'Y',1)]
YK={'pasa_suud':.30,'pasa_bayram':.35}
def kut(s,T='/tmp/201/k/'):
    w,h=Image.open(T+s[1]+'.jpg').size
    ch=h;cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    cw*=s[4];ch*=s[4]
    x=min(max(s[2]*w-cw/2,0),w-cw);y=min(max(YK.get(s[1],.5)*h-ch/2,0),h-ch) if s[4]<1 else (h-ch)/2
    return x,y,cw,ch
if __name__=='__main__':
    P='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';ft=ImageFont.truetype(P,34);f2=ImageFont.truetype(P,14)
    AD={'T':'TEMSİLÎ','R':'TEKRAR','Y':'YENİ'}
    for n in range(0,(len(S)+11)//12):
        W=Image.new('RGB',(1200,600*((len(S[n*12:n*12+12])+3)//4)),'#222');d=ImageDraw.Draw(W)
        for i,s in enumerate(S[n*12:n*12+12]):
            im=Image.open('/tmp/201/k/'+s[1]+'.jpg').convert('RGB');x,y,cw,ch=kut(s)
            z=.0536;x+=cw*z;y+=ch*z;cw*=1-2*z;ch*=1-2*z   # render.py 1.12 buyutme
            a=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((280,498),Image.LANCZOS);X,Y=i%4*300+10,i//4*600+5
            W.paste(a,(X,Y));d.rectangle((X,Y,X+62,Y+44),fill='#c00');d.text((X+6,Y+2),str(n*12+i+1),font=ft,fill='white')
            d.text((X,Y+502),'+'.join(AD[c] for c in s[3])+f'  ({int(cw)} px)',font=f2,fill='#ffb84d')
            for q,l in enumerate(textwrap.wrap(s[0],31)[:4]):d.text((X,Y+521+q*17),l,font=f2,fill='#ddd')
        W.save(f'/tmp/201/201_sahneler_{n+1}.jpg',quality=90)
