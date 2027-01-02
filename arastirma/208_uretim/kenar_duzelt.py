import json
from PIL import Image
p='episodes/208_camiler_satildi.json'
d=json.load(open(p))
# sahne: (kenar payi sol, ust, sag, alt) gorsel orani
B={1:(.02,.035,0,.0),9:(.0,.04,.0,.05),11:(.045,.06,.02,.012),18:(.05,.015,.0,.0),20:(.0,.085,.0,.16)}
o=Image.new('RGB',(5*420,760),(255,0,0))
for j,(n,b) in enumerate(B.items()):
    im=d['segments'][n-1]['image'];I=Image.open(im['local']).convert('RGB');w,h=I.size
    x0,y0,x1,y1=im['kirp'];cx=(x0+x1)/2
    Y0=max(b[1],y0);Y1=min(1-b[3],y1);X0=b[0];X1=1-b[2]
    ch=(Y1-Y0)*h;cw=ch*9/16;mw=(X1-X0)*w
    if cw>mw:cw=mw;ch=cw*16/9;Y0=max(Y0,min(Y0,1)) 
    x=min(max(cx*w-cw/2,X0*w),X1*w-cw);y=Y0*h
    k=[x/w,y/h,(x+cw)/w,(y+ch)/h];im['kirp']=[round(v,4) for v in k]
    print(n,w,h,im['kirp'],round(cw),round(ch))
    o.paste(I.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((410,729)),(j*420,10))
o.save('/tmp/208v/fix.jpg')
d['surum']=2
json.dump(d,open('/tmp/208v/yeni.json','w'),ensure_ascii=False,indent=1)
