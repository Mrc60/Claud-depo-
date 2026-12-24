# #189 bölüm JSON'u (Hesap 3, 23.12.2026). Zamanlar arastirma/189_words.json, sahneler 189_sahne.py
import json,sys
from PIL import Image
exec(open('arastirma/189_sahne.py',encoding='utf8').read())
A="""Enver Paşa, askerlerine şöyle seslendi: "Ayağınızda çarığınızın, sırtınızda paltonuzun olmadığını gördüm." Ardından taarruz emrini verdi. Çoğumuz Sarıkamış'ı, doksan bin askerin tek kurşun atmadan donarak şehit olduğu yer olarak biliriz. Ancak kaynaklar farklı bir hikâye anlatıyor. 1914 yılının Aralık ayıydı. Ordu Komutanı Hasan İzzet Paşa, taarruzun bahara bırakılmasını istedi. Fakat sözü dinlenmedi. Komutayı Enver Paşa kendi üzerine aldı. Askerler karın içinde yürüdü. Bir ara Sarıkamış'ın sokaklarına kadar girdiler ve Ruslarla göğüs göğüse çarpıştılar. Ancak kolordu komutanı Hafız Hakkı Bey planın dışına çıkmış, iki tümenini Allahuekber Dağları'na sürmüştü. O yoldan geçen bir subay, silahları kucağında kıvrılıp yatan askerleri, karın bir kefen gibi örttüğünü yazdı. Binlercesi o dağlarda donarak şehit oldu. Dağı aşıp Sarıkamış'a ulaşabilenler, yalnızca üç bin kişiydi. Ordu geri çekildi. İstanbul'da ise gazeteler zafer haberi yazıyordu. Yenilgi halktan gizlendi. Bildiğimiz doksan bin şehit sayısını ise birçok tarihçi doğru bulmuyor. Kimi kaynak otuz~bin diyor, kimi altmış~bin. Kesin sayı bugün hâlâ bilinmiyor. Ama bilinen bir şey var: O askerler, sırtlarında palto olmadan hem düşmanla hem kışla savaştı. Sizce bu felaketin asıl sorumlusu taarruz emrini veren Enver Paşa mıydı, yoksa planın dışına çıkan Hafız Hakkı Bey miydi? Düşüncelerinizi yorumlarda paylaşın. Kaynaklar video açıklamasında.""".replace("doksan bin","doksan~bin").split()
w0=json.load(open('arastirma/189_words.json'));w=[]
for x in w0:
    t=x[2].strip()
    if t[0] in ".'" or t=="Ekber": w[-1][1]=x[1];w[-1][2]+=t
    else: w.append([x[0],x[1],t])
if len(w)!=len(A):
    for a,b in zip(w,A): print(a[2],b)
    sys.exit(f'{len(w)} {len(A)}')
C=[a.replace('~',' ') for a in A]
KM="Commons, kamu malı"; OG="TEK1 23.12 23:3x kart (Kullan: günümüz renkli)"; OT="TEK1 23.12 23:3x kart (Kullan: eski bölümlerden tekrar)"; OH="TEK1 23.12 23:3x kart (İki kez göster)"
CC="CC BY-SA 4.0"
B={'189_enver_portre':("Enver Paşa (Nicola Perscheid) · "+KM,"Enver Paşa portresi",None),
'172_osmanli_asker_bain':("Silahlı Osmanlı askerleri, Bain News Service (LOC) · "+KM,"Yerde oturan yorgun Osmanlı askerleri, paltosuz",{"tekrar":OT}),
'146_gecit_toreni':("Osmanlı askerleri toplu halde, Birinci Dünya Savaşı · "+KM,"Uzun asker sıraları",{"tekrar":OT}),
'189_harita37':("Sarıkamış ve Erzurum harekâtları haritası, A. M. Zayonçkovski · "+KM,"Sarıkamış harekâtı haritası",{"renkli":"TEK1 24.12 18:5x kart (harita renkli kalır)"}),
'189_erzurum_kar':("Karlı Erzurum, Grosser Bilderatlas des Weltkrieges, Bruckmann · "+KM,"Karlı Erzurum, 3. Ordu'nun karargâh şehri",None),
'189_enver_araba':("Enver Paşa'nın Chodorow ziyareti, Birinci Dünya Savaşı (K.u.k. Kriegspressequartier) · "+KM,"Enver Paşa otomobilde, yanında Alman subay",None),
'189_kislik':("Karda Osmanlı askerleri, Kafkas Cephesi · "+KM,"Karda yürüyen askerler",None),
'189_bardiz_cizim':("Bardız çevresinde Rus taarruzu, İngiliz dergi çizimi · "+KM,"Göğüs göğüse çarpışma (çizim)",None),
'189_hafizhakki_b':("Hafız Hakkı Paşa · "+KM,"Hafız Hakkı portresi",None),
'189_allahuekber':("Allahuekber Dağları (günümüz) · Nurseva, Commons, "+CC,"Karlı Allahuekber Dağları",{"renkli":OG}),
'189_orman_kar':("Sarıkamış ormanları (günümüz) · Karagozerkan, Commons, "+CC,"Karla kaplı Sarıkamış ormanı",{"renkli":OG}),
'189_divik':("Kırklar Şehitliği, Divik köyü, Sarıkamış (günümüz) · Gürsoy Solmaz, Commons, "+CC,"Kırklar Şehitliği anıtı",{"renkli":OG}),
'189_esirler_kars':("Kars'ta Osmanlı esirleri, 29 Aralık 1914, Gomel Sarayı Müzesi · "+KM,"Kars'ta Sarıkamış'tan gelen Osmanlı askerleri (esir)",None),
'070_galata1913':("Galata, İstanbul, 1913 · Underwood & Underwood, "+KM,"İstanbul, Galata kalabalığı",{"tekrar":OT}),
'189_bati_kisla':("Sarıkamış Batı Kışla Şehitliği (günümüz) · Gürsoy Solmaz, Commons, "+CC,"Şehit mezarları",{"renkli":OG}),
'146_ordu_fesli':("Osmanlı askerleri (tarihsiz) · Bain News Service, LOC, kamu malı","Sıra sıra Osmanlı askerleri",{"tekrar":OT}),
'146_siper_sag_kanat':("Siperde Osmanlı askerleri, Çanakkale, 1915 · "+KM,"Siperde paltosuz Osmanlı askerleri",{"tekrar":OT}),
'189_enver_bnf':("Yarbay Enver Bey, Agence Rol (BnF) · "+KM,"Enver Paşa",None),
'146_galicya1916':("XV. Osmanlı Kolordusu askerleri, Galiçya, 15 Ağustos 1916 · "+KM,"Toplu halde oturan Osmanlı askerleri",{"tekrar":OT})}
segs=[];kes=[];notlar=[]
NOT={'189_harita37':"Sarıkamış harekâtı haritası",'189_allahuekber':"Allahuekber Dağları (günümüz)",'189_orman_kar':"Sarıkamış (günümüz)",'189_divik':"Kırklar Şehitliği (günümüz)",'189_bati_kisla':"Sarıkamış Batı Kışla Şehitliği (günümüz)",'189_bardiz_cizim':"(çizim)",'189_esirler_kars':"Kars, 29 Aralık 1914"}
gor=set()
for j,(bas,n,cx,y,h) in enumerate(S):
    bit=S[j+1][0] if j+1<len(S) else D
    W,H=Image.open(f'assets/belgeler/{n}.jpg').size
    if cx=='B':k0=[0,0,1,1]
    else:
        ww=h*H*9/16/W
        if ww>1:h=h/ww;ww=1
        x=min(max(cx-ww/2,0),1-ww);k0=[round(x,4),y,round(x+ww,4),round(y+h,4)]
    ids=[i for i,x in enumerate(w) if bas-.13<=x[0]<bit-.13]
    bol=[];k=0
    while k<len(ids):
        m=min(4,len(ids)-k)
        if len(ids)-k-m==1:m+=1
        bol.append({"start":round(max(w[ids[k]][0],bas) if k else bas,2),"end":round(w[ids[k+m]][0] if k+m<len(ids) else min(bit,w[ids[-1]][1]+.6),2),"n":sum(len(C[q].split()) for q in ids[k:k+m])});k+=m
    cap=' '.join(C[i] for i in ids);b,g,o=B[n];o=dict(o) if o else None
    im={"local":f"assets/belgeler/{n}.jpg","fit":"doldur","hiz":1.0,"kirp":k0,"baslik":b,"kaynak":b,"lisans":CC if 'CC BY' in b else "Kamu malı"}
    if n in('189_enver_portre','189_enver_bnf','189_enver_bnf2','189_hafizhakki_b','189_kislik','189_divik'): im["odak_y"]=.08
    if n=='189_harita37': im["yaklas"]={"hedef":[.35,.59],"son":.42};im["hiz"]=.5
    if n=='189_bardiz_cizim': im["hiz"]=.5
    if n in gor: o={"tekrar":OH,"benzer":OH}
    gor.add(n)
    if o: im["onay"]=o
    if n in NOT: notlar.append({"t0":round(bas+.15,2),"t1":round(bit-.1,2),"metin":NOT[n]})
    segs.append({"say":cap.replace("'","").replace('"',''),"caption":cap,"key":[],"scene":"photo","gorunen":g,"bolumler":bol,"image":im});kes.append([[round(bas,2),round(bit,2)]])
ep={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"surum":2,"acilis_y":1040,"episode":189,"slug":"sarikamis","title":"Sarıkamış'ta 90 bin şehit doğru mu?","youtube_title":"","youtube_description":"","sources":["Öğün (TDV)","Kanal 2014","Türkman 2020","Sadıgov 2019","Eyyüpoğlu 2006","ATAM 2024"],"acilis":"90 BİN ŞEHİT\nDOĞRU MU?","dis_ses":{"file":"assets/ses/189_sarikamis.mp3","kesimler":kes},"segments":segs,"notlar":notlar}
json.dump(ep,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
P=Image.new('RGB',(1810,2160))
for i,(s,k) in enumerate(zip(segs,kes)):
    print(i+1,round(k[0][1]-k[0][0],2),'|',s['gorunen'],'|',s['caption'])
    m=Image.open(s['image']['local']).convert('RGB');W,H=m.size;q=s['image']['kirp'];c=m.crop((int(q[0]*W),int(q[1]*H),int(q[2]*W),int(q[3]*H)));c.thumbnail((300,533));P.paste(c,(i%6*301,i//6*540))
P.save('/tmp/k189p.jpg')
o=json.load(open('episodes/188_medreseler.json'));print('eksik anahtar:',set(o)-set(ep))
