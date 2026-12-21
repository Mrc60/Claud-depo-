# #182 bölüm JSON'u (Hesap 3, 21.12.2026). Kelime zamanları: arastirma/182_words.json (transkript dalı)
import json
w=json.load(open('arastirma/182_words.json'))
EK=[x[2] for x in w]
for i in range(1,len(EK)):
    if EK[i].startswith("'") and not EK[i].startswith("''"):
        j=i-1
        while not EK[j]: j-=1
        EK[j]=EK[j]+EK[i]; EK[i]=""
for i in range(len(EK)-1):
    if EK[i]=="Büyük" and EK[i+1]=="Elçisi": EK[i]="Büyükelçisi"; EK[i+1]=""
CAPFIX=[("''Yeni",'"Yeni'),("alır''",'alır"'),("Türkiye'de o","Türkiye de o"),("askeri","askerî"),("harekat","harekât"),("Gazetesi'nden","gazetesinden"),("Johnson'ın","Johnson'ın")]
D=91.01
B="assets/belgeler/"
PD="Kamu malı"
K={
 'i2':("105_inonu2.jpg","İsmet İnönü, 1940'lar · kamu malı","Kamu malı","İsmet İnönü portresi (siyah-beyaz)",None,{"tekrar":"TEK1 21.12 19:41 'Onay' (karar 1a: eski görsellerin hepsi)"}),
 'lbj':("182_lbj_beyazsaray_1964_sb.jpg","ABD Başkanı Lyndon B. Johnson, resmî portre 1964 · Beyaz Saray, kamu malı",PD,"Lyndon Johnson portresi, 1964",None,None),
 'ip':("182_inonu_1964_paris_sb.jpg","İsmet İnönü, 1964 · Fritz Cohen, kamu malı",PD,"İsmet İnönü yakın portre, 1964",None,None),
 'ik':("096_inonu.jpg","İsmet İnönü kürsüde, CHP kurultayı · kamu malı",PD,"İnönü kürsüde konuşuyor",[0.25,0,0.75,1],{"tekrar":"TEK1 21.12 19:41 'Onay' (karar 1a: eski görsellerin hepsi)"}),
 'bmk':("182_bm_fin_kibris_1964.jpg","Kıbrıs'ta BM Barış Gücü Finli askerler, 1964 · Pentti Koskinen, CC BY 4.0","CC BY 4.0","Kıbrıs'ta sıra hâlinde BM askerleri, 1964",None,None),
 'ie':("182_inonu_eshkol_1964_sb.jpg","Başbakan İsmet İnönü, 1964 · Fritz Cohen, kamu malı",PD,"İnönü ayakta (kırpım, sağdaki beyaz saçlı)",[0.45,0.12,1.0,0.78],None),
 'tel':("182_lbj_telefon_1964.jpg","Lyndon B. Johnson telefonda, Ocak 1964 · Yoichi Okamoto, kamu malı",PD,"Johnson masasında telefonla konuşuyor",None,None),
 're':("182_rusk_eshkol_1964_sb.jpg","ABD Dışişleri Bakanı Dean Rusk, 1964 · Moshe Pridan, kamu malı",PD,"Dean Rusk koltukta (kırpım, sağdaki)",[0.58,0,1.0,1.0],None),
 'nb':("182_nato_bakanlar_lahey_1964.jpg","NATO dışişleri bakanları toplantısı, Lahey, Mayıs 1964 · Harry Pot/Anefo, CC0","CC0","NATO bakanları toplu fotoğraf, 1964",None,None),
 'rn':("182_rusk_nato_lahey_1964.jpg","Dean Rusk, NATO toplantısı, Lahey, Mayıs 1964 · Harry Pot/Anefo, CC0","CC0","Rusk toplantı masasının yanında",None,None),
 'ball':("182_ball_eshkol_1964_sb.jpg","ABD Dışişleri Bakan Yardımcısı George Ball, 1964 · Moshe Pridan, kamu malı",PD,"George Ball ayakta (kırpım, soldaki uzun boylu)",[0.0,0.0,0.55,0.72],None),
 'eb':("182_erkin_nato_lahey_1964b.jpg","Dışişleri Bakanı Feridun Cemal Erkin (sağda), NATO Lahey, Mayıs 1964 · Harry Pot/Anefo, CC0","CC0","Gözlüklü Erkin gülümsüyor (sağ taraf)",[0.35,0,1.0,1.0],None),
 'fk':("080_kucuk.jpg","Kıbrıs Türk lideri Dr. Fazıl Küçük · Ludwig Wegmann, Bundesarchiv, CC BY-SA 3.0 de","CC BY-SA 3.0 de","Fazıl Küçük ve heyet bir tablonun önünde",None,{"tekrar":"TEK1 21.12 19:41 'Onay' (karar 1a: eski görsellerin hepsi)"}),
 'ov':("182_lbj_oval_1966.jpg","Johnson Oval Ofis'te, 1966 · Yoichi Okamoto, kamu malı",PD,"Johnson Oval Ofis'te koltukta (sağ taraf)",[0.45,0,1.0,1.0],None),
 'ea':("182_erkin_nato_lahey_1964a.jpg","Feridun Cemal Erkin (ortada), NATO Lahey, Mayıs 1964 · Harry Pot/Anefo, CC0","CC0","Erkin el sıkışıyor",None,None),
 'bmh':("182_bm_fin_helsinki_1964.jpg","Kıbrıs'a giden BM Finli askerler, Helsinki, 1964 · Pentti Koskinen, CC BY 4.0","CC BY 4.0","BM askerleri ve teçhizat çantaları, 1964",None,None),
 'hr':("182_unficyp_harita_1964.jpg","Kıbrıs, BM Barış Gücü yerleşim haritası, 30 Nisan 1964 · Birleşmiş Milletler, CC BY-SA 4.0","CC BY-SA 4.0","Kıbrıs adası haritası, BM birlikleri (Nisan 1964)",[0.3,0.05,0.8,0.75],None),
 'mk':("182_makarios_1962.jpg","Kıbrıs Cumhurbaşkanı Makarios, Roma, 1962 · kamu malı",PD,"Makarios cübbesiyle salonda",None,None),
}
S=[(0.0,'i2'),(5.5,'lbj'),(12.35,'ie'),(17.1,'bmk'),(21.9,'hr'),(26.5,'ik'),(31.6,'tel'),(37.5,'re'),(42.3,'nb'),(47.6,'rn'),(53.6,'ball'),(58.55,'eb'),(64.8,'fk'),(69.95,'ov'),(75.3,'ea'),(80.5,'bmh'),(85.9,'mk')]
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
    p,bs,lis,gor,kr,on=K[f]
    cap=' '.join(EK[i] for i in ids)
    for a,b in CAPFIX: cap=cap.replace(a,b)
    img={"local":B+p,"fit":"doldur","hiz":1.0,"kirp":kr or [0,0,1,1],"baslik":bs,"kaynak":bs,"lisans":lis}
    if on: img["onay"]=on
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,"image":img})
    kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"surum":1,"episode":182,"slug":"johnson_mektubu","title":"Johnson Mektubu","youtube_title":"","youtube_description":"",
"sources":["FRUS 1964-68 c.XVI belge 53-55","Ball 1982, The Past Has Another Pattern","Raymond Hare söyleşisi, ADST 1987","Alptekin ve Özer 2020, Akdeniz İletişim","Şahin 2017, İnsan ve Toplum Bilimleri Araştırmaları Dergisi"],
"acilis":"O SÖZ MEKTUBA\nCEVAP MIYDI?",
"dis_ses":{"file":"assets/ses/182_johnson_mektubu.mp3","kesimler":kes},"segments":segs}
json.dump(ep,open('episodes/182_johnson_mektubu.json','w'),ensure_ascii=False,indent=1)
for s,k in zip(segs,kes): print(k[0], round(k[0][1]-k[0][0],1), s['image']['local'][16:44], '|', s['caption'])
