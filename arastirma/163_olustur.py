import json
exec(open('arastirma/163_k.py').read())
w=json.load(open('arastirma/163_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("Mehmet Paşa","Mehmed Paşa"),("Zigetvar kalesini","Zigetvar Kalesi'ni"),("konusundaysa,","konusunda ise"),("çözünemeyen","çözülemeyen"),("42 gün","kırk iki gün"),("48 gün","kırk sekiz gün")]
D=103.08
S=[(0.00,'lev'),(4.70,'kd'),(9.60,'kb'),(15.00,'kB'),(20.80,'sy'),(26.00,'ko'),(31.50,'nb'),(36.10,'sp'),(41.30,'kA'),(46.80,'or'),(54.40,'hn'),(60.80,'pl'),(67.50,'k17'),(73.00,'kh'),(78.00,'kk'),(85.90,'ka'),(90.80,'zg'),(95.50,'ki')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":163,"slug":"kanuni","title":"Kanuni'nin kalbi","youtube_title":"","youtube_description":"",
"sources":["Feridun Ahmed Bey, Nüzhet-i Esrâr (haz. Arslantürk-Börekçi 2012)","Selânikî, Tarih (haz. İpşirli)","TDV İslâm Ansiklopedisi, Sigetvar","Fodor-Pap 2018, Acta Orientalia","Peker vd. 2019, Akdeniz Sanat","Pécs Üniversitesi 2015"],
"acilis":"KANUNİ'NİN KALBİ\nBULUNAMADI",
"dis_ses":{"file":"assets/ses/163_kanuni.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/163_kanuni.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'][:85])
