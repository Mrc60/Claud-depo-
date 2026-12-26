import json,re,sys,cv2
from PIL import Image
sys.path.insert(0,'arastirma/194_uretim')
from pano import *
B='assets/belgeler/194_s_';TT='TEK1 27.12 00:52 "Hepsi kalsın, üret" (sahne panosu)'
KAY=["TBMM Tutanak Dergisi, S. Sayısı 170 ve 69. Birleşim, Nisan 1953","6083 sayılı Kanun, Resmî Gazete 21 Nisan 1953","Çoban 2015 (Kesit Akademi Dergisi 2)","Adaklı 2026 (Vakanüvis 11/2)","Press, 13 Nisan 1955","Atabay (Çanakkale)","Sjöfartstidningen (İsveç)","TRT World 2023"]
SES={"9 gün":"dokuz gün","50 milyon":"elli milyon","harekâtına":"harekâtına"}
W=[]
for a,b,w in json.load(open('arastirma/194_words.json')):
    w=w.strip()
    if w.startswith("'"):W[-1][1]=b;W[-1][2]+=w;continue
    if W and (W[-1][2],w) in(('As','Subay'),('Dumlu','Pınar')):W[-1][1]=b;W[-1][2]={'As':'Astsubay','Dumlu':'Dumlupınar'}[W[-1][2]];continue
    W.append([a,b,w])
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
    if s[2]=='kanun':im={'local':f,'fit':'doldur','hiz':.5,'kirp':[0,0,1,1],'yaklas':{'hedef':[.30,.18],'son':.45}}
    else:im={'local':f,'fit':'doldur','hiz':.5 if s[2]=='bas' else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':s[5]}
    im.update(baslik=s[7],kaynak=s[7],lisans=s[8]);o={}
    if s[2] in('harita','bogaz','meclis'):o['tekrar']=TT
    if 'temsilî' in s[7] or s[2]=='sperry':o['temsili']=TT
    if cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2HSV)[...,1].mean()>12:o['renkli']=TT
    if o:im['onay']=o
    c=s[0].replace('|',' ');segs.append(dict(say=c,caption=c,key=[],scene='photo',gorunen=s[6],bolumler=bol,image=im))
    print(n+1,round(t1-t0,2),list(o),end=' | ')
# ses metni: onaylı senaryodan birebir, aynı kelime sayısıyla
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/194_senaryo.txt').read()).split();print('\nkelime',len(sen),len(cap))
i=0;AC={"Naboland'la":2,"22":2,"81":2,"12":2}
for g in segs:
    m=sum(AC.get(x,1) for x in g['caption'].split());g['say']=' '.join(sen[i:i+m]);i+=m
print('ses metni tam mı',i==len(sen));print([ (g['say'].split()[-1],g['caption'].split()[-1]) for g in segs])
d=json.load(open('episodes/193_sehzade_mustafa.json'));eski=set(d)
d.update(surum=2,episode=194,slug='dumlupinar',title='Dumlupınar: O 22 denizci kurtarılabilir miydi?',acilis='DENİZİN DİBİNDE\nTELEFON SUSTU',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/194_dumlupinar.mp3','kesimler':kes},segments=segs)
print('anahtar farkı',eski^set(d));json.dump(d,open('episodes/194_dumlupinar.json','w'),ensure_ascii=False,indent=1)
