import json,re,cv2
from PIL import Image
exec(open('arastirma/199_uretim/liste.py').read())
B='assets/belgeler/199_s_';TT='TEK1 28.12 22:39 "Hepsi kalsın, üret" (sahne panosu, soru kartı)'
KAY=["TBMM Zabıt Ceridesi, 4 Temmuz 1941, s. 31-33","TBMM Zabıt Ceridesi, 2 Şubat 1942, s. 217-237","5795 sayılı Kanun ve gerekçesi, 1951","TBMM Tutanak Dergisi, 22 Haziran 1951, s. 324","Cumhuriyet, 14 Ocak 1944","Yalçın ve Şahin 2018, ATAM Dergisi 98","Küçük 2017, Karadeniz Araştırmaları 53","Oğur 2023, Ahi Evran İİBF Dergisi 7/2"]
W=[]
for a,b,w in json.load(open('arastirma/199_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w):W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
DUZ={'Yerbay':'Yarbay','suçsaydı.':'suç saydı.','Türkerse,':'Türker ise,'};N=[]
for a,b,w in W:
    q=DUZ.get(w,w).split();m=(b-a)/len(q);N+=[[a+i*m,a+(i+1)*m,x] for i,x in enumerate(q)]
W=N
nz=lambda s:re.sub(r'[^\w]','',s.replace('İ','i').replace('I','ı').lower()).replace('â','a')
cap=[w for s in S for w in s[0].replace('|',' ').split()]
for c,w in zip(cap,W):
    if nz(c)!=nz(w[2]):print('fark',c,w)
assert len(cap)==len(W),(len(cap),len(W))
def kut(s):
    w,h=Image.open(B+s[2]+'.jpg').size
    ch=h;cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    x=min(max(s[3]*w-cw/2,0),w-cw);return x,(h-ch)/2,cw,ch
YAK={'manset':([.45,.22],.93),'beraat':([.5,.2],.94),'mayin':([.5,.22],.95)}
segs=[];kes=[];k=0
for n,s in enumerate(S):
    t0=s[1];t1=S[n+1][1] if n+1<len(S) else SON;kes.append([[t0,t1]]);bol=[]
    for ch in s[0].split('|'):
        m=len(ch.split());bol.append({'start':round(W[k][0],2),'end':round(W[k+m-1][1],2),'n':m});k+=m
    if bol[0]['start']<t0-.05 or bol[-1]['end']>t1+.06:print('TAŞMA',n+1,t0,t1,bol[0],bol[-1])
    for a,b in zip(bol,bol[1:]):a['end']=round(min(b['start'],a['end']+.4),2)
    bol[-1]['end']=min(bol[-1]['end'],t1);bol[0]['start']=max(bol[0]['start'],t0)
    f=B+s[2]+'.jpg';w,h=Image.open(f).size;x,y,cw,ch=kut(s)
    if s[2] in YAK:im={'local':f,'fit':'doldur','hiz':.5,'kirp':[0,0,1,1],'yaklas':{'hedef':YAK[s[2]][0],'son':YAK[s[2]][1]}}
    else:im={'local':f,'fit':'doldur','hiz':.5 if s[2] in('gemi','peker42','meclis41','bakanlar','durusma') else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.5}
    im.update(baslik=s[5],kaynak=s[5],lisans=s[6]);o={}
    if 'R' in s[7]:o['tekrar']=TT if s[7]=='R' else 'TEK1 28.12 22:59 "Kalsın, üret" (soru kartı: 21 ve 22. sahne tekrar)'
    if 'temsilî' in s[4]:o['temsili']=TT
    if s[7]=='G':o['renkli']=TT+', günümüz fotoğrafı'
    if s[2] in('manset','mayin'):o['benzer']=TT+', aynı gazete sayfasının iki ayrı bölümü (1, 14 ve 26. sahne) panoda gösterildi'
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[4],bolumler=bol,image=im))
    print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/199_senaryo.txt').read())
for a in('iki yüz','otuz iki','irmi sekiz','İkinci Dünya'):
    if a!='İkinci Dünya':sen=sen.replace(a+(' kişiden' if a=='iki yüz' else ''),a.replace(' ','~')+(' kişiden' if a=='iki yüz' else ''))
sen=sen.split();print('\nkelime',len(sen),len(cap))
i=0;assert len(sen)==len(cap)
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]).replace('~',' ');i+=m
d=json.load(open('episodes/198_hanedan.json'));eski=set(d)
d.update(surum=1,acilis_y=int(__import__('os').environ.get('AY','560')),episode=199,slug='refah',title='Refah faciası: 4 saat batmayan gemi',acilis='4 SAAT\nBATMADI',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/199_refah.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d));json.dump(d,open('episodes/199_refah.json','w'),ensure_ascii=False,indent=1)
