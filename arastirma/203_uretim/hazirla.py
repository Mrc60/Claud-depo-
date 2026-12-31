from PIL import Image,ImageOps,ImageFilter
import glob,os
Image.MAX_IMAGE_PIXELS=None
B='assets/belgeler/';L='/tmp/203l/m%s.tif';H='/tmp/203i/H%s';T='/tmp/203g/ht-5.jpg'
a,b=[Image.open('/tmp/203/s/kanun-0%d.jpg'%n).convert('L') for n in(1,2)]
def kirp(p,y0,y1):
    q=p.crop((0,y0,p.width,y1)).point(lambda v:255 if v<128 else 0);n=q.resize((q.width,1),Image.BOX).load();x=[i for i in range(q.width) if n[i,0]>4]
    return p.crop((x[0]-4,y0,x[-1]+4,y1))
a,b=kirp(a,90,3140),kirp(b,150,b.height);W=int(max(a.width,b.width)/.9);m=int(W*.05)
c=Image.new('L',(W,W*16//9),255);c.paste(a,(m,40));c.paste(b,(m,a.height+60));c.save('/tmp/203/s/kanun2.jpg');print(a.size,b.size,W)
M={'kule':(H%'ys-5.jpg',(.672,.0175,.980,.176),0),'usta':(H%'ys-5.jpg',(.8195,.289,.9655,.484),0),
'ekip':(H%'cu-2.jpg',(.1485,.169,.3705,.355),0),'manset':(H%'ta-1.jpg',(.624,.112,.978,.578),1),
'hermis':(T,(.177,.0345,.475,.176),0),'hermis2':(T,(.492,.0325,.788,.174),0),
'kanun':('/tmp/203/s/kanun2.jpg',(0,0,1,1),0),'tapa':(L%'16254',(.10,.07,.94,.94),0),'nehir':(L%'16249',(.04,.08,.96,.94),0),
'ipc':(L%'16248',(.06,.08,.93,.95),0),'ipckule':(L%'13162',(.12,.05,.92,.95),0),'terk':(L%'8a39666',(.06,.03,.95,.95),0),
'beton':(L%'8a29726',(.02,.07,.97,.95),0),'mikser':(L%'8b24239',(.03,.03,.97,.93),0),
'koy':(B+'091_meydan.jpg',(0,0,.93,.95),0),'ist':(B+'116_istanbul1950.jpg',(0,0,1,1),0),'81':(B+'054_sokak1981.jpg',(0,0,1,1),0),
'anit':('/tmp/203/s/203_isci_aniti.jpg',(0,0,1,1),1),'tpao':('/tmp/203/s/203_tpao_bina.jpg',(0,0,1,1),1),'raman':('/tmp/203/s/raman1b.jpg',(0,0,1,1),1),
'pompa':('/tmp/203/s/pumpk.jpg',(0,0,1,1),1),'raman2':('/tmp/203/s/raman2.jpg',(0,0,1,1),1)}
for k,(f,c,r) in M.items():
    try:i=Image.open(f).convert('RGB' if r else 'L')
    except Exception as e:print('YOK',k,e);continue
    w,h=i.size;i=i.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)));i.thumbnail((3400,3400) if k=='raman' else (2600,2600),Image.LANCZOS)
    if k in('kule','usta','ekip','hermis','hermis2'):i=ImageOps.autocontrast(i.filter(ImageFilter.GaussianBlur(1.8 if 'hermis' in k else 3)),cutoff=.1);i=Image.blend(i,i.point(lambda v:70+v*.55),.45)
    i.save('/tmp/203/p/%s.jpg'%k,quality=95);print(k,i.size)
