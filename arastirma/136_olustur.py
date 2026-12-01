import json
exec(open('arastirma/136_k.py').read())
w=json.load(open('../w136.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("cavide","camide"),("imam,","İmam,"),("sütçü İmam","Sütçü İmam"),("sütçü imam","Sütçü İmam"),("Halk ona Sütçü İmam diyordu","Halk ona \"Sütçü İmam\" diyordu"),("milli mücadelede","Millî Mücadele'de"),("hamamından","Hamamı'ndan"),("cuma","Cuma"),("22 gün","Yirmi iki gün")]
D=89.98
S=[(0,'pan'),(5.7,'grv'),(11.3,'lam'),(16.8,'sub'),(21.4,'kad'),(26.0,'kol'),(30.9,'kil'),(35.9,'siv'),(41.8,'hey'),(47.1,'mil'),(53.0,'kuv'),(60.2,'abd'),(70.3,'tur'),(82.0,'ulu')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":136,"slug":"sutcu_imam","title":"Sütçü İmam: ilk kurşun ve kutlama topu","youtube_title":"","youtube_description":"",
"sources":["Eyicil 2020 (KSÜSBD 17)","Özbey 2020 (KSÜSBD 17)","Kuzgun 2020 (KSÜSBD 17)","Şavkılı 2017 (Atatürk Yolu 61)","Atatürk Ansiklopedisi, Sütçü İmam","TDV İslâm Ansiklopedisi, Kahramanmaraş"],"acilis":"İlk kurşunu sıktı\nSonu topla geldi",
"dis_ses":{"file":"assets/ses/136_sutcu_imam.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/136_sutcu_imam.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
