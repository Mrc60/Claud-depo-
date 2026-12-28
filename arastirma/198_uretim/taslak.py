from PIL import Image,ImageDraw,ImageFont
# cümle, görsel, x merkez, yükseklik oranı, y konumu, işaret (Y yeni, T temsilî, R tekrar, B belge)
S=[("Osmanlı hanedanından iki kadın, Paris'te akşamları evlerin önüne atılan",'corba',.76,1,.5,'T'),
("yiyecek artıklarını ararken görüldü.",'kagit',.52,1,.5,'T'),
("Bunu 1952'de bir milletvekili Meclis'te anlattı.",'hamdullah',.40,1,.5,'Y'),
("28 yıl önce, aynı Meclis'te kadınlara dokunmayalım denilmişti.",'teras',.52,1,.5,'R'),
("Tarih, 3 Mart 1924. O gün halifelik kaldırıldı",'halife',.55,1,.5,'Y'),
("ve bütün Osmanlı ailesinin ülkeden çıkarılması kabul edildi.",'aile',.52,1,.5,'Y'),
("Kanun kadınları, damatları ve kadınların çocuklarını da kapsıyor",'durru19',.5,1,.5,'Y'),
("Trabzon milletvekili Muhtar Bey, erkekler gitsin ama kadınlar kalsın dedi.",'oturum',.70,1,.5,'R'),
("Kütahya milletvekili Ragıb Bey ise sekiz yüz yıl sonra bile",'salon',.62,1,.5,'R'),
("kan dökülür diyerek karşı çıktı. Teklif reddedildi.",'zabit',.5,1,.5,'B'),
("Son halife Abdülmecid Efendi'ye o gece sadece saatler verildi.",'journal',.40,1,.5,'Y'),
("Vali, onun ben hain değilim, ölsem gidemem dediğini anlattı.",'yakin',.55,1,.5,'Y'),
("Sabaha karşı ailesiyle saraydan çıkarıldı,",'saray',.30,1,.5,'R'),
("Çatalca'dan trene bindirildi.",'afis',.5,1,.5,'Y'),
("Naciye Sultan üç çocuğuyla sürgüne gitti. Yıllar sonra hatıratında,",'naciye',.5,1,.5,'Y'),
("kadındım, siyasetle hiç alakam yoktu, memleketimi seviyordum",'ciragan',.45,1,.5,'R'),
("155 kişilik aileden çoğu, kısa sürede döneceğini umuyordu.",'babakiz',.44,1,.5,'Y'),
("Ama kadınlar 28 yıl, erkekler 50 yıl bekledi.",'nice',.62,1,.5,'Y'),
("Son halife ise hiç dönemedi.",'hal',.50,1,.5,'Y'),
("Naaşı Paris'teki camide yaklaşık on yıl kaldı,",'cami',.42,1,.5,'Y'),
("sonunda Medine'ye defnedildi.",'medine',.82,1,.5,'R'),
("Meclis 1952'de kadınlara izin verirken,",'meclis2',.45,1,.5,'R'),
("gerekçede taht ya da halifelik iddia edemeyeceği yazıyordu.",'gerekce',.5,1,.5,'B'),
("Muhtar Bey de 1924'te kadınların siyasi gücü kalmaz demişti.",'meclis1',.55,1,.5,'R'),
("Sizce ailenin gönderilmesi gerekli miydi, yoksa kalabilir miydi?",'durru',.48,1,.5,'Y'),
("Düşüncelerinizi yorumlarda paylaşın.",'yuruyus',.50,1,.5,'Y')]
def kut(s,T='/tmp/198/k_'):
    w,h=Image.open(T+s[1]+'.jpg').size
    ch=h*s[3];cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    x=min(max(s[2]*w-cw/2,0),w-cw);return x,(h-ch)*s[4],cw,ch
if __name__=='__main__':
    P='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';ft=ImageFont.truetype(P,34);f2=ImageFont.truetype(P,14)
    AD={'T':('TEMSİLÎ','#ff9d2e'),'R':('TEKRAR','#6fb7ff'),'B':('BELGE','#dddddd'),'Y':('YENİ','#6be07a')}
    for n in(0,1):
        W=Image.new('RGB',(5*300,3*575),'#222');d=ImageDraw.Draw(W)
        for i,s in enumerate(S[n*13:n*13+13]):
            im=Image.open('/tmp/198/k_'+s[1]+'.jpg').convert('RGB');x,y,cw,ch=kut(s)
            a=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((280,498),Image.LANCZOS);X,Y=i%5*300+10,i//5*575+5
            W.paste(a,(X,Y));d.rectangle((X,Y,X+58,Y+44),fill='#c00');d.text((X+6,Y+2),str(n*13+i+1),font=ft,fill='white')
            d.text((X+190,Y+502),AD[s[5]][0],font=f2,fill=AD[s[5]][1]);d.text((X,Y+502),s[0][:20],font=f2,fill='white');d.text((X,Y+522),s[0][20:52],font=f2,fill='white');d.text((X,Y+542),s[0][52:84],font=f2,fill='white')
        W.save(f'/tmp/198/sahneler_{n+1}.jpg',quality=90)
