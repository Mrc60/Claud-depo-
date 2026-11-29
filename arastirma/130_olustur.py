import json
exec(open('arastirma/130_k.py').read())
w=json.load(open('/tmp/w130.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[(",''",", \""),(".''",".\""),("uç bizi","uç, bizi"),("Hürkuş'un","Hürkuş'un"),("Gazi Emir","Gaziemir"),("mahkum","mahkûm"),("Meydanı'nda","meydanında")]
D=109.95
S=[(0,'ist'),(7.18,'izm'),(12.06,'mon'),(17.66,'yap'),(22.26,'sak'),(28.94,'usk'),(33.84,'k6a'),(40.06,'k6b'),(45.74,'hav'),(50.46,'pil'),(55.52,'cev'),(61.36,'goz'),(66.08,'uze'),(71.36,'xiv'),(76.80,'mil'),(82.20,'tre'),(87.50,'hsp'),(92.40,'hbo'),(97.06,'ada'),(102.14,'htk')]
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
    p,bs,kay,lis,gor,_,_,on,hz=K[f]
    cap=' '.join(EK[i] for i in ids)
    for a,b in CAPFIX: cap=cap.replace(a,b)
    hiz=hz
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,
      "image":{"local":B+p,"fit":"doldur","hiz":hiz,"kirp":kirp(f),"baslik":bs,"kaynak":kay,"lisans":lis,**({"onay":on} if on else {})}})
    kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":130,"slug":"vecihi","title":"Vecihi Hürkuş: ilk Türk uçağı ve ceza","youtube_title":"","youtube_description":"",
"sources":["Atatürk Ansiklopedisi","TÜBİTAK","AA"],"acilis":"İlk uçağı yaptı,\nceza aldı",
"dis_ses":{"file":"assets/ses/130_vecihi.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/130_vecihi.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
