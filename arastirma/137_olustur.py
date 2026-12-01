import json
exec(open('arastirma/137_k.py').read())
w=json.load(open('../w137.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("evlenmiyordu","evleniyordu"),("nikahta","nikâhta"),("17 değil 18 yaşında","\"17 değil, 18 yaşında\""),("Hakim","Hâkim"),("hakim","hâkim"),("evlenebilecek derdi","evlenebileceklerdi"),("meclise","Meclis'e"),("mecliste","Meclis'te"),("Milletvekili","milletvekili"),("15 'e","15'e"),("içinse","için ise")]
D=105.56
S=[(0,'kcc'),(6.3,'kk'),(13.4,'m26'),(18.6,'k26'),(24.4,'koy'),(29.0,'bk'),(33.8,'gh'),(38.3,'ger'),(44.0,'m28'),(48.8,'sar'),(53.9,'k38'),(59.5,'g2'),(64.6,'tut'),(71.4,'kiz'),(76.4,'sal'),(81.6,'men'),(87.5,'ga'),(94.7,'hal')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":137,"slug":"evlilik_yasi","title":"Evlenmek için yaş büyütmek: 1938 evlenme yaşı","youtube_title":"","youtube_description":"",
"sources":["743 sayılı Türk Kanunu Medenisi m.88 (1926)","3453 sayılı Kanun (RG 28.6.1938)","TBMM S. Sayısı 260 (1938)","TBMM Zabıt Ceridesi D.5 C.26 (15.6.1938)","Akıntürk 1972 (AÜHFD)","Vardar Hamamcıoğlu 2021 (İnÜHFD)","4721 sayılı TMK m.124"],"acilis":"Evlenmek için\nyaşını büyüttü",
"dis_ses":{"file":"assets/ses/137_evlilik_yasi.mp3","kesimler":kes},"surum":1,"segments":segs}
[sg['image'].__setitem__('odak_y',0.05) for sg in segs if 'kiz1935' in sg['image']['local']]
json.dump(ep,open('episodes/137_evlilik_yasi.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
