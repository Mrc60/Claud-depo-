import json
exec(open('arastirma/133_k.py').read())
w=json.load(open('../w133.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("150 kişi, tam 14 yıl","Yüz elli kişi, tam on dört yıl"),("Türkiye 'yi","Türkiye'yi"),("Lozan 'la","Lozan'la"),("Türkiye 'ye","Türkiye'ye"),("bu haftan","bu aftan"),("Milli mücadeleye","Millî Mücadele'ye"),("Gizli Oturum'da","gizli oturumda"),("Ankara 'ya","Ankara'ya"),("Şeyhülislam 'lardan","şeyhülislamlardan"),("Vahdettin 'in","Vahdettin'in"),("Sevran'tlaşmasını","Sevr Antlaşması'nı"),("İstanbul hükümetinin","İstanbul hükûmetinin")]
D=116.27
S=[(0,'rih'),(5.0,'ati'),(10.6,'hal'),(15.2,'ing'),(20.0,'loz'),(28.2,'pas'),(36.7,'mec'),(43.7,'ter'),(51.0,'sal'),(57.2,'eth'),(61.7,'sab'),(66.2,'sev'),(71.0,'ayd'),(75.5,'kal'),(80.6,'pa2'),(85.2,'ank'),(91.0,'mc2'),(98.0,'ref'),(103.0,'bey'),(108.6,'hs2')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":133,"slug":"yuzellilikler","title":"Yüzellilikler: Lozan affının dışında kalan 150 kişi (1924-1938)","youtube_title":"","youtube_description":"",
"sources":["Lozan Genel Af Protokolü","TBMM Gizli Celse Zabıtları 16.04.1924","3527 sayılı Af Kanunu","Gülmez-Aslan 2024","Sınmaz-Sönmez 2004","Güneş","Halıcı 2022","Dikici","Boyar-Fleet 2023","Atay vd. 2019","Tonga 2023"],"acilis":"150 kişi\n14 yıl giremedi",
"dis_ses":{"file":"assets/ses/133_yuzellilikler.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/133_yuzellilikler.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
