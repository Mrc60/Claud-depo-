import textwrap
from PIL import Image,ImageDraw,ImageFont
# cümle, başlangıç, görsel, x merkez, işaret (Y yeni, T temsilî, R tekrar, B belge, G günümüz renkli)
SON=148.77
S=[("Refah gemisi vurulduktan sonra tam 4 saat batmadı",0,'gemi',.50,'Y'),
("içindeki 200 kişiden yalnızca 32'si kurtulabildi",5.05,'filika1',.5,'T'),
("Peki batmayan bir gemide neden bu kadar çok insan hayatını kaybetti?",9.72,'yukgemi',.6,'T'),
("II. Dünya Savaşı sürüyordu. Türkiye ise savaşın dışındaydı.",16.05,'pire',.5,'R'),
("İngiltere'de yapılan denizaltıları teslim almaya giden",22.8,'oruc',.5,'Y'),
("pilot adayları Mersin'de 40 yıllık bir yük gemisine bindirildi",27.68,'bahriye',.5,'T'),
("Yalnızca iki can kurtaran sandalı vardı. Kafile komutanı",32.9,'filika2',.52,'T'),
("geminin uygun olmadığını söyledi. Ancak emir değişmedi.",38.7,'plaket',.42,'G'),
("23 Haziran akşamı Refah yola çıktı. Aynı gece",43.7,'mersin',.70,'R'),
("korkunç bir patlama meydana geldi. Sandallardan biri parçalandı.",48.45,'periskop3',.70,'T'),
("Telsiz sustu. Artık kimse yardım çağıramıyordu.",53.02,'acik',.42,'Y'),
("Zeki Işın ve kaptan son sandala binmedi. Gemide kalmayı tercih ettiler.",57.62,'periskop2',.60,'T'),
("Kurtulan 28 kişi Adana kıyısına ulaştığında",62.6,'sal',.5,'T'),
("Türkiye faciadan haberdar oldu. Olay Meclis'e taşındı.",67.22,'manset',.5,'B'),
("Recep Peker: yolculuk gençler için bir zevk",72.1,'peker',.5,'Y'),
("Kurtarma araçlarının yetersizliğini de suç saydı.",78.1,'peker42',.5,'Y'),
("Berç Türker: bu çocuklar kurtulurdu, vicdanım bunu söylüyor",82.7,'meclis41',.5,'Y'),
("İki bakan istifa etti. Meclis soruşturma açmadı.",89.3,'bakanlar',.5,'Y'),
("Mahkeme yetersizliği kabul etti. Buna rağmen",94.45,'durusma',.5,'Y'),
("yargılanan 8 kişinin tamamı beraat etti. Fakat facianın",99.1,'beraat',.5,'B'),
("geride kalan aileler için acı bitmedi. Şehit yetimi zammını",104.46,'kadincocuk',.5,'T'),
("ölenler şehit sayılmaz diyerek kesti. Paraları geri istedi.",110.8,'kemer',.45,'T'),
("Şehit sayılması için 10 yıl geçmesi gerekti.",117.65,'anit',.47,'G'),
("Kanun ancak 1951'de çıktı. Peki,",122.5,'meclis2',.45,'R'),
("bütün bu insanların ölümüne neden olan torpidoyu kim ateşledi?",127.0,'periskop1',.47,'T'),
("Gemiyi kimin vurduğu hâlâ kesin olarak bilinmiyor.",131.65,'mayin',.5,'B'),
("Sizce asıl sorumlu gemiyi vuranlar mı, yoksa o gençleri",136.6,'filika3',.5,'T'),
("iki sandalla denize çıkaranlar mı? + kapanış",141.7,'anit2',.5,'G')]
def kut(s,T='/tmp/199/k_'):
    w,h=Image.open(T+s[2]+'.jpg').size
    ch=h;cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    x=min(max(s[3]*w-cw/2,0),w-cw);return x,(h-ch)/2,cw,ch
if __name__=='__main__':
    P='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';ft=ImageFont.truetype(P,34);f2=ImageFont.truetype(P,14)
    AD={'T':('TEMSİLÎ','#ff9d2e'),'R':('TEKRAR','#6fb7ff'),'B':('BELGE','#dddddd'),'Y':('YENİ','#6be07a'),'G':('GÜNÜMÜZ','#ff7ad0')}
    for n in(0,1):
        W=Image.new('RGB',(5*300,3*595),'#222');d=ImageDraw.Draw(W)
        for i,s in enumerate(S[n*15:n*15+15]):
            im=Image.open('/tmp/199/k_'+s[2]+'.jpg').convert('RGB');x,y,cw,ch=kut(s);z=0 if s[2] in('manset','beraat','mayin') else .06
            x+=cw*z;y+=ch*z;cw*=1-2*z;ch*=1-2*z
            a=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((280,498),Image.LANCZOS);X,Y=i%5*300+10,i//5*595+5
            W.paste(a,(X,Y));d.rectangle((X,Y,X+58,Y+44),fill='#c00');d.text((X+6,Y+2),str(n*15+i+1),font=ft,fill='white')
            t=(S+[('',SON)])[n*15+i+1][1]-s[1];d.text((X+180,Y+502),AD[s[4]][0],font=f2,fill=AD[s[4]][1]);d.text((X,Y+502),f"{s[1]:.0f}. sn ({t:.1f} sn)",font=f2,fill='white')
            for q,l in enumerate(textwrap.wrap(s[0],31)[:3]):d.text((X,Y+521+q*18),l,font=f2,fill='#ddd')
        W.save(f'/tmp/199/199_sahneler_{n+1}.jpg',quality=90)
