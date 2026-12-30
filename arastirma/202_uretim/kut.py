from PIL import Image
def kut(s,f):
    w,h=Image.open(f).size;ch=h;cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    cw*=s[8];ch*=s[8]
    return min(max(s[3]*w-cw/2,0),w-cw),min(max(s[4]*h-ch/2,0),h-ch),cw,ch
