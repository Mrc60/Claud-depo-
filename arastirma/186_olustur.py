# #186 bölüm JSON'u (Hesap 3, 22.12.2026). Kelime zamanları: arastirma/186_words.json
import json,sys
ON=sys.argv[1] if len(sys.argv)>1 else ""
w=json.load(open('arastirma/186_words.json')); D=107.07
T=[x[2] for x in w]
for i in range(len(T)-1):
    if T[i] in('Koca','Ada') and T[i+1].startswith('Tepe'): T[i]=T[i]+T[i+1].lower(); T[i+1]=''
    if T[i+1].startswith("'") and not T[i+1].startswith("''"): T[i]+=T[i+1]; T[i+1]=''
FIX={"barış":"Barış","harekatında":"Harekâtında","''Bizi":'"Bizi',"vurmayın''":'vurmayın"',"Harekatın":"Harekâtın","limanına":"Limanı'na","Kocatepe,":"Kocatepe,","Maraşal":"Mareşal","yalanladı,":"yalanladı.","ancak":"ancak","anlattı.":"anlattı:","üste":"üsse","olduydu.":"olduğuydu.","BAFTA":"Baf'ta","askeri":"askerî","verdi.":"verdi:","yoktu.":"yoktu,","Olayın":"olayın","muydu,":"muydu,"}
C=[FIX.get(x,x) for x in T]
for i,x in enumerate(C):
    if x=='ancak' and C[i-1]=='yalanladı.': C[i]='Ancak'
B="assets/belgeler/186_"
R="renkli"
S=[(0,'harwood_1961.jpg',[.109,0,.791,1],"USS Harwood (sonradan TCG Kocatepe), 1961 · ABD Donanması, kamu malı","Kocatepe'nin önden görünüşü",0),
(7.3,'muze_maket.jpg',[.302,0,.538,1],"TCG Kocatepe maketi, Mersin Deniz Müzesi (günümüz) · Cobija, CC0","Türk bayraklı Kocatepe maketi",R),
(13.9,'!assets/belgeler/080_uydu1974b_916.jpg',[0,0,1,1],"Kıbrıs açıklarında gemiler, 20 Temmuz 1974, ABD uydu görüntüsü · kamu malı","Kıyı ve açıktaki gemiler, uydudan","tekrar"),
(19.3,'forrest_1965.jpg',[.442,0,.758,1],"USS Forrest Royal (sonradan TCG Adatepe), yaklaşık 1965 · ABD Donanması, kamu malı","Adatepe denizde",0),
(25.4,'sisco_1970.jpg',[0,.03,.5,.625],"ABD temsilcisi Joseph Sisco, 1970 · Fritz Cohen, kamu malı","Joseph Sisco portresi (yanındaki kişi kırpıldı)",0),
(30.3,'harwood_1960.jpg',[.351,0,.749,.99],"USS Harwood (sonradan TCG Kocatepe), 1960 · ABD Donanması, kamu malı","Kocatepe boş denizde",0),
(34.85,'f100_2020.jpg',[.432,0,.807,1],"Türk F-100 uçağı, müze (günümüz) · Anna Zvereva, CC BY-SA 2.0","Türk F-100 savaş uçağı",R),
(42.0,'harwood_1965.jpg',[.208,0,.632,1],"USS Harwood (sonradan TCG Kocatepe), 1965 · ABD Donanması, kamu malı","Kocatepe denizde, antenleri görünüyor",0),
(49.3,'f104_1991.jpg',[.275,0,.672,.965],"Türk F-104 uçağı, 1991 · Dick Gilbert, CC BY 2.0","Türk bayraklı F-104 kuyruğu",R),
(55.3,'forrest_1967_sb.jpg',[.179,0,.581,1],"USS Forrest Royal (sonradan TCG Adatepe), 1967 · Charles Dehnert, kamu malı","Adatepe önden",0),
(61.2,'adatepe_seref_defteri.jpg',[.738,.17,1,.52],"Adatepe'ye isabet eden şarapnel parçası, İstanbul Deniz Müzesi (günümüz) · Furkan Akkurt, CC BY-SA 4.0","Şarapnel parçası",R),
(67.9,'roan_1967.jpg',[.222,0,.678,1],"USS Charles H. Roan (sonradan TCG Mareşal Fevzi Çakmak), 1967 · W.F. Bradshaw, kamu malı","Mareşal Çakmak gemisi",0),
(74.4,'harwood_1945.jpg',[.33,.2,.6675,1],"USS Harwood (sonradan TCG Kocatepe), 1945 · ABD Donanması, kamu malı","Kocatepe, koyu gövdeli",0),
(78.9,'andromeda.jpg',[.303,0,.737,1],"Kurtarmada yer alan HMS Andromeda, 1990 · ABD Donanması, kamu malı","İngiliz gemisi Andromeda",R),
(83.9,'!assets/belgeler/080_uydu1974.jpg',[.34,0,.76,1],"Girne kıyısında Türk gemileri, 20 Temmuz 1974, ABD uydu görüntüsü · kamu malı","Kıyıda gemiler, uydudan","tekrar"),
(89.1,'tbmm_1977_s146.jpg',[0,0,1,1],"Millet Meclisi Tutanağı, 18 Ocak 1977, s.146 · TBMM","Kocatepe soruşturması tutanağı",0),
(96.6,'harwood_6272.jpg',[.34,0,.76,1],"USS Harwood (sonradan TCG Kocatepe), 1962-72 · ABD Donanması, kamu malı","Kocatepe açık denizde",0),
(102.55,'anit_mersin.jpg',[.309,0,.731,1],"Kıbrıs Barış Harekâtı Anıtı, Mersin (günümüz) · Cobija, CC BY-SA 3.0","Barış Harekâtı anıtı",R)]
segs=[];kes=[]
for j,(bas,f,kr,bs,gor,o) in enumerate(S):
    bit=S[j+1][0] if j+1<len(S) else D
    ids=[i for i,x in enumerate(w) if bas-.05<=x[0]<bit-.05 and C[i]]
    bol=[];k=0
    while k<len(ids):
        m=min(4,len(ids)-k)
        if len(ids)-k-m==1:m+=1
        bol.append({"start":round(w[ids[k]][0] if k else bas,2),"end":round(w[ids[k+m]][0] if k+m<len(ids) else min(bit,w[ids[-1]][1]+.6),2),"n":m});k+=m
    cap=' '.join(C[i] for i in ids)
    img={"local":f[1:] if f[0]=='!' else B+f,"fit":"doldur","hiz":1.0,"kirp":kr,"baslik":bs,"kaynak":bs,"lisans":bs.split('· ')[1].split(', ')[-1]}
    if 'tbmm' in f: img["yaklas"]={"hedef":[.72,.82],"son":.45};img["hiz"]=.5;img["lisans"]="Kamu malı (resmî belge)"
    if o and ON: img["onay"]={o:ON}
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,"image":img});kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"surum":2,"episode":186,"slug":"kocatepe","title":"Kocatepe","youtube_title":"","youtube_description":"","sources":["Millet Meclisi Tutanak Dergisi 18.1.1977 s.146-147","Şahin ve Korkmaz 2023, Yazıt","Sarı 2025, Bellek","Milliyet 21.7.2020","JTA 24.7.1974"],"acilis":"BİZİ\nVURMAYIN","dis_ses":{"file":"assets/ses/186_kocatepe.mp3","kesimler":kes},"segments":segs}
NOT={2:"(günümüz)",7:"(günümüz)",9:"(1991)",11:"Adatepe'ye isabet eden şarapnel (günümüz)",14:"HMS Andromeda (1990)",18:"(günümüz)"}
ep["notlar"]=[{"t0":kes[n-1][0][0]+.15,"t1":kes[n-1][0][1]-.1,"metin":m} for n,m in NOT.items()]
out=sys.argv[2] if len(sys.argv)>2 else '/tmp/186_kocatepe.json'
json.dump(ep,open(out,'w'),ensure_ascii=False,indent=1)
for i,(s,k) in enumerate(zip(segs,kes)):print(i+1,k[0],round(k[0][1]-k[0][0],1),'|',s['gorunen'],'|',s['caption'])
