from PIL import Image,ImageDraw,ImageFont
exec(open('arastirma/194_uretim/liste.py').read())
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34);f2=ImageFont.truetype(ft.path,15)
def kut(s):
    w,h=Image.open('assets/belgeler/194_s_'+s[2]+'.jpg').size
    
    if s[2]=='kanun':return .0*w,0,h*9/16,h
    ch=h*s[4];cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    x=min(max(s[3]*w-cw/2,0),w-cw);y=(h-ch)*s[5];return x,y,cw,ch
if __name__=='__main__':
    W=Image.new('RGB',(6*300,4*560),'#222');d=ImageDraw.Draw(W)
    for i,s in enumerate(S):
        im=Image.open('assets/belgeler/194_s_'+s[2]+'.jpg').convert('RGB');x,y,cw,ch=kut(s)
        a=im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((280,498),Image.LANCZOS);X,Y=i%6*300+10,i//6*560+5
        W.paste(a,(X,Y));d.rectangle((X,Y,X+58,Y+44),fill='#c00');d.text((X+6,Y+2),str(i+1),font=ft,fill='white')
        t1=S[i+1][1] if i+1<len(S) else SON;d.text((X,Y+500),f"{s[1]:.0f}. sn ({t1-s[1]:.1f} sn)",font=f2,fill='white');d.text((X,Y+520),s[0].replace('|',' ')[:33],font=f2,fill='#ddd')
    W.save('/tmp/194_sahne_panosu.jpg',quality=90)
