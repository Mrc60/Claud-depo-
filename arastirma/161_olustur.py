import json
exec(open('arastirma/161_k.py').read())
w=json.load(open('arastirma/161_words.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("1933 Mektupta","1933... Mektupta"),("Peki Türkiye","Peki, Türkiye"),("hayır denmişti.","hayır denmişti..."),("Nazi Almanya'sında","Nazi Almanyası'nda")]
D=90.83
S=[(0.00,'e33'),(4.60,'egr'),(9.84,'ile'),(15.00,'kyk'),(19.90,'ebe'),(24.84,'ank'),(29.60,'ipo'),(36.62,'ny'),(42.50,'kyo'),(47.00,'aiu'),(54.24,'rus'),(60.84,'aue'),(66.24,'imo'),(71.00,'bey'),(76.00,'kam'),(81.20,'res'),(86.00,'onu')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":161,"slug":"einstein","title":"Einstein'ın mektubu","youtube_title":"","youtube_description":"",
"sources":["Cumhuriyet Arşivi, BCA 030.10.116.810.3 (Einstein mektubu, 17.9.1933; İnönü cevabı, 14.11.1933)","A. Reisman, Jewish Magazine (2010) ve History News Network (2006)","Yad Vashem belge kaydı 13866458","JTA Daily Bulletin, 14 Kasım 1933","Physics Today, The unlikely haven for 1930s German scientists","R. N. Bali aktarımı (Evrim Ağacı)"],
"acilis":"EINSTEIN'IN MEKTUBU\nREDDEDİLDİ",
"alinti":[{"t0":20.1,"metin":"Bir yıl ücret almadan çalışmaya hazırız.","etiket":"Einstein'ın mektubundan, 1933"},{"t0":31.7,"metin":"Kanunlarımızla bağdaştırma imkânı görmüyorum.","etiket":"İnönü'nün cevabından, 14 Kasım 1933"}],
"dis_ses":{"file":"assets/ses/161_einstein.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/161_einstein.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:44], '|', s['caption'][:90])
