import json
exec(open('arastirma/150_k.py').read())
w=json.load(open('arastirma/150_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("Kanunu 'na","Kanunu'na"),("Kanunu'na göre zina","Kanunu'na göre, zina"),("Pütürge'deki","Pütürge'deki"),("Şabanözü 'ndeki","Şabanözü'ndeki"),("Mahkemesi 'ne","Mahkemesi'ne"),("Mart 'ında","Mart'ında"),("oy birliğiyle","oybirliğiyle"),("meclise","Meclis'e"),("hikaye","hikâye"),("Türk ceza kanunu","Türk Ceza Kanunu"),("medeni kanuna","Medeni Kanun'a"),("Gerekçe kanun","Gerekçe: Kanun"),("Aynı suç.","Aynı suç…"),("süre doldu.","süre doldu…"),("Anayasa Mahkemesi 1968","Anayasa Mahkemesi, 1968"),("Anayasa Mahkemesi erkeğe","Anayasa Mahkemesi, erkeğe"),("ceza kanununda","ceza kanununda"),("Bugünse","Bugün ise")]
D=118.6
S=[(0,'ms'),(5.5,'tk'),(11.06,'hm'),(21.94,'m1'),(27.94,'pu'),(33.28,'m2'),(38.1,'sb'),(43.66,'ay'),(49.16,'t2'),(56.62,'uk'),(61.9,'trb'),(66.88,'mt'),(71.9,'ah'),(78.9,'rg'),(85.5,'t1'),(91.34,'tbb'),(96.7,'ap'),(101.56,'bd'),(106.42,'brr')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":150,"slug":"zina","title":"Zina suçu: kadına ayrı, erkeğe ayrı kural","youtube_title":"","youtube_description":"",
"sources":["765 sayılı TCK m.440-441 (mevzuat.gov.tr)","AYM E.1968/13 K.1968/56 (RG 8.7.1969)","AYM E.1996/15 K.1996/34 (RG 27.12.1996)","AYM E.1998/3 K.1998/28 (RG 13.3.1999)","TBMM Tutanak Dergisi 7.1.1998","4721 sayılı TMK m.161"],"acilis":"Aynı suç…\nİki ayrı kural",
"dis_ses":{"file":"assets/ses/150_zina.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/150_zina.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:42], '|', s['caption'])
