import os,sys
from PIL import Image
T='/tmp/199/';G=T+'g/';B='assets/belgeler/';O=sys.argv[1] if len(sys.argv)>1 else 'assets/belgeler/199_s_'
def k(ad,f,box=None,renk=False):
    if not os.path.exists(f):print('YOK',f);return
    a=Image.open(f).convert('RGB') if renk else Image.open(f).convert('L').convert('RGB');w,h=a.size
    if box:a=a.crop(tuple(int(v*(w,h,w,h)[i]) for i,v in enumerate(box)))
    if a.height<1200:
        o=1200/a.height;a=a.resize((int(a.width*o),1200),Image.LANCZOS)
    if a.height>2600:a.thumbnail((5000,2600))
    a.save(O+ad+'.jpg',quality=94);print(ad,a.size)
k('gemi',G+'b_27-1.jpg',(.338,.232,.538,.468))
k('filika1',T+'t5/paket/s_filika1.jpg',(.01,.01,.99,.99))
k('periskop1',T+'t6/paket/u_periskop1.jpg',(.02,.02,.98,.98))
k('pire',B+'111_pire_bombardiman.jpg',(.02,.02,.98,.98))
k('oruc',T+'t1/paket/r_oruc.jpg',(.02,.02,.98,.98))
k('bahriye',T+'t5/paket/s_bahriye23.jpg',(.10,.02,.98,.80))
k('yukgemi',T+'t5/paket/s_yukgemi2.jpg',(.02,.02,.98,.90))
k('mayin',G+'b_27-1.jpg',(.165,.205,.575,.70))
k('filika2',T+'t5/paket/s_filika2.jpg',(.02,.02,.98,.98))
k('plaket',T+'t1/paket/r_plaket.jpg',(.0,.0,1,1),True)
k('mersin',T+'t3/loc/2019695875.jpg',(.03,.09,.455,.95))
k('periskop3',T+'t6/paket/u_periskop3.jpg',(.04,.05,.95,.85))
k('acik',T+'t3/loc/2019694975.jpg',(.03,.10,.84,.95))
k('periskop2',T+'t6/paket/u_periskop2.jpg',(.03,.03,.98,.98))
k('sal',T+'t6/paket/u_sal.jpg',(.05,.09,.95,.83))
k('manset',G+'b_27-1.jpg',(.03,.02,.62,.737))
k('peker',T+'t4/paket/r_peker.jpg',(.02,.02,.98,.98))
k('peker42',G+'b_s3-1.jpg',(.815,.185,.993,.40))
k('meclis41',G+'b_27-1.jpg',(.19,.825,.435,.938))
k('bakanlar',G+'b_s3-1.jpg',(.545,.325,.835,.645))
k('durusma',G+'b_c44-1.jpg',(.757,.2885,.866,.386))
k('beraat',G+'b_c44-1.jpg',(.525,.387,.832,.772))
k('kadincocuk',B+'079_kadincocuk1935.jpg',(.01,.02,.99,.99))
k('kemer',B+'085_istanbul_kemer1933.jpg',(.02,.03,.98,.98))
k('anit',T+'t1/paket/r_anit_guney.jpg',(.0,.0,1,1),True)
k('meclis2',B+'164_meclis_bina.jpg',(.02,.02,.98,.97))
k('anit2',T+'t1/paket/r_anit2.jpg',(.0,.0,1,1),True)
k('filika3',T+'t6/paket/u_sisme.jpg',(.4875,.225,.9875,.985))
