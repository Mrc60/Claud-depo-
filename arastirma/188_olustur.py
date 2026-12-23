# #188 bölüm JSON'u (Hesap 3, 23.12.2026). Zamanlar arastirma/188_words.json, sahneler 188_sahne.py
import json,sys,re
exec(open('arastirma/188_sahne.py',encoding='utf8').read())
w=json.load(open('arastirma/188_words.json')); K=json.load(open('arastirma/188_kirp.json'))
C=[x[2].strip() for x in w]
FIX={"Marif":"Maarif","Vekaletine":"Vekâleti'ne,","Bakanlığına":"Bakanlığı'na","meclis":"Meclis","Mecliste":"Meclis'te","30":"Otuz,","-40":"kırk","479":"479","teklifse":"teklif ise","Milletvekili":"milletvekili"}
C=[FIX.get(x,x) for x in C]
i=next(k for k,x in enumerate(C) if x=="Tevhid"); C[i]="Tevhid-i"; C[i+1]=""
i=next(k for k,x in enumerate(C) if x.startswith("Kanunu") and C[k+1].startswith("'")); C[i]+=C[i+1]; C[i+1]=""
i=C.index("Mustafa"); C[i+2]="Efendi,"
i=next(k for k,x in enumerate(C) if x=="Kanunu"); C[i]="Kanunu,"
O="TEK1 23.12 (Evet, gerekirse kullan)"; O2="TEK1 23.12 20:49 (Videoya geç: 5'i tekrar görsel, 18 sahne)"; OR="TEK1 23.12 (Kullan günümüz yazmana gerek yok)"
KM="Commons, kamu malı"; DS="Dosseman, Commons, CC BY-SA 4.0"; GK="Frédéric Gadmer, Albert Kahn Müzesi, CC BY-SA 4.0 (siyah-beyaz)"
B={'188_hoca_1873':("Sarıklı ulema ve bir yerli, Osmanlı kıyafetleri albümü (Elbise-i Osmaniyye), 1873 · "+KM,"Sarıklı hocalar",None),
'188_gok_medrese_detay':("Sivas Gök Medrese'de öğrenci odası · "+DS,"Boş medrese öğrenci odası",{"renkli":OR}),
'132_meclis_angora':("Birinci TBMM binası, Ankara (Bain News Service, LOC) · "+KM,"İlk Meclis binası, bayraklı",{"tekrar":O2}),
'188_gok_medrese_on':("Sivas Gök Medrese, taç kapı · "+DS,"Medresenin taç kapısı",{"renkli":OR}),
'175_rg_1924_tevhid':("Resmî Gazete 1924, Tevhid-i Tedrisat Kanunu · resmî belge","Kanunun metni (belge)",{"tekrar":O}),
'188_cifte_minareli':("Erzurum Çifte Minareli Medrese · "+DS,"Medresenin ön cephesi",{"renkli":OR}),
'188_vasif_1923':("Vasıf Bey, Resimli Gazete, 22 Aralık 1923 · "+KM,"Vasıf Bey (çizim)",None),
'188_vasif_altay':("Vasıf Çınar ve Altay · "+KM,"Vasıf Bey ortada, çevresinde gençler",None),
'188_ince_minareli_1901':("Konya İnce Minareli Medrese, 1901 · "+KM,"Medrese ve şehir",None),
'105_suleymaniye_loc':("Süleymaniye Camii ve külliyesi, İstanbul · Library of Congress, kamu malı","Süleymaniye ve çevresindeki külliye yapıları",{"tekrar":O}),
'132_kahn_giris_sb':("Birinci TBMM girişi, Ankara, 1922 · "+GK,"Meclis bahçe kapısı",{"tekrar":O2}),
'188_softa1':("Bir softa, çizim, 1883 · "+KM,"Oturan sarıklı yaşlı adam (çizim)",None),
'188_tutanak_s820':("TBMM Zabıt Ceridesi, 17 Nisan 1924, s.820 · TBMM, resmî belge","Tutanak: (Hayır, hayır sesleri)",None),
'137_tbmm_salon_1922_sb':("Birinci TBMM oturum salonu, Ankara, 1922 · "+GK,"Meclis salonu, sıralar ve kürsü",{"tekrar":O2}),
'133_kahn_teras_sb':("Birinci TBMM, terasta mebuslar, Ankara, 1922 · "+GK,"Meclis terasında mebuslar",{"tekrar":O2}),
'127_suleymaniye_kulliye':("Süleymaniye, yan cephe, eski fotoğraf · "+KM,"Süleymaniye'nin kemerli yan cephesi",{"tekrar":O}),
'188_softa2':("Bir softa, çizim, 1883 · "+KM,"Genç medrese öğrencisi (çizim)",None),
'170_ulema1878':("Osmanlı ulemâsı, gravür, 1878 · "+KM,"Sarıklı, ak sakallı ulema (gravür)",{"tekrar":O2})}
segs=[];kes=[]
for j,(bas,n,*_) in enumerate(S):
    bit=S[j+1][0] if j+1<len(S) else D
    ids=[i for i,x in enumerate(w) if bas-.05<=x[0]<bit-.05 and C[i]]
    bol=[];k=0
    while k<len(ids):
        m=min(4,len(ids)-k)
        if len(ids)-k-m==1:m+=1
        bol.append({"start":round(w[ids[k]][0] if k else bas,2),"end":round(w[ids[k+m]][0] if k+m<len(ids) else min(bit,w[ids[-1]][1]+.6),2),"n":sum(len(C[q].split()) for q in ids[k:k+m])});k+=m
    cap=' '.join(C[i] for i in ids); b,g,o=B[n]
    im={"local":f"assets/belgeler/{n}.jpg","fit":"doldur","hiz":1.0,"kirp":K[n+'.jpg'],"baslik":b,"kaynak":b,"lisans":"CC BY-SA 4.0" if 'CC BY' in b else "Kamu malı"}
    if n in('188_hoca_1873','188_softa1','188_softa2','170_ulema1878','188_vasif_1923','188_vasif_altay'): im["odak_y"]=.1
    if n=='175_rg_1924_tevhid': im["yaklas"]={"hedef":[.2,.24],"son":.42};im["hiz"]=.5
    if n=='188_tutanak_s820': im["yaklas"]={"hedef":[.72,.85],"son":.42};im["hiz"]=.5
    if n=="188_vasif_1923": im["hiz"]=.5
    if o: im["onay"]=o
    segs.append({"say":cap.replace("'",""),"caption":cap,"key":[],"scene":"photo","gorunen":g,"bolumler":bol,"image":im});kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"surum":1,"episode":188,"slug":"medreseler","title":"Medreseleri kim kapattı?","youtube_title":"","youtube_description":"","sources":["Resmî Gazete 1924, 430 sayılı kanun","TBMM Zabıt Ceridesi 3.3.1924 ve 17.4.1924","Öcal","Recai Doğan","Yanardağ"],"acilis":"MEDRESELERİ\nKİM KAPATTI?","dis_ses":{"file":"assets/ses/188_medreseler.mp3","kesimler":kes},"segments":segs,"notlar":[]}
json.dump(ep,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for i,(s,k) in enumerate(zip(segs,kes)):print(i+1,round(k[0][1]-k[0][0],1),'|',s['gorunen'],'|',s['caption'])
