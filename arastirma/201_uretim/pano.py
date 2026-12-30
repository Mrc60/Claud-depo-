import json
from PIL import Image,ImageDraw,ImageFont
d=json.load(open('/tmp/201/201_medine.json'));P='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f=ImageFont.truetype(P,20);S=d['segments'];K=[k[0] for k in d['dis_ses']['kesimler']]
W=Image.new('RGB',(7*2*112+20,4*225),'#222');dr=ImageDraw.Draw(W)
for i,s in enumerate(S):
    m=s['image'];im=Image.open(m['local']).convert('RGB');w,h=im.size;k=m['kirp'];o=m['odak_y']
    x0,y0,cw,ch=k[0]*w,k[1]*h,(k[2]-k[0])*w,(k[3]-k[1])*h
    for j,z in enumerate((1.12,1.12*1.07)):
        a,b=cw/z,ch/z;x=x0+(cw-a)/2;y=y0+(ch-b)*(o if j else (.5 if z<1.2 and False else o))
        q=im.crop((int(x),int(y),int(x+a),int(y+b))).resize((108,192));X=(i%7)*2*112+j*110+5;Y=i//7*225+4
        W.paste(q,(X,Y))
        if i==0 and j==0:
            g=ImageFont.truetype(P,12);dr.text((X+54,Y+57),'72 GÜN',font=g,fill='white',anchor='mm');dr.text((X+54,Y+69),'TESLİM ETMEDİ',font=ImageFont.truetype(P,10),fill='orange',anchor='mm')
    dr.text((X-105,Y+194),f'{i+1}  {K[i][0]:.0f}sn',font=f,fill='orange')
W.save('/tmp/201/son_pano.jpg',quality=90)
