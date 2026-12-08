import json
exec(open('arastirma/152_k.py').read())
w=json.load(open('arastirma/152_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("Hikaye","Hikâye"),("hala","hâlâ"),("Peki bir","Peki, bir"),("Peki Türkiye","Peki, Türkiye"),("Peki asıl","Peki, asıl"),("evlenebilir ama","evlenebilir. Ama"),("şu, İsviçre","şu… İsviçre"),("Kadın sonunda","Kadın, sonunda")]
D=118.20
S=[(0.00,'dg'),(7.44,'k1'),(16.74,'tkm'),(27.38,'a45'),(36.71,'tmk'),(47.49,'k2'),(58.87,'b1'),(63.56,'ms'),(68.36,'ab'),(73.05,'as'),(78.41,'an'),(82.96,'aym'),(92.17,'b2'),(98.52,'kb'),(107.34,'is2')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":152,"slug":"bekleme","title":"Kadına 300 gün evlenme yasağı","youtube_title":"","youtube_description":"",
"sources":["743 sayılı Türk Kanunu Medenisi m.95 (TBMM)","4721 sayılı TMK m.132 ve m.154 (mevzuat.gov.tr)","AYM E.2024/233 K.2025/181 (RG 31.12.2025-33124)","AİHM Nurcan Bayraktar/Türkiye, 27094/20, 27.6.2023","Gayretli Aydın, TBB Dergisi 136 (2018)","Özkan Duvan, İstanbul Hukuk Mecmuası 83(2) (2025)"],
"acilis":"Erkek hemen evlenir\nKadın 300 gün bekler",
"dis_ses":{"file":"assets/ses/152_bekleme.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/152_bekleme.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:44], '|', s['caption'][:90])
