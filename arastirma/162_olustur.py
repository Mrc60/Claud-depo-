import json
exec(open('arastirma/162_k.py').read())
w=json.load(open('arastirma/162_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("hezarfen","Hezarfen"),("Hezarfen yani binfenli","Hezarfen, yani bin fenli"),("Ahmet Çelebi","Ahmed Çelebi"),("ok meydanında","Okmeydanı'nda"),("8-9","sekiz dokuz"),("8 -9","sekiz dokuz"),("Hezarfenin","Hezarfen'in"),("Hezarfeni ","Hezarfen'i "),("doğancılar meydanına","Doğancılar Meydanı'na"),("4. Murat'ta","IV. Murad da"),("cezaire","Cezayir'e"),("postapuluna","posta puluna"),("rüzgarını","rüzgârını"),("hikaye","hikâye"),("boğazın","Boğaz'ın")]
D=118.13
S=[(0.00,'gk'),(7.46,'gg'),(15.44,'sey'),(20.18,'ga'),(25.50,'okm'),(31.02,'gs'),(35.60,'bu'),(40.24,'mg'),(45.32,'ma'),(52.48,'cp'),(57.00,'cm'),(62.40,'kk'),(68.10,'gko'),(72.90,'ph'),(77.50,'ku'),(82.08,'ort'),(88.92,'g93'),(93.64,'pul'),(99.10,'gaf'),(105.14,'kh'),(110.76,'bg')]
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
    p,bs,kay,lis,gor,_,_,on,hz,oy,yk=K[f]
    cap=' '.join(EK[i] for i in ids)
    for a,b in CAPFIX: cap=cap.replace(a,b)
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,
      "image":{"local":B+p,"fit":"doldur","hiz":hz,"kirp":kirp(f),**({"odak_y":oy} if oy is not None else {}),"baslik":bs,"kaynak":kay,"lisans":lis,**({"onay":on} if on else {}),**({"yaklas":yk} if yk else {})}})
    kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":162,"slug":"hezarfen","title":"Hezarfen uçtu mu?","youtube_title":"","youtube_description":"",
"sources":["Evliya Çelebi Seyahatnamesi 1. cilt (İkdam 1896, s. 670; YKY transkripsiyonu)","TDV İslâm Ansiklopedisi, Hezârfen Ahmed Çelebi","İlber Ortaylı açıklamaları","1950 PTT pulu (ICAO kongresi)"],
"acilis":"GALATA'DAN UÇTU MU?\nTEK KAYNAK VAR",
"dis_ses":{"file":"assets/ses/162_hezarfen.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/162_hezarfen.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:44], '|', s['caption'][:90])
