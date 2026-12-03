import json
from PIL import Image
H=json.load(open('/tmp/k144/w/hiza.json')); END=103.97
def kk(ad,cx,cy=0.5):
    w,h=Image.open(f"assets/belgeler/144_{ad}").size
    if w/h>9/16: cw,ch=h*9/16,h
    else: cw,ch=w,w*16/9
    x0=min(max(cx*w-cw/2,0),w-cw); y0=min(max(cy*h-ch/2,0),h-ch)
    return [round(x0/w,3),round(y0/h,3),round((x0+cw)/w,3),round((y0+ch)/h,3)]
C="Wikimedia Commons"
S=[ # bas, dosya, cx, cy, gorunen, baslik, odak_y, hiz
(0.0,"tcf_grup.jpg",0.42,0.5,"Terakkiperver Cumhuriyet Fırkası kurucuları kalpaklı ve fesli, bir binanın önünde","Terakkiperver Cumhuriyet Fırkası kurucuları, 1924 · kamu malı",0.3,1.0),
(4.5,"canbolat_mahkeme.jpg",0.6,0.5,"İsmail Canbolat Bey İstiklal Mahkemesi'nde sanık sandalyesinde oturuyor","İsmail Canbolat Bey İzmir'de İstiklal Mahkemesi duruşmasında, 1926 · kamu malı",0.4,1.0),
(9.4,"abidin_mahkeme.jpg",0.5,0.45,"Abidin Bey duruşmada sandalyede, eli yüzünde düşünceli","Abidin Bey İzmir'de İstiklal Mahkemesi duruşmasında, 1926 · kamu malı",0.3,1.0),
(15.6,"karabekir.jpg",0.5,0.4,"Kâzım Karabekir'in sivil kıyafetli portresi","Kâzım Karabekir · kamu malı",0.3,1.0),
(20.3,"alifuat_cadir.jpg",0.35,0.5,"Ali Fuat Bey çadırın önünde masada, yanında subaylar","Ali Fuat (Cebesoy) Bey karargâhında, 1915 · kamu malı",0.3,1.0),
(25.1,"tcf_gazete.jpg",0.5,0.5,"Dönem dergisinde Rauf Bey, Kâzım Karabekir ve Refet Paşa fotoğrafları, altta kalabalık","Rauf Bey, Kâzım Karabekir Paşa ve Refet Paşa; altta İstanbul halkı · dönem dergisi, kamu malı",0.2,0.5),
(35.1,"seyhsaid.jpg",0.5,0.45,"Şeyh Said beyaz sarıklı, uzun sakallı oturuyor","Şeyh Said, 1925 · kamu malı",0.3,1.0),
(40.2,"seyhsaid_grup.jpg",0.6,0.5,"Şeyh Said ve yanındakiler sarıklı, toplu fotoğraf","Şeyh Said ve yanındakiler, 1925 · kamu malı",0.3,1.0),
(45.3,"karabekir_album.jpg",0.5,0.45,"Parti başkanı Kâzım Karabekir askeri üniformalı, oval çerçeveli portre","Kâzım Karabekir, Anadolu Hediyesi albümünden · kamu malı",0.25,1.0),
(53.2,"vakit_1926.png",0.6,0.5,"Vakit gazetesinde İzmir suikast planının krokisi, köşede Ziya Hurşit fotoğrafı","Vakit gazetesi, 21 Haziran 1926: suikastın planlandığı Kemeraltı krokisi · kamu malı",0.3,0.5),
(59.6,"istiklal_heyet.jpg",0.7,0.5,"İstiklal Mahkemesi'nin üç üyesi otomobilde","İstiklal Mahkemesi'nin üç üyesi, İzmir 1926 · kamu malı",0.4,1.0),
(64.8,"refet.jpg",0.5,0.4,"Refet Paşa kalpaklı, askeri üniformalı portre","Refet (Bele) Paşa · kamu malı",0.25,1.0),
(69.7,"ismet_portre.jpg",0.5,0.4,"Başbakan İsmet Paşa'nın sivil kıyafetli portresi","İsmet (İnönü) Paşa · kamu malı",0.25,1.0),
(74.4,"refet_mahkeme.jpg",0.5,0.5,"Refet Paşa elinde şapkasıyla mahkeme kapısından çıkıyor","Refet Paşa İzmir'de mahkemeden çıkarken, 1926 · kamu malı",0.3,1.0),
(79.0,"milliyet_1926.jpg",0.5,0.5,"Milliyet gazetesinin karar günü ön sayfası, sanıkların fotoğrafları","Milliyet gazetesi, 14 Temmuz 1926 · kamu malı",0.3,0.5),
(84.3,"rauf_1922.jpg",0.5,0.4,"Rauf Orbay denizci şapkalı portre","Rauf (Orbay) Bey, 1922 · Agence Rol, kamu malı",0.25,1.0),
(88.9,"rauf_mk_cebesoy.jpg",0.18,0.5,"Rauf Bey, Mustafa Kemal ve Ali Fuat masa başında harita üzerinde","Rauf Bey, Mustafa Kemal ve Ali Fuat Paşa · kamu malı",0.3,1.0),
(96.5,"karabekir_istiklal.png",0.5,0.4,"Kâzım Karabekir'in kalpaklı, askeri üniformalı portresi","Kâzım Karabekir, İstiklal Harbimiz kitabından · kamu malı",0.25,1.0),
]
segs=[];kes=[]
for i,(b,img,cx,cy,gor,bas,oy,hz) in enumerate(S):
    e=S[i+1][0] if i+1<len(S) else END
    ws=[x for x in H if b-0.05<=x[0]<e-0.05]
    cap=' '.join(x[2] for x in ws)
    bol=[];j=0
    while j<len(ws):
        n=4 if len(ws)-j!=5 else 3; n=min(n,len(ws)-j)
        st=b if j==0 else ws[j][0]; en=e if j+n>=len(ws) else ws[j+n][0]
        bol.append({"start":round(st,2),"end":round(en,2),"n":n}); j+=n
    cap=cap.replace("Sizce Bir","Sizce bir")
    say=cap.replace("'","")
    im={"local":f"assets/belgeler/144_{img}","fit":"doldur","hiz":hz,"kirp":kk(img,cx,cy),"odak_y":oy,"baslik":bas,"kaynak":C if "Canonica" not in bas else "Wikimedia Commons (Museo Pietro Canonica)","lisans":"Kamu malı"}
    segs.append({"say":say,"caption":cap,"key":[],"scene":"photo","gorunen":gor,"bolumler":bol,"image":im})
    kes.append([[round(b,2),round(e,2)]])
    print(i+1,f"{b:5.1f}-{e:5.1f} ({e-b:.1f})",img,'|',cap[:70])
d={"series":"Sıradan Değil","voice":"ana","takip_cagrisi":False,"episode":144,"slug":"terakkiperver","title":"Kapatılan ilk muhalefet partisi","youtube_title":"","youtube_description":"","sources":10,"acilis":"Zafer komutanları\nsanık sandalyesinde","dis_ses":{"file":"assets/ses/144_terakkiperver.mp3","kesimler":kes},"segments":segs}
json.dump(d,open('episodes/144_terakkiperver.json','w'),ensure_ascii=False,indent=1)
