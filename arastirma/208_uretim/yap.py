import json,re,os,sys
sys.path.insert(0,'arastirma/208_uretim')
from PIL import Image
from liste import S,SON
from kut import kut
F=lambda k:'assets/belgeler/208_%s.jpg'%k
for k in {s[2] for s in S}: Image.open('/tmp/208p/%s.jpg'%k).save(F(k),quality=92)
TT='TEK1 02.01.2027 "Hepsi kalsın, üret (Önerilen)" (22 sahne, soru kartı)'
KAY=["İstanbul Vakıflar Direktörlüğü ilanı, Yeni Sabah, 11 Kasım 1938, s. 8","TBMM Zabıt Ceridesi, 8 Kasım 1935, s. 19-20","Resmî Gazete, 16 Ocak 1933, sayı 2305","Cumhuriyet, 20 Nisan 1936, s. 3","Ersin ve Sakal, Vakıflar Dergisi 56 (2021) ve 58 (2022)","Obuz, itobiad 6/3, 2017","Bulut, Diyanet İlmî Dergi 55/2, 2019"]
W=[]
for a,b,w in json.load(open('arastirma/208_words.json')):
    w=w.strip()
    if re.match(r"'[^']",w) or w=="Hisar'da":W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
DUZ={'3':'üç','5':'beş','12':'on iki','500':'beş yüz','camilerde':'camiler de'};N=[]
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
    im={'local':f,'fit':'doldur','hiz':.5 if s[2] in('ilan','ahir','muradiye','suleymaniye','cuval') else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':.5,'baslik':s[6],'kaynak':s[6],'lisans':next((l for l in('CC BY-SA 4.0','CC BY-SA 3.0','CC BY 4.0','CC BY 3.0','CC BY-SA 2.0','CC BY 2.0','CC0') if l in s[6]),'Kamu malı')};o={}
    if 'R' in s[7] or s[2] in gor:o['tekrar']=TT
    if 'T' in s[7]:o['temsili']=TT
    if s[2] in('tamir','husrev','behram'):o['renkli']=TT
    if t1-t0<4.5:o['sure']=TT+', kısa sahneler kartta yazıyordu'
    if s[2] in('tamir','husrev','ahir'):o['benzer']=TT+', benzer kareler panoda gösterildi'
    if 'B' in s[7]:o['belge']=TT+', 3 belge sahnesi, iki gazete sayfası'
    gor.add(s[2])
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[5],bolumler=bol,image=im));print(n+1,round(t1-t0,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/208_senaryo.txt').read()).replace('iki bin sekiz yüz on beş','iki_bin_sekiz_yüz_on_beş').split();print('\nkelime',len(sen),len(cap));assert len(sen)==len(cap)
i=0
for g in segs:
    m=len(g['caption'].split());g['say']=' '.join(sen[i:i+m]).replace('_',' ');i+=m
d=json.load(open('episodes/207_ayasofya_imza.json'));eski=set(d)
d.update(surum=1,acilis_y=int(os.environ.get('AY','850')),episode=208,slug='camiler_satildi',title="Camiler gerçekten satıldı mı?",acilis="CAMİLER SATILDI MI?\nBELGELER NE DİYOR?",notlar=[],sources=KAY,dis_ses={'file':'assets/ses/208_camiler.mp3','kesimler':kes},segments=segs)
for q in('youtube_title','youtube_description'):d[q]=d['title']
print('anahtar farkı',eski^set(d))
json.dump(d,open('/tmp/208p/208_camiler_satildi.json','w'),ensure_ascii=False,indent=1)
