import json
exec(open('arastirma/134_k.py').read())
w=json.load(open('../w134.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("Hikaye","Hikâye"),("Darül Fünun 'un","Darülfünun'un"),("Darül Fünun'un","Darülfünun'un"),("Üniversitesi 'nin","Üniversitesi'nin"),("resmi","resmî"),("Meclise Kanun Teklifi","Meclis'e kanun teklifi")]
D=99.95
S=[(0,'per'),(4.85,'hal'),(11.2,'kap'),(16.2,'bin'),(21.15,'huk'),(25.7,'sok'),(31.1,'cum'),(35.9,'ciw'),(40.9,'tel'),(46.0,'vag'),(50.6,'gos'),(55.4,'kam'),(60.1,'hah'),(64.8,'seh'),(69.8,'sil'),(76.3,'mec'),(87.3,'mis'),(93.5,'esk')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":134,"slug":"turkce_konus","title":"Vatandaş Türkçe konuş! Kampanyası ve 1937 Silivri cezası (1928-1937)","youtube_title":"","youtube_description":"",
"sources":["Gülbak-Kaba 2024","Özdemir 2021","Çoban 2022","Halıcı","Altuncuoğlu 2021","Son Posta 11.03.1937"],"acilis":"Başka dil konuştu\n5 lira ceza",
"dis_ses":{"file":"assets/ses/134_turkce_konus.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/134_turkce_konus.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
