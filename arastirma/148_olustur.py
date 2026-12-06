import json
exec(open('arastirma/148_k.py').read())
w=json.load(open('../w148.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("Şehzade başında","Şehzadebaşı'nda"),("kağıt","kâğıt"),("oy birliğiyle","oybirliğiyle"),("meclis","Meclis"),("sabahı.","sabahı..."),("başlıyor.","başlıyor..."),("soralım.","soralım:"),("1920'de","1920'de")]
D=115.88
S=[(0,'kh'),(5.0,'m1'),(9.6,'el'),(14.2,'s1'),(19.0,'by'),(24.8,'m2'),(30.7,'rs'),(36.0,'s2'),(41.0,'kv'),(46.8,'bn'),(51.5,'zb'),(59.2,'vh2'),(63.9,'i9'),(70.8,'mk'),(81.7,'tp'),(86.8,'g1'),(91.5,'pv'),(96.0,'g3'),(100.7,'g2'),(107.2,'ist')]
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
    hiz=hz
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,
      "image":{"local":B+p,"fit":"doldur","hiz":hiz,"kirp":kirp(f),**({"odak_y":oy} if oy is not None else {}),"baslik":bs,"kaynak":kay,"lisans":lis,**({"onay":on} if on else {}),**({"yaklas":yk} if yk else {})}})
    kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":148,"slug":"meclis_baskini","title":"İstanbul Meclisi basıldı","youtube_title":"","youtube_description":"",
"sources":["Meclis-i Mebusan Zabıt Ceridesi, 18 Mart 1336","Saylan 2014, Öneri","Sürmeli 2010, Atatürk Yolu","Erdem 2021, Fırat SBD","Sönmez, Dumlupınar SBD","Bal 2022, TDA","Gürkan 2015"],"acilis":"Meclis basıldı\nmilletvekili götürüldü",
"dis_ses":{"file":"assets/ses/148_meclis_baskini.mp3","kesimler":kes},"surum":2,"segments":segs}
json.dump(ep,open('episodes/148_meclis_baskini.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
