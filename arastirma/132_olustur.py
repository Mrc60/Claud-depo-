import json
exec(open('arastirma/132_k.py').read())
w=json.load(open('/tmp/w132.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("Maliyevekili","Maliye Vekili"),("71 Kabul 71 Ret","71 kabul, 71 ret."),("tek eline","tekeline"),("ilk meclis","ilk Meclis"),("Meclis'in","Meclis'in"),("1924'te meclis","1924'te Meclis"),("Sizce meclisin","Sizce Meclis'in"),("kağıtta","kâğıtta")]
D=101.96
S=[(0,'mec'),(5.6,'ny'),(10.2,'ali'),(14.75,'fer'),(20.3,'pol'),(25.9,'sec'),(31.4,'ic'),(37.5,'kar'),(43.9,'abd'),(52.1,'caf'),(57.9,'ord'),(64.0,'gal'),(71.0,'km1'),(78.0,'kal'),(83.0,'kgi'),(88.6,'kbi'),(94.5,'km2')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":132,"slug":"icki","title":"Birinci Meclisin içki yasağı (1920-1924)","youtube_title":"","youtube_description":"",
"sources":["TBMM 22 ve 790 sayılı kanunlar","Karahanoğulları 2007","Üçüncü 2012","Çelebi 2023","Onat 2020","Türkiye Klinikleri","CTAD 2019"],"acilis":"İlk Meclis içkiyi\ntek oyla yasakladı",
"dis_ses":{"file":"assets/ses/132_icki.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/132_icki.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
