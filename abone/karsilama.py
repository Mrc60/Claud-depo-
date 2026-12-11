# IG abone karşılama videosu (bölüm değil, numara yok; birinci şahıs, taslak). Çalıştırma: python3 abone/karsilama.py video karsilama.mp4  (pano: ... pano out.jpg)
# Birinci sahis / gogus kamerasi tarzi: kamera hic durmadan ayni hizda ileri gider,
# gorseller yumusak capraz gecisle birbirine karisir. Fotografa ton/efekt yok.
import subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
import os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
SRC=R+"assets/belgeler/"; LORA=R+"fonts/Lora-Variable.ttf"; SES=R+"assets/ses/ig_abone_hosgeldin.mp3"
ASP=W/H; SES_OFS=0.3; K=0.04; XF=1.2   # K: saniyede %4 ileri, XF: gecis suresi
TOP=21.0
# gecis ortalari (ses: S1 bitis 1.97/S2 2.69, "olaylari," sonrasi 4.57-4.83, S2/S3 9.68-10.29, S4/S5 14.33-14.78)
KES=[0.0,2.33,6.10,9.98,14.55,TOP]
def lerp(a,b,t): return a+(b-a)*t
logo=Image.open(R+"assets/marka/siradan_degil_logo.jpg").convert("RGB").resize((W,W),Image.LANCZOS)
lc=Image.new("RGB",(W,H),(0,0,0)); m=Image.new("L",(W,W),255); dm=ImageDraw.Draw(m); f=int(W*0.09)
for y in range(f):
    v=int(255*y/f); dm.line([(0,y),(W,y)],fill=v); dm.line([(0,W-1-y),(W,W-1-y)],fill=v)
lc.paste(logo,(0,(H-W)//2),m)
SC=[
 dict(im=lc, odak=(0.5,0.47)),
 dict(f="141_junkers_f13", kirp=(0.315,0,0.585,1), odak=(0.47,0.40)),   # hangar kapisina dogru
 dict(f="031_ub360908_16600", kirp=(0,0,0.88,1), odak=(0.30,0.04)),     # belge: genisten basliga
 dict(f="130_portre_gozluk", kirp=(0.153,0,0.847,1), odak=(0.48,0.42)), # yuze dogru
 dict(f="159_cibali_isciler", kirp=(0.292,0,0.708,1), odak=(0.5,0.62)),
]
for i,s in enumerate(SC):
    if "f" in s:
        im=Image.open(SRC+s["f"]+".jpg").convert("RGB")
        x0,y0,x1,y1=s["kirp"]; s["im"]=im.crop((int(im.width*x0),int(im.height*y0),int(im.width*x1),int(im.height*y1)))
    im=s["im"]
    if im.width/im.height>ASP: ch=im.height; cw=ch*ASP
    else: cw=im.width; ch=cw/ASP
    cx=min(max(s["odak"][0]*im.width,cw/2),im.width-cw/2); cy=min(max(s["odak"][1]*im.height,ch/2),im.height-ch/2)
    s["b0"]=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2); s["fx"]=s["odak"][0]*im.width; s["fy"]=s["odak"][1]*im.height
    s["a"]=0.0 if i==0 else KES[i]-XF/2
    s["b"]=TOP if i==len(SC)-1 else KES[i+1]+XF/2
def goruntu(s,t):
    z=math.exp(K*(t-s["a"])); x0,y0,x1,y1=s["b0"]; fx,fy=s["fx"],s["fy"]
    box=(fx+(x0-fx)/z, fy+(y0-fy)/z, fx+(x1-fx)/z, fy+(y1-fy)/z)
    return s["im"].resize((W,H),Image.LANCZOS,box=box)
def ss(x): x=min(1,max(0,x)); return x*x*(3-2*x)
F=None; TXT="Aramıza hoş geldin!"; _d=ImageDraw.Draw(Image.new("RGB",(10,10)))
for sz in range(120,40,-4):
    F=ImageFont.truetype(LORA,sz)
    try: F.set_variation_by_name("Bold")
    except Exception: pass
    if _d.textlength(TXT,font=F)<=W-140: break
def kare(t):
    fr=None
    for i,s in enumerate(SC):
        if s["a"]<=t<=s["b"]:
            g=goruntu(s,t)
            if fr is None: fr=g
            else: fr=Image.blend(fr,g,ss((t-s["a"])/XF))
    if t<0.4: fr=Image.blend(Image.new("RGB",(W,H)),fr,t/0.4)
    if t>=TOP-2.6:
        a=min(1,(t-(TOP-2.6))/0.6); fr=fr.convert("RGBA"); ov=Image.new("RGBA",(W,H),(0,0,0,0))
        ImageDraw.Draw(ov).text((W/2,1195),TXT,font=F,fill=(246,239,227,int(255*a)),anchor="mm",stroke_width=4,stroke_fill=(4,8,14,int(210*a)))
        fr.alpha_composite(ov); fr=fr.convert("RGB")
    return fr
if sys.argv[1]=="video":
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-itsoffset",str(SES_OFS),"-i",SES,"-map","0:v","-map","1:a","-c:v","libx264","-pix_fmt","yuv420p","-crf","20",
        "-c:a","aac","-b:a","160k","-af","apad","-t",str(TOP),"-movflags","+faststart",sys.argv[2]],stdin=subprocess.PIPE)
    for n in range(int(round(TOP*FPS))): p.stdin.write(kare(n/FPS).tobytes())
    p.stdin.close(); p.wait()
else:
    ts=[x*0.75 for x in range(28)]
    th=[kare(t).resize((180,320)) for t in ts]
    out=Image.new("RGB",(186*14,326*2),"white")
    for k,im in enumerate(th): out.paste(im,((k%14)*186,(k//14)*326))
    out.save(sys.argv[2],quality=85)
