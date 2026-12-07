import json
exec(open('arastirma/149_k.py').read())
w=json.load(open('/tmp/claude-0/s/870215546705/scratchpad/w149.json'))
EK=[x[2] for x in w]
for i in range(len(EK)):
    if (EK[i].startswith("'") or EK[i].startswith("-")) and i>0: EK[i-1]=EK[i-1]+EK[i]; EK[i]=""
CAPFIX=[("Terakki Perver","Terakkiperver"),("Merkezi'ni","merkezini"),("Tanin Gazetesi","Tanin gazetesi"),("baş yazarı","başyazarı"),("Takrir-i Sükûn Kanunu'nu","Takrir-i Sükûn Kanunu'nu"),("Huzuru Sağlama Kanunu'nu","huzuru sağlama kanununu"),("istiklal mahkemelerinde","İstiklâl Mahkemelerinde"),("İstiklal Mahkemesi'nde","İstiklâl Mahkemesi'nde"),("Kazım","Kâzım"),("Kürsü'den","kürsüden"),("Haziran'da","haziranda"),("7 gazete","yedi gazete"),("1925, Nisan.","1925… Nisan…"),("duyurdu. Baskın.","duyurdu: \"Baskın.\""),("Karar, süresiz","Karar: Süresiz")]
D=99.0
S=[(0,'tv'),(4.76,'ki'),(11.94,'tn'),(17.58,'cs'),(23.84,'is'),(30.0,'kn'),(37.36,'ih'),(42.48,'kr'),(47.38,'kc'),(52.24,'ip'),(59.18,'sb'),(64.58,'cr'),(70.08,'c1'),(81.36,'ka'),(92.4,'zb')]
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
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":149,"slug":"takrir_sukun","title":"Takrir-i Sükûn ve kapatılan gazeteler","youtube_title":"","youtube_description":"",
"sources":["TBMM Zabıt Ceridesi D.II C.15, 4.3.1341","578 sayılı Takrir-i Sükûn Kanunu","Bengi, İstiklâl Mahkemelerinde Yargılanan Gazeteciler (ATAM)","Yüksel, Tanin (1922-1925)","Küçük, İstiklâl Mahkemeleri (TDV İA)"],"acilis":"Tek kelime yüzünden\nkapatılır mı?",
"dis_ses":{"file":"assets/ses/149_takrir_sukun.mp3","kesimler":kes},"surum":2,"segments":segs}
json.dump(ep,open('episodes/149_takrir_sukun.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:42], '|', s['caption'])
