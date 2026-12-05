import json,re,difflib
from PIL import Image
W=json.load(open('/tmp/n146/words.json'))
T=[]
for s,e,w in W:
    if w.startswith("'") and T: T[-1]=[T[-1][0],e,T[-1][2]+w]
    else: T.append([s,e,w])
CAP=open('arastirma/146_altyazi.txt').read().split()
norm=lambda x:re.sub(r"[^a-zçğıöşü0-9]","",x.lower().replace("İ","i").replace("I","ı").replace("â","a"))
a=[norm(x[2]) for x in T]; b=[norm(x) for x in CAP]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
H=[None]*len(CAP)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for k in range(i2-i1): H[j1+k]=[T[i1+k][0],T[i1+k][1],CAP[j1+k]]
    else:
        print("FARK",tag,[T[i][2] for i in range(i1,i2)],CAP[j1:j2])
        st=T[i1][0] if i1<len(T) else T[-1][1]; en=T[i2-1][1] if i2>i1 else st
        n=j2-j1
        for k in range(n): H[j1+k]=[st+(en-st)*k/max(n,1),st+(en-st)*(k+1)/max(n,1),CAP[j1+k]]
END=76.04
def kk(ad,cx,tam=False):
    if isinstance(tam,list): return tam
    w,h=Image.open(f"assets/belgeler/146_{ad}").size
    if w/h>9/16: cw,ch=h*9/16,h
    else: cw,ch=w,w*16/9
    x0=min(max(cx*w-cw/2,0),w-cw); y0=0
    return [round(x0/w,3),round(y0/h,3),round((x0+cw)/w,3),round((y0+ch)/h,3)]
CM="Wikimedia Commons"
S=[ # bas, dosya, cx, kirp, gorunen, baslik, odak_y
(0.0,"siper_sag_kanat.jpg",.3,False,"Siperde başlıklı Osmanlı askerleri yan yana oturuyor","Çanakkale, Güney Grubu sağ kanadında Osmanlı askerleri, 1915 · kamu malı",0.3),
(5.12,"assault.jpg",.6,False,"Osmanlı askerleri tüfekleriyle hücuma kalkıyor","Osmanlı askerleri hücumda, Birinci Dünya Savaşı · kamu malı",0.5),
(10.36,"ordu_fesli.jpg",.5,[0.33, 0.045, 0.669, 0.875],"Fesli genç Osmanlı askerleri silahlarıyla sıra halinde duruyor","Osmanlı askerleri (tarihsiz) · Bain News Service, LOC, kamu malı",0.15),
(18.14,"gecit_toreni.jpg",.45,[0.25,0.05,0.625,0.95],"Sıra sıra dizilmiş Osmanlı askerleri ve atlı subaylar","Osmanlı askerleri toplu halde, Birinci Dünya Savaşı · kamu malı",0.5),
(23.84,"asker_toplu.jpg",.5,[0.31,0.02,0.684,0.96],"Bir binanın önünde toplanmış kalabalık Osmanlı askerleri","Osmanlı askerleri, Birinci Dünya Savaşı · kamu malı",0.5),
(30.84,"alay_sancak.jpg",.5,False,"Bayraklarla dizilmiş Osmanlı askerleri, sancak töreni","27. Alay sancağına İmtiyaz Madalyası takılırken · kamu malı",0.4),
(36.1,"yarali_tahliye.jpg",.3,[0.05,0,0.417,0.87],"Cepheden yaralı Türk askerleri sıra halinde tahliye ediliyor","Cephede yaralanan Türk askerlerinin tahliyesi, Çanakkale · kamu malı",0.4),
(41.86,"siper_piyade.jpg",.6,False,"Siperde tüfeğiyle bekleyen genç bir Osmanlı piyadesi","Siperde Osmanlı piyadeleri, Birinci Dünya Savaşı · kamu malı",0.4),
(46.5,"maydos_subay.jpg",.5,[0.315,0,0.686,0.88],"Bombardımanla yıkılmış bir evin önünde üç Osmanlı subayı","Maydos'ta yıkılan ev harabelerinde subaylar, Çanakkale · kamu malı",0.4),
(52.3,"kudus_talim.jpg",.5,False,"Kudüs'te Davut Kulesi önünde talim yapan Osmanlı askerleri","Osmanlı askerleri Kudüs'te talimde (tarih kesin değil) · LOC, kamu malı",0.6),
(58.34,"silah_deneme.jpg",.55,[0.391,0.08,0.709,1],"Osmanlı askerleri ve subaylar bir silahın başında toplanmış","Osmanlı askerleri, Birinci Dünya Savaşı · kamu malı",0.5),
(63.42,"sahra_mutfagi.jpg",.4,[0.21,0,0.594,0.9],"Atlı sahra mutfağı arabası ve başında bir Osmanlı askeri","Osmanlı ordusunun sahra mutfağı, Birinci Dünya Savaşı · kamu malı",0.4),
(68.6,"galicya1916.jpg",.5,[0.34, 0.0, 0.76, 1.0],"Çadırlı ordugâhta çatılmış tüfeklerin ardında oturan Osmanlı askerleri","XV. Osmanlı Kolordusu askerleri, Galiçya, 15 Ağustos 1916 · kamu malı",0.45),
]
segs=[];kes=[]
for i,(b,img,cx,tam,gor,bas,oy) in enumerate(S):
    e=S[i+1][0] if i+1<len(S) else END
    ws=[x for x in H if b-0.05<=x[0]<e-0.05]
    cap=' '.join(x[2] for x in ws)
    bol=[];j=0
    while j<len(ws):
        n=4 if len(ws)-j!=5 else 3; n=min(n,len(ws)-j)
        st=b if j==0 else ws[j][0]; en=e if j+n>=len(ws) else ws[j+n][0]
        bol.append({"start":round(st,2),"end":round(en,2),"n":n}); j+=n
    say=cap.replace("'","")
    im={"local":f"assets/belgeler/146_{img}","fit":"doldur","hiz":(0.5 if "maydos" in img else 1.0),"kirp":kk(img,cx,tam),"odak_y":oy,"baslik":bas,"kaynak":CM,"lisans":"Kamu malı"}
    segs.append({"say":say,"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,"image":im})
    kes.append([[round(b,2),round(e,2)]])
    print(i+1,f"{b:5.1f}-{e:5.1f} ({e-b:.1f})",img,'|',cap[:70])
d={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":146,"slug":"onbesliler","title":"Onbeşliler","youtube_title":"","youtube_description":"","sources":6,"acilis":"Onbeşliler\n15 yaşında mıydı?","dis_ses":{"file":"assets/ses/146_onbesliler.mp3","kesimler":kes},"segments":segs,"surum":"v2"}
json.dump(d,open('episodes/146_onbesliler.json','w'),ensure_ascii=False,indent=1)
