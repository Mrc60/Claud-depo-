import sys,textwrap;sys.path.insert(0,'arastirma/204_uretim')
from liste import S,SON;from kut import kut
from PIL import Image,ImageDraw,ImageFont
P='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';ft=ImageFont.truetype(P,34);f2=ImageFont.truetype(P,14)
AD={'T':'TEMSİLÎ','R':'TEKRAR','G':'GÜNÜMÜZ','I':'AYNI FOTO YAKIN'}
for n in range(3):
    G=S[n*8:n*8+8];W=Image.new('RGB',(1200,1210),'#222');d=ImageDraw.Draw(W)
    for i,s in enumerate(G):
        f='/tmp/204p/%s.jpg'%s[2];im=Image.open(f).convert('RGB');x,y,cw,ch=kut(s,f);z=.0536;x+=cw*z;y+=ch*z;cw*=1-2*z;ch*=1-2*z
        a=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((280,498),3);X,Y=i%4*300+10,i//4*605+5;W.paste(a,(X,Y))
        if n+i==0:
            for q,(t,c) in enumerate((('AŞININ ATASI','white'),("ANKARA'DAN ÇIKTI",'orange'))):d.text((X+140,Y+360+q*34),t,font=ImageFont.truetype(P,24),fill=c,anchor='mm')
        d.rectangle((X,Y,X+62,Y+44),fill='#c00');d.text((X+6,Y+2),str(n*8+i+1),font=ft,fill='white')
        e=S[n*8+i+1][1] if n*8+i+1<len(S) else SON
        d.text((X,Y+502),('+'.join(AD[c] for c in s[7]) or 'YENİ')+f'  {e-s[1]:.1f}sn {int(cw)}px',font=f2,fill='#ffb84d')
        for q,l in enumerate(textwrap.wrap(s[0].replace('|',' '),31)[:4]):d.text((X,Y+521+q*17),l,font=f2,fill='#ddd')
    W.save(f'/tmp/204p/204_sahneler_{n+1}.jpg',quality=88)
