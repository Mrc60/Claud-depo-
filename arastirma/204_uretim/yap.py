import json,re,os,sys
sys.path.insert(0,'arastirma/204_uretim')
from PIL import Image
from liste import S,SON
from kut import kut
F=lambda k:'assets/belgeler/204_%s.jpg'%k
for k in {s[2] for s in S}: Image.open('/tmp/204p/%s.jpg'%k).save(F(k),quality=92)
TT='TEK1 31.12 22:13 "Hepsi kalsın, üret" (16 sahnelik pano, soru kartı)'
KAY=["Yıldırım, Merkez Hıfzıssıhha Müessesesi Aşı ve Serum Üretimi, Yeni Tıp Tarihi Araştırmaları 29, 2024","Aydın, Hıfzıssıhha Merkezini Kim Kapattı?, SD Dergisi, 2023","İnce ve Evcil, Arşiv Belgeleri Işığında Kolera, SDÜ Tıp Fakültesi Dergisi 27/3, 2020","1267 sayılı Kanun, Resmî Gazete 27.5.1928/899","Dünya Sağlık Örgütü, MVA-BN aşısı duyurusu, 13.9.2024","Özcengiz vd., Adsorbe Tetanoz Aşısı, Türk Mikrobiyoloji Cemiyeti Dergisi 35, 2005"]
W=[]
for a,b,w in json.load(open('arastirma/204_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w):W[-1][1]=b;W[-1][2]+=w;continue
    if w in('-ı','Sıha'):W[-1][1]=b;W[-1][2]='Hıfzıssıhha';continue
    w={'Nurhan':'Nuran','tetanoz':'tetanos','1000':'bin','10':'on','Münihe':"Münih'e",'Çin':'Çin'}.get(w,w)
    W.append([a,b,w])
DUZ={};N=[]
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
    im={'local':f,'fit':'doldur','hiz':1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.12 if s[2] in('cocuk','nijer','evans','amsterdam') else .5,'baslik':s[6],'kaynak':s[6],'lisans':next((l for l in('CC BY-SA 4.0','CC BY-SA 3.0','CC BY 4.0','CC BY 3.0','CC0') if l in s[6]),'Kamu malı')};o={}
    if 'R' in s[7] or s[2] in gor:o['tekrar']=TT
    if 'T' in s[7]:o['temsili']=TT
    if 'G' in s[7] :o['renkli']=TT
    if s[2]=='bina':o['benzer']=TT+', benzer kareler panoda gösterildi'
    gor.add(s[2])
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[5],bolumler=bol,image=im));print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/204_senaryo.txt').read()).split();print('\nkelime',len(sen),len(cap));assert len(sen)==len(cap)
i=0
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]);i+=m
d=json.load(open('episodes/203_petrol_kuyulari.json'));eski=set(d)
d.update(surum=1,acilis_y=int(os.environ.get('AY','1230')),episode=204,slug='kendi_asimiz',title="Kendi aşımıza ne oldu?",acilis="AŞININ ATASI\nANKARA'DAN ÇIKTI",notlar=[],sources=KAY,dis_ses={'file':'assets/ses/204_kendi_asimiz.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d))
json.dump(d,open('/tmp/204p/204_kendi_asimiz.json','w'),ensure_ascii=False,indent=1)
