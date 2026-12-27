import json,re,sys,cv2
from PIL import Image
sys.path.insert(0,'arastirma/196_uretim')
from pano import *
B='assets/belgeler/196_s_';TT='TEK1 27.12 23:51 "Hepsi kalsın, üret" (sahne panosu)'
KAY=["Tan 2014 (OTAM 35)","Kaynar 2023 (Politik Ekonomik Kuram)","Ak 2021 (Akademik Bakış 14/28)","Kaya 2021 (Selçuk Üni. SBMYO Dergisi 24/1)","Gönenç 2024 (DTCF Dergisi 64/2)","Cronwright-Schreiner, The Angora Goat, 1898","Practical Angora Goat Raising, C. P. Bailey & Sons, 1905","Thompson, A Manual of Angora Goat Raising, 1903","Black, A New Industry, 1900","Textile Exchange, Materials Market Report 2025"]
W=[]
for a,b,w in json.load(open('arastirma/196_words.json')):
    w=w.strip()
    if w.startswith("'"):W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
CE={"160'tan":['yüz','altmıştan'],'19.':['On','dokuzuncu'],'100':['yüz'],'10':['on'],'Dr.':['Doktor'],'1838\'de':["1838'de"]}
Y=[]
for a,b,w in W:
    c=CE.get(w,[w]);u=(b-a)/len(c)
    for i,x in enumerate(c):Y.append([round(a+i*u,2),round(a+(i+1)*u,2),x])
W=Y
nz=lambda s:re.sub(r'[^\w]','',s.replace('İ','i').replace('I','ı').lower()).replace('â','a')
cap=[w for s in S for w in s[0].replace('|',' ').split()]
for c,w in zip(cap,W):
    if nz(c)!=nz(w[2]):print('fark',c,w)
assert len(cap)==len(W),(len(cap),len(W))
segs=[];kes=[];k=0
for n,s in enumerate(S):
    t0=s[1];t1=S[n+1][1] if n+1<len(S) else SON;kes.append([[t0,t1]]);bol=[]
    for ch in s[0].split('|'):
        m=len(ch.split());bol.append({'start':W[k][0],'end':W[k+m-1][1],'n':m});k+=m
    if bol[0]['start']<t0-.01 or bol[-1]['end']>t1+.06:print('TAŞMA',n+1,t0,t1,bol[0],bol[-1])
    for a,b in zip(bol,bol[1:]):a['end']=round(min(b['start'],a['end']+.4),2)
    bol[-1]['end']=min(round(bol[-1]['end'],2),t1);bol[0]['start']=max(bol[0]['start'],t0)
    f=B+s[2]+'.jpg';w,h=Image.open(f).size;x,y,cw,ch=kut(s)
    if False:im={'local':f,'fit':'doldur','hiz':.5,'kirp':[0,0,1,1],'yaklas':{'hedef':[.71,.37],'son':.45}}
    else:im={'local':f,'fit':'doldur','hiz':.5 if s[2]=='rg' else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':s[5]}
    im.update(baslik=s[7],kaynak=s[7],lisans=s[8]);o={}
    if s[2]=='kayikci':o['tekrar']=TT
    if cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2HSV)[...,1].mean()>12:o['renkli']=TT
    if s[2] in('fabrika','tezgah'):o['temsili']=TT
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[6],bolumler=bol,image=im))
    print(n+1,round(t1-t0,2),list(o),end=' | ')
# ses metni: onaylı senaryodan birebir, aynı kelime sayısıyla
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/196_senaryo.txt').read()).split();print('\nkelime',len(sen),len(cap))
i=0
if len(sen)==len(cap):
    for g in segs:
        m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]);i+=m
d=json.load(open('episodes/195_ambargo.json'));eski=set(d)
d.update(surum=2,acilis_y=1150,episode=196,slug='ankara_kecisi',title='Ankara keçisi Türkiye\'den nasıl kaçırıldı?',acilis='ANKARA KEÇİSİNİ\nKAÇIRDILAR',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/196_ankara_kecisi.mp3','kesimler':kes},segments=segs)
print('anahtar farkı',eski^set(d));json.dump(d,open('episodes/196_ankara_kecisi.json','w'),ensure_ascii=False,indent=1)
