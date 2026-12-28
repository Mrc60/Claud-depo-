import json,re,cv2
from PIL import Image
exec(open('arastirma/198_uretim/liste.py').read())
B='assets/belgeler/198_s_';TT='TEK1 28.12 20:49 "Hepsi kalsın, üret" (sahne panosu, soru kartı)'
KAY=["431 sayılı Kanun, 3 Mart 1924","TBMM Zabıt Ceridesi, 3 Mart 1924, s. 65-69","TBMM Tutanak Dergisi, 16 Haziran 1952, s. 233-236","5958 sayılı Kanun ve gerekçesi, 1952","1803 sayılı Af Kanunu, 1974, m. 8","Karataş 2024, Vakanüvis","Milanlıoğlu 2011, Emine Naciye Sultan'ın Hayatı, Marmara Üni. YL tezi","Uçan 2019, tez","Aytepe 2002","Sınmaz Sönmez 2014","ATAM, Türkiye Cumhuriyeti Tarihi II, 2023","TDV İslâm Ansiklopedisi, Abdülmecid Efendi"]
W=[]
for a,b,w in json.load(open('arastirma/198_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w):W[-1][1]=b/H;W[-1][2]+=w;continue
    W.append([a/H,b/H,w])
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
TEK='teras meclis1 oturum salon kahn1 saray ciragan galata medine meclis2 giris'.split()
segs=[];kes=[];k=0
for n,s in enumerate(S):
    t0=s[1];t1=S[n+1][1] if n+1<len(S) else SON;kes.append([[t0,t1]]);bol=[]
    for ch in s[0].split('|'):
        m=len(ch.split());bol.append({'start':round(W[k][0],2),'end':round(W[k+m-1][1],2),'n':m});k+=m
    if bol[0]['start']<t0-.05 or bol[-1]['end']>t1+.06:print('TAŞMA',n+1,t0,t1,bol[0],bol[-1])
    for a,b in zip(bol,bol[1:]):a['end']=round(min(b['start'],a['end']+.4),2)
    bol[-1]['end']=min(bol[-1]['end'],t1);bol[0]['start']=max(bol[0]['start'],t0)
    f=B+s[2]+'.jpg';w,h=Image.open(f).size;x,y,cw,ch=kut(s)
    if s[2]=='zabit':im={'local':f,'fit':'doldur','hiz':.5,'kirp':[0,0,1,1],'yaklas':{'hedef':[.29,.57],'son':.45}}
    elif s[2]=='gerekce':im={'local':f,'fit':'doldur','hiz':.5,'kirp':[0,0,1,1],'yaklas':{'hedef':[.42,.46],'son':.45}}
    else:im={'local':f,'fit':'doldur','hiz':1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.5}
    im.update(baslik=s[5],kaynak=s[5],lisans=s[6]);o={}
    if s[2] in TEK:o['tekrar']=TT
    if 'temsilî' in s[4]:o['temsili']=TT
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[4],bolumler=bol,image=im))
    print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/198_senaryo.txt').read())
for a in('irmi sekiz','sekiz yüz','üz elli beş'):sen=sen.replace(a,a.replace(' ','~'))
sen=sen.split();print('\nkelime',len(sen),len(cap))
i=0;assert len(sen)==len(cap)
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]).replace('~',' ');i+=m
d=json.load(open('episodes/197_boraltan.json'));eski=set(d)
d.update(surum=1,acilis_y=int(__import__('os').environ.get('AY','560')),episode=198,slug='hanedan',title='Osmanlı ailesi neden ülkeden çıkarıldı?',acilis='SARAYDAN\nSÜRGÜNE',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/198_hanedan.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d));json.dump(d,open('episodes/198_hanedan.json','w'),ensure_ascii=False,indent=1)
