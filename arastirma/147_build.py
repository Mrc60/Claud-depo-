import json,re,difflib
from PIL import Image
W=json.load(open('/tmp/n147/words.json'))
T=[]
for s,e,w in W:
    if w.startswith("'") and T: T[-1]=[T[-1][0],e,T[-1][2]+w]
    else: T.append([s,e,w])
CAP=open('arastirma/147_altyazi.txt').read().split()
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
END=106.98
def kk(ad,cx,tam=False):
    if isinstance(tam,list): return tam
    w,h=Image.open(f"assets/belgeler/147_{ad}").size
    if w/h>9/16: cw,ch=h*9/16,h
    else: cw,ch=w,w*16/9
    x0=min(max(cx*w-cw/2,0),w-cw); y0=0
    return [round(x0/w,3),round(y0/h,3),round((x0+cw)/w,3),round((y0+ch)/h,3)]
CM="Wikimedia Commons"
S=[ # bas, dosya, cx, kirp, gorunen, baslik, odak_y, yaklas
(0.0,"ys_kordon.jpg",.5,False,"Olay yerinde kordon kuran askerler","Sütlüce'de patlama bölgesindeki kordon · Yeni Sabah, 3 Mart 1949",0.4,None),
(4.5,"enver_ahmet_nuri_1909.jpg",.82,False,"Enver Paşa, babası Ahmet Bey ve kardeşi Nuri","Enver, babası Ahmet ve Nuri, 1909 · kamu malı",0.25,None),
(10.14,"nuri_portre.jpg",.5,[0.143,0,0.857,0.92],"Nuri Paşa'nın portresi","Nuri Killigil (Nuri Paşa) · Wikimedia Commons, CC BY-SA",0.3,None),
(18.74,"ys_sayfa_alt.jpg",.5,False,"Gazete sayfası, kamera resmî tebliğ kutusuna yaklaşıyor (7 ölü 16 yaralı)","İstanbul Valiliği tebliği · Yeni Sabah, 3 Mart 1949",0.4,{"hedef":[0.56,0.46],"son":0.32}),
(30.54,"ys_kasiyer.jpg",.5,False,"Hastanede yatan yaralı kadın ve başında hemşire","Nuri Paşa'yı depoya girerken gören yaralı kasiyer · Yeni Sabah, 3 Mart 1949",0.4,None),
(38.7,"sehitlik_genis.jpg",.35,False,"Edirnekapı Şehitliği'nde Sütlüce şehitlerinin mezarları","Edirnekapı Şehitliği, Sütlüce şehitleri · Wikimedia Commons, CC0",0.5,None),
(44.3,"tbmm_77_sayfa.jpg",.5,False,"Meclis tutanağı sayfası, kamera Suriye-Mısır sipariş izni satırlarına yaklaşıyor","TBMM Tutanak Dergisi, 18 Mart 1949, s.77",0.4,{"hedef":[0.66,0.33],"son":0.42}),
(54.06,"ys_sayfa_ust.jpg",.5,False,"Gazetenin birinci sayfası, kamera 'Kasıt var mı?' satırına yaklaşıyor","Yeni Sabah birinci sayfa, 3 Mart 1949",0.4,{"hedef":[0.9,0.5],"son":0.42}),
(60.02,"tbmm_bina_1940lar.jpg",.62,False,"1940'larda Türkiye Büyük Millet Meclisi binası","TBMM binası, 1940'lar · Basın Yayın Genel Müdürlüğü arşivi",0.4,None),
(67.48,"tbmm_74_sayfa.jpg",.5,False,"Meclis tutanağı sayfası, kamera termometre satırlarına yaklaşıyor","TBMM Tutanak Dergisi, 18 Mart 1949, s.74",0.4,{"hedef":[0.25,0.8],"son":0.42}),
(77.12,"mezar_sehitlik.jpg",.5,False,"Nuri Paşa ve 28 kişinin şehit olduğunu yazan mezar taşı","Edirnekapı Şehitliği, Nuri Killigil mezar taşı · Wikimedia Commons, CC0",0.4,{"hedef":[0.5,0.44],"son":0.55}),
(83.14,"tbmm_68_sayfa.jpg",.5,False,"Meclis tutanağı sayfası, kamera bakanın 'imkân yoktur' sözüne yaklaşıyor","TBMM Tutanak Dergisi, 18 Mart 1949, s.68",0.4,{"hedef":[0.66,0.3],"son":0.42}),
(88.56,"kafkas_kurmay.jpg",.5,False,"Kafkas İslam Ordusu kurmay heyeti toplu fotoğrafı","Kafkas İslam Ordusu kurmay heyeti, 1918 · kamu malı",0.4,None),
(99.76,"baku_topcu.jpg",.78,False,"Bayrak dalgalanan bir mevzide topçular","Kafkas İslam Ordusu topçuları, 1918 · kamu malı",0.4,None),
]
def KAY(img):
    if img.startswith("ys_"): return ("Yeni Sabah, 3 Mart 1949, s.1 (Ankara Üniv. DSpace)","Kamu malı (1949, yayından 70 yıl geçti; imzasız gazete fotoğrafı)")
    if img.startswith("tbmm"): return ("TBMM Tutanak Dergisi, D.VIII C.17 B.57, 18.3.1949","Kamu malı (resmî tutanak)")
    if img=="nuri_portre.jpg": return (CM,"CC BY-SA")
    if img in ("mezar_sehitlik.jpg","sehitlik_genis.jpg"): return (CM,"CC0")
    if img=="tbmm_bina_1940lar.jpg": return (CM+" (Turkey in Photographs, DGPI)","No restrictions")
    return (CM,"Kamu malı")
segs=[];kes=[]
for i,(b,img,cx,tam,gor,bas,oy,yk) in enumerate(S):
    e=S[i+1][0] if i+1<len(S) else END
    ws=[x for x in H if b-0.05<=x[0]<e-0.05]
    cap=' '.join(x[2] for x in ws)
    bol=[];j=0
    while j<len(ws):
        n=4 if len(ws)-j!=5 else 3; n=min(n,len(ws)-j)
        st=b if j==0 else ws[j][0]; en=e if j+n>=len(ws) else ws[j+n][0]
        bol.append({"start":round(st,2),"end":round(en,2),"n":n}); j+=n
    say=cap.replace("'","")
    im={"local":f"assets/belgeler/147_{img}","fit":"doldur","hiz":(0.5 if ("sayfa" in img or "bina" in img) else 1.0),"kirp":kk(img,cx,tam),"odak_y":oy,"baslik":bas,"kaynak":KAY(img)[0],"lisans":KAY(img)[1]}
    if yk: im["yaklas"]=yk; im["kirp"]=[0,0,1,1]
    if "bina" in img: im["onay"]={"tekrar":"TEK1 05.12.2026 17:0x: #94 Meclis binası tekrarını kullan (onayladı)"}
    segs.append({"say":say,"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,"image":im})
    kes.append([[round(b,2),round(e,2)]])
    print(i+1,f"{b:5.1f}-{e:5.1f} ({e-b:.1f})",img,'|',cap[:70])
d={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":147,"slug":"killigil","title":"Sütlüce Faciası","youtube_title":"","youtube_description":"","sources":7,"acilis":"Sabotaj mı,\nihmal mi?","dis_ses":{"file":"assets/ses/147_killigil.mp3","kesimler":kes},"segments":segs,"surum":"v2"}
json.dump(d,open('episodes/147_killigil.json','w'),ensure_ascii=False,indent=1)
