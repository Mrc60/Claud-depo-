import json
exec(open('arastirma/141_k.py').read())
w=json.load(open('../w141.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("Hikaye","Hikâye"),("hava müsteşarlığı","Hava Müsteşarlığı"),("tesisde","tesiste"),("520 .000","520.000"),("iflası mıydı yoksa","iflası mıydı, yoksa")]
D=111.15
S=[(0,'tm'),(7.4,'f1'),(12.6,'a2'),(18.5,'h1'),(25.4,'iz'),(32.6,'ek'),(39.4,'de'),(45.2,'hb'),(49.8,'ip'),(55.0,'ni'),(60.5,'hj'),(65.2,'a3'),(72.7,'cz'),(78.4,'ks'),(86.4,'es'),(91.5,'g23'),(96.1,'g24'),(103.7,'an')]
segs=[];kes=[]
for j,(bas,f) in enumerate(S):
    bit=S[j+1][0] if j+1<len(S) else D
    ids=[i for i,x in enumerate(w) if bas-0.05<=x[0]<bit-0.05 and EK[i]]
    bol=[];k=0
    while k<len(ids):
        m=min(4,len(ids)-k)
        if len(ids)-k-m==1: m+=1
        st=w[ids[k]][0] if k>0 else bas
        en=w[ids[k+m]][0] if k+m<len(ids) else min(bit,w[ids[-1]][1]+0.6)
        bol.append({"start":round(st,2),"end":round(en,2),"n":m});k+=m
    p,bs,kay,lis,gor,_,_,on,hz,oy=K[f]
    cap=' '.join(EK[i] for i in ids)
    for a,b in CAPFIX: cap=cap.replace(a,b)
    hiz=hz
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,
      "image":{"local":B+p,"fit":"doldur","hiz":hiz,"kirp":kirp(f),**({"odak_y":oy} if oy is not None else {}),"baslik":bs,"kaynak":kay,"lisans":lis,**({"onay":on} if on else {})}})
    kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":141,"slug":"kayseri_ucak","title":"Kayseri Uçak Fabrikası","youtube_title":"","youtube_description":"",
"sources":["Tayhani, Kayseri Tayyare Fabrikası, Atatürk Ansiklopedisi (2021)","Deniz, Türk-Alman ortaklığında TOMTAŞ (2018)","Yalçın, Kayseri Tayyare Fabrikası (2010)","Türk, Fahri, Belleten (2015)"],"acilis":"İlk uçak fabrikası\niki yılda kapandı",
"dis_ses":{"file":"assets/ses/141_kayseri_ucak.mp3","kesimler":kes},"surum":2,"segments":segs}
json.dump(ep,open('episodes/141_kayseri_ucak.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
