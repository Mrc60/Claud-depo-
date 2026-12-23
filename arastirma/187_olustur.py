# #187 bölüm JSON'u (Hesap 3, 23.12.2026). Kelime zamanları: arastirma/187_words.json
import json,sys
w=json.load(open('arastirma/187_words.json')); D=111.31
T=[x[2].strip() for x in w]
T[27]="Salihli'de"; T[28]=""
for i in range(len(T)-1):
    if T[i+1].startswith("'"): T[i]+=T[i+1]; T[i+1]=''
FIX={"mahkum":"mahkûm","kopuşsa":"kopuş ise","cephesi":"Cephesi","komutanlığına":"Komutanlığı'na","meclise":"Meclis'e","mecliste":"Mecliste","fevkalade":'"fevkalâde"',"10":"On","seslendi.":"seslendi:","deyiniz.":'deyiniz."',"Artık":'"Artık',"valisinin":"valisinin","kararı":"kararı,","Ammanda":"Amman'da"}
C=[FIX.get(x,x) for x in T]
C[63]="Valisi'nin"; C[153]="kararı"; C[157]="suçu,"; C[166]="affedildi,"; C[75]="oldu."; C[12]="dolmadan,"
O="TEK1 22.12 (Evet, ikisini de kullan / Evet, gerekirse kullan)"
O2="TEK1 23.12 (İkisini de değiştir: #63 Meclis 1921 ve #158 İzmir manzarası, ikisi de tekrar)"
A='assets/belgeler/'
K="Commons, kamu malı"
S=[
(0,'133_ethem_mk1920.jpg',None,"Çerkez Ethem, savaşçıları ve Mustafa Kemal Ankara İstasyonu'nda, Haziran 1920","Mustafa Kemal, Ethem ve savaşçıları istasyonda",'tekrar',None),
(4.78,'123_bnf_angora_yol.jpg',None,"Ankara'ya giden yol, 1920'ler başı · BnF Gallica","Ankara, kale ve yol",'tekrar',None),
(9.6,'187_izmir_iskele1919.jpg',None,"Yunan ordusunun İzmir'e çıkışı, 15 Mayıs 1919 · Imperial War Museum Q 14139, kamu malı","İzmir rıhtımında Yunan askerleri",0,None),
(15.0,'136_milisler_1920.jpg',None,"Kuva-yi Milliye atlı milisleri (1919-1920)","Atlı milisler",'tekrar',None),
(22.3,'158_meclis_1920.jpg',None,"Birinci Meclis binası önü, Ankara, 1920","Meclis binası ve kalabalık",'tekrar',None),
(27.2,'187_yahya_galip.jpg',None,"İsmet İnönü ve Yahya Galip Bey, 1930'lar","Yahya Galip Bey (sakallı) ve İnönü",0,"Yahya Galip Bey (1930'lar)"),
(32.7,'187_mk_ismet_teftis.jpg',None,"Mustafa Kemal ve İsmet Paşa birlik teftişinde, 1921","Mustafa Kemal, İsmet Paşa ve düzenli ordu askerleri",0,None),
(38.4,'187_ismet_album.jpg',None,"İsmet Paşa, Mücahede-i Milliye albümü, 1920","Batı Cephesi Komutanı İsmet",0,None),
(43.6,'102_tbmm_dua.jpg',None,"Milletvekilleri Meclis önünde, 1920","Milletvekilleri",'tekrar',None),
(48.65,'123_meclis_1921.jpg',None,"Birinci Meclis'te oturum, 1921","Kürsüde konuşma, Meclis salonu",'tekrar',None),
(56.1,'187_zabit_1921.jpg','B',"TBMM Zabıt Ceridesi, 8 Ocak 1921 · TBMM","\"hain deyiniz\" satırı",0,None),
(63.7,'187_cerkes_suvari.jpg',None,"Çerkez süvariler Yunan 11. Tümeni subaylarıyla, 1920","Yunan subayları ve atlılar",0,None),
(70.3,'187_ethem_derekoy_sb.jpg',None,"Ethem (soldan ikinci) bir Yunan subayıyla, Dereköy, 28 Ocak 1921","Ethem ve Yunan subayı",'tekrar',None),
(76.1,'158_izmir_genel.jpg',None,"İzmir, genel görünüm, eski fotoğraf · Library of Congress, Commons, kamu malı","İzmir şehri ve körfez",'tekrar',"İzmir (eski fotoğraf)"),
(83.2,'187_af_kanunu_1938.jpg','R',"Resmî Gazete, 16 Temmuz 1938, 3527 sayılı Af Kanunu","Yüz elli kişiyi affeden madde",0,None),
(87.73,'187_amman_otel.jpg',None,"Amman, 1 Mayıs 1935","Amman'da otel önü",0,"Amman, 1935"),
(92.3,'187_amman1933.jpg',None,"Amman, 1933 (Kral Faysal için yas yürüyüşü)","Amman'da kalabalık",0,"Amman, 1933"),
(97.0,'136_kuvayi_milliye_1919.jpg',None,"Kuva-yi Milliye süvarileri (1919)","Atlı milis birliği",'tekrar',None),
(103.6,'063_meclis1921.jpg',None,"Türkiye Büyük Millet Meclisi, Ankara, 1921 · Library of Congress, kamu malı","Meclis salonunda milletvekilleri",'tekrar',None)]
KIRP=json.load(open('arastirma/187_kirp.json'))
segs=[];kes=[];notlar=[]
for j,(bas,f,belge,bs,gor,o,nt) in enumerate(S):
    bit=S[j+1][0] if j+1<len(S) else D
    ids=[i for i,x in enumerate(w) if bas-.05<=x[0]<bit-.05 and C[i]]
    bol=[];k=0
    while k<len(ids):
        m=min(4,len(ids)-k)
        if len(ids)-k-m==1:m+=1
        bol.append({"start":round(w[ids[k]][0] if k else bas,2),"end":round(w[ids[k+m]][0] if k+m<len(ids) else min(bit,w[ids[-1]][1]+.6),2),"n":sum(len(C[q].split()) for q in ids[k:k+m])});k+=m
    cap=' '.join(C[i] for i in ids)
    bs2=bs if '·' in bs else bs+' · '+K
    img={"local":A+f,"fit":"doldur","hiz":1.0,"kirp":KIRP[f],"baslik":bs2,"kaynak":bs2,"lisans":"CC BY-SA 3.0" if 'CC BY' in bs2 else "Kamu malı"}
    if f=='133_ethem_mk1920.jpg' or f=='102_tbmm_dua.jpg' or f=='187_ethem_derekoy_sb.jpg': img["odak_y"]=.1
    if belge: img["yaklas"]={"hedef":[.25,.49] if belge=='B' else [.5,.42],"son":.42};img["hiz"]=.5
    if o: img["onay"]={o:O2 if f in ("158_izmir_genel.jpg","063_meclis1921.jpg") else O}
    if nt: notlar.append({"t0":bas+.15,"t1":round(bit-.1,2),"metin":nt})
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,"image":img});kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"surum":2,"episode":187,"slug":"cerkez_ethem","title":"Çerkez Ethem","youtube_title":"","youtube_description":"","sources":["TBMM Gizli Celse Zabıtları 29.12.1920","TBMM Zabıt Ceridesi 8.1.1921","TDV İslâm Ansiklopedisi, Çerkez Ethem","Yamaç 2016, Trakya Üniversitesi","Uzman ve Karakuş, TÜBA 2022","Güçlü 2022, Tarih ve Günce","Halıcı 2018, History Studies","Gülmez ve Aslan 2024, Vakanüvis","Resmî Gazete 16.7.1938"],"acilis":"HAİN Mİ\nKAHRAMAN MI","dis_ses":{"file":"assets/ses/187_ethem.mp3","kesimler":kes},"segments":segs,"notlar":notlar}
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/187_cerkez_ethem.json'
json.dump(ep,open(out,'w'),ensure_ascii=False,indent=1)
for i,(s,k) in enumerate(zip(segs,kes)):print(i+1,k[0],round(k[0][1]-k[0][0],1),'|',s['gorunen'],'|',s['caption'])
