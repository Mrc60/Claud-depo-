import json,re,cv2
from PIL import Image
exec(open('arastirma/200_uretim/liste.py').read())
B='assets/belgeler/200_s_';TT='TEK1 29.12 15:38 "Hepsi kalsın, üret" (sahne panosu, soru kartı)'
KAY=["743 sayılı Türk Kanunu Medenisi, 1926, m. 144","3444 sayılı Kanun, 4 Mayıs 1988","TBMM Tutanak Dergisi, 4 Mayıs 1988, s. 390-413","Anayasa Mahkemesi, E.2011/136, K.2012/72","Anayasa Mahkemesi, E.2025/156, K.2026/131 (Resmî Gazete, 30 Eylül 2026)","Bulut, Adalet Dergisi 2024/1","Kadın Dayanışma Vakfı, 2024 Yoksulluk Nafakası Araştırması"]
W=[]
for a,b,w in json.load(open('arastirma/200_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w):W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
DUZ={"Namal'sa":'Namal ise','gülüş':'gülünç'};N=[]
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
YAK={'m144':([.5,.42],.95),'t413':([.5,.40],.95)}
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
    else:im={'local':f,'fit':'doldur','hiz':.5 if s[2] in('dava','kibris') else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.05 if s[2]=='kibris' else .5}
    im.update(baslik=s[5],kaynak=s[5],lisans=s[6]);o={}
    if 'R' in s[7] or n==8:o['tekrar']=TT
    if 'temsilî' in s[4]:o['temsili']=TT
    if 'G' in s[7] or s[2]=='aile88' or s[2]=='onlira':o['renkli']=TT+', renkli fotoğraf'
    if s[2] in('meclis','aym1'):o['benzer']=TT+', aynı fotoğrafın iki ayrı bölümü (3-9, 15-20) panoda gösterildi'
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[4],bolumler=bol,image=im))
    print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/200_senaryo.txt').read())
for a in('altmış iki','iki yüz elli','yüz elli beş','bin yüz yetmiş dokuz','kırk dördü'):sen=sen.replace(a,a.replace(' ','~'))
sen=sen.split();print('\nkelime',len(sen),len(cap))
i=0;assert len(sen)==len(cap)
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]).replace('~',' ');i+=m
d=json.load(open('episodes/199_refah.json'));eski=set(d)
d.update(surum=2,acilis_y=int(__import__('os').environ.get('AY','560')),episode=200,slug='nafaka',title='Süresiz nafaka: 1 yıldan ömür boyuna',acilis='ÖMÜR BOYU\nNAFAKA',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/200_nafaka.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d));json.dump(d,open('episodes/200_nafaka.json','w'),ensure_ascii=False,indent=1)
