import json
exec(open('arastirma/164_k.py').read())
w=json.load(open('arastirma/164_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("Hükümeti,","hükümeti,"),("4500","4.500"),("meclise","Meclis'e"),("anayasaya","Anayasa'ya"),("resmi ","resmî "),("başvuruysa","başvuru ise"),("2 .147","2.147"),("askerimizse","askerimiz ise"),("Tugay'ı Kore","tugayı Kore"),("Tugay'ını","tugayını"),("Türk Tugay'ı","Türk Tugayı")]
D=119.8
S=[(0.00,'bay'),(5.50,'tg'),(10.70,'f96'),(16.10,'f102'),(22.40,'f77'),(27.90,'f83'),(33.50,'f78'),(38.50,'f62'),(44.90,'f73'),(49.60,'f68'),(55.70,'f89'),(61.60,'f71'),(66.90,'nob'),(72.30,'r1'),(77.70,'r2'),(83.30,'f80'),(88.00,'f66'),(93.10,'mez'),(100.90,'mil'),(107.00,'wal'),(112.20,'f110')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"surum":2,"episode":164,"slug":"kore","title":"Türkiye Kore'ye neden asker gönderdi?","youtube_title":"","youtube_description":"",
"sources":["TBMM Tutanak Dergisi, 11.12.1950","Gül 2014, Belgi","Tekinsoy 2024, Edebiyat ve Beşerî Bilimler Dergisi","Erkmen 2020, KSÜSBD","İşler 2015, Erciyes İletişim","Güney Kore Gaziler Bakanlığı","BM Komutanlığı"],
"acilis":"KORE'YE ASKER\nNATO İÇİN Mİ?",
"dis_ses":{"file":"assets/ses/164_kore.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/164_kore.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'][:85])
