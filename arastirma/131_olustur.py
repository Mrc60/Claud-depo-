import json
exec(open('arastirma/131_k.py').read())
w=json.load(open('/tmp/w131.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("iki -sıfır","2-0"),("9 -2","9-2"),("Galatasaray -Beşiktaş","Galatasaray-Beşiktaş"),("Taksim stadında","Taksim Stadı'nda"),("Taksim topçu kışlasının","Taksim Topçu Kışlası'nın"),("Edip,","Edip"),("Beşiktaş, finali","Beşiktaş finali")]
D=95.56
S=[(0,'b24a'),(5.18,'gsfb'),(10.64,'har'),(15.82,'b20s5'),(20.38,'gs25'),(26.04,'b24c'),(30.84,'kb'),(36.36,'k2'),(41.06,'ref'),(46.80,'b24b'),(52.06,'kupa'),(58.10,'b20s'),(62.70,'leb'),(67.24,'gun'),(73.72,'kis'),(78.46,'mey'),(84.14,'sla')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":131,"slug":"derbi","title":"İlk Galatasaray-Beşiktaş maçı (1924)","youtube_title":"","youtube_description":"",
"sources":["RSSSF","Kocatürk 2025","Afyoncu 2024"],"acilis":"İlk derbi\nbir finaldi",
"dis_ses":{"file":"assets/ses/131_derbi.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/131_derbi.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
