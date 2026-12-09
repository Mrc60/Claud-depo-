import json
exec(open('arastirma/157_k.py').read())
w=json.load(open('arastirma/157_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("Hikaye","Hikâye"),("hikaye","hikâye"),("Televizyona olmayan","Televizyonu olmayan"),("bandrolu","bandrolü"),("10 .000","10.000"),("100 .000","100.000"),("%3 .5","yüzde 3,5"),("%2'ye","yüzde 2'ye"),("TRT 'ye","TRT'ye"),("TRT 'nin","TRT'nin"),("1984'den","1984'ten"),("Peki bu","Peki, bu"),("Peki asıl","Peki, asıl"),("mecliste","Mecliste")]
D=103.44
S=[(0.00,'eh'),(7.06,'ao'),(13.38,'t3'),(18.38,'t6'),(22.98,'ri'),(29.46,'oz'),(37.16,'rg'),(41.80,'bh'),(48.40,'mb'),(53.00,'mi'),(57.70,'oc'),(62.78,'f17'),(70.66,'tm'),(78.88,'f21'),(84.10,'tr'),(90.56,'t10'),(97.24,'cu')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":157,"slug":"trt_payi","title":"Elektrik faturasındaki TRT payı (1984-2021)","youtube_title":"","youtube_description":"",
"sources":["3093 sayılı TRT Gelirleri Kanunu, RG 15.12.1984/18606","2954 sayılı TRT Kanunu (1983) md.40, 63","TBMM Tutanak Dergisi 17. Dönem c.8 B.33, 4.12.1984 ve Sıra Sayısı 222 gerekçe","Cumhuriyet, 4.1.1984, s.6","5784 sayılı Kanun md.11 (2008); 7033 sayılı Kanun md.27 (RG 1.7.2017)","7346 sayılı Kanun (RG 25.12.2021/31700)","Hazine ve Maliye Bakanlığı, 2020 Kamu İşletmeleri Raporu","B. F. Doğan, İnönü Ü. Hukuk Fak. Derg. 4(1) 2013"],
"acilis":"Televizyon yoktu\nAma TRT parası vardı",
"dis_ses":{"file":"assets/ses/157_trt_payi.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/157_trt_payi.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:44], '|', s['caption'][:90])
