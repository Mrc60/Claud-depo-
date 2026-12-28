import os,sys
from PIL import Image
T='/tmp/198/';B='assets/belgeler/';O=sys.argv[1] if len(sys.argv)>1 else '/tmp/198/k_'
def k(ad,f,box=None):
    if not os.path.exists(f):print('YOK',f);return
    a=Image.open(f).convert('L').convert('RGB');w,h=a.size
    if box:a=a.crop(tuple(int(v*(w,h,w,h)[i]) for i,v in enumerate(box)))
    if a.height<1100:
        o=1200/a.height;a=a.resize((int(a.width*o),1200),Image.LANCZOS)
    a.save(O+ad+'.jpg',quality=94);print(ad,a.size)
k('corba',T+'a4/paket/corba_kapi_1927.jpg',(.02,.03,.965,.94))
k('kagit',T+'a4/paket/atget_kagitcilar.jpg',(.01,.01,.99,.99))
k('hamdullah',T+'a3/paket/hamdullah_1920ler.jpg',(.05,.04,.94,.96))
k('teras',B+'133_kahn_teras_sb.jpg',(.04,.04,.94,.96))
k('halife',T+'a1/paket/halife_portre.jpg',(.01,.01,.99,.99))
k('aile',T+'a1/paket/durru_genc.jpg',(.01,.01,.99,.99))
k('sabiha',T+'a1/paket/sabiha_faruk.jpg',(.01,.01,.99,.98))
k('oturum',B+'123_meclis_1921.jpg',(.02,.02,.98,.98))
k('salon',B+'137_tbmm_salon_1922_sb.jpg',(.06,.05,.95,.94))
k('zabit',T+'s/zabit67-53.jpg')
k('journal',T+'a5/paket/petit_journal_1924.jpg',(.03,.03,.97,.97))
k('hal',T+'a2/paket/hal_1924.jpg',(.01,.02,.99,.98))
k('saray',B+'169_dolmabahce_bogaz.jpg',(.03,.03,.97,.90))
k('afis',T+'a2/paket/orient_afis.jpg',(.01,.01,.99,.99))
k('naciye',T+'a2/paket/naciye_dugun.jpg',(.01,.01,.99,.98))
k('ciragan',B+'169_ciragan.jpg',(.02,.02,.98,.94))
k('babakiz',T+'a1/paket/halife_kizi_romen.jpg',(.01,.01,.99,.99))
k('durru',T+'a1/paket/durru_1923.jpg',(.03,.13,.97,.92))
k('kayik',T+'a1/paket/kayik_1923.jpg',(.05,.07,.94,.93))
k('cami',T+'a3/paket/paris_camii_1926.jpg',(.05,.05,.95,.94))
k('medine',B+'142_medine_istasyon.jpg',(.04,.05,.95,.94))
k('meclis2',B+'164_meclis_bina.jpg',(.02,.02,.98,.97))
k('gerekce',T+'s/ss201-02.jpg')
k('meclis1',B+'132_meclis_angora.jpg',(.04,.04,.95,.94))
k('durru19',T+'a1/paket/durru_1919.jpg',(.02,.02,.98,.98))
k('yakin',T+'a1/../a4/paket/halife_yakin.jpg',(.02,.02,.98,.98))
k('nice',T+'a6/paket/nice_ruhl.jpg',(.02,.05,.98,.97))
k('yuruyus',T+'a1/paket/yuruyus_1923.jpg',(.06,.07,.94,.93))
