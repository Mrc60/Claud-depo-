import json
exec(open('arastirma/158_k.py').read())
w=json.load(open('arastirma/158_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
tk=[i for i,x in enumerate(EK) if x in ("Turkey,","Turkeya.")]
if len(tk)==3: EK[tk[1]]="Turquie,"; EK[tk[2]]="Turchia."
CAPFIX=[("bir at sanırız","bir ad sanırız"),("Peki bu","Peki, bu"),("Peki Anadolu","Peki, Anadolu"),("Peki devlet","Peki, devlet"),("Peki asıl","Peki, asıl"),("Peki ya","Peki ya"),("haçlı seferinden","Haçlı Seferinden"),("batılı","Batılı"),("Turkey, Turkey, Turkeya.","Turkey, Turquie, Turchia."),("Sevr anlaşmasında","Sevr Antlaşmasında"),("meclisin","Meclisin"),("şuydu.","şuydu:"),("şöyle der.","şöyle der:"),("şekli, hükümeti cumhuriyettir","şekli Hükümeti, Cumhuriyettir"),("yazıldı. Türkiye.","yazıldı: Türkiye."),("asıl soru şu.","asıl soru şu:")]
D=97.70
S=[(0.00,'izg'),(7.04,'izp'),(12.90,'the'),(19.30,'hk'),(24.00,'ha'),(28.80,'dun'),(33.40,'pit'),(38.90,'bal'),(43.90,'sim'),(49.90,'mec'),(54.80,'k21'),(61.90,'rg23'),(68.80,'k364'),(74.30,'man'),(79.30,'dua'),(83.80,'ssa'),(88.60,'trd'),(93.20,'trk')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":158,"slug":"turkiye_adi","title":"Türkiye adı nereden geliyor?","youtube_title":"","youtube_description":"",
"sources":["G. Jäschke, çev. A. Ülker, Tarih Okulu IV (2009) s.119-126","TBMM, 1921 Teşkîlât-ı Esâsîye Kanunu: Belgeler (2021)","Teşkilât-ı Esasiye Kanunu (1921) m.3; 364 sayılı Kanun (29.10.1923)","A. T. Özcan, Türkiyat Mecmuası 22 (2012)","TDV İslâm Ansiklopedisi, Türk ve Türkiye maddeleri","Sevr Antlaşması metni (Carnegie 1924)"],
"acilis":"Türkiye adını\nbiz mi koyduk?",
"dis_ses":{"file":"assets/ses/158_turkiye_adi.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/158_turkiye_adi.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:44], '|', s['caption'][:90])
