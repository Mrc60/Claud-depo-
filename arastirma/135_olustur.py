import json
exec(open('arastirma/135_k.py').read())
w=json.load(open('../w135.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("Gıyabında","gıyabında"),("10. yıl marşını","Onuncu Yıl Marşı'nı"),("o sahnede olmaktan pişmanım","\"O sahnede olmaktan pişmanım\"")]
D=117.95
S=[(0,'por'),(8.1,'k_gece'),(16.1,'k_tarih'),(22.3,'graf'),(32.5,'k_catal'),(39.5,'k_mars'),(45.5,'k_terk'),(50.2,'k_bitmedi'),(55.3,'k_gazete'),(60.9,'k_dava'),(66.1,'k_paris'),(71.6,'k_ceza'),(80.1,'mz4'),(85.6,'mz3'),(91.6,'k_odul'),(97.8,'k_ozur'),(103.0,'mzt'),(110.0,'pso')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":135,"slug":"ahmet_kaya","title":"Ahmet Kaya ve 10 Şubat 1999 ödül gecesi","youtube_title":"","youtube_description":"",
"sources":["Başcı 2015 (Arel Üniv. tezi)","Hürriyet 11.03.2000","Hürriyet 17.11.2000","Hürriyet Daily News 29.10.2013","NTV 22.07.2020"],"acilis":"Ödül gecesinde\nçatal bıçaklar",
"dis_ses":{"file":"assets/ses/135_ahmet_kaya.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/135_ahmet_kaya.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
