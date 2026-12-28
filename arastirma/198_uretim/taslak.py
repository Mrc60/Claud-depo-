import textwrap
from PIL import Image,ImageDraw,ImageFont
# cümle, başlangıç, görsel, x merkez, işaret (Y yeni, T temsilî, R tekrar, B belge)
SON=159.16
S=[("Paris sokaklarında Osmanlı Hanedanı'ndan iki kadın akşamları",0,'corba',.76,'T'),
("evlerin önüne bırakılan yiyecek artıklarını ararken görüldü.",4.6,'kagit',.52,'T'),
("1952 yılında Türkiye Büyük Millet Meclisi'nde anlatıldı.",9.8,'hamdullah',.40,'Y'),
("Ama asıl çarpıcı olan şu. 28 yıl önce",14.3,'teras',.52,'R'),
("bu kadınların ülkeden gönderilmemesi için itiraz edilmişti.",19.0,'meclis1',.55,'R'),
("Tarih, 3 Mart 1924. Halifelik kaldırıldı.",23.5,'halife',.55,'Y'),
("Hanedanın bütün üyelerinin Türkiye dışına çıkarılması kararlaştırıldı.",28.3,'babakiz',.44,'Y'),
("Erkekleri değil, kadınları, damatları ve çocukları da kapsıyordu.",33.7,'aile',.52,'Y'),
("Hepsi vatandaşlıktan çıkarılacaktı. Muhtar Bey itiraz etti.",40.1,'oturum',.70,'R'),
("Erkekler gitsin ama kadınlara dokunulmasın.",46.3,'zabit',.5,'B'),
("Ragıb Bey ise başka bir tehlikeye dikkat çekti. Aradan 800 yıl",50.8,'salon',.62,'R'),
("biri çıkıp hak iddia edebilir, kan dökülebilirdi. Teklif reddedildi.",56.9,'kahn1',.42,'R'),
("Son halife Abdülmecid Efendi'ye yalnızca birkaç saat verildi.",64.6,'journal',.40,'Y'),
("Valinin anlattığına göre: ben hain değilim, ölsem de gidemem",70.7,'yakin',.55,'Y'),
("Ama karar verilmişti. Sabaha karşı saraydan",77.6,'saray',.30,'R'),
("çıkarıldı. Çatalca'dan trene bindirildi.",82.1,'afis',.5,'Y'),
("Naciye Sultan da üç çocuğuyla sürgüne gidenler arasındaydı.",87.2,'naciye',.5,'Y'),
("Hatıratında siyasetle ilgisinin olmadığını, memleketini sevdiğini",93.2,'ciragan',.45,'R'),
("155 kişilik ailenin çoğu bunun kısa süreceğini düşünüyordu.",100.0,'galata',.5,'R'),
("Kadınlar 28 yıl, erkekler 50 yıl bekledi.",105.2,'nice',.62,'Y'),
("Son halife bir daha Türkiye'ye dönemedi.",109.7,'hal',.50,'Y'),
("Naaşı Paris'teki camide yaklaşık 10 yıl kaldı.",114.4,'cami',.42,'Y'),
("Sonunda Medine'ye defnedildi. Ve yıllar sonra,",118.7,'medine',.82,'R'),
("1952'de Meclis bu konuyu görüştü. Kadınlara izin verildi.",122.7,'meclis2',.45,'R'),
("Gerekçe dikkat çekiciydi. Taht veya halifelik iddiasında bulunamazdı.",129.8,'gerekce',.5,'B'),
("Muhtar Bey bunu daha 1924'te savunmuştu.",135.6,'giris',.62,'R'),
("Sizce bütün ailenin gönderilmesi gerekli miydi,",143.2,'durru',.48,'Y'),
("yoksa kadınlar ve çocuklar kalabilir miydi?",148.4,'durru19',.5,'Y'),
("Kapanış",153.5,'yuruyus',.50,'Y')]
def kut(s,T='/tmp/198/k_'):
    w,h=Image.open(T+s[2]+'.jpg').size
    ch=h;cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    x=min(max(s[3]*w-cw/2,0),w-cw);return x,(h-ch)/2,cw,ch
if __name__=='__main__':
    P='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';ft=ImageFont.truetype(P,34);f2=ImageFont.truetype(P,14)
    AD={'T':('TEMSİLÎ','#ff9d2e'),'R':('TEKRAR','#6fb7ff'),'B':('BELGE','#dddddd'),'Y':('YENİ','#6be07a')}
    for n in(0,1):
        W=Image.new('RGB',(5*300,3*595),'#222');d=ImageDraw.Draw(W)
        for i,s in enumerate(S[n*15:n*15+15]):
            im=Image.open('/tmp/198/k_'+s[2]+'.jpg').convert('RGB');x,y,cw,ch=kut(s)
            a=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((280,498),Image.LANCZOS);X,Y=i%5*300+10,i//5*595+5
            W.paste(a,(X,Y));d.rectangle((X,Y,X+58,Y+44),fill='#c00');d.text((X+6,Y+2),str(n*15+i+1),font=ft,fill='white')
            t=(S+[('',SON)])[n*15+i+1][1]-s[1];d.text((X+190,Y+502),AD[s[4]][0],font=f2,fill=AD[s[4]][1]);d.text((X,Y+502),f"{s[1]:.0f}. sn ({t:.1f} sn)",font=f2,fill='white')
            for q,l in enumerate(textwrap.wrap(s[0],31)[:3]):d.text((X,Y+521+q*18),l,font=f2,fill='#ddd')
        W.save(f'/tmp/198/198_sahneler_{n+1}.jpg',quality=90)
