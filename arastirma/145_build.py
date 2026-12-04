import json,re,difflib
from PIL import Image
W=json.load(open('/tmp/n145/words.json'))
# transkriptte "Kemal 'in" iki parça: eki öncekine bağla
T=[]
for s,e,w in W:
    if w.startswith("'") and T: T[-1]=[T[-1][0],e,T[-1][2]+w]
    else: T.append([s,e,w])
CAP=open('arastirma/145_altyazi.txt').read().split()
norm=lambda x:re.sub(r"[^a-zçğıöşü0-9]","",x.lower().replace("İ","i").replace("I","ı"))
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
END=99.47
def kk(ad,cx,cy=0.5,tam=False):
    if isinstance(tam,list): return tam
    if tam: return [0,0,1,1]
    w,h=Image.open(f"assets/belgeler/145_{ad}").size
    if w/h>9/16: cw,ch=h*9/16,h
    else: cw,ch=w,w*16/9
    x0=min(max(cx*w-cw/2,0),w-cw); y0=min(max(cy*h-ch/2,0),h-ch)
    return [round(x0/w,3),round(y0/h,3),round((x0+cw)/w,3),round((y0+ch)/h,3)]
CM="Wikimedia Commons"; NEK="Cumhuriyet gazetesi arşivi (İstanbul Üniversitesi NEK)"
S=[ # bas, dosya, cx, tam(kaydır), gorunen, baslik, kaynak, odak_y, hiz
(0.0,"ataturk_makbule.jpg",.22,False,"Mustafa Kemal bir kalabalığın önünde, takım elbiseli","Mustafa Kemal ve kız kardeşi Makbule Hanım · kamu malı",CM,0.25,1.0),
(7.95,"kurucular.jpg",.45,False,"Serbest Cumhuriyet Fırkası'nın kurucuları bir masanın başında oturuyor","Serbest Cumhuriyet Fırkası kurucuları, 1930 · kamu malı",CM,0.35,1.0),
(14.5,"fethi_portre.jpg",.5,False,"Ali Fethi Bey'in kalpaklı portresi","Ali Fethi (Okyar) Bey · kamu malı",CM,0.2,1.0),
(20.85,"cum_5eylul_rihtim.jpg",.5,False,"Cumhuriyet gazetesi: İzmir rıhtımında tezahürat haberi ve Fethi Bey'in çıktığı rıhtımın fotoğrafı","Cumhuriyet gazetesi, 5 Eylül 1930: Fethi Bey'in çıktığı İzmir rıhtımı · kamu malı",NEK,0.45,0.5),
(26.95,"cum_7eylul_anadolu.jpg",.5,False,"Cumhuriyet gazetesinde İzmir hadiseleri haberi ve taşlanan Anadolu gazetesi binası","Cumhuriyet gazetesi, 7 Eylül 1930 · kamu malı",NEK,0.3,0.5),
(33.2,"cum_6eylul_manset.jpg",.5,False,"Cumhuriyet gazetesi manşeti: İzmirde kanlı nümayişler, iki kişi öldü on beş yaralı var","Cumhuriyet gazetesi, 6 Eylül 1930 · kamu malı",NEK,0.05,0.5),
(37.75,"cum_6eylul_numayis.jpg",.5,False,"Aynı sayfada kanlı hadiselerin ayrıntısı ve İzmir Alsancak iskelesinde kalabalık","Cumhuriyet gazetesi, 6 Eylül 1930 · kamu malı",NEK,0.1,0.5),
(45.35,"samsun_ocak.jpg",.65,False,"Serbest Cumhuriyet Fırkası Samsun ocağının bayraklı binası ve önündeki kalabalık","Serbest Cumhuriyet Fırkası Samsun vilayet ocağı, 1930 · kamu malı",CM,0.4,1.0),
(50.4,"nuri_gazi.jpg",.66,False,"Gazi Mustafa Kemal melon şapkalı, paltolu","Gazi Mustafa Kemal ve Nuri (Conker) Bey, 1931 · kamu malı",CM,0.25,1.0),
(55.05,"fethi_ataturk.jpg",.48,False,"Mustafa Kemal smokinle bir davette oturuyor","Mustafa Kemal bir davette · kamu malı",CM,0.3,1.0),
(60.85,"cum_6ekim_secim.jpg",.5,False,"Cumhuriyet gazetesi: belediye seçimi haberi, sandık başında oy veren bir kadın","Cumhuriyet gazetesi, 6 Ekim 1930: Galata'da sandık başı · kamu malı",NEK,0.4,0.5),
(67.95,"cum_16ts_meclis.jpg",.5,False,"Cumhuriyet gazetesinde Meclis tartışması haberi: Fethi Bey'in münakaşası, milletvekili fotoğrafları, kürsüdeki Fethi Bey","Cumhuriyet gazetesi, 16 Kasım 1930: Meclis'teki seçim tartışması · kamu malı",NEK,0.1,0.5),
(75.85,"cum_18ts_fesih.jpg",.5,False,"Cumhuriyet gazetesi: Fethi Bey, Gazi ile siyasi sahada karşı karşıya gelmemek için fırkayı feshettiğini söylüyor; altta Fethi Bey ve Nuri Bey","Cumhuriyet gazetesi, 18 Kasım 1930 · kamu malı",NEK,0.05,0.5),
(81.85,"cum_13agustos.jpg",.5,False,"Cumhuriyet gazetesi: yeni fırkanın programı haberi, İsmet Paşa ile Fethi Bey yan yana yürüyor","Cumhuriyet gazetesi, 13 Ağustos 1930: İsmet Paşa ile Fethi Bey bir arada · kamu malı",NEK,0.25,0.5),
(88.6,"cum_11ekim_sandik.jpg",.5,False,"Cumhuriyet gazetesi: sandıklara hücum haberi, pankartlarla toplanan kalabalık","Cumhuriyet gazetesi, 11 Ekim 1930: seçim günü İstanbul'da kalabalık · kamu malı",NEK,0.4,0.5),
(94.55,"fethi_briand.jpg",.5,[0.48,0.05,0.846,0.95],"Fethi Bey Paris'te bir masada oturuyor, arkasında ayakta diplomatlar","Fethi Bey Paris'te Türk-Fransız dostluk antlaşmasının imzasında, 3 Şubat 1930 · Agence Rol, kamu malı",CM,0.3,1.0),
]
segs=[];kes=[]
for i,(b,img,cx,tam,gor,bas,kay,oy,hz) in enumerate(S):
    e=S[i+1][0] if i+1<len(S) else END
    ws=[x for x in H if b-0.05<=x[0]<e-0.05]
    cap=' '.join(x[2] for x in ws)
    bol=[];j=0
    while j<len(ws):
        n=4 if len(ws)-j!=5 else 3; n=min(n,len(ws)-j)
        st=b if j==0 else ws[j][0]; en=e if j+n>=len(ws) else ws[j+n][0]
        bol.append({"start":round(st,2),"end":round(en,2),"n":n}); j+=n
    say=cap.replace("'","").replace('"',"").replace("Kemalin","Kemal in").replace("Kemalle","Kemal ile")
    im={"local":f"assets/belgeler/145_{img}","fit":"doldur","hiz":hz,"kirp":kk(img,cx,tam=tam),"odak_y":oy,"baslik":bas,"kaynak":kay,"lisans":"Kamu malı"}
    segs.append({"say":say,"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,"image":im})
    kes.append([[round(b,2),round(e,2)]])
    print(i+1,f"{b:5.1f}-{e:5.1f} ({e-b:.1f})",img,'|',cap[:80])
d={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":145,"slug":"serbest_firka","title":"Serbest Cumhuriyet Fırkası","youtube_title":"","youtube_description":"","sources":8,"acilis":"Atatürk'ün istediği\nmuhalefet partisi","dis_ses":{"file":"assets/ses/145_serbest_firka.mp3","kesimler":kes},"segments":segs}
ODAK={'5eylul_rihtim':0.05,'6ekim_secim':0.05,'11ekim_sandik':0.1,'13agustos':0.1}
for s in d['segments']:
    for k,v in ODAK.items():
        if k in s['image']['local']: s['image']['odak_y']=v
d['surum']='v3'
json.dump(d,open('episodes/145_serbest_firka.json','w'),ensure_ascii=False,indent=1)
