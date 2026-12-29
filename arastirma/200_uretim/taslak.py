import textwrap
from PIL import Image,ImageDraw,ImageFont
SON=123.7
S=[("Hiçbir kusuru olmayan bir insan bile, boşandığı eşine",0,'dava',.5,'R'),
("ömür boyu nafaka ödeyebiliyor. Oysa eskiden en fazla bir yıldı.",4.52,'kibris',.5,'TR'),
("1926'da Medeni Kanun İsviçre'den alındı. İsviçre'de",11.5,'meclis',.42,'G'),
("bu nafakanın süre sınırı yoktu. Türkiye ise bir yıl sınırı koydu.",16.06,'m144',.5,'B'),
("Boşanınca yoksul düşen ev kadınının yalnızca bir yılı vardı.",20.96,'kadin35',.5,'TR'),
("Bu sınır 62 yıl değişmedi. 1988'de",27.64,'ankara52',.52,'Y'),
("hükümet bir yılı adaletsiz buldu, iki kelime ekledi: Süresiz olarak.",32.22,'annecocuk',.5,'TR'),
("Madde Meclis'te okunduğunda kimse söz istemedi. Ama aynı gün",38.9,'t413',.5,'B'),
("iki milletvekili tam tersini söylemişti. Ali Şahin,",43.5,'meclis',.68,'G'),
("süresiz nafaka aile düzenini yıkacaktır. Hasan Namal ise",48.28,'aile88',.27,'T'),
("nafakaları gülünç denecek kadar az buldu. Yıllar sonra",53.72,'onlira',.76,'Y'),
("iki tarafın derdi de dosyalara girdi. Bursa'da bir adam, emekli",58.98,'bursa',.72,'G'),
("aylığından başka geliri olmadığını söyledi, ödediği 250 lira",63.48,'yasli',.45,'TR'),
("nafakanın kaldırılmasını istedi. Mahkeme, sözü AYM'ye taşıdı.",69.28,'mahkeme1',.5,'GR'),
("Ama Anayasa Mahkemesi 2012'de kuralı korudu.",75.5,'aym1',.40,'GR'),
("Nafakasını alamayanlar vardı. Bir vakıf 2024'te",80.08,'anneyakin',.42,'TR'),
("155 dava dosyasını inceledi. Bağlanan yoksulluk nafakası",85.0,'mahkeme2b',.50,'GR'),
("ayda ortalama 1.179 liraydı. Üstelik nafakaların",89.5,'caglayan',.6,'G'),
("yüzde 44'ü ödenmemişti. Anayasa Mahkemesi 2026'da",94.04,'kadin35b',.5,'TR'),
("tersine karar verdi, süresiz sözünü iptal etti.",99.0,'aym1',.80,'GR'),
("Nafaka hakkı kalkmadı. Karar 30 Haziran 2027'de",103.7,'adliye03',.55,'G'),
("yürürlüğe girecek. Sizce nafakanın bir süresi olmalı mı,",108.35,'adliye',.5,'GR'),
("yoksa ihtiyaç sürdükçe ödenmeli mi? Düşüncelerinizi...",112.88,'kadincocuk',.5,'TR'),
("Kaynaklar video açıklamasında. (kapanış)",118.5,'sihhiye',.45,'G')]
def kut(s,T='/tmp/200/k/'):
    w,h=Image.open(T+s[2]+'.jpg').size
    ch=h;cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    x=min(max(s[3]*w-cw/2,0),w-cw);return x,(h-ch)/2,cw,ch
if __name__=='__main__':
    P='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';ft=ImageFont.truetype(P,34);f2=ImageFont.truetype(P,14)
    AD={'T':'TEMSİLÎ','R':'TEKRAR','B':'BELGE','Y':'YENİ','G':'GÜNÜMÜZ'}
    for n in(0,1):
        W=Image.new('RGB',(4*300,3*600),'#222');d=ImageDraw.Draw(W)
        for i,s in enumerate(S[n*12:n*12+12]):
            im=Image.open('/tmp/200/k/'+s[2]+'.jpg').convert('RGB');x,y,cw,ch=kut(s);z=0 if 'B' in s[4] else .06
            x+=cw*z;y+=ch*z*(0.05 if s[2]=='kibris' else 1);cw*=1-2*z;ch*=1-2*z
            a=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((280,498),Image.LANCZOS);X,Y=i%4*300+10,i//4*600+5
            W.paste(a,(X,Y));d.rectangle((X,Y,X+58,Y+44),fill='#c00');d.text((X+6,Y+2),str(n*12+i+1),font=ft,fill='white')
            t=(S+[('',SON)])[n*12+i+1][1]-s[1];d.text((X,Y+502),f"{s[1]:.0f}. sn ({t:.1f})",font=f2,fill='white');d.text((X+105,Y+502),'+'.join(AD[c] for c in s[4]),font=f2,fill='#ffb84d')
            for q,l in enumerate(textwrap.wrap(s[0],31)[:3]):d.text((X,Y+521+q*18),l,font=f2,fill='#ddd')
        W.save(f'/tmp/200/200_sahneler_{n+1}.jpg',quality=90)
