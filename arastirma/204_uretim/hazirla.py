from PIL import Image,ImageOps
import os
Image.MAX_IMAGE_PIXELS=None
K='/tmp/204t%d/paket/204_%s.jpg'
# ad: (dosya, kesim, renkli)
M={'bina':('/tmp/204p/x_16732',(.09,.06,.92,.95),0),'yenisehir':('/tmp/204p/x_16729',(.09,.07,.92,.95),0),
'sise':(K%(6,'cicek_sise_el'),(0,0,1,1),1),'havan':(K%(8,'kuduz_havan'),(.01,.01,.99,.99),0),'cin':(K%(5,'cin_qixia'),(0,0,1,1),0),
'cin2':(K%(5,'cin_siginma'),(.01,.01,.99,.99),0),'ampul':(K%(6,'kolera_ampul1924'),(0,0,1,1),1),'munih':('/tmp/204t10/paket/204_marien_a.jpg',(.015,.01,.985,.99),0),
'cocuk':(K%(6,'cocuk1950'),(0,0,1,1),0),'nijer':(K%(6,'nijer1969'),(0,0,1,1),0),'laboda':(K%(8,'lab_oda'),(.05,.05,.95,.92),0),
'suzme':(K%(8,'kuduz_suzme'),(0,.0,1,1),0),'otobus':(K%(8,'verem_otobus'),(0,0,1,1),0),'evans':(K%(8,'evans'),(.01,.01,.99,.985),0),
'difteri':(K%(8,'difteri_a'),(0,.03,1,1),0),'amsterdam':(K%(6,'amsterdam1949'),(0,0,1,.98),0)}
for k,(f,c,r) in M.items():
    if not os.path.exists(f):print('YOK',k);continue
    i=Image.open(f)
    if i.mode.startswith('I'):i=i.point(lambda v:v/256)
    i=i.convert('RGB' if r else 'L');w,h=i.size;i=i.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)));i.thumbnail((3000,3000),Image.LANCZOS)
    i.save('/tmp/204p/%s.jpg'%k,quality=95);print(k,i.size)
