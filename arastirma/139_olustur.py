import json
exec(open('arastirma/139_k.py').read())
w=json.load(open('../w139.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("Kalebent","kalebent"),("Veliaht","veliaht"),("Padişah","padişah"),("Midilla Adası","Midilli Adası"),("Midilla","Midilli"),("Sakız da","Sakız'da"),("Zatürre","zatürre"),("Bolair","Bolayır"),("Murad Efendi ile yani tahtın varisi ile","Murad Efendi ile, yani tahtın varisi ile"),("Rodosa","Rodos'a"),("yaşasın vatan","\"Yaşasın vatan!\""),("affedildi ama","affedildi. Ama"),("Tiyatrosunda","Tiyatrosu'nda")]
D=98.1
S=[(0,'nk'),(5.7,'ga'),(11.0,'n2'),(16.6,'ty'),(21.6,'n6'),(26.4,'am'),(31.0,'az'),(37.8,'t1'),(43.6,'t3'),(48.7,'mu'),(55.7,'as'),(62.8,'mi'),(68.9,'ro'),(73.6,'sa'),(78.3,'bo'),(84.2,'n1'),(90.9,'t2')]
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
    p,bs,kay,lis,gor,_,_,on,hz,oy=K[f]
    cap=' '.join(EK[i] for i in ids)
    for a,b in CAPFIX: cap=cap.replace(a,b)
    hiz=hz
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,
      "image":{"local":B+p,"fit":"doldur","hiz":hiz,"kirp":kirp(f),**({"odak_y":oy} if oy is not None else {}),"baslik":bs,"kaynak":kay,"lisans":lis,**({"onay":on} if on else {})}})
    kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":139,"slug":"namik_kemal","title":"Namık Kemal'in sürgünü","youtube_title":"","youtube_description":"",
"sources":["Akün, Nâmık Kemal, TDV İslâm Ansiklopedisi 32 (2006)","Aydoğan, Namık Kemal'in Magosa Sürgünlüğü, ÇÜ SBE Dergisi 12 (2003)","Ülgen, Namık Kemal, Atatürk Ansiklopedisi (2021)"],"acilis":"Oyuna ceza yok\nyazara sürgün",
"dis_ses":{"file":"assets/ses/139_namik_kemal.mp3","kesimler":kes},"surum":1,"segments":segs}
json.dump(ep,open('episodes/139_namik_kemal.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
