import json,re,os,sys
sys.path.insert(0,'arastirma/207_uretim')
from PIL import Image
from liste import S,SON
from kut import kut
F=lambda k:'assets/belgeler/207_%s.jpg'%k
for k in {s[2] for s in S}: Image.open('/tmp/207p/%s.jpg'%k).save(F(k),quality=92)
TT='TEK1 02.01.2027 "Hepsi kalsın, üret (Önerilen)" (22 sahne, soru kartı)'
KAY=["Kararname 24.11.1934, 2/1589, fotokopi; Kandemir, Ulu Mâbed Ayasofya, s.72-74","Akan, Ayasofya Camisi'nin Müzeye Çevrilmesi, TDA 247, 2020","Cumhuriyet, 27 Kasım 1934 ve 25 Ocak 1935; Yeni Asır, 7 Şubat 1935","Resmî Gazete, 27 Kasım 1934, sayı 2865","Orun ve Yuca, Abidin Özmen, Tarih ve Gelecek 8/4, 2022","Gök, Camiden Müzeye Ayasofya; Çelebi, İslam Tetkikleri Dergisi 11/1, 2021","Danıştay 10. Daire, E.2016/16015 K.2020/2595"]
W=[]
for a,b,w in json.load(open('arastirma/207_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w):W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
DUZ={'3':'üç','5':'beş','14':'on dört',"Camii'sine":"Camisi'ne"};N=[]
for a,b,w in W:
    q=DUZ.get(w,w).split();m=(b-a)/len(q);N+=[[a+i*m,a+(i+1)*m,x] for i,x in enumerate(q)]
W=N
nz=lambda s:re.sub(r'[^\w]','',s.replace('İ','i').replace('I','ı').lower()).replace('â','a').replace('î','i')
cap=[w for s in S for w in s[0].replace('|',' ').split()]
for c,w in zip(cap,W):
    if nz(c)!=nz(w[2]):print('fark',c,w)
assert len(cap)==len(W),(len(cap),len(W))
segs=[];kes=[];k=0;gor=set()
for n,s in enumerate(S):
    t0=s[1];t1=S[n+1][1] if n+1<len(S) else SON;kes.append([[t0,t1]]);bol=[]
    for ch in s[0].split('|'):
        m=len(ch.split());bol.append({'start':round(W[k][0],2),'end':round(W[k+m-1][1],2),'n':m});k+=m
    if bol[0]['start']<t0-.06 or bol[-1]['end']>t1+.08:print('TAŞMA',n+1,t0,t1,bol[0],bol[-1])
    for a,b in zip(bol,bol[1:]):a['end']=round(min(b['start'],a['end']+.4),2)
    bol[-1]['end']=min(bol[-1]['end'],t1);bol[0]['start']=max(bol[0]['start'],t0)
    f=F(s[2]);w,h=Image.open(f).size;x,y,cw,ch=kut(s,f)
    im={'local':f,'fit':'doldur','hiz':.5 if s[2] in('kararname','inonu_mil','ata_mil','abidin','ata_aya') else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.12 if s[2] in('ata_portre','fatih','abidin','ata_mil') else .5,'baslik':s[6],'kaynak':s[6],'lisans':next((l for l in('CC BY-SA 4.0','CC BY-SA 3.0','CC BY 4.0','CC BY 3.0','CC BY-SA 2.0','CC BY 2.0','CC0') if l in s[6]),'Kamu malı')};o={}
    if 'R' in s[7] or s[2] in gor:o['tekrar']=TT
    if 'T' in s[7]:o['temsili']=TT
    if s[2] in('kalabalik','danistay','danistay2','dis'):o['renkli']=TT
    if t1-t0<4.5:o['sure']=TT+', kısa sahneler kartta yazıyordu'
    if s[2] in('hali1888','levha1888','ic1880','kapi1888','koridor','kalabalik','danistay','danistay2','dis','fatih','kararname','ata_inonu','tbmm','ata_portre'):o['benzer']=TT+', benzer kareler panoda gösterildi'
    if 'B' in s[7]:o['belge']=TT+', 3 belge sahnesi aynı kâğıt'
    gor.add(s[2])
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[5],bolumler=bol,image=im));print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/207_senaryo.txt').read()).split();print('\nkelime',len(sen),len(cap));assert len(sen)==len(cap)
i=0
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]);i+=m
d=json.load(open('episodes/206_ali_sukru.json'));eski=set(d)
d.update(surum=1,acilis_y=int(os.environ.get('AY','1180')),episode=207,slug='ayasofya_imza',title="Ayasofya kararnamesindeki Atatürk imzası sahte mi?",acilis="ATATÜRK'ÜN İMZASI\nSAHTE Mİ?",notlar=[],sources=KAY,dis_ses={'file':'assets/ses/207_ayasofya_imza.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d))
json.dump(d,open('/tmp/207p/207_ayasofya_imza.json','w'),ensure_ascii=False,indent=1)
