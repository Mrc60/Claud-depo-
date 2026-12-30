import json,re,os
from PIL import Image
exec(open('arastirma/201_uretim/liste.py').read())
ESKI={'asker':'172_osmanli_asker_bain','geri':'172_osmanli_geri_hizmet_1917','vahdettin1':'118_portre_sebah','vahdettin2':'118_fayton','esir_kudus':'191_kudus_esir_b','esir_cenin':'191_cenin_esirler'}
F=lambda k:'assets/belgeler/201_%s.jpg'%k
for k in ESKI:
    if not os.path.exists(F(k)):Image.open('/tmp/201/k/%s.jpg'%k).save(F(k),quality=92)
TT='TEK1 29.12 21:3x "Hepsi kalsın" (sahne panosu, soru kartı)'
KAY=["Beyoğlu, Medine'nin Tahliyesi, Atatürk Araştırma Merkezi Dergisi 78, 2010","Sonyel, İngiliz Belgelerine Göre Medine Müdafii Fahrettin Paşa, Belleten 143, 1972","Köse, İngiliz Belgelerinde Medine'nin Teslimi, TTK 2024","Türkmen, Korgeneral Ömer Fahreddin Türkkan, TTK 2024","Barlak, Hicaz Cephesinde Bayrak Mücadelesi, 2016"]
W=[]
for a,b,w in json.load(open('arastirma/201_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w):W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
DUZ={"Başkanveki'li":'Başkan Vekili','7':'Yedi'};N=[]
for a,b,w in W:
    q=DUZ.get(w,w).split();m=(b-a)/len(q);N+=[[a+i*m,a+(i+1)*m,x] for i,x in enumerate(q)]
W=N
nz=lambda s:re.sub(r'[^\w]','',s.replace('İ','i').replace('I','ı').lower()).replace('â','a').replace('fahrettin','fahreddin')
cap=[w for s in S for w in s[0].replace('|',' ').split()]
for c,w in zip(cap,W):
    if nz(c)!=nz(w[2]):print('fark',c,w)
assert len(cap)==len(W),(len(cap),len(W))
YK={'pasa_suud':.30,'pasa_bayram':.35}
def kut(s):
    w,h=Image.open(F(s[2])).size;ch=h;cw=ch*9/16
    if cw>w:cw=w;ch=cw*16/9
    cw*=s[7];ch*=s[7]
    x=min(max(s[3]*w-cw/2,0),w-cw);y=min(max(YK.get(s[2],.5)*h-ch/2,0),h-ch) if s[7]<1 else (h-ch)/2
    return x,y,cw,ch
segs=[];kes=[];k=0
for n,s in enumerate(S):
    t0=s[1];t1=S[n+1][1] if n+1<len(S) else SON;kes.append([[t0,t1]]);bol=[]
    for ch in s[0].split('|'):
        m=len(ch.split());bol.append({'start':round(W[k][0],2),'end':round(W[k+m-1][1],2),'n':m});k+=m
    if bol[0]['start']<t0-.06 or bol[-1]['end']>t1+.08:print('TAŞMA',n+1,t0,t1,bol[0],bol[-1])
    for a,b in zip(bol,bol[1:]):a['end']=round(min(b['start'],a['end']+.4),2)
    bol[-1]['end']=min(bol[-1]['end'],t1);bol[0]['start']=max(bol[0]['start'],t0)
    f=F(s[2]);w,h=Image.open(f).size;x,y,cw,ch=kut(s)
    im={'local':f,'fit':'doldur','hiz':1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.12 if s[2] in('pasa_suud','pasa_grup','serif','vahdettin1') else .5,'baslik':s[5],'kaynak':s[5],'lisans':PD};o={}
    if 'R' in s[6]:o['tekrar']=TT
    if 'T' in s[6]:o['temsili']=TT
    if n in(16,22,24):o['tekrar']=TT+', bölüm içinde aynı fotoğrafın ayrı kadrajı (pano 1-21-30, 3-28)'
    if s[2] in('pasa_suud','pasa_bayram'):o['benzer']=TT+', aynı fotoğrafın ayrı kadrajları panoda gösterildi'
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[4],bolumler=bol,image=im))
    print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/201_senaryo.txt').read())
for a in('yetmiş iki','seksen grama','yüz elli'):sen=sen.replace(a,a.replace(' ','~') if a!='seksen grama' else a)
sen=sen.split();print('\nkelime',len(sen),len(cap));assert len(sen)==len(cap)
i=0
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]).replace('~',' ');i+=m
d=json.load(open('episodes/200_nafaka.json'));eski=set(d)
d.update(surum=1,acilis_y=int(os.environ.get('AY','620')),episode=201,slug='medine',title="Medine'yi teslim etmeyen paşa",acilis='72 GÜN\nTESLİM ETMEDİ',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/201_medine.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d),{q:v for q,v in d.items() if q not in('segments','sources','dis_ses')})
json.dump(d,open('/tmp/201/201_medine.json','w'),ensure_ascii=False,indent=1)
