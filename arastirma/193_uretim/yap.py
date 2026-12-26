import json,re,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
Y='assets/yedek/193_';B='assets/belgeler/'
PC={ # ad:(kaynak, kesim)
'hunername':(Y+'hunername_168b.jpg',(.03,.03,.97,.585)),'otag':(B+'163_kusatma_oncesi.jpg',(.04,.33,.92,.955)),'nahcivan':(Y+'nahcivan592r.jpg',(.05,.05,.92,.945)),
'mustafa1548':(Y+'mustafa_kanuni_1548.jpg',(.01,.01,.90,.985)),'taht':(Y+'suleymanname412a.jpg',(.03,.02,.97,.98)),'tahmasp':(Y+'tahmasp_altissimo.jpg',(.01,.125,.99,.99)),
'vezir':(B+'125_rycaut_vezir.jpg',(.02,.09,.98,.97)),'atli':(B+'125_lorck_atli.jpg',(.03,.03,.97,.97)),'lorck_suleyman':(Y+'lorck_kanuni.jpg',(.03,.02,.97,.87)),
'yeniceri_yan':(Y+'lorck_yeniceri_yan.jpg',(.05,.03,.94,.965)),'suleyman_portre':(Y+'kanuni_portre.jpg',(.01,.01,.99,.99)),'solak':(Y+'mohac_solak.jpg',(.01,.01,.99,.99)),
'kadin':(Y+'lorck_kadin.jpg',(.04,.03,.96,.97)),'mort':(Y+'mort_mustapha.jpg',(.14,.14,.868,.80)),'kaftan':(Y+'kaftan.jpg',(.05,.0,.95,.86)),'defter':(B+'110_ulufe.jpg',(0,0,1,1)),
'yeniceri_arka':(Y+'lorck_yeniceri_arka.jpg',(.05,.04,.94,.965)),'sandukalar':(B+'121_turbe_sandukalar_1903.jpg',(.01,.01,.99,.99)),'carsi':(B+'120_sokak_kalabalik_gravur.jpg',(.01,.02,.99,.93)),
'pagani':(Y+'pagani_kanuni.jpg',(.16,.13,.86,.80)),'selim2':(Y+'selim2.jpg',(.02,.02,.98,.98)),'turbe_ic':(Y+'turbe5970.jpg',(.0,.0,1,1)),
'yeniceri_yuruyen':(Y+'lorck_yeniceri_yuruyen.jpg',(.05,.03,.94,.965)),'muradiye':(Y+'muradiye2007.jpg',(0,0,1,1))}
for a,(s,k) in PC.items():
    i=Image.open(s).convert('RGB');w,h=i.size;i.crop((int(w*k[0]),int(h*k[1]),int(w*k[2]),int(h*k[3]))).save(B+'193_'+a+'.jpg',quality=94)
exec(open('/tmp/k193/liste.py').read())
import cv2
TT='TEK1 26.12 03:52 "Hepsi kalsın" (sahne panosu)'
def onay(ad,kun):
    o={}
    if ad in('otag','vezir','atli','defter','sandukalar','carsi'):o['tekrar']=TT
    if 'temsilî' in kun or ad=='kadin':o['temsili']=TT
    if cv2.cvtColor(cv2.imread(B+'193_'+ad+'.jpg'),cv2.COLOR_BGR2HSV)[...,1].mean()>12:o['renkli']=TT
    return o
W=[]
for a,b,w in json.load(open('/tmp/k193/words.json')):
    w=w.strip()
    if w.startswith("'"):W[-1][1]=b;W[-1][2]+=w;continue
    W.append([a,b,w])
nz=lambda s:re.sub(r'[^\w]','',s.replace('İ','i').replace('I','ı').lower())
cap=[w for s in S for w in s[0].replace('|',' ').split()]
for c,w in zip(cap,W):
    if nz(c)!=nz(w[2]):print('fark',c,w)
assert len(cap)==len(W),(len(cap),len(W))
SON=125.38;segs=[];kes=[];k=0
for n,s in enumerate(S):
    t0=s[1];t1=S[n+1][1] if n+1<len(S) else SON;kes.append([[t0,t1]]);bol=[]
    for ch in s[0].split('|'):
        m=len(ch.split());bol.append({'start':W[k][0],'end':W[k+m-1][1],'n':m});k+=m
    if bol[0]['start']<t0-.01 or bol[-1]['end']>t1+.05:print('TAŞMA',n+1,t0,t1,bol[0],bol[-1])
    for a,b in zip(bol,bol[1:]):a['end']=round(min(b['start'],a['end']+.4),2)
    bol[-1]['end']=min(round(bol[-1]['end'],2),t1);bol[0]['start']=max(bol[0]['start'],t0)
    f=B+'193_'+s[2]+'.jpg';w,h=Image.open(f).size
    ch=h*s[4];cw=ch*9/16*1.06
    if cw>w:cw=w;ch=min(ch,cw*16/9)
    x=min(max(s[3]*w-cw/2,0),w-cw);y=(h-ch)*s[5]
    im={'local':f,'fit':'doldur','hiz':.5 if s[2]=='defter' else 1.0,'genis':True,'kirp':[round(v,4) for v in(x/w,y/h,(x+cw)/w,(y+ch)/h)],'odak_y':s[5]}
    im.update(baslik=s[7],kaynak=s[7],lisans=s[8])
    o_=onay(s[2],s[7])
    if o_:im['onay']=o_
    c=s[0].replace('|',' ')
    say=c
    for a,b in SES.items():say=say.replace(a,b)
    segs.append(dict(say=say,caption=c,key=[],scene='photo',gorunen=s[6],bolumler=bol,image=im));print(n+1,round(t1-t0,2),round(cw/1080,2),end=' | ')
sen=re.sub(r'\[.*?\]\s*','',open('arastirma/193_senaryo.txt').read()).split();soy=' '.join(x['say'] for x in segs).split()
print('\nses metni farkı',[(a,b) for a,b in zip(sen,soy) if a!=b],len(sen)==len(soy))
d=json.load(open('episodes/192_sakir_zumre.json'));eski=set(d)
d.update(surum=1,episode=193,slug='sehzade_mustafa',title='Şehzade Mustafa hain miydi, ordunun sevgisinin kurbanı mı?',acilis='BABASININ ÇADIRINDA\nBOĞDURULDU',notlar=[],sources=KAY,dis_ses={'file':'assets/ses/193_sehzade_mustafa.mp3','kesimler':kes},segments=segs)
print('anahtar farkı',eski^set(d));json.dump(d,open('episodes/193_sehzade_mustafa.json','w'),ensure_ascii=False,indent=1)
