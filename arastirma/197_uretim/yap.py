import json,re,sys,cv2
from PIL import Image
sys.path.insert(0,'arastirma/197_uretim')
from pano import *
B='assets/belgeler/197_s_';TT='TEK1 28.12 18:19 "Hepsi kalsın, üret" (sahne panosu)'
KAY=["İsmail Köse 2016, ATAM Dergisi 32/93","TBMM Tutanak Dergisi, 18 Temmuz 1951, s. 203-207","Mehmet Ali Yıldız 2017, Bir Gazeteci Olarak Ziyad Ebüzziya, Marmara Üni. YL tezi","Malumatfuruş 2021 (BCA 030.10.117.815.20)","Hakkı Uyar, İnönü Vakfı","FRUS, ABD Dışişleri belgeleri"]
W=[]
for a,b,w in json.load(open('arastirma/197_words.json')):
    w=w.strip()
    if w.startswith("'"):W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
CE={'Enverse':['Enver','ise'],"195":['195']}
Y=[]
for a,b,w in W:
    c=CE.get(w,[w]);u=(b-a)/len(c)
    for i,x in enumerate(c):Y.append([round(a+i*u,2),round(a+(i+1)*u,2),x])
W=Y
nz=lambda s:re.sub(r'[^\w]','',s.replace('İ','i').replace('I','ı').lower()).replace('â','a')
# Tren de -> Trende, Türkiye'de -> Türkiye de
Z=[]
for a,b,w in W:
    if w=='de' and Z and Z[-1][2]=='Tren':Z[-1][1]=b;Z[-1][2]='Trende';continue
    if w=="Türkiye'de":m=(a+b)/2;Z+=[[a,m,'Türkiye'],[m,b,'de']];continue
    Z.append([a,b,w])
W=Z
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
    if s[2]=='tutanak':im={'local':f,'fit':'doldur','hiz':.5,'kirp':[0,0,1,1],'yaklas':{'hedef':[.29,.12],'son':.45}}
    else:im={'local':f,'fit':'doldur','hiz':.5 if s[2]=='tutanak' else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':s[5]}
    im.update(baslik=s[7],kaynak=s[7],lisans=s[8]);o={}
    if s[2] in('ankara','asker','basbakan','meclis'):o['tekrar']=TT
    if cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2HSV)[...,1].mean()>12:o['renkli']=TT
    if 'temsilî' in s[6]:o['temsili']=TT
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[6],bolumler=bol,image=im))
    print(n+1,round(t1-t0,2),list(o),end=' | ')
# ses metni: onaylı senaryodan birebir, aynı kelime sayısıyla
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/197_senaryo.txt').read().replace('yüz doksan beş','yüz~doksan~beş')).split();print('\nkelime',len(sen),len(cap))
i=0
if len(sen)==len(cap):
    for g in segs:
        m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]).replace('~',' ');i+=m
d=json.load(open('episodes/196_ankara_kecisi.json'));eski=set(d)
d.update(surum=1,acilis_y=1150,episode=197,slug='boraltan',title='Türkiye 195 sığınmacıyı neden geri verdi?',acilis='SINIRDA\nSON MEKTUP',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/197_boraltan.mp3','kesimler':kes},segments=segs)
for k in('youtube_title','youtube_description'):d[k]=d['title']
print('anahtar farkı',eski^set(d));json.dump(d,open('episodes/197_boraltan.json','w'),ensure_ascii=False,indent=1)
