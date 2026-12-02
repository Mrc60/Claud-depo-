import json
exec(open('arastirma/138_k.py').read())
w=json.load(open('../w138.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if EK[i].startswith("'") and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
MAP={}
EK=[MAP.get(x,x) for x in EK]
CAPFIX=[("10 binlerce","on binlerce"),("terlalarından","tarlalarından"),("Hükümeti","hükümeti"),("askeri","askerî"),("kaçağı kayma","kaçağa kayma"),("ABD Senatosu Türkiye","ABD Senatosu, Türkiye"),("Washington Amerika","Washington, Amerika")]
D=117.55
S=[(0,'t1'),(7.0,'p10'),(12.1,'net'),(17.3,'hin'),(22.4,'alm'),(28.4,'ovl'),(33.3,'kap'),(39.3,'e50'),(43.9,'ewa'),(54.7,'man'),(65.4,'ece'),(70.4,'rg'),(78.2,'fc'),(86.7,'t5'),(94.2,'p13'),(104.1,'t3'),(110.3,'t4')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":138,"slug":"hashas","title":"Haşhaş yasağı 1971-1974","youtube_title":"","youtube_description":"",
"sources":["Nixon, Statement/Remarks 30.6.1971","FRUS 1969-76 v.XXX d199; v.E-3 d162","GAO B-173123 (1974)","Resmî Gazete 1.7.1974/14932","Gülen 2019 (CTAD)","Başlamışlı 2021 (Asia Minor Studies)","BAKA Haşhaş Raporu; Tarla Bitkileri MAE Dergisi 2008"],"acilis":"Bağımlı yoktu\nyasak geldi",
"dis_ses":{"file":"assets/ses/138_hashas.mp3","kesimler":kes},"surum":1,"segments":segs}
[sg['image'].__setitem__('odak_y',0.1) for sg in segs if 'erim1950' in sg['image']['local'] or 'nixon_oval' in sg['image']['local']]
json.dump(ep,open('episodes/138_hashas.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:40], '|', s['caption'])
