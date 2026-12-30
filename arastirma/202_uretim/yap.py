import json,re,os,sys
sys.path.insert(0,'arastirma/202_uretim')
from PIL import Image
from liste import S,SON
from kut import kut
F=lambda k:'assets/belgeler/202_%s.jpg'%k
for k in {s[2] for s in S}: Image.open('/tmp/202/k/%s.jpg'%k).save(F(k),quality=92)
TT='TEK1 31.12 01:5x "Hepsi kalsın" (19 sahnelik pano, soru kartı)'
KAY=["Vural, Belgelerin Gözünden Hasan Tahsin ve İlk Kurşun Meselesine Yeniden Bakmak, Atatürk Araştırma Merkezi Dergisi 100, 2019","Vural, Hasan Tahsin ve İlk Kurşun Üzerine Bir Literatür Analizi, Tarih İncelemeleri Dergisi 34/1, 2019","Güçlü, Mondros Mütarekesi Döneminde Hasan Tahsin Receb, Tarih ve Günce 11, 2022","İtilaf Devletleri İzmir Soruşturma Komisyonu Raporu, 7 Ekim 1919 (FRUS)","Seyfeli, Millî Mücadelenin İlk Kurşunu, Atatürk Araştırma Merkezi Dergisi 35, 1996","Çelik, Millî Mücadelede İlk Kurşun, Atatürk Araştırma Merkezi Dergisi 41, 1998","Can, Hatay'ın İşgali ve Kurtuluşu, TÜBA, 2023","Kocal, Miralay Süleyman Fethi Bey, Karatay Sosyal Araştırmalar Dergisi 9, 2022"]
W=[]
for a,b,w in json.load(open('arastirma/202_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w):W[-1][1]=b;W[-1][2]+=w;continue
    if w in('yolda','yolu') and W[-1][2]=='dört':W[-1][1]=b;W[-1][2]={'yolda':"Dörtyol'da",'yolu':"Dörtyol'u"}[w];continue
    if w=='Kese' and W[-1][2]=='Kara':W[-1][1]=b;W[-1][2]='Karakese';continue
    W.append([a,b,w])
DUZ={'Özelliköyünün':'Özerli köyünün',"1974'teyse":"1974'te ise"};N=[]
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
    im={'local':f,'fit':'doldur','hiz':1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.12 if s[2] in('portre','uz','koylu','koylu3','milis','meydan') else .5,'baslik':s[6],'kaynak':s[6],'lisans':'CC BY-SA 4.0' if 'BY-SA' in s[6] else 'Kamu malı'};o={}
    if 'R' in s[7] or s[2] in gor:o['tekrar']=TT
    if 'T' in s[7]:o['temsili']=TT
    if 'G' in s[7] or s[2]=='harita':o['renkli']=TT
    if s[2] in('portre','kilis','koylu','koylu3','anit','meydan','anma'):o['benzer']=TT+', benzer kareler panoda gösterildi'
    gor.add(s[2])
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[5],bolumler=bol,image=im));print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/202_senaryo.txt').read()).split();print('\nkelime',len(sen),len(cap));assert len(sen)==len(cap)
i=0
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]);i+=m
d=json.load(open('episodes/201_medine.json'));eski=set(d)
d.update(surum=1,acilis_y=int(os.environ.get('AY','620')),episode=202,slug='ilk_kursun',title="İlk kurşunu kim attı?",acilis='İLK KURŞUNU\nKİM ATTI?',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/202_ilk_kursun.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d))
json.dump(d,open('/tmp/202/202_ilk_kursun.json','w'),ensure_ascii=False,indent=1)
