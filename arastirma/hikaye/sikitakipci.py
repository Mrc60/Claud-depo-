# Haftanın sıkı takipçileri hikâyesi (CLAUDE.md 8c). Kullanım:
# python3 arastirma/hikaye/sikitakipci.py "isim1" "isim2" ... -> out/hikaye_sikitakipci_1.png, _2.png
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
F='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
def kagit(seed):
    random.seed(seed)
    im=Image.new('RGB',(W,H),(226,218,200))
    n=Image.effect_noise((W,H),28).convert('L')
    im=Image.blend(im,Image.merge('RGB',(n,n,n)),0.10)
    d=ImageDraw.Draw(im)
    lk=Image.new('RGB',(W,H),(226,218,200));dl=ImageDraw.Draw(lk)
    for _ in range(14):
        x,y=random.randint(0,W),random.randint(0,H);r=random.randint(150,380)
        dl.ellipse((x-r,y-r,x+r,y+r),fill=(214,203,182))
    lk=lk.filter(ImageFilter.GaussianBlur(90))
    im=Image.blend(lk,im,0.5)
    k=Image.new('L',(W,H),0);dk=ImageDraw.Draw(k)
    for i in range(60): dk.rectangle((i,i,W-i,H-i),outline=int(120*(1-i/60)))
    return Image.composite(Image.new('RGB',(W,H),(150,135,110)),im,k)
def orta(d,y,t,f,c):
    w=d.textlength(t,font=f);d.text(((W-w)/2,y),t,font=f,fill=c)
def logo(im):
    try:
        lg=Image.open('assets/kanal/logo_kare.png').convert('RGBA').resize((150,150));im.paste(lg,((W-150)//2,230),lg)
    except Exception: pass
mur=(40,34,28);kir=(140,40,32)
isimler=sys.argv[1:] or ['isim_1','isim_2','isim_3','isim_4','isim_5']
im=kagit(1);d=ImageDraw.Draw(im);logo(im)
orta(d,420,'HAFTANIN',ImageFont.truetype(F,84),mur)
orta(d,520,'SIKI TAKİPÇİLERİ',ImageFont.truetype(F,84),kir)
d.line((200,650,880,650),fill=mur,width=4)
fi=ImageFont.truetype(F,62)
for i,s in enumerate(isimler[:5]): orta(d,730+i*130,s,fi,mur)
d.line((200,1420,880,1420),fill=mur,width=4)
fk=ImageFont.truetype(FR,40)
orta(d,1460,'Yorumlarınızla bize eşlik ettiğiniz',fk,mur)
orta(d,1515,'için çok teşekkür ederiz.',fk,mur)
orta(d,1600,'Sıradan Değil',ImageFont.truetype(F,46),kir)
im.save('out/hikaye_sikitakipci_1.png')
im=kagit(2);d=ImageDraw.Draw(im);logo(im)
orta(d,520,'HANGİ UNUTULMUŞ',ImageFont.truetype(F,68),mur)
orta(d,615,'YASAĞI, OLAYI',ImageFont.truetype(F,68),kir)
orta(d,710,'MERAK EDİYORSUNUZ?',ImageFont.truetype(F,68),mur)
orta(d,1460,'Sizin isteğinizle hazırlayalım.',fk,mur)
orta(d,1600,'Sıradan Değil',ImageFont.truetype(F,46),kir)
im.save('out/hikaye_sikitakipci_2.png')
print('ok')
