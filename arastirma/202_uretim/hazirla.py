# kenarlari kirpilmis kopyalar; gunumuz gorselleri RENKLI kalir
from PIL import Image
T='/tmp/202/202_';B='assets/belgeler/'
M={'anit':(T+'anit2.jpg',(0,0,1,1),1),'portre':(T+'ht2.jpg',(0,0,1,1),0),'harita':(B+'048_harita.jpg',(.02,.08,.98,.98),2),
'lamothe':(B+'136_antep_lamothe_giris.jpg',(.02,.02,.98,.86),0),'kilis':(B+'136_kilis_fransiz.jpg',(.02,.09,.97,.96),0),
'koylu':(B+'102_coban2.jpg',(.05,.07,.93,.95),0),'suvari':(B+'136_kuvayi_milliye_1919.jpg',(.02,.09,.98,.96),0),
'milis':(B+'136_milisler_1920.jpg',(.02,.02,.98,.98),0),'iskele':(B+'187_izmir_iskele1919.jpg',(.05,.02,.93,.93),0),
'kisla':(T+'kisla_cephe.jpg',(.03,.05,.97,.72),0),'kalabalik':(T+'mayis1919_kalabalik.jpg',(.02,.02,.98,.98),0),
'mahalle':(T+'mahalle1919.jpg',(.02,.02,.9,.95),0),'meydan':(T+'anit_meydan.jpg',(0,0,1,1),1),'uz':(T+'behcet_uz.jpg',(.0,.01,.97,.98),0),
'ordu':(T+'ordu1919.jpg',(.02,.02,.98,.98),0),'kitabe':(T+'fethi_kitabe.jpg',(0,0,1,1),1),'anma':(T+'anma4.jpg',(0,0,1,1),1),
'konak':(T+'konak_sarikisla.jpg',(.02,.02,.98,.97),0),'koylu3':(B+'102_coban3.jpg',(.05,.07,.93,.95),0)}
for k,(f,c,r) in M.items():
    i=Image.open(f).convert('RGB' if r else 'L');w,h=i.size
    i=i.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)));i.thumbnail((2600,2600),Image.LANCZOS)
    i.save('/tmp/202/k/%s.jpg'%k,quality=95);print(k,i.size)
